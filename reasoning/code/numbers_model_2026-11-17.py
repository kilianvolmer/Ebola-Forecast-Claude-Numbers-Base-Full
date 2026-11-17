#!/usr/bin/env python3
"""Shared estimator + simulator for the DRC confirmed case/death numbers forecast.

Round 2026-11-10.  Imported identically by

  numbers_forecast_2026-11-10.py    (the shipped forecast)
  numbers_backtest_2026-11-10.py    (rolling-origin calibration + the baselines)
  numbers_windowcheck_2026-11-10.py / numbers_trace_2026-11-10.py

so the backtest scores exactly the procedure that ships.

Reads nothing but data/processed/DRC_numerical_data_daily.csv.
Every judgment call is a named entry in PARAMS with the evidence it rests on beside it.

WHAT CHANGED FROM ROUND 2026-11-10
  * THE DEATH:CASE RATIO BOUNCED BACK UP, AND THE ANSWER IS TO STOP CHASING IT.
    Round 2026-11-10 read a LOW anchor week (d/c 0.4857) and shipped rho = 0.4925
    on a 7-heavy death-level set {7:.70,14:.30}; the week that has since printed came
    in at 245 deaths on 456 cases, d/c 0.5373, and that round's +1 death median is
    tracking ~9% LOW (numbers_priorcheck_2026-11-17.json, pending block).  The weekly
    d/c now reads .5501 .5209 .4857 .5373 over four weeks -- it oscillates, it does
    not trend.  Three independent measurements say a 7-heavy set chases that noise:
      - numbers_rhocheck_2026-11-17.py A: 1-week ratio MAE 0.0349 at {7:1.0} against
        0.0285-0.0289 for the smoothed sets, a 17-21% penalty for recency;
      - its PART C: AR(1) phi on log weekly d/c = 0.106 over interleaved
        non-overlapping phases, i.e. implied shrink 0.89 toward the long-run level;
      - numbers_diag_2026-11-17.json O: a ONE-WEEK |z| >= 1 d/c excursion persists
        only 0.33 (mean) / 0.44 (median) into the next week, against 0.71 for a
        FORTNIGHT excursion.  The live anchor week is z = +1.23; the fortnight is
        z = +0.39.  So there is a one-week excursion and almost no fortnight one.
    DEATH_LEVEL_WINDOW_WEIGHTS {7:.70,14:.30} -> {7:.45,14:.35,21:.20}.  This is a
    deliberate MIDPOINT, because the whole-model rolling-origin backtest still
    prefers recency (death MAE 0.2831 at {7:1.0}, 0.2871 at the previous set, 0.2914
    here, 0.2957-0.2962 at the smoothest sets) while the direct ratio measurement
    prefers smoothing in the opposite order.  The two disagree because the shipped
    quantity is rho x PREDICTED cases: a 7-heavy rho paired with a 7-heavy case level
    collapses to near-pure persistence of the death LEVEL and so sheds the case-
    forecast error, which flatters it in the whole-model score.  The chosen set is
    within 2.9% of the best whole-model score and within 4.0% of the best ratio
    score; neither measurement is sacrificed to the other.  Live, the whole column
    spans rho 0.5118 ({14:1.0}) to 0.5337 ({7:1.0}); the shipped value is 0.5222.
  * WIDTH NARROWED ~10% IN THE MIDDLE, TAILS KEPT.  Three independent readings say
    the 50% bands are wide: the all-origin backtest (case `new` cov50 0.63 against a
    0.50 target), the plateau-only origins (cov50 0.87), and the SHIPPED-forecast
    record itself (numbers_priorcheck_2026-11-17.json: last 5 rounds cov50 1.00 on
    14 closed case windows, 0.79 on deaths, cov90 1.00 on both).  The by-horizon
    split puts the excess at +2..+4, not at +1 (0.47/0.72/0.65/0.56), i.e. in the
    COMPOUNDING terms rather than the per-window reporting shock, so:
        GROWTH_SD        0.025 -> 0.022
        LEVEL_LOGSD      0.075 -> 0.065     (shared, per path)
        REGIME_SHIFT_SD  0.075 -> 0.085     (shared, per path -- raised, see below)
        WIN_SHOCK_SD     0.140 -> 0.135
    LEVEL_LOGSD and REGIME_SHIFT_SD are the same mathematical object (a per-path
    multiplicative constant shared by all four windows and both metrics), so what
    matters is their quadrature total: 0.106 -> 0.107, i.e. UNCHANGED.  The shared
    across-horizon dependence that carries the cumulative bands is deliberately left
    where it was; only the compounding growth spread and the per-window shock come in.
    This is a modest trim, NOT a recalibration to the plateau: calibrating to the
    plateau-only origins would mean roughly halving the widths, and the published
    scenario assessment (CDC CFA, 2026-11-02) still rates a sustained, expanding
    outbreak the most likely course, so the tails stay where they are.
  * REGIME_DF ADDED AND LEFT OFF.  A Student-t(4) shared regime step was built and
    scored (numbers_confirm_2026-11-17.py C2) on the theory that it would move width
    out of the middle and into the tails.  It moved all-origin cumulative cov90 by
    0.00 at every tested sd and slightly RE-widened the case middle, so it is not
    used.  It stays in the code, documented, as a tested-and-rejected option.
  * EVERYTHING ELSE HELD.  GROWTH_PERSISTENCE_WEIGHT stays 0.55 (still the case-bias
    zero-crossing: -0.0028 at 0.50, +0.0043 at 0.55).  LEVEL_WINDOW_WEIGHTS stays
    {7:.50,14:.30,21:.20}: this round every candidate level set lands within 2.4% of
    every other (454.5-465.4 cases/week) so the choice carries almost nothing, and
    the backtest separates them by under 0.6% of MAE.  GROWTH_WINDOW_WEIGHTS,
    RHO_SHRINK_LONG (0.15), the dispersion and the artefact hazards are unchanged.
"""
from __future__ import annotations
import csv, datetime, math, os
import numpy as np

ROOT = "/home/user/Ebola-Forecast-Claude-Numbers-Base-Full"
SERIES = os.path.join(ROOT, "data/processed/DRC_numerical_data_daily.csv")

# The single bulk reclassification in the record (diag I): 2026-07-22 posted +369 cases
# and +236 deaths against a trailing median of 58/day (x6.4).  It stays in the cumulative
# anchor (the anchor is the *reported* figure) but is excluded from every level / growth /
# ratio / dispersion estimate, in the shipped run and at every backtest origin alike.
DUMP_END = datetime.date(2026, 7, 22)

# ----------------------------------------------------------------------------------
# PARAMETERS.  Values marked [BT] were chosen by numbers_backtest_2026-11-10.py.
# ----------------------------------------------------------------------------------
PARAMS = dict(

    # --- central growth -----------------------------------------------------------
    # Interval-censored quasi-Poisson log-linear fits of the reported CASE increments
    # over each trailing window, averaged with these weights.  The spread of windows IS
    # the robustness device: no single window is treated as the answer.  The 7- and
    # 10-day windows are excluded entirely -- one week of within-week shape fitted
    # through seven points, |t| ~ 1, no information about the four-week horizon.
    GROWTH_WINDOW_WEIGHTS={14: 0.12, 21: 0.12, 28: 0.12, 35: 0.16,
                           42: 0.16, 49: 0.16, 56: 0.16},

    # Shrinkage of the fitted blend toward the naive persistence baseline (r = 0).
    # 0 = pure fitted trend, 1 = pure persistence.  [BT] -- set at the case-bias
    # zero-crossing of the rolling-origin backtest.
    GROWTH_PERSISTENCE_WEIGHT=0.55,

    # Weekly damping of the (drawn) growth rate, symmetric so a drawn rebound damps too.
    # Deceleration is applied to the RATE, never imposed on the LEVEL -- the published
    # rolling-origin evaluation of this outbreak found the saturating Gompertz curve the
    # worst-calibrated candidate at every horizon.
    DAMP=0.85,

    # --- central level ------------------------------------------------------------
    # Trailing-window mean daily CASE rates, each re-centred from its own midpoint to
    # the anchor at r0, then averaged with these weights.  7/14/21/28 are whole numbers
    # of weeks back from the anchor, so each is day-of-week complete whatever weekday
    # the anchor falls on.
    # [BT] MOVED TOWARD RECENCY THIS ROUND, 7-day weight 0.35 -> 0.50, 28-day dropped.
    # The trailing 7-day case rate is 64.71/day against 68.29 (14 d), 69.76 (21 d) and
    # 69.36 (28 d), so the set is worth ~4% of the shipped numbers where last round it
    # was worth 0.2%.  Rolling-origin case MAE is monotone in the 7-day weight
    # (7-only 0.2378, this set 0.2400, the previous set 0.2406, 14-only 0.2505); diag
    # block P finds that a weekly total which dips >=4% below its own trailing 4-week
    # mean is followed by a week at ~1.03x the DIP, not ~1.00x the mean, i.e. the dip
    # does not revert; and the published rolling-origin evaluation of this outbreak
    # found the naive trailing-7-day mean the best point predictor.  Against all three:
    # last round the 7-day window was the HIGHEST of the four and a 7-only level would
    # have been worse, which is why some smoothing is kept rather than going to 7-only.
    LEVEL_WINDOW_WEIGHTS={7: 0.50, 14: 0.30, 21: 0.20},

    # --- death level --------------------------------------------------------------
    # "direct": rho = (weighted trailing DEATH rate) / (weighted trailing CASE rate),
    # both over DEATH_LEVEL_WINDOW_WEIGHTS -- the re-centring factor cancels.
    # "ratio" : rho = weighted trailing deaths/cases ratio over RATIO_WINDOW_WEIGHTS.
    DEATH_LEVEL_MODE="direct",
    RATIO_WINDOW_WEIGHTS={7: 0.20, 14: 0.30, 21: 0.30, 28: 0.20},

    # The death LEVEL is smoothed over its own window set, separate from the case level.
    # 2026-11-03 used {7:.55,14:.45} because an elevated d/c fortnight straddled the
    # 7-day window's edge; that fortnight has now reverted (weekly d/c .5501 -> .5209
    # -> .4857), so the 14-day window carries one reverted week and one stale elevated
    # one and the structural reason for the even blend is gone.  The two measurements
    # disagree and are both reported: the whole-model rolling-origin backtest puts
    # death MAE at 0.3036 for {7:1.0}, 0.3071 for this set and 0.3086 for {7:.55,14:.45}
    # (more recency better), while the direct ratio-prediction measurement
    # (numbers_rhocheck_2026-11-10.py A) puts 1-week ratio MAE at 0.0363 for {7:1.0},
    # 0.0348 here and 0.0318 for {14:1.0} (less recency better).  {7:.70,14:.30} is
    # taken between them, leaning to the side the case level also leans.  Live, the
    # whole column spans rho 0.4857 ({7:1.0}) to 0.5042 ({14:1.0}), i.e. 3.8%.  [BT]
    DEATH_LEVEL_WINDOW_WEIGHTS={7: 0.45, 14: 0.35, 21: 0.20},

    # Shrink the short-weighted rho toward the ratio measured over a long trailing
    # window, which no single week can dominate:
    #   rho_raw = (1 - RHO_SHRINK_LONG) * rho_short + RHO_SHRINK_LONG * rho_long
    # RHO_SHRINK_LONG = 0 carries the recent ratio in full; 1 discards it entirely.
    RHO_LONG_WINDOW=42,       # [BT] 28/35/42/49/56 all give rho_long 0.499-0.514 at this
                              # anchor and death MAE within ~0.01 of each other.
    RHO_SHRINK_LONG=0.15,     # [BT] -- lowered from 0.30.  The parameter exists to damp
                              # a d/c EXCURSION, and this round there is none: the anchor
                              # week sits at z = -0.40 against its own eight-week baseline
                              # and the fortnight at z = +0.33, against last round's
                              # fortnight z = +1.93.  rho_short (0.4914) and rho_long
                              # (0.4984) differ by 1.4%, so the whole 0 -> 1 range of this
                              # parameter moves rho by 1.4% and the +4 cumulative deaths
                              # by ~0.2%.  The rolling-origin backtest is monotone in
                              # favour of less shrinkage (death bias +0.040/MAE 0.290 at
                              # s = 0 rising to +0.096/0.355 at s = 1) and the direct
                              # ratio measurement's optimum is s = 0.0-0.3 depending on
                              # window set and horizon.  0.15 sits inside that range and
                              # keeps a stabiliser for the 4-week horizon without
                              # carrying a stale level.

    RHO_ADJ=1.000,            # [BT] residual bias correction on the death level
    RHO_BETA=-0.002,          # relative drift of rho per week (fat-tailed, both signs)
    RHO_SLOPE_SD=0.036,       # [BT] sd of that weekly relative drift.  Raised from
                              # 0.012: sweep S2 shows it is the DEATH-SPECIFIC
                              # COMPOUNDING width, lifting death cov50 at +3 from 0.53
                              # to 0.67 and at +4 from 0.29 to 0.36 at no MAE cost,
                              # without touching the case bands.  3.6%/week of relative
                              # ratio drift is well inside what the series shows: the
                              # weekly d/c has gone .447 -> .550 -> .521 in three weeks.
    RHO_EPS_SD=0.070,         # [BT] per-window ratio noise.  The last 13 anchor-aligned
                              # weekly d/c readings are .555 .561 .557 .510 .469 .503
                              # .475 .511 .447 .512 .472 .550 .521 -- log-sd ~0.07 over
                              # 13 weeks, ~0.06 over the last 8.
    RHO_EPS_DF=4.0,           # [BT] Student-t df for that per-window ratio noise.  The
                              # death PIT histogram's decile-10 bulge is occasional large
                              # UNDER-prediction, which a fat upper tail repairs without
                              # over-widening the middle.
    RHO_MIN=0.25, RHO_MAX=0.80,
    DEATH_LAG_DAYS=0,         # [BT] diag2 L: corr(log 7-day cases, log 7-day deaths)
                              # peaks at lag 0 and falls monotonically with lag.  In a
                              # sitrep ledger deaths and cases are posted together.
    DEATH_CASE_NOISE_SHARE=0.85,   # how strongly deaths track the REALISED noisy case count

    # --- stochastic structure -----------------------------------------------------
    LEVEL_LOGSD=0.065,        # anchor-level uncertainty (shared across all four
                              # windows AND both metrics, so it is the same object as
                              # REGIME_SHIFT_SD; the quadrature total of the two is
                              # what the cumulative bands see: 0.107, was 0.106.)
    GROWTH_SD=0.022,          # [BT] sd of the per-path growth rate, Student-t(5) tails.
                              # Lowered from 0.025: the backtest's excess 50% width sits
                              # at +2..+4 (cov50 0.47/0.72/0.65/0.56), which is where the
                              # compounding growth spread acts and the per-window shock
                              # does not.  All-origin case `new` cov50 0.63 -> 0.60,
                              # deaths 0.57 -> 0.53, plateau-origin cases 0.87 -> 0.80.
    GROWTH_DF=5.0,
    RW_SD=0.0145,             # random walk on log intensity, per day
    REGIME_SHIFT_SD=0.085,    # [BT] one persistent step per path, shared by all windows
                              # AND both metrics -- raised from 0.050.  It is the
                              # across-horizon dependence term, so it widens CUMULATIVE
                              # without touching the per-window `new` bands, which is
                              # exactly what the evidence asked for: the prior-round
                              # check (numbers_priorcheck_2026-11-10.py) found the
                              # shipped cumulative 90% bands at cov90 0.77/0.75/0.73
                              # (cases) and 0.85/0.83/0.82 (deaths) at +2/+3/+4 while
                              # the `new` bands sat at 0.85-1.00.  Sweep S2: 0.050 ->
                              # 0.075 lifts backtest cumulative cov90 from 0.89/0.86 to
                              # 0.92/0.88 with case `new` cov50/cov90 unchanged at
                              # 0.61/0.92.  0.105 would add no further cumulative
                              # coverage and would push case `new` cov50 to 0.62.
    REGIME_DF=None,           # Student-t df for the shared regime step (None = normal).
                              # Built and scored this round at df=4 and sd 0.085/0.095/
                              # 0.105; it changed all-origin cumulative cov90 by 0.00 and
                              # slightly re-widened the case middle, so it is NOT used.

    WIN_SHOCK_SD=0.135,       # [BT] per-window reporting shock, shared by cases & deaths
                              # (they come out of the same sitrep), independent across
                              # windows.  This round's +1 is again a ragged 8-day bridge.
    K_DAY_CASES=30.0,         # diag G: daily-increment negative-binomial k, measured
    K_DAY_DEATHS=50.0,        # [BT] mid-range of the measured death k

    # --- reporting artefacts ------------------------------------------------------
    # Probability that a horizon DATE carries no sitrep, so the reported cumulative on
    # that date is the previous day's figure and the missed days are picked up by the
    # next window.  All four horizon dates are Sundays.
    MISS_PROB=0.05,           # raised from 0.04: the record now carries a metric-level
                              # blank (2026-10-30 deaths) as well as whole-row gaps, so
                              # the chance that a horizon date is missing A METRIC is a
                              # little higher than the whole-row gap rate alone implies.
    MISS_2DAY_SHARE=0.25,

    # Bulk reclassification hazard: one event in the 170-day record, discounted because
    # 101 dump-free days have followed and the suspected-case pipeline has shrunk.
    # Median size and the within-step death share come from the 2026-07-22 step itself
    # (236/369 = 0.640).
    DUMP_HAZARD_PER_DAY=0.0040,
    DUMP_MEDIAN_CASES=250.0,
    DUMP_LOGSD=0.55,
    DUMP_DEATH_SHARE=0.60,

    # --- simulation ---------------------------------------------------------------
    N_PATHS=200_000,
    SEED=20261117,
)

QCOLS = ["lo90","lo80","lo70","lo60","lo50","lo40","lo30","lo20","lo10","median",
         "hi10","hi20","hi30","hi40","hi50","hi60","hi70","hi80","hi90"]
QPCT  = [5,10,15,20,25,30,35,40,45,50,55,60,65,70,75,80,85,90,95]

CASES, DEATHS = 0, 1


# ----------------------------------------------------------------------------------
# data  -- PER-METRIC, because 2026-10-30 reports cases but not deaths
# ----------------------------------------------------------------------------------
def load_rows(cutoff: datetime.date):
    """Rows (date, cases|None, deaths|None) for DRC with at least one metric, date<=cutoff."""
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
            cv = int(c) if c else None
            kv = int(k) if k else None
            if cv is None and kv is None:
                continue
            out.append((d, cv, kv))
    out.sort()
    return out


def metric_points(rows, m):
    """[(date, value)] for metric m, on the dates where THAT metric is reported."""
    i = 1 + m
    return [(r[0], float(r[i])) for r in rows if r[i] is not None]


def frame(rows, forecast_date: datetime.date):
    """Task rule: anchor_date = latest date reporting EITHER metric; each metric's anchor
    is its own latest reported cumulative value on or before that date.  Horizons = the
    first four Sundays strictly after forecast_date."""
    anchor_date = rows[-1][0]
    ac = next(r[1] for r in reversed(rows) if r[1] is not None)
    ad = next(r[2] for r in reversed(rows) if r[2] is not None)
    h, d = [], forecast_date + datetime.timedelta(days=1)
    while len(h) < 4:
        if d.weekday() == 6:
            h.append(d)
        d += datetime.timedelta(days=1)
    return anchor_date, int(ac), int(ad), h


def cum_of(points):
    """Linear interpolation of one metric's cumulative onto every day it spans."""
    cum = {}
    for i in range(len(points) - 1):
        (da, va), (db, vb) = points[i], points[i + 1]
        n = (db - da).days
        for j in range(n):
            cum[da + datetime.timedelta(days=j)] = va + (vb - va) * j / n
    cum[points[-1][0]] = points[-1][1]
    return cum


def intervals_of(points):
    """[(start, end, n_days, count)] between consecutive REPORTED dates of one metric."""
    return [(points[i - 1][0], points[i][0], (points[i][0] - points[i - 1][0]).days,
             points[i][1] - points[i - 1][1]) for i in range(1, len(points))]


# ----------------------------------------------------------------------------------
# estimators
# ----------------------------------------------------------------------------------
def qp_growth(ivs, anchor_date):
    """Interval-censored quasi-Poisson log-linear growth rate r (per day).

    E[count over (a,b]] = n_days * exp(alpha + r * t_mid), t_mid relative to the anchor.
    IRLS; returns (r, se) or None.
    """
    if len(ivs) < 3:
        return None
    t = np.array([((s - anchor_date).days + (e - anchor_date).days) / 2.0
                  for s, e, n, _ in ivs])
    nd = np.array([float(n) for _, _, n, _ in ivs])
    y = np.array([float(iv[3]) for iv in ivs])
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
    try:
        cov = phi * np.linalg.inv(X.T @ np.diag(mu) @ X)
        se = math.sqrt(max(cov[1, 1], 0.0))
    except np.linalg.LinAlgError:
        se = float('nan')
    return beta[1], se


def estimate(rows, anchor_date, P):
    """Return the central inputs (L0, r0, rho) plus everything needed to trace them."""
    pc, pd_ = metric_points(rows, CASES), metric_points(rows, DEATHS)
    cumc, cumd = cum_of(pc), cum_of(pd_)
    ivc = intervals_of(pc)
    ac, ad = cumc[anchor_date], cumd[max(d for d in cumd if d <= anchor_date)]

    def win(W):
        """(cases, deaths) over the trailing W days ending at the anchor."""
        s = anchor_date - datetime.timedelta(days=W)
        if s not in cumc or s not in cumd:
            return None
        de = max(d for d in cumd if d <= anchor_date)
        return (ac - cumc[s], cumd[de] - cumd[s])

    # --- growth (cases) -----------------------------------------------------------
    fits, wsum, racc = {}, 0.0, 0.0
    for W, w in sorted(P["GROWTH_WINDOW_WEIGHTS"].items()):
        lo = anchor_date - datetime.timedelta(days=W)
        sub = [iv for iv in ivc if iv[1] > lo and iv[1] != DUMP_END]
        f = qp_growth(sub, anchor_date)
        if f is None:
            continue
        fits[W] = f
        racc += w * f[0]
        wsum += w
    r_fit = racc / wsum if wsum > 0 else 0.0
    r0 = (1.0 - P["GROWTH_PERSISTENCE_WEIGHT"]) * r_fit

    # --- case level (re-centred trailing means) -----------------------------------
    lacc, lw, levels = 0.0, 0.0, {}
    for W, w in sorted(P["LEVEL_WINDOW_WEIGHTS"].items()):
        v = win(W)
        if v is None:
            continue
        raw = v[0] / W
        rec = raw * math.exp(r0 * (W / 2.0))   # midpoint -> anchor
        levels[W] = (raw, rec)
        lacc += w * rec
        lw += w
    L0 = lacc / lw if lw > 0 else 0.0

    # --- death : case ratio -------------------------------------------------------
    racc2, rw, ratios = 0.0, 0.0, {}
    for W, w in sorted(P["RATIO_WINDOW_WEIGHTS"].items()):
        v = win(W)
        if v is None or v[0] <= 0:
            continue
        ratios[W] = v[1] / v[0]
        racc2 += w * ratios[W]
        rw += w
    rho_ratio = racc2 / rw if rw > 0 else 0.48

    DWW = P.get("DEATH_LEVEL_WINDOW_WEIGHTS") or P["LEVEL_WINDOW_WEIGHTS"]
    dacc, dw, dlevels = 0.0, 0.0, {}
    cacc, cw = 0.0, 0.0
    for W, w in sorted(DWW.items()):
        v = win(W)
        if v is None:
            continue
        dlevels[W] = v[1] / W
        dacc += w * dlevels[W]
        cacc += w * (v[0] / W)        # the case rate over the SAME windows, so the
        dw += w                        # re-centring factor cancels in the quotient
        cw += w
    D0_raw = dacc / dw if dw > 0 else 0.0
    L0_raw = cacc / cw if cw > 0 else 0.0
    rho_direct = (D0_raw / L0_raw) if L0_raw > 0 else rho_ratio

    rho_short = rho_direct if P.get("DEATH_LEVEL_MODE", "ratio") == "direct" else rho_ratio

    LW = int(P.get("RHO_LONG_WINDOW", 42))
    vlong = win(LW)
    rho_long = (vlong[1] / vlong[0]) if (vlong is not None and vlong[0] > 0) else rho_short
    s = float(P.get("RHO_SHRINK_LONG", 0.0))
    rho_raw = (1.0 - s) * rho_short + s * rho_long
    rho = rho_raw * P["RHO_ADJ"]

    return dict(L0=L0, r0=r0, r_fit=r_fit, rho=rho, rho_raw=rho_raw,
                rho_short=rho_short, rho_long=rho_long,
                rho_ratio=rho_ratio, rho_direct=rho_direct,
                D0_raw=D0_raw, L0_raw=L0_raw, dlevels=dlevels,
                fits=fits, levels=levels, ratios=ratios,
                anchor_cases=int(round(ac)), anchor_deaths=int(round(ad)))


# ----------------------------------------------------------------------------------
# simulator
# ----------------------------------------------------------------------------------
def simulate(est, anchor_date, horizons, P, n_paths=None, seed=None):
    """Joint predictive distribution over the four reported increments.

    Returns dict with arrays (n_paths, 4): new_c, new_d, cum_c, cum_d.
    Cumulative is accumulated ON EACH PATH, so quantiles are never added across horizons.
    """
    rng = np.random.default_rng(P["SEED"] if seed is None else seed)
    N = P["N_PATHS"] if n_paths is None else n_paths
    L0, r0, rho0 = est["L0"], est["r0"], est["rho"]
    A_C, A_D = est["anchor_cases"], est["anchor_deaths"]

    T = (horizons[-1] - anchor_date).days                       # total days simulated
    bounds = [(horizons[i] - anchor_date).days for i in range(4)]

    # --- per-path global draws ----------------------------------------------------
    level = np.exp(rng.normal(0.0, P["LEVEL_LOGSD"], N))
    tdraw = rng.standard_t(P["GROWTH_DF"], N) / math.sqrt(P["GROWTH_DF"] / (P["GROWTH_DF"] - 2.0))
    r = r0 + P["GROWTH_SD"] * tdraw
    rdf = P.get("REGIME_DF")
    if rdf:
        # Student-t, scaled to unit variance: at fixed sd this moves width OUT of the
        # middle and INTO the tails, which is what the record looks like -- long runs
        # of calm weeks punctuated by one bulk reclassification and one death surge.
        regime = np.exp(P["REGIME_SHIFT_SD"] *
                        rng.standard_t(rdf, N) / math.sqrt(rdf / (rdf - 2.0)))
    else:
        regime = np.exp(rng.normal(0.0, P["REGIME_SHIFT_SD"], N))
    rho_slope = rho0 * (P["RHO_BETA"] + P["RHO_SLOPE_SD"] *
                        rng.standard_t(5, N) / math.sqrt(5 / 3.0))

    # --- daily log-intensity path -------------------------------------------------
    k = np.arange(1, T + 1)
    damp = P["DAMP"] ** ((k - 1) / 7.0)
    drift = np.cumsum(damp)[None, :] * r[:, None]
    rw = np.cumsum(rng.normal(0.0, P["RW_SD"], (N, T)), axis=1)
    log_mu = np.log(L0) + np.log(level)[:, None] + drift + rw
    mu_day = np.exp(np.clip(log_mu, -20, 20))

    lag = int(P["DEATH_LAG_DAYS"])
    mu_day_d = (np.concatenate([np.full((N, lag), L0), mu_day[:, :T - lag]], axis=1)
                if lag else mu_day)

    # --- missed-report mechanism --------------------------------------------------
    miss = rng.random((N, 4)) < P["MISS_PROB"]
    miss_len = np.where(rng.random((N, 4)) < P["MISS_2DAY_SHARE"], 2, 1) * miss
    eff_end = np.array(bounds)[None, :] - miss_len
    eff_end[:, 3] = np.maximum(eff_end[:, 3], bounds[2] + 1)
    for j in (1, 2):
        eff_end[:, j] = np.maximum(eff_end[:, j], eff_end[:, j - 1] + 1)
    eff_end = np.clip(eff_end, 1, T)
    eff_start = np.concatenate([np.zeros((N, 1), int), eff_end[:, :3]], axis=1)

    # --- window means by cumulative sums ------------------------------------------
    cs_c = np.concatenate([np.zeros((N, 1)), np.cumsum(mu_day, axis=1)], axis=1)
    cs_d = np.concatenate([np.zeros((N, 1)), np.cumsum(mu_day_d, axis=1)], axis=1)
    idx = np.arange(N)[:, None]
    mean_c = cs_c[idx, eff_end] - cs_c[idx, eff_start]
    mean_d_base = cs_d[idx, eff_end] - cs_d[idx, eff_start]
    ndays = (eff_end - eff_start).astype(float)

    # --- window reporting shock (shared by cases and deaths), regime ---------------
    wshock = np.exp(rng.normal(0.0, P["WIN_SHOCK_SD"], (N, 4)))
    mean_c = mean_c * wshock * regime[:, None]
    mean_d_base = mean_d_base * wshock * regime[:, None]

    # --- counting noise: NegBin with k = K_DAY * n_days ---------------------------
    kc = P["K_DAY_CASES"] * np.maximum(ndays, 1.0)
    new_c = _nbinom(rng, np.maximum(mean_c, 1e-6), kc)

    # --- deaths: track the realised case deviation --------------------------------
    dev = np.maximum(new_c, 0.5) / np.maximum(mean_c, 1e-6)
    wk = (eff_end / 7.0)
    df = P.get("RHO_EPS_DF")
    if df:
        eps = (rng.standard_t(df, (N, 4)) / math.sqrt(df / (df - 2.0))) * P["RHO_EPS_SD"]
    else:
        eps = rng.normal(0.0, P["RHO_EPS_SD"], (N, 4))
    rho_path = np.clip(rho0 + rho_slope[:, None] * wk + eps, P["RHO_MIN"], P["RHO_MAX"])
    mean_d = rho_path * mean_d_base * dev ** P["DEATH_CASE_NOISE_SHARE"]
    kd = P["K_DAY_DEATHS"] * np.maximum(ndays, 1.0)
    new_d = _nbinom(rng, np.maximum(mean_d, 1e-6), kd)

    # --- bulk reclassification hazard ---------------------------------------------
    pday = P["DUMP_HAZARD_PER_DAY"]
    pwin = 1.0 - (1.0 - pday) ** ndays
    hit = rng.random((N, 4)) < pwin
    size = np.exp(np.log(P["DUMP_MEDIAN_CASES"]) + rng.normal(0.0, P["DUMP_LOGSD"], (N, 4)))
    new_c = new_c + np.where(hit, np.round(size), 0.0)
    new_d = new_d + np.where(hit, np.round(size * P["DUMP_DEATH_SHARE"]), 0.0)

    new_c = np.maximum(new_c, 0.0)
    new_d = np.maximum(new_d, 0.0)
    return dict(new_c=new_c, new_d=new_d,
                cum_c=A_C + np.cumsum(new_c, axis=1),
                cum_d=A_D + np.cumsum(new_d, axis=1))


def _nbinom(rng, mean, k):
    """NegBin(mean, dispersion k) via gamma-Poisson mixture; var = mean + mean^2/k."""
    return rng.poisson(rng.gamma(k, mean / k)).astype(float)


# ----------------------------------------------------------------------------------
# the three series-only baselines, used by the backtest and quoted in the reasoning
# ----------------------------------------------------------------------------------
def baselines(rows, anchor_date, horizons):
    """B1 flat last-7-day total; B2 two-week growth continued; B3 8-week log-linear trend.
    All scaled to each window's own length (the +1 window can be 7, 8 or 9 days)."""
    cumc = cum_of(metric_points(rows, CASES))
    cumd = cum_of(metric_points(rows, DEATHS))
    wl = [(horizons[0] - anchor_date).days, 7, 7, 7]

    def tot(W0, W1):
        a = anchor_date - datetime.timedelta(days=W1)
        b = anchor_date - datetime.timedelta(days=W0)
        if a not in cumc or b not in cumc or a not in cumd or b not in cumd:
            return None
        return (cumc[b] - cumc[a], cumd[b] - cumd[a])

    l7, p7 = tot(0, 7), tot(7, 14)
    if l7 is None:
        return None
    out = {"B1": dict(cases=[l7[0] * wl[i] / 7.0 for i in range(4)],
                      deaths=[l7[1] * wl[i] / 7.0 for i in range(4)])}
    gc = (l7[0] / p7[0]) if (p7 and p7[0] > 0) else 1.0
    gd = (l7[1] / p7[1]) if (p7 and p7[1] > 0) else 1.0
    out["B2"] = dict(cases=[l7[0] * gc ** (sum(wl[:i+1]) / 7.0) * wl[i] / 7.0 for i in range(4)],
                     deaths=[l7[1] * gd ** (sum(wl[:i+1]) / 7.0) * wl[i] / 7.0 for i in range(4)])
    wks = []
    for b in range(8):
        v = tot(7 * b, 7 * (b + 1))
        if v is None:
            break
        wks.append(v)
    wks.reverse()
    if len(wks) >= 4:
        x = np.arange(len(wks), dtype=float)
        b3 = {}
        for mi, name in ((0, "cases"), (1, "deaths")):
            y = np.log(np.array([max(w[mi], 1.0) for w in wks]))
            bb, aa = np.polyfit(x, y, 1)
            lastfit = math.exp(aa + bb * (len(wks) - 1))
            b3[name] = [lastfit * math.exp(bb * (sum(wl[:i+1]) / 7.0)) * wl[i] / 7.0
                        for i in range(4)]
        out["B3"] = b3
    else:
        out["B3"] = out["B1"]
    return out
