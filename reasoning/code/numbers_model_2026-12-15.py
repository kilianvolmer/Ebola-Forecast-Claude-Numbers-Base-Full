#!/usr/bin/env python3
"""Shared estimator + simulator for the DRC confirmed case/death numbers forecast.

Round 2026-12-15.  Imported identically by

  numbers_forecast_2026-12-15.py    (the shipped forecast)
  numbers_backtest_2026-12-15.py    (rolling-origin calibration + the baselines)
  numbers_widthcheck_2026-12-15.py  (counting noise, ratio widths, candidate sets)
  numbers_rhodrift_2026-12-15.py / numbers_rhocheck_2026-12-15.py
  numbers_confirm_2026-12-15.py / numbers_trace_2026-12-15.py / numbers_validate_2026-12-15.py

so the backtest scores exactly the procedure that ships.

Reads nothing but data/processed/DRC_numerical_data_daily.csv.
Every judgment call is a named entry in PARAMS with the evidence it rests on beside it.

THE FRAME IS THE SAME BRIDGE AS LAST ROUND.  The feed reaches 2026-12-12, a SATURDAY,
three days behind the 2026-12-15 forecast date, so `+1` is 2026-12-13 .. 2026-12-20 --
EIGHT days -- while +2..+4 are plain Sunday weeks.  days_from_anchor 8/15/22/29.
Every backtest, sweep and confirmation runs at REPORT_LAG = 3 on Tuesday origins,
which reproduces that frame exactly (23 origins, Saturday anchors, 8-day bridges).
Because the frame is unchanged, the scores here ARE comparable with round 2026-12-08's,
and one more origin (2026-12-01) has entered the window.

WHAT THE SERIES DID THIS WEEK.
  * CASES: the plateau held.  The anchor-aligned weekly total is 452 against 440 the
    week before and a mean of 467.5 +- 26.5 over the eleven plateau weeks since
    2026-10-03 (z = -0.59).  Trailing per-day rates 64.57 (7 d), 63.71 (14), 66.14
    (21), 65.50 (28) -- the candidate level sets now span only 63.71 .. 64.98, a 2.0 %
    spread, against 6.5 % a round ago.  No QP growth window from 14 to 84 days
    reaches |t| = 1.4.
  * DEATHS: last round's one-week death:case excursion did NOT revert.  The weekly
    d/c ran 0.4950 -> 0.6273 -> 0.5885, so the FORTNIGHT ratio is 0.6079, z = +3.26
    against its own eight-week baseline, while the single anchor week is only
    z = +1.22.  THIS IS THE MIRROR IMAGE OF LAST ROUND (one-week z +3.94 on a
    fortnight z of +1.42), and diag block O says it matters which way round it is:
    a ONE-week |z| >= 2.0 excursion persists 0.39 (mean) / 0.58 (median) into the
    next week, a FORTNIGHT |z| >= 2.0 one persists 1.06 / 1.30.  The excursion has
    turned out to be the persistent kind, and the estimator read that on its own --
    rho moved 0.5765 -> 0.5837 with no parameter change.

CHANGES FROM ROUND 2026-12-08 -- SEVEN, FOUR OF THEM MEASURED.

  * GROWTH_PERSISTENCE_WEIGHT 0.55 -> 0.54.  THE SAME RULE AS EVERY PREVIOUS ROUND:
    the case-bias zero-crossing of the rolling-origin backtest in this round's frame
    (23 origins, REPORT_LAG = 3) -- bias -0.0584 at w = 0, -0.0259 at 0.30, -0.0095 at
    0.45, -0.0040 at 0.50, +0.0015 at 0.55, +0.0069 at 0.60, +0.0501 at w = 1.0.  The
    crossing is at 0.5364.  Live this is worth ~0.1 % on the +4 weekly total; the
    parameter is reported because the rule is the rule, not because it moves anything.
  * RHO_BETA +0.008 -> +0.012.  The relative weekly drift of rho.  Direct measurement
    (rhodrift A2, OLS on log weekly d/c): x1.0388/week over 6 weeks (t +2.09),
    x1.0177 over 8, x1.0181 over 10 (t +2.24), x1.0174 over 12 (t +2.81), x1.0143
    over 14 (t +3.03), x1.0054 over 18 (t +1.41) -- positive at every window and
    significant at 10-14 weeks for the second round running.  The QP death-minus-case
    differential over the GROWTH_WINDOW set is +0.003352/day = x1.0237/week.  The
    whole-model death-bias crossings are +0.0162 (all 23 origins) and +0.0067 (the
    13 origins from 2026-09-08), so +0.012 is essentially their midpoint (+0.0115)
    and sits BELOW every medium-window direct measurement.  COUNTER-EVIDENCE,
    PUBLISHED NOT HIDDEN: on the 10 origins from 2026-09-29 the death bias is still
    +0.061 at +0.012 (and the case bias +0.034 there, so the death-specific part is
    +0.027), i.e. that subset would want more.  Worth ~5 % of the death level at +4,
    about 13 deaths in that week.
  * K_DAY_CASES 29 -> 30 and K_DAY_DEATHS 62 -> 34.  BOTH MEASURED, NOT CHOSEN
    (diag G).  Daily-increment negative-binomial k over trailing windows is now
    35.1 (14 d), 52.0 (21), 25.6 (28), 32.3 (42), 29.7 (56) for cases and 24.1, 29.1,
    30.6, 34.1, 49.0 for deaths; the middle of the stable 28/42/56 cluster is 29.7 and
    34.1.  The death reading has roughly halved because the daily death increments
    have become genuinely more ragged.  WIDTHCHECK PART A SHOWS IT IS IMMATERIAL:
    kD 62 / 45 / 34 / 28 all give death `new` cov50 0.59-0.62 and cov90 0.94, and
    death bias within 0.001, because in this model deaths inherit the case counting
    noise and the ratio noise as well, and those dominate.  The measured value is
    taken anyway, because it is a measurement.
  * RHO_MAX 0.85 -> 0.95.  A GUARD, NOT A FORECAST.  rho is now 0.5837 and drifts up
    at 1.2 %/week, so the central +4 ratio is 0.613 and the upper tail of the
    simulated ratio path reaches the old clip -- which would have truncated the upper
    death band INSIDE the published 90 % interval at +3/+4 instead of only catching
    runaway draws.  0.95 restores the guard to its job.  It binds on no backtest
    origin (rho was 0.50-0.55 throughout the backtest window).  The simulator now
    reports the realised clip fractions so the guard can be audited.
  * REGIME_SHIFT_SD 0.095 -> 0.105.  The one persistent step per path, shared by all
    four windows AND both metrics -- the across-horizon dependence term, which widens
    CUMULATIVE without touching the per-window `new` bands.  Two reasons, both stated:
    (i) cases cumulative cov90 is 0.88 against a 0.90 target and REG 0.105 lifts it to
    0.90/0.91 with `new` cov50 unchanged at 0.67/0.62 (widthcheck PART D) -- a weak
    gradient, 0.3 SE at 23 origins, but it is the binding constraint and the sign is
    right; (ii) WHO stated on 2026-12-07/08, at the population level, that escalating
    armed conflict in eastern DRC is expected to drive a resurgence in areas that had
    been brought under control, with 18 health facilities closed in one Ituri area and
    supply movement blocked for about two weeks.  That is precisely a PERSISTENT
    regime risk -- in either direction, since the same disruption can suppress
    reported counts as easily as raise them -- and it belongs in this term rather than
    in the median.
  * THE YEAR-END WINDOW MOVES, AND ITS SHOCK TERM NOW COVERS THE CATCH-UP WEEK.
    Christmas now sits inside `+2` (2026-12-21 .. 12-27) and New Year inside `+3`
    (12-28 .. 2027-01-03); `+4` (01-04 .. 01-10) is the first week after it.  The
    doubled missed-sitrep probability still applies only to horizon dates inside
    HOLIDAY_FROM..HOLIDAY_TO (12-27 and 01-03), but the per-window reporting shock
    extra now applies out to HOLIDAY_SHOCK_TO = 2027-01-10, because a catch-up week
    is as irregular as the weeks it catches up for.  HOLIDAY_WIN_SHOCK_EXTRA
    0.030 -> 0.045 (two windows inside the holiday instead of one, and a documented
    access/reporting disruption on top of it).  STILL NO HOLIDAY EFFECT IN THE LEVEL:
    the series begins 2026-05-14 and contains no previous year-end, so there is no
    in-repo evidence with which to size one, and none is invented.

WHAT IS HELD, AND WHY.
  * LEVEL_WINDOW_WEIGHTS {7:.50, 14:.30, 21:.20}.  Live the candidate sets span only
    63.71 (14-only) to 64.98 (equal-4), 2.0 %, and the backtest separates the whole
    column by 0.002 of case bias and 4 % of MAE (PART D).  Nothing to decide.
  * DEATH_LEVEL_WINDOW_WEIGHTS {7:.35,.30,.20,.15}.  The two measurements disagree in
    the usual directions but the live spread has collapsed from 12.8 % to 4.6 %:
    {7:1.0} 0.5885, this set 0.5857, equal-4 0.5810, {14:1.0} 0.6076.  The DIRECT
    ratio-prediction measurement (rhocheck A) again prefers smoothing -- 1-week ratio
    MAE 0.0328 here against 0.0360 for {7:1.0} at its own best shrinkage -- and the
    whole model again prefers recency (death bias +0.0176 at {7:1.0} against +0.0250
    here).  The smoothed set is kept, as at every previous round.  NOTE WHICH WAY THE
    PRICE RUNS THIS ROUND: the 14-day window is the HIGHEST reading, so the smoothed
    set is BELOW both short windows, not above them.
  * RHO_SHRINK_LONG 0.05.  Both measurements want it at 0 (whole-model death bias
    +0.0230 at s = 0 against +0.0250 at 0.05; rhocheck optimum s = 0 for every
    smoothed set), and it is kept anyway as a four-week stabiliser against exactly the
    kind of one-week excursion the series printed on 2026-12-05.  It is worth 0.35 %
    of the death level (rho 0.5857 -> 0.5837), about one death a week at `+1`.
  * RHO_EPS_SD 0.075.  RE-MEASURED AND UNCHANGED: the residual log-sd of the weekly
    d/c series about its own fitted trend is 0.0760 (6 wk), 0.0790 (8), 0.0728 (10),
    0.0736 (12), 0.0708 (14), 0.0843 (18) -- middle 0.0748.
  * RHO_SLOPE_SD 0.050.  Deaths cumulative cov90 has come back to target (0.90, and
    0.91/0.91/0.90/0.85 by horizon) after last round's lift, so the term that fixed it
    is left where it is.  widthcheck PART B: 0.058 would push death `new` cov50 to
    0.63, further from the 0.50 target.
  * WIN_SHOCK_SD 0.122, GROWTH_SD 0.021, GROWTH_DF 5, RW_SD 0.0145, LEVEL_LOGSD 0.065,
    REGIME_DF (off), GROWTH_WINDOW_WEIGHTS, DAMP, RHO_ADJ 1.000, DEATH_LAG_DAYS 0,
    DEATH_CASE_NOISE_SHARE, MISS_*, DUMP_* all held; see each entry.

THE BANDS ARE STILL NOT TRIMMED, FOR THE FIFTH ROUND RUNNING.
  `new` cov50 runs 0.66 (cases) / 0.60 (deaths) against a 0.50 target in the backtest,
  and 0.69 / 0.64 over 70 closed windows of the shipped record
  (numbers_priorcheck_2026-12-15.json).  The denominator for a coverage statistic is
  the 23 ORIGINS, not the 90 origin-horizon points, because the four horizons of one
  origin share the same level draw, the same regime draw and the same realised weeks:
  SE = sqrt(.25/23) = 0.104, so case cov50 0.66 is 1.5 SE from target and death cov50
  0.60 is 1.0 SE.  Meanwhile BOTH cumulative cov90 readings sit at or under target
  (0.88 cases, 0.90 deaths) and they are the binding constraint -- any trim large
  enough to move cov50 breaks them.  And the live regime is not a calm one: the only
  published forward-looking assessment of this outbreak (CDC CFA, still dated
  2026-11-02 at this cutoff) rates a very large sustained outbreak the most likely
  course through January 2027, and WHO warned on 2026-12-07/08 that armed conflict in
  eastern DRC is expected to drive a resurgence in areas previously under control.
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
    GROWTH_PERSISTENCE_WEIGHT=0.54,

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
    RHO_BETA=+0.012,          # relative drift of rho per week (fat-tailed, both signs).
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
    RHO_MIN=0.25, RHO_MAX=0.95,   # GUARDS, NOT A FORECAST.  0.80 -> 0.85: rho is now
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
    REGIME_SHIFT_SD=0.105,    # [BT] one persistent step per path, shared by all windows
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
    K_DAY_CASES=30.0,         # MEASURED, NOT CHOSEN (diag G).  Daily-increment NegBin k
                              # over trailing windows: 61.5 (14 d), 22.8 (21 d), 29.0
                              # (28 d), 29.9 (42 d), 29.8 (56 d).  27 -> 29, the middle
                              # of the 28/42/56 cluster.  (The 14-day 61.5 is a quiet
                              # fortnight and the 21-day 22.8 the ragged one; the
                              # cluster is the stable reading.)
    K_DAY_DEATHS=34.0,        # ALSO MEASURED (diag G): 52.8 (14 d), 47.5 (21 d), 65.2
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
    HOLIDAY_SHOCK_TO="2027-01-10",   # the window-shock extra runs one week LONGER
                                     # than the missed-sitrep doubling, so that the
                                     # post-holiday CATCH-UP week (+4, 01-04..01-10)
                                     # carries it too.  A catch-up week is as
                                     # irregular as the weeks it catches up for.
    HOLIDAY_MISS_PROB=0.10,          # vs MISS_PROB 0.05 on an ordinary Sunday.
                                     # Applies to +2 (12-27) and +3 (01-03) only.
    HOLIDAY_WIN_SHOCK_EXTRA=0.045,   # added in quadrature to WIN_SHOCK_SD on the
                                     # shock window: sqrt(.122^2+.045^2) = 0.1300,
                                     # i.e. +6.6 % of band width at +2, +3 and +4.
                                     # 0.030 -> 0.045 because TWO windows now sit
                                     # inside the holiday instead of one, and
                                     # because WHO reported on 2026-12-07/08 that
                                     # conflict has closed health facilities and
                                     # blocked supply movement in Ituri, which is a
                                     # reporting-schedule risk on top of the
                                     # calendar one.  UNCERTAINTY ONLY; the medians
                                     # are not moved.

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
    SEED=20261215,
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
