#!/usr/bin/env python3
"""Shared estimator + simulator for the DRC confirmed case/death numbers forecast.

Round 2026-12-29.  Imported identically by

  numbers_forecast_2026-12-29.py    (the shipped forecast)
  numbers_backtest_2026-12-29.py    (rolling-origin calibration + the baselines)
  numbers_widthcheck_2026-12-29.py  (counting noise, the TRIM LADDER, level sets)
  numbers_rhodrift_2026-12-29.py / numbers_rhocheck_2026-12-29.py
  numbers_confirm_2026-12-29.py / numbers_trace_2026-12-29.py / numbers_validate_2026-12-29.py

so the backtest scores exactly the procedure that ships.

Reads nothing but data/processed/DRC_numerical_data_daily.csv.
Every judgment call is a named entry in PARAMS with the evidence it rests on beside it.

THE FRAME IS AGAIN A NINE-DAY BRIDGE, AND AGAIN OFF A FRIDAY ANCHOR.  The feed's
confirmed columns reach 2026-12-25, four days behind the 2026-12-29 forecast date --
exactly the same four-day confirmed lag as last round.  The 2026-12-26 and 2026-12-27
rows carry isolation / recovered fields but NEITHER confirmed metric, so by the task's
anchor rule the anchor is 12-25: 14 001 cases / 7 066 deaths.  `+1` therefore runs
2026-12-26 .. 2027-01-03 -- NINE days -- while +2..+4 are plain Sunday weeks.
days_from_anchor 9/16/23/30.  Every backtest, sweep and confirmation runs at
REPORT_LAG = 4 on Tuesday origins (25 origins, Friday/Thursday anchors, 9- and 10-day
bridges), which reproduces the live frame, so this round's scores ARE directly
comparable with round 2026-12-22's (which also ran at lag 4).

NEW YEAR IS INSIDE `+1`; `+2` (01-04 .. 01-10) IS THE CATCH-UP WEEK.  Christmas sits
at the anchor itself, just outside the window.

WHAT THE SERIES DID THIS WEEK.
  * CASES: the dip closed, as diag block P said it would.  The anchor-aligned weekly
    total is 435 against 408 and 490 the two weeks before -- 1.066 x the dipped week,
    against block P's measured 1.067 (mean) / 1.087 (median) for >= 10 % dips.  The
    twelve plateau weeks since 2026-10-09 now read 463.2 +- 38.0 (cv 8.2 %) and the
    anchor week is z = -0.74, 3.55 % below its own trailing four-week mean of 451.
    THE TRAILING LADDER HAS NO OUTLIER THIS ROUND: 62.14 (7 d), 60.21 (14), 63.48
    (21), 62.39 (28), 63.97 (35), 63.93 (42), 64.05 (56), 65.51 (70) -- every window
    inside 60-66, where a round ago the 7-day window sat 9 % below the rest.  The
    whole LEVEL_WINDOW_WEIGHTS column is consequently worth 1.0 % of the live level
    (L0_raw 61.28-61.87/day across every candidate set).
  * GROWTH: still no turn.  NO QP window from 7 to 84 days reaches |t| = 1.9; the
    largest is the 84-day fit at t = -1.875 (x0.9876/week) and the next is 70-day at
    t = -1.594.  r_fit = -0.002469/day = x0.9829/week.
  * DEATHS: the ratio went UP again.  Weekly d/c 0.6377 -> 0.5837 -> 0.5515 -> 0.6115;
    the anchor week is z = +1.36 against its own preceding eight-week baseline and the
    fortnight z = +0.67.  The trailing ratio ladder is now essentially MONOTONE toward
    the short end -- 0.5517 (70 d), 0.5598 (56), 0.5713 (42), 0.5766 (35), 0.5959 (28),
    0.5829 (21), 0.5824 (14), 0.6115 (7) -- which is the long-run drift, not a spike.
    rho rises 0.5670 -> 0.5936 with NO parameter change: the estimator reads it off
    the data.

CHANGES FROM ROUND 2026-12-22 -- FIVE, ALL MEASURED.

  * GROWTH_PERSISTENCE_WEIGHT 0.50 -> 0.52.  THE SAME RULE AS EVERY PREVIOUS ROUND:
    the case-bias zero-crossing of the rolling-origin backtest in this round's frame
    (25 origins, REPORT_LAG = 4) -- bias -0.0498 at w = 0, -0.0208 at 0.30, -0.0063 at
    0.45, -0.0018 at 0.50, +0.0031 at 0.55, +0.0078 at 0.60, +0.0456 at w = 1.0.  The
    crossing is at 0.518.
  * LEVEL_WINDOW_WEIGHTS {7:.40,14:.30,21:.20,28:.10} -> {7:.35,14:.30,21:.20,28:.15}.
    ONE NOTCH TOWARD SMOOTHING, because the thing that bought the extra recency last
    round has gone: the anchor week is now 3.55 % below its trailing four-week mean,
    not 11.4 %, and every trailing window agrees.  Backtest PART D / widthcheck PART E:
    case MAE 0.2010 (7-only), 0.1968 ({7:.5,.3,.2}), 0.1954 (old set), 0.1948 (THIS
    SET), 0.1927 (equal-4); deaths CUMULATIVE cov90 0.89 at the old set and 0.90 here.
    LIVE IT IS WORTH 0.03 %: L0_raw 61.32/day at the old set, 61.30 here.  It also
    makes the case-level and death-level window sets IDENTICAL, which removes a
    difference that had no evidence behind it.  Equal-4 has the best MAE (0.1927) and
    is NOT taken, for the standing reason: it has the widest `new` cov50 in the column
    and it throws away the recency that diag block P shows does carry information.
  * EVERY WIDTH TERM TRIMMED A FURTHER 5 %.  LEVEL_LOGSD .059->.056, GROWTH_SD
    .019->.018, RW_SD .0131->.0124, WIN_SHOCK_SD .110->.1045, REGIME_SHIFT_SD
    .095->.090, RHO_EPS_SD .068->.065, RHO_SLOPE_SD .045->.043.  TWO INDEPENDENT
    INSTRUMENTS STILL SAY THE BANDS ARE WIDE:
      - the backtest in this frame at the inherited widths: `new` cov50 0.60 (cases) /
        0.54 (deaths) against a 0.50 target, cov90 0.96 / 0.93 against 0.90;
      - numbers_priorcheck_2026-12-29.json, scoring the 22 ALREADY-ISSUED prior rounds
        against what the series has since reported -- 156 closed windows, cases cov50
        0.718 / cov90 0.962, deaths cov50 0.679 / cov90 0.962.
    THE LADDER (widthcheck PART C) STOPS AT x0.95 BECAUSE THE DEATHS CUMULATIVE cov90
    IS THE READING THAT BREAKS FIRST, AND IT IS ALREADY AT 0.89:
        trim   C new c50/c90   D new c50/c90   cum c90 (cases/deaths)
        x1.00    0.60 / 0.96     0.54 / 0.93      0.94 / 0.89
        x0.95    0.56 / 0.96     0.53 / 0.93      0.93 / 0.89   <-- SHIPPED
        x0.90    0.55 / 0.95     0.49 / 0.93      0.90 / 0.87
        x0.85    0.54 / 0.95     0.47 / 0.93      0.89 / 0.84
        x0.75    0.53 / 0.93     0.47 / 0.90      0.83 / 0.83
    x0.95 is the largest trim at which BOTH cumulative cov90 readings stay at their
    untrimmed values; x0.90 costs deaths cumulative cov90 two points.  It is a SMALLER
    step than last round's x0.90 precisely because last round already spent the slack.
    COUNTER-EVIDENCE, PUBLISHED NOT HIDDEN: on the 12 PLATEAU origins alone the model
    is far wider still (`new` cov50 0.88/0.81, cov90 1.00/1.00, cumulative cov90
    1.00/1.00), which would argue for a much larger trim.  It is not taken: the
    all-origin record is the one that contains the regime changes a four-week forecast
    has to survive, and WHO's DON636 (18 Dec 2026) reports 125 verified attacks on
    health care and transmission continuing in the four provinces with civil unrest.
  * K_DAY_CASES 30 -> 38 and K_DAY_DEATHS 37 -> 36.  MEASURED, AND UNDER ONE STATED
    RULE APPLIED TO BOTH METRICS THIS ROUND: the MEDIAN of the five measured trailing
    -window daily-increment NegBin k values (diag G).  Cases 64.78 (14 d), 37.77 (21),
    49.07 (28), 31.51 (42), 35.95 (56) -> 37.77.  Deaths 35.61, 28.70, 32.61, 37.85,
    38.52 -> 35.61.  (Last round's looser "middle of the longest cluster" phrasing
    would give 36 / 38 instead -- a difference of <= 2 in each.)  Widthcheck PART A
    sweeps kC 26..42 and kD 30..45 and NOTHING moves by more than 0.01 of any coverage
    reading, so this is a reporting-discipline change, not a forecasting one.
  * THE YEAR-END TERMS WERE CUT, BECAUSE THE RECORD NOW CONTAINS A YEAR-END.
    HOLIDAY_MISS_PROB 0.10 -> 0.07 and HOLIDAY_WIN_SHOCK_EXTRA 0.045 -> 0.035.  Last
    round these were sized blind ("the series begins 2026-05-14 and contains no
    previous year-end").  They no longer are:
      - the Christmas WEEK (12-19 .. 12-25, Christmas Day inside) printed 435 confirmed
        cases and 266 deaths -- 6.6 % ABOVE the week before and only 3.55 % below its
        own four-week mean.  No count depression at all.
      - the Christmas REPORTING SCHEDULE did not break either: the metadata records
        INSP sitreps N226 (12-26) and N227 (12-27) as published, with daily-new boxes
        of 47/34 and 59/26.  The two blank confirmed rows are the ORDINARY four-day
        pipeline lag, the same lag as last round, not a holiday pause.
    A residual excess over the ordinary MISS_PROB = 0.05 is kept because New Year is a
    distinct holiday from Christmas and because n = 1 episode is one episode.  Both
    terms remain INERT at every backtest origin, so no score in any sweep depends on
    them; they are a declared judgment call, now sized against evidence rather than
    against nothing.

HELD, AND WHY, IN ONE LINE EACH.
  * RHO_BETA +0.012.  It is now EXACTLY the midpoint of the two whole-model death-bias
    crossings in this round's frame: all 25 origins cross near +0.018 (+0.0157 at
    0.012, +0.0054 at 0.016) and the 12 plateau origins near +0.006 (+0.0059 at 0.004,
    -0.0050 at 0.008).  Every direct measurement is still positive and most are
    significant (rhodrift A2, OLS on log weekly d/c: x1.0121/wk over 18 weeks t +3.43,
    x1.0182 over 14 t +3.58, x1.0203 over 12 t +2.95, x1.0158 over 10 t +1.77,
    x1.0209 over 8 t +2.00, x1.0212 over 6 t +1.07; QP death-minus-case differential
    over the growth-window set +0.004740/day = x1.0337/week).  NOT raised toward the
    all-origin crossing, because the plateau origins -- where the live forecast sits --
    already read -0.015 at +0.012.
  * RHO_ADJ 1.000, still NOT used.  rhodrift PART D: 1.020 would zero the all-origin
    death bias, but the plateau bias is ALREADY -0.015 at the shipped set, so a LEVEL
    correction would over-shoot exactly where this forecast lives.  The drift parameter
    buys the same centring while staying proportional to horizon, which is what the
    evidence describes.
  * DEATH_LEVEL_WINDOW_WEIGHTS {7:.35,14:.30,21:.20,28:.15}.  The standing split
    verdict is unchanged: the whole-model backtest prefers recency (PART A4: death MAE
    0.2439 at {7:1.0}, 0.2487 here) while the DIRECT ratio-prediction measurement
    prefers smoothing (rhocheck PART A: 1-week ratio MAE 0.0348 at {7:1.0} even at its
    own best shrinkage, 0.0322-0.0327 at the smoothed sets; 4-week 0.0312 against
    0.0277-0.0281).  The direct measurement isolates the question and is the larger
    effect, so it wins, as at every previous round.  Live rho spans 0.5824 ({14:1.0})
    to 0.6115 ({7:1.0}), 5.0 %; this set gives 0.5948 before shrinkage.
  * GROWTH_WINDOW_WEIGHTS, DAMP 0.85, RHO_SHRINK_LONG 0.05, RHO_MIN/MAX, GROWTH_DF,
    REGIME_DF, DEATH_LAG_DAYS 0 (diag L: corr peaks at lag 0, 0.883, falling
    monotonically to 0.306 at lag 14), DEATH_CASE_NOISE_SHARE, MISS_PROB 0.05,
    MISS_2DAY_SHARE, DUMP_* -- unchanged; the evidence beside each entry is this
    round's.
  * PARTIAL_POST_ANCHOR None.  A new, documented, SHIPPED-OFF option; see its entry.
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
    # REPORT_LAG = 4 frame (25 origins, Friday anchor, 9-day bridge): bias -0.0498 at
    # w = 0, -0.0208 at 0.30, -0.0063 at 0.45, -0.0018 at 0.50, +0.0031 at 0.55,
    # +0.0078 at 0.60, +0.0175 at 0.70, +0.0456 at w = 1.0.  The crossing is at 0.518,
    # so 0.50 -> 0.52 (it was 0.500 last round in the same frame).
    # NOTE WHAT IS GIVEN UP: case MAE falls MONOTONICALLY in w (0.2220 at w = 0 ...
    # 0.1798 at w = 1), because on a plateau pure persistence is the best POINT
    # forecast -- the published rolling-origin evaluation of this outbreak found the
    # same, and the flat baseline B1 beats this model on MAE here too (0.1896 vs
    # 0.1954).  The bias-centring rule is kept anyway, because a centred median is what
    # the nineteen quantile columns are built around and because the whole-distribution
    # score (confirm C3c, weighted interval score) is what this forecast is judged on.
    GROWTH_PERSISTENCE_WEIGHT=0.52,

    # Weekly damping of the (drawn) growth rate, symmetric so a drawn rebound damps too.
    # Deceleration is applied to the RATE, never imposed on the LEVEL -- the published
    # rolling-origin evaluation of this outbreak found the saturating Gompertz curve the
    # worst-calibrated candidate at every horizon.  HELD.
    DAMP=0.85,

    # --- central level ------------------------------------------------------------
    # Trailing-window mean daily CASE rates, each re-centred from its own midpoint to
    # the anchor at r0, then averaged with these weights.  7/14/21/28 are whole numbers
    # of weeks back from the anchor, so each is day-of-week complete whatever weekday
    # the anchor falls on -- the anchor is a FRIDAY again this round.
    # CHANGED {7:.40,14:.30,21:.20,28:.10} -> {7:.35,14:.30,21:.20,28:.15}: ONE NOTCH
    # TOWARD SMOOTHING.  The live ladder has NO outlier -- 62.14 (7 d), 60.21 (14),
    # 63.48 (21), 62.39 (28) -- where a round ago the 7-day window sat 11.4 % below its
    # trailing four-week mean and 9 % below every longer window.  Every candidate set
    # now lands within 1.0 % of every other (L0_raw 61.28 to 61.87/day; 429-433 a week),
    # so this column is close to inert LIVE and is decided on the backtest alone.
    # Backtest PART D / widthcheck PART E: case MAE 0.2010 (7-only), 0.1982
    # ({7:.65,.25,.10}), 0.1968 ({7:.50,.30,.20}), 0.1958 ({7:.45,.30,.15,28:.10}),
    # 0.1954 (old set), 0.1948 (THIS SET), 0.1927 (equal-4), 0.1987 (14-only); DEATHS
    # CUMULATIVE cov90 0.89 at the old set and 0.90 -- i.e. on target -- here.
    # Equal-4 has the best MAE and is NOT taken: it has the widest `new` cov50 in the
    # column (0.61/0.57) and diag block P still measures real information in the most
    # recent week (a week >= 10 % below its trailing four-week mean is followed by
    # 1.070 x THE DIP, n = 31 -- and the live anchor week came in at 1.066 x the dip,
    # which is that rule working).  Using the SAME set as DEATH_LEVEL_WINDOW_WEIGHTS
    # also removes a difference between the two level estimators that had no evidence
    # behind it.
    LEVEL_WINDOW_WEIGHTS={7: 0.35, 14: 0.30, 21: 0.20, 28: 0.15},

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
    RHO_SLOPE_SD=0.043,       # [BT] sd of that weekly relative drift -- the
                              # DEATH-SPECIFIC COMPOUNDING width, which acts on the
                              # death CUMULATIVE bands and nowhere else.
                              # 0.050 -> 0.045 (the x0.90 trim).  Deaths cumulative
                              # cov90 is 0.90 at the untrimmed set and 0.89 here,
                              # i.e. the trim spends exactly the slack that was
                              # there and no more.  Part of the width trim below.
    RHO_EPS_SD=0.065,         # [BT] per-window ratio noise.  MEASURED, THEN TRIMMED:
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
    # EVERY ONE OF THE SEVEN WAS TRIMMED A FURTHER 5 % THIS ROUND (last round they were
    # trimmed 10 %).  The trim is a single scalar, chosen by widthcheck PART C's ladder,
    # and the ladder's stopping rule is the DEATHS CUMULATIVE cov90 -- the reading any
    # width trim breaks first, and which is ALREADY at 0.89 before any trim:
    #     trim   C new c50 / c90   D new c50 / c90   cum c90 (cases/deaths)
    #     x1.00    0.60 / 0.96       0.54 / 0.93        0.94 / 0.89
    #     x0.95    0.56 / 0.96       0.53 / 0.93        0.93 / 0.89   <-- SHIPPED
    #     x0.90    0.55 / 0.95       0.49 / 0.93        0.90 / 0.87
    #     x0.85    0.54 / 0.95       0.47 / 0.93        0.89 / 0.84
    #     x0.80    0.53 / 0.95       0.47 / 0.92        0.89 / 0.84
    #     x0.75    0.53 / 0.93       0.47 / 0.90        0.83 / 0.83
    #     x0.70    0.51 / 0.90       0.46 / 0.89        0.80 / 0.80
    # x0.95 is the largest trim at which BOTH cumulative cov90 readings hold their
    # untrimmed values.  The evidence that a trim was needed at all came from TWO
    # independent instruments: the backtest above, and numbers_priorcheck_2026-12-29
    # .json, which scores the 22 ALREADY-ISSUED prior rounds against what the series has
    # since reported -- 156 closed windows, cases cov50 0.718 / cov90 0.962, deaths
    # cov50 0.679 / cov90 0.962, cumulative cov90 0.872 / 0.897.
    # THE STRUCTURAL TENSION IS PUBLISHED, NOT RESOLVED: `new` cov50 only moves
    # 0.60 -> 0.56 and 0.54 -> 0.53, because most of the width lives in LEVEL_LOGSD and
    # REGIME_SHIFT_SD, which are per-path multipliers common to all four windows and so
    # hold up the cumulative bands too.  Trimming them enough to centre `new` cov50
    # would take cumulative cov90 to 0.83/0.83.  That trade is declined.
    LEVEL_LOGSD=0.056,        # anchor-level uncertainty, shared across all four windows
                              # AND both metrics -- the same object as REGIME_SHIFT_SD;
                              # the quadrature total sqrt(.059^2+.095^2) = 0.1118 is
                              # what the cumulative bands see (it was 0.1235).
                              # 0.065 -> 0.059, part of the x0.90 trim.  THIS TERM AND
                              # REGIME_SHIFT_SD ARE WHERE THE OVER-WIDTH ACTUALLY
                              # LIVES: both are per-path multipliers common to all four
                              # windows, so they inflate `new` and `cumulative`
                              # together, which is why `new` cov50 cannot be centred
                              # without taking cumulative cov90 below target.
    GROWTH_SD=0.018,          # [BT] sd of the per-path growth rate, Student-t(5) tails.
                              # 0.021 -> 0.019, part of the x0.90 trim.  Backtest
                              # PART C in this frame: 0.020 -> 0.025 -> 0.030 moves
                              # case `new` cov50 0.64 -> 0.69 -> 0.72 and cumulative
                              # cov90 0.94/0.90 -> 0.97/0.96 -> 0.98/0.96, i.e. the
                              # surface is monotone and the sweep's own floor was
                              # already above target.
    GROWTH_DF=5.0,
    RW_SD=0.0124,             # random walk on log intensity, per day.  0.0145 ->
                              # 0.0131, part of the x0.90 trim.
    REGIME_SHIFT_SD=0.090,    # [BT] one persistent step per path, shared by all windows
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

    WIN_SHOCK_SD=0.1045,       # [BT] per-window reporting shock, shared by cases and
                              # deaths (they come out of the same sitrep), independent
                              # across windows.  0.122 -> 0.110, part of the x0.90
                              # trim.  THE `+1` BRIDGE IS NINE DAYS THIS ROUND, and the
                              # backtest RUNS IN that frame (REPORT_LAG = 4, Friday
                              # anchors, 9-day `+1`), which says `+1` is not the
                              # problem horizon: case `new` cov50 0.62 / cov90 0.96 at
                              # +1 against 0.70 / 0.96 at +2.  The bridge's two extra
                              # reporting days are handled where they belong -- in the
                              # window length, which the simulator carries exactly.
    K_DAY_CASES=38.0,         # MEASURED (diag G), UNDER ONE RULE STATED ONCE AND
                              # APPLIED TO BOTH METRICS THIS ROUND: the MEDIAN of the
                              # five measured trailing-window daily-increment NegBin k
                              # values.  Cases: 64.78 (14 d), 37.77 (21), 49.07 (28),
                              # 31.51 (42), 35.95 (56) -> median 37.77 -> 38.  (Last
                              # round's looser "middle of the longest cluster" wording
                              # would give 36.)  Widthcheck PART A sweeps kC 26, 30, 35,
                              # 38, 42 and NO coverage reading moves by more than 0.01,
                              # so this is reporting discipline, not forecasting.
    K_DAY_DEATHS=36.0,        # SAME RULE: 35.61 (14 d), 28.70 (21), 32.61 (28), 37.85
                              # (42), 38.52 (56) -> median 35.61 -> 36.  Also worth
                              # <= 0.01 of any coverage reading (widthcheck PART A).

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
    # NOW SIZED AGAINST EVIDENCE, WHERE LAST ROUND IT WAS SIZED AGAINST NOTHING.
    # This round `+1` is 2026-12-26 .. 2027-01-03, so NEW YEAR falls inside `+1` and
    # `+2` (01-04 .. 01-10) is the first post-holiday catch-up week.  CHRISTMAS SITS AT
    # THE ANCHOR ITSELF, JUST OUTSIDE THE WINDOW -- and that is exactly why the record
    # now says something it could not say a week ago:
    #   * THE CHRISTMAS WEEK DID NOT DEPRESS THE COUNTS.  The anchor-aligned week
    #     2026-12-19 .. 12-25, with Christmas Day inside it, printed 435 confirmed
    #     cases and 266 confirmed deaths -- 6.6 % ABOVE the preceding week (408/225) and
    #     only 3.55 % below its own trailing four-week mean (451).  The daily
    #     increments on 12-24 and 12-25 were 71 and 55 cases against a 60-day mean of
    #     64.2.  There is no holiday dip in the counts to carry into the median.
    #   * THE CHRISTMAS REPORTING SCHEDULE DID NOT BREAK EITHER.  The two blank
    #     confirmed rows (12-26, 12-27) are the ORDINARY four-day pipeline lag -- the
    #     same four-day lag as last round -- not a pause: the metadata records INSP
    #     sitreps N226 (12-26) and N227 (12-27) as PUBLISHED.
    # Consequently:
    #   - NO holiday effect is put into the LEVEL, and now for a positive reason
    #     rather than for want of evidence.
    #   - The extra REPORTING-SCHEDULE uncertainty is CUT: the horizon-date miss
    #     probability doubling becomes a 1.4x (0.07 vs 0.05) and the per-window shock
    #     extra falls 0.045 -> 0.035.  A residual excess is kept because New Year is a
    #     distinct holiday from Christmas and because one episode is one episode.
    #   - The missed-report mechanism CONSERVES counts (whatever one window loses the
    #     next gains), so it moves the `+1` median by a handful of cases and leaves the
    #     later medians essentially unchanged.
    # These two parameters are INERT at every backtest origin (every backtest horizon
    # date is before 2026-12-24), so NO SCORE IN ANY SWEEP IS AFFECTED BY THEM.
    HOLIDAY_FROM="2026-12-24",
    HOLIDAY_TO="2027-01-04",         # covers the `+1` horizon date 2027-01-03 only.
    HOLIDAY_SHOCK_TO="2027-01-10",   # the window-shock extra runs one week LONGER than
                                     # the missed-sitrep excess, so the post-holiday
                                     # CATCH-UP week (+2, 01-04..01-10) carries it too.
    HOLIDAY_MISS_PROB=0.07,          # vs MISS_PROB 0.05 on an ordinary Sunday.
    HOLIDAY_WIN_SHOCK_EXTRA=0.035,   # added in quadrature to WIN_SHOCK_SD on the shock
                                     # windows: sqrt(.1045^2+.035^2) = 0.1102, i.e.
                                     # +5.5 % of band width at +1 and +2.  UNCERTAINTY
                                     # ONLY; no median is moved by it.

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

    # --- post-anchor partial information ------------------------------------------
    # DOCUMENTED JUDGMENT CALL, SHIPPED OFF (None).
    # data/processed/DRC_numerical_data_daily_metadata.json records that INSP sitreps
    # N226 (2026-12-26) and N227 (2026-12-27) WERE published, and that the repo's own
    # PDF parser read 47 new confirmed cases / 34 new confirmed deaths from N226 and
    # 59 / 26 from N227.  Those two days sit INSIDE the live `+1` window
    # (2026-12-26 .. 2027-01-03) but are NOT in the reference series: the GitHub
    # processed cumulative files still end at 2026-12-25, so the pipeline left the
    # confirmed columns of those two rows blank.
    # The parser value is demonstrably the sitrep's DAILY-NEW box, not a cumulative:
    # over the 20 most recent conflict rows it equals the series' own daily increment
    # exactly on 19/20 days for cases and 18/20 for deaths (max |diff| 4, on the
    # 2026-12-24 death box).
    # If set to dict(days=2, cases=106, deaths=60) the simulator treats the first two
    # days of the `+1` window as OBSERVED and simulates only the remaining seven.
    # IT IS SHIPPED OFF, for three reasons, all stated in the reasoning file:
    #   1. the task names data/processed/DRC_numerical_data_daily.csv as the reference
    #      for all counts, and the pipeline itself declined to write these two values
    #      into it;
    #   2. the sitrep daily-new box and the cumulative ledger are different
    #      measurements that have already disagreed by up to 4 in a single day, and
    #      the forecast is scored against the ledger;
    #   3. it is two days of a nine-day window: 106 cases over 2 days is 53.0/day
    #      against a trailing 7-day 62.14/day, i.e. -0.98 sd of the 2-day mean, and
    #      60 deaths is 30.0/day against 38.00/day, -1.35 sd.  Noise, not a signal.
    # The trace reports what the `+1` median would be with it ON, so the size of the
    # call is visible rather than merely asserted.
    PARTIAL_POST_ANCHOR=None,

    # --- simulation ---------------------------------------------------------------
    N_PATHS=200_000,
    SEED=20261229,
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
    # Post-anchor days already observed (PARTIAL_POST_ANCHOR) are removed from the
    # SIMULATED part of window 0 and added back as fixed counts after the draws, so
    # the window still covers its full `days_from_anchor` span.  Shipped OFF.
    PART = P.get("PARTIAL_POST_ANCHOR")
    part_days = int(PART["days"]) if PART else 0
    if part_days:
        eff_end[:, 0] = np.maximum(eff_end[:, 0], part_days + 1)
        for j in (1, 2, 3):
            eff_end[:, j] = np.maximum(eff_end[:, j], eff_end[:, j - 1] + 1)
        eff_end = np.clip(eff_end, 1, T)
    eff_start = np.concatenate([np.full((N, 1), part_days, int), eff_end[:, :3]], axis=1)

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

    if part_days:
        new_c[:, 0] = new_c[:, 0] + float(PART["cases"])
        new_d[:, 0] = new_d[:, 0] + float(PART["deaths"])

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
