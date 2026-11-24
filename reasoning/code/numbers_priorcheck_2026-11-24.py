#!/usr/bin/env python3
"""Score every prior round of this task against what the series has since reported.

Round 2026-11-24.  Seventeen prior rounds (2026-07-28 ... 2026-11-17).  No prior_forecasts/ mount exists in this session, so the in-repo
forecasts/numbers/*_full.csv files ARE the priors.

A window is scored only when BOTH its endpoints are reported dates FOR THAT METRIC --
no interpolation is used in scoring.  Windows whose horizon date is beyond the series'
last reported date are reported separately, pro-rated over the elapsed part, and are
NOT counted in any aggregate.

Writes reasoning/code/numbers_priorcheck_2026-11-24.json.
"""
from __future__ import annotations
import csv, datetime, glob, importlib.util, json, math, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = "/home/user/Ebola-Forecast-Claude-Numbers-Base-Full"
_s = importlib.util.spec_from_file_location("nm", os.path.join(HERE, "numbers_model_2026-11-24.py"))
nm = importlib.util.module_from_spec(_s); _s.loader.exec_module(nm)

FD = datetime.date(2026, 11, 24)
FULL = nm.load_rows(FD)
LAST = FULL[-1][0]
REP = {"cases": {r[0]: r[1] for r in FULL if r[1] is not None},
       "deaths": {r[0]: r[2] for r in FULL if r[2] is not None}}

QP = [5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55, 60, 65, 70, 75, 80, 85, 90, 95]
QC = ["lo90", "lo80", "lo70", "lo60", "lo50", "lo40", "lo30", "lo20", "lo10", "median",
      "hi10", "hi20", "hi30", "hi40", "hi50", "hi60", "hi70", "hi80", "hi90"]
# The first two rounds shipped a reduced quantile set (median, lo/hi 50 and 90 only).
# Score them on whichever of the 19 columns they actually carry; the interval
# membership tests below use lo50/hi50 and lo90/hi90, which every round has.
QC_MIN = ["lo90", "lo50", "median", "hi50", "hi90"]
QP_MIN = [5, 25, 50, 75, 95]

scored, pending = [], []
for path in sorted(glob.glob(os.path.join(ROOT, "forecasts/numbers/*_full.csv"))):
    rnd = os.path.basename(path).split("_")[0]
    with open(path) as f:
        for row in csv.DictReader(f):
            if row["type"] != "new" or row["country"] != "DRC":
                continue
            a_date = datetime.date.fromisoformat(row["anchor_date"])
            h_date = datetime.date.fromisoformat(row["horizon_date"])
            m = row["metric"]
            hz = row["horizon"]
            cols, pcts = (QC, QP) if all(c in row for c in QC) else (QC_MIN, QP_MIN)
            qs = [float(row[c]) for c in cols]
            lo50, hi50 = float(row["lo50"]), float(row["hi50"])
            lo90, hi90 = float(row["lo90"]), float(row["hi90"])
            med = float(row["median"])
            days = (h_date - a_date).days if hz == "+1" else 7
            start = h_date - datetime.timedelta(days=days)
            rep = REP[m]
            if start in rep and h_date in rep and h_date <= LAST:
                obs = rep[h_date] - rep[start]
                pct = float(np.interp(obs, qs, pcts))
                scored.append(dict(round=rnd, metric=m, horizon=hz,
                                   window=f"{start} -> {h_date}", days=days,
                                   obs=obs, median=med, ratio=obs / med if med else None,
                                   logerr=math.log(obs / med) if (obs > 0 and med > 0) else None,
                                   pctile=pct, n_quantile_cols=len(cols),
                                   in50=bool(lo50 <= obs <= hi50),
                                   in90=bool(lo90 <= obs <= hi90)))
            elif h_date > LAST and start in rep:
                # partially elapsed -- pro-rate, report only
                elapsed = [d for d in rep if start < d <= min(LAST, h_date)]
                if not elapsed:
                    continue
                e = max(elapsed)
                nd = (e - start).days
                if nd <= 0:
                    continue
                part = rep[e] - rep[start]
                pending.append(dict(round=rnd, metric=m, horizon=hz,
                                    window=f"{start} -> {h_date}", days=days,
                                    elapsed_days=nd, observed_partial=part,
                                    prorated=part * days / nd, median=med,
                                    ratio=(part * days / nd) / med if med else None))

OUT = {"last_reported": str(LAST), "n_scored": len(scored), "scored": scored,
       "pending": pending}

# ---------------------------------------------------------------------------
# Cumulative rows, scored the same way: a cumulative row is scored whenever its
# horizon date is itself a reported date for that metric (the anchor is known, so
# no second endpoint is needed).
# ---------------------------------------------------------------------------
cum_scored = []
for path in sorted(glob.glob(os.path.join(ROOT, "forecasts/numbers/*_full.csv"))):
    rnd = os.path.basename(path).split("_")[0]
    with open(path) as f:
        for row in csv.DictReader(f):
            if row["type"] != "cumulative" or row["country"] != "DRC":
                continue
            h_date = datetime.date.fromisoformat(row["horizon_date"])
            m = row["metric"]
            rep = REP[m]
            if h_date not in rep or h_date > LAST:
                continue
            cols, pcts = ((QC, QP) if all(c in row for c in QC) else (QC_MIN, QP_MIN))
            qs = [float(row[c]) for c in cols]
            obs, med = rep[h_date], float(row["median"])
            cum_scored.append(dict(
                round=rnd, metric=m, horizon=row["horizon"], date=str(h_date),
                obs=obs, median=med, ratio=obs / med,
                logerr=math.log(obs / med),
                pctile=float(np.interp(obs, qs, pcts)),
                in50=bool(float(row["lo50"]) <= obs <= float(row["hi50"])),
                in90=bool(float(row["lo90"]) <= obs <= float(row["hi90"]))))
OUT["cumulative_scored"] = cum_scored
OUT["cumulative_agg"] = {}
for m in ("cases", "deaths"):
    sel = [x for x in cum_scored if x["metric"] == m]
    if sel:
        e = np.array([x["logerr"] for x in sel])
        OUT["cumulative_agg"][m] = dict(
            n=len(sel), mean_logerr=float(e.mean()), mae=float(np.abs(e).mean()),
            cov50=float(np.mean([x["in50"] for x in sel])),
            cov90=float(np.mean([x["in90"] for x in sel])))
print("\ncumulative rows scored:")
for m in ("cases", "deaths"):
    a = OUT["cumulative_agg"].get(m)
    if a:
        print(f"  {m:7s} n={a['n']:3d}  bias {a['mean_logerr']:+.4f}  MAE {a['mae']:.4f}"
              f"  cov50 {a['cov50']:.2f}  cov90 {a['cov90']:.2f}")
print("  cumulative rows from the previous round whose date has now printed:")
for x in cum_scored:
    if x["round"] == "2026-11-10" or (x["round"] >= "2026-10-27" and x["date"] >= "2026-11-08"):
        print(f"    {x['round']} {x['metric']:6s} {x['horizon']} {x['date']}"
              f"  obs {x['obs']:6d}  median {x['median']:8.0f}  ratio {x['ratio']:.4f}"
              f"  pctile {x['pctile']:.0f}  in50 {x['in50']}")


def agg(sel):
    if not sel:
        return None
    e = np.array([x["logerr"] for x in sel if x["logerr"] is not None])
    return dict(n=len(sel), mean_logerr=float(e.mean()), median_ratio=float(
        np.median([x["ratio"] for x in sel])), mae=float(np.abs(e).mean()),
        cov50=float(np.mean([x["in50"] for x in sel])),
        cov90=float(np.mean([x["in90"] for x in sel])))


OUT["agg"] = {}
for m in ("cases", "deaths"):
    sel = [x for x in scored if x["metric"] == m]
    OUT["agg"][m] = agg(sel)
    rounds = sorted({x["round"] for x in scored})
    last5 = rounds[-5:]
    OUT["agg"][m + "_last5rounds"] = agg([x for x in sel if x["round"] in last5])
    for h in ("+1", "+2", "+3", "+4"):
        OUT["agg"][f"{m}_{h}"] = agg([x for x in sel if x["horizon"] == h])

OUT["by_round"] = {}
for rnd in sorted({x["round"] for x in scored}):
    sel = [x for x in scored if x["round"] == rnd]
    OUT["by_round"][rnd] = dict(
        n=len(sel),
        mean_logerr=float(np.mean([x["logerr"] for x in sel if x["logerr"] is not None])))

print(f"last reported {LAST};  {len(scored)} fully-closed windows scored")
for m in ("cases", "deaths"):
    a = OUT["agg"][m]
    print(f"  {m:7s} n={a['n']:3d}  mean log(obs/med) {a['mean_logerr']:+.4f}"
          f"  median ratio {a['median_ratio']:.2f}  MAE {a['mae']:.3f}"
          f"  cov50 {a['cov50']:.2f}  cov90 {a['cov90']:.2f}")
    a5 = OUT["agg"][m + "_last5rounds"]
    print(f"          last 5 rounds n={a5['n']:3d}  bias {a5['mean_logerr']:+.4f}"
          f"  MAE {a5['mae']:.3f}  cov50 {a5['cov50']:.2f}  cov90 {a5['cov90']:.2f}")

print("\nwindows that closed SINCE the 2026-11-10 round was issued"
      " (horizon date after 2026-11-07):")
for x in scored:
    hd = x["window"].split(" -> ")[1]
    if hd > "2026-11-07":
        print(f"  {x['round']}  {x['metric']:6s} {x['horizon']}  {x['window']}"
              f"  {x['days']}d  obs {x['obs']:4d}  median {x['median']:7.0f}"
              f"  ratio {x['ratio']:.3f}  pctile {x['pctile']:.0f}"
              f"  in50 {x['in50']}  in90 {x['in90']}")

print("\nnot yet closed (pro-rated, NOT in any aggregate):")
for x in pending:
    print(f"  {x['round']}  {x['metric']:6s} {x['horizon']}  {x['window']}"
          f"  {x['elapsed_days']}/{x['days']}d  partial {x['observed_partial']:4d}"
          f"  pro-rated {x['prorated']:7.1f}  median {x['median']:7.0f}"
          f"  ratio {x['ratio']:.3f}")

print("\nround-by-round mean log error:")
print("  " + "  ".join(f"{r}:{v['mean_logerr']:+.3f}" for r, v in OUT["by_round"].items()))

p = os.path.join(HERE, "numbers_priorcheck_2026-11-24.json")
with open(p, "w") as f:
    json.dump(OUT, f, indent=1, default=str)
print("\nwrote", p)
