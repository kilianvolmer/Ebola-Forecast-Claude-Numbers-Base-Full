# DRC — reported confirmed case & death numbers forecast
## Round 2026-12-08 (2026 Bundibugyo virus disease outbreak)

**Deliverable** `forecasts/numbers/2026-12-08_full.csv` — 16 rows, `country = DRC`,
`metric ∈ {cases, deaths}`, `type ∈ {new, cumulative}`, `horizon ∈ {+1…+4}`, median plus
central 10 %…90 % intervals.

**Frame** `forecast_date` 2026-12-08 · information cutoff 2026-12-08T13:00Z ·
`anchor_date` **2026-12-05 (Saturday)** · anchors **12 758 confirmed cases / 6 332 confirmed
deaths** · horizons 2026-12-13 (+1), 2026-12-20 (+2), 2026-12-27 (+3), **2027-01-03 (+4)**,
`days_from_anchor` **8 / 15 / 22 / 29**. **`+1` is an eight-day bridge, not a week** (§2),
and **the `+4` window crosses the year end** (§4.5).

**Headline** (medians; `new` first, `cumulative` in brackets)

| | +1 2026-12-13 (8 d) | +2 2026-12-20 | +3 2026-12-27 | +4 2027-01-03 |
|---|---|---|---|---|
| cases `new` | **513** (90 % 360–747) | **450** (276–749) | **446** (238–846) | **449** (212–953) |
| cases `cumulative` | **13 271** (13 118–13 505) | **13 731** (13 439–14 182) | **14 188** (13 715–14 950) | **14 647** (13 961–15 826) |
| deaths `new` | **297** (189–461) | **262** (144–465) | **260** (124–528) | **262** (108–599) |
| deaths `cumulative` | **6 629** (6 521–6 793) | **6 898** (6 702–7 200) | **7 166** (6 857–7 668) | **7 436** (6 990–8 208) |

Per day the four case medians are **64.2 / 64.3 / 63.7 / 64.1**, i.e. an essentially flat
path; the `+1` total is larger only because its window is eight days long. The four death
medians are **37.1 / 37.4 / 37.1 / 37.4** per day.

This forecasts **reported confirmed counts only**. It is not a statement about true
incidence, about under-ascertainment, about where the curve turns, or about spillover.

---

## 1. Sources

### 1.1 In-repo — the only source of current-outbreak figures

| File | What it gives, and what was taken from it |
|---|---|
| `data/processed/DRC_numerical_data_daily.csv` | **The reference series and the only source of every current-outbreak count in this forecast.** 195 rows, `nom = DRC`, 2026-05-14 → **2026-12-05**. Both `national_cumulative_confirmed_cases` and `national_cumulative_confirmed_deaths` are populated on the last row: **12 758 / 6 332**. The anchor, every trailing window, every growth fit, every ratio, every dispersion estimate and every baseline come from this file and nothing else. |
| `data/processed/DRC_numerical_data_daily_metadata.json` | Provenance only — the feed mirror and its `latest_date`. No counts taken beyond confirming the last row. |
| `forecasts/numbers/2026-07-28_full.csv` … `2026-12-01_full.csv` (19 files) | The prior rounds of this task. **There is no `prior_forecasts/` mount in this session, so these in-repo CSVs are the priors.** All 19 read and scored in §6.3 by `numbers_priorcheck_2026-12-08.py`; 18 have closed windows. |
| `reasoning/2026-12-01_numbers-forecast-full.md` | The previous round's reasoning — read as a prior, not copied. Its parameter settings are the starting point that §4 then changes where this round's evidence asks for a change. |
| `data/processed/uganda/`, `outdated_INSP_reports.csv`, `README_bdbv2026_mobility_data.md` | Inspected; **not used**. Uganda is a different country (out of frame), the outdated INSP file is superseded by the daily series, and the mobility README carries no counts. |

### 1.2 Web — qualitative, programme and methodological context only, never a count

All retrieved 2026-12-08; all published at or before the 2026-12-08T13:00Z cutoff. Each was
checked **against** the in-repo series rather than used in place of it.

| Source | Date | What was taken, and how it is used |
|---|---|---|
| [ECDC — event page, 2026-EIP-00026](https://www.ecdc.europa.eu/en/public-health-events/2026-eip-00026) | retrieved 2026-12-08 | The update ladder. The newest update at the cutoff is **2026-12-03**; nothing later exists. Used to establish that no newer European surveillance cut was available. |
| [ECDC — update of 2026-12-03](https://www.ecdc.europa.eu/en/public-health-events/2026-eip-00026/2026-12-03) | published **2026-12-03**, DRC data to **2026-12-01/02** | **12 484 confirmed cases / 6 162 deaths — identical to the in-repo 2026-12-01 row.** The strongest independent corroboration available at this cutoff, four days before the anchor. Province split: Ituri 8 320/3 932 (28 of 36 zones), Nord-Kivu 3 431/1 941 (18 of 34), Haut-Uélé 586/245, Tshopo 119/37, Bas-Uélé 13/4, Nord Ubangi 10/1, Sud-Kivu 3/1, Sud Ubangi 2/1 — summing to exactly 12 484/6 162. **69 of 178 health zones** (unchanged from the 11-24 cut). **Contact follow-up 81.2 %** (85.1 % at the 11-24 cut). Standing note retained: DRC figures are "under continuous review and harmonisation". Used in §3.3, §3.5 and §5. |
| [ECDC — update of 2026-11-26](https://www.ecdc.europa.eu/en/public-health-events/2026-eip-00026/2026-11-26) | published 2026-11-26, data to 2026-11-24 | Carried forward from last round (12 021/5 904 — again the in-repo row exactly). Used **only** as the earlier endpoint of the province-increment arithmetic in §3.3. |
| [CDC CFA — scenario assessment, Ebola (Bundibugyo), DRC](https://www.cdc.gov/cfa-qualitative-assessments/php/data-research/eboladrc2026-scenarioassessment.html) | published/reviewed **2026-11-02**, counts to 2026-10-31 | **Re-fetched at this cutoff and still not updated** — still the only published forward-looking assessment covering this window. Three qualitative scenarios through January 2027: A rapid control; B multiple persistent clusters, no clear decline; C very large sustained outbreak, cases still rising. **C most likely, with moderate confidence**, several indicators consistent with B, none with A. It warns that stabilisation in reported cases "may not reflect a true decline", citing reporting lags and under-detection, and cites significant data gaps including unknown detection and isolation proportions. **It gives no quantitative case or death projection**, so there is still no external numeric forecast to compare this CSV against. Its totals (10 498/5 107 at 10-31) differ slightly from the in-repo series at that date (10 467/5 103) — a cut-date/harmonisation difference, noted and not used. |
| [IRC — "Ebola deaths in eastern DRC's grand nord Kivu region far higher than elsewhere"](https://www.rescue.org/press-release/ebola-deaths-eastern-drcs-grand-nord-kivu-region-far-higher-elsewhere) | July 2026 | Population-level context only: reported case fatality in Nord-Kivu far above Ituri's. A **July snapshot**, so it is used for **direction, never magnitude** — it is the mechanism that makes the province-mix arithmetic of §3.3 plausible, and it is one reason the ratio drift is kept non-negative (§4.2b). No figure from it enters the model. |
| [Al Jazeera / Reuters — "Africa CDC says Ebola outbreak in DR Congo still not under control"](https://www.aljazeera.com/news/2026/11/15/africa-cdc-says-ebola-outbreak-in-dr-congo-still-not-under-control) | published 2026-11-15 | Carried forward population-level response context: over 80 % of new cases arise outside contact lists and over 65 % of deaths occur in the community outside health centres; delayed detection, conflict, strained services, funding gap. Its quoted totals are rounded and are **not** used as counts. Used in §3.3 and §5. |
| WHO Disease Outbreak News (`2026-DON630`, published 2026-11-20, data to 2026-11-17) | 2026-11-20 | Searched again at this cutoff; **no newer DON exists**, and DON630 is superseded as the latest surveillance cut by the ECDC update of 2026-12-03. Its 2026-11-17 figures (11 613/5 678) match the in-repo row for that date exactly — re-recorded as a second corroboration point. |
| medRxiv 10.64898/2026.07.28.26359159v1 | preprint 2026-07-28 | Rolling-origin evaluation of short-term forecast models for **this** outbreak: the naive "recent seven-day mean increment" baseline had the best point accuracy for confirmed cases at 7/14/21 days; the saturating **Gompertz curve was the worst-calibrated candidate at every horizon**; 21 days is the recommended operational maximum. **Carried forward from previous rounds' documented reading; not re-fetched at this cutoff.** It justifies two method choices only — no saturating curve is imposed, and recency matters in the level — both of which this round's own backtest reproduces (§6.1, §6.2). |

**Safety boundary.** Only population-level surveillance figures, programme-level response
context and forecasting methodology were sought, read or used. No laboratory, diagnostic,
sample-handling, clinical-care, dosing or protocol content was searched for, opened, stored
or reproduced; where a source contains such material it was skipped and only the high-level
epidemiological finding was retained (e.g. "no vaccine or therapeutic has been approved
against this virus", which is all §5 needs).

### 1.3 Code — all under `reasoning/code/`, all executed with `python3.13`

| Script | Role | Output |
|---|---|---|
| `numbers_model_2026-12-08.py` | **The model.** Loader, frame rule, estimators, joint simulator, and the three series-only baselines. Every judgment call is a named entry in `PARAMS` with its evidence beside it. Imported *identically* by the generator, the backtest, the width study, the drift study, the confirmation, the trace and the validator, so what is scored is what ships. | — |
| `numbers_diag_2026-12-08.py` | 21 diagnostic blocks A–Q on the series alone: frame, intervals, rolling and anchor-aligned weekly totals, QP growth fits, weekly regressions, dispersion, trailing rates and ratios, artefact census, baselines, day-of-week, case→death lag, ratio z-scores, revision check, excursion persistence, dip reversion, level-set comparison. | `numbers_diag_2026-12-08.json` |
| `numbers_priorcheck_2026-12-08.py` | Scores all **19** prior rounds of this task against what the series has since reported (18 of them have at least one closed window; round 2026-12-01's single `+1` window has not closed). A window is scored only when **both** endpoints are reported dates for that metric — no interpolation enters any score. Partially-elapsed windows are reported pro-rated and excluded from every aggregate. | `numbers_priorcheck_2026-12-08.json` |
| **`numbers_widthcheck_2026-12-08.py`** | **This round's central study: how much of the death:case jump to carry, and how wide.** PART A `K_DAY` at the measured values; PART B `RHO_EPS_SD` × `RHO_SLOPE_SD`; PART C death-level set × `RHO_SHRINK_LONG` × `RHO_BETA` (60 whole-model runs, all-origin and plateau); PART D `WIN_SHOCK_SD` vs `REGIME_SHIFT_SD` with the 8-day bridge in frame; PART E the candidate sets. | `numbers_widthcheck_2026-12-08.json` |
| `numbers_rhodrift_2026-12-08.py` | Re-measures the death-minus-case growth differential three independent ways (A1–A3), then sweeps `RHO_BETA` and `RHO_ADJ` through the whole model on all and on plateau origins, and splits the death bias by origin block. | `numbers_rhodrift_2026-12-08.json` |
| `numbers_rhocheck_2026-12-08.py` | Model-free, direct measurement: which trailing window set, at which shrinkage, best predicts the d/c ratio actually realised over the next 1 and 4 weeks. | `numbers_rhocheck_2026-12-08.json` |
| `numbers_backtest_2026-12-08.py` | Rolling-origin backtest of the shipped procedure over **22 weekly origins (2026-06-30 … 2026-11-24) at `REPORT_LAG = 3`**, which reproduces this round's frame exactly (Saturday anchor, 8-day `+1`). Parts A–F sweep persistence, level sets, death-level sets, ratio shrinkage, widths, growth-window sets, dependence and report lag, and score the three baselines on identical points. | `numbers_backtest_2026-12-08.json` |
| `numbers_confirm_2026-12-08.py` | Final confirmation of the **candidate shipped set** before anything is written: like-for-like against round 2026-12-01's set in this round's frame, the death-level/shrinkage grid, **this round's six changes one at a time and together**, the final scorecard with PIT, by-horizon coverage and origin-level coverage SEs, the baselines on identical points, and **C3c, the weighted interval score against all three baselines**. | `numbers_confirm_2026-12-08.json` |
| `numbers_forecast_2026-12-08.py` | **The generator.** Writes the CSV. Every value is a quantile of the simulated joint predictive distribution; nothing is hand-entered. | `forecasts/numbers/2026-12-08_full.csv`, `numbers_params_2026-12-08.json` |
| `numbers_trace_2026-12-08.py` | The audit trail: the deterministic central path, the dependence matrix, implied band widths, scenario placement (every scenario factor **computed live from the series**, not hand-typed), the level sensitivity, and the comparison with the previous round. | `numbers_trace_2026-12-08.json` |
| `numbers_validate_2026-12-08.py` | Independent re-derivation of the frame from the series and **1 135 assertions** on the written file. | stdout: `1135 checks, 0 failures` |

---

## 2. Frame

* `forecast_date` = **2026-12-08** (pipeline runtime contract; today, UTC).
* Information cutoff = **2026-12-08T13:00Z**. Everything used was published at or before it.
* Country = **DRC** only.
* `anchor_date` = the latest date on or before the cutoff on which the DRC series reports
  either cumulative confirmed cases or deaths = **2026-12-05 (Saturday)**. Both metrics are
  present on that row, so each metric's anchor is its own value on that date:
  **cases 12 758**, **deaths 6 332**. Re-derived independently from the file by
  `numbers_validate_2026-12-08.py`, which asserts all three values, and corroborated four
  days back by the ECDC update of 2026-12-03 (12 484/6 162 at 2026-12-01 — the series row
  exactly) and eighteen days back by WHO DON630 (11 613/5 678 at 2026-11-17 — again exactly).
* Horizons = the first four Sundays strictly after `forecast_date`:

| horizon | `horizon_date` | `days_from_anchor` | `new` covers | days |
|---|---|---|---|---|
| +1 | 2026-12-13 | **8** | 2026-12-06 → 2026-12-13 inclusive | **8** |
| +2 | 2026-12-20 | 15 | 2026-12-14 → 2026-12-20 | 7 |
| +3 | 2026-12-27 | 22 | 2026-12-21 → 2026-12-27 | 7 |
| +4 | 2027-01-03 | 29 | 2026-12-28 → 2027-01-03 | 7 |

`cumulative` = the reported cumulative count on `horizon_date`.

**Two frame facts drive this round and must be stated.**

1. **`+1` is an eight-day bridge.** The feed lags the forecast date by three days and lands
   on a **Saturday**, so `+1` runs Sunday-to-Sunday-inclusive over eight days while
   +2…+4 are plain seven-day weeks. Three consequences:
   * The `+1` `new` medians are **not** comparable with last round's. Last round's `+1` of
     466 cases covered 7 days (66.57/day); this round's 513 covers 8 (64.23/day). **Per day
     the level is 3.5 % lower, not 10 % higher.** The cumulative medians on the shared
     horizon dates are the like-for-like comparison (§6.4).
   * Every backtest, sweep and confirmation re-runs at **`REPORT_LAG = 3`** rather than 2.
     The extra day of extrapolation raises all-origin case MAE from **0.1936 to 0.2085** for
     that reason alone (backtest PART A3) — not because anything got worse. **No score in §6
     is comparable with the corresponding number in the 2026-12-01 file.** The backtest
     confirms the frame it reproduces: all 22 origins have a **Saturday** anchor and an
     **8-day** `+1` bridge (`numbers_confirm_2026-12-08.json` `frames`).
   * The eight-day window covers Sunday **twice**, and Sunday is the highest reporting day
     (diag K: Sunday relative 1.0846 for cases, 0.9155 for deaths). The implied `+1`
     day-of-week factor is **1.0133 (cases) / 0.9930 (deaths)**. **No correction is applied**
     — the weekday relatives rest on 7–9 observations each (SE on a single weekday mean is
     ≈ 8 % of it), the two metrics point in opposite directions, and the effect is 1.3 % of
     a median whose 90 % interval is ±38 %. It is recorded, not used. Previous rounds
     declined a 0.9 % correction on the same grounds.
2. **The `+4` window crosses the year end** (2026-12-28 → 2027-01-03) and `+3` ends on
   2026-12-27, so Christmas sits in `+3` and New Year in `+4`. The series begins 2026-05-14
   and contains **no previous year-end**, so there is **no in-repo evidence with which to
   size a holiday effect**. §4.5 says exactly what was and was not done about it.

---

## 3. What the series says

### 3.1 Cases: the plateau holds, and the anchor week is its *low* side

Anchor-aligned (Saturday-to-Saturday) weekly confirmed-case totals
(`numbers_diag_2026-12-08.json` D):

| week ending | 10-03 | 10-10 | 10-17 | 10-24 | 10-31 | 11-07 | 11-14 | 11-21 | 11-28 | **12-05** |
|---|---|---|---|---|---|---|---|---|---|---|
| cases | 477 | 434 | 477 | 509 | 503 | 453 | 456 | 445 | 497 | **440** |
| deaths | 213 | 222 | 225 | 280 | 262 | 220 | 245 | 242 | 246 | **276** |
| d/c | .447 | .512 | .472 | .550 | .521 | .486 | .537 | .544 | .495 | **.627** |

Over these ten weeks the case mean is **469.1** with sd **27.4** (CV 5.8 %), and the anchor
week sits at z = **−1.06**. Non-overlapping four-week blocks: 10-17…11-07 mean 485.5,
11-14…12-05 mean 459.5, a block ratio of **0.946** (×0.9863/week). So the medium-term tilt
is still very slightly down, and the last four weeks are 456 → 445 → 497 → 440: noise
around a flat level, not a trend.

Trailing per-day case rates at the anchor (block H): **7 d 62.857**, 14 d 66.929,
21 d 65.810, 28 d 65.643, 35 d 65.457, 42 d 66.524, 56 d 67.500, 70 d 67.014. **This is the
mirror image of last round**, when the 7-day rate was the *highest* of the short windows;
now it is the **lowest**, 4.5 % below the 21-day. Block P records the live reading directly:
the anchor week is **4.92 % below its own trailing four-week mean** of 462.75.

The level choice therefore carries more than usual this round: the candidate sets span
`L0_raw` **62.86** (7-only, the dipped week) to **66.93** (14-only) — a **6.5 %** spread,
against 3.0 % last round — with the shipped blend at 64.67 (block P2).

### 3.2 Growth: still flat, with no window reaching |t| = 1.3

Interval-censored quasi-Poisson log-linear fits of the reported case increments, by trailing
window (block E; weekly multiplier and t-statistic), with last round's weekly multiplier
beside it:

| window | 14 d | 21 d | 28 d | 35 d | 42 d | 49 d | 56 d | 70 d | 84 d |
|---|---|---|---|---|---|---|---|---|---|
| weekly × | 0.9789 | 0.9993 | 1.0011 | 1.0015 | 0.9852 | 0.9803 | 0.9848 | 0.9958 | 1.0024 |
| t | −0.25 | −0.01 | +0.03 | +0.06 | −0.77 | −1.29 | −1.22 | −0.46 | +0.35 |
| *(round 12-01)* | *0.9483* | *1.0038* | *0.9994* | *0.9922* | *0.9831* | *0.9857* | *0.9924* | *1.0053* | *0.9932* |

**Not one window from 14 to 84 days reaches |t| = 1.3**, and the signs alternate. OLS on log
weekly totals (block F) says the same: ×0.994 over 3 weeks, ×1.000 over 4, ×1.003 over 5,
×0.988 over 6, ×0.983 over 7, ×0.988 over 8, ×0.997 over 10, ×1.003 over 12. The honest
reading is unchanged from last round: **this is a flat series with noise.**

The shipped central growth is the weighted blend of the seven fits, then shrunk 55 % toward
pure persistence (§4.1): **r₀ = −0.00066290/day = ×0.99537 per week**. That is a **0.46 %
weekly decline, damped** — smaller than last round's 0.67 % — and **the model re-aimed
itself from the data; the one parameter that moved (0.50 → 0.55) is the backtest's own
zero-crossing, not a view.**

### 3.3 Deaths: the series has done something it has not done before

**The reading.** Over the seven days ending at the anchor the weekly case total fell
497 → 440 (**−11.5 %**) while the weekly death total rose 246 → 276 (**+12.2 %**). The
weekly d/c ratio is **0.6273** — z = **+3.94** against its own eight-week baseline
(mean 0.5145, sd 0.02863), **the largest one-week d/c excursion in the record** — and the
fortnight z is **+1.42** (block M).

**It is not a one-day artefact.** The rolling 7-day ratio climbs through seven consecutive
windows: 0.4950 (ending 11-28), 0.5208, 0.5414, 0.5572, 0.5770, 0.6349, 0.6377, **0.6273**
(block C). No single day posts a death spike — the last 14 daily death increments are 22,
35, 37, 39, 35, 47, 31, 26, 40, 40, 47, 49, 31, 43, with a maximum of 49 against a trailing
mean of 36.0.

**The trailing ladder is monotone in window length for the first time** (block H):

| window | 7 d | 14 d | 21 d | 28 d | 35 d | 42 d | 56 d | 70 d |
|---|---|---|---|---|---|---|---|---|
| d/c | **0.6273** | 0.5571 | 0.5528 | 0.5490 | 0.5365 | 0.5336 | 0.5280 | 0.5182 |

Last round the same ladder sat inside a 0.507–0.529 band with no ordering. A monotone ladder
is the signature of a **sustained drift**, not a one-week spike — but the z = +3.94 top of it
is the signature of a **spike**. Both readings are real, and §4.2 splits the difference by
construction rather than by assertion.

**The province picture now AGREES with the series** — the disagreement recorded last round
has resolved. ECDC's cut of 2026-12-03 (data to 12-01) against the cut of 2026-11-26 (data
to 11-24) gives a clean seven-day province interval:

| province | cases added 11-24 → 12-01 | deaths added | d/c on the interval | share of new cases |
|---|---|---|---|---|
| Ituri | 8 320 − 8 140 = **180** | 3 932 − 3 843 = **89** | 0.494 | 38.9 % |
| Nord-Kivu | 3 431 − 3 181 = **250** | 1 941 − 1 779 = **162** | **0.648** | **54.0 %** |
| Haut-Uélé | 586 − 561 = 25 | 245 − 240 = 5 | 0.200 | 5.4 % |
| Tshopo | 119 − 111 = 8 | 37 − 35 = 2 | — | 1.7 % |
| **total** | **463** | **258** | **0.557** | 100 % |

(463 and 258 are exactly 12 484 − 12 021 and 6 162 − 5 904, so the province rows close.)
**Nord-Kivu now supplies 54 % of new confirmed cases at a d/c of 0.648, against Ituri's
0.494** — up from 49.5 % at 0.609 a week earlier, and both provinces' own ratios rose.
Sizing the mix as national d/c ≈ (1−s)·0.494 + s·0.648: s = 0.44 → 0.562, s = 0.54 → 0.577,
s = 0.60 → 0.586. **The mix arithmetic and the national series now point the same way**,
where last round they contradicted each other. The July IRC release supplies the standing
population-level mechanism (reported fatality far higher in Nord-Kivu than Ituri), and
Al Jazeera/Reuters (2026-11-15) the system-level one (over 65 % of deaths occur in the
community outside health centres; over 80 % of new cases arise outside contact lists) — a
surveillance system that finds deaths at least as readily as cases.

**This agreement is used for the SIGN of the ratio drift and never for its SIZE** (§4.2b).
The series remains the reference. One divergence is recorded: ECDC's own seven-day national
increment to 12-01 is d/c 0.557, while the series' seven days to 12-05 is 0.627 — the extra
elevation is in the four days 12-02…12-05 (274 cases, 170 deaths, d/c 0.620), which the ECDC
cut does not yet cover.

### 3.4 Dispersion — cases steadier, deaths unchanged

Daily-increment negative-binomial dispersion over trailing windows (block G), with last
round beside it:

| window | 14 d | 21 d | 28 d | 42 d | 56 d |
|---|---|---|---|---|---|
| cases k | 61.5 | 22.8 | 29.0 | 29.9 | 29.8 |
| *(round 12-01)* | *17.8* | *24.1* | *26.9* | *29.4* | *30.6* |
| deaths k | 52.8 | 47.5 | 65.2 | 62.4 | 71.0 |
| *(round 12-01)* | *52.7* | *66.9* | *71.5* | *76.5* | *63.2* |

`K_DAY_CASES` moves **27 → 29** (the middle of the stable 28/42/56 cluster; the 14-day 61.5
is a quiet fortnight and the 21-day 22.8 the ragged one) and `K_DAY_DEATHS` **holds at 62**
(the middle of its current column). Both are **measured, not chosen** (§4.3).

### 3.5 Reporting artefacts checked

* **Backlog dumps.** One bulk reclassification in the whole record: 2026-07-22 posted +369
  cases and +236 deaths against a trailing median of 63/day (×5.9). (Three much smaller
  early steps, 2026-05-28/29 and 06-04, are at 8–23/day base rates and are not treated as
  dumps.) It stays in the cumulative anchor — the anchor is the *reported* figure — but is
  excluded from every level, growth, ratio and dispersion estimate here and at every
  backtest origin. **136 dump-free days have now followed.** A forward hazard is still
  carried (§4.3); ECDC's standing note that DRC figures are "under continuous review and
  harmonisation" is the live reason to keep it rather than retire it.
* **Is the death rise itself an artefact?** It was checked as one and the check came back
  negative on every available test: no single-day step (max 49 against a 36.0 mean, where
  the 2026-07-22 dump was ×5.9), a smooth climb across seven consecutive rolling windows,
  and an independent province decomposition that attributes it to a mix shift toward
  Nord-Kivu rather than to a national reconciliation. It is therefore modelled as signal
  plus excursion (§4.2), not excluded as an artefact. **If a later harmonisation reveals it
  was a reconciliation, the death medians here will be too high — that risk is in the bands,
  which at +1 run 189–461 against a median of 297.**
* **Gaps.** 11 missing dates in 206 days; **only one since 2026-09-01** (2026-11-02, a
  whole-row gap the cumulative ledger spans as a single 2-day interval). **No metric-level
  blanks remain.** All four horizon dates are Sundays, and **all 12 Sundays in the last 90
  days carry both metrics**, so the missed-report probability stays low (§4.3).
* **Right-truncation.** None at the anchor: the series' last row carries both metrics.
* **Testing scale-up.** No step change. Health zones stayed at **69 of 178** between the
  11-24 and 12-01 ECDC cuts. Contact follow-up moved 85.1 % → **81.2 %**, inside the band it
  has oscillated in all autumn (86.0 % at 11-03, 69.8 % at 11-07, 83.1 % at 11-14, 81.6 % at
  11-16, 85.1 % at 11-24). **Neither is a change in ascertainment large enough to bend the
  reported curve inside four weeks**, and neither is built in. A *falling* follow-up
  percentage is, if anything, a mild downside risk to reported *case* counts and an upside
  risk to the share of deaths found outside contact lists; it is left in the bands, not in
  the median.
* **Revisions.** The revision check (block N) finds no retrospective edits to previously
  published rows: six probe dates spanning 10-04 → 10-31 all still carry the values earlier
  rounds recorded.
* **Day of week.** `+1` is eight days and covers Sunday twice; factor 1.0133 / 0.9930
  (block K). No correction (§2).

---

## 4. Method, and every judgment call in it

One model generates all 16 rows. Daily log-intensity paths are simulated forward from the
anchor; each path accumulates its own increments, so `cumulative` is built **on the path**
and quantiles are never added across horizons. 200 000 paths, seed 20261208.

Per path: a shared level draw, a Student-t(5) growth-rate draw damped weekly, a daily random
walk on log intensity, one shared persistent regime step, a per-window reporting shock shared
by the two metrics, negative-binomial counting noise, a death ratio that drifts and jitters
around rho, a missed-report mechanism on each horizon date, and a bulk-reclassification
hazard.

### 4.1 Central level and growth — the arithmetic

**Growth.** Seven interval-censored QP fits, weighted {14:0.12, 21:0.12, 28:0.12, 35:0.16,
42:0.16, 49:0.16, 56:0.16} (the spread of windows *is* the robustness device — no single
window is treated as the answer; 7- and 10-day windows are excluded, and this round the
7-day fit reads ×1.595 per week off seven points, which is within-week shape, not a trend):

```
r_fit = 0.12(−0.0030540) + 0.12(−0.0000987) + 0.12(+0.0001584)
      + 0.16(+0.0002097) + 0.16(−0.0021321) + 0.16(−0.0028439) + 0.16(−0.0021950)
      = −0.00036648 − 0.00001184 + 0.00001901
        + 0.00003355 − 0.00034114 − 0.00045502 − 0.00035120
      = −0.0014731 / day   (×0.98974 per week)
```

Shrunk toward naive persistence with `GROWTH_PERSISTENCE_WEIGHT = 0.55`:

```
r0 = (1 − 0.55) × (−0.0014731) = −0.00066290 / day   (×0.99537 per week)
```

*Judgment call — persistence weight 0.50 → 0.55.* **The same rule as every previous round:**
the case-bias zero-crossing of the rolling-origin backtest, re-measured in this round's
`REPORT_LAG = 3` frame (22 origins): bias −0.0647 at w = 0, −0.0294 at 0.30, −0.0121 at 0.45,
**−0.0062 at 0.50, −0.0004 at 0.55, +0.0056 at 0.60**, +0.0172 at 0.70, +0.0522 at w = 1.0.
**The crossing is at 0.553.** Case MAE improves as well (0.2085 → 0.2064). *The
counter-evidence is published rather than hidden:* on the nine **plateau** origins the model
under-predicts cases by +0.0362 at w = 0.50 and +0.0333 at 0.55, i.e. that subset would want
persistence above 1.0. The whole-horizon all-origin crossing is taken, as at every previous
round; the difference is worth ~2 % at +4, well inside the bands.
Applied forward, the rate is damped at `DAMP = 0.85` per week, **symmetrically** — a drawn
rebound damps too — and the deceleration is applied to the **rate**, never imposed on the
**level**, because the published rolling-origin evaluation of this outbreak found the
saturating Gompertz the worst-calibrated candidate at every horizon.

**Level.** Trailing-window mean daily rates, each re-centred from its own midpoint to the
anchor by exp(r₀ · W/2), then averaged with `LEVEL_WINDOW_WEIGHTS = {7:0.50, 14:0.30,
21:0.20}`:

| W | raw rate/day | re-centre ×exp(r₀·W/2) | re-centred | weight | contribution |
|---|---|---|---|---|---|
| 7 | 62.85714 | 0.9976825 | 62.71147 | 0.50 | 31.35574 |
| 14 | 66.92857 | 0.9953705 | 66.61872 | 0.30 | 19.98562 |
| 21 | 65.80952 | 0.9930637 | 65.35305 | 0.20 | 13.07061 |
| | | | | | **L₀ = 64.41196 /day** |

L₀ = 64.41196/day = **450.88 cases/week** = **515.30 over the eight-day `+1` window**.

*Judgment call — level set held, and this round it is live-material.* The candidate sets span
`L0_raw` 62.86–66.93, a **6.5 %** spread (last round 3.0 %), and the end-to-end effect is
visible: the +4 cumulative case median moves from **14 597** (7-only) to **14 649**
(shipped) to **14 711** (14-only) — a span of **0.8 %**
(`numbers_trace_2026-12-08.json` §7). The all-origin backtest separates the whole column by
only **4 %** of MAE (equal-4 0.2074, shipped 0.2085, 14-only 0.2161) and the case **bias** —
the statistic this task centres on — by **0.002** across it (PART D), so the backtest cannot
decide it. **Diag block P decides it instead**: a weekly total that dips ≥ 4 % below its own
trailing four-week mean is followed by a week at ~**1.03–1.04× the dip** (n = 49, median
1.0419), not by a reversion to the four-week mean. The live dip is **4.92 %**. So recency is
kept. Going 7-only is still refused: the 7-day window is **not reliably the best single
window** — two rounds ago and last round it was the *highest* of the four, this round the
*lowest* — which is exactly why some smoothing is kept, and the sensitivity is published
above rather than hidden.

**Deterministic central path** (`numbers_trace_2026-12-08.json` §2). With drift(k) =
r₀ · Σⱼ₌₁..ₖ 0.85^((j−1)/7) and mean daily intensity L₀·exp(drift):

| horizon | days | mean rate/day | deterministic `new` cases | simulated median |
|---|---|---|---|---|
| +1 | 8 | 64.2301 | 513.84 | **513** |
| +2 | 7 | 63.9627 | 447.74 | **450** |
| +3 | 7 | 63.7530 | 446.27 | **446** |
| +4 | 7 | 63.5754 | 445.03 | **449** |

The simulated medians exceed their deterministic centres by ~0.5 % on average (the right-skew
of the multiplicative shocks), less at `+1` (which alone has no predecessor window to inherit
a missed day from, costing it ≈ 0.9 % of a window) and less at `+3` (which carries the
year-end missed-report term, §4.5). **Nothing is added by hand; every deviation is
mechanical and is ≤ 1 % of the median.**

### 4.2 The death ratio — this round's central decision

`DEATH_LEVEL_MODE = "direct"`: rho is the quotient of the weighted trailing **death** rate
and the weighted trailing **case** rate over the *same* window set, so the re-centring
factor cancels exactly.

```
DEATH_LEVEL_WINDOW_WEIGHTS = {7:.35, 14:.30, 21:.20, 28:.15}   (held)

D0_raw = 0.35(39.42857) + 0.30(37.28571) + 0.20(36.38095) + 0.15(36.03571)
       = 13.80000 + 11.18571 + 7.27619 + 5.40536 = 37.66726 deaths/day
L0_raw = 0.35(62.85714) + 0.30(66.92857) + 0.20(65.80952) + 0.15(65.64286)
       = 22.00000 + 20.07857 + 13.16190 + 9.84643 = 65.08690 cases/day
rho_short = 37.66726 / 65.08690 = 0.578723
rho_long  = 42-day aggregate ratio = 1491 / 2794 = 0.533644
rho       = 0.95 × 0.578723 + 0.05 × 0.533644 = 0.576469
central death rate = 0.576469 × 64.41196 = 37.132/day = 259.92/week
```

#### (a) The level — the price of the midpoint is stated

The two measurements disagree again, in the same directions as last round, but **this round
the choice is worth 12.8 %** of the death forecast rather than 0.5 %:

| death-level set | live rho | whole-model death bias / MAE | direct 1-wk ratio MAE (at its own best s) |
|---|---|---|---|
| {7:1.0}, s = 0.05 | **0.6226** | **+0.0067 / 0.2487** | 0.03556 |
| {7:.4,14:.35,21:.25}, s = 0.05 | 0.5807 | +0.0118 / 0.2563 | 0.03289 |
| **{7:.35,.30,.20,.15}, s = 0.05 — shipped** | **0.5765** | **+0.0148 / 0.2591** | **≈0.0325** |
| {7:.35,…,28:.15}, s = 0.00 | 0.5787 | +0.0125 / 0.2574 | ≈0.0325 |
| {7:.35,…,28:.15}, s = 0.15 | 0.5720 | +0.0185 / 0.2629 | — |
| equal-4, s = 0.05 | 0.5690 | +0.0176 / 0.2620 | **0.03210** |
| {14:1.0}, s = 0.05 | 0.5559 | +0.0143 / 0.2597 | 0.03230 |

(`numbers_confirm_2026-12-08.json` C1; `numbers_rhocheck_2026-12-08.json` A.)

* The **whole-model rolling origin prefers recency** — {7:1.0} is best on both death bias
  (+0.0067) and death MAE (0.2487), a 4 % MAE spread end to end.
* The **direct ratio-prediction measurement prefers smoothing by more** — {7:1.0} is worst
  at 0.03556 even at its own best shrinkage (s = 0.5), against 0.0321–0.0325 for every
  smoothed set; the 4-week figures rank the same way (0.02816 against 0.0242–0.0246). An
  **11 %** spread against the whole-model's 4 %.

The direct measurement isolates the question actually being decided and is the larger
effect, so the smoothed set wins — as it has at every previous round. **The price is stated
rather than hidden: if the 0.6273 week is the new level and not an excursion, this set
under-forecasts deaths by about 8 %, i.e. ~25 deaths at `+1`.** The reason it is treated as
*partly* an excursion is diag block O, measured on 129 grid points of this series: a
**one-week** |z| ≥ 2.0 d/c excursion persists only **0.23 (mean) / 0.33 (median)** into the
next week, while a **fortnight** |z| ≥ 1.0 one persists **0.68 / 0.70**. The live reading is
a one-week z of **+3.94** sitting on a fortnight z of only **+1.42** — so it is mostly the
transient kind. The shipped rho of 0.5765 sits between the 14-day trailing reading (0.5571)
and the fortnight-implied level, carrying roughly **45 %** of the gap from the 42-day ratio
(0.5336) to the anchor week (0.6273).

`RHO_SHRINK_LONG` is held at **0.05**. Both measurements want it near zero: the whole-model
death bias is monotone in it (+0.0154 at s = 0, +0.0175 at 0.05, +0.0239 at 0.20, +0.0607 at
s = 1; backtest PART A5) and rhocheck's optimum is s = 0.0 for every smoothed set. A token
0.05 is kept as a four-week stabiliser; it moves rho 0.5787 → 0.5765, i.e. **0.4 %**.

#### (b) The drift — `RHO_BETA` +0.004 → +0.008

`rho` drifts multiplicatively through the window at `RHO_BETA` per week, with fat-tailed
noise on the slope. **Every direct measurement of the death-minus-case growth differential is
now positive, and the medium-window ones are significant for the first time**
(`numbers_rhodrift_2026-12-08.json` A):

| measurement | 6 wk | 8 wk | 10 wk | 12 wk | 14 wk | 18 wk |
|---|---|---|---|---|---|---|
| OLS on log weekly d/c, weekly × | 1.0289 | 1.0204 | **1.0208** | **1.0156** | **1.0128** | 1.0017 |
| t | +1.44 | +1.62 | **+2.47** | **+2.54** | **+2.76** | +0.44 |
| *(round 12-01, same measurement)* | *0.9951* | *—* | *1.0111 (t 1.68)* | *1.0097 (t 2.06)* | *1.0064 (t 1.66)* | *—* |

and the `GROWTH_WINDOW_WEIGHTS`-weighted QP death-minus-case differential is
**+0.0079725/day = ×1.0574/week**, where last round the same quantity was *negative*
(−0.000352/day). The trailing ladder itself rises monotonically from 0.5182 (70 d) to 0.6273
(7 d).

The whole-model sweep gives the usual tension, and **+0.008 is placed between the two
crossings and far below every direct measurement**:

| RHO_BETA | −0.002 | +0.004 | +0.006 | +0.008 | +0.010 | +0.012 | +0.016 |
|---|---|---|---|---|---|---|---|
| all-origin death bias | +0.0322 | +0.0171 | +0.0120 | **+0.0071** | +0.0020 | −0.0029 | −0.0132 |
| plateau-origin death bias (11 origins) | −0.0001 | −0.0150 | — | −0.0250 | — | −0.0345 | −0.0446 |

All-origin crossing **+0.0107**; plateau crossing **≈ −0.002**. At `+4` the parameter is
worth **×(1 + 0.008 × 4.14) = 1.033**, about **8 deaths** in that week — deliberately small.
*The province arithmetic of §3.3 is used only to keep the sign positive, never to size it.*

#### (c) `RHO_ADJ` stays at 1.000

A LEVEL correction was re-built and re-scored (`numbers_rhodrift_2026-12-08.json` D):
RHO_ADJ 1.02 would buy 0.020 of all-origin death bias. It is again **not** used, because the
evidence describes a **trend** in d/c, not a level offset, and the drift parameter buys the
same centring while keeping the correction proportional to horizon.

### 4.3 Widths, and why they are still not trimmed

| term | value | what it is, and what moved |
|---|---|---|
| `LEVEL_LOGSD` | 0.065 | anchor-level uncertainty, shared across windows **and** metrics. Held. |
| `REGIME_SHIFT_SD` | 0.095 | one persistent step per path, shared — the **across-horizon dependence** term. Held; widthcheck PART D moves it 0.085 → 0.105 and cumulative cov90 stays 0.89/0.87–0.88 throughout, i.e. the surface is flat at 22 origins. Quadrature total with `LEVEL_LOGSD`: 0.115. |
| `GROWTH_SD` / `GROWTH_DF` | 0.021 / t(5) | compounding growth spread. Held; backtest PART C shows 0.020 → 0.030 moving case `new` cov50 0.59 → 0.76 **and** cumulative cov90 0.88/0.87 → 0.95/0.93, i.e. the two targets pull opposite ways and 0.021 is the standing compromise. |
| `RW_SD` | 0.0145 | daily random walk. Held. |
| `WIN_SHOCK_SD` | 0.122 | per-window reporting shock, shared by the two metrics, independent across windows. **Held although the `+1` bridge is back.** In round 2026-11-24 a 9-day bridge was the reason to hold this term high; the difference now is that the backtest **runs in** the bridge frame and says `+1` is the best-calibrated horizon there (case `new` cov50 **0.55** / cov90 **0.91** at +1 against 0.76 / 0.95 at +2). Raising it to 0.128 pushes death `new` cov50 0.60 → 0.63, away from target (widthcheck PART D). The bridge's extra day is handled where it belongs — in the window length, which the simulator carries exactly. |
| `K_DAY_CASES` | **27 → 29** | **Measured** (§3.4): middle of the stable 28/42/56-day cluster (29.0/29.9/29.8). Worth ~0.1 % of any band. |
| `K_DAY_DEATHS` | 62 | **Measured**: middle of 52.8/47.5/65.2/62.4/71.0. Held. |
| `RHO_EPS_SD` | **0.070 → 0.075** | **Measured**: the residual log-sd of the weekly d/c series about its own fitted trend is 0.0828 (6 wk), 0.0811 (8), 0.0759 (10), 0.0731 (12), 0.0697 (14), 0.0847 (18) — middle 0.075, where the same measurement gave ~0.070 a round ago. Costs ~0.02 of death `new` cov50 (0.2 SE at 22 origins). |
| `RHO_EPS_DF` | 4 | fat upper tail on the per-window ratio noise; repairs the death PIT's decile-10 bulge without widening the middle. Held. |
| `RHO_SLOPE_SD` | **0.042 → 0.050** | the **death-specific compounding** width, which acts on death cumulative and nowhere else. Deaths cumulative cov90 was again the one reading under target (0.88 overall; 0.91/0.90/0.85/0.84 by horizon, against 0.90); widthcheck PART B lifts it to 0.89. It is also the honest response to a z = +3.94 week. |
| `RHO_MIN` / `RHO_MAX` | 0.25 / **0.80 → 0.85** | **Guards, not a forecast.** With rho at 0.5765 and drifting up, the old 0.80 clip would have truncated the upper death band *inside* the 90 % interval at +3/+4 rather than only catching runaway draws. The weekly reported d/c has already printed 0.6273. Binds on no backtest origin. |
| `MISS_PROB` / `MISS_2DAY_SHARE` | 0.05 / 0.25 | missed horizon-date sitrep; conserves counts into the next window. Held (11 gaps in 206 days, one since 2026-09-01, all 12 recent Sundays complete). |
| `DUMP_*` | 0.004/day, median 250, logsd 0.55, death share 0.60 | bulk-reclassification hazard, one event in 206 days, 136 dump-free days since. Held. |

**Why the bands are not trimmed, for the fourth round running.** `new` cov50 runs **0.66**
(cases) / **0.61** (deaths) against a 0.50 target in the backtest, and **0.67 / 0.65** over
66 closed windows of the shipped record (§6.3). Taken at n = 82 that looks like ~2.9 SE. **It
is not 82 independent tests.** The four horizons of one origin share the same level draw,
the same regime draw and the same realised weeks, so the honest denominator for a coverage
statistic is the **22 origins**: SE = √(.25/22) = **0.107**, and case cov50 0.66 is **1.5 SE**
from target, death cov50 0.61 is **1.0 SE**, cov90 0.94 is **0.6 SE** (SE 0.064). Meanwhile
**both cumulative cov90 readings are at or under target** (0.88 cases, 0.89 deaths, against
0.90) and they are the binding constraint. `numbers_confirm_2026-12-08.json` C2 shows exactly
what a uniform trim costs: scaling the four width terms by 0.85 does put `new` cov50 on
target (**0.52 / 0.51**) but drives cumulative cov90 to **0.85 / 0.85** — a clear
mis-calibration where the task's own output includes cumulative rows. `REGIME_DF` (a
Student-t shared regime step) was re-tested at df 4 and sd 0.095/0.115 and again changed
`new` cov50 by ≤ 0.01 and cumulative cov90 by ≤ 0.01, so it stays off.
Calibrating instead to the nine plateau origins (cov50 0.93/0.90, cov90 1.00/1.00) would
mean roughly halving the widths. That is refused: the only published forward-looking
assessment of this outbreak (CDC CFA, still dated 2026-11-02 at this cutoff) rates a very
large sustained outbreak the most likely course through January 2027 and warns that
stabilisation in reported cases "may not reflect a true decline".

### 4.4 Dependence between horizons

The four windows are **not** independent, and the CSV's cumulative rows depend on exactly how
dependent they are. Each path draws, **once**, a level multiplier (`LEVEL_LOGSD` 0.065), a
growth rate (`GROWTH_SD` 0.021, t(5), damped at 0.85/week) and a regime step
(`REGIME_SHIFT_SD` 0.095) that apply to **all four windows and both metrics**; on top of
that each window draws its **own** reporting shock (`WIN_SHOCK_SD` 0.122, shared by the two
metrics within a window), its own counting noise and its own ratio noise. The shared block
has quadrature sd √(0.065² + 0.095²) = **0.115**, which is what the cumulative bands see;
the per-window block averages away across four windows, which is why `cumulative` is
relatively much tighter than `new`.

The dependence this produces is measured on the simulated paths
(`numbers_trace_2026-12-08.json` §2, Spearman rank correlation of `new` cases):

| | +1 | +2 | +3 | +4 |
|---|---|---|---|---|
| **+1** | 1.00 | 0.45 | 0.46 | 0.45 |
| **+2** | 0.45 | 1.00 | 0.65 | 0.68 |
| **+3** | 0.46 | 0.65 | 1.00 | 0.73 |
| **+4** | 0.45 | 0.68 | 0.73 | 1.00 |

`+1` is less correlated with the rest (≈ 0.45) than +2…+4 are with each other (0.65–0.73)
because it is the one window whose length differs and whose own reporting shock is a larger
share of its total; the later windows additionally share the accumulated growth draw, which
is why the correlation rises with separation among them. Cases and deaths within the same
window correlate **0.80 / 0.84 / 0.86 / 0.87** — they come out of the same sitrep and share
its shock, and the rise with horizon is the growth draw again.
**Cumulative is accumulated on each path**, so no quantile is ever added to another.

### 4.5 The year-end window — a declared judgment call, deliberately small

`+3` ends on 2026-12-27 and `+4` covers 2026-12-28 → 2027-01-03, so Christmas sits inside +3
and New Year inside +4. **The series begins 2026-05-14 and contains no previous year-end**,
so there is **no in-repo evidence with which to size a holiday effect**, and none is
invented. Two new named parameters, active only on windows whose horizon date falls in
`[HOLIDAY_FROM 2026-12-24, HOLIDAY_TO 2027-01-04]`:

* `HOLIDAY_MISS_PROB = 0.10` (against `MISS_PROB` 0.05 on an ordinary Sunday) — a doubled
  chance that the horizon-date sitrep is missing. **The mechanism conserves counts**:
  whatever one window loses, the next one gains, so this moves the `+3` median by about
  **4 cases** and leaves `+4` essentially unchanged.
* `HOLIDAY_WIN_SHOCK_EXTRA = 0.030`, added in quadrature to `WIN_SHOCK_SD` on those two
  windows: √(0.122² + 0.030²) = **0.1256**, i.e. **+3 %** of band width at +3 and +4.

**No holiday effect is put into the LEVEL.** The medians are not moved down for Christmas or
New Year, because nothing measurable says they should be — a reporting slowdown over the
holiday would also be *made up* inside the same four-week window on most plausible schedules,
and the missed-report mechanism already represents that. Both parameters are **inert at
every backtest origin** (all are before 2026-12-24), so **no score anywhere in §6 is affected
by them**; they cannot be calibrated and are not claimed to be. They are sized small on
purpose, and the risk they represent — a genuinely thinner year-end reporting week that the
model does not anticipate in the median — is named here as a place where the data were too
thin for a defensible point estimate.

---

## 5. Interventions inside the forecast window

Assessed, not assumed either way. At the population level the CDC CFA assessment (reviewed
2026-11-02, the newest at this cutoff) records that **no vaccine or therapeutic has been
approved against this virus**, and reports no population-level vaccination campaign against
it; ECDC's event page records a ring/frontline-worker campaign using a vaccine licensed
against a *different* ebolavirus species, begun 2026-08-27 in Kisangani — Tshopo province,
which contributed **8 of the 463** confirmed cases in the latest clean province week (1.7 %).
Nothing in the reported series shows a break attributable to it: the ten anchor-aligned
weekly case totals from 10-03 to 12-05 sit at 469.1 ± 27.4 with no step.

Non-pharmaceutical response is active and is the reason the plateau is a plateau rather than
a renewed exponential, but it is **already in the fitted growth rate** — it is not added a
second time. Two response indicators are explicitly *not* extrapolated into the median:
health zones affected (69 of 178, flat across two cuts) and contact follow-up (81.2 %, down
from 85.1 %, inside its autumn band). Africa CDC's assessment that the outbreak is "still
not under control", with over 80 % of new cases arising outside contact lists and a funding
gap, is the qualitative reason **no turning point is imposed**: nothing in the series or in
any source published at or before the cutoff supports one inside four weeks, so the central
path is flat-to-very-slightly-declining and the possibility of a turn lives in the lower
tail (the `+4` `new`-case 5th percentile of **212** is **53 %** below the median, which is a
renewed decline of roughly 15 %/week sustained for four weeks).

---

## 6. Benchmarks, backtest and the prior record

### 6.1 The three series-only baselines, at this anchor

Computed by `nm.baselines()` from the series alone, each scaled to its own window length
(so `+1` is eight days):

| baseline | definition | `new` cases +1…+4 | `new` deaths +1…+4 |
|---|---|---|---|
| **B1** | last 7-day total held flat | 503, 440, 440, 440 | 315, 276, 276, 276 |
| **B2** | week-on-week growth continued | 438, 339, 300, 266 | 360, 353, 396, 445 |
| **B3** | 8-week log-linear trend | 509, 440, 434, 429 | 295, 260, 262, 264 |
| | **shipped medians** | **513, 450, 446, 449** | **297, 262, 260, 262** |

B2 is unstable by construction at a plateau (it compounds a one-week 440/497 = 0.885 case
ratio and a 276/246 = 1.122 death ratio out to four weeks, which is why it reaches 266 cases
and 445 deaths in the same week — an implied d/c of 1.67). The shipped case path sits between
B1 and B3 at +1 and slightly above both later; the shipped death path sits just below B1 and
just above B3.

### 6.2 Rolling-origin backtest — 22 origins, this round's exact frame

`numbers_backtest_2026-12-08.py` / `numbers_confirm_2026-12-08.py`, `REPORT_LAG = 3`,
Tuesday origins 2026-06-30 … 2026-11-24; every origin has a **Saturday anchor and an 8-day
`+1`**, matching the live frame.

| | n | bias | MAE | RMSE | cov50 (SE 0.107) | cov90 (SE 0.064) |
|---|---|---|---|---|---|---|
| cases `new` | 82 | **−0.0002** | 0.2066 | 0.2873 | 0.66 | 0.94 |
| deaths `new` | 82 | +0.0148 | 0.2591 | 0.3602 | 0.61 | 0.94 |
| cases `cumulative` | 82 | +0.0074 | 0.0513 | 0.0852 | 0.57 | 0.88 |
| deaths `cumulative` | 82 | +0.0217 | 0.0759 | 0.1313 | 0.60 | 0.89 |

PIT deciles, cases `new`: [4, 8, 10, 11, 11, 13, 5, 12, 3, 5]; deaths `new`:
[3, 8, 14, 8, 9, 14, 8, 7, 4, 7] — no systematic tail failure either side.
By-horizon case cov50 0.55 / 0.76 / 0.70 / 0.63, cov90 0.91 / 0.95 / 0.95 / 0.95.

**Against the baselines on identical points** (confirm C3b, mean log error and MAE of the
median):

| | cases bias | cases MAE | cases RMSE | deaths bias | deaths MAE | deaths RMSE |
|---|---|---|---|---|---|---|
| **SHIPPED** | **−0.0002** | 0.2066 | **0.2873** | **+0.0148** | 0.2591 | **0.3602** |
| B1 | +0.0507 | **0.1984** | 0.2968 | +0.0641 | **0.2457** | 0.3537 |
| B2 | −0.0471 | 0.4617 | 0.7176 | −0.0911 | 0.5220 | 0.8292 |
| B3 | −0.1196 | 0.2594 | 0.3428 | −0.3247 | 0.4616 | 0.5998 |

**This comparison is reported honestly: B1 (flat persistence) has the lower MAE of the
median**, by 4 % on cases and 5 % on deaths, while the shipped model has ~**8×** less case
bias and ~**4×** less death bias and the better RMSE on both. That is the expected trade at
a plateau, and it is also why MAE-of-a-median is the wrong yardstick here: it compares two
*points*, while the object this task ships is a *distribution*.

**So the comparison is also done with a proper score** (confirm **C3c**). The weighted
interval score (Bracher et al. 2021) reduces exactly to the absolute error for a point
forecast, so B1/B2/B3 are scored as the point forecasts they are and the shipped model is
scored on the same 19 quantile levels it publishes. Lower is better; units are counts:

| | cases mean WIS | ratio to shipped | deaths mean WIS | ratio to shipped |
|---|---|---|---|---|
| **SHIPPED** | **91.35** | 1.000 | **57.19** | 1.000 |
| B1 | 103.35 | **1.131** | 66.08 | **1.155** |
| B2 | 523.98 | 5.736 | 316.25 | 5.530 |
| B3 | 170.36 | 1.865 | 198.52 | 3.471 |

**The shipped forecast beats all three baselines on the proper score — B1 by 13 % on cases
and 16 % on deaths, B3 by 87 % / 247 %, B2 by ~5.6×** — which is the sense in which it beats
them: not by guessing the median better than persistence on a flat series, but by saying how
uncertain it is and being right about that.

### 6.3 The prior record — all 19 rounds scored

`numbers_priorcheck_2026-12-08.py`, scoring only windows whose **both** endpoints are
reported dates (132 fully-closed windows: 66 case, 66 death):

| | n | bias | MAE | cov50 | cov90 |
|---|---|---|---|---|---|
| cases `new` | 66 | +0.0051 | 0.176 | 0.67 | 0.95 |
| deaths `new` | 66 | **+0.0289** | 0.179 | 0.65 | 0.95 |
| cases `cumulative` | 66 | −0.0033 | 0.031 | 0.62 | 0.85 |
| deaths `cumulative` | 66 | +0.0013 | 0.035 | 0.58 | 0.88 |
| cases, last 5 rounds | 14 | −0.0356 | 0.065 | 1.00 | 1.00 |
| deaths, last 5 rounds | 14 | −0.0201 | 0.071 | 1.00 | 1.00 |

**The standing death bias of +0.0289 — the shipped record under-predicts deaths — is one of
the reasons `RHO_BETA` was raised rather than left** (§4.2b).

### 6.4 The 2026-12-01 round against what has happened since, and what changed because of it

The 2026-12-01 round anchored at **2026-11-29 (12 366 / 6 082)** and forecast `+1` over
2026-11-30 → **2026-12-06**. **The series stops at 2026-12-05, so that window is six of its
seven days and is NOT scored** — it is reported pro-rated and excluded from every aggregate
above. Pro-rating the six observed days to seven:

| round | horizon | window | observed (6/7 d) | pro-rated | median | ratio |
|---|---|---|---|---|---|---|
| 2026-12-01 | +1 | 11-29 → 12-06 | 392 cases | 457.3 | **466** | **0.981** |
| 2026-12-01 | +1 | 11-29 → 12-06 | 250 deaths | 291.7 | **243** | **1.200** |
| 2026-11-24 | +2 | same window | 250 deaths | 291.7 | 233 | 1.252 |
| 2026-11-17 | +3 | same window | 250 deaths | 291.7 | 229 | 1.274 |
| 2026-11-10 | +4 | same window | 250 deaths | 291.7 | 216 | 1.350 |

**The case side was close to right and the death side was badly low.** Every one of the last
four rounds under-predicts deaths in this window by **20–35 %**, and the miss grows with the
horizon at which it was made. Rounds whose windows *did* close scored well: 2026-11-24 `+1`
cases 1.073 / deaths 1.020; 2026-11-17 `+1` 0.988 / 0.989; 2026-11-10 `+1` 0.977 / 1.055 —
all inside the 50 % band.

**What changed because of it**, in order of effect on the numbers:

1. **`RHO_BETA` +0.004 → +0.008.** A persistent, horizon-growing death under-prediction is
   exactly the signature a *drift* parameter corrects, and all three independent direct
   measurements of the differential turned significantly positive at the same time (§4.2b).
2. **The rho level rose from 0.5235 to 0.5765 on its own** — no parameter change; the
   estimator read the new data. The *decision* this round was whether to damp it, and the
   answer (§4.2a) is to carry about 45 % of the excursion, with the price of being wrong
   stated.
3. **`RHO_SLOPE_SD` 0.042 → 0.050 and `RHO_MAX` 0.80 → 0.85** — the death bands are widened
   on the compounding side and the upper guard moved out, because a four-round run of
   same-signed misses is evidence that the death side is the uncertain one.
4. **`GROWTH_PERSISTENCE_WEIGHT` 0.50 → 0.55** — the backtest's own crossing moved when the
   frame changed; the rule did not.
5. **`RHO_EPS_SD` 0.070 → 0.075 and `K_DAY_CASES` 27 → 29** — re-measured, not chosen.

**On the shared horizon dates** (the like-for-like comparison; `numbers_trace_2026-12-08.json`
§5):

| | 2026-12-13 | 2026-12-20 | 2026-12-27 |
|---|---|---|---|
| cases `cumulative` prev → now | 13 308 → **13 271** (×0.997) | 13 785 → **13 731** (×0.996) | 14 259 → **14 188** (×0.995) |
| deaths `cumulative` prev → now | 6 576 → **6 629** (×1.008) | 6 828 → **6 898** (×1.010) | 7 078 → **7 166** (×1.012) |

The case path is marginally lower (the anchor week came in at 440) and the death path
marginally higher (the ratio moved). The `new` rows on those dates are **not** comparable
because the window lengths differ at `+1`.

### 6.5 Where the shipped path sits among the alternatives

`numbers_trace_2026-12-08.json` §6, every scenario factor **computed live from the series**:

* **Cases.** The shipped median path (513/450/446/449) sits at the **50th percentile** by
  construction. A flat-persistence path (×1.0000) lands at the 49th–52nd; the 12-week weekly
  regression (×1.0031) at the 52nd; the 14-day QP fit (×0.9788) at the 42nd–47th; a renewed
  −15 %/week decline at the **7th** percentile of `+4` cumulative; a +10 %/week
  re-acceleration at the **81st**. **The bands contain every trend reading the series
  supports, in both directions.**
* **Deaths.** Applying the anchor week's own ratio (0.6273) to the shipped case path gives
  322/282/280/282, which lands at the **56th–62nd** percentile of the shipped death
  distribution; the 14-day trailing ratio (0.5571) gives 286/251/248/250 at the **44th–46th**;
  the 42-day ratio (0.5336) at the **38th–43rd**; last round's shipped rho (0.5235) at the
  **35th–41st**; the cumulative reported CFR (0.4963) at the **28th–37th**. **The shipped rho
  is placed so that "the spike was real and persists" and "the spike reverts to the
  fortnight level" are both comfortably inside the 50 % band**, which is the correct
  treatment of a quantity this round genuinely cannot resolve.

---

## 7. The CSV, and how to trace any value in it

`forecasts/numbers/2026-12-08_full.csv` — 16 rows + header, written by
`numbers_forecast_2026-12-08.py`. Every number is a percentile of the 200 000-path joint
predictive distribution; **nothing is typed in.** The post-processing, in order:

1. round to non-negative integers;
2. enforce ascending order within each row (a quantile vector can only tie, never invert,
   after rounding — belt and braces);
3. re-assert `cumulative = anchor + new` at `+1` **at every quantile** (it holds exactly on
   every path before rounding; rounding the two independently could break it by 1);
4. enforce `cumulative ≥ anchor` and non-decreasing across horizons at each quantile.

**How the band widths move across horizons, and why.** Implied log-sd of the predictive
distribution (`numbers_trace_2026-12-08.json` §3):

| | +1 | +2 | +3 | +4 |
|---|---|---|---|---|
| cases `new` | 0.222 | 0.304 | 0.386 | 0.457 |
| cases `cumulative` | 0.009 | 0.016 | 0.026 | 0.038 |
| deaths `new` | 0.271 | 0.356 | 0.441 | 0.521 |
| deaths `cumulative` | 0.012 | 0.022 | 0.034 | 0.049 |

* `new` widens by roughly **0.08 of log-sd per week** because the growth draw compounds, the
  random walk accumulates and the regime step has more time to matter. In 90 %-interval terms
  the case `new` band goes from **360–747** (75 % of the median) at `+1` to **212–953**
  (165 %) at `+4`.
* `new` at `+1` is **wider than a seven-day week would be** on two counts: it is an eight-day
  window, and its length itself is the thing most exposed to a missed sitrep on 2026-12-13.
  The backtest, run in this same frame, says this is right: `+1` is the best-calibrated
  horizon in it (case `new` cov50 0.55, cov90 0.91).
* **Deaths are wider than cases at every horizon** (0.271 vs 0.222 at `+1`; 0.521 vs 0.457 at
  `+4`) because deaths carry the case uncertainty *plus* the ratio's own level, drift and
  per-window noise. The gap widens with horizon because `RHO_SLOPE_SD` compounds.
* `cumulative` is far tighter in relative terms because **87 %** of the `+4` cumulative
  median (12 758 of 14 647) is the anchor itself, which is known; and because the per-window
  shocks partly average out, leaving the shared level/regime block (quadrature sd 0.115) as
  the dominant source.
* `+3` and `+4` carry the year-end terms of §4.5, worth **+3 %** of band width and ~4 cases
  of median shift at `+3`.

**Self-check performed** (`numbers_validate_2026-12-08.py`, **1 135 assertions, 0 failures**,
plus an independent re-check of the written file):

* header matches the specification exactly; 16 rows; `country = DRC` on all;
* `metric × type × horizon` is a complete 2 × 2 × 4 grid with no duplicates;
* `forecast_date` 2026-12-08 and `anchor_date` 2026-12-05 on every row, both re-derived from
  the series rather than copied;
* `days_from_anchor` = 8 / 15 / 22 / 29 and `horizon_date` = 2026-12-13 / 12-20 / 12-27 /
  2027-01-03, each a Sunday strictly after the forecast date;
* every value a non-negative integer; `lo90 ≤ lo80 ≤ … ≤ median ≤ … ≤ hi90` in all 16 rows;
* `cumulative` ≥ anchor everywhere and non-decreasing across horizons at **every** quantile;
* `+1` `cumulative` = anchor + `+1` `new` at **every** quantile, both metrics
  (13 118 = 12 758 + 360 … 13 505 = 12 758 + 747; 6 521 = 6 332 + 189 … 6 793 = 6 332 + 461);
* `new` covers the **8-day** bridging interval at `+1` and **7 days** at `+2…+4`.

---

## 8. Key assumptions, and where the data were too thin

1. **The reported series is the target.** Everything here forecasts what the DRC national
   series will *report*. Under-ascertainment is real — ECDC's standing note and the CDC CFA
   assessment both say the true outbreak is larger — but it is explicitly out of scope.
2. **No turning point is imposed.** Growth is a damped rate, never a saturating curve. The
   possibility of a turn lives in the lower tail, not in the median (§5).
3. **The death:case jump is treated as signal plus excursion, ~45 % carried.** This is the
   round's largest judgment call and the most likely source of error in either direction. If
   the 0.6273 week is the new level, the death medians here are ~8 % low; if it reverts
   fully to the 42-day ratio, they are ~8 % high. Both land inside the 50 % band (§6.5).
4. **The province mix is used for direction only.** The ECDC cuts are not Sunday-aligned with
   the national weeks and are harmonised on their own schedule, so they size nothing.
5. **The year-end is a declared gap.** The series contains no previous year-end; the holiday
   terms are uncertainty-only, uncalibrated and deliberately small (§4.5). **This is the one
   place in this round where the data were too thin for a defensible point estimate, and the
   response was to widen, not to guess.**
6. **No day-of-week correction** is applied to the 8-day `+1` window, although it covers
   Sunday twice and the raw factor is 1.0133 for cases (§2).
7. **The two metrics are forecast jointly but reported separately.** Deaths are generated
   from the same paths as cases via rho, so the CSV's four blocks are mutually coherent; no
   cross-metric constraint is imposed on the published quantiles beyond that.
8. **Nothing beyond 29 days.** The published evaluation of this outbreak recommends 21 days
   as the operational maximum; `+4` is 29 days from the anchor and its bands are correspondingly
   wide (case `new` 90 % interval 212–953).
