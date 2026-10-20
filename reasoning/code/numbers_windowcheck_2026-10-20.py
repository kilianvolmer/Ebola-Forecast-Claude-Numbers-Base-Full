#!/usr/bin/env python3
"""Sensitivity of the shipped central path to the growth/level window sets, plus the
named-scenario percentile table of the reasoning document (round 2026-10-20).

Run:  python3.13 reasoning/code/numbers_windowcheck_2026-10-20.py
"""
from __future__ import annotations
import datetime, importlib.util, json, math, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = "/home/user/Ebola-Forecast-Claude-Numbers-Base-Full"
spec = importlib.util.spec_from_file_location("nm", os.path.join(HERE, "numbers_model_2026-10-20.py"))
nm = importlib.util.module_from_spec(spec); spec.loader.exec_module(nm)

FORECAST_DATE = datetime.date(2026, 10, 20)
CUTOFF = datetime.date(2026, 10, 20)
obs = nm.load_series(CUTOFF)
anchor_date, A_C, A_D, hz = nm.frame(obs, FORECAST_DATE)
cum = nm.daily_cum(obs)
SPANS = [(hz[0] - anchor_date).days, 7, 7, 7]
OUT = {}

WINDOW_SETS = {
    "shipped 14..56 spread":  {14: 0.12, 21: 0.12, 28: 0.12, 35: 0.16, 42: 0.16, 49: 0.16, 56: 0.16},
    "prior round 10..56":     {10: 0.10, 14: 0.15, 21: 0.20, 28: 0.25, 42: 0.15, 56: 0.15},
    "short-weighted":         {7: 0.20, 10: 0.20, 14: 0.25, 21: 0.20, 28: 0.15},
    "long-weighted":          {28: 0.10, 35: 0.15, 42: 0.20, 49: 0.25, 56: 0.30},
    "equal 14/21/28/42/56":   {14: 0.20, 21: 0.20, 28: 0.20, 42: 0.20, 56: 0.20},
    "medium only 21/35/49":   {21: 0.34, 35: 0.33, 49: 0.33},
}
LEVEL_SETS = {
    "shipped 7/14/21/28":     {7: 0.35, 14: 0.30, 21: 0.20, 28: 0.15},
    "prior round 7/10/14/21": {7: 0.40, 10: 0.25, 14: 0.20, 21: 0.15},
    "7-day only":             {7: 1.00},
    "flat 7/14/21/28":        {7: 0.25, 14: 0.25, 21: 0.25, 28: 0.25},
    "long 14/21/28/42":       {14: 0.30, 21: 0.30, 28: 0.25, 42: 0.15},
}


def run(P, n=60000, seed=None):
    est = nm.estimate(obs, anchor_date, P)
    sim = nm.simulate(est, anchor_date, hz, P, n_paths=n, seed=seed)
    med_new = np.median(sim["new_c"], axis=0)
    med_cum = np.median(sim["cum_c"], axis=0)
    med_nd = np.median(sim["new_d"], axis=0)
    med_cd = np.median(sim["cum_d"], axis=0)
    return est, med_new, med_cum, med_nd, med_cd


print("=" * 104)
print(f"anchor {anchor_date} ({anchor_date.strftime('%A')})  cases {A_C}  deaths {A_D}")
print(f"horizons {[str(x) for x in hz]}   spans {SPANS}")
print("=" * 104)

print()
print("A. SENSITIVITY TO THE GROWTH WINDOW SET  (everything else at shipped values)")
print(f"{'set':>24} {'r_fit/day':>10} {'x/wk fit':>9} {'r0/day':>10} {'x/wk r0':>8} | "
      f"{'+1 new':>7} {'+2 new':>7} {'+3 new':>7} {'+4 new':>7} {'+4 cum':>8}")
rowsA = {}
for name, ws in WINDOW_SETS.items():
    P = dict(nm.PARAMS); P["GROWTH_WINDOW_WEIGHTS"] = ws
    est, mn, mc, _, _ = run(P, n=40000, seed=11000)
    rowsA[name] = dict(r_fit=est["r_fit"], r0=est["r0"], new=[float(x) for x in mn],
                       cum4=float(mc[3]))
    print(f"{name:>24} {est['r_fit']:>+10.5f} {math.exp(7*est['r_fit']):>9.4f} "
          f"{est['r0']:>+10.5f} {math.exp(7*est['r0']):>8.4f} | "
          f"{mn[0]:>7.0f} {mn[1]:>7.0f} {mn[2]:>7.0f} {mn[3]:>7.0f} {mc[3]:>8.0f}")
OUT["growth_window_sets"] = rowsA

print()
print("B. SENSITIVITY TO THE LEVEL WINDOW SET")
print(f"{'set':>24} {'L0 /day':>9} | {'+1 new':>7} {'+2 new':>7} {'+3 new':>7} {'+4 new':>7} {'+4 cum':>8}")
rowsB = {}
for name, ws in LEVEL_SETS.items():
    P = dict(nm.PARAMS); P["LEVEL_WINDOW_WEIGHTS"] = ws
    est, mn, mc, _, _ = run(P, n=40000, seed=11000)
    rowsB[name] = dict(L0=est["L0"], new=[float(x) for x in mn], cum4=float(mc[3]))
    print(f"{name:>24} {est['L0']:>9.3f} | {mn[0]:>7.0f} {mn[1]:>7.0f} {mn[2]:>7.0f} "
          f"{mn[3]:>7.0f} {mc[3]:>8.0f}")
OUT["level_window_sets"] = rowsB

# ---------------------------------------------------------------------------------
# C. named scenarios: carry the trailing 7-day rate forward at a stated weekly factor,
#    then read off where each lands in the SHIPPED predictive distribution.
# ---------------------------------------------------------------------------------
P = dict(nm.PARAMS)
est = nm.estimate(obs, anchor_date, P)
sim = nm.simulate(est, anchor_date, hz, P)
new_c, cum_c = sim["new_c"], sim["cum_c"]
W7 = cum[anchor_date][0] - cum[anchor_date - datetime.timedelta(days=7)][0]   # 486.0
D7 = cum[anchor_date][1] - cum[anchor_date - datetime.timedelta(days=7)][1]   # 221.0

SCEN = [
    ("28-day QP fit continues",        math.exp(7 * est["fits"][28][0])),
    ("14-day QP fit continues",        math.exp(7 * est["fits"][14][0])),
    ("4-week weekly regression",       1.0687),
    ("21-day QP fit continues",        math.exp(7 * est["fits"][21][0])),
    ("flat persistence (B1)",          1.0000),
    ("3-week weekly regression",       0.9990),
    ("42-day QP fit continues",        math.exp(7 * est["fits"][42][0])),
    ("8-week weekly regression (B3)",  0.9730),
    ("56-day QP fit continues",        math.exp(7 * est["fits"][56][0])),
    ("49-day QP fit continues",        math.exp(7 * est["fits"][49][0])),
    ("10-week weekly regression",      0.9666),
    ("renewed -8%/week decline",       0.9200),
    ("renewed -15%/week decline",      0.8500),
    ("+10%/week re-acceleration",      1.1000),
]
print()
print("C. NAMED SCENARIOS vs THE SHIPPED PREDICTIVE DISTRIBUTION")
print(f"{'scenario':>32} {'x/wk':>7} | {'+1':>6} {'+2':>6} {'+3':>6} {'+4':>6} | "
      f"{'pct of new cases (+1..+4)':>28} | {'+4 cum':>8} {'pct':>5}")
rowsC = {}
for name, fac in SCEN:
    path, c = [], A_C
    for i, sp in enumerate(SPANS):
        v = W7 * (fac ** ((i + 1) if i else sp / 7.0)) * sp / 7.0
        path.append(v); c += v
    pcts = [100.0 * float(np.mean(new_c[:, i] < path[i])) for i in range(4)]
    p4 = 100.0 * float(np.mean(cum_c[:, 3] < c))
    rowsC[name] = dict(weekly=fac, new=path, cum4=c, pct_new=pcts, pct_cum4=p4)
    print(f"{name:>32} {fac:>7.4f} | {path[0]:>6.0f} {path[1]:>6.0f} {path[2]:>6.0f} "
          f"{path[3]:>6.0f} | {pcts[0]:>6.0f} {pcts[1]:>6.0f} {pcts[2]:>6.0f} {pcts[3]:>6.0f}"
          f"{'':>4} | {c:>8.0f} {p4:>5.0f}")
med = np.median(new_c, axis=0); medc = np.median(cum_c, axis=0)
print(f"{'SHIPPED MEDIAN':>32} {'':>7} | {med[0]:>6.0f} {med[1]:>6.0f} {med[2]:>6.0f} "
      f"{med[3]:>6.0f} | {50:>6} {50:>6} {50:>6} {50:>6}{'':>4} | {medc[3]:>8.0f} {50:>5}")
OUT["scenarios"] = rowsC

print()
print("D. THE SAME FOR DEATHS (trailing 7-day death total carried forward)")
new_d, cum_d = sim["new_d"], sim["cum_d"]
print(f"{'scenario':>32} {'x/wk':>7} | {'+1':>6} {'+2':>6} {'+3':>6} {'+4':>6} | {'+4 cum':>8} {'pct':>5}")
for name, fac in SCEN:
    path, c = [], A_D
    for i, sp in enumerate(SPANS):
        v = D7 * (fac ** ((i + 1) if i else sp / 7.0)) * sp / 7.0
        path.append(v); c += v
    p4 = 100.0 * float(np.mean(cum_d[:, 3] < c))
    print(f"{name:>32} {fac:>7.4f} | {path[0]:>6.0f} {path[1]:>6.0f} {path[2]:>6.0f} "
          f"{path[3]:>6.0f} | {c:>8.0f} {p4:>5.0f}")
medd = np.median(new_d, axis=0); medcd = np.median(cum_d, axis=0)
print(f"{'SHIPPED MEDIAN':>32} {'':>7} | {medd[0]:>6.0f} {medd[1]:>6.0f} {medd[2]:>6.0f} "
      f"{medd[3]:>6.0f} | {medcd[3]:>8.0f} {50:>5}")

with open(os.path.join(HERE, "numbers_windowcheck_2026-10-20.json"), "w") as f:
    json.dump(OUT, f, indent=1)
print("\nwrote reasoning/code/numbers_windowcheck_2026-10-20.json")
