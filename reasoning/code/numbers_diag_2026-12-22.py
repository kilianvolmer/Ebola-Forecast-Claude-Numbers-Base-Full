#!/usr/bin/env python3
"""Series diagnostics for the DRC confirmed numbers forecast, round 2026-12-22.

Blocks A-J : frame, reported intervals, rolling and anchor-aligned weekly totals,
             interval-censored quasi-Poisson growth fits, weekly-total regressions,
             dispersion, trailing rates and death:case ratios, gap/bulk-step census,
             and the three series-only baselines.
Blocks K-Q : day-of-week structure (the `+1` window is 8 days again), the case->death
             lag, how unusual the anchor week's and the anchor FORTNIGHT's death:case
             ratios are (block M -- this round the fortnight is the extreme one, which
             is the reverse of last round), the revision check, the persistence of a
             death:case excursion at one-week and fortnight scale (block O -- the
             reading that decides how much of the ratio rise to carry), the behaviour
             of a weekly CASE total after a dip, the level-set comparison, and the
             estimator at the inherited parameters.

Writes reasoning/code/numbers_diag_2026-12-22.json.
Uses only data/processed/DRC_numerical_data_daily.csv.
"""
from __future__ import annotations
import datetime, json, math, os, sys
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import importlib.util
_spec = importlib.util.spec_from_file_location(
    "nm", os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       "numbers_model_2026-12-22.py"))
nm = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(nm)

FD = datetime.date(2026, 12, 22)
OUT = {}

rows = nm.load_rows(FD)
anchor_date, A_C, A_D, horizons = nm.frame(rows, FD)
pc, pd_ = nm.metric_points(rows, nm.CASES), nm.metric_points(rows, nm.DEATHS)
cumc, cumd = nm.cum_of(pc), nm.cum_of(pd_)
ivc, ivd = nm.intervals_of(pc), nm.intervals_of(pd_)

# ---------------------------------------------------------------- A  frame
OUT["A_frame"] = dict(
    forecast_date=str(FD), n_rows=len(rows),
    n_case_points=len(pc), n_death_points=len(pd_),
    first_date=str(rows[0][0]), anchor_date=str(anchor_date),
    anchor_cases=A_C, anchor_deaths=A_D,
    anchor_weekday=anchor_date.strftime("%A"),
    cum_reported_cfr=round(A_D / A_C, 6),
    horizons=[dict(h=f"+{i+1}", date=str(h), weekday=h.strftime("%A"),
                   days_from_anchor=(h - anchor_date).days,
                   window_days=((h - anchor_date).days if i == 0 else 7))
              for i, h in enumerate(horizons)],
)

# ------------------------------------------------------ B  reported intervals
OUT["B_last_intervals"] = dict(
    cases=[dict(start=str(s), end=str(e), n_days=n, count=int(c),
                per_day=round(c / n, 3)) for s, e, n, c in ivc[-14:]],
    deaths=[dict(start=str(s), end=str(e), n_days=n, count=int(c),
                 per_day=round(c / n, 3)) for s, e, n, c in ivd[-14:]],
)

# ------------------------------------------------------- C  rolling 7-day totals
roll = []
d = anchor_date
while d - datetime.timedelta(days=7) in cumc and len(roll) < 30:
    s = d - datetime.timedelta(days=7)
    if s in cumd and d in cumd:
        roll.append(dict(end=str(d), cases=round(cumc[d] - cumc[s], 1),
                         deaths=round(cumd[d] - cumd[s], 1),
                         ratio=round((cumd[d] - cumd[s]) / max(cumc[d] - cumc[s], 1), 4)))
    d -= datetime.timedelta(days=1)
OUT["C_rolling7"] = roll

# ---------------------------------------------- D  anchor-aligned weekly totals
wk = []
for b in range(17, -1, -1):
    e = anchor_date - datetime.timedelta(days=7 * b)
    s = e - datetime.timedelta(days=7)
    if s in cumc and e in cumc and s in cumd and e in cumd:
        c, k = cumc[e] - cumc[s], cumd[e] - cumd[s]
        wk.append(dict(week_end=str(e), cases=round(c, 1), deaths=round(k, 1),
                       ratio=round(k / max(c, 1), 4)))
OUT["D_weekly"] = wk
wc = [w["cases"] for w in wk]
wd = [w["deaths"] for w in wk]
# non-overlapping four-week blocks ending at the anchor and four weeks before it
if len(wk) >= 8:
    b2, b1 = wc[-4:], wc[-8:-4]
    d2, d1 = wd[-4:], wd[-8:-4]
    OUT["D_blocks"] = dict(
        early_weeks=[wk[i]["week_end"] for i in range(len(wk) - 8, len(wk) - 4)],
        late_weeks=[wk[i]["week_end"] for i in range(len(wk) - 4, len(wk))],
        early_cases=b1, late_cases=b2,
        early_mean_cases=round(sum(b1) / 4, 3), late_mean_cases=round(sum(b2) / 4, 3),
        case_block_ratio=round(sum(b2) / sum(b1), 5),
        case_weekly_factor=round((sum(b2) / sum(b1)) ** 0.25, 5),
        early_deaths=d1, late_deaths=d2,
        early_mean_deaths=round(sum(d1) / 4, 3), late_mean_deaths=round(sum(d2) / 4, 3),
        death_block_ratio=round(sum(d2) / sum(d1), 5),
        death_weekly_factor=round((sum(d2) / sum(d1)) ** 0.25, 5),
    )
# the recent plateau: all weeks since the 2026-09-26 trough
plateau = [w for w in wk if w["week_end"] >= "2026-10-03"]
if plateau:
    pv = [w["cases"] for w in plateau]
    OUT["D_plateau"] = dict(
        weeks=[w["week_end"] for w in plateau], cases=pv,
        n=len(pv), mean=round(sum(pv) / len(pv), 3),
        sd=round(float(np.std(pv, ddof=1)), 3),
        cv=round(float(np.std(pv, ddof=1)) / (sum(pv) / len(pv)), 4),
        anchor_week_z=round((pv[-1] - sum(pv) / len(pv)) /
                            float(np.std(pv, ddof=1)), 3),
        deaths=[w["deaths"] for w in plateau],
        death_mean=round(sum(w["deaths"] for w in plateau) / len(plateau), 3),
    )

# ------------------------------------------- E  interval-censored QP growth fits
fits = {}
for W in (7, 10, 14, 17, 21, 24, 28, 35, 42, 49, 56, 70, 84):
    lo = anchor_date - datetime.timedelta(days=W)
    sub = [iv for iv in ivc if iv[1] > lo and iv[1] != nm.DUMP_END]
    f = nm.qp_growth(sub, anchor_date)
    if f:
        r, se = f
        fits[W] = dict(n_intervals=len(sub), r_per_day=round(r, 7),
                       weekly=round(math.exp(7 * r), 5), se=round(se, 7),
                       t=round(r / se, 3) if se and se == se and se > 0 else None)
OUT["E_qp_fits_cases"] = fits
fitsd = {}
for W in (14, 21, 28, 42, 56, 84):
    lo = anchor_date - datetime.timedelta(days=W)
    sub = [iv for iv in ivd if iv[1] > lo and iv[1] != nm.DUMP_END]
    f = nm.qp_growth(sub, anchor_date)
    if f:
        r, se = f
        fitsd[W] = dict(r_per_day=round(r, 7), weekly=round(math.exp(7 * r), 5),
                        t=round(r / se, 3) if se and se == se and se > 0 else None)
OUT["E_qp_fits_deaths"] = fitsd

# ------------------------------------------- F  weekly-total log-linear regressions
regs = {}
for n in (3, 4, 5, 6, 7, 8, 10, 12):
    if len(wc) >= n:
        x = np.arange(n, dtype=float)
        out = {}
        for nm_, series in (("cases", wc), ("deaths", wd)):
            y = np.log(np.maximum(np.array(series[-n:], dtype=float), 1.0))
            b, a = np.polyfit(x, y, 1)
            resid = y - (a + b * x)
            out[nm_] = dict(weekly=round(math.exp(b), 5),
                            logsd=round(float(np.std(resid, ddof=1)) if n > 2 else 0.0, 5))
        regs[n] = out
OUT["F_weekly_regressions"] = regs

# ------------------------------------------------------- G  daily dispersion
disp = {}
for W in (14, 21, 28, 42, 56):
    lo = anchor_date - datetime.timedelta(days=W)
    out = {}
    for nm_, ivs in (("cases", ivc), ("deaths", ivd)):
        v = [iv[3] for iv in ivs if iv[2] == 1 and iv[1] > lo and iv[1] != nm.DUMP_END]
        if len(v) >= 6:
            m, var = float(np.mean(v)), float(np.var(v, ddof=1))
            k = (m * m / (var - m)) if var > m else None
            out[nm_] = dict(n=len(v), mean=round(m, 3), var=round(var, 3),
                            k=(round(k, 2) if k else None))
    disp[W] = out
OUT["G_dispersion"] = disp

# ----------------------------------------- H  trailing per-day rates and d/c ratios
tr = {}
for W in (7, 14, 21, 28, 35, 42, 56, 70):
    s = anchor_date - datetime.timedelta(days=W)
    if s in cumc and s in cumd:
        c, k = cumc[anchor_date] - cumc[s], cumd[anchor_date] - cumd[s]
        tr[W] = dict(cases=round(c, 1), deaths=round(k, 1),
                     cases_per_day=round(c / W, 4), deaths_per_day=round(k / W, 4),
                     ratio=round(k / max(c, 1), 5))
OUT["H_trailing"] = tr

# ------------------------------------------------- I  gap and bulk-step census
alld = {r[0] for r in rows}
span = (rows[-1][0] - rows[0][0]).days
gaps = [str(rows[0][0] + datetime.timedelta(days=i)) for i in range(span + 1)
        if (rows[0][0] + datetime.timedelta(days=i)) not in alld]
blanks = [dict(date=str(r[0]), cases=r[1], deaths=r[2]) for r in rows
          if r[1] is None or r[2] is None]
steps = []
for i, (s, e, n, c) in enumerate(ivc):
    if n != 1:
        continue
    prev = [iv[3] / iv[2] for iv in ivc[max(0, i - 7):i]]
    if len(prev) >= 4:
        med = float(np.median(prev))
        if med > 0 and c / med >= 3.0:
            kk = next((iv[3] for iv in ivd if iv[1] == e and iv[2] == 1), None)
            steps.append(dict(date=str(e), cases=int(c), trailing_median=round(med, 2),
                              ratio=round(c / med, 2),
                              deaths=(int(kk) if kk is not None else None)))
def unrep(metric_pts, days):
    lo = anchor_date - datetime.timedelta(days=days)
    have = {d for d, _ in metric_pts if lo < d <= anchor_date}
    return days - len(have)
OUT["I_artefacts"] = dict(
    whole_row_gaps=gaps, metric_blanks=blanks, bulk_steps=steps,
    unreported_case_days_last14=unrep(pc, 14), unreported_case_days_last60=unrep(pc, 60),
    unreported_death_days_last14=unrep(pd_, 14), unreported_death_days_last60=unrep(pd_, 60),
    sundays_last90=dict(
        total=sum(1 for i in range(90)
                  if (anchor_date - datetime.timedelta(days=i)).weekday() == 6),
        cases_reported=sum(1 for i in range(90)
                           if (anchor_date - datetime.timedelta(days=i)).weekday() == 6
                           and (anchor_date - datetime.timedelta(days=i)) in
                           {d for d, _ in pc}),
        deaths_reported=sum(1 for i in range(90)
                            if (anchor_date - datetime.timedelta(days=i)).weekday() == 6
                            and (anchor_date - datetime.timedelta(days=i)) in
                            {d for d, _ in pd_})),
)

# -------------------------------------------------------------- J  baselines
bl = nm.baselines(rows, anchor_date, horizons)
wl = [(horizons[0] - anchor_date).days, 7, 7, 7]
OUT["J_baselines"] = {}
for name, v in bl.items():
    cc = [round(x) for x in v["cases"]]
    dd = [round(x) for x in v["deaths"]]
    OUT["J_baselines"][name] = dict(
        new_cases=cc, new_deaths=dd,
        cum_cases=[A_C + sum(cc[:i + 1]) for i in range(4)],
        cum_deaths=[A_D + sum(dd[:i + 1]) for i in range(4)],
        weekly_rate_cases=[round(cc[i] * 7 / wl[i], 1) for i in range(4)],
        weekly_rate_deaths=[round(dd[i] * 7 / wl[i], 1) for i in range(4)])

# -------------------------------------------------- K  day-of-week + window factor
dow = {}
for nm_, ivs in (("cases", ivc), ("deaths", ivd)):
    lo = anchor_date - datetime.timedelta(days=60)
    one = [(iv[1], iv[3]) for iv in ivs if iv[2] == 1 and iv[1] > lo and iv[1] != nm.DUMP_END]
    if not one:
        continue
    mean_all = float(np.mean([c for _, c in one]))
    rel = {}
    for w in range(7):
        v = [c for d2, c in one if d2.weekday() == w]
        rel[w] = dict(n=len(v), mean=round(float(np.mean(v)), 3) if v else None,
                      rel=round(float(np.mean(v)) / mean_all, 4) if v else None)
    # the realised composition of the +1 window
    comp = [(anchor_date + datetime.timedelta(days=i)).weekday()
            for i in range(1, wl[0] + 1)]
    fac = float(np.mean([rel[w]["rel"] for w in comp if rel[w]["rel"]]))
    dow[nm_] = dict(n_one_day=len(one), mean_all=round(mean_all, 3),
                    relatives={str(w): rel[w] for w in range(7)},
                    plus1_window_weekdays=comp, plus1_window_factor=round(fac, 4))
OUT["K_day_of_week"] = dow

# ------------------------------------------------------------ L  case->death lag
lagout = {}
rc = [(d2, cumc[d2] - cumc[d2 - datetime.timedelta(days=7)]) for d2 in sorted(cumc)
      if d2 - datetime.timedelta(days=7) in cumc]
rd = {d2: cumd[d2] - cumd[d2 - datetime.timedelta(days=7)] for d2 in sorted(cumd)
      if d2 - datetime.timedelta(days=7) in cumd}
for lag in range(0, 21):
    xs, ys = [], []
    for d2, c in rc:
        t = d2 + datetime.timedelta(days=lag)
        if t in rd and c > 0 and rd[t] > 0 and d2 > nm.DUMP_END:
            xs.append(math.log(c)); ys.append(math.log(rd[t]))
    if len(xs) > 25:
        lagout[lag] = dict(n=len(xs), corr=round(float(np.corrcoef(xs, ys)[0, 1]), 4))
OUT["L_death_lag"] = lagout

# ------------------------------- M  how unusual is the anchor week's death:case ratio
ratios = [w["ratio"] for w in wk]
if len(ratios) >= 9:
    base = ratios[-9:-1]
    mu, sd = float(np.mean(base)), float(np.std(base, ddof=1))
    OUT["M_ratio_z"] = dict(
        anchor_week=ratios[-1], baseline_weeks=[wk[i]["week_end"] for i in
                                                range(len(wk) - 9, len(wk) - 1)],
        baseline_mean=round(mu, 5), baseline_sd=round(sd, 5),
        anchor_z=round((ratios[-1] - mu) / sd, 3))
    if len(ratios) >= 10:
        fort = float(np.mean(ratios[-2:]))
        base2 = ratios[-10:-2]
        mu2, sd2 = float(np.mean(base2)), float(np.std(base2, ddof=1))
        OUT["M_ratio_z"]["fortnight_mean"] = round(fort, 5)
        OUT["M_ratio_z"]["fortnight_z"] = round((fort - mu2) / sd2, 3)
    # last round's elevated fortnight, now one week old
    if len(ratios) >= 3:
        OUT["M_ratio_z"]["last3_weeks"] = ratios[-3:]

# ----------------------------------------------------------- N  revision check
prior_anchor_checks = {
    "2026-10-04": (8603, 4148), "2026-10-11": (9066, 4381),
    "2026-10-18": (9552, 4602), "2026-10-24": (9964, 4841),
    "2026-10-31": (10467, 5103), "2026-10-30": (10414, 5058),
}
chk = {}
for ds, (c, k) in prior_anchor_checks.items():
    d2 = datetime.date.fromisoformat(ds)
    got = next((r for r in rows if r[0] == d2), None)
    chk[ds] = dict(expect_cases=c, expect_deaths=k,
                   got_cases=(got[1] if got else None),
                   got_deaths=(got[2] if got else None),
                   match=(got is not None and got[1] == c and got[2] == k))
OUT["N_revision_check"] = chk

# ------------------------------- O  excursion persistence: 1-week spike vs 2-week regime
# Measured on a DAILY-STEPPED grid of trailing 7-day windows, exactly as round 2026-11-03
# did, so the two rounds' numbers are comparable.  The grid is heavily autocorrelated
# (each origin shares six of seven days with its neighbour), so n is an effective-sample
# overstatement; it is the same overstatement both rounds.
grid = []
d = anchor_date
while d - datetime.timedelta(days=7 * 11) in cumc:
    grid.append(d); d -= datetime.timedelta(days=1)

def dcw_at(d0, off):
    e = d0 - datetime.timedelta(days=7 * off)
    s = e - datetime.timedelta(days=7)
    if s not in cumc or e not in cumc or s not in cumd or e not in cumd:
        return None
    c = cumc[e] - cumc[s]
    return (cumd[e] - cumd[s]) / c if c > 0 else None

exc1, exc2 = [], []
for d0 in grid:
    nxt, cur = dcw_at(d0, 0), dcw_at(d0, 1)
    base = [dcw_at(d0, i) for i in range(2, 10)]
    if nxt and cur and all(base):
        lb = np.log(np.array(base)); mu, sd = float(lb.mean()), float(lb.std(ddof=1))
        if sd > 0 and abs(math.log(cur) - mu) > 1e-9:
            exc1.append(dict(z=(math.log(cur) - mu) / sd,
                             kept=(math.log(nxt) - mu) / (math.log(cur) - mu)))
    a, b = dcw_at(d0, 1), dcw_at(d0, 2)
    base2 = [dcw_at(d0, i) for i in range(3, 11)]
    if nxt and a and b and all(base2):
        lb = np.log(np.array(base2)); mu, sd = float(lb.mean()), float(lb.std(ddof=1))
        cur2 = (math.log(a) + math.log(b)) / 2.0
        if sd > 0 and abs(cur2 - mu) > 1e-9:
            exc2.append(dict(z=(cur2 - mu) / sd, kept=(math.log(nxt) - mu) / (cur2 - mu)))
OUT["O_excursion"] = dict(n_grid=len(grid))
for tag, exc in (("1wk", exc1), ("fortnight", exc2)):
    for thr in (1.0, 1.5, 2.0):
        sel = [e["kept"] for e in exc if abs(e["z"]) >= thr]
        OUT["O_excursion"][f"{tag}_absz_ge_{thr}"] = dict(
            n=len(sel), mean=(round(float(np.mean(sel)), 4) if sel else None),
            median=(round(float(np.median(sel)), 4) if sel else None))
# AR(1) on log weekly d/c over interleaved non-overlapping phases
phis = []
for ph in range(7):
    s = []
    for j in range(14):
        e = anchor_date - datetime.timedelta(days=ph + 7 * j)
        v = dcw_at(e, 0)
        if v:
            s.append(math.log(v))
    if len(s) < 8:
        continue
    s = s[::-1]
    x, y = np.array(s[:-1]), np.array(s[1:])
    den = ((x - x.mean()) ** 2).sum()
    if den > 0:
        phis.append(round(float(((x - x.mean()) * (y - y.mean())).sum() / den), 4))
OUT["O_excursion"]["ar1_phases"] = phis
OUT["O_excursion"]["ar1_mean"] = round(float(np.mean(phis)), 4) if phis else None

# ---------------------- P  what a weekly CASE total does after a one-week dip (new)
# THE judgment of this round: the trailing 7-day case rate is 5-7% below the 14/21/28-day
# rates.  Does a dip revert, or is it the new level?  Measured on the same daily-stepped
# grid: when a trailing 7-day total comes in at least X% below the mean of the four
# 7-day blocks before it, what do the NEXT one and NEXT four weeks do, relative to
# (a) the dip week and (b) that trailing 4-week mean?
def wtot(d0, off):
    e = d0 - datetime.timedelta(days=7 * off)
    s = e - datetime.timedelta(days=7)
    if s not in cumc or e not in cumc:
        return None
    return cumc[e] - cumc[s]

dipout = {}
for thr in (0.00, 0.04, 0.07, 0.10):
    rows_ = []
    for d0 in grid:
        dip = wtot(d0, 1)
        base = [wtot(d0, i) for i in range(2, 6)]
        nxt1 = wtot(d0, 0)
        nxt4 = [wtot(d0 - datetime.timedelta(days=7 * j), 0) for j in range(0, -4, -1)]
        if dip is None or nxt1 is None or any(b is None for b in base):
            continue
        m4 = float(np.mean(base))
        if m4 <= 0 or dip <= 0:
            continue
        if (m4 - dip) / m4 < thr:
            continue
        rec = dict(next_over_dip=nxt1 / dip, next_over_mean4=nxt1 / m4)
        if all(v is not None for v in nxt4):
            rec["next4_over_dip"] = float(np.mean(nxt4)) / dip
            rec["next4_over_mean4"] = float(np.mean(nxt4)) / m4
        rows_.append(rec)
    if rows_:
        def agg(key):
            v = [r[key] for r in rows_ if key in r]
            return dict(n=len(v), mean=round(float(np.mean(v)), 4),
                        median=round(float(np.median(v)), 4)) if v else None
        dipout[f"dip_ge_{int(thr*100)}pct"] = {k: agg(k) for k in
                                               ("next_over_dip", "next_over_mean4",
                                                "next4_over_dip", "next4_over_mean4")}
# the live reading
if len(wc) >= 5:
    m4live = float(np.mean(wc[-5:-1]))
    dipout["live"] = dict(anchor_week=wc[-1], trailing_mean4=round(m4live, 3),
                          shortfall_pct=round(100 * (m4live - wc[-1]) / m4live, 2),
                          rate7=round(tr[7]["cases_per_day"], 4),
                          rate14=round(tr[14]["cases_per_day"], 4),
                          rate21=round(tr[21]["cases_per_day"], 4),
                          rate28=round(tr[28]["cases_per_day"], 4),
                          rate7_over_rate21=round(tr[7]["cases_per_day"] /
                                                  tr[21]["cases_per_day"], 4))
OUT["P_dip_reversion_cases"] = dipout

# -------------- P2  what each candidate LEVEL window set implies at this anchor
lvlsets = {
    "7only": {7: 1.0},
    "shipped_prev": {7: 0.35, 14: 0.30, 21: 0.20, 28: 0.15},
    "7heavy": {7: 0.50, 14: 0.30, 21: 0.20},
    "7very_heavy": {7: 0.65, 14: 0.25, 21: 0.10},
    "14only": {14: 1.0},
    "equal_4": {7: 0.25, 14: 0.25, 21: 0.25, 28: 0.25},
}
p2 = {}
for name, wts in lvlsets.items():
    acc = sum(w * tr[W]["cases_per_day"] for W, w in wts.items() if W in tr)
    tot = sum(w for W, w in wts.items() if W in tr)
    p2[name] = dict(weights={str(k): v for k, v in wts.items()},
                    L0_raw=round(acc / tot, 4),
                    implied_weekly=round(7 * acc / tot, 1),
                    vs_rate7=round((acc / tot) / tr[7]["cases_per_day"], 4))
OUT["P2_level_sets"] = p2

# -------------------------------------------------------------- estimator echo
est = nm.estimate(rows, anchor_date, nm.PARAMS)
OUT["Q_estimate_at_inherited_params"] = {
    k: (round(v, 6) if isinstance(v, float) else v)
    for k, v in est.items() if not isinstance(v, dict)}
OUT["Q_estimate_at_inherited_params"]["levels"] = {
    str(k): [round(x, 5) for x in v] for k, v in est["levels"].items()}
OUT["Q_estimate_at_inherited_params"]["dlevels"] = {
    str(k): round(v, 5) for k, v in est["dlevels"].items()}
OUT["Q_estimate_at_inherited_params"]["fits"] = {
    str(k): [round(x, 7) for x in v] for k, v in est["fits"].items()}

p = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                 "numbers_diag_2026-12-22.json")
with open(p, "w") as f:
    json.dump(OUT, f, indent=1)
print("wrote", p)
for k in OUT:
    print("  block", k)
