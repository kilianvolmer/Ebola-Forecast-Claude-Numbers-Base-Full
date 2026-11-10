#!/usr/bin/env python3
"""Re-score the FINAL, shipped parameter block, round 2026-11-10.

Stages 1 and 2 each ran while the block was still moving, so this script re-scores
everything that is quoted in the reasoning document at the settings that actually ship.

C1  headline at the shipped block, by horizon, with PIT, for `new` AND `cumulative`
C2  the three series-only baselines over the same origins and points, plus the
    MATCHED-BIAS comparison against B1 (an MAE gap read across a bias gap is not
    informative, so the model is re-run in the configuration whose bias matches B1's)
C3  death-level window-set column at the SHIPPED case level, including "inherit the
    case set", which makes rho * L0 exactly the weighted trailing death rate
C4  RHO_SHRINK_LONG column at the shipped block, with the live rho and +4 cumulative
C5  case-level window-set column at the shipped block, with the live L0 and +4 medians
C6  growth window-set column at the shipped block
C7  REPORT_LAG 2/3/4 at the shipped block

Writes reasoning/code/numbers_backtest_confirm_2026-11-10.json.
"""
from __future__ import annotations
import datetime, importlib.util, json, math, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location(
    "nm", os.path.join(HERE, "numbers_model_2026-11-10.py"))
nm = importlib.util.module_from_spec(_s); _s.loader.exec_module(nm)

REPORT_LAG = 3
N_PATHS_BT = 30_000
FD = datetime.date(2026, 11, 10)
FULL = nm.load_rows(FD)
LAST = FULL[-1][0]
REP = {"cases": {r[0]: r[1] for r in FULL if r[1] is not None},
       "deaths": {r[0]: r[2] for r in FULL if r[2] is not None}}
ORIGINS = []
d = datetime.date(2026, 6, 30)
while d <= datetime.date(2026, 11, 3):
    ORIGINS.append(d); d += datetime.timedelta(days=7)
OUT = {"n_origins": len(ORIGINS), "shipped_params": {
    k: (v if not isinstance(v, dict) else {str(a): b for a, b in v.items()})
    for k, v in nm.PARAMS.items()}}

LIVE_ROWS = nm.load_rows(FD)
LIVE_ANCHOR, LA_C, LA_D, LIVE_HZ = nm.frame(LIVE_ROWS, FD)


def frame_at(origin, lag=REPORT_LAG):
    rows = nm.load_rows(origin - datetime.timedelta(days=lag))
    if len(rows) < 40:
        return None
    a_date, ac, ad, hz = nm.frame(rows, origin)
    return rows, a_date, ac, ad, hz


def run(P, lag=REPORT_LAG, collect_pit=False):
    keys = [("new", "cases"), ("new", "deaths"), ("cum", "cases"), ("cum", "deaths")]
    recs = {k: [] for k in keys}
    pit = {k: [] for k in keys}
    for origin in ORIGINS:
        fr = frame_at(origin, lag)
        if fr is None:
            continue
        rows, a_date, ac, ad, hz = fr
        est = nm.estimate(rows, a_date, P)
        sim = nm.simulate(est, a_date, hz, P, n_paths=N_PATHS_BT,
                          seed=int(origin.strftime("%Y%m%d")))
        ends = [a_date] + list(hz)
        for kind, m in keys:
            rep = REP[m]
            arr = sim[{"new": {"cases": "new_c", "deaths": "new_d"},
                       "cum": {"cases": "cum_c", "deaths": "cum_d"}}[kind][m]]
            for h in range(4):
                if kind == "new":
                    s, e = ends[h], ends[h + 1]
                    o = (rep[e] - rep[s]) if (s in rep and e in rep and e <= LAST) else None
                else:
                    e = hz[h]
                    o = rep[e] if (e in rep and e <= LAST) else None
                if o is None or o <= 0:
                    continue
                col = arr[:, h]
                med = float(np.median(col))
                q = np.percentile(col, [5, 25, 75, 95])
                recs[(kind, m)].append(dict(h=h + 1, logerr=math.log(o / max(med, 1e-9)),
                                            in50=bool(q[1] <= o <= q[2]),
                                            in90=bool(q[0] <= o <= q[3])))
                if collect_pit:
                    pit[(kind, m)].append(float((col < o).mean() + 0.5 * (col == o).mean()))
    res = {}
    for k, r in recs.items():
        if not r:
            continue
        name = f"{k[1]}_{k[0]}"
        e = np.array([x["logerr"] for x in r])
        res[name] = dict(n=len(r), bias=float(e.mean()), mae=float(np.abs(e).mean()),
                         cov50=float(np.mean([x["in50"] for x in r])),
                         cov90=float(np.mean([x["in90"] for x in r])))
        res[name]["by_horizon"] = {
            str(h): dict(n=len([x for x in r if x["h"] == h]),
                         bias=float(np.mean([x["logerr"] for x in r if x["h"] == h])),
                         cov50=float(np.mean([x["in50"] for x in r if x["h"] == h])),
                         cov90=float(np.mean([x["in90"] for x in r if x["h"] == h])))
            for h in (1, 2, 3, 4) if any(x["h"] == h for x in r)}
        r34 = [x for x in r if x["h"] in (3, 4)]
        if r34:
            res[name]["bias_h34"] = float(np.mean([x["logerr"] for x in r34]))
        if collect_pit and pit[k]:
            res[name]["pit_deciles"] = list(
                np.histogram(pit[k], bins=10, range=(0, 1))[0].astype(int))
    return res


def with_(**kw):
    P = dict(nm.PARAMS); P.update(kw); return P


def live_medians(P):
    """The shipped-style medians at the LIVE anchor under P (30k paths, for columns)."""
    est = nm.estimate(LIVE_ROWS, LIVE_ANCHOR, P)
    sim = nm.simulate(est, LIVE_ANCHOR, LIVE_HZ, P, n_paths=60_000, seed=P["SEED"])
    return dict(L0=est["L0"], r0=est["r0"], rho=est["rho"],
                new_c=[int(round(float(np.median(sim["new_c"][:, h])))) for h in range(4)],
                new_d=[int(round(float(np.median(sim["new_d"][:, h])))) for h in range(4)],
                cum_c4=int(round(float(np.median(sim["cum_c"][:, 3])))),
                cum_d4=int(round(float(np.median(sim["cum_d"][:, 3])))))


def show(tag, r):
    c, dn, cc, dc = (r["cases_new"], r["deaths_new"], r["cases_cum"], r["deaths_cum"])
    print(f"  {tag:34s} C bias {c['bias']:+.4f} MAE {c['mae']:.4f} c50 {c['cov50']:.2f} "
          f"c90 {c['cov90']:.2f} | D bias {dn['bias']:+.4f} MAE {dn['mae']:.4f} "
          f"c50 {dn['cov50']:.2f} c90 {dn['cov90']:.2f} || cumC90 {cc['cov90']:.2f} "
          f"cumD90 {dc['cov90']:.2f}")


# ------------------------------------------------------------------------ C1
print("C1  headline at the SHIPPED block")
r1 = run(nm.PARAMS, collect_pit=True)
OUT["C1_headline"] = r1
show("SHIPPED", r1)
for k in ("cases_new", "deaths_new", "cases_cum", "deaths_cum"):
    print(f"    {k:12s} PIT {r1[k]['pit_deciles']}")
    print(f"    {k:12s} byh " + "  ".join(
        f"+{h}: bias {v['bias']:+.3f} c50 {v['cov50']:.2f} c90 {v['cov90']:.2f}"
        for h, v in r1[k]["by_horizon"].items()))

# ------------------------------------------------------------------------ C2
print("\nC2  baselines + matched-bias comparison")
brecs = {b: {"cases": [], "deaths": []} for b in ("B1", "B2", "B3")}
for origin in ORIGINS:
    fr = frame_at(origin)
    if fr is None:
        continue
    rows, a_date, ac, ad, hz = fr
    bl = nm.baselines(rows, a_date, hz)
    if bl is None:
        continue
    ends = [a_date] + list(hz)
    for m in ("cases", "deaths"):
        rep = REP[m]
        for h in range(4):
            s, e = ends[h], ends[h + 1]
            if not (s in rep and e in rep and e <= LAST):
                continue
            o = rep[e] - rep[s]
            if o <= 0:
                continue
            for b in ("B1", "B2", "B3"):
                brecs[b][m].append(math.log(o / max(bl[b][m][h], 1e-9)))
OUT["C2_baselines"] = {}
for b in ("B1", "B2", "B3"):
    OUT["C2_baselines"][b] = {}
    for m in ("cases", "deaths"):
        e = np.array(brecs[b][m])
        OUT["C2_baselines"][b][m] = dict(n=len(e), bias=float(e.mean()),
                                         mae=float(np.abs(e).mean()))
    print(f"  {b}  case bias {OUT['C2_baselines'][b]['cases']['bias']:+.4f}"
          f" MAE {OUT['C2_baselines'][b]['cases']['mae']:.4f}"
          f" | death bias {OUT['C2_baselines'][b]['deaths']['bias']:+.4f}"
          f" MAE {OUT['C2_baselines'][b]['deaths']['mae']:.4f}")
rm = run(with_(GROWTH_PERSISTENCE_WEIGHT=1.0, RHO_SHRINK_LONG=0.0))
OUT["C2_matched_bias_model"] = rm
print(f"  MODEL at matched bias (persist 1.0, s 0.0): "
      f"case bias {rm['cases_new']['bias']:+.4f} MAE {rm['cases_new']['mae']:.4f}"
      f" | death bias {rm['deaths_new']['bias']:+.4f} MAE {rm['deaths_new']['mae']:.4f}")
print(f"  MODEL as shipped:                            "
      f"case bias {r1['cases_new']['bias']:+.4f} MAE {r1['cases_new']['mae']:.4f}"
      f" | death bias {r1['deaths_new']['bias']:+.4f} MAE {r1['deaths_new']['mae']:.4f}")
# the baselines at the LIVE anchor
bl_live = nm.baselines(LIVE_ROWS, LIVE_ANCHOR, LIVE_HZ)
OUT["C2_live_baselines"] = {
    b: dict(new_cases=[int(round(x)) for x in v["cases"]],
            new_deaths=[int(round(x)) for x in v["deaths"]],
            cum_cases4=LA_C + int(round(sum(v["cases"]))),
            cum_deaths4=LA_D + int(round(sum(v["deaths"]))))
    for b, v in bl_live.items()}
print("  live baselines:", json.dumps(OUT["C2_live_baselines"]))

# ------------------------------------------------------------------------ C3
print("\nC3  DEATH_LEVEL_WINDOW_WEIGHTS at the shipped case level")
OUT["C3_death_level"] = {}
for label, dww in (("{7:1.0}", {7: 1.0}),
                   ("{7:.70,14:.30}  SHIPPED", {7: 0.70, 14: 0.30}),
                   ("{7:.55,14:.45} (prev round)", {7: 0.55, 14: 0.45}),
                   ("{14:1.0}", {14: 1.0}),
                   ("inherit case set", None)):
    r = run(with_(DEATH_LEVEL_WINDOW_WEIGHTS=dww))
    lm = live_medians(with_(DEATH_LEVEL_WINDOW_WEIGHTS=dww))
    OUT["C3_death_level"][label] = dict(score=r, live=lm)
    print(f"  {label:28s} D bias {r['deaths_new']['bias']:+.4f} MAE "
          f"{r['deaths_new']['mae']:.4f} c50 {r['deaths_new']['cov50']:.2f} | live rho "
          f"{lm['rho']:.4f} new_d {lm['new_d']} cum_d4 {lm['cum_d4']}")

# ------------------------------------------------------------------------ C4
print("\nC4  RHO_SHRINK_LONG at the shipped block")
OUT["C4_rho_shrink"] = {}
for s in (0.0, 0.15, 0.30, 0.45, 1.0):
    r = run(with_(RHO_SHRINK_LONG=s))
    lm = live_medians(with_(RHO_SHRINK_LONG=s))
    OUT["C4_rho_shrink"][str(s)] = dict(score=r, live=lm)
    print(f"  s={s:.2f}  D bias {r['deaths_new']['bias']:+.4f} MAE "
          f"{r['deaths_new']['mae']:.4f} | live rho {lm['rho']:.4f} "
          f"new_d {lm['new_d']} cum_d4 {lm['cum_d4']}")

# ------------------------------------------------------------------------ C5
print("\nC5  LEVEL_WINDOW_WEIGHTS at the shipped block")
OUT["C5_level_sets"] = {}
for label, wts in (("{7:1.0}", {7: 1.0}),
                   ("{7:.65,14:.25,21:.10}", {7: 0.65, 14: 0.25, 21: 0.10}),
                   ("{7:.50,14:.30,21:.20}  SHIPPED", {7: 0.50, 14: 0.30, 21: 0.20}),
                   ("prev {7:.35,14:.30,21:.20,28:.15}",
                    {7: 0.35, 14: 0.30, 21: 0.20, 28: 0.15}),
                   ("equal4", {7: 0.25, 14: 0.25, 21: 0.25, 28: 0.25}),
                   ("{14:1.0}", {14: 1.0})):
    r = run(with_(LEVEL_WINDOW_WEIGHTS=wts))
    lm = live_medians(with_(LEVEL_WINDOW_WEIGHTS=wts))
    OUT["C5_level_sets"][label] = dict(score=r, live=lm)
    print(f"  {label:34s} C bias {r['cases_new']['bias']:+.4f} MAE "
          f"{r['cases_new']['mae']:.4f} c50 {r['cases_new']['cov50']:.2f} | live L0 "
          f"{lm['L0']:.3f} new_c {lm['new_c']} cum_c4 {lm['cum_c4']}")

# ------------------------------------------------------------------------ C6
print("\nC6  GROWTH_WINDOW_WEIGHTS at the shipped block")
OUT["C6_growth_sets"] = {}
for label, wts in (
    ("SHIPPED {14,21,28@.12;35,42,49,56@.16}",
     {14: 0.12, 21: 0.12, 28: 0.12, 35: 0.16, 42: 0.16, 49: 0.16, 56: 0.16}),
    ("short_weighted {7,10,14,21,28}", {7: 0.2, 10: 0.2, 14: 0.2, 21: 0.2, 28: 0.2}),
    ("long_weighted {28..56}", {28: 0.2, 35: 0.2, 42: 0.2, 49: 0.2, 56: 0.2}),
    ("equal {14,21,28,42,56}", {14: 0.2, 21: 0.2, 28: 0.2, 42: 0.2, 56: 0.2}),
    ("medium {21,35,49}", {21: 1 / 3, 35: 1 / 3, 49: 1 / 3}),
    ("with 70/84", {14: 0.10, 21: 0.10, 28: 0.10, 35: 0.14, 42: 0.14, 49: 0.14,
                    56: 0.14, 70: 0.07, 84: 0.07})):
    r = run(with_(GROWTH_WINDOW_WEIGHTS=wts))
    lm = live_medians(with_(GROWTH_WINDOW_WEIGHTS=wts))
    OUT["C6_growth_sets"][label] = dict(score=r, live=lm)
    print(f"  {label:40s} C bias {r['cases_new']['bias']:+.4f} MAE "
          f"{r['cases_new']['mae']:.4f} | live r0 {lm['r0']:+.6f} "
          f"(x{math.exp(7*lm['r0']):.4f}/wk) new_c {lm['new_c']} cum_c4 {lm['cum_c4']}")

# ------------------------------------------------------------------------ C7
print("\nC7  REPORT_LAG")
OUT["C7_report_lag"] = {}
for lag in (2, 3, 4):
    r = run(nm.PARAMS, lag=lag)
    OUT["C7_report_lag"][str(lag)] = r
    show(f"REPORT_LAG {lag}", r)

p = os.path.join(HERE, "numbers_backtest_confirm_2026-11-10.json")
with open(p, "w") as f:
    json.dump(OUT, f, indent=1, default=str)
print("\nwrote", p)
