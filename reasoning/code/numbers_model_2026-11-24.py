#!/usr/bin/env python3
"""Shared estimator + simulator for the DRC confirmed case/death numbers forecast.

Round 2026-11-24.  Imported identically by

  numbers_forecast_2026-11-24.py    (the shipped forecast)
  numbers_backtest_2026-11-24.py    (rolling-origin calibration + the baselines)
  numbers_rhodrift_2026-11-24.py / numbers_rhocheck_2026-11-24.py
  numbers_confirm_2026-11-24.py / numbers_trace_2026-11-24.py / numbers_validate_2026-11-24.py

so the backtest scores exactly the procedure that ships.

Reads nothing but data/processed/DRC_numerical_data_daily.csv.
Every judgment call is a named entry in PARAMS with the evidence it rests on beside it.

THE FRAME MOVED.  The feed now reaches 2026-11-20, a FRIDAY, four days behind the
2026-11-24 forecast date, so the `+1` bridge is NINE days (2026-11-21 .. 2026-11-29)
where it was eight last round.  Every backtest, sweep and confirmation in this round
runs at REPORT_LAG = 4 on Tuesday origins, which reproduces that frame exactly
(21 origins, anchor weekdays Fri/Thu, bridge 9-10 days).  Scores are therefore NOT
directly comparable with the REPORT_LAG = 3 numbers quoted in round 2026-11-17.

WHAT CHANGED FROM ROUND 2026-11-17

  * RHO_BETA -0.002 -> +0.004.  THE SIGN WAS WRONG AND NO MEASUREMENT SUPPORTED IT.
    RHO_BETA is the relative weekly drift of the death:case ratio.  It has been
    negative since it was introduced, while every direct measurement of the
    death-minus-case growth differential is POSITIVE
    (numbers_rhodrift_2026-11-24.json):
      - A1, interval-censored QP fits of the two metrics over the SAME trailing
        windows, weighted by GROWTH_WINDOW_WEIGHTS: +0.00329/day = x1.0233/week;
      - A2, OLS on log weekly d/c: x1.0142/week over 10 weeks (t +1.76), x1.0100
        over 12 (t +1.70), x1.0138 over 8 (t +1.06), x1.0027 over 14, x0.9987 over 18;
      - A3, death weekly factor / case weekly factor from the weekly-total
        regressions: x1.0250 (6 wk), x1.0138 (8), x1.0142 (10), x1.0100 (12).
    So the ratio has been drifting UP at roughly 1%/week, at t ~ 1.7 -- suggestive,
    not significant.  The shipped value is +0.004, DELIBERATELY WELL BELOW the
    smallest direct measurement, because the plateau-origin backtest says a larger
    value over-corrects: plateau death bias runs +0.0006 at -0.002, -0.0151 at the
    shipped +0.004, -0.0252 at +0.008 and -0.0458 at +0.016 (PART B2).  All-origin
    death bias over the same sweep: +0.0503, +0.0342, +0.0236, +0.0028.  See the next
    bullet for why the all-origin and plateau readings disagree.
  * MOST OF THE ALL-ORIGIN DEATH BIAS IS A REGIME-TURN ARTEFACT, NOT A DRIFT, WHICH
    IS WHY RHO_BETA IS SET SO FAR BELOW THE MEASURED DIFFERENTIAL.  Round 2026-11-17's
    parameter set scores an all-origin death bias of +0.0577 at REPORT_LAG = 4 against
    a case bias of +0.0070.  PART C splits that by origin block (holding the rest of
    the shipped set, RHO_BETA = -0.002): jun30-aug17 death +0.2338 / case +0.1065;
    aug18-sep28 death -0.2232 / case -0.1787; sep29-nov17 death +0.1153 / case
    +0.0647.  THE SIGN FLIPS WITH THE REGIME, and in every block the death bias is
    ~1.8-2.2x the case bias -- the signature of deaths AMPLIFYING case error through
    rho, not of a separate death trend.  On the plateau origins alone -- the live
    regime -- the previous set already scored death bias -0.0024 against case bias
    -0.0296, both inside ~1 standard error of zero (n = 44, SE ~ 0.029).  A RHO_ADJ
    LEVEL correction was built and scored (PART D) and is NOT used: RHO_ADJ = 1.03
    would buy 0.029 of all-origin death bias while pushing the live regime ~3% high,
    and a level shift cannot be right for a gap that grows with horizon.
  * GROWTH_PERSISTENCE_WEIGHT 0.55 -> 0.50.  This is again the case-bias zero
    crossing of the rolling-origin backtest, re-measured at the new REPORT_LAG = 4:
    bias -0.0594 at w = 0, -0.0046 at w = 0.45, +0.0015 at w = 0.50, +0.0074 at 0.55,
    +0.0137 at 0.60, +0.0619 at w = 1.0.  It also moves a little toward what the live regime wants:
    plateau case bias is -0.0296 at w = 0.55, i.e. a ~3% over-prediction, and the
    SHIPPED-forecast record agrees (numbers_priorcheck_2026-11-24.json: case bias
    -0.0243 over the 14 windows closed by the last five rounds).  MAE rises from
    0.2316 (w = 0.55) to 0.2336 (w = 0.50), the usual centring-for-spread trade this
    task has taken at every round.  Live effect: r0 -0.0014619 -> -0.0016243/day, i.e. the
    +4 week falls ~0.5%.
  * DEATH_LEVEL_WINDOW_WEIGHTS {7:.45,14:.35,21:.20} -> {7:.35,14:.30,21:.20,28:.15}
    and RHO_SHRINK_LONG 0.15 -> 0.05.  Last round the two measurements of this
    choice pointed in OPPOSITE directions and the set was a forced midpoint.  This
    round THEY AGREE: the direct ratio-prediction measurement
    (numbers_rhocheck_2026-11-24.json A) puts 1-week ratio MAE at 0.03464 for
    {7:1.0} against 0.03073-0.03082 for the smoothed four-window sets, with the
    optimum shrinkage at s = 0.0-0.1; and the whole-model backtest now also prefers
    low shrinkage (death bias/MAE +0.0323/0.2913 at s = 0, +0.0342/0.2930 at the
    shipped s = 0.05, +0.0382/0.2972 at s = 0.15, +0.0746/0.3340 at s = 1; PART A5),
    having preferred it last round too.  The set choice is worth very
    little live in any case -- the trailing d/c reads 0.5448 (7 d), 0.5351 (14 d),
    0.5319 (21 d), 0.5154 (28 d), so the whole candidate column spans rho
    0.5154-0.5448 and the shipped value lands at 0.5336.
  * K_DAY_CASES 30 -> 24.  Measured, not chosen: the daily-increment negative-
    binomial k over trailing windows is now 14.6 (14 d), 20.6 (21 d), 21.6 (28 d),
    25.1 (42 d), 26.4 (56 d), against 30-70 a round ago (diag G).  The last fortnight
    genuinely is more ragged day to day (109 cases on 11-17 against 39 on 11-20).
    30 is no longer defensible as "the conservative end"; 24 sits between the 28-day
    and 56-day readings and above the noisiest short one.  K_DAY_DEATHS stays 50:
    the measured death k is 39.4 / 44.9 / 71.5 / 58.9 / 55.8 and brackets it.
  * WIDTHS: A SMALL NET TRIM OF THE MIDDLE, OFFSET BY THE MEASURED DISPERSION.
    At REPORT_LAG = 4 round 2026-11-17's widths give `new` cov50 0.57 (cases) / 0.55
    (deaths) against a 0.50 target and cov90 0.95 / 0.92 against 0.90 (n = 84,
    SE ~ 0.055 on cov50, ~0.033 on cov90), so the middle is wide by ~1.3 and ~0.9
    SE.  The plateau origins are wider still (cov50 0.71/0.71, cov90 1.00/1.00) and
    the shipped-forecast record wider again (cov50 1.00 on 14 recent case windows).
    Against that, K_DAY_CASES 30 -> 24 WIDENS the per-window counting noise.  Net:
        GROWTH_SD     0.022 -> 0.021     (compounding term; acts at +2..+4)
        WIN_SHOCK_SD  0.135 -> 0.132     (per-window term; acts at +1 too)
    and REGIME_SHIFT_SD 0.085 -> 0.095 to RAISE the across-horizon dependence, which
    is the term the CUMULATIVE bands see and which is UNDER target on deaths
    (deaths_cum cov90 0.88 overall and 0.90/0.89/0.83/0.88 by horizon, against
    cases_cum 0.95).  The quadrature total of the shared pair goes 0.107 -> 0.115,
    i.e. the dependence is deliberately STRENGTHENED while the per-window middle
    narrows -- opposite moves, and confirm C2 shows the second is free (all-origin
    case `new` cov50 0.58 and MAE 0.2336 either way).
    Calibrating to the plateau origins would mean roughly halving the widths and is
    again refused (see the CDC CFA scenario note in the reasoning file).
  * EVERYTHING ELSE HELD.  LEVEL_WINDOW_WEIGHTS stays {7:.50,14:.30,21:.20}: every
    candidate set lands within 2.3% of every other at this anchor (L0_raw 63.14 at
    {14:1.0} to 64.60 at equal-4, this set 63.64), and across the whole column the
    backtest's case BIAS -- the statistic this task centres on -- moves only +0.0015
    to +0.0034 (MAE 0.2300-0.2363; PART D).
    GROWTH_WINDOW_WEIGHTS, DAMP, RW_SD, RHO_SLOPE_SD, RHO_EPS_SD/DF, MISS_PROB and
    the bulk-reclassification hazard are unchanged; REGIME_DF stays off.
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
    # zero-crossing of the rolling-origin backtest, re-measured this round at the new
    # REPORT_LAG = 4: bias -0.0594 at w = 0, -0.0046 at 0.45, +0.0015 at 0.50,
    # +0.0074 at 0.55, +0.0137 at 0.60, +0.0619 at w = 1.0.  Lowered 0.55 -> 0.50:
    # the crossing moved, and the live regime wants a touch more decline anyway
    # (plateau-origin case bias -0.0296 at w = 0.55; the shipped-forecast record
    # -0.0243 over the 14 windows closed by the last five rounds).  MAE rises
    # 0.2316 -> 0.2336, the usual centring-for-spread trade.
    GROWTH_PERSISTENCE_WEIGHT=0.50,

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
    # the 7-day window is not always the best single window -- two rounds ago it was the
    # HIGHEST of the four -- which is why some smoothing is kept rather than going
    # 7-only.  UNCHANGED THIS ROUND, AND IT CARRIES ALMOST NOTHING: every candidate set
    # lands within 2.3% of every other at this anchor (L0_raw 63.14 at {14:1.0} to 64.60
    # at equal-4, with the shipped set at 63.64) and the rolling-origin backtest
    # separates the whole column by 2.7% of MAE end to end (0.2300 at equal-4 to
    # 0.2363 at {14:1.0}, this set 0.2336), while the case BIAS -- the statistic this
    # task centres on -- moves only +0.0015 to +0.0034 across it (PART D).
    LEVEL_WINDOW_WEIGHTS={7: 0.50, 14: 0.30, 21: 0.20},

    # --- death level --------------------------------------------------------------
    # "direct": rho = (weighted trailing DEATH rate) / (weighted trailing CASE rate),
    # both over DEATH_LEVEL_WINDOW_WEIGHTS -- the re-centring factor cancels.
    # "ratio" : rho = weighted trailing deaths/cases ratio over RATIO_WINDOW_WEIGHTS.
    DEATH_LEVEL_MODE="direct",
    RATIO_WINDOW_WEIGHTS={7: 0.20, 14: 0.30, 21: 0.30, 28: 0.20},

    # The death LEVEL is smoothed over its own window set, separate from the case level.
    # LAST ROUND THE TWO MEASUREMENTS OF THIS CHOICE DISAGREED AND THE SET WAS A FORCED
    # MIDPOINT.  THIS ROUND THEY AGREE, so the set moves to the smoothed four-window
    # blend both of them like:
    #   - direct ratio prediction (numbers_rhocheck_2026-11-24.py A): 1-week ratio MAE
    #     0.03464 at {7:1.0}, 0.03320 at {7:.70,14:.30}, 0.03150 at {7:.4,14:.35,21:.25},
    #     0.03082 at {7:.30,14:.30,21:.25,28:.15}, 0.03073 at equal-4, 0.03067 at
    #     {14:1.0}; the 4-week figures rank the same way (0.02861 -> 0.02513);
    #   - whole-model rolling origin (numbers_backtest_2026-11-24.py A4): death MAE
    #     0.2871 at {7:1.0}, 0.2873 at {7:.70,14:.30}, 0.2903 at {7:.4,14:.35,21:.25},
    #     0.2930 here, 0.2964 at equal-4 -- a 3.2% spread across the WHOLE column,
    #     against a 13% spread in the direct measurement.  The direct measurement is
    #     the one that isolates the question being decided, and it is the larger
    #     effect, so it wins where they differ by this little.
    # Live, the trailing d/c reads 0.5448 (7 d), 0.5351 (14 d), 0.5319 (21 d), 0.5154
    # (28 d), so the whole candidate column spans rho 0.5154-0.5448 (5.7%) and this set
    # lands at rho_short 0.5347.  [BT]
    DEATH_LEVEL_WINDOW_WEIGHTS={7: 0.35, 14: 0.30, 21: 0.20, 28: 0.15},

    # Shrink the short-weighted rho toward the ratio measured over a long trailing
    # window, which no single week can dominate:
    #   rho_raw = (1 - RHO_SHRINK_LONG) * rho_short + RHO_SHRINK_LONG * rho_long
    # RHO_SHRINK_LONG = 0 carries the recent ratio in full; 1 discards it entirely.
    RHO_LONG_WINDOW=42,       # [BT] 28/35/42/49/56 all give rho_long 0.499-0.514 at this
                              # anchor and death MAE within ~0.01 of each other.
    RHO_SHRINK_LONG=0.05,     # [BT] -- lowered 0.15 -> 0.05.  The parameter exists to
                              # damp a d/c EXCURSION by pulling rho toward a long-window
                              # ratio no single week can dominate.  This round BOTH
                              # measurements want it near zero, and for once they agree:
                              # the whole-model backtest is monotone against shrinkage
                              # (death bias +0.0323 / MAE 0.2913 at s = 0, +0.0342 /
                              # 0.2930 at the shipped 0.05, +0.0382 / 0.2972 at s =
                              # 0.15, +0.0746 / 0.3340 at s = 1; PART A5),
                              # and the direct ratio measurement's optimum is s = 0.0-0.1
                              # for every smoothed set (rhocheck A).  It is also what the
                              # EXCURSION SHAPE asks for: diag block O finds a ONE-week
                              # |z| >= 1 d/c excursion persists only 0.34/0.44 into the
                              # next week but a FORTNIGHT one persists 0.713/0.728, and
                              # the live reading is now a fortnight excursion (anchor week
                              # z = +1.01, fortnight z = +0.93) where last round it was a
                              # one-week spike with almost no fortnight (z = +0.39).  A
                              # token 0.05 is kept rather than 0 purely as a four-week
                              # stabiliser; it moves rho by 0.2%.

    RHO_ADJ=1.000,            # [BT] residual bias correction on the death level
    RHO_BETA=+0.004,          # relative drift of rho per week (fat-tailed, both signs).
                              # -0.002 -> +0.004 THIS ROUND: the old value's SIGN was
                              # contradicted by every direct measurement of the
                              # death-minus-case growth differential
                              # (numbers_rhodrift_2026-11-24.json): QP fits of the two
                              # metrics over the same windows give +0.00329/day =
                              # x1.0233/week weighted; OLS on log weekly d/c gives
                              # x1.0142/week over 10 weeks (t +1.76) and x1.0100 over 12
                              # (t +1.70); the weekly-total regressions give x1.010-1.025.
                              # +0.004 is set WELL BELOW all of them because the
                              # plateau-origin backtest says more over-corrects (plateau
                              # death bias -0.0024 at -0.002, -0.0187 at +0.004, -0.0297
                              # at +0.008; PART B2) -- the live regime's death side is
                              # already centred, because the case side is simultaneously
                              # ~3% high and the two errors currently cancel in the ratio.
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
                              # REGIME_SHIFT_SD; the quadrature total of the two is what
                              # the cumulative bands see: 0.115, was 0.107 -- deliberately
                              # STRENGTHENED while the per-window middle narrows.)
    GROWTH_SD=0.021,          # [BT] sd of the per-path growth rate, Student-t(5) tails.
                              # 0.022 -> 0.021.  At REPORT_LAG = 4 the inherited widths
                              # give `new` cov50 0.58 (cases) / 0.55 (deaths) against a
                              # 0.50 target, with the excess again at +2..+4 (case cov50
                              # 0.55/0.63/0.61/0.53) where the COMPOUNDING growth spread
                              # acts and the per-window shock does not.  Only a 1-point
                              # trim is taken: n = 84 gives SE ~ 0.055 on cov50, so 0.58
                              # is 1.5 SE from target, and K_DAY_CASES 30 -> 24 widens
                              # the per-window counting noise in the opposite direction.
    GROWTH_DF=5.0,
    RW_SD=0.0145,             # random walk on log intensity, per day
    REGIME_SHIFT_SD=0.095,    # [BT] one persistent step per path, shared by all windows
                              # AND both metrics.  0.085 -> 0.095.  It is the
                              # ACROSS-HORIZON DEPENDENCE term, so it widens CUMULATIVE
                              # without touching the per-window `new` bands -- and the
                              # cumulative bands are the ones still short of target:
                              # deaths_cum cov90 0.88 overall, 0.90/0.89/0.83/0.88 by
                              # horizon (cases_cum 0.95).  Raising it while GROWTH_SD and
                              # WIN_SHOCK_SD come down keeps the dependence from falling
                              # with the per-window middle.  Backtest PART F (at fixed
                              # quadrature) and confirm C2 both say it buys cumulative
                              # coverage almost free: cum c90 0.93/0.86 at 0.088 against
                              # 0.95/0.88 at 0.095 and at 0.105, with case `new` cov50
                              # 0.58 and MAE 0.2339/0.2336 either way.  0.095 is taken;
                              # 0.105 adds nothing further.  Quadrature total with
                              # LEVEL_LOGSD: sqrt(.065^2+.095^2) = 0.115, was 0.107.
    REGIME_DF=None,           # Student-t df for the shared regime step (None = normal).
                              # Built and scored in round 2026-11-17 at df = 4 and sd
                              # 0.085/0.095/0.105; it changed all-origin cumulative cov90
                              # by 0.00 and slightly re-widened the case middle, so it is
                              # NOT used.  Kept as a documented, tested-and-rejected
                              # option; re-tested in numbers_confirm_2026-11-24.py C2.

    WIN_SHOCK_SD=0.132,       # [BT] per-window reporting shock, shared by cases & deaths
                              # (they come out of the same sitrep), independent across
                              # windows.  0.135 -> 0.132, the small end of the same trim
                              # as GROWTH_SD.  This round's +1 is a ragged NINE-day
                              # bridge (2026-11-21 .. 2026-11-29), the longest this task
                              # has had, which is why it is trimmed less than GROWTH_SD.
    K_DAY_CASES=24.0,         # MEASURED, NOT CHOSEN (diag G).  The daily-increment
                              # negative-binomial k over trailing windows is now 14.6
                              # (14 d), 20.6 (21 d), 21.6 (28 d), 25.1 (42 d), 26.4
                              # (56 d) -- against 30-70 one round ago.  The last
                              # fortnight really is more ragged day to day (109 cases
                              # posted 11-17 against 39 on 11-20).  30 -> 24, between
                              # the 28-day and 56-day readings and above the noisiest
                              # short one.
    K_DAY_DEATHS=50.0,        # [BT] mid-range of the measured death k, which still
                              # brackets it: 39.4 / 44.9 / 71.5 / 58.9 / 55.8.

    # --- reporting artefacts ------------------------------------------------------
    # Probability that a horizon DATE carries no sitrep, so the reported cumulative on
    # that date is the previous day's figure and the missed days are picked up by the
    # next window.  All four horizon dates are Sundays.
    MISS_PROB=0.05,           # Unchanged.  11 whole-row gaps in 190 days, only ONE
                              # since 2026-09-01 (2026-11-02), no metric-level blanks
                              # left in the file, and all 13 Sundays in the last 90 days
                              # carry both metrics (diag I).  The rate is held rather
                              # than cut because the 2026-10-30 death blank of a fortnight
                              # ago shows metric-level blanks do occur and get back-filled.
    MISS_2DAY_SHARE=0.25,

    # Bulk reclassification hazard: one event in the 190-day record (2026-07-22: +369
    # cases / +236 deaths against a trailing median of 63/day), discounted because
    # 121 dump-free days have now followed and the suspected-case pipeline has shrunk.
    # Median size and the within-step death share come from the 2026-07-22 step itself
    # (236/369 = 0.640).
    DUMP_HAZARD_PER_DAY=0.0040,
    DUMP_MEDIAN_CASES=250.0,
    DUMP_LOGSD=0.55,
    DUMP_DEATH_SHARE=0.60,

    # --- simulation ---------------------------------------------------------------
    N_PATHS=200_000,
    SEED=20261124,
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
