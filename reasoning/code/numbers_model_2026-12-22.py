#!/usr/bin/env python3
"""Shared estimator + simulator for the DRC confirmed case/death numbers forecast.

Round 2026-12-22.  Imported identically by

  numbers_forecast_2026-12-22.py    (the shipped forecast)
  numbers_backtest_2026-12-22.py    (rolling-origin calibration + the baselines)
  numbers_widthcheck_2026-12-22.py  (counting noise, the TRIM LADDER, level sets)
  numbers_rhodrift_2026-12-22.py / numbers_rhocheck_2026-12-22.py
  numbers_confirm_2026-12-22.py / numbers_trace_2026-12-22.py / numbers_validate_2026-12-22.py

so the backtest scores exactly the procedure that ships.

Reads nothing but data/processed/DRC_numerical_data_daily.csv.
Every judgment call is a named entry in PARAMS with the evidence it rests on beside it.

THE FRAME IS A NINE-DAY BRIDGE.  The feed reaches 2026-12-18, a FRIDAY, four days
behind the 2026-12-22 forecast date -- the 2026-12-19 row carries recovered and
isolation fields but NEITHER confirmed metric, so by the task's own anchor rule the
anchor is 12-18.  `+1` therefore runs 2026-12-19 .. 2026-12-27 -- NINE days -- while
+2..+4 are plain Sunday weeks.  days_from_anchor 9/16/23/30.  Every backtest, sweep
and confirmation runs at REPORT_LAG = 4 on Tuesday origins, which reproduces that
frame (24 origins, Friday/Thursday anchors, 9- and 10-day bridges).  BECAUSE THE
FRAME CHANGED, THE SCORES HERE ARE NOT DIRECTLY COMPARABLE WITH ROUND 2026-12-15's,
which ran at REPORT_LAG = 3; backtest PART A3 prices the difference (case MAE 0.1933
at lag 3 against 0.2014 at lag 4 -- a longer bridge is simply harder).

CHRISTMAS IS INSIDE `+1` AND NEW YEAR INSIDE `+2`; `+3` IS THE CATCH-UP WEEK.
Last round the same two calendar dates sat in +2/+3.  The series begins 2026-05-14
and contains NO previous year-end, so no holiday effect is put into the LEVEL; only
extra reporting-schedule UNCERTAINTY is added, and only to those windows.

WHAT THE SERIES DID THIS WEEK.
  * CASES: a dip, not a turn.  The anchor-aligned weekly total is 408 against 490 and
    414 the two weeks before, and 465.8 +- 38.7 over the eleven plateau weeks since
    2026-10-09 (z = -1.49).  It sits 11.4 % below its own trailing four-week mean of
    460.5.  Trailing per-day rates 58.29 (7 d), 64.14 (14), 62.48 (21), 64.43 (28) --
    the 7-day window is the outlier, every other window is at 62-64.  No QP growth
    window from 17 to 84 days reaches |t| = 1.8, and the one that does (14 d,
    t = -2.00) is seven points of within-week shape.
  * DEATHS: LAST ROUND'S EXCURSION HAS REVERTED.  The weekly d/c ran
    0.6377 -> 0.5837 -> 0.5515; the anchor week is now z = +0.08 against its own
    eight-week baseline and the fortnight only z = +0.63, where a round ago the
    fortnight read z = +3.26.  rho falls 0.5837 -> 0.5670 with no parameter change.
    The LONG-RUN drift is still up (OLS on log weekly d/c: x1.0164/week over 14
    weeks, t +3.24), which is what RHO_BETA is for; the one-week surge is gone.

CHANGES FROM ROUND 2026-12-15 -- FOUR, ALL MEASURED.

  * GROWTH_PERSISTENCE_WEIGHT 0.54 -> 0.50.  THE SAME RULE AS EVERY PREVIOUS ROUND:
    the case-bias zero-crossing of the rolling-origin backtest in this round's frame
    (24 origins, REPORT_LAG = 4) -- bias -0.0481 at w = 0, -0.0194 at 0.30, -0.0051
    at 0.45, +0.0000 at 0.50, +0.0045 at 0.55, +0.0093 at 0.60, +0.0473 at w = 1.0.
    The crossing is at 0.500 (it was 0.536 in the lag-3 frame last round).
  * LEVEL_WINDOW_WEIGHTS {7:.50,14:.30,21:.20} -> {7:.40,14:.30,21:.20,28:.10}.
    Backtest PART D / widthcheck PART E: case MAE 0.2043 (7-only), 0.2014 (shipped),
    0.1998 (THIS SET), 0.1993 ({7:.35,...}), 0.1972 (equal-4), 0.2039 (14-only), and
    cumulative cov90 0.94/0.92 here against 0.94/0.90 at the old set.  MAE improves
    monotonically toward equal weighting, but recency is kept because diag block P
    says a dipped week is followed by ~1.07-1.09x THE DIP, not by reversion to the
    four-week mean.  LIVE THE WHOLE COLUMN IS WORTH 1.7 %: 420/wk at the old set,
    423 at this one, 427 at equal-4.  A 28-day window is added because it is a whole
    number of weeks back and therefore day-of-week complete whatever weekday the
    anchor falls on -- which matters now that the anchor is a Friday.
  * K_DAY_DEATHS 34.0 -> 37.0.  MEASURED, NOT CHOSEN (diag G): the daily death
    increment NegBin k now reads 25.1 (14 d), 30.8 (21), 37.3 (28), 37.6 (42), 47.9
    (56); 37 is the middle of the 28/42/56 cluster.  Worth 0.00-0.01 of any coverage
    reading (widthcheck PART A) -- reported because the rule is the rule.
  * EVERY WIDTH TERM TRIMMED BY 10 % -- THE ONE REAL CHANGE THIS ROUND.
    LEVEL_LOGSD .065->.059, GROWTH_SD .021->.019, RW_SD .0145->.0131, WIN_SHOCK_SD
    .122->.110, REGIME_SHIFT_SD .105->.095, RHO_EPS_SD .075->.068, RHO_SLOPE_SD
    .050->.045.  TWO INDEPENDENT INSTRUMENTS SAID THE BANDS WERE TOO WIDE:
      - the backtest in this frame: `new` cov50 0.66 (cases) / 0.59 (deaths) against
        a 0.50 target, cov90 0.96 / 0.93 against 0.90;
      - scoring the 20 ALREADY-ISSUED prior rounds against what the series has since
        reported (numbers_priorcheck_2026-12-22.json, 148 closed windows): cases
        cov50 0.70 / cov90 0.96, deaths cov50 0.66 / cov90 0.96.
    The trim ladder (widthcheck PART C) stops at x0.90 and not further BECAUSE THE
    BINDING CONSTRAINT IS CUMULATIVE cov90, not `new` cov50: x1.00 0.94/0.90,
    x0.95 0.93/0.90, x0.90 0.92/0.89, x0.85 0.91/0.87, x0.80 0.88/0.84, x0.70
    0.83/0.82.  x0.90 is the largest trim at which the deaths cumulative cov90 is
    still at its target.  THE PRICE IS STATED: `new` cov50 only falls 0.66 -> 0.59
    (cases) and 0.59 -> 0.57 (deaths), because most of that width lives in
    LEVEL_LOGSD and REGIME_SHIFT_SD, which are per-path multipliers common to all
    four windows and therefore hold up the cumulative bands as well.  Trimming them
    enough to centre `new` cov50 would take cumulative cov90 to 0.88/0.84.  That
    structural tension is not resolved here; it is priced and published.
    COUNTER-EVIDENCE, PUBLISHED NOT HIDDEN: on the 11 PLATEAU origins alone the
    model is far wider still (`new` cov50 0.87/0.87, cov90 1.00/1.00, cumulative
    cov90 1.00/1.00), which would argue for a much larger trim.  It is not taken,
    for two reasons: the all-origin record is the one that contains the regime
    changes a four-week forecast has to survive, and WHO said on 2026-12-07/08 that
    escalating conflict in eastern DRC is expected to drive resurgence in areas
    previously under control -- i.e. the calm stretch is exactly what is at risk.

HELD, AND WHY, IN ONE LINE EACH.
  * RHO_BETA +0.012.  Every direct measurement of the death-minus-case drift is
    still positive (rhodrift A2: x1.0196/wk over 6 weeks, x1.0253 over 8 (t +2.28),
    x1.0213 over 10 (t +2.14), x1.0169 over 12 (t +2.42), x1.0164 over 14 (t +3.24),
    x1.0083 over 18 (t +2.20); QP differential over the growth-window set
    +0.001509/day = x1.0106/wk).  The whole-model death-bias crossings are ~+0.021
    (all 24 origins) and ~+0.008 (the 14 plateau origins), so +0.012 sits between
    them and below the midpoint -- deliberately, because the short-run ratio surge
    has just reverted and only the long-run trend is left.
  * DEATH_LEVEL_WINDOW_WEIGHTS {7:.35,14:.30,21:.20,28:.15}.  The standing tension
    is much smaller this round: live rho spans only 0.5515 ({7:1.0}) to 0.5701
    (equal-4), 3.4 %, against 12.8 % a round ago.  The direct ratio-prediction
    measurement still prefers smoothing (rhocheck PART A: 1-week ratio MAE 0.0354 at
    {7:1.0} even at its own best shrinkage, 0.0325 at {7:.30,...}, 0.0324 at
    equal-4) and the whole-model backtest still prefers recency (PART A4: death MAE
    0.2506 at {7:1.0}, 0.2561 here); the direct measurement isolates the question
    and wins, as at every previous round.
  * GROWTH_WINDOW_WEIGHTS, DAMP, RHO_SHRINK_LONG 0.05, RHO_ADJ 1.000, RHO_MIN/MAX,
    DEATH_LAG_DAYS 0, DEATH_CASE_NOISE_SHARE, GROWTH_DF, REGIME_DF, MISS_*, DUMP_*,
    K_DAY_CASES 30.0 -- unchanged; the evidence beside each entry is this round's.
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
    # 10-day windows are excluded entirely -- this round the 7-day fit reads x1.035 per
    # week off seven points (t +0.13) while the 14-day reads x0.831 (t -1.995); that is
    # within-week shape, not a trend.
    # HELD.  Backtest PART E in this frame: this set gives case MAE 0.2014 and bias
    # +0.0036, against 0.1999/-0.0010 (with_70_84), 0.2023/-0.0013 (long_weighted),
    # 0.2038/+0.0082 (equal_5), 0.2040/+0.0051 (medium_only) and 0.2097/+0.0203
    # (short_weighted).  with_70_84 is marginally better on both readings for the
    # second round running -- 0.7 % of MAE, well inside the 24-origin noise -- and is
    # again NOT taken, so that the growth-window column is not re-chosen every week on
    # differences this size.  It is recorded here as the standing runner-up.
    GROWTH_WINDOW_WEIGHTS={14: 0.12, 21: 0.12, 28: 0.12, 35: 0.16,
                           42: 0.16, 49: 0.16, 56: 0.16},

    # Shrinkage of the fitted blend toward the naive persistence baseline (r = 0).
    # 0 = pure fitted trend, 1 = pure persistence.  [BT] -- set at the case-bias
    # zero-crossing of the rolling-origin backtest, re-measured this round in the
    # REPORT_LAG = 4 frame (24 origins, Friday anchor, 9-day bridge): bias -0.0481 at
    # w = 0, -0.0194 at 0.30, -0.0051 at 0.45, +0.0000 at 0.50, +0.0045 at 0.55,
    # +0.0093 at 0.60, +0.0188 at 0.70, +0.0473 at w = 1.0.  The crossing is at 0.500,
    # so 0.54 -> 0.50.  NOTE WHAT IS GIVEN UP: case MAE falls MONOTONICALLY in w
    # (0.2279 at w = 0 ... 0.1872 at w = 1), because on a plateau pure persistence is
    # the best POINT forecast -- the published rolling-origin evaluation of this
    # outbreak found the same.  The bias-centring rule is kept anyway, because a
    # centred median is what the quantile columns are built around and because the
    # whole-distribution score (confirm C3c, weighted interval score) is what this
    # forecast is judged on, not the median alone.  The PLATEAU-only origins would
    # want more persistence still (plateau case bias +0.034 at w = 0.50); the
    # whole-horizon all-origin crossing is taken, as at every previous round.
    GROWTH_PERSISTENCE_WEIGHT=0.50,

    # Weekly damping of the (drawn) growth rate, symmetric so a drawn rebound damps too.
    # Deceleration is applied to the RATE, never imposed on the LEVEL -- the published
    # rolling-origin evaluation of this outbreak found the saturating Gompertz curve the
    # worst-calibrated candidate at every horizon.  HELD.
    DAMP=0.85,

    # --- central level ------------------------------------------------------------
    # Trailing-window mean daily CASE rates, each re-centred from its own midpoint to
    # the anchor at r0, then averaged with these weights.  7/14/21/28 are whole
    # numbers of weeks back from the anchor, so each is day-of-week complete whatever
    # weekday the anchor falls on -- which matters this round, because the anchor is a
    # FRIDAY for the first time since 2026-11-20.
    # CHANGED {7:.50,14:.30,21:.20} -> {7:.40,14:.30,21:.20,28:.10}.  Live the ladder
    # has ONE outlier and three agreeing windows: 58.29 (7 d), 64.14 (14), 62.48 (21),
    # 64.43 (28), i.e. the anchor week is 11.4 % below its own trailing four-week mean
    # while every longer window is flat.  Candidate sets therefore span L0_raw 57.79
    # (7-only) to 60.99 (equal-4), but among the non-degenerate sets only 59.98 to
    # 60.99 -- 1.7 %, against 6.5 % two rounds ago.  Backtest PART D / widthcheck
    # PART E: case MAE 0.2043 (7-only), 0.2014 (old set), 0.1998 (THIS SET), 0.1993
    # ({7:.35,.30,.20,28:.15}), 0.1972 (equal-4), 0.2039 (14-only); cumulative cov90
    # 0.94/0.92 here against 0.94/0.90 at the old set.  MAE improves monotonically
    # toward equal weighting; the middle is taken rather than equal-4 because diag
    # block P measures what actually follows a dip: for dips >= 10 % below the
    # trailing four-week mean (n = 28) the next week runs at 1.067 (mean) / 1.093
    # (median) x THE DIP and 0.867 / 0.907 x the four-week mean -- a partial rebound,
    # not a reversion.  Live those two readings bracket 399-446 cases; this set says
    # 423.
    LEVEL_WINDOW_WEIGHTS={7: 0.40, 14: 0.30, 21: 0.20, 28: 0.10},

    # --- death level --------------------------------------------------------------
    # "direct": rho = (weighted trailing DEATH rate) / (weighted trailing CASE rate),
    # both over DEATH_LEVEL_WINDOW_WEIGHTS -- the re-centring factor cancels exactly.
    # "ratio" : rho = weighted trailing deaths/cases ratio over RATIO_WINDOW_WEIGHTS.
    DEATH_LEVEL_MODE="direct",
    RATIO_WINDOW_WEIGHTS={7: 0.20, 14: 0.30, 21: 0.30, 28: 0.20},

    # The death LEVEL is smoothed over its own window set, separate from the case
    # level.  HELD -- AND THIS ROUND IT IS NO LONGER THE DOMINANT JUDGMENT CALL IT WAS,
    # because the d/c excursion reverted.  Live it decides rho: {7:1.0} 0.5515,
    # {7:.4,14:.35,21:.25} 0.5679, THIS SET 0.5675, equal-4 0.5701, {14:1.0} 0.5690 --
    # a 3.4 % span worth ~4 deaths a week at +1, against a 12.8 % span and ~20 deaths
    # a round ago.  The two measurements still disagree in the same directions:
    #   - whole-model rolling origin (backtest PART A4) prefers recency: death MAE
    #     0.2506 at {7:1.0}, 0.2508 at {7:.70,14:.30}, 0.2537 at {7:.4,.35,.25},
    #     0.2561 here, 0.2589 at equal-4 -- a 3 % spread, with death bias essentially
    #     flat across the column (+0.0209 to +0.0267);
    #   - the DIRECT ratio-prediction measurement (rhocheck PART A) prefers smoothing:
    #     1-week ratio MAE 0.03543 at {7:1.0} even at its own best shrinkage (s = 0.5),
    #     against 0.03304 at {7:.4,.35,.25}, 0.03247 at {7:.30,.30,.25,.15} and
    #     0.03242 at equal-4; the 4-week figures rank the same way (0.03002 against
    #     0.02619-0.02667).  A 9 % spread.
    # The direct measurement isolates the question being decided and is the larger
    # effect, so it wins, as it has at every previous round.  Diag block O remains the
    # reason recency is not trusted outright: a ONE-week |z| >= 2.0 d/c excursion
    # persists only 0.48 (mean) / 0.58 (median) into the next week, while a FORTNIGHT
    # |z| >= 1.5 one persists 0.90 / 0.90.  Live BOTH readings are now quiet -- one
    # week z = +0.08, fortnight z = +0.63 -- which is itself why the column collapsed.
    DEATH_LEVEL_WINDOW_WEIGHTS={7: 0.35, 14: 0.30, 21: 0.20, 28: 0.15},

    # Shrink the short-weighted rho toward the ratio measured over a long trailing
    # window, which no single week can dominate:
    #   rho_raw = (1 - RHO_SHRINK_LONG) * rho_short + RHO_SHRINK_LONG * rho_long
    RHO_LONG_WINDOW=42,       # [BT] live rho_long = 1498/2688 = 0.55729.
    RHO_SHRINK_LONG=0.05,     # [BT] HELD.  Both measurements want it near zero: the
                              # whole-model death bias is monotone in it (+0.0227 at
                              # s = 0, +0.0282 at 0.15, +0.0339 at 0.30, +0.0628 at
                              # s = 1; backtest PART A5) and rhocheck's optimum is
                              # s = 0.0 for every smoothed set.  A token 0.05 is kept
                              # as a six-week stabiliser; live it moves rho 0.56749
                              # -> 0.56698, i.e. 0.09 %.

    RHO_ADJ=1.000,            # [BT] residual LEVEL correction on the death level.
                              # Still NOT used.  rhodrift PART D: RHO_ADJ 1.03 would
                              # zero the all-origin death bias (+0.0239 -> -0.0051),
                              # but on the 14 PLATEAU origins the bias is ALREADY
                              # -0.010 at the shipped set, so a level correction would
                              # over-shoot exactly where the live forecast sits.  The
                              # DRIFT parameter buys the same centring while keeping
                              # the correction proportional to horizon, which is what
                              # the evidence describes (a trend in d/c, not an offset).
    RHO_BETA=+0.012,          # relative drift of rho per week (fat-tailed, both
                              # signs).  HELD.  EVERY direct measurement of the
                              # death-minus-case growth differential is still positive
                              # (rhodrift A2, OLS on log weekly d/c):
                              #   x1.0196/wk over 6 weeks (t +1.00), x1.0253 over 8
                              #   (t +2.28), x1.0213 over 10 (t +2.14), x1.0169 over
                              #   12 (t +2.42), x1.0164 over 14 (t +3.24), x1.0083
                              #   over 18 (t +2.20);
                              #   QP death-minus-case differential, GROWTH_WINDOW
                              #   weighted: +0.001509/day = x1.0106/week -- it was
                              #   +0.003352/day one round ago, so the differential has
                              #   roughly HALVED, which is the reversion showing up;
                              #   the trailing d/c ladder no longer rises monotonically
                              #   to the short end: 0.5342 (70 d), 0.5573 (42), 0.5682
                              #   (28), 0.5907 (21), 0.5690 (14), 0.5515 (7).
                              # The whole-model all-origin death-bias crossing is now
                              # near +0.021 (+0.0239 at 0.012, +0.0136 at 0.016;
                              # rhodrift PART B) and the 14-origin PLATEAU crossing is
                              # near +0.008 (PART B2: +0.0006 at 0.008, -0.0104 at
                              # 0.012).  +0.012 sits between the two and BELOW their
                              # midpoint (+0.0145) -- deliberately, because the weekly
                              # d/c has now fallen twice running (0.6377 -> 0.5837 ->
                              # 0.5515) and only the long-run trend is left to carry.
                              # Worth ~3.3 % of the death level at +4, about 8 deaths
                              # in that week.
                              # CORROBORATION FROM OUTSIDE THE SERIES, USED ONLY TO
                              # KEEP THE SIGN POSITIVE, NEVER TO SIZE IT: the ECDC
                              # province cuts of 2026-11-26 and 2026-12-03 give
                              # Nord-Kivu 54 % of the week's new confirmed cases at
                              # d/c 0.648 against Ituri's 0.494, up from 49.5 % at
                              # 0.609 the week before -- a mix shift that raises the
                              # national ratio mechanically.
    RHO_SLOPE_SD=0.045,       # [BT] sd of that weekly relative drift -- the
                              # DEATH-SPECIFIC COMPOUNDING width, which acts on the
                              # death CUMULATIVE bands and nowhere else.
                              # 0.050 -> 0.045 (the x0.90 trim).  Deaths cumulative
                              # cov90 is 0.90 at the untrimmed set and 0.89 here,
                              # i.e. the trim spends exactly the slack that was
                              # there and no more.  Part of the width trim below.
    RHO_EPS_SD=0.068,         # [BT] per-window ratio noise.  MEASURED, THEN TRIMMED:
                              # the residual log-sd of the weekly d/c series about its
                              # own fitted trend is 0.0812 (6 wk), 0.0709 (8), 0.0897
                              # (10), 0.0827 (12), 0.0758 (14), 0.0823 (18) -- middle
                              # ~0.080, so the measurement alone would RAISE it.  The
                              # x0.90 width trim takes 0.075 -> 0.068 instead, because
                              # the coverage evidence (death `new` cov50 0.59, cov90
                              # 0.93) says the realised bands are wider than the
                              # outcomes need, and coverage is measured on outcomes
                              # while the residual sd is measured on a fitted trend
                              # that the forecast does not assume.  Widthcheck PART B
                              # prices the column: eps .075 -> .065 moves death `new`
                              # cov50 0.59 -> 0.58 and nothing else.
    RHO_EPS_DF=4.0,           # [BT] Student-t df for that per-window ratio noise.  The
                              # death PIT histogram's decile-10 bulge is occasional
                              # large UNDER-prediction, which a fat upper tail repairs
                              # without over-widening the middle.  HELD.
    RHO_MIN=0.25, RHO_MAX=0.95,   # GUARDS, NOT A FORECAST.  HELD at 0.95 even though
                              # rho has fallen to 0.5670, because the clip has to sit
                              # clear of the upper 90 % band at +4 after four weeks of
                              # +1.2 %/week drift plus t(5) slope noise, not merely
                              # clear of today's level.  The weekly reported d/c has
                              # printed 0.6377 inside the last month.  The realised
                              # clip fractions are reported by the trace; the clip
                              # binds on no backtest origin.
    DEATH_LAG_DAYS=0,         # [BT] diag L: corr(log 7-day cases, log 7-day deaths)
                              # peaks at lag 0 (0.917) and falls monotonically to
                              # 0.342 at lag 14.  In a sitrep ledger deaths and cases
                              # are posted together.  HELD.
    DEATH_CASE_NOISE_SHARE=0.85,   # how strongly deaths track the REALISED noisy case
                              # count within a window.  HELD.

    # --- WIDTH TERMS ---------------------------------------------------------------
    # EVERY ONE OF THE SEVEN WAS TRIMMED BY 10 % THIS ROUND.  The trim is a single
    # scalar, chosen by widthcheck PART C's ladder, and the ladder's stopping rule is
    # the DEATHS CUMULATIVE cov90 -- the reading that any width trim breaks first:
    #     trim   C new c50 / c90   D new c50 / c90   cum c90 (cases/deaths)
    #     x1.00    0.66 / 0.96       0.59 / 0.93        0.94 / 0.90
    #     x0.95    0.63 / 0.96       0.57 / 0.93        0.93 / 0.90
    #     x0.90    0.59 / 0.96       0.57 / 0.92        0.92 / 0.89   <-- SHIPPED
    #     x0.85    0.58 / 0.96       0.52 / 0.92        0.91 / 0.87
    #     x0.80    0.54 / 0.93       0.50 / 0.92        0.88 / 0.84
    #     x0.70    0.51 / 0.93       0.47 / 0.90        0.83 / 0.82
    # x0.90 is the largest trim that leaves deaths cumulative cov90 at target.  The
    # evidence that a trim was needed at all came from TWO independent instruments:
    # the backtest above, and numbers_priorcheck_2026-12-22.json, which scores the 20
    # ALREADY-ISSUED prior rounds against what the series has since reported -- 148
    # closed windows, cases cov50 0.70 / cov90 0.96, deaths cov50 0.66 / cov90 0.96.

    LEVEL_LOGSD=0.059,        # anchor-level uncertainty, shared across all four windows
                              # AND both metrics -- the same object as REGIME_SHIFT_SD;
                              # the quadrature total sqrt(.059^2+.095^2) = 0.1118 is
                              # what the cumulative bands see (it was 0.1235).
                              # 0.065 -> 0.059, part of the x0.90 trim.  THIS TERM AND
                              # REGIME_SHIFT_SD ARE WHERE THE OVER-WIDTH ACTUALLY
                              # LIVES: both are per-path multipliers common to all four
                              # windows, so they inflate `new` and `cumulative`
                              # together, which is why `new` cov50 cannot be centred
                              # without taking cumulative cov90 below target.
    GROWTH_SD=0.019,          # [BT] sd of the per-path growth rate, Student-t(5) tails.
                              # 0.021 -> 0.019, part of the x0.90 trim.  Backtest
                              # PART C in this frame: 0.020 -> 0.025 -> 0.030 moves
                              # case `new` cov50 0.64 -> 0.69 -> 0.72 and cumulative
                              # cov90 0.94/0.90 -> 0.97/0.96 -> 0.98/0.96, i.e. the
                              # surface is monotone and the sweep's own floor was
                              # already above target.
    GROWTH_DF=5.0,
    RW_SD=0.0131,             # random walk on log intensity, per day.  0.0145 ->
                              # 0.0131, part of the x0.90 trim.
    REGIME_SHIFT_SD=0.095,    # [BT] one persistent step per path, shared by all windows
                              # AND both metrics -- the ACROSS-HORIZON DEPENDENCE term.
                              # 0.105 -> 0.095, part of the x0.90 trim.  Widthcheck
                              # PART D: at the untrimmed scale, moving REGIME 0.095 ->
                              # 0.120 against WIN 0.122 -> 0.090 leaves cumulative
                              # cov90 at 0.94/0.90 and `new` cov50 at 0.64-0.66
                              # throughout -- the surface is flat in the SPLIT, which
                              # is why the trim had to be applied to the SCALE.
    REGIME_DF=None,           # Student-t df for the shared regime step (None = normal).
                              # Built and scored in rounds 2026-11-17 and 2026-12-01 at
                              # df 3/4/6 and sd 0.095-0.140; it changed all-origin
                              # cumulative cov90 by 0.00 every time.  Kept as a
                              # documented, tested-and-rejected option.

    WIN_SHOCK_SD=0.110,       # [BT] per-window reporting shock, shared by cases and
                              # deaths (they come out of the same sitrep), independent
                              # across windows.  0.122 -> 0.110, part of the x0.90
                              # trim.  THE `+1` BRIDGE IS NINE DAYS THIS ROUND, and the
                              # backtest RUNS IN that frame (REPORT_LAG = 4, Friday
                              # anchors, 9-day `+1`), which says `+1` is not the
                              # problem horizon: case `new` cov50 0.62 / cov90 0.96 at
                              # +1 against 0.70 / 0.96 at +2.  The bridge's two extra
                              # reporting days are handled where they belong -- in the
                              # window length, which the simulator carries exactly.
    K_DAY_CASES=30.0,         # MEASURED, NOT CHOSEN (diag G).  Daily-increment NegBin k
                              # over trailing windows: 29.4 (14 d), 42.3 (21), 51.0
                              # (28), 29.4 (42), 30.7 (56).  HELD at 30, the middle of
                              # the 14/42/56 cluster.  (The 21- and 28-day readings sit
                              # on the quiet fortnight before the anchor week; the
                              # cluster is the stable reading.)  Widthcheck PART A:
                              # 30 -> 42 moves case `new` cov50 0.66 -> 0.64 and
                              # nothing else, so this term is not where width lives.
    K_DAY_DEATHS=37.0,        # ALSO MEASURED (diag G): 25.1 (14 d), 30.8 (21), 37.3
                              # (28), 37.6 (42), 47.9 (56).  34 -> 37, the middle of
                              # the 28/42/56 cluster, exactly the same rule as for
                              # cases.  Worth 0.00-0.01 of any coverage reading.

    # --- reporting artefacts ------------------------------------------------------
    # Probability that a horizon DATE carries no sitrep, so the reported cumulative on
    # that date is the previous day's figure and the missed days are picked up by the
    # next window.  All four horizon dates are Sundays.
    MISS_PROB=0.05,           # HELD.  11 whole-row gaps in 211 days; TWO in the last
                              # 90 (2026-11-02 and 2026-12-19), and 2026-12-19 is the
                              # live one -- it carries recovered and isolation but
                              # NEITHER confirmed metric, which is why the anchor is
                              # 12-18 and the bridge is nine days.  All 13 Sundays in
                              # the last 90 days carry both metrics (diag I), so 0.05
                              # on a Sunday horizon date remains the right order.
    MISS_2DAY_SHARE=0.25,

    # --- the year-end reporting window --------------------------------------------
    # NOT CALIBRATED BY ANYTHING, AND SAID SO PLAINLY.  This round the `+1` window is
    # 2026-12-19 .. 2026-12-27 and the `+2` window 2026-12-28 .. 2027-01-03, so
    # CHRISTMAS FALLS INSIDE `+1` AND NEW YEAR INSIDE `+2`; `+3` (01-04 .. 01-10) is
    # the first post-holiday catch-up week.  (Last round the same two calendar dates
    # sat one horizon later, in +2 and +3.)  THE SERIES BEGINS 2026-05-14 AND
    # THEREFORE CONTAINS NO PREVIOUS YEAR-END: there is no in-repo evidence with which
    # to size a holiday effect, and none is invented.  Consequently:
    #   - NO holiday effect is put into the LEVEL.  The medians are not moved down for
    #     Christmas or New Year, because nothing measurable says they should be.
    #   - A modest extra REPORTING-SCHEDULE uncertainty IS put into those windows:
    #     the chance that the horizon-date sitrep is missing is doubled on +1 and +2,
    #     and the per-window reporting shock is widened in quadrature on +1, +2 and
    #     +3.  Both are pure uncertainty; the missed-report mechanism conserves counts
    #     (whatever one window loses, the next gains), so it moves the `+1` median by
    #     a handful of cases and leaves the later medians essentially unchanged.
    # These two parameters are inert at every backtest origin (every horizon date in
    # the backtest is before 2026-12-24), so NO SCORE IN ANY SWEEP IS AFFECTED BY
    # THEM.  They are a declared judgment call, sized small deliberately.
    HOLIDAY_FROM="2026-12-24",
    HOLIDAY_TO="2027-01-04",
    HOLIDAY_SHOCK_TO="2027-01-10",   # the window-shock extra runs one week LONGER
                                     # than the missed-sitrep doubling, so that the
                                     # post-holiday CATCH-UP week (+3, 01-04..01-10)
                                     # carries it too.  A catch-up week is as
                                     # irregular as the weeks it catches up for.
    HOLIDAY_MISS_PROB=0.10,          # vs MISS_PROB 0.05 on an ordinary Sunday.
                                     # Applies to +1 (12-27) and +2 (01-03) only.
    HOLIDAY_WIN_SHOCK_EXTRA=0.045,   # added in quadrature to WIN_SHOCK_SD on the
                                     # shock window: sqrt(.110^2+.045^2) = 0.1189,
                                     # i.e. +8.1 % of band width at +1, +2 and +3.
                                     # HELD at 0.045 even though WIN_SHOCK_SD itself
                                     # was trimmed 10 %, so the holiday term is now a
                                     # LARGER share of the live `+1` band than it was
                                     # of last round's `+2` band.  That is deliberate:
                                     # the uncertainty this term represents did not
                                     # shrink because the backtest said ordinary weeks
                                     # are quiet, and WHO reported on 2026-12-07/08
                                     # that conflict has closed health facilities and
                                     # blocked supply movement in Ituri -- a
                                     # reporting-schedule risk on top of the calendar
                                     # one.  UNCERTAINTY ONLY; the medians are not
                                     # moved.

    # Bulk reclassification hazard: one event in the 211-day record (2026-07-22: +369
    # cases / +236 deaths against a trailing median of 63/day, x5.9), discounted
    # because 149 dump-free days have now followed.  Median size and the within-step
    # death share come from the 2026-07-22 step itself (236/369 = 0.640).  HELD -- and
    # ECDC's standing note that DRC figures are "under continuous review and
    # harmonisation" is the live reason to keep it rather than retire it.
    DUMP_HAZARD_PER_DAY=0.0040,
    DUMP_MEDIAN_CASES=250.0,
    DUMP_LOGSD=0.55,
    DUMP_DEATH_SHARE=0.60,

    # --- simulation ---------------------------------------------------------------
    N_PATHS=200_000,
    SEED=20261222,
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
def _mask(horizons, a, b):
    if not a or not b:
        return np.zeros(len(horizons))
    a = datetime.date.fromisoformat(a) if isinstance(a, str) else a
    b = datetime.date.fromisoformat(b) if isinstance(b, str) else b
    return np.array([1.0 if a <= h <= b else 0.0 for h in horizons])


def holiday_mask(horizons, P):
    """1.0 for each horizon whose DATE falls in the declared year-end MISS window."""
    return _mask(horizons, P.get("HOLIDAY_FROM"), P.get("HOLIDAY_TO"))


def holiday_shock_mask(horizons, P):
    """1.0 for each horizon inside the (longer) year-end WINDOW-SHOCK window.

    Defaults to the miss window when HOLIDAY_SHOCK_TO is absent.  Both masks are
    inert at every backtest origin in this round (all horizon dates before
    2026-12-24), so no score in any sweep is affected by the holiday parameters.
    """
    return _mask(horizons, P.get("HOLIDAY_FROM"),
                 P.get("HOLIDAY_SHOCK_TO") or P.get("HOLIDAY_TO"))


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
    # Year-end windows carry a doubled chance of a missing horizon-date sitrep.  The
    # mechanism CONSERVES counts: whatever one window loses, the next one gains.
    hol = holiday_mask(horizons, P)
    hol_shock = holiday_shock_mask(horizons, P)
    miss_p = np.where(hol > 0, P.get("HOLIDAY_MISS_PROB", P["MISS_PROB"]), P["MISS_PROB"])
    miss = rng.random((N, 4)) < miss_p[None, :]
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
    win_sd = np.sqrt(P["WIN_SHOCK_SD"] ** 2 +
                     (hol_shock * float(P.get("HOLIDAY_WIN_SHOCK_EXTRA", 0.0))) ** 2)
    wshock = np.exp(rng.normal(0.0, 1.0, (N, 4)) * win_sd[None, :])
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
    rho_raw_path = rho0 + rho_slope[:, None] * wk + eps
    rho_path = np.clip(rho_raw_path, P["RHO_MIN"], P["RHO_MAX"])
    clip_hi = (rho_raw_path > P["RHO_MAX"]).mean(axis=0)
    clip_lo = (rho_raw_path < P["RHO_MIN"]).mean(axis=0)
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
                cum_d=A_D + np.cumsum(new_d, axis=1),
                rho_clip_hi=clip_hi, rho_clip_lo=clip_lo,
                rho_q=np.percentile(rho_raw_path, [5, 50, 95], axis=0))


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
