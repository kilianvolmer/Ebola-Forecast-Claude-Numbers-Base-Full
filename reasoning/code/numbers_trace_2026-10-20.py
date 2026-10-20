#!/usr/bin/env python3
"""Traceability dump for reasoning/2026-10-20_numbers-forecast-full.md."""
import csv, datetime, importlib.util, json, math, os
import numpy as np

HERE = "/home/user/Ebola-Forecast-Claude-Numbers-Base-Full/reasoning/code"
ROOT = "/home/user/Ebola-Forecast-Claude-Numbers-Base-Full"
spec = importlib.util.spec_from_file_location("nm", os.path.join(HERE, "numbers_model_2026-10-20.py"))
nm = importlib.util.module_from_spec(spec); spec.loader.exec_module(nm)

P = dict(nm.PARAMS)
obs = nm.load_series(datetime.date(2026, 10, 20))
ad, A_C, A_D, hz = nm.frame(obs, datetime.date(2026, 10, 20))
est = nm.estimate(obs, ad, P)
sim = nm.simulate(est, ad, hz, P)

print("=" * 90)
print("1. BAND WIDTHS AND SHAPE")
print("=" * 90)
for lab, arr in (("cases new", sim["new_c"]), ("deaths new", sim["new_d"]),
                 ("cases cum", sim["cum_c"]), ("deaths cum", sim["cum_d"])):
    out = []
    for i in range(4):
        lo, md, hi = np.percentile(arr[:, i], [5, 50, 95])
        sd = (math.log(hi) - math.log(lo)) / (2 * 1.6449)
        out.append(f"+{i+1}: [{lo:.0f},{hi:.0f}] med {md:.0f} logsd {sd:.3f} ratio x{lo/md:.2f}..x{hi/md:.2f}")
    print(f"  {lab:>11}: " + "\n               ".join(out))

print()
print("=" * 90)
print("2. DEPENDENCE BETWEEN HORIZONS (Spearman rank corr of simulated new cases)")
print("=" * 90)
R = np.argsort(np.argsort(sim["new_c"], axis=0), axis=0).astype(float)
C = np.corrcoef(R.T)
for i in range(4):
    print("   " + "  ".join(f"{C[i,j]:+.3f}" for j in range(4)))
def _sp(a, b):
    ra = np.argsort(np.argsort(a)).astype(float)
    rb = np.argsort(np.argsort(b)).astype(float)
    return float(np.corrcoef(ra, rb)[0, 1])
print("  Spearman corr(new cases, new deaths) within window:",
      [round(_sp(sim['new_c'][:, i], sim['new_d'][:, i]), 3) for i in range(4)])

print()
print("=" * 90)
print("3. THIS ROUND vs THE 2026-10-13 ROUND AT OVERLAPPING HORIZON DATES")
print("=" * 90)
prev = {}
with open(os.path.join(ROOT, "forecasts/numbers/2026-10-13_full.csv")) as f:
    for r in csv.DictReader(f):
        prev[(r["metric"], r["type"], r["horizon_date"])] = r
cur = {}
with open(os.path.join(ROOT, "forecasts/numbers/2026-10-20_full.csv")) as f:
    for r in csv.DictReader(f):
        cur[(r["metric"], r["type"], r["horizon_date"])] = r
for k in sorted(set(prev) & set(cur), key=lambda x: (x[0], x[1], x[2])):
    a, b = float(prev[k]["median"]), float(cur[k]["median"])
    print(f"  {k[0]:>6} {k[1]:>10} {k[2]}:  prior {a:>8.0f}  ->  now {b:>8.0f}   ({b-a:+.0f})")

print()
print("=" * 90)
print("4. FRACTION OF PATHS THAT DECLINE / GROW ACROSS THE WINDOW")
print("=" * 90)
w4 = sim["new_c"][:, 3]
w2 = sim["new_c"][:, 1]
print(f"  P(+4 weekly new cases < +2 weekly new cases) = {float(np.mean(w4 < w2)):.3f}")
print(f"  P(+4 weekly new cases < 350)                 = {float(np.mean(w4 < 350)):.3f}")
print(f"  P(+4 weekly new cases > 600)                 = {float(np.mean(w4 > 600)):.3f}")
print(f"  P(+1 weekly new cases < 486 = flat baseline) = {float(np.mean(sim['new_c'][:,0] < 486)):.3f}")
print(f"  P(every week below the anchor week, 486)     = "
      f"{float(np.mean((sim['new_c'] < 486).all(axis=1))):.3f}")
print(f"  P(every week above the anchor week, 486)     = "
      f"{float(np.mean((sim['new_c'] > 486).all(axis=1))):.3f}")
print(f"  P(cum cases on 2026-11-15 > 11000)           = {float(np.mean(sim['cum_c'][:,3] > 11000)):.3f}")
print(f"  P(cum cases on 2026-11-15 > 12000)           = {float(np.mean(sim['cum_c'][:,3] > 12000)):.3f}")
print(f"  P(cum deaths on 2026-11-15 > 5500)           = {float(np.mean(sim['cum_d'][:,3] > 5500)):.3f}")
print(f"  implied median cumulative CFR on 2026-11-15  = "
      f"{float(np.median(sim['cum_d'][:,3]))/float(np.median(sim['cum_c'][:,3])):.4f}")

print()
print("=" * 90)
print("5. ANCHOR AND FRAME RE-DERIVED, AND THE ESTIMATOR ARITHMETIC")
print("=" * 90)
print(f"  anchor_date {ad} ({ad.strftime('%A')})  cases {A_C}  deaths {A_D}  CFR {A_D/A_C:.4f}")
print(f"  horizons    {[str(x) for x in hz]}")
print(f"  days_from_anchor {[(x-ad).days for x in hz]}")
print(f"  L0   = {est['L0']:.5f} cases/day     (raw weighted trailing rate {est['L0_raw']:.5f})")
print(f"  D0   = {est['D0_raw']:.5f} deaths/day")
print(f"  r_fit= {est['r_fit']:+.7f}/day  x{math.exp(7*est['r_fit']):.5f}/week")
print(f"  r0   = {est['r0']:+.7f}/day  x{math.exp(7*est['r0']):.5f}/week")
print(f"  rho_direct {est['rho_direct']:.5f}  rho_ratio {est['rho_ratio']:.5f}  "
      f"-> rho {est['rho']:.5f} (RHO_ADJ {P['RHO_ADJ']})")
print("  growth fits used in the blend:")
for W, w in sorted(P["GROWTH_WINDOW_WEIGHTS"].items()):
    r = est["fits"][W][0]
    print(f"    {W:3d}d  w={w:.2f}  r={r:+.6f}/day  x{math.exp(7*r):.4f}/wk   contribution {w*r:+.7f}")
print("  level windows used in L0:")
for W, w in sorted(P["LEVEL_WINDOW_WEIGHTS"].items()):
    raw, rec = est["levels"][W]
    print(f"    {W:3d}d  w={w:.2f}  raw {raw:.4f}/day  recentred {rec:.4f}/day  "
          f"contribution {w*rec:.5f}   deaths raw {est['dlevels'][W]:.4f}/day")
