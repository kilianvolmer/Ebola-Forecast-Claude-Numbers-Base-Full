#!/usr/bin/env python3
"""Series diagnostics for the DRC confirmed case/death numbers forecast, round 2026-10-27.

Reads ONLY data/processed/DRC_numerical_data_daily.csv.
Writes reasoning/code/numbers_diag_2026-10-27.json and prints every block quoted in the
reasoning document.  No forecast values are produced here.

Blocks:
  A  frame (anchor, horizons, bridging-interval length)
  B  reported intervals near the anchor
  C  trailing 7-day totals (rolling)
  D  anchor-aligned weekly totals (multiples of 7 days back from the anchor)
  E  interval-censored quasi-Poisson growth fits over many trailing windows
  F  log-linear regressions on anchor-aligned weekly totals
  G  dispersion (negative-binomial k) of daily increments
  H  trailing mean daily rates over anchor-aligned windows
  I  gap / bulk-reclassification census
  J  the three series-only baselines, evaluated at this anchor on this round's frame
"""
from __future__ import annotations
import csv, datetime, json, math, os
import numpy as np

ROOT = "/home/user/Ebola-Forecast-Claude-Numbers-Base-Full"
SERIES = os.path.join(ROOT, "data/processed/DRC_numerical_data_daily.csv")
OUT = os.path.join(ROOT, "reasoning/code/numbers_diag_2026-10-27.json")

FORECAST_DATE = datetime.date(2026, 10, 27)
CUTOFF = datetime.date(2026, 10, 27)
DUMP_END = datetime.date(2026, 7, 22)   # the single bulk reclassification in the record


# ---------------------------------------------------------------- data
def load_series(cutoff):
    out = []
    with open(SERIES) as f:
        for r in csv.DictReader(f):
            if r["nom"] != "DRC":
                continue
            d = datetime.date.fromisoformat(r["date"])
            if d > cutoff:
                continue
            c = r["national_cumulative_confirmed_cases"].strip()
            k = r["national_cumulative_confirmed_deaths"].strip()
            if c and k:
                out.append((d, int(c), int(k)))
    out.sort()
    return out


def daily_cum(obs):
    cum = {}
    for i in range(len(obs) - 1):
        a, b = obs[i], obs[i + 1]
        n = (b[0] - a[0]).days
        for j in range(n):
            cum[a[0] + datetime.timedelta(days=j)] = (a[1] + (b[1] - a[1]) * j / n,
                                                      a[2] + (b[2] - a[2]) * j / n)
    cum[obs[-1][0]] = (float(obs[-1][1]), float(obs[-1][2]))
    return cum


def intervals(obs):
    return [(obs[i-1][0], obs[i][0], (obs[i][0]-obs[i-1][0]).days,
             obs[i][1]-obs[i-1][1], obs[i][2]-obs[i-1][2]) for i in range(1, len(obs))]


def qp_growth(ivs, anchor_date, metric_idx):
    """Interval-censored quasi-Poisson log-linear growth rate r/day; returns (r, se, n)."""
    if len(ivs) < 3:
        return None
    t = np.array([((s - anchor_date).days + (e - anchor_date).days) / 2.0 for s, e, n, _, _ in ivs])
    nd = np.array([float(n) for _, _, n, _, _ in ivs])
    y = np.array([float(iv[3] if metric_idx == 0 else iv[4]) for iv in ivs])
    if y.sum() <= 0:
        return None
    beta = np.array([math.log(max(y.sum() / nd.sum(), 1e-6)), 0.0])
    X = np.column_stack([np.ones_like(t), t])
    for _ in range(100):
        mu = np.exp(np.clip(beta[0] + beta[1] * t + np.log(nd), -20, 20))
        z = (beta[0] + beta[1] * t) + (y - mu) / np.maximum(mu, 1e-9)
        W = np.diag(mu)
        try:
            new = np.linalg.solve(X.T @ W @ X, X.T @ W @ z)
        except np.linalg.LinAlgError:
            return None
        if np.max(np.abs(new - beta)) < 1e-11:
            beta = new
            break
        beta = new
    mu = np.exp(beta[0] + beta[1] * t + np.log(nd))
    phi = (((y - mu) ** 2) / np.maximum(mu, 1e-9)).sum() / max(len(y) - 2, 1)
    cov = phi * np.linalg.inv(X.T @ np.diag(mu) @ X)
    return float(beta[1]), float(math.sqrt(max(cov[1, 1], 0.0))), len(y)


# ---------------------------------------------------------------- run
obs = load_series(CUTOFF)
cum = daily_cum(obs)
ivs = intervals(obs)
anchor_date, A_C, A_D = obs[-1]
R = {"n_rows_both_metrics": len(obs), "first_date": str(obs[0][0]), "anchor_date": str(anchor_date),
     "anchor_cases": A_C, "anchor_deaths": A_D,
     "anchor_weekday": anchor_date.strftime("%A")}

# A  frame
hz, d = [], FORECAST_DATE + datetime.timedelta(days=1)
while len(hz) < 4:
    if d.weekday() == 6:
        hz.append(d)
    d += datetime.timedelta(days=1)
R["horizons"] = [str(x) for x in hz]
R["days_from_anchor"] = [(x - anchor_date).days for x in hz]
R["window_lengths"] = [R["days_from_anchor"][0]] + [7, 7, 7]
print("A  anchor %s (%s)  cases %d  deaths %d   cumCFR %.4f"
      % (anchor_date, R["anchor_weekday"], A_C, A_D, A_D / A_C))
print("   horizons", R["horizons"], " days_from_anchor", R["days_from_anchor"],
      " +1 bridge =", R["window_lengths"][0], "days")

# B  recent reported intervals
print("\nB  last 16 reported intervals (end, n_days, dcases, ddeaths, cases/day, d/c)")
R["recent_intervals"] = []
for s, e, n, dc, dd in ivs[-16:]:
    row = dict(start=str(s), end=str(e), n=n, dcases=dc, ddeaths=dd,
               cases_per_day=dc / n, dc_ratio=(dd / dc if dc else None))
    R["recent_intervals"].append(row)
    print("   %s  %d  %4d %4d   %6.2f  %s"
          % (e, n, dc, dd, dc / n, ("%.3f" % (dd / dc)) if dc else "-"))

# C  rolling trailing 7-day totals
print("\nC  trailing 7-day totals (rolling, from interpolated cumulative)")
R["trailing7"] = []
dd0 = obs[0][0] + datetime.timedelta(days=7)
while dd0 <= anchor_date:
    if dd0 in cum and (dd0 - datetime.timedelta(days=7)) in cum:
        a = cum[dd0 - datetime.timedelta(days=7)]
        b = cum[dd0]
        R["trailing7"].append(dict(end=str(dd0), cases=b[0] - a[0], deaths=b[1] - a[1]))
    dd0 += datetime.timedelta(days=1)
for row in R["trailing7"][-16:]:
    print("   %s  cases %6.1f  deaths %6.1f  d/c %.3f"
          % (row["end"], row["cases"], row["deaths"], row["deaths"] / row["cases"]))

# D  anchor-aligned weekly totals (7-day blocks counted back from the anchor)
print("\nD  anchor-aligned weekly totals (7-day blocks ending %s and before)" % anchor_date)
R["weekly_anchor_aligned"] = []
for b in range(14):
    e = anchor_date - datetime.timedelta(days=7 * b)
    s = e - datetime.timedelta(days=7)
    if s not in cum or e not in cum:
        break
    wc = cum[e][0] - cum[s][0]
    wd = cum[e][1] - cum[s][1]
    R["weekly_anchor_aligned"].append(dict(end=str(e), cases=wc, deaths=wd, dc=wd / wc))
R["weekly_anchor_aligned"].reverse()
for row in R["weekly_anchor_aligned"]:
    print("   wk ending %s  cases %6.1f  deaths %6.1f  d/c %.3f"
          % (row["end"], row["cases"], row["deaths"], row["dc"]))

# E  quasi-Poisson growth fits
print("\nE  interval-censored quasi-Poisson fits at the anchor (2026-07-22 dump interval dropped)")
R["qp_fits"] = {}
for W in [7, 10, 14, 17, 21, 24, 28, 35, 42, 49, 56, 63, 70]:
    lo = anchor_date - datetime.timedelta(days=W)
    sub = [iv for iv in ivs if iv[1] > lo and iv[1] != DUMP_END]
    fc = qp_growth(sub, anchor_date, 0)
    fd = qp_growth(sub, anchor_date, 1)
    if fc is None:
        continue
    R["qp_fits"][str(W)] = dict(r=fc[0], se=fc[1], n=fc[2], weekly=math.exp(7 * fc[0]),
                                t=fc[0] / fc[1] if fc[1] else None,
                                r_d=(fd[0] if fd else None),
                                weekly_d=(math.exp(7 * fd[0]) if fd else None))
    print("   %3dd  cases r=%+.5f/day  x%.4f/wk  t=%+.2f   | deaths r=%+.5f  x%.4f/wk"
          % (W, fc[0], math.exp(7 * fc[0]), fc[0] / fc[1] if fc[1] else float('nan'),
             fd[0] if fd else float('nan'), math.exp(7 * fd[0]) if fd else float('nan')))

# F  log-linear regressions on the anchor-aligned weekly totals
print("\nF  log-linear regression on anchor-aligned weekly totals")
R["weekly_regressions"] = {}
wk = R["weekly_anchor_aligned"]
for n in range(3, min(len(wk), 12) + 1):
    sub = wk[-n:]
    x = np.arange(n, dtype=float)
    for metric in ("cases", "deaths"):
        y = np.log(np.array([max(s[metric], 1.0) for s in sub]))
        b, a = np.polyfit(x, y, 1)
        resid = y - (a + b * x)
        sd = float(np.std(resid, ddof=2)) if n > 2 else float("nan")
        R["weekly_regressions"].setdefault(str(n), {})[metric] = dict(
            weekly_factor=math.exp(b), log_sd=sd)
    print("   last %2d weeks: cases x%.4f/wk (logsd %.3f)   deaths x%.4f/wk (logsd %.3f)"
          % (n, R["weekly_regressions"][str(n)]["cases"]["weekly_factor"],
             R["weekly_regressions"][str(n)]["cases"]["log_sd"],
             R["weekly_regressions"][str(n)]["deaths"]["weekly_factor"],
             R["weekly_regressions"][str(n)]["deaths"]["log_sd"]))

# G  dispersion of daily increments (1-day intervals only)
print("\nG  negative-binomial k of DAILY increments (1-day reported intervals only)")
R["dispersion"] = {}
for W in [14, 21, 28, 42, 56]:
    lo = anchor_date - datetime.timedelta(days=W)
    sub = [iv for iv in ivs if iv[1] > lo and iv[2] == 1 and iv[1] != DUMP_END]
    if len(sub) < 5:
        continue
    e = {}
    for mi, name in ((3, "cases"), (4, "deaths")):
        y = np.array([float(iv[mi]) for iv in sub])
        m, v = float(y.mean()), float(y.var(ddof=1))
        k = (m * m / (v - m)) if v > m else float("inf")
        e[name] = dict(mean=m, var=v, k=(k if math.isfinite(k) else None), n=len(y))
    R["dispersion"][str(W)] = e
    print("   %2dd n=%2d  cases mean %6.2f var %7.2f k=%s | deaths mean %6.2f var %7.2f k=%s"
          % (W, e["cases"]["n"], e["cases"]["mean"], e["cases"]["var"],
             ("%.1f" % e["cases"]["k"]) if e["cases"]["k"] else "inf",
             e["deaths"]["mean"], e["deaths"]["var"],
             ("%.1f" % e["deaths"]["k"]) if e["deaths"]["k"] else "inf"))

# H  trailing mean daily rates + death:case ratios over anchor-aligned windows
print("\nH  trailing mean daily rates and deaths/cases over anchor-aligned windows")
R["levels"], R["ratios"] = {}, {}
for W in [7, 10, 14, 21, 28, 35, 42, 49, 56]:
    s = anchor_date - datetime.timedelta(days=W)
    if s not in cum:
        continue
    dc = cum[anchor_date][0] - cum[s][0]
    dd = cum[anchor_date][1] - cum[s][1]
    R["levels"][str(W)] = dict(cases_per_day=dc / W, deaths_per_day=dd / W,
                               cases_total=dc, deaths_total=dd)
    R["ratios"][str(W)] = dd / dc
    print("   %2dd  cases/day %6.2f  deaths/day %6.2f  d/c %.4f  (7-day-equiv cases %.1f)"
          % (W, dc / W, dd / W, dd / dc, dc / W * 7))
R["cum_cfr"] = A_D / A_C
print("   cumulative reported CFR %.4f" % R["cum_cfr"])

# I  gaps and bulk-reclassification census
print("\nI  reporting gaps and bulk-step census")
gaps = [dict(prev=str(s), next=str(e), missing=n - 1) for s, e, n, _, _ in ivs if n > 1]
R["gaps"] = gaps
print("   %d gap intervals; last 3:" % len(gaps), gaps[-3:])
R["missing_last_14"] = sum(g["missing"] for g in gaps
                           if datetime.date.fromisoformat(g["next"]) > anchor_date - datetime.timedelta(days=14))
R["missing_last_60"] = sum(g["missing"] for g in gaps
                           if datetime.date.fromisoformat(g["next"]) > anchor_date - datetime.timedelta(days=60))
print("   unreported days in the last 14 =", R["missing_last_14"],
      "; in the last 60 =", R["missing_last_60"])
sun_tot = sun_rep = 0
dd0 = obs[0][0]
have = {o[0] for o in obs}
while dd0 <= anchor_date:
    if dd0.weekday() == 6:
        sun_tot += 1
        sun_rep += (dd0 in have)
    dd0 += datetime.timedelta(days=1)
R["sundays_reported"] = [sun_rep, sun_tot]
sun90 = [(d0 in have) for d0 in
         [anchor_date - datetime.timedelta(days=i) for i in range(90)] if d0.weekday() == 6]
R["sundays_reported_last90"] = [sum(sun90), len(sun90)]
print("   Sundays reported %d/%d over the record, %d/%d over the last 90 days"
      % (sun_rep, sun_tot, sum(sun90), len(sun90)))
steps = []
for i, (s, e, n, dc, dd) in enumerate(ivs):
    if n != 1:
        continue
    prev = [iv[3] / iv[2] for iv in ivs[max(0, i - 10):i] if iv[2] >= 1]
    if len(prev) >= 5:
        med = float(np.median(prev))
        if med > 0 and dc / med > 3.0:
            steps.append(dict(date=str(e), dcases=dc, ddeaths=dd, trailing_median=med,
                              ratio=dc / med, death_share=(dd / dc if dc else None)))
R["bulk_steps"] = steps
for s in steps:
    print("   bulk step %s +%d cases +%d deaths (x%.1f trailing median, death share %.3f)"
          % (s["date"], s["dcases"], s["ddeaths"], s["ratio"], s["death_share"]))
R["days_since_last_dump"] = (anchor_date - DUMP_END).days
R["record_days"] = (anchor_date - obs[0][0]).days
print("   days since the 2026-07-22 step =", R["days_since_last_dump"],
      "; record length =", R["record_days"], "days")

# J  the three series-only baselines on THIS round's frame
print("\nJ  series-only baselines at this anchor (window lengths %s)" % R["window_lengths"])
wl = R["window_lengths"]
last7c = cum[anchor_date][0] - cum[anchor_date - datetime.timedelta(days=7)][0]
last7d = cum[anchor_date][1] - cum[anchor_date - datetime.timedelta(days=7)][1]
prev7c = (cum[anchor_date - datetime.timedelta(days=7)][0]
          - cum[anchor_date - datetime.timedelta(days=14)][0])
prev7d = (cum[anchor_date - datetime.timedelta(days=7)][1]
          - cum[anchor_date - datetime.timedelta(days=14)][1])
B = {}
# B1: last 7-day total held flat, scaled to window length
B["B1"] = dict(cases=[last7c * wl[i] / 7.0 for i in range(4)],
               deaths=[last7d * wl[i] / 7.0 for i in range(4)])
# B2: growth of the last two weekly totals continued
gc = last7c / prev7c if prev7c > 0 else 1.0
gd = last7d / prev7d if prev7d > 0 else 1.0
B["B2"] = dict(growth_cases=gc, growth_deaths=gd,
               cases=[last7c * gc ** (sum(wl[:i + 1]) / 7.0) * wl[i] / 7.0 for i in range(4)],
               deaths=[last7d * gd ** (sum(wl[:i + 1]) / 7.0) * wl[i] / 7.0 for i in range(4)])
# B3: 8-week log-linear trend on anchor-aligned weekly totals continued
w8 = R["weekly_anchor_aligned"][-8:]
x = np.arange(len(w8), dtype=float)
b3 = {}
for metric in ("cases", "deaths"):
    y = np.log(np.array([max(s[metric], 1.0) for s in w8]))
    bb, aa = np.polyfit(x, y, 1)
    last_fit = math.exp(aa + bb * (len(w8) - 1))
    b3[metric] = [last_fit * math.exp(bb * (sum(wl[:i + 1]) / 7.0)) * wl[i] / 7.0 for i in range(4)]
    b3[metric + "_weekly_factor"] = math.exp(bb)
B["B3"] = b3
R["baselines"] = B
for name in ("B1", "B2", "B3"):
    print("   %s cases %s" % (name, " ".join("%.0f" % v for v in B[name]["cases"])))
    print("   %s deaths %s" % (name, " ".join("%.0f" % v for v in B[name]["deaths"])))
print("   last 7-day total: cases %.0f deaths %.0f ; previous 7-day: cases %.0f deaths %.0f"
      % (last7c, last7d, prev7c, prev7d))
R["last7"] = dict(cases=last7c, deaths=last7d)
R["prev7"] = dict(cases=prev7c, deaths=prev7d)

with open(OUT, "w") as f:
    json.dump(R, f, indent=1, default=str)
print("\nwrote", OUT)
