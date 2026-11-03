#!/usr/bin/env python3
"""Stage-2 focused tuning on the same 18 rolling origins.  Round 2026-11-03.

Stage 1 (numbers_backtest_2026-11-03.py) left two open problems:
  * death bias is +0.054 at the stage-1 settings and is monotone in RHO_SHRINK_LONG;
  * death cov50 is 0.45 overall and only 0.29 at +4, i.e. the death bands are too
    narrow at the long horizons, while CASE cov50 is already 0.58 (slightly wide),
    so a shared width knob cannot fix both.

S1  RHO_ADJ            -- is the residual death bias a median-vs-mean artefact?
S2  RHO_SLOPE_SD       -- the death-specific COMPOUNDING width (fixes +4, not +1)
S3  RHO_EPS_SD         -- the death-specific HORIZON-FLAT width
S4  K_DAY_DEATHS       -- death counting noise
S5  joint (SHRINK x ADJ) confirmation at the chosen widths
S6  final shipped block, by horizon, with PIT

Writes reasoning/code/numbers_sweep_2026-11-03.json.
"""
from __future__ import annotations
import datetime, importlib.util, json, math, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location("nm", os.path.join(HERE, "numbers_model_2026-11-03.py"))
nm = importlib.util.module_from_spec(_s); _s.loader.exec_module(nm)
_b = importlib.util.spec_from_file_location("bt", os.path.join(HERE, "numbers_backtest_2026-11-03.py"))
# NOTE: importing the backtest would re-run it.  Re-implement the (small) harness here
# against the same definitions so this script is independent and fast.

REPORT_LAG = 3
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

_CACHE = {}


def frame_at(origin):
    if origin not in _CACHE:
        rows = nm.load_rows(origin - datetime.timedelta(days=REPORT_LAG))
        _CACHE[origin] = (rows,) + nm.frame(rows, origin)
    return _CACHE[origin]


def observed_new(a_date, hz, rep):
    ends = [a_date] + list(hz)
    out = []
    for i in range(4):
        s, e = ends[i], ends[i + 1]
        out.append(rep[e] - rep[s] if (s in rep and e in rep and e <= LAST) else None)
    return out


def run(P, collect_pit=False):
    recs = {"cases": [], "deaths": []}
    pit = {"cases": [], "deaths": []}
    for origin in ORIGINS:
        rows, a_date, ac, ad, hz = frame_at(origin)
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
                if collect_pit:
                    pit[m].append(float((col < o).mean() + 0.5 * (col == o).mean()))
    res = {}
    for m in ("cases", "deaths"):
        r = recs[m]
        e = np.array([x["logerr"] for x in r])
        res[m] = dict(n=len(r), bias=float(e.mean()), mae=float(np.abs(e).mean()),
                      cov50=float(np.mean([x["in50"] for x in r])),
                      cov90=float(np.mean([x["in90"] for x in r])))
        res[m]["by_horizon"] = {
            h: dict(n=len([x for x in r if x["h"] == h]),
                    bias=float(np.mean([x["logerr"] for x in r if x["h"] == h])),
                    cov50=float(np.mean([x["in50"] for x in r if x["h"] == h])),
                    cov90=float(np.mean([x["in90"] for x in r if x["h"] == h])))
            for h in (1, 2, 3, 4)}
        if collect_pit:
            res[m]["pit_deciles"] = [int(x) for x in
                                     np.histogram(pit[m], bins=10, range=(0, 1))[0]]
    return res


def with_(**kw):
    P = dict(nm.PARAMS); P.update(kw); return P


OUT = {}

print("S1  RHO_ADJ (at RHO_SHRINK_LONG = %.2f)" % nm.PARAMS["RHO_SHRINK_LONG"])
OUT["S1_rho_adj"] = {}
for a in (1.000, 1.015, 1.030, 1.045, 1.060):
    r = run(with_(RHO_ADJ=a))
    OUT["S1_rho_adj"][a] = r
    print(f"  {a:.3f}  death bias {r['deaths']['bias']:+.4f}  MAE {r['deaths']['mae']:.4f}"
          f"  cov50 {r['deaths']['cov50']:.2f}  cov90 {r['deaths']['cov90']:.2f}")

print("\nS2  RHO_SLOPE_SD (death compounding width)")
OUT["S2_rho_slope_sd"] = {}
for v in (0.012, 0.020, 0.028, 0.036, 0.045):
    r = run(with_(RHO_SLOPE_SD=v))
    OUT["S2_rho_slope_sd"][v] = r
    bh = r["deaths"]["by_horizon"]
    print(f"  {v:.3f}  death cov50 {r['deaths']['cov50']:.2f} cov90 {r['deaths']['cov90']:.2f}"
          f"  by hz cov50 {[round(bh[h]['cov50'],2) for h in (1,2,3,4)]}"
          f"  MAE {r['deaths']['mae']:.4f}")

print("\nS3  RHO_EPS_SD (death horizon-flat width)")
OUT["S3_rho_eps_sd"] = {}
for v in (0.060, 0.075, 0.090, 0.105):
    r = run(with_(RHO_EPS_SD=v))
    OUT["S3_rho_eps_sd"][v] = r
    bh = r["deaths"]["by_horizon"]
    print(f"  {v:.3f}  death cov50 {r['deaths']['cov50']:.2f} cov90 {r['deaths']['cov90']:.2f}"
          f"  by hz cov50 {[round(bh[h]['cov50'],2) for h in (1,2,3,4)]}"
          f"  MAE {r['deaths']['mae']:.4f}  bias {r['deaths']['bias']:+.4f}")

print("\nS4  K_DAY_DEATHS")
OUT["S4_k_deaths"] = {}
for v in (25.0, 40.0, 50.0, 70.0, 90.0):
    r = run(with_(K_DAY_DEATHS=v))
    OUT["S4_k_deaths"][v] = r
    print(f"  {v:5.1f}  death cov50 {r['deaths']['cov50']:.2f} cov90 {r['deaths']['cov90']:.2f}"
          f"  MAE {r['deaths']['mae']:.4f}")

print("\nS5  RHO_SHRINK_LONG x RHO_ADJ, at the chosen death widths")
OUT["S5_joint"] = {}
WID = dict(RHO_SLOPE_SD=0.028, RHO_EPS_SD=0.075)
for s in (0.0, 0.20, 0.35, 0.50):
    for a in (1.000, 1.030):
        r = run(with_(RHO_SHRINK_LONG=s, RHO_ADJ=a, **WID))
        OUT["S5_joint"][f"{s}|{a}"] = r
        print(f"  s {s:.2f} adj {a:.3f}  death bias {r['deaths']['bias']:+.4f}"
              f"  MAE {r['deaths']['mae']:.4f}  cov50 {r['deaths']['cov50']:.2f}"
              f"  cov90 {r['deaths']['cov90']:.2f}")

p = os.path.join(HERE, "numbers_sweep_2026-11-03.json")
with open(p, "w") as f:
    json.dump(OUT, f, indent=1, default=str)
print("\nwrote", p)
