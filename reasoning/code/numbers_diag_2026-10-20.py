#!/usr/bin/env python3
"""Series diagnostics for the DRC confirmed case/death numbers forecast, round 2026-10-20.

Reads ONLY data/processed/DRC_numerical_data_daily.csv.
Prints sections A-J quoted in reasoning/2026-10-20_numbers-forecast-full.md.
Run:  python3.13 reasoning/code/numbers_diag_2026-10-20.py
"""
from __future__ import annotations
import csv, datetime, math, os, json
import numpy as np

ROOT = "/home/user/Ebola-Forecast-Claude-Numbers-Base-Full"
SERIES = os.path.join(ROOT, "data/processed/DRC_numerical_data_daily.csv")
CUTOFF = datetime.date(2026, 10, 20)
FORECAST_DATE = datetime.date(2026, 10, 20)
DUMP_END = datetime.date(2026, 7, 22)   # the single bulk reclassification in the record


def load(cutoff=CUTOFF):
    out = []
    with open(SERIES) as f:
        for r in csv.DictReader(f):
            if r["nom"] != "DRC":
                continue
            d = datetime.date.fromisoformat(r["date"])
            if d > cutoff:
                continue
            c, k = r["national_cumulative_confirmed_cases"].strip(), r["national_cumulative_confirmed_deaths"].strip()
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
    """Interval-censored quasi-Poisson log-linear growth: E[y] = n_days*exp(a + r*t_mid)."""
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
            beta = new; break
        beta = new
    mu = np.exp(beta[0] + beta[1] * t + np.log(nd))
    phi = (((y - mu) ** 2) / np.maximum(mu, 1e-9)).sum() / max(len(y) - 2, 1)
    try:
        cov = phi * np.linalg.inv(X.T @ np.diag(mu) @ X)
        se = math.sqrt(max(cov[1, 1], 0.0))
    except np.linalg.LinAlgError:
        se = float("nan")
    return beta[1], se


obs = load()
cum = daily_cum(obs)
ivs = intervals(obs)
anchor_date, A_C, A_D = obs[-1]
OUT = {}

print("=" * 100)
print("A. FRAME")
print("=" * 100)
print(f"rows with both confirmed metrics : {len(obs)}   first {obs[0][0]}  last {obs[-1][0]}")
print(f"anchor_date = {anchor_date} ({anchor_date.strftime('%A')})   cases {A_C}   deaths {A_D}")
print(f"cumulative reported CFR          : {A_D/A_C:.4f}")
h, d = [], FORECAST_DATE + datetime.timedelta(days=1)
while len(h) < 4:
    if d.weekday() == 6:
        h.append(d)
    d += datetime.timedelta(days=1)
print(f"forecast_date = {FORECAST_DATE} ({FORECAST_DATE.strftime('%A')})")
for i, hd in enumerate(h):
    dfa = (hd - anchor_date).days
    span = dfa if i == 0 else 7
    print(f"  +{i+1}  {hd} ({hd.strftime('%A')})  days_from_anchor={dfa:3d}  'new' covers {span} days")
OUT["frame"] = dict(anchor_date=str(anchor_date), anchor_cases=A_C, anchor_deaths=A_D,
                    horizons=[str(x) for x in h],
                    days_from_anchor=[(x - anchor_date).days for x in h])

print()
print("=" * 100)
print("B. LAST 25 REPORTED INTERVALS")
print("=" * 100)
print(f"{'from':>12} {'to':>12} {'nd':>3} {'dC':>6} {'dD':>6} {'C/day':>7} {'D/day':>7} {'D/C':>6}")
for s, e, n, dc, dd in ivs[-25:]:
    print(f"{str(s):>12} {str(e):>12} {n:3d} {dc:6d} {dd:6d} {dc/n:7.2f} {dd/n:7.2f} {(dd/dc if dc else float('nan')):6.3f}")

print()
print("=" * 100)
print("C. ROLLING 7-DAY TOTALS (gap-filled cumulative)")
print("=" * 100)
rows = []
d = anchor_date - datetime.timedelta(days=42)
while d <= anchor_date:
    s = d - datetime.timedelta(days=7)
    if s in cum and d in cum:
        rows.append((d, cum[d][0] - cum[s][0], cum[d][1] - cum[s][1]))
    d += datetime.timedelta(days=1)
print(f"{'7d ending':>12} {'cases':>8} {'deaths':>8} {'D/C':>7}")
for d, c, k in rows:
    print(f"{str(d):>12} {c:8.1f} {k:8.1f} {(k/c if c else float('nan')):7.3f}")
OUT["rolling7"] = [[str(d), round(c, 1), round(k, 1)] for d, c, k in rows]

print()
print("=" * 100)
print("D. ANCHOR-ALIGNED WEEKLY TOTALS (weeks ending anchor, anchor-7, ...)")
print("=" * 100)
wk = []
for i in range(11, -1, -1):
    e = anchor_date - datetime.timedelta(days=7 * i)
    s = e - datetime.timedelta(days=7)
    if s in cum and e in cum:
        wk.append((e, cum[e][0] - cum[s][0], cum[e][1] - cum[s][1]))
print(f"{'week ending':>12} {'cases':>8} {'deaths':>8} {'D/C':>7} {'wk/wk C':>8}")
prev = None
for e, c, k in wk:
    ratio = (c / prev) if prev else float("nan")
    print(f"{str(e):>12} {c:8.1f} {k:8.1f} {(k/c if c else float('nan')):7.3f} {ratio:8.3f}")
    prev = c
OUT["weekly"] = [[str(e), round(c, 1), round(k, 1)] for e, c, k in wk]
if len(wk) >= 8:
    b1 = sum(x[1] for x in wk[-8:-4]) / 4.0
    b2 = sum(x[1] for x in wk[-4:]) / 4.0
    print(f"\n  four weeks ending {wk[-5][0]} : mean {b1:.2f} cases/wk")
    print(f"  four weeks ending {wk[-1][0]} : mean {b2:.2f} cases/wk")
    print(f"  block ratio {b2/b1:.4f} over 4 weeks -> x{(b2/b1)**0.25:.4f}/week")
    d1 = sum(x[2] for x in wk[-8:-4]) / 4.0
    d2 = sum(x[2] for x in wk[-4:]) / 4.0
    print(f"  deaths blocks {d1:.2f} -> {d2:.2f}  ratio {d2/d1:.4f}  -> x{(d2/d1)**0.25:.4f}/week")
    OUT["blocks"] = dict(cases=[round(b1, 2), round(b2, 2)], deaths=[round(d1, 2), round(d2, 2)])

print()
print("=" * 100)
print("E. INTERVAL-CENSORED QUASI-POISSON GROWTH FITS AT THE ANCHOR (dump interval dropped)")
print("=" * 100)
print(f"{'win':>5} {'n_iv':>5} | {'cases r/day':>12} {'wk factor':>10} {'se':>9} {'t':>7} | {'deaths r/day':>13} {'wk factor':>10} {'t':>7}")
fits = {}
for W in (7, 10, 14, 17, 21, 24, 28, 35, 42, 49, 56, 70):
    lo = anchor_date - datetime.timedelta(days=W)
    sub = [iv for iv in ivs if iv[1] > lo and iv[1] != DUMP_END]
    fc = qp_growth(sub, anchor_date, 0)
    fd = qp_growth(sub, anchor_date, 1)
    if fc is None:
        continue
    fits[W] = (fc, fd)
    tc = fc[0] / fc[1] if fc[1] and fc[1] == fc[1] and fc[1] > 0 else float("nan")
    td = fd[0] / fd[1] if fd and fd[1] and fd[1] > 0 else float("nan")
    print(f"{W:5d} {len(sub):5d} | {fc[0]:+12.5f} {math.exp(7*fc[0]):10.4f} {fc[1]:9.5f} {tc:+7.2f} |"
          f" {fd[0]:+13.5f} {math.exp(7*fd[0]):10.4f} {td:+7.2f}")
OUT["qp_fits"] = {str(W): dict(cases_r=round(v[0][0], 6), cases_wk=round(math.exp(7*v[0][0]), 4),
                               cases_t=(round(v[0][0]/v[0][1], 2) if v[0][1] else None),
                               deaths_r=round(v[1][0], 6), deaths_wk=round(math.exp(7*v[1][0]), 4))
                  for W, v in fits.items()}

print()
print("=" * 100)
print("F. LOG-LINEAR REGRESSION ON SUNDAY-ENDING WEEKLY TOTALS")
print("=" * 100)
print(f"{'n weeks':>8} {'cases x/wk':>11} {'log-sd':>8} | {'deaths x/wk':>12} {'log-sd':>8}")
for n in (3, 4, 5, 6, 7, 8, 10, 12):
    sub = wk[-n:]
    if len(sub) < n:
        continue
    x = np.arange(len(sub), dtype=float)
    for mi, name in ((1, "c"), (2, "d")):
        y = np.array([s[mi] for s in sub], dtype=float)
        if (y <= 0).any():
            continue
        ly = np.log(y)
        b, a = np.polyfit(x, ly, 1)
        res = ly - (a + b * x)
        if name == "c":
            cb, cs = math.exp(b), res.std(ddof=1)
        else:
            db, ds = math.exp(b), res.std(ddof=1)
    print(f"{n:8d} {cb:11.4f} {cs:8.4f} | {db:12.4f} {ds:8.4f}")

print()
print("=" * 100)
print("G. DISPERSION OF DAILY INCREMENTS (1-day intervals only)")
print("=" * 100)
for W in (14, 21, 28, 42):
    lo = anchor_date - datetime.timedelta(days=W)
    sub = [iv for iv in ivs if iv[1] > lo and iv[2] == 1 and iv[1] != DUMP_END]
    if len(sub) < 5:
        continue
    for mi, name in ((3, "cases"), (4, "deaths")):
        y = np.array([iv[mi] for iv in sub], dtype=float)
        m, v = y.mean(), y.var(ddof=1)
        k = (m * m / (v - m)) if v > m else float("inf")
        print(f"  {W:3d}d  n={len(sub):3d}  {name:6s} mean {m:7.2f}  var {v:8.2f}  implied NB k = {k:8.1f}")
    print()

print("=" * 100)
print("H. DEATHS / CASES OVER TRAILING WINDOWS AT THE ANCHOR")
print("=" * 100)
for W in (7, 10, 14, 21, 28, 35, 42, 56):
    s = anchor_date - datetime.timedelta(days=W)
    if s not in cum:
        continue
    dc = cum[anchor_date][0] - cum[s][0]
    dd = cum[anchor_date][1] - cum[s][1]
    print(f"  {W:3d}d  cases {dc:8.1f}  deaths {dd:8.1f}  ratio {dd/dc:.4f}   cases/day {dc/W:6.2f}")
print(f"  cumulative reported CFR = {A_D/A_C:.4f}")
OUT["ratios"] = {str(W): round((cum[anchor_date][1]-cum[anchor_date - datetime.timedelta(days=W)][1]) /
                               (cum[anchor_date][0]-cum[anchor_date - datetime.timedelta(days=W)][0]), 4)
                 for W in (7, 10, 14, 21, 28, 35) if anchor_date - datetime.timedelta(days=W) in cum}
OUT["levels"] = {str(W): round((cum[anchor_date][0]-cum[anchor_date - datetime.timedelta(days=W)][0]) / W, 4)
                 for W in (7, 10, 14, 21, 28) if anchor_date - datetime.timedelta(days=W) in cum}

print()
print("=" * 100)
print("I. REPORTING GAPS AND BULK-DUMP SCAN")
print("=" * 100)
gaps = [(s, e, n) for s, e, n, _, _ in ivs if n > 1]
print(f"  gaps (interval > 1 day): {len(gaps)}")
for s, e, n in gaps:
    print(f"    {s} -> {e}  ({n-1} unreported day(s))")
last14 = [iv for iv in ivs if (anchor_date - iv[1]).days < 14]
missing14 = sum(iv[2] - 1 for iv in last14)
last60 = [iv for iv in ivs if (anchor_date - iv[1]).days < 60]
missing60 = sum(iv[2] - 1 for iv in last60)
print(f"  unreported days in last 14 : {missing14}/14 = {missing14/14:.1%}")
print(f"  unreported days in last 60 : {missing60}/60 = {missing60/60:.1%}")
dates = set(o[0] for o in obs)
sun_all = [obs[0][0] + datetime.timedelta(days=i) for i in range((obs[-1][0]-obs[0][0]).days + 1)]
sun_all = [d for d in sun_all if d.weekday() == 6]
sun_rep = [d for d in sun_all if d in dates]
print(f"  Sundays in record reported : {len(sun_rep)}/{len(sun_all)}")
sun90 = [d for d in sun_all if (anchor_date - d).days <= 90]
print(f"  Sundays in last 90 days    : {sum(1 for d in sun90 if d in dates)}/{len(sun90)}")
print("  bulk-dump scan (daily increment vs trailing 14-interval median, ratio > 3):")
for i, (s, e, n, dc, dd) in enumerate(ivs):
    if i < 14 or n != 1:
        continue
    med = float(np.median([x[3] / x[2] for x in ivs[i-14:i]]))
    if med > 0 and dc / med > 3.0:
        print(f"    {e}  +{dc} cases  +{dd} deaths   trailing median {med:.1f}/day  ratio {dc/med:.2f}")

print()
print("=" * 100)
print("J. BASELINE FORECASTS FROM THE SERIES ALONE (to be beaten)")
print("=" * 100)
spans = [(h[0] - anchor_date).days, 7, 7, 7]
w7 = cum[anchor_date][0] - cum[anchor_date - datetime.timedelta(days=7)][0]
d7 = cum[anchor_date][1] - cum[anchor_date - datetime.timedelta(days=7)][1]
print(f"  trailing 7-day totals at the anchor: cases {w7:.1f}  deaths {d7:.1f}")
print()
print("  B1 naive persistence (last 7-day total held flat, scaled by span):")
cc, dd_ = A_C, A_D
for i, sp in enumerate(spans):
    nc, nd = w7 * sp / 7.0, d7 * sp / 7.0
    cc += nc; dd_ += nd
    print(f"    +{i+1} {h[i]}  new C {nc:7.1f}  new D {nd:7.1f}   cum C {cc:9.1f}  cum D {dd_:9.1f}")
b1 = dict(new_c=[w7*s/7 for s in spans], new_d=[d7*s/7 for s in spans])
print()
for name, fac in (("B2 weekly ratio of last two weeks continued", None),
                  ("B3 8-week log-linear weekly trend continued", None)):
    pass
w7_prev = (cum[anchor_date - datetime.timedelta(days=7)][0] -
           cum[anchor_date - datetime.timedelta(days=14)][0])
d7_prev = (cum[anchor_date - datetime.timedelta(days=7)][1] -
           cum[anchor_date - datetime.timedelta(days=14)][1])
gc = w7 / w7_prev if w7_prev else 1.0
gd = d7 / d7_prev if d7_prev else 1.0
print(f"  B2 last-two-week growth continued (cases x{gc:.4f}/wk, deaths x{gd:.4f}/wk):")
cc, dd_ = A_C, A_D
for i, sp in enumerate(spans):
    nc = w7 * (gc ** ((i + 1) if i else sp / 7.0)) * sp / 7.0
    nd = d7 * (gd ** ((i + 1) if i else sp / 7.0)) * sp / 7.0
    cc += nc; dd_ += nd
    print(f"    +{i+1} {h[i]}  new C {nc:7.1f}  new D {nd:7.1f}   cum C {cc:9.1f}  cum D {dd_:9.1f}")
x = np.arange(8.0)
yc = np.array([s[1] for s in wk[-8:]]); yd = np.array([s[2] for s in wk[-8:]])
bc = math.exp(np.polyfit(x, np.log(yc), 1)[0]); bd = math.exp(np.polyfit(x, np.log(yd), 1)[0])
print(f"  B3 8-week log-linear weekly trend continued (cases x{bc:.4f}/wk, deaths x{bd:.4f}/wk):")
cc, dd_ = A_C, A_D
for i, sp in enumerate(spans):
    nc = w7 * (bc ** ((i + 1) if i else sp / 7.0)) * sp / 7.0
    nd = d7 * (bd ** ((i + 1) if i else sp / 7.0)) * sp / 7.0
    cc += nc; dd_ += nd
    print(f"    +{i+1} {h[i]}  new C {nc:7.1f}  new D {nd:7.1f}   cum C {cc:9.1f}  cum D {dd_:9.1f}")
OUT["baselines"] = dict(w7=round(w7, 1), d7=round(d7, 1), w7_prev=round(w7_prev, 1),
                        d7_prev=round(d7_prev, 1), g_cases=round(gc, 4), g_deaths=round(gd, 4),
                        trend8_cases=round(bc, 4), trend8_deaths=round(bd, 4), spans=spans)

with open(os.path.join(ROOT, "reasoning/code/numbers_diag_2026-10-20.json"), "w") as f:
    json.dump(OUT, f, indent=1)
print("\nwrote reasoning/code/numbers_diag_2026-10-20.json")
