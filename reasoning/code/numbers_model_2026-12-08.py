#!/usr/bin/env python3
"""Shared estimator + simulator for the DRC confirmed case/death numbers forecast.

Round 2026-12-08.  Imported identically by

  numbers_forecast_2026-12-08.py    (the shipped forecast)
  numbers_backtest_2026-12-08.py    (rolling-origin calibration + the baselines)
  numbers_widthcheck_2026-12-08.py  (THIS ROUND'S CENTRAL STUDY: how much of the
                                     death:case jump to carry, and how wide)
  numbers_rhodrift_2026-12-08.py / numbers_rhocheck_2026-12-08.py
  numbers_confirm_2026-12-08.py / numbers_trace_2026-12-08.py / numbers_validate_2026-12-08.py

so the backtest scores exactly the procedure that ships.

Reads nothing but data/processed/DRC_numerical_data_daily.csv.
Every judgment call is a named entry in PARAMS with the evidence it rests on beside it.

THE FRAME IS A BRIDGE AGAIN.  The feed reaches 2026-12-05, a SATURDAY, three days
behind the 2026-12-08 forecast date, so `+1` is 2026-12-06 .. 2026-12-13 -- EIGHT
days -- while +2..+4 are plain Sunday weeks.  days_from_anchor 8/15/22/29.  Every
backtest, sweep and confirmation runs at REPORT_LAG = 3 on Tuesday origins, which
reproduces that frame (22 origins, Saturday anchors, 8-day bridges).  SCORES ARE
THEREFORE NOT COMPARABLE with the REPORT_LAG = 2 numbers quoted in round
2026-12-01: the extra day of extrapolation raises all-origin case MAE from 0.1936
to 0.2085 for that reason alone (backtest PART A3), not because anything got worse.

WHAT THE SERIES DID THIS WEEK, AND WHY MOST OF THIS ROUND IS ABOUT DEATHS.
Over the seven days ending at the anchor the reported weekly CASE total fell
497 -> 440 (-11.5 %) while the reported weekly DEATH total rose 246 -> 276
(+12.2 %).  The weekly death:case ratio is 0.6273 -- z = +3.94 against its own
eight-week baseline (mean 0.5145, sd 0.0286), the largest one-week d/c excursion in
the record -- and the trailing ladder is MONOTONE in window length for the first
time: 0.6273 (7 d) 0.5571 (14) 0.5528 (21) 0.5490 (28) 0.5365 (35) 0.5336 (42)
0.5280 (56) 0.5182 (70).  It is not a one-day artefact: the rolling 7-day ratio
climbs through seven consecutive windows (0.4950, 0.5208, 0.5414, 0.5572, 0.5770,
0.6349, 0.6377, 0.6273) and no single day posts a death spike (max 49).

CHANGES FROM ROUND 2026-12-01 -- SIX, FOUR OF THEM MEASURED.

  * GROWTH_PERSISTENCE_WEIGHT 0.50 -> 0.55.  THE SAME RULE AS EVERY PREVIOUS ROUND:
    the case-bias zero-crossing of the rolling-origin backtest, re-measured in this
    round's REPORT_LAG = 3 frame -- bias -0.0647 at w = 0, -0.0294 at 0.30,
    -0.0121 at 0.45, -0.0062 at 0.50, -0.0004 at 0.55, +0.0056 at 0.60, +0.0522 at
    w = 1.0.  The crossing is at 0.553.  Case MAE also improves, 0.2085 -> 0.2064.
    Live this is worth ~2 % on the +4 weekly total.
  * RHO_BETA +0.004 -> +0.008.  Every direct measurement of the death-minus-case
    growth differential is now positive AND significant (rhodrift A):
    OLS on log weekly d/c gives x1.0208/week over 10 weeks (t +2.47), x1.0156 over
    12 (t +2.54), x1.0128 over 14 (t +2.76) -- against t +1.68/+2.06/+1.66 a round
    ago -- and the GROWTH_WINDOW_WEIGHTS-weighted QP differential is +0.00797/day =
    x1.0574/week, where last round it was NEGATIVE (-0.000352/day).  The whole-model
    death-bias zero crossing is at +0.0107 (bias +0.0171 at 0.004, +0.0071 at 0.008,
    +0.0020 at 0.010, -0.0029 at 0.012); the plateau-origin crossing is near -0.002.
    +0.008 sits between the two backtest crossings and WELL BELOW every direct
    measurement.  It is worth ~3.3 % of the death level at +4, about 8 deaths/week.
  * K_DAY_CASES 27 -> 29.  MEASURED, NOT CHOSEN (diag G).  The daily-increment
    negative-binomial k now reads 61.5 (14 d), 22.8 (21 d), 29.0 (28 d), 29.9
    (42 d), 29.8 (56 d).  The 21-day reading is the ragged one and the 14-day one is
    a quiet fortnight; 29 is the middle of the 28/42/56 cluster.  Worth ~0.1 % of
    any band (widthcheck PART A).
  * RHO_EPS_SD 0.070 -> 0.075.  ALSO MEASURED.  The residual log-sd of the weekly
    d/c series about its own trend is now 0.0828 (6 wk), 0.0811 (8), 0.0759 (10),
    0.0731 (12), 0.0697 (14), 0.0847 (18) -- a band whose middle is 0.075, where a
    round ago the same measurement gave ~0.070.  It costs ~0.02 of death `new`
    cov50, which is 0.2 SE at 22 origins.
  * RHO_SLOPE_SD 0.042 -> 0.050.  Deaths CUMULATIVE cov90 is again the one coverage
    reading under target (0.88 overall, 0.91/0.90/0.85/0.84 by horizon, against
    0.90).  RHO_SLOPE_SD is the death-specific COMPOUNDING width, so it acts there
    and nowhere else; widthcheck PART B lifts it to 0.89.  It is also the honest
    response to a z = +3.94 week: where the ratio goes next is genuinely less
    certain than it was.
  * RHO_MAX 0.80 -> 0.85.  A GUARD, NOT A FORECAST.  rho is now 0.5765 and drifts up
    on most paths, so the old 0.80 clip would truncate the upper death band inside
    the 90 % interval at +3/+4 instead of only catching runaway draws.  The weekly
    reported d/c has already printed 0.6273; 0.85 keeps the guard well outside the
    realised range.  It binds on no backtest origin (rho was ~0.52 throughout).

  * NEW PARAMETERS -- THE YEAR-END REPORTING WINDOW (not calibrated; see below).
    HOLIDAY_FROM / HOLIDAY_TO / HOLIDAY_MISS_PROB / HOLIDAY_WIN_SHOCK_EXTRA.

WHAT IS HELD, AND WHY.
  * LEVEL_WINDOW_WEIGHTS {7:.50, 14:.30, 21:.20}.  THIS ROUND IT CARRIES REAL
    WEIGHT -- the candidate sets span L0_raw 62.86 (7-only, the dipped week) to
    66.93 (14-only), a 6.5 % spread, against 3.0 % last round -- but the all-origin
    backtest separates the whole column by only 4 % of MAE (equal-4 0.2074, this set
    0.2085, 14-only 0.2161) and the case BIAS by 0.002 (PART D).  The tie-breaker is
    diag block P: a weekly total that dips >= 4 % below its own trailing four-week
    mean is followed by a week at ~1.03-1.04x THE DIP, not ~1.00x the mean, i.e. the
    dip does NOT revert.  The live dip is 4.92 %.  So recency is kept; going 7-only
    is still refused because the 7-day window is not reliably the best single window
    (three rounds ago it was the HIGHEST of the four, last round the highest again,
    this round the lowest).
  * DEATH_LEVEL_WINDOW_WEIGHTS {7:.35,.30,.20,.15} and RHO_SHRINK_LONG 0.05.  THE
    TWO MEASUREMENTS DISAGREE AGAIN, AND THIS ROUND THE CHOICE IS LIVE-MATERIAL:
    {7:1.0} puts rho at 0.6273, this set at 0.5765, equal-4 at 0.5690, {14:1.0} at
    0.5559 -- a 12.8 % span, against 0.5 % last round.
      - the whole-model rolling origin prefers recency: death bias +0.0095 / MAE
        0.2500 at {7:1.0} against +0.0175 / 0.2601 here (backtest PART A4);
      - the DIRECT ratio-prediction measurement prefers smoothing by a much larger
        margin: 1-week ratio MAE 0.03556 at {7:1.0} (at its own best shrinkage)
        against 0.0321-0.0325 for every smoothed set, and 4-week 0.02816 against
        0.0242-0.0246 (rhocheck PART A).  An 11 % spread against the whole-model's
        4 %.
    The direct measurement isolates the question being decided and is the larger
    effect, so the smoothed set is kept -- as in every previous round.  It is a
    deliberate MIDPOINT, and the price is stated: carrying the full 7-day reading
    would put the +1 death median about 8 % higher.
    RHO_SHRINK_LONG stays at 0.05 because both measurements want it near zero: the
    whole-model death bias is monotone in it (+0.0154 at s = 0, +0.0175 at 0.05,
    +0.0239 at 0.20; PART A5 / widthcheck PART C) and rhocheck's optimum is s = 0.0
    for every smoothed set.  A token 0.05 is kept as a four-week stabiliser; it
    moves rho by 0.4 %.
  * WIN_SHOCK_SD 0.122.  The `+1` bridge is back (8 days), which in round 2026-11-24
    was the reason this term was held high.  It is NOT raised this round, because
    the backtest now runs IN that frame and says `+1` is the best-calibrated horizon
    there (case `new` cov50 0.55, cov90 0.91, against 0.76/0.95 at +2); and raising
    it to 0.128 pushes death `new` cov50 0.60 -> 0.63, away from target (PART D).
  * GROWTH_WINDOW_WEIGHTS, DAMP, LEVEL_LOGSD, GROWTH_SD, GROWTH_DF, RW_SD,
    REGIME_SHIFT_SD, REGIME_DF (off), K_DAY_DEATHS, DEATH_LAG_DAYS,
    DEATH_CASE_NOISE_SHARE, MISS_*, DUMP_*, RHO_ADJ 1.000 all held; see each entry.

THE BANDS ARE STILL NOT TRIMMED, FOR THE FOURTH ROUND RUNNING.
  `new` cov50 runs 0.62 (cases) / 0.60 (deaths) against a 0.50 target in the
  backtest, and 0.67 / 0.65 over 66 closed windows of the shipped record
  (numbers_priorcheck_2026-12-08.json).  The denominator for a coverage statistic is
  the 22 ORIGINS, not the 88 origin-horizon points, because the four horizons of one
  origin share the same level draw, the same regime draw and the same realised
  weeks: SE = sqrt(.25/22) = 0.107, so case cov50 0.62 is 1.1 SE from target.
  Meanwhile BOTH cumulative cov90 readings are at or under target (0.89 cases, 0.88
  deaths, against 0.90) and they are the binding constraint -- any trim large enough
  to move cov50 breaks them.  And the live regime is not a calm one: the only
  published forward-looking assessment of this outbreak (CDC CFA, still dated
  2026-11-02 at this cutoff) rates a very large sustained outbreak the most likely
  course through January 2027, with moderate confidence, and warns that stabilisation
  in reported cases "may not reflect a true decline".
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
    # 10-day windows are excluded entirely -- this round the 7-day fit reads x1.595 per
    # week (t +2.05) off seven points, which is within-week shape, not a trend.
    # HELD.  Backtest PART E: this set gives case MAE 0.2085 against 0.2068
    # (with_70_84), 0.2090 (equal_5), 0.2111 (medium_only) and 0.2627 (short_weighted),
    # and case bias -0.0062 against -0.0101 / -0.0051 / -0.0034 / -0.0029.
    GROWTH_WINDOW_WEIGHTS={14: 0.12, 21: 0.12, 28: 0.12, 35: 0.16,
                           42: 0.16, 49: 0.16, 56: 0.16},

    # Shrinkage of the fitted blend toward the naive persistence baseline (r = 0).
    # 0 = pure fitted trend, 1 = pure persistence.  [BT] -- set at the case-bias
    # zero-crossing of the rolling-origin backtest, re-measured this round in the
    # REPORT_LAG = 3 frame: bias -0.0647 at w = 0, -0.0294 at 0.30, -0.0121 at 0.45,
    # -0.0062 at 0.50, -0.0004 at 0.55, +0.0056 at 0.60, +0.0172 at 0.70, +0.0522 at
    # w = 1.0.  The crossing is at 0.553, so 0.50 -> 0.55.  Case MAE improves too
    # (0.2085 -> 0.2064).  The PLATEAU-only origins would want more persistence still
    # (plateau case bias +0.0362 at w = 0.50, +0.0333 at 0.55, i.e. the crossing is
    # above 1.0 there); the whole-horizon all-origin crossing is taken, as at every
    # previous round, and the difference is worth ~2 % at +4 -- well inside the bands.
    GROWTH_PERSISTENCE_WEIGHT=0.55,

    # Weekly damping of the (drawn) growth rate, symmetric so a drawn rebound damps too.
    # Deceleration is applied to the RATE, never imposed on the LEVEL -- the published
    # rolling-origin evaluation of this outbreak found the saturating Gompertz curve the
    # worst-calibrated candidate at every horizon.  HELD.
    DAMP=0.85,

    # --- central level ------------------------------------------------------------
    # Trailing-window mean daily CASE rates, each re-centred from its own midpoint to
    # the anchor at r0, then averaged with these weights.  7/14/21 are whole numbers of
    # weeks back from the anchor, so each is day-of-week complete whatever weekday the
    # anchor falls on.
    # HELD, AND IT MATTERS MORE THAN USUAL.  Live the ladder is INVERTED relative to
    # last round -- 62.86 (7 d), 66.93 (14 d), 65.81 (21 d), 65.64 (28 d) -- so the
    # candidate sets span L0_raw 62.86 (7-only) to 66.93 (14-only), 6.5 %, against
    # 3.0 % last round.  The backtest separates the column by only 4 % of MAE and
    # 0.002 of case bias (PART D), so the decision is made by diag block P instead: a
    # weekly total that dips >= 4 % below its own trailing four-week mean is followed
    # by a week at ~1.03-1.04x THE DIP (n = 49, median 1.042), not by a reversion to
    # the mean.  The live dip is 4.92 %.  Recency is therefore kept; 7-only is still
    # refused because the 7-day window is not reliably the best single window.
    LEVEL_WINDOW_WEIGHTS={7: 0.50, 14: 0.30, 21: 0.20},

    # --- death level --------------------------------------------------------------
    # "direct": rho = (weighted trailing DEATH rate) / (weighted trailing CASE rate),
    # both over DEATH_LEVEL_WINDOW_WEIGHTS -- the re-centring factor cancels exactly.
    # "ratio" : rho = weighted trailing deaths/cases ratio over RATIO_WINDOW_WEIGHTS.
    DEATH_LEVEL_MODE="direct",
    RATIO_WINDOW_WEIGHTS={7: 0.20, 14: 0.30, 21: 0.30, 28: 0.20},

    # The death LEVEL is smoothed over its own window set, separate from the case level.
    # HELD -- AND THIS ROUND IT IS THE SINGLE MOST CONSEQUENTIAL JUDGMENT CALL IN THE
    # FILE.  Live it decides rho: {7:1.0} 0.6273, {7:.4,14:.35,21:.25} 0.5807, THIS
    # SET 0.5765, equal-4 0.5690, {14:1.0} 0.5559 -- a 12.8 % span worth ~20 deaths a
    # week at +1.  The two measurements disagree, as they did last round, and in the
    # same directions:
    #   - whole-model rolling origin (backtest PART A4) prefers recency: death bias
    #     +0.0095 / MAE 0.2500 at {7:1.0}, +0.0152 / 0.2573 at {7:.4,14:.35,21:.25},
    #     +0.0175 / 0.2601 here, +0.0208 / 0.2633 at equal-4 -- a 5 % MAE spread;
    #   - the DIRECT ratio-prediction measurement (rhocheck PART A) prefers smoothing
    #     by more: 1-week ratio MAE 0.03556 at {7:1.0} even at its own best shrinkage
    #     (s = 0.5), against 0.03289 at {7:.4,...}, 0.03223 at {7:.30,...}, 0.03210 at
    #     equal-4 and 0.03230 at {14:1.0}; the 4-week figures rank the same way
    #     (0.02816 against 0.0242-0.0246).  An 11 % spread.
    # The direct measurement isolates the question being decided and is the larger
    # effect, so it wins, as it has at every previous round.  THE PRICE IS STATED
    # RATHER THAN HIDDEN: if the 0.6273 week is the new level and not an excursion,
    # this set under-forecasts deaths by ~8 %.  Diag block O is the reason it is
    # treated as partly an excursion: a ONE-week |z| >= 2.0 d/c excursion persists only
    # 0.23 (mean) / 0.33 (median) into the next week, while a FORTNIGHT |z| >= 1.0 one
    # persists 0.68 / 0.70 -- and the live reading is a one-week z of +3.94 sitting on
    # a fortnight z of only +1.42.  [BT]
    DEATH_LEVEL_WINDOW_WEIGHTS={7: 0.35, 14: 0.30, 21: 0.20, 28: 0.15},

    # Shrink the short-weighted rho toward the ratio measured over a long trailing
    # window, which no single week can dominate:
    #   rho_raw = (1 - RHO_SHRINK_LONG) * rho_short + RHO_SHRINK_LONG * rho_long
    RHO_LONG_WINDOW=42,       # [BT] live rho_long = 1491/2794 = 0.53364.
    RHO_SHRINK_LONG=0.05,     # [BT] HELD.  Both measurements want it near zero: the
                              # whole-model death bias is monotone in it (+0.0154 at
                              # s = 0, +0.0175 at 0.05, +0.0239 at 0.20, +0.0607 at
                              # s = 1; backtest PART A5) and rhocheck's optimum is
                              # s = 0.0 for every smoothed set.  A token 0.05 is kept
                              # as a four-week stabiliser; it moves rho 0.5787 ->
                              # 0.5765, i.e. 0.4 %.

    RHO_ADJ=1.000,            # [BT] residual LEVEL correction on the death level.
                              # Still NOT used.  rhodrift PART D: RHO_ADJ 1.02 would
                              # buy 0.020 of all-origin death bias, but the DRIFT
                              # parameter buys the same centring while keeping the
                              # correction proportional to horizon, which is what the
                              # evidence actually describes (a trend in d/c, not a
                              # level offset).
    RHO_BETA=+0.008,          # relative drift of rho per week (fat-tailed, both signs).
                              # +0.004 -> +0.008.  EVERY direct measurement of the
                              # death-minus-case growth differential is now positive,
                              # and the medium-window ones are significant for the
                              # first time (rhodrift A):
                              #   OLS on log weekly d/c: x1.0289/wk over 6 weeks
                              #   (t +1.44), x1.0204 over 8 (t +1.62), x1.0208 over 10
                              #   (t +2.47), x1.0156 over 12 (t +2.54), x1.0128 over
                              #   14 (t +2.76), x1.0017 over 18 (t +0.44);
                              #   QP death-minus-case differential, GROWTH_WINDOW
                              #   weighted: +0.0079725/day = x1.0574/week (it was
                              #   NEGATIVE, -0.000352/day, one round ago);
                              #   the trailing d/c ladder itself rises monotonically
                              #   from 0.5182 (70 d) to 0.6273 (7 d).
                              # The whole-model all-origin death-bias crossing is at
                              # +0.0107 (+0.0171 at 0.004, +0.0071 at 0.008, +0.0020
                              # at 0.010, -0.0029 at 0.012; rhodrift PART B), and the
                              # plateau-origin crossing is near -0.002 (PART B2).
                              # +0.008 sits between the two backtest crossings and
                              # well below every direct measurement.  Worth ~3.3 % of
                              # the death level at +4, about 8 deaths in that week.
                              # CORROBORATION FROM OUTSIDE THE SERIES, USED ONLY TO
                              # KEEP THE SIGN POSITIVE, NEVER TO SIZE IT: the ECDC
                              # province cuts of 2026-11-26 and 2026-12-03 give
                              # Nord-Kivu 54 % of the week's new confirmed cases at
                              # d/c 0.648 against Ituri's 0.494, up from 49.5 % at
                              # 0.609 the week before -- a mix shift that raises the
                              # national ratio mechanically.
    RHO_SLOPE_SD=0.050,       # [BT] sd of that weekly relative drift -- the
                              # DEATH-SPECIFIC COMPOUNDING width, which acts on the
                              # death CUMULATIVE bands and nowhere else.
                              # 0.042 -> 0.050.  Deaths cumulative cov90 is again the
                              # one reading genuinely under target (0.88 overall,
                              # 0.91/0.90/0.85/0.84 by horizon, against 0.90);
                              # widthcheck PART B lifts it to 0.89 with case bands and
                              # the death `new` middle unchanged.  It is also the
                              # honest response to a z = +3.94 week: where the ratio
                              # goes next is genuinely less certain than it was.
    RHO_EPS_SD=0.075,         # [BT] per-window ratio noise.  MEASURED: the residual
                              # log-sd of the weekly d/c series about its own fitted
                              # trend is 0.0828 (6 wk), 0.0811 (8), 0.0759 (10),
                              # 0.0731 (12), 0.0697 (14), 0.0847 (18) -- middle 0.075,
                              # where the same measurement gave ~0.070 a round ago.
                              # 0.070 -> 0.075.  Costs ~0.02 of death `new` cov50,
                              # which is 0.2 SE at 22 origins.
    RHO_EPS_DF=4.0,           # [BT] Student-t df for that per-window ratio noise.  The
                              # death PIT histogram's decile-10 bulge is occasional
                              # large UNDER-prediction, which a fat upper tail repairs
                              # without over-widening the middle.  HELD.
    RHO_MIN=0.25, RHO_MAX=0.85,   # GUARDS, NOT A FORECAST.  0.80 -> 0.85: rho is now
                              # 0.5765 and drifts up on most paths, so the old clip
                              # would have truncated the upper death band inside the
                              # 90 % interval at +3/+4 rather than only catching
                              # runaway draws.  The weekly reported d/c has already
                              # printed 0.6273.  Binds on no backtest origin.
    DEATH_LAG_DAYS=0,         # [BT] diag L: corr(log 7-day cases, log 7-day deaths)
                              # peaks at lag 0 (0.917) and falls monotonically to
                              # 0.342 at lag 14.  In a sitrep ledger deaths and cases
                              # are posted together.  HELD.
    DEATH_CASE_NOISE_SHARE=0.85,   # how strongly deaths track the REALISED noisy case
                              # count within a window.  HELD.

    # --- stochastic structure -----------------------------------------------------
    LEVEL_LOGSD=0.065,        # anchor-level uncertainty, shared across all four windows
                              # AND both metrics -- the same object as REGIME_SHIFT_SD;
                              # the quadrature total sqrt(.065^2+.095^2) = 0.115 is what
                              # the cumulative bands see.  HELD.
    GROWTH_SD=0.021,          # [BT] sd of the per-path growth rate, Student-t(5) tails.
                              # HELD.  Backtest PART C: 0.020 -> 0.025 -> 0.030 moves
                              # case `new` cov50 0.59 -> 0.70 -> 0.76 and cumulative
                              # cov90 0.88/0.87 -> 0.93/0.90 -> 0.95/0.93.  The two
                              # targets pull opposite ways and 0.021 is the standing
                              # compromise; nothing this round moved it.
    GROWTH_DF=5.0,
    RW_SD=0.0145,             # random walk on log intensity, per day.  HELD.
    REGIME_SHIFT_SD=0.095,    # [BT] one persistent step per path, shared by all windows
                              # AND both metrics -- the ACROSS-HORIZON DEPENDENCE term,
                              # so it widens CUMULATIVE without touching the per-window
                              # `new` bands.  HELD: widthcheck PART D moves it 0.085 ->
                              # 0.105 and cumulative cov90 stays 0.89/0.87-0.88
                              # throughout, i.e. the surface is flat at 22 origins.
    REGIME_DF=None,           # Student-t df for the shared regime step (None = normal).
                              # Built and scored in rounds 2026-11-17 and 2026-12-01 at
                              # df 3/4/6 and sd 0.095-0.140; it changed all-origin
                              # cumulative cov90 by 0.00 every time.  Kept as a
                              # documented, tested-and-rejected option.

    WIN_SHOCK_SD=0.122,       # [BT] per-window reporting shock, shared by cases and
                              # deaths (they come out of the same sitrep), independent
                              # across windows.  HELD, ALTHOUGH THE `+1` BRIDGE IS BACK.
                              # In round 2026-11-24 a 9-day bridge was the reason to
                              # hold this term high.  The difference now is that the
                              # backtest RUNS IN the bridge frame (REPORT_LAG = 3,
                              # Saturday anchors, 8-day `+1`) and says `+1` is the
                              # best-calibrated horizon there: case `new` cov50 0.55 /
                              # cov90 0.91 at +1 against 0.76 / 0.95 at +2.  Raising to
                              # 0.128 pushes death `new` cov50 0.60 -> 0.63, away from
                              # target (widthcheck PART D).  The bridge's extra
                              # reporting day is handled where it belongs -- in the
                              # window length, which the simulator carries exactly.
    K_DAY_CASES=29.0,         # MEASURED, NOT CHOSEN (diag G).  Daily-increment NegBin k
                              # over trailing windows: 61.5 (14 d), 22.8 (21 d), 29.0
                              # (28 d), 29.9 (42 d), 29.8 (56 d).  27 -> 29, the middle
                              # of the 28/42/56 cluster.  (The 14-day 61.5 is a quiet
                              # fortnight and the 21-day 22.8 the ragged one; the
                              # cluster is the stable reading.)
    K_DAY_DEATHS=62.0,        # ALSO MEASURED (diag G): 52.8 (14 d), 47.5 (21 d), 65.2
                              # (28 d), 62.4 (42 d), 71.0 (56 d).  62 is the middle of
                              # the current column, exactly as last round.  HELD.

    # --- reporting artefacts ------------------------------------------------------
    # Probability that a horizon DATE carries no sitrep, so the reported cumulative on
    # that date is the previous day's figure and the missed days are picked up by the
    # next window.  All four horizon dates are Sundays.
    MISS_PROB=0.05,           # HELD.  11 whole-row gaps in 206 days, only ONE since
                              # 2026-09-01 (2026-11-02), no metric-level blanks left in
                              # the file, and all 12 Sundays in the last 90 days carry
                              # both metrics (diag I).
    MISS_2DAY_SHARE=0.25,

    # --- the year-end reporting window --------------------------------------------
    # NEW THIS ROUND, AND NOT CALIBRATED BY ANYTHING.  The `+3` window ends on
    # 2026-12-27 and the `+4` window covers 2026-12-28 .. 2027-01-03, so Christmas
    # falls inside +3 and New Year inside +4.  THE SERIES BEGINS 2026-05-14 AND
    # THEREFORE CONTAINS NO PREVIOUS YEAR-END: there is no in-repo evidence with which
    # to size a holiday effect, and none is invented.  Consequently:
    #   - NO holiday effect is put into the LEVEL.  The medians are not moved down for
    #     Christmas or New Year, because nothing measurable says they should be.
    #   - A modest extra REPORTING-SCHEDULE uncertainty IS put into those two windows:
    #     the chance that the horizon-date sitrep is missing is doubled, and the
    #     per-window reporting shock is widened in quadrature.  Both are pure
    #     uncertainty; the missed-report mechanism conserves counts (whatever one
    #     window loses, the next gains), so it moves the `+3` median by ~4 cases and
    #     leaves `+4` essentially unchanged.
    # These two parameters are inert at every backtest origin (all are before
    # 2026-12-24), so NO SCORE IN ANY SWEEP IS AFFECTED BY THEM.  They are a declared
    # judgment call, sized small deliberately.
    HOLIDAY_FROM="2026-12-24",
    HOLIDAY_TO="2027-01-04",
    HOLIDAY_MISS_PROB=0.10,          # vs MISS_PROB 0.05 on an ordinary Sunday
    HOLIDAY_WIN_SHOCK_EXTRA=0.030,   # added in quadrature to WIN_SHOCK_SD on those
                                     # windows: sqrt(.122^2+.030^2) = 0.1256, +3 %.

    # Bulk reclassification hazard: one event in the 206-day record (2026-07-22: +369
    # cases / +236 deaths against a trailing median of 63/day, x5.9), discounted
    # because 136 dump-free days have now followed.  Median size and the within-step
    # death share come from the 2026-07-22 step itself (236/369 = 0.640).  HELD -- and
    # ECDC's standing note that DRC figures are "under continuous review and
    # harmonisation" is the live reason to keep it rather than retire it.
    DUMP_HAZARD_PER_DAY=0.0040,
    DUMP_MEDIAN_CASES=250.0,
    DUMP_LOGSD=0.55,
    DUMP_DEATH_SHARE=0.60,

    # --- simulation ---------------------------------------------------------------
    N_PATHS=200_000,
    SEED=20261208,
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
def holiday_mask(horizons, P):
    """1.0 for each horizon whose DATE falls in the declared year-end window.

    Inert unless HOLIDAY_FROM/HOLIDAY_TO are set and a horizon lands inside them, so
    every backtest origin in this round (all before 2026-12-24) scores exactly the
    same with or without the holiday parameters.
    """
    a, b = P.get("HOLIDAY_FROM"), P.get("HOLIDAY_TO")
    if not a or not b:
        return np.zeros(len(horizons))
    a = datetime.date.fromisoformat(a) if isinstance(a, str) else a
    b = datetime.date.fromisoformat(b) if isinstance(b, str) else b
    return np.array([1.0 if a <= h <= b else 0.0 for h in horizons])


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
                     (hol * float(P.get("HOLIDAY_WIN_SHOCK_EXTRA", 0.0))) ** 2)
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
