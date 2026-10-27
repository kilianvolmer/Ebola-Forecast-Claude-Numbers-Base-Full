#!/usr/bin/env python3
"""Supplementary diagnostics, round 2026-10-27.  Focused on the three things that
changed since the previous round:

  K  day-of-week structure in the daily reported increments (the +1 window is 8 days
     and contains TWO Sundays, so a flat daily rate x 8 may mis-state it)
  L  the death step: is the week ending 2026-10-24 (280 deaths, d/c 0.550) a level
     change, a lag effect, or weekly noise?  Lagged case-to-death cross-correlation.
  M  how unusual a 7-day death total of 280 and a weekly d/c of 0.550 are, historically
  N  right-truncation / anchor-row sanity check
Writes numbers_diag2_2026-10-27.json.
"""
from __future__ import annotations
import csv, datetime, json, math, os
import numpy as np

ROOT = "/home/user/Ebola-Forecast-Claude-Numbers-Base-Full"
SERIES = os.path.join(ROOT, "data/processed/DRC_numerical_data_daily.csv")
OUT = os.path.join(ROOT, "reasoning/code/numbers_diag2_2026-10-27.json")
CUTOFF = datetime.date(2026, 10, 27)
DUMP_END = datetime.date(2026, 7, 22)

obs = []
with open(SERIES) as f:
    for r in csv.DictReader(f):
        if r["nom"] != "DRC":
            continue
        d = datetime.date.fromisoformat(r["date"])
        if d > CUTOFF:
            continue
        c, k = r["national_cumulative_confirmed_cases"].strip(), r["national_cumulative_confirmed_deaths"].strip()
        if c and k:
            obs.append((d, int(c), int(k)))
obs.sort()
anchor_date, A_C, A_D = obs[-1]
ivs = [(obs[i-1][0], obs[i][0], (obs[i][0]-obs[i-1][0]).days,
        obs[i][1]-obs[i-1][1], obs[i][2]-obs[i-1][2]) for i in range(1, len(obs))]
cum = {}
for i in range(len(obs) - 1):
    a, b = obs[i], obs[i + 1]
    n = (b[0] - a[0]).days
    for j in range(n):
        cum[a[0] + datetime.timedelta(days=j)] = (a[1] + (b[1]-a[1])*j/n, a[2] + (b[2]-a[2])*j/n)
cum[obs[-1][0]] = (float(obs[-1][1]), float(obs[-1][2]))

R = {"anchor_date": str(anchor_date), "anchor_cases": A_C, "anchor_deaths": A_D}

# ---- K  day-of-week structure -----------------------------------------------------
print("K  day-of-week structure of 1-day reported increments")
DOW = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
R["dow"] = {}
for span, label in ((56, "last 56 days"), (28, "last 28 days")):
    lo = anchor_date - datetime.timedelta(days=span)
    sub = [iv for iv in ivs if iv[1] > lo and iv[2] == 1 and iv[1] != DUMP_END]
    gm_c = float(np.mean([iv[3] for iv in sub]))
    gm_d = float(np.mean([iv[4] for iv in sub]))
    blk = {}
    print("  %s (n=%d, mean cases/day %.2f, deaths/day %.2f)" % (label, len(sub), gm_c, gm_d))
    for w in range(7):
        xs = [iv for iv in sub if iv[1].weekday() == w]
        if not xs:
            continue
        mc = float(np.mean([x[3] for x in xs]))
        md = float(np.mean([x[4] for x in xs]))
        blk[DOW[w]] = dict(n=len(xs), cases=mc, deaths=md,
                           rel_cases=mc / gm_c, rel_deaths=md / gm_d)
        print("     %s n=%d  cases %6.2f (x%.3f)   deaths %6.2f (x%.3f)"
              % (DOW[w], len(xs), mc, mc / gm_c, md, md / gm_d))
    R["dow"][label] = blk
# Effect of an 8-day window containing two Sundays, using the 56-day relatives
rel = R["dow"]["last 56 days"]
days8 = [(anchor_date + datetime.timedelta(days=i)).weekday() for i in range(1, 9)]
days7 = [(anchor_date + datetime.timedelta(days=i)).weekday() for i in range(9, 16)]
f8 = sum(rel[DOW[w]]["rel_cases"] for w in days8) / 8.0
f7 = sum(rel[DOW[w]]["rel_cases"] for w in days7) / 7.0
f8d = sum(rel[DOW[w]]["rel_deaths"] for w in days8) / 8.0
R["dow_window_factor"] = dict(plus1_8day_cases=f8, plus2_7day_cases=f7, plus1_8day_deaths=f8d)
print("  +1 window (8 d, %s) mean DOW factor: cases x%.4f deaths x%.4f ; +2 window (7 d) x%.4f"
      % ("".join(DOW[w][0] for w in days8), f8, f8d, f7))
print("  -> a flat daily rate times 8 would mis-state the +1 case window by %.1f%%" % ((f8 - 1) * 100))

# ---- L  lagged case->death cross-correlation --------------------------------------
print("\nL  lagged case->death relationship on rolling 7-day totals")
ends, c7, d7 = [], [], []
dd0 = obs[0][0] + datetime.timedelta(days=7)
while dd0 <= anchor_date:
    if dd0 in cum and dd0 - datetime.timedelta(days=7) in cum:
        a, b = cum[dd0 - datetime.timedelta(days=7)], cum[dd0]
        ends.append(dd0); c7.append(b[0] - a[0]); d7.append(b[1] - a[1])
    dd0 += datetime.timedelta(days=1)
c7 = np.array(c7); d7 = np.array(d7)
R["lag_corr"] = {}
for lag in range(0, 22, 2):
    if lag == 0:
        x, y = c7, d7
    else:
        x, y = c7[:-lag], d7[lag:]
    if len(x) < 30:
        continue
    lx, ly = np.log(np.maximum(x, 1)), np.log(np.maximum(y, 1))
    r = float(np.corrcoef(lx, ly)[0, 1])
    R["lag_corr"][str(lag)] = r
    print("   lag %2dd  corr(log 7d cases, log 7d deaths) = %.3f" % (lag, r))
best = max(R["lag_corr"], key=lambda k: R["lag_corr"][k])
R["best_lag"] = int(best)
print("   best lag = %s days (corr %.3f)" % (best, R["lag_corr"][best]))

# ---- M  how unusual is the anchor week's death total / ratio ----------------------
print("\nM  anchor-aligned weekly death totals and d/c ratios, with z-scores")
wk = []
for b in range(14):
    e = anchor_date - datetime.timedelta(days=7 * b)
    s = e - datetime.timedelta(days=7)
    if s not in cum:
        break
    wk.append(dict(end=str(e), cases=cum[e][0]-cum[s][0], deaths=cum[e][1]-cum[s][1]))
wk.reverse()
dcs = np.array([w["deaths"] / w["cases"] for w in wk])
R["weekly_dc"] = [float(x) for x in dcs]
prev8 = dcs[-9:-1]
print("   last 13 weekly d/c:", " ".join("%.3f" % x for x in dcs[-13:]))
print("   previous 8 weeks (excl. anchor week): mean %.4f sd %.4f ; anchor week %.4f -> z = %+.2f"
      % (prev8.mean(), prev8.std(ddof=1), dcs[-1], (dcs[-1] - prev8.mean()) / prev8.std(ddof=1)))
R["dc_prev8_mean"] = float(prev8.mean()); R["dc_prev8_sd"] = float(prev8.std(ddof=1))
R["dc_anchor_z"] = float((dcs[-1] - prev8.mean()) / prev8.std(ddof=1))
dthw = np.array([w["deaths"] for w in wk])
l = np.log(dthw[-9:-1])
print("   weekly DEATH totals (last 13):", " ".join("%.0f" % x for x in dthw[-13:]))
print("   log-scale z of the anchor week's 280 against the previous 8 weeks: %+.2f"
      % ((math.log(dthw[-1]) - l.mean()) / l.std(ddof=1)))
R["deaths_anchor_logz"] = float((math.log(dthw[-1]) - l.mean()) / l.std(ddof=1))
# rolling 7-day death totals: how many of the last 10 readings exceed the previous band?
roll = d7[-21:]
print("   rolling 7-day death totals, last 21 readings:", " ".join("%.0f" % x for x in roll))
R["rolling7_deaths_last21"] = [float(x) for x in roll]
# split the week: first 3 days vs last 4 days of the anchor week
last7 = [iv for iv in ivs if iv[1] > anchor_date - datetime.timedelta(days=7) and iv[2] == 1]
print("   anchor week daily deaths:", [iv[4] for iv in last7], " cases:", [iv[3] for iv in last7])
R["anchor_week_daily"] = dict(deaths=[iv[4] for iv in last7], cases=[iv[3] for iv in last7])

# how often historically did a 7-day death total rise >=20% wk/wk and then stay up?
print("\n   historical persistence of a >=15% week-on-week jump in 7-day deaths")
jumps = []
for i in range(14, len(d7) - 14):
    if d7[i] / max(d7[i - 7], 1) >= 1.15:
        jumps.append(dict(end=str(ends[i]), ratio=float(d7[i] / d7[i - 7]),
                          next7=float(d7[i + 7] / d7[i]),
                          next14=float(d7[i + 14] / d7[i])))
R["jump_episodes"] = jumps
if jumps:
    nx = np.array([j["next7"] for j in jumps])
    print("   n=%d episodes; following week's 7-day death total / the jump week: mean %.3f median %.3f"
          % (len(jumps), nx.mean(), np.median(nx)))
    R["jump_next7_mean"] = float(nx.mean()); R["jump_next7_median"] = float(np.median(nx))
    for j in jumps[-8:]:
        print("      %s  jump x%.2f -> next7 x%.2f  next14 x%.2f" % (j["end"], j["ratio"], j["next7"], j["next14"]))

# ---- N  right-truncation / anchor-row sanity -------------------------------------
print("\nN  anchor row vs local means")
l7c = cum[anchor_date][0] - cum[anchor_date - datetime.timedelta(days=7)][0]
l7d = cum[anchor_date][1] - cum[anchor_date - datetime.timedelta(days=7)][1]
last = ivs[-1]
print("   anchor day posts +%d cases, +%d deaths; trailing 7-day means %.2f / %.2f per day"
      % (last[3], last[4], l7c / 7, l7d / 7))
R["anchor_row"] = dict(dcases=last[3], ddeaths=last[4], mean7_cases=l7c/7, mean7_deaths=l7d/7)
print("   no revision test: 2026-10-18 = %d/%d (previous round's anchor was 9552/4602)"
      % (cum[datetime.date(2026,10,18)][0], cum[datetime.date(2026,10,18)][1]))
R["revision_check_1018"] = [cum[datetime.date(2026,10,18)][0], cum[datetime.date(2026,10,18)][1]]
R["revision_check_1011"] = [cum[datetime.date(2026,10,11)][0], cum[datetime.date(2026,10,11)][1]]
R["revision_check_1004"] = [cum[datetime.date(2026,10,4)][0], cum[datetime.date(2026,10,4)][1]]

with open(OUT, "w") as f:
    json.dump(R, f, indent=1, default=str)
print("\nwrote", OUT)

# ---- O  how persistent is a deviation in the weekly death:case ratio? -------------
# This is THE judgment the 2026-10-27 round turns on: the anchor week's d/c of 0.550 is
# +2.5 sd above the previous 8 weeks.  How much of such a deviation does the next week
# keep?  AR(1) on log(d/c) over weekly windows.  Non-overlapping anchor-aligned weeks are
# the clean sample (n small); rolling 7-day windows at 7-day spacing from every phase
# offset give 7 interleaved non-overlapping samples, pooled for power.
print("\nO  AR(1) persistence of the weekly death:case ratio")


def ar1(xs):
    x = np.array(xs[:-1]); y = np.array(xs[1:])
    if len(x) < 4:
        return None
    b, a = np.polyfit(x - x.mean(), y, 1)
    return float(b), len(x)


aligned = [math.log(w["deaths"] / w["cases"]) for w in wk]
r_al = ar1(aligned)
print("   anchor-aligned non-overlapping weeks: n=%d  AR(1) phi = %.3f" % (r_al[1], r_al[0]))
R["ar1_aligned"] = dict(phi=r_al[0], n=r_al[1])

phis = []
for off in range(7):
    xs = []
    i = len(ends) - 1 - off
    while i - 7 >= 0:
        xs.append(math.log(d7[i] / c7[i]))
        i -= 7
    xs.reverse()
    r = ar1(xs)
    if r:
        phis.append(r[0])
print("   seven interleaved non-overlapping phases: phi =", " ".join("%.3f" % p for p in phis))
print("   pooled mean phi = %.3f  (sd %.3f)" % (float(np.mean(phis)), float(np.std(phis, ddof=1))))
R["ar1_phases"] = [float(p) for p in phis]
R["ar1_pooled"] = float(np.mean(phis))

# the same question for the weekly DEATH LEVEL and the weekly CASE LEVEL
for nm, arr in (("log weekly deaths", [math.log(w["deaths"]) for w in wk]),
                ("log weekly cases", [math.log(w["cases"]) for w in wk])):
    r = ar1(arr)
    print("   %-20s anchor-aligned AR(1) phi = %.3f (n=%d)" % (nm, r[0], r[1]))
    R["ar1_" + nm.replace(" ", "_")] = dict(phi=r[0], n=r[1])

# implied one-week-ahead expectation for the d/c ratio
mu_log = float(np.mean(aligned[:-1]))
cur = aligned[-1]
for phi in (0.0, R["ar1_pooled"], r_al[0], 1.0):
    print("   phi=%.3f -> E[next week d/c] = exp(%.4f + %.3f*(%.4f-%.4f)) = %.4f"
          % (phi, mu_log, phi, cur, mu_log, math.exp(mu_log + phi * (cur - mu_log))))
R["dc_mean_log_prev"] = mu_log
R["dc_implied"] = {("%.3f" % phi): math.exp(mu_log + phi * (cur - mu_log))
                   for phi in (0.0, R["ar1_pooled"], r_al[0], 1.0)}

with open(OUT, "w") as f:
    json.dump(R, f, indent=1, default=str)
print("\nrewrote", OUT)
