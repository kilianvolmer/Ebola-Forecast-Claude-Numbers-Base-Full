#!/usr/bin/env python3
"""Shared estimator + simulator for the DRC confirmed case/death numbers forecast.

Round 2026-12-01.  Imported identically by

  numbers_forecast_2026-12-01.py    (the shipped forecast)
  numbers_backtest_2026-12-01.py    (rolling-origin calibration + the baselines)
  numbers_widthcheck_2026-12-01.py  (THIS ROUND'S CENTRAL STUDY: are the bands too wide?)
  numbers_rhodrift_2026-12-01.py / numbers_rhocheck_2026-12-01.py
  numbers_confirm_2026-12-01.py / numbers_trace_2026-12-01.py / numbers_validate_2026-12-01.py

so the backtest scores exactly the procedure that ships.

Reads nothing but data/processed/DRC_numerical_data_daily.csv.
Every judgment call is a named entry in PARAMS with the evidence it rests on beside it.

THE FRAME IS A PLAIN WEEK AGAIN.  The feed now reaches 2026-11-29, a SUNDAY, two days
behind the 2026-12-01 forecast date, so the `+1` window is 2026-11-30 .. 2026-12-06 --
SEVEN DAYS -- where round 2026-11-24 had a NINE-day bridge off a Friday anchor.  All
four windows are now plain Sunday-to-Sunday weeks, days_from_anchor 7/14/21/28.  Every
backtest, sweep and confirmation in this round runs at REPORT_LAG = 2 on Tuesday
origins, which reproduces that frame (22 origins, anchor weekdays Sat/Sun, bridge 7-8
days).  SCORES ARE THEREFORE NOT COMPARABLE with the REPORT_LAG = 4 numbers quoted in
round 2026-11-24: the shorter lag removes two days of extrapolation and all-origin case
MAE falls from 0.2336 to 0.1933 for that reason alone, not because anything improved.

WHAT CHANGED FROM ROUND 2026-11-24 -- FOUR WIDTH TERMS, TWO OF THEM PURELY MEASURED.
THE CENTRAL ESTIMATORS ARE ALL HELD, AND THE DATA MOVED THEM ON THEIR OWN.

  * K_DAY_CASES 24 -> 27.  MEASURED, NOT CHOSEN (diag G).  The daily-increment
    negative-binomial k over trailing windows is now 17.8 (14 d), 24.1 (21 d), 26.9
    (28 d), 29.4 (42 d), 30.6 (56 d), against 14.6 / 20.6 / 21.6 / 25.1 / 26.4 one
    round ago.  LAST ROUND'S DOUBLING OF DAY-TO-DAY CASE DISPERSION HAS UNWOUND: the
    fortnight that produced 109 cases on 11-17 against 39 on 11-20 has been replaced by
    a much steadier run (59, 65, 69, 66, 68, 87, 78, 64, 48).  27 sits between the 28-day
    and 42-day readings and above the noisiest short one, exactly as 24 did against the
    previous column.
  * K_DAY_DEATHS 50 -> 62.  ALSO MEASURED.  The death k reads 52.7 / 66.9 / 71.5 / 76.5
    / 63.2 across the same windows -- 50 is now BELOW EVERY ONE OF THEM, where a round
    ago the column (39.4 / 44.9 / 71.5 / 58.9 / 55.8) bracketed it.  62 is the middle of
    the current column.
  * WIN_SHOCK_SD 0.132 -> 0.122.  The per-window reporting shock was deliberately
    trimmed LESS than the other width terms last round BECAUSE the `+1` window was a
    ragged nine-day bridge carrying an extra weekend.  That reason has expired: `+1` is
    a plain seven-day Sunday-to-Sunday week this round, identical in shape to +2..+4.
    widthcheck PART E: 0.132 -> 0.120 moves death `new` cov50 0.61 -> 0.58 with case
    bias, case MAE and cumulative cov90 (0.90/0.87) all unchanged.
  * RHO_SLOPE_SD 0.036 -> 0.042.  THE ONE COVERAGE READING THAT IS GENUINELY UNDER
    TARGET is deaths CUMULATIVE cov90: 0.87 overall and 0.91/0.90/0.80/0.84 by horizon,
    against 0.90.  RHO_SLOPE_SD is the death-specific COMPOUNDING width, so it is the
    term that acts there and nowhere else; widthcheck PART E shows the raise lifts
    deaths cum cov90 to 0.89 without touching the case bands or the death `new` middle.

WHY THE BANDS ARE OTHERWISE HELD, ALTHOUGH TWO READINGS SAY THEY LOOK WIDE.
  `new` cov50 runs 0.65 (cases) / 0.60 (deaths) against a 0.50 target, and the
  shipped-forecast record agrees (0.67 / 0.65 over 66 closed windows,
  numbers_priorcheck_2026-12-01.json).  Taken at n = 82 that is ~2.8 SE and would demand
  a large trim.  IT IS NOT 82 INDEPENDENT TESTS.  The four horizons of one origin share
  the same level draw, the same regime draw and the same realised weeks, so the honest
  denominator for a COVERAGE statistic is the 22 ORIGINS, giving SE = sqrt(.25/22) =
  0.107.  Case cov50 0.65 is then 1.4 SE from target, death cov50 0.60 is 0.9 SE, and
  cov90 0.94 is 0.6 SE (SE 0.064).  NONE OF IT IS SIGNIFICANT.  Three further findings
  say the same:
    - widthcheck PART A: a UNIFORM trim barely moves cov50 (0.65 at scale 1.00, 0.65 at
      0.90, 0.63 at 0.85, 0.60 at 0.80, 0.56 at 0.70) while cumulative cov90 collapses
      (0.90/0.87 -> 0.84/0.84).  cov50 is insensitive to width because the ERROR
      distribution is bimodal -- tiny inside the plateau (MAE 0.093) and huge across the
      regime turn (MAE 0.193 overall) -- so shrinking the band leaves the small errors
      inside and the large ones outside either way.
    - cumulative cov90 is ALREADY at or below target (0.90 cases, 0.87 deaths), and it
      is the binding constraint: any trim large enough to move cov50 breaks it.
    - REGIME_DF (Student-t shared regime step) was re-tested at df 3 / 4 / 6 and sd
      0.095 / 0.110 / 0.125 / 0.140 (widthcheck PART B, confirm C2).  It changed case
      `new` cov50 by 0.00 at EVERY setting.  It stays off, now for a measured reason
      rather than an inherited one.
  Calibrating to the plateau-only origins (cov50 0.87, cov90 1.00) would mean roughly
  halving the widths.  That is refused for the third round running: the only published
  forward-looking assessment of this outbreak (CDC CFA, still dated 2026-11-02) rates a
  sustained, still-rising outbreak the most likely course through January 2027 and warns
  that "recent stabilization in reported cases may not reflect a true decline".

EVERYTHING ELSE HELD, AND THE HOLDS ARE RE-EARNED:
  * GROWTH_PERSISTENCE_WEIGHT 0.50.  The case-bias zero crossing re-measured in the new
    REPORT_LAG = 2 frame: -0.0527 at w = 0, -0.0216 at 0.30, -0.0065 at 0.45,
    -0.0012 at 0.50, +0.0038 at 0.55, +0.0090 at 0.60, +0.0499 at w = 1.0.  The crossing
    is at 0.50 to two decimal places.  No change needed.
  * GROWTH_WINDOW_WEIGHTS, LEVEL_WINDOW_WEIGHTS, DAMP, RW_SD, LEVEL_LOGSD, GROWTH_SD,
    REGIME_SHIFT_SD, MISS_*, DUMP_* all held.  THE MODEL RE-AIMED ITSELF FROM THE DATA:
    r_fit moved -0.0032486 -> -0.0019297/day (x0.9775 -> x0.98658 per week) and L0 moved
    63.03 -> 67.02 cases/day, because the QP fits flattened (the 28-day fit went x0.9374
    with t -1.65 to x0.99942 with t -0.02) and the anchor week came in at 480.
  * DEATH_LEVEL_WINDOW_WEIGHTS and RHO_SHRINK_LONG held.  The whole-model backtest
    prefers {7:1.0} (death bias +0.0189 / MAE 0.2398 against +0.0252 / 0.2466, confirm
    C1) but the DIRECT ratio-prediction measurement prefers the smoothed sets by a much
    larger margin (1-week ratio MAE 0.03388 at {7:1.0} against ~0.0304 for the smoothed
    four-window sets, rhocheck A -- a 12% spread against the whole-model's 2.8%).  The
    direct measurement isolates the question being decided and is the larger effect, so
    it wins, as it did last round.  IT IS ALSO MOOT: the live trailing d/c reads 0.5208
    (7 d), 0.5236 (14 d), 0.5291 (21 d), 0.5213 (28 d), so EVERY candidate set lands
    between rho 0.5211 and 0.5239 -- a 0.5% span, worth about one death per week.
  * RHO_BETA +0.004 held, BUT THE EVIDENCE UNDER IT HAS CHANGED SHAPE (rhodrift A).
    Last round all four direct routes said +1% to +2.3%/week.  Now they straddle zero:
    the GROWTH_WINDOW_WEIGHTS-weighted QP differential is -0.000352/day = x0.99754/week
    (it was +0.00329/day), the 6-week log d/c OLS is x0.99509, while the 10-, 12- and
    14-week OLS still give x1.0111 (t +1.68), x1.0097 (t +2.06-- the first time this
    measurement has reached significance) and x1.0064 (t +1.66), and the window ladder
    itself rises from 0.5072 (70 d) to 0.5208 (7 d), ~+0.3%/week.  +0.004 sits inside
    that straddle; the backtest puts all-origin death bias at +0.025 and plateau death
    bias at -0.011 there, i.e. the two readings bracket zero from opposite sides.  At +4
    the parameter is worth ~4 deaths, so it is deliberately left small.
  * A RHO_ADJ LEVEL correction was re-built and re-scored (rhodrift PART D) and is again
    NOT used: RHO_ADJ 1.02 would buy 0.020 of all-origin death bias while pushing the
    live regime, which is already at -0.011, roughly 2% further high.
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
    #   - direct ratio prediction (numbers_rhocheck_2026-12-01.py A): 1-week ratio MAE
    #     0.03464 at {7:1.0}, 0.03320 at {7:.70,14:.30}, 0.03150 at {7:.4,14:.35,21:.25},
    #     0.03082 at {7:.30,14:.30,21:.25,28:.15}, 0.03073 at equal-4, 0.03067 at
    #     {14:1.0}; the 4-week figures rank the same way (0.02861 -> 0.02513);
    #   - whole-model rolling origin (numbers_backtest_2026-12-01.py A4): death MAE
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
                              # (numbers_rhodrift_2026-12-01.json): QP fits of the two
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
    RHO_SLOPE_SD=0.042,       # [BT] sd of that weekly relative drift -- the
                              # DEATH-SPECIFIC COMPOUNDING width, which acts on the death
                              # CUMULATIVE bands and on nothing else.  0.036 -> 0.042.
                              # Deaths cumulative cov90 is THE ONE COVERAGE READING
                              # GENUINELY UNDER TARGET: 0.87 overall and 0.91 / 0.90 /
                              # 0.80 / 0.84 by horizon, against 0.90 (cases cumulative is
                              # 0.90).  widthcheck PART E shows the raise lifts it to 0.89
                              # without touching the case bands or the death `new` middle.
                              # 4.2%/week of relative ratio drift stays well inside what
                              # the series shows: the last four weekly d/c readings are
                              # .4978 .5407 .5264 .5208.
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
                              # option; re-tested in numbers_confirm_2026-12-01.py C2.

    WIN_SHOCK_SD=0.122,       # [BT] per-window reporting shock, shared by cases & deaths
                              # (they come out of the same sitrep), independent across
                              # windows.  0.132 -> 0.122.  Last round this term was
                              # trimmed LESS than the others FOR AN EXPLICIT REASON --
                              # the `+1` window was a ragged NINE-day bridge off a Friday
                              # anchor, carrying a whole extra weekend of reporting.
                              # THAT REASON HAS EXPIRED: `+1` is 2026-11-30 .. 2026-12-06,
                              # a plain seven-day Sunday-to-Sunday week identical in shape
                              # to +2..+4, and diag K puts its day-of-week factor at
                              # 1.0027 (cases) / 1.0057 (deaths), i.e. 1.00.  widthcheck
                              # PART E: 0.132 -> 0.120 moves death `new` cov50 0.61 ->
                              # 0.58 with case bias, case MAE and cumulative cov90
                              # (0.90/0.87) all unchanged, so the trim is free.
    K_DAY_CASES=27.0,         # MEASURED, NOT CHOSEN (diag G).  The daily-increment
                              # negative-binomial k over trailing windows is now 17.8
                              # (14 d), 24.1 (21 d), 26.9 (28 d), 29.4 (42 d), 30.6
                              # (56 d).  LAST ROUND'S DOUBLING OF DAY-TO-DAY CASE
                              # DISPERSION HAS UNWOUND -- the column then read 14.6 /
                              # 20.6 / 21.6 / 25.1 / 26.4, driven by a fortnight that
                              # posted 109 cases on 11-17 against 39 on 11-20.  The last
                              # nine days are 59, 65, 69, 66, 68, 87, 78, 64, 48: much
                              # steadier.  24 -> 27, which sits between the 28-day and
                              # 42-day readings and above the noisiest short one, exactly
                              # the position 24 held against the previous column.
    K_DAY_DEATHS=62.0,        # ALSO MEASURED (diag G).  The death k reads 52.7 (14 d),
                              # 66.9 (21 d), 71.5 (28 d), 76.5 (42 d), 63.2 (56 d) --
                              # 50 is now BELOW EVERY ONE OF THEM, where a round ago the
                              # column (39.4 / 44.9 / 71.5 / 58.9 / 55.8) bracketed it.
                              # 62 is the middle of the current column.  Holding 50 would
                              # have meant carrying counting noise the series no longer
                              # shows.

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
    SEED=20261201,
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
