#!/usr/bin/env python3
"""Confirmation runs for round 2026-10-27, all at EXACTLY the shipped PARAMS.

Stage-1 (numbers_backtest_...) and stage-2 (numbers_sweep_...) each ran while the parameter
block was still moving.  This script re-scores the final, shipped configuration and writes
the three JSONs the reasoning document quotes:

  numbers_backtest_confirm_2026-10-27.json  - §6.1 headline table, §6.2 baselines
  numbers_lagcheck_2026-10-27.json          - §6.1 REPORT_LAG = 2 / 3 / 4 sensitivity
  numbers_setcheck_2026-10-27.json          - §4.1 growth- and level-window tables

It reuses the frame, scoring and baseline machinery of numbers_backtest_2026-10-27.py by
executing that file's prelude (everything above its PART A), so there is exactly one
definition of an origin, a truth window and a score in this round.

    python3.13 reasoning/code/numbers_confirm_2026-10-27.py        (~6 min)
"""
from __future__ import annotations
import copy, json, os

ROOT = "/home/user/Ebola-Forecast-Claude-Numbers-Base-Full"
CODE = os.path.join(ROOT, "reasoning/code")
os.environ.setdefault("N_BT", "12000")
os.environ.setdefault("N_BT_FULL", "30000")

_src = open(os.path.join(CODE, "numbers_backtest_2026-10-27.py")).read()
_prelude = _src.split("# ---------------------------------------------------------------- PART A\n")[0]
exec(compile(_prelude, "numbers_backtest_2026-10-27.py[prelude]", "exec"))
# the prelude defines: M, FULL, OBSMAP, ORIGINS, FRAMES, origin_frame, truth,
# central_path, score_central, score_baselines, score_full, N_BT, N_BT_FULL

P0 = copy.deepcopy(M.PARAMS)

# ------------------------------------------------------------------ 1  shipped scores
print("\n=== 1  CONFIRMATION AT THE SHIPPED PARAMETERS ===")
cen = score_central(P0)
print("central:", {k: round(v, 4) for k, v in cen.items()})
bl = score_baselines()
for b, s in bl.items():
    print("  %-14s case bias %+.3f MAE %.3f | death bias %+.3f MAE %.3f"
          % (b, s["case_bias"], s["case_mae"], s["death_bias"], s["death_mae"]))
full = score_full(P0, n=N_BT_FULL, tag="SHIPPED")
for nm in ("cases", "deaths"):
    b = full[nm]
    print("  %s PIT deciles %s" % (nm, b["pit_deciles"]))
    for h in (1, 2, 3, 4):
        x = b.get("h%d" % h)
        if x:
            print("     +%d n=%2d bias %+.3f cov50 %.2f cov90 %.2f"
                  % (h, x["n"], x["bias"], x["cov50"], x["cov90"]))
json.dump(dict(central=cen, baselines=bl, full=full),
          open(os.path.join(CODE, "numbers_backtest_confirm_2026-10-27.json"), "w"),
          indent=1, default=str)

# ------------------------------------------------------------------ 2  report-lag
print("\n=== 2  REPORT_LAG SENSITIVITY (2 / 3 / 4 days) ===")
lag_out = {}
for lag in (2, 3, 4):
    F = []
    for o in ORIGINS:
        f = origin_frame(o, lag=lag)
        if f is None:
            continue
        obs, ad, ac, adh, hzz = f
        F.append(dict(origin=o, obs=obs, ad=ad, ac=ac, adh=adh, hz=hzz, truth=truth(ad, hzz)))
    lag_out["lag%d" % lag] = dict(
        full=score_full(P0, n=N_BT, frames=F, tag="REPORT_LAG=%d" % lag),
        central=score_central(P0, frames=F),
        anchors=[str(f["ad"]) for f in F],
        bridge=[(f["hz"][0] - f["ad"]).days for f in F])
    print("   lag %d: anchor weekdays %s, bridge lengths %s"
          % (lag, sorted({f["ad"].strftime("%a") for f in F}),
             sorted(set(lag_out["lag%d" % lag]["bridge"]))))
json.dump(lag_out, open(os.path.join(CODE, "numbers_lagcheck_2026-10-27.json"), "w"),
          indent=1, default=str)

# ------------------------------------------------------------------ 3  window sets
print("\n=== 3  WINDOW SETS RE-SCORED AT THE SHIPPED SETTINGS ===")
set_out = {}
GS = {
    "shipped": P0["GROWTH_WINDOW_WEIGHTS"],
    "short {7,10,14,21,28}": {7: .2, 10: .2, 14: .2, 21: .2, 28: .2},
    "long {28,35,42,49,56}": {28: .2, 35: .2, 42: .2, 49: .2, 56: .2},
    "equal {14,21,28,42,56}": {14: .2, 21: .2, 28: .2, 42: .2, 56: .2},
    "medium {21,35,49}": {21: 1/3, 35: 1/3, 49: 1/3},
    "prior {10,14,21,28,42,56}": {10: 1/6, 14: 1/6, 21: 1/6, 28: 1/6, 42: 1/6, 56: 1/6},
}
print("growth window sets at GROWTH_PERSISTENCE_WEIGHT = %.2f" % P0["GROWTH_PERSISTENCE_WEIGHT"])
for nm, g in GS.items():
    P = copy.deepcopy(P0); P["GROWTH_WINDOW_WEIGHTS"] = g
    s = score_central(P); set_out[nm] = s
    print("  %-28s case bias %+.4f MAE %.4f | death bias %+.4f"
          % (nm, s["case_bias"], s["case_mae"], s["death_bias"]))

LS = {
    "shipped {7:.35,14:.30,21:.20,28:.15}": P0["LEVEL_WINDOW_WEIGHTS"],
    "7-day only": {7: 1.0},
    "flat": {7: .25, 14: .25, 21: .25, 28: .25},
    "{7:.50,14:.30,21:.20}": {7: .50, 14: .30, 21: .20},
    "long {14:.30,21:.30,28:.25,42:.15}": {14: .30, 21: .30, 28: .25, 42: .15},
}
print("level window sets at the shipped settings")
for nm, g in LS.items():
    P = copy.deepcopy(P0); P["LEVEL_WINDOW_WEIGHTS"] = g
    s = score_central(P); set_out["L:" + nm] = s
    print("  %-38s case bias %+.4f MAE %.4f | death bias %+.4f MAE %.4f"
          % (nm, s["case_bias"], s["case_mae"], s["death_bias"], s["death_mae"]))
json.dump(set_out, open(os.path.join(CODE, "numbers_setcheck_2026-10-27.json"), "w"),
          indent=1, default=str)
print("\nwrote the three confirmation JSONs")
