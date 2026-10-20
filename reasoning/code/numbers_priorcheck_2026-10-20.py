#!/usr/bin/env python3
"""Score every prior round of this task against what the DRC series has since reported.

Round 2026-10-20.  No prior_forecasts/ mount exists, so the in-repo CSVs are the priors.
Run:  python3.13 reasoning/code/numbers_priorcheck_2026-10-20.py
"""
from __future__ import annotations
import csv, datetime, glob, math, os, json
import numpy as np

ROOT = "/home/user/Ebola-Forecast-Claude-Numbers-Base-Full"
SERIES = os.path.join(ROOT, "data/processed/DRC_numerical_data_daily.csv")
QCOLS = ["lo90","lo80","lo70","lo60","lo50","lo40","lo30","lo20","lo10","median",
         "hi10","hi20","hi30","hi40","hi50","hi60","hi70","hi80","hi90"]
QPCT  = [5,10,15,20,25,30,35,40,45,50,55,60,65,70,75,80,85,90,95]

obs = {}
with open(SERIES) as f:
    for r in csv.DictReader(f):
        if r["nom"] != "DRC":
            continue
        c, k = r["national_cumulative_confirmed_cases"].strip(), r["national_cumulative_confirmed_deaths"].strip()
        if c and k:
            obs[datetime.date.fromisoformat(r["date"])] = (int(c), int(k))
LAST = max(obs)


def pctile_of(row, val):
    """Approximate percentile of an observed value inside a published quantile row.

    The first nine rounds published only (lo90, lo50, median, hi50, hi90); the
    2026-09-29 round onward publishes all 19.  Both are handled.
    """
    cols = [c for c in QCOLS if c in row and row[c] != ""]
    pcts = [QPCT[QCOLS.index(c)] for c in cols]
    qs = [float(row[c]) for c in cols]
    order = sorted(range(len(qs)), key=lambda i: pcts[i])
    pcts = [pcts[i] for i in order]
    qs = [qs[i] for i in order]
    if val <= qs[0]:
        return 0.0
    if val >= qs[-1]:
        return 100.0
    for i in range(len(qs) - 1):
        if qs[i] <= val <= qs[i + 1]:
            if qs[i + 1] == qs[i]:
                return float(pcts[i])
            f = (val - qs[i]) / (qs[i + 1] - qs[i])
            return pcts[i] + f * (pcts[i + 1] - pcts[i])
    return float("nan")


rows = []
for path in sorted(glob.glob(os.path.join(ROOT, "forecasts/numbers/*_full.csv"))):
    rnd = os.path.basename(path).split("_")[0]
    with open(path) as f:
        for r in csv.DictReader(f):
            if r["type"] != "new":
                continue
            hd = datetime.date.fromisoformat(r["horizon_date"])
            ad = datetime.date.fromisoformat(r["anchor_date"])
            # 'new' covers anchor_date -> horizon_date at +1 (the bridging interval) and
            # the 7 days ending horizon_date at +2..+4.  Score on the matching window.
            sd = ad if r["horizon"] == "+1" else hd - datetime.timedelta(days=7)
            if hd not in obs or sd not in obs:
                continue   # horizon not yet reported, or a window endpoint is unreported
            mi = 0 if r["metric"] == "cases" else 1
            actual = obs[hd][mi] - obs[sd][mi]
            med = float(r["median"])
            rows.append(dict(round=rnd, metric=r["metric"], horizon=r["horizon"],
                             anchor_date=str(sd), horizon_date=str(hd),
                             days=(hd - sd).days, observed=actual, median=med,
                             ratio=actual / med if med else float("nan"),
                             logratio=math.log(actual / med) if med and actual > 0 else float("nan"),
                             pct=pctile_of(r, actual),
                             inside50=float(r["lo50"]) <= actual <= float(r["hi50"]),
                             inside90=float(r["lo90"]) <= actual <= float(r["hi90"])))

print("=" * 108)
print(f"ALL CLOSED WINDOWS ACROSS {len(set(x['round'] for x in rows))} PRIOR ROUNDS  (series runs to {LAST})")
print("=" * 108)
for m in ("cases", "deaths"):
    sub = [x for x in rows if x["metric"] == m]
    lr = np.array([x["logratio"] for x in sub]); lr = lr[np.isfinite(lr)]
    print(f"  {m:6s} n={len(sub):3d}  mean log(obs/med) {lr.mean():+.3f}  median ratio "
          f"{np.exp(np.median(lr)):.2f}  MAE(log) {np.abs(lr).mean():.3f}  "
          f"cov50 {np.mean([x['inside50'] for x in sub]):.2f}  cov90 {np.mean([x['inside90'] for x in sub]):.2f}")
print()
print("  by horizon:")
for hz in ("+1", "+2", "+3", "+4"):
    for m in ("cases", "deaths"):
        sub = [x for x in rows if x["horizon"] == hz and x["metric"] == m]
        if not sub:
            continue
        lr = np.array([x["logratio"] for x in sub]); lr = lr[np.isfinite(lr)]
        print(f"    {hz} {m:6s} n={len(sub):2d}  bias {lr.mean():+.3f}  cov50 "
              f"{np.mean([x['inside50'] for x in sub]):.2f}  cov90 {np.mean([x['inside90'] for x in sub]):.2f}")
print()
print("  by round (mean log(obs/median) over closed windows):")
for rnd in sorted(set(x["round"] for x in rows)):
    sub = [x for x in rows if x["round"] == rnd]
    lr = np.array([x["logratio"] for x in sub]); lr = lr[np.isfinite(lr)]
    print(f"    {rnd}  n={len(sub):2d}  {lr.mean():+.3f}")

print()
print("=" * 108)
print("THE TWO MOST RECENT ROUNDS, WINDOW BY WINDOW")
print("=" * 108)
print(f"{'round':>12} {'metric':>7} {'hz':>3} {'window':>24} {'d':>3} {'observed':>9} {'median':>8} {'ratio':>6} {'pct':>5} {'in50':>5} {'in90':>5}")
for x in rows:
    if x["round"] < "2026-10-06":
        continue
    print(f"{x['round']:>12} {x['metric']:>7} {x['horizon']:>3} "
          f"{x['anchor_date']+'->'+x['horizon_date']:>24} {x['days']:3d} {x['observed']:9d} "
          f"{x['median']:8.0f} {x['ratio']:6.2f} {x['pct']:5.0f} {str(x['inside50']):>5} {str(x['inside90']):>5}")

with open(os.path.join(ROOT, "reasoning/code/numbers_priorcheck_2026-10-20.json"), "w") as f:
    json.dump(rows, f, indent=1, default=str)
print("\nwrote reasoning/code/numbers_priorcheck_2026-10-20.json")
