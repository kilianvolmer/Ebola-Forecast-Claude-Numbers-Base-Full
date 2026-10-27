#!/usr/bin/env python3
"""Score every prior round of this task against what the series has since reported.

Round 2026-10-27.  Window definition exactly as specified:
  +1  new = reported increase from anchor_date (exclusive) to horizon_date (inclusive)
  +2..+4 new = reported increase over the 7 days ending horizon_date
A window is scored only if BOTH its endpoints are reported dates in the series.
If a window's end is NOT yet reported but a later reported date exists, the window is
reported as OPEN; if it is open but partially elapsed, the elapsed part is printed as a
PARTIAL diagnostic (pro-rated to the full window) and flagged, never mixed into the score.

Writes numbers_priorcheck_2026-10-27.json.
"""
from __future__ import annotations
import csv, datetime, glob, json, math, os
import numpy as np

ROOT = "/home/user/Ebola-Forecast-Claude-Numbers-Base-Full"
SERIES = os.path.join(ROOT, "data/processed/DRC_numerical_data_daily.csv")
OUT = os.path.join(ROOT, "reasoning/code/numbers_priorcheck_2026-10-27.json")
CUTOFF = datetime.date(2026, 10, 27)

obs = {}
with open(SERIES) as f:
    for r in csv.DictReader(f):
        if r["nom"] != "DRC":
            continue
        d = datetime.date.fromisoformat(r["date"])
        if d > CUTOFF:
            continue
        c, k = r["national_cumulative_confirmed_cases"].strip(), r["national_cumulative_confirmed_deaths"].strip()
        if c and k:
            obs[d] = (int(c), int(k))
last_reported = max(obs)

QC = ["lo90","lo80","lo70","lo60","lo50","lo40","lo30","lo20","lo10","median",
      "hi10","hi20","hi30","hi40","hi50","hi60","hi70","hi80","hi90"]
QP = [5,10,15,20,25,30,35,40,45,50,55,60,65,70,75,80,85,90,95]

rows = []
for path in sorted(glob.glob(os.path.join(ROOT, "forecasts/numbers/*_full.csv"))):
    with open(path) as f:
        for r in csv.DictReader(f):
            r["_file"] = os.path.basename(path)
            rows.append(r)

scored, open_windows, partials = [], [], []
for r in rows:
    if r["type"] != "new" or r["country"] != "DRC":
        continue
    hd = datetime.date.fromisoformat(r["horizon_date"])
    ad = datetime.date.fromisoformat(r["anchor_date"])
    start = ad if r["horizon"] == "+1" else hd - datetime.timedelta(days=7)
    mi = 0 if r["metric"] == "cases" else 1
    med = float(r["median"])
    if hd in obs and start in obs:
        o = obs[hd][mi] - obs[start][mi]
        # The first nine rounds published only median/lo50/hi50/lo90/hi90.  Score the
        # quantiles each file actually carries; coverage flags use lo50/hi50, lo90/hi90.
        have = [(c, QP[i]) for i, c in enumerate(QC) if c in r and r[c].strip() != ""]
        qs = [float(r[c]) for c, _ in have]
        pct = None
        for (c, p_), q in zip(have, qs):
            if o <= q:
                pct = p_
                break
        if pct is None:
            pct = 97
        q50lo, q50hi = float(r["lo50"]), float(r["hi50"])
        q90lo, q90hi = float(r["lo90"]), float(r["hi90"])
        scored.append(dict(round=r["forecast_date"], metric=r["metric"], hz=r["horizon"],
                           start=str(start), end=str(hd), days=(hd - start).days,
                           observed=o, median=med, ratio=(o / med if med > 0 else None),
                           logratio=(math.log(o / med) if o > 0 and med > 0 else None),
                           approx_pct=pct,
                           n_quantiles=len(qs),
                           in50=(q50lo <= o <= q50hi), in90=(q90lo <= o <= q90hi)))
    else:
        rec = dict(round=r["forecast_date"], metric=r["metric"], hz=r["horizon"],
                   start=str(start), end=str(hd), median=med, status="open")
        if start in obs and last_reported > start:
            el = (min(last_reported, hd) - start).days
            full = (hd - start).days
            if el > 0:
                partial = obs[min(last_reported, hd)][mi] - obs[start][mi]
                rec.update(elapsed_days=el, full_days=full, partial_observed=partial,
                           prorated=partial * full / el,
                           prorated_ratio=(partial * full / el) / med if med > 0 else None)
                partials.append(rec)
        open_windows.append(rec)

R = dict(last_reported=str(last_reported), n_scored=len(scored),
         n_open=len(open_windows), scored=scored, partials=partials)

print("series last reported date:", last_reported)
print("fully-closed prior windows scored:", len(scored))


def summarise(sel, label):
    if not sel:
        return None
    lr = np.array([s["logratio"] for s in sel if s["logratio"] is not None])
    s = dict(n=len(sel), bias=float(lr.mean()), mae=float(np.abs(lr).mean()),
             median_ratio=float(np.median([x["ratio"] for x in sel])),
             cov50=float(np.mean([x["in50"] for x in sel])),
             cov90=float(np.mean([x["in90"] for x in sel])))
    print("  %-28s n=%3d bias %+.3f  MAE %.3f  medratio %.2f  cov50 %.2f  cov90 %.2f"
          % (label, s["n"], s["bias"], s["mae"], s["median_ratio"], s["cov50"], s["cov90"]))
    return s


print("\nOverall, all closed windows, all rounds")
R["summary"] = {}
R["summary"]["cases"] = summarise([s for s in scored if s["metric"] == "cases"], "cases")
R["summary"]["deaths"] = summarise([s for s in scored if s["metric"] == "deaths"], "deaths")

print("\nBy horizon")
for hz in ("+1", "+2", "+3", "+4"):
    for m in ("cases", "deaths"):
        R["summary"]["%s %s" % (m, hz)] = summarise(
            [s for s in scored if s["metric"] == m and s["hz"] == hz], "%s %s" % (m, hz))

print("\nLast 5 rounds only (the overhauled method)")
recent_rounds = sorted({s["round"] for s in scored})[-5:]
R["recent_rounds"] = recent_rounds
for m in ("cases", "deaths"):
    R["summary"]["recent %s" % m] = summarise(
        [s for s in scored if s["metric"] == m and s["round"] in recent_rounds],
        "recent5 %s" % m)

print("\nPer round, mean log(obs/median) over its closed windows")
R["per_round"] = {}
for rd in sorted({s["round"] for s in scored}):
    sel = [s for s in scored if s["round"] == rd and s["logratio"] is not None]
    lr = np.array([s["logratio"] for s in sel])
    R["per_round"][rd] = dict(n=len(sel), bias=float(lr.mean()))
    print("   %s  n=%2d  bias %+.3f" % (rd, len(sel), lr.mean()))

print("\nEvery window closed since the 2026-10-20 round was issued (start >= 2026-10-10)")
R["newly_closed"] = []
for s in scored:
    if datetime.date.fromisoformat(s["start"]) >= datetime.date(2026, 10, 10):
        R["newly_closed"].append(s)
        print("   %s %-6s %s  %s->%s (%dd)  obs %4d  med %6.1f  ratio %.3f  pct~%d  in50 %s in90 %s"
              % (s["round"], s["metric"], s["hz"], s["start"], s["end"], s["days"],
                 s["observed"], s["median"], s["ratio"], s["approx_pct"], s["in50"], s["in90"]))

print("\nOPEN windows from the 2026-10-20 round, with the elapsed part pro-rated")
R["prior_round_partials"] = []
for p in partials:
    if p["round"] == "2026-10-20":
        R["prior_round_partials"].append(p)
        print("   %s %-6s %s  %s->%s  elapsed %d/%d d  partial obs %d  pro-rated %.1f  vs median %.1f  ratio %.3f"
              % (p["round"], p["metric"], p["hz"], p["start"], p["end"],
                 p["elapsed_days"], p["full_days"], p["partial_observed"],
                 p["prorated"], p["median"], p["prorated_ratio"]))

with open(OUT, "w") as f:
    json.dump(R, f, indent=1, default=str)
print("\nwrote", OUT)
