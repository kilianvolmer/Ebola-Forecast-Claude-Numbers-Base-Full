#!/usr/bin/env python3
"""Series diagnostics for the DRC numbers forecast, round 2026-11-03.

Blocks A-J  : frame, reported intervals, rolling and anchor-aligned weekly totals,
              interval-censored quasi-Poisson growth fits, weekly-total regressions,
              dispersion, trailing rates and death:case ratios, gap/bulk-step census,
              and the three series-only baselines.
Blocks K-O  : day-of-week structure (the +1 window is 8 days), the case->death lag,
              how unusual the elevated death fortnight is, anchor-row sanity, and the
              persistence of a death:case excursion (the key judgment of this round).

Writes reasoning/code/numbers_diag_2026-11-03.json.
Uses only data/processed/DRC_numerical_data_daily.csv.
"""
from __future__ import annotations
import datetime, json, math, os, sys
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import importlib.util
_spec = importlib.util.spec_from_file_location(
    "nm", os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       "numbers_model_2026-11-03.py"))
nm = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(nm)

FD = datetime.date(2026, 11, 3)
OUT = {}

rows = nm.load_rows(FD)
anchor_date, A_C, A_D, horizons = nm.frame(rows, FD)
pc, pdd = nm.metric_points(rows, nm.CASES), nm.metric_points(rows, nm.DEATHS)
cumc, cumd = nm.cum_of(pc), nm.cum_of(pdd)
ivc, ivd = nm.intervals_of(pc), nm.intervals_of(pdd)

# ---------------------------------------------------------------- A: frame
OUT["A_frame"] = dict(
    forecast_date=str(FD), anchor_date=str(anchor_date),
    anchor_weekday=anchor_date.strftime("%A"),
    anchor_cases=A_C, anchor_deaths=A_D,
    anchor_cum_cfr=A_D / A_C,
    n_rows=len(rows),
    n_case_points=len(pc), n_death_points=len(pdd),
    first_date=str(rows[0][0]), last_date=str(rows[-1][0]),
    record_days=(rows[-1][0] - rows[0][0]).days,
    rows_missing_a_metric=[(str(r[0]), r[1], r[2]) for r in rows
                           if r[1] is None or r[2] is None],
    horizons=[dict(h=f"+{i+1}", date=str(d), weekday=d.strftime("%A"),
                   days_from_anchor=(d - anchor_date).days,
                   window_days=((d - anchor_date).days if i == 0 else 7))
              for i, d in enumerate(horizons)],
)
print("A frame:", OUT["A_frame"]["anchor_date"], OUT["A_frame"]["anchor_weekday"],
      A_C, A_D, "| +1 bridge",
      OUT["A_frame"]["horizons"][0]["days_from_anchor"], "days")

# ---------------------------------------------------------------- B: last intervals
OUT["B_last_intervals"] = dict(
    cases=[(str(s), str(e), n, v) for s, e, n, v in ivc[-20:]],
    deaths=[(str(s), str(e), n, v) for s, e, n, v in ivd[-20:]],
)

# ---------------------------------------------------------------- C: rolling 7-day
roll = []
d = anchor_date
while d - datetime.timedelta(days=7) in cumc and len(roll) < 40:
    s = d - datetime.timedelta(days=7)
    if s in cumd and d in cumd:
        roll.append(dict(end=str(d), cases=cumc[d] - cumc[s], deaths=cumd[d] - cumd[s]))
    d -= datetime.timedelta(days=1)
OUT["C_rolling7"] = roll[:28]

# ---------------------------------------------------------------- D: weekly totals
wk = []
for b in range(16):
    e = anchor_date - datetime.timedelta(days=7 * b)
    s = e - datetime.timedelta(days=7)
    if s in cumc and e in cumc and s in cumd and e in cumd:
        c, k = cumc[e] - cumc[s], cumd[e] - cumd[s]
        wk.append(dict(end=str(e), cases=c, deaths=k, dc=k / c))
OUT["D_weekly"] = wk
wkc = [w["cases"] for w in wk]
wkd = [w["deaths"] for w in wk]
if len(wk) >= 8:
    b1c, b2c = sum(wkc[0:4]) / 4, sum(wkc[4:8]) / 4
    b1d, b2d = sum(wkd[0:4]) / 4, sum(wkd[4:8]) / 4
    OUT["D_blocks"] = dict(
        recent4_cases=b1c, prev4_cases=b2c, ratio_cases=b1c / b2c,
        per_week_cases=(b1c / b2c) ** 0.25,
        recent4_deaths=b1d, prev4_deaths=b2d, ratio_deaths=b1d / b2d,
        per_week_deaths=(b1d / b2d) ** 0.25)
print("D weekly cases (newest first):", [int(x) for x in wkc[:8]])
print("D weekly deaths(newest first):", [int(x) for x in wkd[:8]])
print("D weekly d/c  (newest first):", [round(w["dc"], 4) for w in wk[:8]])

# ---------------------------------------------------------------- E: QP growth fits
fits = {}
for W in (7, 10, 14, 17, 21, 24, 28, 35, 42, 49, 56, 70, 84):
    lo = anchor_date - datetime.timedelta(days=W)
    for name, ivs in (("cases", ivc), ("deaths", ivd)):
        sub = [iv for iv in ivs if iv[1] > lo and iv[1] != nm.DUMP_END]
        f = nm.qp_growth(sub, anchor_date)
        if f is None:
            continue
        fits.setdefault(name, {})[W] = dict(
            r=f[0], se=f[1], weekly=math.exp(7 * f[0]),
            t=(f[0] / f[1]) if f[1] and f[1] > 0 else None, n_intervals=len(sub))
OUT["E_qp_fits"] = fits
print("E case fits x/week:", {W: round(v["weekly"], 4) for W, v in fits["cases"].items()})
print("E deat fits x/week:", {W: round(v["weekly"], 4) for W, v in fits["deaths"].items()})

# ---------------------------------------------------------------- F: weekly regressions
reg = {}
for n in (3, 4, 5, 6, 7, 8, 10, 12):
    if len(wk) < n:
        continue
    x = np.arange(n, dtype=float)
    r = {}
    for name, series in (("cases", wkc), ("deaths", wkd)):
        y = np.log(np.array([max(v, 1.0) for v in series[:n]][::-1]))
        b, a = np.polyfit(x, y, 1)
        resid = y - (a + b * x)
        r[name] = dict(weekly=math.exp(b), log_sd=float(np.std(resid, ddof=2))
                       if n > 2 else None)
    reg[n] = r
OUT["F_weekly_regressions"] = reg
print("F weekly regression x/week cases:", {n: round(v["cases"]["weekly"], 4)
                                            for n, v in reg.items()})
print("F weekly regression x/week deaths:", {n: round(v["deaths"]["weekly"], 4)
                                             for n, v in reg.items()})

# ---------------------------------------------------------------- G: dispersion
disp = {}
for W in (14, 21, 28, 42, 56):
    lo = anchor_date - datetime.timedelta(days=W)
    out = {}
    for name, ivs in (("cases", ivc), ("deaths", ivd)):
        v = [iv[3] for iv in ivs if iv[1] > lo and iv[2] == 1 and iv[1] != nm.DUMP_END]
        if len(v) < 5:
            continue
        m, s2 = float(np.mean(v)), float(np.var(v, ddof=1))
        out[name] = dict(n=len(v), mean=m, var=s2,
                         k=(m * m / (s2 - m)) if s2 > m else None)
    disp[W] = out
OUT["G_dispersion"] = disp
print("G k cases:", {W: (round(v["cases"]["k"], 1) if v.get("cases", {}).get("k") else None)
                     for W, v in disp.items()})
print("G k deaths:", {W: (round(v["deaths"]["k"], 1) if v.get("deaths", {}).get("k") else None)
                      for W, v in disp.items()})

# ---------------------------------------------------------------- H: trailing rates
tr = {}
for W in (7, 14, 21, 28, 35, 42, 49, 56, 70, 84):
    s = anchor_date - datetime.timedelta(days=W)
    if s in cumc and s in cumd:
        c, k = cumc[anchor_date] - cumc[s], cumd[anchor_date] - cumd[s]
        tr[W] = dict(cases=c, deaths=k, cases_per_day=c / W,
                     deaths_per_day=k / W, dc=k / c)
OUT["H_trailing"] = tr
print("H trailing cases/day:", {W: round(v["cases_per_day"], 3) for W, v in tr.items()})
print("H trailing d/c     :", {W: round(v["dc"], 4) for W, v in tr.items()})

# ---------------------------------------------------------------- I: artefacts
allc = [p[0] for p in pc]
gaps = [(str(allc[i - 1]), str(allc[i]), (allc[i] - allc[i - 1]).days)
        for i in range(1, len(allc)) if (allc[i] - allc[i - 1]).days > 1]
steps = []
for i, (s, e, n, v) in enumerate(ivc):
    if n != 1 or i < 7:
        continue
    prev = [x[3] / x[2] for x in ivc[max(0, i - 7):i]]
    med = float(np.median(prev)) if prev else 0.0
    if med > 0 and v / med >= 3.0:
        dv = next((x[3] for x in ivd if x[1] == e), None)
        steps.append(dict(date=str(e), cases=v, deaths=dv, trailing_median=med,
                          ratio=v / med))
last14 = [d for d in (anchor_date - datetime.timedelta(days=i) for i in range(14))]
last60 = [d for d in (anchor_date - datetime.timedelta(days=i) for i in range(60))]
cset, dset = set(allc), set(p[0] for p in pdd)
sundays = [d for d in cset if d.weekday() == 6]
sun90 = [d for d in sundays if (anchor_date - d).days <= 90]
OUT["I_artefacts"] = dict(
    n_date_gaps=len(gaps), gaps=gaps,
    unreported_cases_last14=sum(1 for d in last14 if d not in cset),
    unreported_cases_last60=sum(1 for d in last60 if d not in cset),
    unreported_deaths_last14=sum(1 for d in last14 if d not in dset),
    unreported_deaths_last60=sum(1 for d in last60 if d not in dset),
    n_sundays_in_record=len(sundays), n_sundays_last90=len(sun90),
    expected_sundays_last90=sum(1 for i in range(91)
                                if (anchor_date - datetime.timedelta(days=i)).weekday() == 6),
    bulk_steps=steps,
    anchor_row_cases=ivc[-1][3], anchor_row_cases_days=ivc[-1][2],
    anchor_row_deaths=ivd[-1][3], anchor_row_deaths_days=ivd[-1][2],
    trailing7_case_mean=tr[7]["cases_per_day"], trailing7_death_mean=tr[7]["deaths_per_day"],
)
print("I gaps:", len(gaps), "| unreported deaths last14:",
      OUT["I_artefacts"]["unreported_deaths_last14"],
      "| bulk steps:", [s["date"] for s in steps])

# ---------------------------------------------------------------- J: baselines
bl = nm.baselines(rows, anchor_date, horizons)
OUT["J_baselines"] = {k: {m: [round(x, 2) for x in v[m]] for m in ("cases", "deaths")}
                      for k, v in bl.items()}
for k, v in bl.items():
    cc = A_C + np.cumsum(v["cases"]); dd2 = A_D + np.cumsum(v["deaths"])
    OUT["J_baselines"][k]["cum_cases"] = [round(x) for x in cc]
    OUT["J_baselines"][k]["cum_deaths"] = [round(x) for x in dd2]
print("J B1 cases:", OUT["J_baselines"]["B1"]["cases"],
      "deaths:", OUT["J_baselines"]["B1"]["deaths"])
print("J B3 cases:", OUT["J_baselines"]["B3"]["cases"],
      "deaths:", OUT["J_baselines"]["B3"]["deaths"])

# ---------------------------------------------------------------- K: day of week
dow = {}
for name, ivs in (("cases", ivc), ("deaths", ivd)):
    byd = {i: [] for i in range(7)}
    for s, e, n, v in ivs[-60:]:
        if n == 1 and e != nm.DUMP_END:
            byd[e.weekday()].append(v)
    means = {i: (float(np.mean(byd[i])) if byd[i] else None) for i in range(7)}
    ok = [v for v in means.values() if v]
    g = float(np.mean(ok)) if ok else 1.0
    dow[name] = dict(n_used=sum(len(v) for v in byd.values()),
                     rel={datetime.date(2026, 6, 1 + i).strftime("%a"):
                          (means[i] / g if means[i] else None) for i in range(7)},
                     rel_idx={i: (means[i] / g if means[i] else None) for i in range(7)})
# the actual +1 window composition
w1days = [anchor_date + datetime.timedelta(days=i + 1)
          for i in range((horizons[0] - anchor_date).days)]
for name in ("cases", "deaths"):
    rel = dow[name]["rel_idx"]
    f = sum(rel[d.weekday()] or 1.0 for d in w1days) / len(w1days)
    dow[name]["plus1_window_factor"] = f
    dow[name]["plus1_days"] = [d.strftime("%a") for d in w1days]
OUT["K_day_of_week"] = dow
print("K +1 window dow factor: cases", round(dow["cases"]["plus1_window_factor"], 4),
      "deaths", round(dow["deaths"]["plus1_window_factor"], 4))

# ---------------------------------------------------------------- L: case->death lag
rc, rd = [], []
d = anchor_date
while len(rc) < 70:
    s = d - datetime.timedelta(days=7)
    if s not in cumc or s not in cumd or d not in cumd:
        break
    rc.append(cumc[d] - cumc[s]); rd.append(cumd[d] - cumd[s])
    d -= datetime.timedelta(days=1)
rc, rd = np.array(rc[::-1]), np.array(rd[::-1])
lagc = {}
for L in range(0, 21):
    if len(rc) - L < 15:
        break
    a = np.log(np.maximum(rc[:len(rc) - L], 1.0))
    b = np.log(np.maximum(rd[L:], 1.0))
    lagc[L] = float(np.corrcoef(a, b)[0, 1])
OUT["L_death_lag"] = dict(n=len(rc), corr_by_lag=lagc,
                          best_lag=max(lagc, key=lagc.get) if lagc else None)
print("L corr by lag (0,1,2,3,7,14):",
      {L: round(lagc[L], 3) for L in (0, 1, 2, 3, 7, 14) if L in lagc})

# ---------------------------------------------------------------- M: how unusual
dcs = [w["dc"] for w in wk]
m = {}
for base in (8, 13):
    hist = dcs[1:1 + base]
    if len(hist) < 4:
        continue
    mu, sd = float(np.mean(hist)), float(np.std(hist, ddof=1))
    m[f"vs_prev{base}"] = dict(mean=mu, sd=sd,
                               z_anchor_week=(dcs[0] - mu) / sd,
                               z_prev_week=(dcs[1] - mu) / sd if len(dcs) > 1 else None)
# the elevated fortnight against the eight weeks before it
pre = dcs[2:10]
mu2, sd2 = float(np.mean(pre)), float(np.std(pre, ddof=1))
fort = (dcs[0] + dcs[1]) / 2.0
m["fortnight_vs_prev8"] = dict(fortnight_mean_dc=fort, pre8_mean=mu2, pre8_sd=sd2,
                               z=(fort - mu2) / sd2,
                               z_week_minus1=(dcs[1] - mu2) / sd2,
                               z_week_0=(dcs[0] - mu2) / sd2)
lw = np.log(np.array(wkd[1:9], dtype=float))
m["weekly_death_total_logz"] = float((math.log(wkd[0]) - lw.mean()) / lw.std(ddof=1))
OUT["M_unusual"] = m
print("M z of anchor week d/c vs prev8:",
      round(m["vs_prev8"]["z_anchor_week"], 2),
      "| fortnight z vs the 8 before it:",
      round(m["fortnight_vs_prev8"]["z"], 2))

# ------------------------------------------------- N: anchor sanity / revision check
chk = {}
for d0, c0, k0 in ((datetime.date(2026, 10, 4), 8603, 4148),
                   (datetime.date(2026, 10, 11), 9066, 4381),
                   (datetime.date(2026, 10, 18), 9552, 4602),
                   (datetime.date(2026, 10, 24), 9964, 4841)):
    chk[str(d0)] = dict(expected=(c0, k0),
                        actual=(cumc.get(d0), cumd.get(d0)),
                        match=(abs(cumc.get(d0, -1) - c0) < 1e-9 and
                               abs(cumd.get(d0, -1) - k0) < 1e-9))
OUT["N_revision_check"] = chk
print("N unrevised over the previous round's overlap:",
      all(v["match"] for v in chk.values()))

# ------------------------------- O: how much of a d/c excursion survives to next week
# For every anchor-aligned week with an 8-week preceding baseline, measure the fraction
# of its log d/c deviation that the FOLLOWING week keeps.  Done on a long, non-anchor-
# aligned grid so the sample is not 13 points.
exc = []
end = rows[-1][0]
grid = []
d = end
while d - datetime.timedelta(days=7 * 10) in cumc:
    grid.append(d); d -= datetime.timedelta(days=1)
for d0 in grid:
    def dcw(off):
        e = d0 - datetime.timedelta(days=7 * off)
        s = e - datetime.timedelta(days=7)
        if s not in cumc or e not in cumc or s not in cumd or e not in cumd:
            return None
        c = cumc[e] - cumc[s]
        return (cumd[e] - cumd[s]) / c if c > 0 else None
    nxt, cur = dcw(0), dcw(1)
    base = [dcw(i) for i in range(2, 10)]
    if nxt is None or cur is None or any(b is None for b in base):
        continue
    lb = np.log(np.array(base))
    mu, sd = float(lb.mean()), float(lb.std(ddof=1))
    if sd <= 0:
        continue
    dev = (math.log(cur) - mu) / sd
    kept = (math.log(nxt) - mu) / (math.log(cur) - mu) if abs(math.log(cur) - mu) > 1e-9 else None
    exc.append(dict(week_end=str(d0 - datetime.timedelta(days=7)), z=dev, kept=kept))
for thr in (1.0, 1.5, 2.0):
    sel = [e["kept"] for e in exc if abs(e["z"]) >= thr and e["kept"] is not None]
    OUT.setdefault("O_excursion", {})[f"absz_ge_{thr}"] = dict(
        n=len(sel), mean=float(np.mean(sel)) if sel else None,
        median=float(np.median(sel)) if sel else None)
# AR(1) on log weekly d/c over non-overlapping interleaved phases
phis = []
for ph in range(7):
    s = [math.log(dcw) for dcw in
         [((cumd[e] - cumd[e - datetime.timedelta(days=7)]) /
           (cumc[e] - cumc[e - datetime.timedelta(days=7)]))
          for e in [end - datetime.timedelta(days=ph + 7 * j) for j in range(14)]
          if (e - datetime.timedelta(days=7)) in cumc and e in cumc
          and (e - datetime.timedelta(days=7)) in cumd and e in cumd]]
    if len(s) < 8:
        continue
    s = s[::-1]
    x, y = np.array(s[:-1]), np.array(s[1:])
    xm, ym = x.mean(), y.mean()
    den = ((x - xm) ** 2).sum()
    if den > 0:
        phis.append(float(((x - xm) * (y - ym)).sum() / den))
OUT["O_excursion"]["ar1_phases"] = phis
OUT["O_excursion"]["ar1_mean"] = float(np.mean(phis)) if phis else None
OUT["O_excursion"]["ar1_sd"] = float(np.std(phis, ddof=1)) if len(phis) > 1 else None
# TWO-week version: deviation of the mean of the last two weeks -> next week
exc2 = []
for d0 in grid:
    def dcw(off):
        e = d0 - datetime.timedelta(days=7 * off)
        s = e - datetime.timedelta(days=7)
        if s not in cumc or e not in cumc or s not in cumd or e not in cumd:
            return None
        c = cumc[e] - cumc[s]
        return (cumd[e] - cumd[s]) / c if c > 0 else None
    nxt = dcw(0)
    a, b = dcw(1), dcw(2)
    base = [dcw(i) for i in range(3, 11)]
    if nxt is None or a is None or b is None or any(x is None for x in base):
        continue
    lb = np.log(np.array(base)); mu, sd = float(lb.mean()), float(lb.std(ddof=1))
    if sd <= 0:
        continue
    cur = (math.log(a) + math.log(b)) / 2.0
    z = (cur - mu) / sd
    kept = (math.log(nxt) - mu) / (cur - mu) if abs(cur - mu) > 1e-9 else None
    exc2.append(dict(fortnight_end=str(d0 - datetime.timedelta(days=7)), z=z, kept=kept))
for thr in (1.0, 1.5, 2.0):
    sel = [e["kept"] for e in exc2 if abs(e["z"]) >= thr and e["kept"] is not None]
    OUT["O_excursion"][f"fortnight_absz_ge_{thr}"] = dict(
        n=len(sel), mean=float(np.mean(sel)) if sel else None,
        median=float(np.median(sel)) if sel else None)
print("O one-week excursion kept (|z|>=1.5):", OUT["O_excursion"]["absz_ge_1.5"])
print("O fortnight  excursion kept (|z|>=1.5):",
      OUT["O_excursion"]["fortnight_absz_ge_1.5"])
print("O AR(1) phi over interleaved phases: mean",
      round(OUT["O_excursion"]["ar1_mean"], 3) if OUT["O_excursion"]["ar1_mean"] else None,
      "sd", round(OUT["O_excursion"]["ar1_sd"], 3) if OUT["O_excursion"]["ar1_sd"] else None)

# ---------------------------------------------------------------- write
p = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 "numbers_diag_2026-11-03.json")
with open(p, "w") as f:
    json.dump(OUT, f, indent=1, default=str)
print("\nwrote", p)
