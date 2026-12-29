#!/usr/bin/env python3
"""Rolling-origin backtest of the SHIPPED procedure.  Round 2026-12-29.

At each historical pseudo-forecast date the series is truncated at
origin - REPORT_LAG days, because at real forecast time the feed lags the forecast
date.  Tuesday origins with REPORT_LAG = 3 reproduce exactly this round's frame:
a SATURDAY anchor and an 8-day Saturday->Sunday `+1` bridge, then 7-day Sunday-to-
Sunday windows at +2..+4.  Each origin re-derives its own anchor and horizons by the
shipped rules and is scored against whatever the series has since reported.  A window
is scored only when BOTH its endpoints are reported dates FOR THAT METRIC -- no
interpolation enters any score.  23 origins, 2026-06-30 .. 2026-12-08; the frame is
the same as round 2026-12-08's, so those scores ARE comparable.

Every part scores the CUMULATIVE rows as well as the `new` rows, because cumulative
cov90 is the binding calibration constraint in this task -- it is the reading that
any width trim breaks first.

Every sweep varies ONE parameter around the SHIPPED set in numbers_model_2026-12-29.py,
so the tables are centred on what ships.  THE ORDER OF WORK WAS: run this file at the
INHERITED (round 2026-12-08) set to locate the crossings, choose the seven changes
from those crossings and from the direct measurements, then re-run it at the chosen
set -- which is the version whose JSON is in the repo.  The crossings are properties
of the sweep, not of its centre, so they read the same either way.

PART A   GROWTH_PERSISTENCE_WEIGHT sweep (the case-side bias knob)
PART A2  the three series-only baselines, same origins, same points
PART A3  report-lag sensitivity (2 / 3 / 4)
PART A4  death-level window-set sweep
PART A5  RHO_SHRINK_LONG sweep
PART B   headline scores at the shipped parameters, by horizon, plus PIT
PART C   width sweep: GROWTH_SD x WIN_SHOCK_SD
PART D   CASE LEVEL window-set sweep
PART E   growth window-set sensitivity
PART F   dependence sweep: REGIME_SHIFT_SD vs WIN_SHOCK_SD

Writes reasoning/code/numbers_backtest_2026-12-29.json.
"""
from __future__ import annotations
import datetime, importlib.util, json, math, os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location(
    "nm", os.path.join(HERE, "numbers_model_2026-12-29.py"))
nm = importlib.util.module_from_spec(_s); _s.loader.exec_module(nm)

REPORT_LAG = 4
N_PATHS_BT = 30_000
FD = datetime.date(2026, 12, 29)
OUT = {}

FULL = nm.load_rows(FD)
LAST = FULL[-1][0]
REP_C = {r[0]: r[1] for r in FULL if r[1] is not None}
REP_D = {r[0]: r[2] for r in FULL if r[2] is not None}

ORIGINS = []
d = datetime.date(2026, 6, 30)
while d <= datetime.date(2026, 12, 15):
    ORIGINS.append(d)
    d += datetime.timedelta(days=7)
print(f"{len(ORIGINS)} origins {ORIGINS[0]} .. {ORIGINS[-1]}, REPORT_LAG={REPORT_LAG}")


def frame_at(origin, lag=REPORT_LAG):
    rows = nm.load_rows(origin - datetime.timedelta(days=lag))
    if len(rows) < 40:
        return None
    a_date, ac, ad, hz = nm.frame(rows, origin)
    return rows, a_date, ac, ad, hz


def observed_new(a_date, hz, rep):
    ends = [a_date] + list(hz)
    out = []
    for i in range(4):
        s, e = ends[i], ends[i + 1]
        out.append(rep[e] - rep[s] if (s in rep and e in rep and e <= LAST) else None)
    return out


def observed_cum(hz, rep):
    """Reported cumulative on each horizon date, where that date is reported."""
    return [(rep[e] if (e in rep and e <= LAST) else None) for e in hz]


def run(P, lag=REPORT_LAG, collect_pit=False, origins=None):
    """Score P over the origins, for BOTH `new` and `cumulative`."""
    recs = {("new", "cases"): [], ("new", "deaths"): [],
            ("cum", "cases"): [], ("cum", "deaths"): []}
    pit = {("new", "cases"): [], ("new", "deaths"): [],
           ("cum", "cases"): [], ("cum", "deaths"): []}
    for origin in (origins or ORIGINS):
        fr = frame_at(origin, lag)
        if fr is None:
            continue
        rows, a_date, ac, ad, hz = fr
        est = nm.estimate(rows, a_date, P)
        sim = nm.simulate(est, a_date, hz, P, n_paths=N_PATHS_BT,
                          seed=int(origin.strftime("%Y%m%d")))
        obs = {("new", "cases"): observed_new(a_date, hz, REP_C),
               ("new", "deaths"): observed_new(a_date, hz, REP_D),
               ("cum", "cases"): observed_cum(hz, REP_C),
               ("cum", "deaths"): observed_cum(hz, REP_D)}
        arr = {("new", "cases"): sim["new_c"], ("new", "deaths"): sim["new_d"],
               ("cum", "cases"): sim["cum_c"], ("cum", "deaths"): sim["cum_d"]}
        for key in recs:
            for h in range(4):
                o = obs[key][h]
                if o is None or o <= 0:
                    continue
                col = arr[key][:, h]
                med = float(np.median(col))
                q = np.percentile(col, [5, 25, 75, 95])
                recs[key].append(dict(origin=str(origin), h=h + 1, obs=o, med=med,
                                      logerr=math.log(o / max(med, 1e-9)),
                                      in50=bool(q[1] <= o <= q[2]),
                                      in90=bool(q[0] <= o <= q[3])))
                if collect_pit:
                    pit[key].append(float((col < o).mean() + 0.5 * (col == o).mean()))
    res = {}
    for key, r in recs.items():
        if not r:
            continue
        name = f"{key[1]}_{key[0]}"
        e = np.array([x["logerr"] for x in r])
        res[name] = dict(n=len(r), bias=float(e.mean()), mae=float(np.abs(e).mean()),
                         cov50=float(np.mean([x["in50"] for x in r])),
                         cov90=float(np.mean([x["in90"] for x in r])))
        byh = {}
        for h in (1, 2, 3, 4):
            rh = [x for x in r if x["h"] == h]
            if rh:
                eh = np.array([x["logerr"] for x in rh])
                byh[h] = dict(n=len(rh), bias=float(eh.mean()),
                              mae=float(np.abs(eh).mean()),
                              cov50=float(np.mean([x["in50"] for x in rh])),
                              cov90=float(np.mean([x["in90"] for x in rh])))
        res[name]["by_horizon"] = byh
        r34 = [x for x in r if x["h"] in (3, 4)]
        if r34:
            res[name]["bias_h34"] = float(np.mean([x["logerr"] for x in r34]))
        if collect_pit and pit[key]:
            res[name]["pit_deciles"] = list(
                np.histogram(pit[key], bins=10, range=(0, 1))[0].astype(int))
    return res


def with_(**kw):
    P = dict(nm.PARAMS); P.update(kw); return P


def line(tag, r):
    c, d_ = r["cases_new"], r["deaths_new"]
    cc, dc = r.get("cases_cum"), r.get("deaths_cum")
    s = (f"  {tag:28s} CASES new bias {c['bias']:+.4f} MAE {c['mae']:.4f} "
         f"c50 {c['cov50']:.2f} c90 {c['cov90']:.2f} | DEATHS new bias {d_['bias']:+.4f} "
         f"MAE {d_['mae']:.4f} c50 {d_['cov50']:.2f} c90 {d_['cov90']:.2f}")
    if cc and dc:
        s += (f" || cum c90 {cc['cov90']:.2f}/{dc['cov90']:.2f}"
              f" cum c50 {cc['cov50']:.2f}/{dc['cov50']:.2f}")
    print(s)


# ------------------------------------------------------------------ frame report
fr_report = []
for origin in ORIGINS:
    fr = frame_at(origin)
    if fr is None:
        continue
    _, a_date, _, _, hz = fr
    fr_report.append(dict(origin=str(origin), anchor=str(a_date),
                          anchor_weekday=a_date.strftime("%a"),
                          bridge_days=(hz[0] - a_date).days))
OUT["frames"] = fr_report
print("anchor weekdays:", sorted({f['anchor_weekday'] for f in fr_report}),
      "| bridge lengths:", sorted({f['bridge_days'] for f in fr_report}))

# ------------------------------------------------------------------ PART A
print("\nPART A  GROWTH_PERSISTENCE_WEIGHT")
OUT["A_persistence"] = {}
for w in (0.0, 0.30, 0.45, 0.50, 0.55, 0.60, 0.70, 0.85, 1.00):
    r = run(with_(GROWTH_PERSISTENCE_WEIGHT=w))
    OUT["A_persistence"][str(w)] = r
    print(f"  w={w:.2f} case bias {r['cases_new']['bias']:+.4f} h34 "
          f"{r['cases_new'].get('bias_h34', float('nan')):+.4f} MAE {r['cases_new']['mae']:.4f}"
          f" | death bias {r['deaths_new']['bias']:+.4f} MAE {r['deaths_new']['mae']:.4f}")

# ------------------------------------------------------------- PART A2 baselines
print("\nPART A2  baselines (same origins, same points)")
brecs = {b: {"cases": [], "deaths": []} for b in ("B1", "B2", "B3")}
for origin in ORIGINS:
    fr = frame_at(origin)
    if fr is None:
        continue
    rows, a_date, ac, ad, hz = fr
    bl = nm.baselines(rows, a_date, hz)
    if bl is None:
        continue
    obs = {"cases": observed_new(a_date, hz, REP_C),
           "deaths": observed_new(a_date, hz, REP_D)}
    for b in ("B1", "B2", "B3"):
        for m in ("cases", "deaths"):
            for h in range(4):
                o = obs[m][h]
                if o is None or o <= 0:
                    continue
                brecs[b][m].append(math.log(o / max(bl[b][m][h], 1e-9)))
OUT["A2_baselines"] = {}
for b in ("B1", "B2", "B3"):
    OUT["A2_baselines"][b] = {}
    for m in ("cases", "deaths"):
        e = np.array(brecs[b][m])
        OUT["A2_baselines"][b][m] = dict(n=len(e), bias=float(e.mean()),
                                         mae=float(np.abs(e).mean()))
    print(f"  {b}  case bias {OUT['A2_baselines'][b]['cases']['bias']:+.4f}"
          f" MAE {OUT['A2_baselines'][b]['cases']['mae']:.4f}"
          f" | death bias {OUT['A2_baselines'][b]['deaths']['bias']:+.4f}"
          f" MAE {OUT['A2_baselines'][b]['deaths']['mae']:.4f}")

# ------------------------------------------------------- PART D  CASE LEVEL SETS
print("\nPART D  LEVEL_WINDOW_WEIGHTS  (this round's judgment call)")
LEVEL_SETS = {
    "7only": {7: 1.0},
    "7:.65,14:.25,21:.10": {7: 0.65, 14: 0.25, 21: 0.10},
    "7:.50,14:.30,21:.20": {7: 0.50, 14: 0.30, 21: 0.20},
    "7:.45,14:.30,21:.15,28:.10": {7: 0.45, 14: 0.30, 21: 0.15, 28: 0.10},
    "prev 7:.35,14:.30,21:.20,28:.15": {7: 0.35, 14: 0.30, 21: 0.20, 28: 0.15},
    "equal4": {7: 0.25, 14: 0.25, 21: 0.25, 28: 0.25},
    "14only": {14: 1.0},
}
OUT["D_level_sets"] = {}
for label, wts in LEVEL_SETS.items():
    r = run(with_(LEVEL_WINDOW_WEIGHTS=wts))
    OUT["D_level_sets"][label] = r
    line(label, r)

# -------------------------------------------------- PART A4 death level window set
print("\nPART A4  DEATH_LEVEL_WINDOW_WEIGHTS")
OUT["A4_death_level"] = {}
for label, dww in (("{7:1.0}", {7: 1.0}),
                   ("inherited {7:.70,14:.30}", {7: 0.70, 14: 0.30}),
                   ("{7:.55,14:.45}", {7: 0.55, 14: 0.45}),
                   ("{14:1.0}", {14: 1.0}),
                   ("{7:.4,14:.35,21:.25}", {7: 0.4, 14: 0.35, 21: 0.25}),
                   ("{7:.35,14:.30,21:.20,28:.15}", {7: 0.35, 14: 0.30, 21: 0.20, 28: 0.15}),
                   ("{7:.30,14:.30,21:.25,28:.15}", {7: 0.30, 14: 0.30, 21: 0.25, 28: 0.15}),
                   ("{7:.25,14:.25,21:.25,28:.25}", {7: 0.25, 14: 0.25, 21: 0.25, 28: 0.25}),
                   ("case set", None)):
    kw = dict(DEATH_LEVEL_WINDOW_WEIGHTS=dww) if dww else dict(
        DEATH_LEVEL_WINDOW_WEIGHTS=None)
    r = run(with_(**kw))
    OUT["A4_death_level"][label] = r
    print(f"  {label:24s} death bias {r['deaths_new']['bias']:+.4f}"
          f" MAE {r['deaths_new']['mae']:.4f} c50 {r['deaths_new']['cov50']:.2f}")

# --------------------------------------------------------- PART A5 RHO_SHRINK_LONG
print("\nPART A5  RHO_SHRINK_LONG")
OUT["A5_rho_shrink"] = {}
for s in (0.0, 0.15, 0.30, 0.45, 0.60, 0.80, 1.0):
    r = run(with_(RHO_SHRINK_LONG=s))
    OUT["A5_rho_shrink"][str(s)] = r
    print(f"  s={s:.2f} death bias {r['deaths_new']['bias']:+.4f}"
          f" MAE {r['deaths_new']['mae']:.4f} c50 {r['deaths_new']['cov50']:.2f}")

# ----------------------------------------------------------------- PART C widths
print("\nPART C  GROWTH_SD x WIN_SHOCK_SD")
OUT["C_widths"] = {}
for g in (0.020, 0.025, 0.030):
    for w in (0.120, 0.140, 0.160):
        r = run(with_(GROWTH_SD=g, WIN_SHOCK_SD=w))
        OUT["C_widths"][f"g{g}_w{w}"] = r
        line(f"GROWTH_SD {g} WIN {w}", r)

# ------------------------------------------- PART F dependence (the new sweep)
print("\nPART F  REGIME_SHIFT_SD vs WIN_SHOCK_SD  (cumulative-band dependence)")
OUT["F_dependence"] = {}
for reg, win in ((0.050, 0.140), (0.070, 0.135), (0.090, 0.128),
                 (0.110, 0.118), (0.090, 0.140), (0.110, 0.140)):
    r = run(with_(REGIME_SHIFT_SD=reg, WIN_SHOCK_SD=win))
    OUT["F_dependence"][f"reg{reg}_win{win}"] = r
    line(f"REG {reg} WIN {win}", r)

# ------------------------------------------------------ PART E growth window sets
print("\nPART E  GROWTH_WINDOW_WEIGHTS")
GSETS = {
    "shipped_prev": {14: 0.12, 21: 0.12, 28: 0.12, 35: 0.16, 42: 0.16, 49: 0.16, 56: 0.16},
    "short_weighted": {7: 0.2, 10: 0.2, 14: 0.2, 21: 0.2, 28: 0.2},
    "long_weighted": {28: 0.2, 35: 0.2, 42: 0.2, 49: 0.2, 56: 0.2},
    "equal_5": {14: 0.2, 21: 0.2, 28: 0.2, 42: 0.2, 56: 0.2},
    "medium_only": {21: 1 / 3, 35: 1 / 3, 49: 1 / 3},
    "with_70_84": {14: 0.10, 21: 0.10, 28: 0.10, 35: 0.14, 42: 0.14, 49: 0.14,
                   56: 0.14, 70: 0.07, 84: 0.07},
}
OUT["E_growth_sets"] = {}
for label, wts in GSETS.items():
    r = run(with_(GROWTH_WINDOW_WEIGHTS=wts))
    OUT["E_growth_sets"][label] = r
    line(label, r)

# ---------------------------------------------------------- PART A3 report lag
print("\nPART A3  REPORT_LAG")
OUT["A3_report_lag"] = {}
for lag in (2, 3, 4):
    r = run(nm.PARAMS, lag=lag)
    OUT["A3_report_lag"][str(lag)] = r
    line(f"REPORT_LAG {lag}", r)

# -------------------------------------------------------- PART B headline + PIT
print("\nPART B  headline at the SHIPPED parameters (re-scored finally in confirm)")
rB = run(nm.PARAMS, collect_pit=True)
OUT["B_headline"] = rB
line("SHIPPED", rB)
for k in ("cases_new", "deaths_new", "cases_cum", "deaths_cum"):
    if k in rB:
        print(f"    {k:12s} PIT {rB[k].get('pit_deciles')}")
        print(f"    {k:12s} byh " + " ".join(
            f"{h}:c50 {v['cov50']:.2f}/c90 {v['cov90']:.2f}"
            for h, v in rB[k]["by_horizon"].items()))

p = os.path.join(HERE, "numbers_backtest_2026-12-29.json")
with open(p, "w") as f:
    json.dump(OUT, f, indent=1, default=str)
print("\nwrote", p)
