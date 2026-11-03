#!/usr/bin/env python3
"""Re-score the FINAL, SHIPPED parameter block.  Round 2026-11-03.

Stages 1 and 2 each ran while the block was still moving, so this script re-measures
everything the reasoning file quotes against the block that actually ships:

  C1  headline scores, by horizon, with PIT deciles
  C2  the three series-only baselines over the SAME origins and points, plus the
      MATCHED-BIAS comparison with B1 (the model run at GROWTH_PERSISTENCE_WEIGHT = 1,
      which is the configuration whose bias is closest to B1's, so the MAE difference
      is read at comparable bias rather than across a bias gap)
  C3  the death-level window-set column at the shipped widths and shrinkage
  C4  the RHO_SHRINK_LONG column at the shipped widths
  C5  the growth window-set column at the shipped settings
  C6  report-lag 2/3/4 sensitivity

Writes reasoning/code/numbers_confirm_2026-11-03.json.
"""
from __future__ import annotations
import datetime, importlib.util, json, math, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location("nm", os.path.join(HERE, "numbers_model_2026-11-03.py"))
nm = importlib.util.module_from_spec(_s); _s.loader.exec_module(nm)

N_PATHS_BT = 30_000
FD = datetime.date(2026, 11, 3)
FULL = nm.load_rows(FD)
LAST = FULL[-1][0]
REP_C = {r[0]: r[1] for r in FULL if r[1] is not None}
REP_D = {r[0]: r[2] for r in FULL if r[2] is not None}

ORIGINS = []
d = datetime.date(2026, 6, 30)
while d <= datetime.date(2026, 10, 27):
    ORIGINS.append(d); d += datetime.timedelta(days=7)

_C = {}


def frame_at(origin, lag=3):
    key = (origin, lag)
    if key not in _C:
        rows = nm.load_rows(origin - datetime.timedelta(days=lag))
        _C[key] = (rows,) + nm.frame(rows, origin)
    return _C[key]


def observed_new(a_date, hz, rep):
    ends = [a_date] + list(hz)
    return [rep[e] - rep[s] if (s in rep and e in rep and e <= LAST) else None
            for s, e in zip(ends[:4], ends[1:])]


def run(P, lag=3, pit=False):
    recs = {"cases": [], "deaths": []}
    pits = {"cases": [], "deaths": []}
    for origin in ORIGINS:
        rows, a_date, ac, ad, hz = frame_at(origin, lag)
        est = nm.estimate(rows, a_date, P)
        sim = nm.simulate(est, a_date, hz, P, n_paths=N_PATHS_BT,
                          seed=int(origin.strftime("%Y%m%d")))
        obs = {"cases": observed_new(a_date, hz, REP_C),
               "deaths": observed_new(a_date, hz, REP_D)}
        arr = {"cases": sim["new_c"], "deaths": sim["new_d"]}
        for m in ("cases", "deaths"):
            for h in range(4):
                o = obs[m][h]
                if o is None or o <= 0:
                    continue
                col = arr[m][:, h]
                med = float(np.median(col))
                q = np.percentile(col, [5, 25, 75, 95])
                recs[m].append(dict(h=h + 1, logerr=math.log(o / max(med, 1e-9)),
                                    in50=bool(q[1] <= o <= q[2]),
                                    in90=bool(q[0] <= o <= q[3])))
                if pit:
                    pits[m].append(float((col < o).mean() + 0.5 * (col == o).mean()))
    res = {}
    for m in ("cases", "deaths"):
        r = recs[m]
        e = np.array([x["logerr"] for x in r])
        res[m] = dict(n=len(r), bias=float(e.mean()), mae=float(np.abs(e).mean()),
                      cov50=float(np.mean([x["in50"] for x in r])),
                      cov90=float(np.mean([x["in90"] for x in r])),
                      bias_h34=float(np.mean([x["logerr"] for x in r if x["h"] in (3, 4)])),
                      by_horizon={h: dict(
                          n=len([x for x in r if x["h"] == h]),
                          bias=float(np.mean([x["logerr"] for x in r if x["h"] == h])),
                          mae=float(np.mean([abs(x["logerr"]) for x in r if x["h"] == h])),
                          cov50=float(np.mean([x["in50"] for x in r if x["h"] == h])),
                          cov90=float(np.mean([x["in90"] for x in r if x["h"] == h])))
                          for h in (1, 2, 3, 4)})
        if pit:
            res[m]["pit_deciles"] = [int(x) for x in
                                     np.histogram(pits[m], bins=10, range=(0, 1))[0]]
    return res


def with_(**kw):
    P = dict(nm.PARAMS); P.update(kw); return P


OUT = {"shipped_params": {k: (v if not isinstance(v, dict) else
                              {str(a): b for a, b in v.items()})
                          for k, v in nm.PARAMS.items()}}

print("C1  SHIPPED parameter block")
r = run(dict(nm.PARAMS), pit=True)
OUT["C1_shipped"] = r
for m in ("cases", "deaths"):
    v = r[m]
    print(f"  {m:7s} n={v['n']}  bias {v['bias']:+.4f}  h34 {v['bias_h34']:+.4f}"
          f"  MAE {v['mae']:.4f}  cov50 {v['cov50']:.2f}  cov90 {v['cov90']:.2f}")
    print(f"          PIT {v['pit_deciles']}")
    print("          by hz bias", {h: round(x['bias'], 3) for h, x in v["by_horizon"].items()},
          "cov50", {h: round(x['cov50'], 2) for h, x in v["by_horizon"].items()},
          "cov90", {h: round(x['cov90'], 2) for h, x in v["by_horizon"].items()})

print("\nC2  baselines over the same origins and points")
brecs = {b: {"cases": [], "deaths": []} for b in ("B1", "B2", "B3")}
for origin in ORIGINS:
    rows, a_date, ac, ad, hz = frame_at(origin)
    bl = nm.baselines(rows, a_date, hz)
    obs = {"cases": observed_new(a_date, hz, REP_C),
           "deaths": observed_new(a_date, hz, REP_D)}
    for b in ("B1", "B2", "B3"):
        for m in ("cases", "deaths"):
            for h in range(4):
                o = obs[m][h]
                if o is None or o <= 0:
                    continue
                brecs[b][m].append(math.log(o / max(bl[b][m][h], 1e-9)))
OUT["C2_baselines"] = {}
for b in ("B1", "B2", "B3"):
    OUT["C2_baselines"][b] = {}
    for m in ("cases", "deaths"):
        e = np.array(brecs[b][m])
        h34 = np.array(brecs[b][m][2::4] + brecs[b][m][3::4]) if len(e) > 3 else e
        OUT["C2_baselines"][b][m] = dict(n=len(e), bias=float(e.mean()),
                                         mae=float(np.abs(e).mean()))
    print(f"  {b}  cases bias {OUT['C2_baselines'][b]['cases']['bias']:+.4f}"
          f" MAE {OUT['C2_baselines'][b]['cases']['mae']:.4f}"
          f" | deaths bias {OUT['C2_baselines'][b]['deaths']['bias']:+.4f}"
          f" MAE {OUT['C2_baselines'][b]['deaths']['mae']:.4f}")

print("  matched-bias comparison with B1 (model at GROWTH_PERSISTENCE_WEIGHT = 1.00):")
rm = run(with_(GROWTH_PERSISTENCE_WEIGHT=1.0, RHO_SHRINK_LONG=0.0))
OUT["C2_matched_bias_model"] = rm
for m in ("cases", "deaths"):
    print(f"    model@persist1,s0 {m:7s} bias {rm[m]['bias']:+.4f} MAE {rm[m]['mae']:.4f}"
          f"  vs B1 bias {OUT['C2_baselines']['B1'][m]['bias']:+.4f}"
          f" MAE {OUT['C2_baselines']['B1'][m]['mae']:.4f}")

print("\nC3  DEATH_LEVEL_WINDOW_WEIGHTS at shipped widths/shrinkage")
OUT["C3_death_level"] = {}
for label, dww in (("{7:1.0}", {7: 1.0}),
                   ("shipped {7:.55,14:.45}", {7: 0.55, 14: 0.45}),
                   ("{14:1.0}", {14: 1.0}),
                   ("{7:.4,14:.35,21:.25}", {7: 0.4, 14: 0.35, 21: 0.25}),
                   ("case set", {7: 0.35, 14: 0.30, 21: 0.20, 28: 0.15})):
    rr = run(with_(DEATH_LEVEL_WINDOW_WEIGHTS=dww))
    est = nm.estimate(FULL, FULL[-1][0], with_(DEATH_LEVEL_WINDOW_WEIGHTS=dww))
    OUT["C3_death_level"][label] = dict(result=rr, rho_live=est["rho"],
                                        rho_short_live=est["rho_short"])
    print(f"  {label:24s} death bias {rr['deaths']['bias']:+.4f} MAE {rr['deaths']['mae']:.4f}"
          f" cov50 {rr['deaths']['cov50']:.2f} cov90 {rr['deaths']['cov90']:.2f}"
          f" | live rho {est['rho']:.4f}")

print("\nC4  RHO_SHRINK_LONG at shipped widths")
OUT["C4_shrink"] = {}
for s in (0.0, 0.15, 0.30, 0.45, 0.60, 1.0):
    rr = run(with_(RHO_SHRINK_LONG=s))
    est = nm.estimate(FULL, FULL[-1][0], with_(RHO_SHRINK_LONG=s))
    OUT["C4_shrink"][s] = dict(result=rr, rho_live=est["rho"],
                               deaths_per_week=est["rho"] * est["L0"] * 7)
    print(f"  {s:.2f}  death bias {rr['deaths']['bias']:+.4f} MAE {rr['deaths']['mae']:.4f}"
          f" cov50 {rr['deaths']['cov50']:.2f} | live rho {est['rho']:.4f}"
          f"  central deaths/week {est['rho'] * est['L0'] * 7:.1f}")

print("\nC5  growth window sets at shipped settings")
SETS = {
    "shipped {14,21,28@.12; 35,42,49,56@.16}": {14: .12, 21: .12, 28: .12, 35: .16,
                                                42: .16, 49: .16, 56: .16},
    "short {7,10,14,21,28}": {7: .2, 10: .2, 14: .2, 21: .2, 28: .2},
    "long {28,35,42,49,56}": {28: .2, 35: .2, 42: .2, 49: .2, 56: .2},
    "equal {14,21,28,42,56}": {14: .2, 21: .2, 28: .2, 42: .2, 56: .2},
    "medium {21,35,49}": {21: 1/3, 35: 1/3, 49: 1/3},
    "prior round {14,21,28@.12;35,42,49,56@.16}": {14: .12, 21: .12, 28: .12, 35: .16,
                                                   42: .16, 49: .16, 56: .16},
    "with 70": {14: .1, 21: .1, 28: .1, 35: .13, 42: .13, 49: .13, 56: .155, 70: .155},
}
OUT["C5_growth_sets"] = {}
for label, ws in SETS.items():
    rr = run(with_(GROWTH_WINDOW_WEIGHTS=ws))
    P2 = with_(GROWTH_WINDOW_WEIGHTS=ws)
    est = nm.estimate(FULL, FULL[-1][0], P2)
    sim = nm.simulate(est, FULL[-1][0],
                      nm.frame(FULL, FD)[3], P2, n_paths=40_000, seed=20261103)
    OUT["C5_growth_sets"][label] = dict(
        result=rr, r_fit=est["r_fit"], weekly=math.exp(7 * est["r_fit"]),
        new_cases=[float(np.median(sim["new_c"][:, h])) for h in range(4)],
        cum4=float(np.median(sim["cum_c"][:, 3])))
    v = OUT["C5_growth_sets"][label]
    print(f"  {label:42s} r_fit {est['r_fit']:+.5f} x{v['weekly']:.4f}/wk"
          f"  new {[round(x) for x in v['new_cases']]}  +4cum {v['cum4']:.0f}"
          f"  bias {rr['cases']['bias']:+.4f} MAE {rr['cases']['mae']:.4f}")

print("\nC6  report-lag sensitivity")
OUT["C6_lag"] = {}
for lag in (2, 3, 4):
    rr = run(dict(nm.PARAMS), lag=lag)
    wd = sorted({frame_at(o, lag)[1].strftime("%a") for o in ORIGINS})
    br = sorted({(frame_at(o, lag)[4][0] - frame_at(o, lag)[1]).days for o in ORIGINS})
    OUT["C6_lag"][lag] = dict(result=rr, weekdays=wd, bridges=br)
    print(f"  lag {lag} ({'/'.join(wd)}, bridge {br}): "
          f"cases {rr['cases']['bias']:+.3f}/{rr['cases']['mae']:.3f}/"
          f"{rr['cases']['cov50']:.2f}/{rr['cases']['cov90']:.2f}  "
          f"deaths {rr['deaths']['bias']:+.3f}/{rr['deaths']['mae']:.3f}/"
          f"{rr['deaths']['cov50']:.2f}/{rr['deaths']['cov90']:.2f}")

p = os.path.join(HERE, "numbers_backtest_confirm_2026-11-03.json")
with open(p, "w") as f:
    json.dump(OUT, f, indent=1, default=str)
print("\nwrote", p)
