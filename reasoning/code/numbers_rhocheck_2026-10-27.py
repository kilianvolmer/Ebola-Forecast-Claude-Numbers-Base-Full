#!/usr/bin/env python3
"""The conditional question this round turns on.

The anchor week 2026-10-18..24 posted a death:case ratio of 0.550, +2.5 sd above the
preceding eight weeks.  The main backtest says "carry the most recent ratio forward
undiminished" (RHO_SHRINK_LONG = 0 minimises death MAE over all 58 points).  The recent-
regime AR(1) on the weekly ratio says the opposite (phi ~= 0 over the last 13 weeks).

Those two statements are not contradictory: the unconditional backtest is dominated by
origins whose anchor week was ORDINARY, where carrying the recent ratio is obviously
right.  What matters here is the conditional behaviour at origins whose anchor week was
itself an OUTLIER.  This script splits the backtest origins on that z-score and scores the
death side separately in each group, for a grid of RHO_SHRINK_LONG.

It also reports, for every historical week, how much of a ratio excursion the NEXT week
actually kept -- the direct empirical answer, free of any model.

Writes numbers_rhocheck_2026-10-27.json.
"""
from __future__ import annotations
import copy, datetime, importlib.util, json, math, os
import numpy as np

ROOT = "/home/user/Ebola-Forecast-Claude-Numbers-Base-Full"
spec = importlib.util.spec_from_file_location("nm", os.path.join(ROOT, "reasoning/code/numbers_model_2026-10-27.py"))
M = importlib.util.module_from_spec(spec); spec.loader.exec_module(M)
OUT = os.path.join(ROOT, "reasoning/code/numbers_rhocheck_2026-10-27.json")

CUTOFF = datetime.date(2026, 10, 27)
REPORT_LAG = 3
FULL = M.load_series(CUTOFF)
OBSMAP = {d: (c, k) for d, c, k in FULL}
R = {}

# ---------------------------------------------------------------- model-free part
print("A  model-free: how much of a weekly d/c excursion does the NEXT week keep?")
cum = M.daily_cum(FULL)
anchor = FULL[-1][0]
# rolling 7-day windows at every end date, so every phase offset is represented
ends, c7, d7 = [], [], []
dd = FULL[0][0] + datetime.timedelta(days=7)
while dd <= anchor:
    a, b = cum.get(dd - datetime.timedelta(days=7)), cum.get(dd)
    if a and b and (b[0] - a[0]) > 0:
        ends.append(dd); c7.append(b[0] - a[0]); d7.append(b[1] - a[1])
    dd += datetime.timedelta(days=1)
c7, d7 = np.array(c7), np.array(d7)
ldc = np.log(d7 / c7)

rows = []
for i in range(8 * 7, len(ends) - 7):
    # baseline: the eight NON-OVERLAPPING weeks before this one, same phase
    base = [ldc[i - 7 * k] for k in range(1, 9)]
    mu, sd = float(np.mean(base)), float(np.std(base, ddof=1))
    if sd <= 0:
        continue
    z = (ldc[i] - mu) / sd
    kept = (ldc[i + 7] - mu) / (ldc[i] - mu) if abs(ldc[i] - mu) > 1e-9 else None
    rows.append(dict(end=str(ends[i]), z=z, dev=ldc[i] - mu, kept=kept))
R["excursions"] = rows
hi = [r for r in rows if abs(r["z"]) >= 1.5]
hi2 = [r for r in rows if abs(r["z"]) >= 2.0]
allr = [r for r in rows if r["kept"] is not None]
print("   n=%d weekly readings with an 8-week same-phase baseline" % len(rows))
for lab, sel in (("all", allr), ("|z| >= 1.5", hi), ("|z| >= 2.0", hi2)):
    k = np.array([r["kept"] for r in sel if r["kept"] is not None])
    if len(k) == 0:
        continue
    print("   %-11s n=%3d  fraction of the excursion kept next week: mean %+.3f  median %+.3f"
          % (lab, len(k), float(k.mean()), float(np.median(k))))
    R["kept_" + lab.replace(" ", "").replace(">=", "ge")] = dict(
        n=int(len(k)), mean=float(k.mean()), median=float(np.median(k)))
print("   (these rolling readings overlap 6/7 with their neighbours, so n overstates"
      " the independent information; the |z|>=2 group is the relevant one and is thin)")

# ---------------------------------------------------------------- model part
print("\nB  backtest origins split on the anchor week's own d/c z-score")
ORIGINS = []
d = datetime.date(2026, 6, 30)
while d <= datetime.date(2026, 10, 20):
    ORIGINS.append(d); d += datetime.timedelta(days=7)

FR = []
for o in ORIGINS:
    trunc = o - datetime.timedelta(days=REPORT_LAG)
    obs = [r for r in FULL if r[0] <= trunc]
    if len(obs) < 60:
        continue
    ad, ac, adh, hz = M.frame(obs, o)
    cm = M.daily_cum(obs)

    def wkdc(b):
        e = ad - datetime.timedelta(days=7 * b); s = e - datetime.timedelta(days=7)
        if s not in cm or e not in cm:
            return None
        dc = cm[e][0] - cm[s][0]
        return math.log((cm[e][1] - cm[s][1]) / dc) if dc > 0 else None

    cur = wkdc(0)
    base = [wkdc(b) for b in range(1, 9)]
    base = [x for x in base if x is not None]
    if cur is None or len(base) < 5:
        continue
    z = (cur - np.mean(base)) / np.std(base, ddof=1)
    t = []
    for i, h in enumerate(hz):
        s = ad if i == 0 else h - datetime.timedelta(days=7)
        t.append((OBSMAP[h][0] - OBSMAP[s][0], OBSMAP[h][1] - OBSMAP[s][1])
                 if (h in OBSMAP and s in OBSMAP) else None)
    if not any(t):
        continue
    FR.append(dict(origin=o, obs=obs, ad=ad, hz=hz, truth=t, z=float(z)))

print("   origin / anchor / anchor-week d/c z-score:")
for fr in FR:
    print("      %s  anchor %s  z = %+.2f  (%d scoreable)"
          % (fr["origin"], fr["ad"], fr["z"], sum(1 for x in fr["truth"] if x)))
R["origin_z"] = [dict(origin=str(f["origin"]), anchor=str(f["ad"]), z=f["z"]) for f in FR]


def central(est, ad, hz, P):
    T = (hz[-1] - ad).days
    k = np.arange(1, T + 1)
    mu = est["L0"] * np.exp(est["r0"] * np.cumsum(P["DAMP"] ** ((k - 1) / 7.0)))
    lag = int(P["DEATH_LAG_DAYS"])
    mu_d = np.concatenate([np.full(lag, est["L0"]), mu[:T - lag]]) if lag else mu
    b = [(h - ad).days for h in hz]; s = [0] + b[:3]
    return [float(est["rho"] * mu_d[s[i]:b[i]].sum()) for i in range(4)]


BASE = copy.deepcopy(M.PARAMS)
BASE["GROWTH_PERSISTENCE_WEIGHT"] = 0.55
BASE["DEATH_LEVEL_WINDOW_WEIGHTS"] = {7: 1.0}
BASE["RHO_ADJ"] = 1.0

ZCUT = 1.0
print("\n   death scores by RHO_SHRINK_LONG, split at |anchor-week z| = %.1f" % ZCUT)
R["split"] = {}
for s_ in [0.0, 0.15, 0.30, 0.45, 0.60, 0.80]:
    P = copy.deepcopy(BASE); P["RHO_SHRINK_LONG"] = s_
    grp = {"low": [], "high": []}
    for fr in FR:
        est = M.estimate(fr["obs"], fr["ad"], P)
        dd_ = central(est, fr["ad"], fr["hz"], P)
        g = "high" if abs(fr["z"]) >= ZCUT else "low"
        for i, t in enumerate(fr["truth"]):
            if t:
                grp[g].append(math.log(max(t[1], 1) / dd_[i]))
    rec = {}
    for g in ("low", "high"):
        a = np.array(grp[g])
        rec[g] = dict(n=int(len(a)), bias=float(a.mean()), mae=float(np.abs(a).mean())) if len(a) else None
    R["split"]["%.2f" % s_] = rec
    print("      shrink %.2f   low|z| n=%2d bias %+.3f MAE %.3f   |   high|z| n=%2d bias %+.3f MAE %.3f"
          % (s_, rec["low"]["n"], rec["low"]["bias"], rec["low"]["mae"],
             rec["high"]["n"], rec["high"]["bias"], rec["high"]["mae"]))

print("\nC  what each RHO_SHRINK_LONG implies at THIS anchor")
R["this_anchor"] = {}
for s_ in [0.0, 0.15, 0.30, 0.45, 0.55, 0.60, 0.80, 1.0]:
    P = copy.deepcopy(BASE); P["RHO_SHRINK_LONG"] = s_
    est = M.estimate(FULL, FULL[-1][0], P)
    R["this_anchor"]["%.2f" % s_] = dict(rho=est["rho"], weekly_deaths=est["rho"] * est["L0"] * 7,
                                         rho_short=est["rho_short"], rho_long=est["rho_long"],
                                         implied_persistence=1.0 - s_)
    print("   shrink %.2f (persistence %.2f): rho %.4f  -> %.0f deaths/week at L0=%.2f"
          % (s_, 1 - s_, est["rho"], est["rho"] * est["L0"] * 7, est["L0"]))

with open(OUT, "w") as f:
    json.dump(R, f, indent=1, default=str)
print("\nwrote", OUT)
