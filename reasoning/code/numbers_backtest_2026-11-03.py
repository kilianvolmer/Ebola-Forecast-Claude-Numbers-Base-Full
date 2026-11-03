#!/usr/bin/env python3
"""Rolling-origin backtest of the SHIPPED procedure.  Round 2026-11-03.

At each historical pseudo-forecast date the series is truncated at
origin - REPORT_LAG days, because at real forecast time the feed lags the forecast
date.  Tuesday origins with REPORT_LAG = 3 reproduce exactly this round's frame:
a SATURDAY anchor and an 8-day Saturday->Sunday `+1` bridge, then 7-day Sunday-to-Sunday
windows at +2..+4.  Each origin re-derives its own anchor and horizons by the shipped
rules and is scored against whatever the series has since reported.  A window is scored
only when BOTH its endpoints are reported dates FOR THAT METRIC -- no interpolation
enters any score.

PART A   persistence-weight sweep (the case-side bias knob)
PART A2  the three series-only baselines, same origins, same points
PART A3  report-lag sensitivity (2 / 3 / 4)
PART A4  death-level window-set sweep
PART A5  RHO_SHRINK_LONG sweep
PART B   headline scores at the shipped parameters, by horizon, plus PIT
PART C   width sweep: GROWTH_SD x WIN_SHOCK_SD
PART D   LEVEL_LOGSD / REGIME_SHIFT_SD sensitivity
PART E   growth window-set sensitivity

Writes reasoning/code/numbers_backtest_2026-11-03.json.
"""
from __future__ import annotations
import datetime, importlib.util, json, math, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location("nm", os.path.join(HERE, "numbers_model_2026-11-03.py"))
nm = importlib.util.module_from_spec(_s); _s.loader.exec_module(nm)

REPORT_LAG = 3
N_PATHS_BT = 30_000
FD = datetime.date(2026, 11, 3)
OUT = {}

FULL = nm.load_rows(FD)
LAST = FULL[-1][0]
# reported value lookups per metric, with NO interpolation -- scoring only
REP_C = {r[0]: r[1] for r in FULL if r[1] is not None}
REP_D = {r[0]: r[2] for r in FULL if r[2] is not None}

ORIGINS = []
d = datetime.date(2026, 6, 30)
while d <= datetime.date(2026, 10, 27):
    ORIGINS.append(d)
    d += datetime.timedelta(days=7)
print(f"{len(ORIGINS)} origins {ORIGINS[0]} .. {ORIGINS[-1]}, REPORT_LAG={REPORT_LAG}")


def frame_at(origin, lag=REPORT_LAG):
    rows = nm.load_rows(origin - datetime.timedelta(days=lag))
    if len(rows) < 40:
        return None
    a_date, ac, ad, hz = nm.frame(rows, origin)
    return rows, a_date, ac, ad, hz


def observed_new(a_date, hz, metric_rep):
    """Reported increments over the four windows; None where an endpoint is unreported."""
    ends = [a_date] + list(hz)
    out = []
    for i in range(4):
        s, e = ends[i], ends[i + 1]
        if s in metric_rep and e in metric_rep and e <= LAST:
            out.append(metric_rep[e] - metric_rep[s])
        else:
            out.append(None)
    return out


def run(P, lag=REPORT_LAG, collect_pit=False, origins=None):
    """Score P over the origins.  Returns per-metric bias/MAE/coverage + PIT."""
    recs = {"cases": [], "deaths": []}
    pit = {"cases": [], "deaths": []}
    for origin in (origins or ORIGINS):
        fr = frame_at(origin, lag)
        if fr is None:
            continue
        rows, a_date, ac, ad, hz = fr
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
                recs[m].append(dict(
                    origin=str(origin), h=h + 1, obs=o, med=med,
                    logerr=math.log(o / max(med, 1e-9)),
                    in50=bool(q[1] <= o <= q[2]), in90=bool(q[0] <= o <= q[3])))
                if collect_pit:
                    pit[m].append(float((col < o).mean() + 0.5 * (col == o).mean()))
    res = {}
    for m in ("cases", "deaths"):
        r = recs[m]
        if not r:
            continue
        e = np.array([x["logerr"] for x in r])
        res[m] = dict(n=len(r), bias=float(e.mean()), mae=float(np.abs(e).mean()),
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
        res[m]["by_horizon"] = byh
        r34 = [x for x in r if x["h"] in (3, 4)]
        if r34:
            res[m]["bias_h34"] = float(np.mean([x["logerr"] for x in r34]))
        if collect_pit and pit[m]:
            res[m]["pit_deciles"] = list(np.histogram(pit[m], bins=10, range=(0, 1))[0].astype(int))
    return res


def with_(**kw):
    P = dict(nm.PARAMS); P.update(kw); return P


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
print("anchor weekdays:", sorted({f["anchor_weekday"] for f in fr_report}),
      "| bridge lengths:", sorted({f["bridge_days"] for f in fr_report}))

# ------------------------------------------------------------------ PART A
print("\nPART A  GROWTH_PERSISTENCE_WEIGHT")
OUT["A_persistence"] = {}
for w in (0.0, 0.30, 0.45, 0.50, 0.55, 0.60, 0.70, 1.00):
    r = run(with_(GROWTH_PERSISTENCE_WEIGHT=w))
    OUT["A_persistence"][w] = r
    print(f"  {w:.2f}  case bias {r['cases']['bias']:+.4f}  h34 {r['cases'].get('bias_h34', float('nan')):+.4f}"
          f"  MAE {r['cases']['mae']:.4f} | death bias {r['deaths']['bias']:+.4f}"
          f"  MAE {r['deaths']['mae']:.4f}")

# ------------------------------------------------------------------ PART A2 baselines
print("\nPART A2  baselines")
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
                pred = max(bl[b][m][h], 1e-9)
                brecs[b][m].append(math.log(o / pred))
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

# ------------------------------------------------------------------ PART A4 death level
print("\nPART A4  DEATH_LEVEL_WINDOW_WEIGHTS")
OUT["A4_death_level"] = {}
for label, dww in (("{7:1.0}", {7: 1.0}),
                   ("{7:.55,14:.45}", {7: 0.55, 14: 0.45}),
                   ("{14:1.0}", {14: 1.0}),
                   ("{7:.4,14:.35,21:.25}", {7: 0.4, 14: 0.35, 21: 0.25}),
                   ("case set", {7: 0.35, 14: 0.30, 21: 0.20, 28: 0.15})):
    r = run(with_(DEATH_LEVEL_WINDOW_WEIGHTS=dww))
    OUT["A4_death_level"][label] = r
    print(f"  {label:24s} death bias {r['deaths']['bias']:+.4f}  MAE {r['deaths']['mae']:.4f}"
          f"  cov50 {r['deaths']['cov50']:.2f}  cov90 {r['deaths']['cov90']:.2f}")

# ------------------------------------------------------------------ PART A5 rho shrink
print("\nPART A5  RHO_SHRINK_LONG (at the shipped death-level set)")
OUT["A5_rho_shrink"] = {}
for s in (0.0, 0.20, 0.30, 0.35, 0.40, 0.50, 0.65, 0.80, 1.0):
    r = run(with_(RHO_SHRINK_LONG=s))
    OUT["A5_rho_shrink"][s] = r
    print(f"  {s:.2f}  death bias {r['deaths']['bias']:+.4f}  MAE {r['deaths']['mae']:.4f}"
          f"  cov50 {r['deaths']['cov50']:.2f}  cov90 {r['deaths']['cov90']:.2f}")

# ------------------------------------------------------------------ PART B headline
print("\nPART B  shipped parameters")
r = run(dict(nm.PARAMS), collect_pit=True)
OUT["B_shipped"] = r
for m in ("cases", "deaths"):
    v = r[m]
    print(f"  {m:7s} n={v['n']}  bias {v['bias']:+.4f}  MAE {v['mae']:.4f}"
          f"  cov50 {v['cov50']:.2f}  cov90 {v['cov90']:.2f}  PIT {v.get('pit_deciles')}")
    print("           by horizon:",
          {h: (round(x['bias'], 3), round(x['cov50'], 2), round(x['cov90'], 2))
           for h, x in v["by_horizon"].items()})

# ------------------------------------------------------------------ PART A3 lag
print("\nPART A3  report-lag sensitivity")
OUT["A3_lag"] = {}
for lag in (2, 3, 4):
    r2 = run(dict(nm.PARAMS), lag=lag)
    fr2 = [frame_at(o, lag) for o in ORIGINS]
    wd = sorted({f[1].strftime("%a") for f in fr2 if f})
    br = sorted({(f[4][0] - f[1]).days for f in fr2 if f})
    OUT["A3_lag"][lag] = dict(result=r2, anchor_weekdays=wd, bridges=br)
    print(f"  lag {lag} ({'/'.join(wd)}, bridge {br}): "
          f"cases {r2['cases']['bias']:+.3f}/{r2['cases']['mae']:.3f}/"
          f"{r2['cases']['cov50']:.2f}/{r2['cases']['cov90']:.2f}  "
          f"deaths {r2['deaths']['bias']:+.3f}/{r2['deaths']['mae']:.3f}/"
          f"{r2['deaths']['cov50']:.2f}/{r2['deaths']['cov90']:.2f}")

# ------------------------------------------------------------------ PART C widths
print("\nPART C  GROWTH_SD x WIN_SHOCK_SD")
OUT["C_widths"] = {}
for g in (0.020, 0.025, 0.030):
    for w in (0.120, 0.140, 0.160):
        r2 = run(with_(GROWTH_SD=g, WIN_SHOCK_SD=w))
        OUT["C_widths"][f"{g}|{w}"] = r2
        print(f"  gsd {g:.3f} wsh {w:.3f}  cases cov50 {r2['cases']['cov50']:.2f}"
              f" cov90 {r2['cases']['cov90']:.2f} | deaths cov50 {r2['deaths']['cov50']:.2f}"
              f" cov90 {r2['deaths']['cov90']:.2f}")

# ------------------------------------------------------------------ PART D
print("\nPART D  LEVEL_LOGSD / REGIME_SHIFT_SD")
OUT["D_level"] = {}
for L in (0.050, 0.075, 0.100):
    for R in (0.030, 0.050, 0.070):
        r2 = run(with_(LEVEL_LOGSD=L, REGIME_SHIFT_SD=R))
        OUT["D_level"][f"{L}|{R}"] = r2
        print(f"  lvl {L:.3f} rgm {R:.3f}  cases cov50 {r2['cases']['cov50']:.2f}"
              f" cov90 {r2['cases']['cov90']:.2f} | deaths cov50 {r2['deaths']['cov50']:.2f}"
              f" cov90 {r2['deaths']['cov90']:.2f}")

# ------------------------------------------------------------------ PART E growth sets
print("\nPART E  growth window sets")
SETS = {
    "shipped {14,21,28@.12; 35,42,49,56@.16}": {14: .12, 21: .12, 28: .12, 35: .16,
                                                42: .16, 49: .16, 56: .16},
    "short {7,10,14,21,28}": {7: .2, 10: .2, 14: .2, 21: .2, 28: .2},
    "long {28,35,42,49,56}": {28: .2, 35: .2, 42: .2, 49: .2, 56: .2},
    "equal {14,21,28,42,56}": {14: .2, 21: .2, 28: .2, 42: .2, 56: .2},
    "medium {21,35,49}": {21: 1/3, 35: 1/3, 49: 1/3},
    "with 70 {14,21,28,35,42,49,56,70}": {14: .1, 21: .1, 28: .1, 35: .13, 42: .13,
                                          49: .13, 56: .155, 70: .155},
}
OUT["E_growth_sets"] = {}
for label, ws in SETS.items():
    r2 = run(with_(GROWTH_WINDOW_WEIGHTS=ws))
    OUT["E_growth_sets"][label] = r2
    print(f"  {label:42s} case bias {r2['cases']['bias']:+.4f} MAE {r2['cases']['mae']:.4f}")

p = os.path.join(HERE, "numbers_backtest_2026-11-03.json")
with open(p, "w") as f:
    json.dump(OUT, f, indent=1, default=str)
print("\nwrote", p)
