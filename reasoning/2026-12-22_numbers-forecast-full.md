# DRC — reported confirmed case & death numbers forecast
## Round 2026-12-22 (2026 Bundibugyo virus disease outbreak)

**Deliverable** `forecasts/numbers/2026-12-22_full.csv` — 16 rows, `country = DRC`,
`metric ∈ {cases, deaths}`, `type ∈ {new, cumulative}`, `horizon ∈ {+1…+4}`, median plus
central 10 %…90 % intervals.

**Frame** `forecast_date` 2026-12-22 · information cutoff 2026-12-22T00:58Z ·
`anchor_date` **2026-12-18 (Friday)** · anchors **13 566 confirmed cases / 6 800 confirmed
deaths** · horizons 2026-12-27 (+1), 2027-01-03 (+2), 2027-01-10 (+3), 2027-01-17 (+4),
`days_from_anchor` **9 / 16 / 23 / 30**. **`+1` is a nine-day bridge, not a week** (§2);
**Christmas falls inside `+1`, New Year inside `+2`, and `+3` is the post-holiday catch-up
week** (§4.6).

**Headline** (medians; `new` first, `cumulative` in brackets)

| | +1 2026-12-27 (9 d) | +2 2027-01-03 | +3 2027-01-10 | +4 2027-01-17 |
|---|---|---|---|---|
| cases `new` | **533** (90 % 375–771) | **412** (252–685) | **410** (226–755) | **403** (202–814) |
| cases `cumulative` | **14 099** (13 941–14 337) | **14 520** (14 239–14 949) | **14 942** (14 504–15 627) | **15 355** (14 734–16 371) |
| deaths `new` | **305** (196–471) | **238** (132–422) | **239** (118–472) | **237** (103–517) |
| deaths `cumulative` | **7 105** (6 996–7 271) | **7 350** (7 164–7 635) | **7 597** (7 311–8 050) | **7 841** (7 436–8 516) |

Per day the four case medians are **59.2 / 58.9 / 58.6 / 57.6**, i.e. a very slightly
declining, essentially flat path; the `+1` total is larger only because its window is nine
days long. The four death medians are **33.9 / 34.0 / 34.1 / 33.9** per day — flat, because
the modelled death:case ratio drifts up by ~1.2 %/week while the case level drifts down by
~1.9 %/week and the two very nearly cancel.

This forecasts **reported confirmed counts only**. It is not a statement about true
incidence, about under-ascertainment, about where the curve turns, or about spillover.

---

## 1. Sources

### 1.1 In-repo — the only source of current-outbreak figures

| File | What it gives, and what was taken from it |
|---|---|
| `data/processed/DRC_numerical_data_daily.csv` | **The reference series and the only source of every current-outbreak count in this forecast.** 211 rows, `nom = DRC`, 2026-05-14 → 2026-12-19. The last row with either confirmed metric is **2026-12-18: 13 566 / 6 800**; the 2026-12-19 row carries `national_cumulative_recovered_cases` (3 849) and `national_suspected_cases_in_isolation` (909) but **neither confirmed metric**, which is why the anchor is 12-18 and the `+1` bridge is nine days. The anchor, every trailing window, every growth fit, every ratio, every dispersion estimate and every baseline come from this file and nothing else. |
| `data/processed/DRC_numerical_data_daily_metadata.json` | Provenance only. No counts taken beyond confirming the last row. |
| `forecasts/numbers/2026-07-28_full.csv` … `2026-12-15_full.csv` (21 files) | The prior rounds of this task. **There is no `prior_forecasts/` mount in this session, so these in-repo CSVs are the priors.** All 21 read and scored in §6.3 by `numbers_priorcheck_2026-12-22.py`; 20 have at least one fully-closed window. |
| `reasoning/2026-12-15_numbers-forecast-full.md` | The previous round's reasoning — read as a prior, not copied. Its parameter settings are the starting point that §4 then changes where this round's evidence asks for a change. |
| `data/processed/uganda/`, `outdated_INSP_reports.csv`, `README_bdbv2026_mobility_data.md` | Inspected; **not used**. Uganda is a different country (out of frame), the outdated INSP file is superseded by the daily series, and the mobility README carries no counts. |

### 1.2 Web — qualitative, programme and methodological context only, never a count

All retrieved 2026-12-22; all published at or before the 2026-12-22T00:58Z cutoff. Each was
checked **against** the in-repo series rather than used in place of it.

| Source | Date | What was taken, and how it is used |
|---|---|---|
| [ECDC — event page, 2026-EIP-00026](https://www.ecdc.europa.eu/en/public-health-events/2026-eip-00026) | retrieved 2026-12-22 | The update ladder. The newest update at the cutoff is **2026-12-17**; nothing later exists. |
| [ECDC — update of 2026-12-17](https://www.ecdc.europa.eu/en/public-health-events/2026-eip-00026/2026-12-17) | published **2026-12-17** | **13 392 confirmed cases / 6 710 deaths — exactly the in-repo 2026-12-15 row.** The strongest independent corroboration available at this cutoff, three days before the anchor. Province split: Ituri 8 647/4 137, Nord-Kivu 3 982/2 273, Haut-Uélé 613/254, Tshopo 121/38, Bas-Uélé 13/4, Nord Ubangi 11/2, Sud-Kivu 3/1, Sud Ubangi 2/1 — summing to exactly 13 392/6 710. **69 of 178 health zones** (unchanged across the 11-24, 12-01, 12-08 and 12-15 cuts). **Contact follow-up 74.4 %**, against 81.6 % at the 12-08 cut and 85.1 % at 11-24. Standing note retained: DRC figures are "under continuous review and harmonisation", and gaps in epidemiological information mean the outbreak is likely larger than reported. Used in §3.4, §3.5 and §5. **NOTED DISAGREEMENT:** the page labels these totals "as of 16 December" in one place and "data up until 15 December" in another, while the in-repo series dates them **2026-12-15**. The counts match a series row exactly, so this is a date-label difference, not a count difference; the in-repo date is used. |
| [ECDC — update of 2026-12-10](https://www.ecdc.europa.eu/en/public-health-events/2026-eip-00026/2026-12-10) | published 2026-12-10, data to 2026-12-08 | Carried forward from last round (12 956/6 445 — again the in-repo row exactly). Used **only** as the earlier endpoint of the province-increment arithmetic in §3.4. |
| [CDC CFA — scenario assessment, Ebola (Bundibugyo), DRC](https://www.cdc.gov/cfa-qualitative-assessments/php/data-research/eboladrc2026-scenarioassessment.html) | published/reviewed **2026-11-02**, counts to 2026-10-31 | **Re-fetched at this cutoff and still not updated** — still the only published forward-looking assessment covering this window. Three qualitative scenarios through January 2027: A rapid control; B multiple persistent clusters, no clear decline; C very large sustained outbreak, cases still rising. **C most likely with moderate confidence** (five indicators match C only, one B only, two both, none A). **It gives no quantitative case or death projection**, so there is still no external numeric forecast to compare this CSV against. It also records that **no vaccine approved for this virus exists** (§5) and names its own data gaps (detected fraction unknown, Africa CDC estimated 30–40 % as of 2026-08-20; ~two-thirds of deaths in the community as of 2026-09-10; reported case numbers "recently stabilized" but reporting lags and under-detection make the true growth rate uncertain). |
| [CDC MMWR — Modeled Scenario Projections for the Ebola Disease Outbreak Caused by Bundibugyo Virus, 2026](https://www.cdc.gov/mmwr/volumes/75/wr/mm7522e1.htm) | published **2026-06-05** | The published branching-process scenario analysis for this outbreak. Three-month projections conditioned on the isolated fraction. **Not usable as a near-term numeric benchmark for this window** — its projection horizon has passed and its scenarios are conditioned on an isolation fraction the surveillance data do not report. Recorded so that the absence of a comparable external numeric forecast is a finding, not an omission. |
| [Al Jazeera / Reuters — "Ebola outbreak set to worsen in DRC amid ongoing clashes, WHO warns"](https://www.aljazeera.com/news/2026/12/8/ebola-outbreak-set-to-worsen-in-drc-amid-ongoing-clashes-who-warns) | published 2026-12-08 | Carried forward from last round. Population-level only: WHO expects escalating armed conflict in eastern DRC to drive resurgence "in areas that had previously been under control"; in the Nizi area north of Bunia violence closed 18 health facilities and displaced about 80 % of the population; insecurity, transport, connectivity and displacement constrain surveillance. Used in §4.5 (why the width trim stops where it does) and §4.6. |
| WHO Disease Outbreak News | searched 2026-12-22 | **No DON newer than `2026-DON630` (published 2026-11-20, data to 2026-11-17) exists at this cutoff**, and it is superseded as the latest surveillance cut by ECDC's 2026-12-17 update. DON630's 2026-11-17 figures (11 613/5 678) match the in-repo row for that date exactly — retained as a second corroboration point. |
| medRxiv 10.64898/2026.07.28.26359159v1 | preprint 2026-07-28 | Rolling-origin evaluation of short-term forecast models for **this** outbreak: the naive "recent seven-day mean increment" baseline had the best **point** accuracy for confirmed cases at 7/14/21 days; the saturating Gompertz curve was the worst-calibrated candidate at every horizon; 21 days is the recommended operational maximum. **Carried forward from previous rounds' documented reading; not re-fetched at this cutoff.** It justifies two method choices only — no saturating curve is imposed, and recency matters in the level — and §3.5/§6.1 reproduce both findings on this round's own backtest. |

**Safety boundary.** Only population-level surveillance figures, programme-level response
context and forecasting methodology were sought, read or used. No laboratory, diagnostic,
sample-handling, clinical-care, dosing or protocol content was searched for, opened, stored
or reproduced; where a source contains such material it was skipped and only the high-level
epidemiological finding was retained (e.g. "no vaccine approved for this virus exists",
which is all §5 needs).

### 1.3 Code — all under `reasoning/code/`, all executed with `python3.13`

| Script | Role | Output |
|---|---|---|
| `numbers_model_2026-12-22.py` | **The model.** Loader, frame rule, estimators, joint simulator, and the three series-only baselines. Every judgment call is a named entry in `PARAMS` with its evidence beside it. Imported *identically* by the generator, the backtest, the width study, the drift study, the confirmation, the trace and the validator, so what is scored is what ships. | — |
| `numbers_diag_2026-12-22.py` | 21 diagnostic blocks A–Q on the series alone: frame, intervals, rolling and anchor-aligned weekly totals, QP growth fits, weekly regressions, dispersion, trailing rates and ratios, artefact census, baselines, day-of-week, case→death lag, ratio z-scores at one-week and fortnight scale, revision check, excursion persistence, dip reversion, level-set comparison. | `numbers_diag_2026-12-22.json` |
| `numbers_priorcheck_2026-12-22.py` | Scores all **21** prior rounds of this task against what the series has since reported (20 have at least one closed window; 148 closed windows in all). A window is scored only when **both** endpoints are reported dates for that metric — no interpolation enters any score. Partially-elapsed windows are reported pro-rated and excluded from every aggregate. | `numbers_priorcheck_2026-12-22.json` |
| **`numbers_widthcheck_2026-12-22.py`** | **This round's central study.** PART A K_DAY at the measured values; PART B the two death-ratio width terms; **PART C the TRIM LADDER** — one scalar on all seven calibratable width terms at once; PART D which term to trim (WIN_SHOCK vs REGIME_SHIFT); PART E the case-level window set against the live 11.4 % dip; PART F the candidate shipped sets. | `numbers_widthcheck_2026-12-22.json` |
| `numbers_rhodrift_2026-12-22.py` | How fast reported deaths are pulling away from reported cases. PART A measures the death-minus-case growth differential three ways; PART B sweeps `RHO_BETA` through the whole model on all and on plateau origins; PART C splits the death bias by origin block and horizon; PART D compares a LEVEL correction with the DRIFT one. | `numbers_rhodrift_2026-12-22.json` |
| `numbers_rhocheck_2026-12-22.py` | Model-free, direct measurement: which trailing window set, at which shrinkage, best predicts the d/c ratio actually realised over the next 1 and 4 weeks. | `numbers_rhocheck_2026-12-22.json` |
| `numbers_backtest_2026-12-22.py` | Rolling-origin backtest of the shipped procedure over **24 weekly origins (2026-06-30 … 2026-12-08) at `REPORT_LAG = 4`**, which reproduces this round's frame (Friday/Thursday anchors, 9- and 10-day `+1` bridges). Parts A–F sweep persistence, level sets, death-level sets, ratio shrinkage, widths, growth-window sets, dependence and report lag, and score the three baselines on identical points. | `numbers_backtest_2026-12-22.json` |
| `numbers_confirm_2026-12-22.py` | Final confirmation of the candidate shipped set before anything is written: like-for-like against round 2026-12-15's set in this round's frame, the death-level/shrinkage grid, **this round's four changes one at a time and together**, the trim ladder's two neighbours, the final scorecard with PIT, by-horizon coverage and origin-level coverage SEs, the baselines on identical points, and **C3c, the weighted interval score against all three baselines**. | `numbers_confirm_2026-12-22.json` |
| `numbers_forecast_2026-12-22.py` | **The generator.** Writes the CSV. Every value is a quantile of the simulated joint predictive distribution; nothing is hand-entered. | `forecasts/numbers/2026-12-22_full.csv`, `numbers_params_2026-12-22.json` |
| `numbers_trace_2026-12-22.py` | The audit trail: the deterministic central path, implied band widths, probabilities, scenario placement (every scenario factor computed live from the series), the level sensitivity, the realised `RHO_MAX` clip fractions, and the comparison with the previous round. | `numbers_trace_2026-12-22.json` |
| `numbers_validate_2026-12-22.py` | Independent re-derivation of the frame from the series and **1 138 assertions** on the written file. | stdout: `1138 checks, 0 failures` |

---

## 2. Frame

* `forecast_date` = **2026-12-22** (pipeline runtime contract; today, UTC).
* Information cutoff = **2026-12-22T00:58Z**. Everything used was published at or before it.
* Country = **DRC** only.
* `anchor_date` = the latest date on or before the cutoff on which the DRC series reports
  either cumulative confirmed cases or deaths = **2026-12-18 (Friday)**. Both metrics are
  present on that row, so each metric's anchor is its own value on that date:
  **cases 13 566**, **deaths 6 800**. Re-derived independently from the file by
  `numbers_validate_2026-12-22.py`, which asserts all three values, and corroborated three
  days back by the ECDC update of 2026-12-17 (13 392/6 710 at the 12-15 row — exactly) and
  thirty-one days back by WHO DON630 (11 613/5 678 at 2026-11-17 — again exactly).
* Horizons = the first four Sundays strictly after `forecast_date`:

| horizon | `horizon_date` | `days_from_anchor` | `new` covers | days |
|---|---|---|---|---|
| +1 | 2026-12-27 | **9** | 2026-12-19 → 2026-12-27 inclusive | **9** |
| +2 | 2027-01-03 | 16 | 2026-12-28 → 2027-01-03 | 7 |
| +3 | 2027-01-10 | 23 | 2027-01-04 → 2027-01-10 | 7 |
| +4 | 2027-01-17 | 30 | 2027-01-11 → 2027-01-17 | 7 |

`cumulative` = the reported cumulative count on `horizon_date`.

**Three frame facts drive this round and must be stated.**

1. **`+1` is a NINE-day bridge, one day longer than last round's.** The feed lags the
   forecast date by four days, not three, because the 2026-12-19 row carries recovered and
   isolation fields but **neither confirmed metric**. By the task's own anchor rule
   ("the latest date … on which the series reports either cumulative confirmed cases or
   deaths") that row cannot be the anchor, so the anchor is Friday 12-18 and `+1` runs
   Saturday-to-Sunday-inclusive over nine days while +2…+4 are plain seven-day weeks.
   Consequences:
   * The `+1` `new` median is **not** comparable with last round's: 515 over 8 days then,
     533 over 9 days now. **Per day** the two are 64.4 and 59.2 — a 8.1 % reduction, which
     is the real change (§6.4).
   * Every backtest, sweep and confirmation runs at **`REPORT_LAG = 4`** on Tuesday origins,
     which reproduces the live frame: `numbers_confirm_2026-12-22.json` records
     `anchor weekdays: ['Fri','Thu'] | +1 bridge lengths: [9, 10]` over the 24 origins.
     **Because the frame changed, this round's backtest scores are NOT directly comparable
     with round 2026-12-15's**, which ran at lag 3. Backtest PART A3 prices the difference
     on identical parameters: case `new` MAE 0.1798 at lag 2, 0.1933 at lag 3, **0.2014 at
     lag 4** — a longer bridge is simply harder. The lag-4 frame alone costs **4.2 % of
     case MAE** relative to lag 3 at identical parameters, so that much of this round's
     higher MAE is frame, not model.
   * A four-day lag is not new: it occurred at the 2026-08-28, 09-18, 10-02 and 11-20
     anchors as well, and a 10-day bridge occurred at 2026-08-20.
2. **Christmas is inside `+1` and New Year inside `+2`.** Last round the same two calendar
   dates sat one horizon later. `+3` (01-04 → 01-10) is the first post-holiday catch-up
   week. §4.6 says what is and is not done about this.
3. **The `+1` window's day-of-week composition is nine days = two Saturdays, two Sundays,
   one each of Mon–Fri.** Diag block K measures the day-of-week relatives over the 58
   one-day intervals in the last 60 days and the implied `+1` window factor is **1.0027**
   for cases and **0.9844** for deaths. Both are inside the noise of 7–9 observations per
   weekday, so **no day-of-week correction is applied**; it is recorded so that the choice
   is visible rather than implicit.

---

## 3. What the series says

Every figure in this section is computed by `numbers_diag_2026-12-22.py` from
`data/processed/DRC_numerical_data_daily.csv` and recorded in
`numbers_diag_2026-12-22.json`.

### 3.1 Cases: a dip, not a turn

Anchor-aligned weekly totals (each ending on the anchor weekday, Friday), most recent last:

| week ending | 10-16 | 10-23 | 10-30 | 11-06 | 11-13 | 11-20 | 11-27 | 12-04 | 12-11 | **12-18** |
|---|---|---|---|---|---|---|---|---|---|---|
| cases | 501 | 461 | 538 | 464 | 438 | 446 | 492 | 414 | 490 | **408** |
| deaths | 221 | 267 | 255 | 244 | 230 | 243 | 250 | 264 | 286 | **225** |
| d/c | 0.441 | 0.579 | 0.474 | 0.526 | 0.525 | 0.545 | 0.508 | 0.638 | 0.584 | **0.551** |

Over the eleven plateau weeks since 2026-10-09 the case mean is **465.8 ± 38.7** (cv 8.3 %);
the anchor week's 408 is **z = −1.49**, and sits **11.4 % below its own trailing four-week
mean of 460.5**. It is the lowest weekly total since the week ending 2026-09-25 (375).

The trailing per-day ladder has **one outlier and three agreeing windows**:

| window | 7 d | 14 d | 21 d | 28 d | 35 d | 42 d | 56 d | 70 d | 84 d |
|---|---|---|---|---|---|---|---|---|---|
| cases/day | **58.29** | 64.14 | 62.48 | 64.43 | 64.29 | 64.00 | 65.89 | 66.46 | 66.39 |
| deaths/day | **32.14** | 36.50 | 36.90 | 36.61 | 36.23 | 35.67 | 35.66 | 35.50 | 35.10 |

Quasi-Poisson log-linear growth fits on the interval-censored case increments:

| window | 14 d | 17 d | 21 d | 28 d | 35 d | 42 d | 49 d | 56 d | 70 d | 84 d |
|---|---|---|---|---|---|---|---|---|---|---|
| ×/week | 0.831 | 0.912 | 0.981 | 0.964 | 0.981 | 0.994 | 0.993 | 0.979 | 0.985 | 0.991 |
| t | −2.00 | −1.30 | −0.38 | −1.18 | −0.73 | −0.32 | −0.46 | −1.71 | −1.78 | −1.28 |

**No window from 17 to 84 days reaches |t| = 1.8.** The one that reaches |t| = 2 is the
14-day fit on fourteen points, and it reads ×0.831/week, which is within-week shape, not a
trend: the 7-day fit over the same stretch reads ×1.035 (t +0.13). **There is no turning
point in these data**, and none is imposed (§4.1).

**What follows a dip, measured rather than assumed** (diag block P, over all 72 weekly grid
points in the record). For weeks that fall at least 10 % below their own trailing four-week
mean (n = 28), the **next** week runs at

* **1.067 (mean) / 1.093 (median) × the dip**, and
* **0.867 (mean) / 0.907 (median) × the four-week mean**.

Live, with dip 408 and four-week mean 460.5, those two readings bracket **399 – 446** cases.
This is a **partial rebound, not a reversion to the mean**, and it is the reason the level
keeps real weight on the 7-day window (§4.2).

### 3.2 Deaths: last round's excursion has reverted

The weekly d/c ratio ran **0.6377 → 0.5837 → 0.5515** over the last three weeks. Against its
own preceding eight-week baseline (mean 0.5473, sd 0.0512) the anchor week is **z = +0.08**
and the fortnight **z = +0.63**. A round ago the same two readings were z = +1.22 and
**z = +3.26**. The excursion that dominated the last two rounds is gone, and the estimator
read it without any parameter change: **rho falls 0.5837 → 0.5670**.

What has *not* gone is the long-run drift. OLS on log weekly d/c (rhodrift PART A2):

| trailing | 6 wk | 8 wk | 10 wk | 12 wk | 14 wk | 18 wk |
|---|---|---|---|---|---|---|
| ×/week | 1.0196 | 1.0253 | 1.0213 | 1.0169 | 1.0164 | 1.0083 |
| t | +1.00 | +2.28 | +2.14 | +2.42 | **+3.24** | +2.20 |

Positive at every window and significant at 8–18 weeks. The QP death-minus-case differential
over the growth-window set is **+0.001509/day = ×1.0106/week** — positive, but roughly half
of last round's +0.003352/day. §4.4 is where that is priced.

### 3.3 Reporting artefacts

* **No revisions.** Block N re-reads six historical rows and all six still carry exactly the
  values earlier rounds recorded. The ledger is append-only in practice.
* **One bulk reclassification in 211 days** (2026-07-22: +369 cases/+236 deaths against a
  trailing median of 63/day, ×5.9). **149 dump-free days** have followed. The hazard is kept,
  not retired, because ECDC's standing note says DRC figures are "under continuous review and
  harmonisation" (§4.7).
* **11 whole-row gaps in 211 days**, two of them in the last 90 (2026-11-02 and the live
  2026-12-19). **All 13 Sundays in the last 90 days carry both confirmed metrics**, which is
  what `MISS_PROB = 0.05` on a Sunday horizon date rests on.
* **Daily-increment negative-binomial dispersion** (block G): cases k = 29.4 (14 d), 42.3
  (21), 51.0 (28), 29.4 (42), 30.7 (56); deaths k = 25.1, 30.8, 37.3, 37.6, 47.9. Both feed
  §4.5 as measurements, not choices.
* **Right-truncation**: the live `+1` window begins the day after the anchor, so there is no
  partially-reported window inside the forecast. The four-day feed lag is carried in the
  frame (nine-day bridge), not in a nowcast.

### 3.4 Cross-check against ECDC, and the province mix

The ECDC updates of 2026-12-10 and 2026-12-17 give province cuts that sum **exactly** to the
in-repo rows for 2026-12-08 and 2026-12-15:

* 12-08 cut: 8 491 + 3 716 + 601 + 120 + 13 + 10 + 3 + 2 = **12 956**; deaths **6 445**.
* 12-15 cut: 8 647 + 3 982 + 613 + 121 + 13 + 11 + 3 + 2 = **13 392**; deaths **6 710**.
* Week increments: **+436 cases / +265 deaths**, and the in-repo series gives
  13 392 − 12 956 = **436** and 6 710 − 6 445 = **265**. Identical.

Within that week **Nord-Kivu supplied 266/436 = 61.0 % of new confirmed cases**, against
54 % the week before and 49.5 % the week before that. Nord-Kivu's cumulative reported d/c is
**0.571** against Ituri's **0.478**, so a rising Nord-Kivu share raises the national ratio
mechanically. **This is used only to keep the sign of `RHO_BETA` positive, never to size it**
(§4.4); no ECDC number enters the model.

### 3.5 Programme context, and what it is allowed to do here

**Contact follow-up has fallen sharply: 85.1 % (11-24 cut) → 81.6 % (12-08) → 74.4 %
(12-15).** Health-zone extent is unchanged at 69/178 for a fourth consecutive cut. WHO
reported on 2026-12-07/08 that escalating conflict has closed health facilities and blocked
supply movement in Ituri and is expected to drive resurgence in areas previously under
control. CDC CFA still assesses the large-sustained-outbreak scenario as most likely, with
moderate confidence, and records that reported case numbers have "recently stabilized" while
the true growth rate remains uncertain.

Two consequences, and only two:

1. **It is a reason not to read the 11.4 % case dip as a turning point.** A weakening
   contact-tracing system detects fewer cases, so a fall in *reported* confirmed cases is at
   least as consistent with falling ascertainment as with falling incidence. The forecast is
   of reported counts, so either reading points the same way — toward the recent level — but
   it is one more reason not to forecast a rebound to the four-week mean (§4.2).
2. **It is a reason the width trim stops at ×0.90 and not further** (§4.5). The calm
   stretch the plateau origins describe is exactly what the WHO statement says is at risk.

Neither moves a median by hand. No number from any web source is used as a count.

---

## 4. Method, and every judgment call in it

The model is a **joint path simulator over the four reported increments**. 200 000 paths;
on each path a daily log-intensity for cases is built, integrated over each window, hit with
reporting and counting noise, and converted to deaths through a drifting death:case ratio;
cumulative is accumulated **on each path**, so no quantile is ever added to another. All
PARAMS and their evidence live in `numbers_model_2026-12-22.py`; the shipped values are
mirrored into `numbers_params_2026-12-22.json`.

### 4.1 Growth — the trend, shrunk toward persistence

`r_fit` is the weighted mean of the QP fits of §3.1 over windows 14/21/28/35/42/49/56 with
weights 0.12/0.12/0.12/0.16/0.16/0.16/0.16:

```
r_fit = 0.12(−0.0264439 − 0.0028064 − 0.0051755)
      + 0.16(−0.0027586 − 0.0009066 − 0.0009979 − 0.0030004)
      = −0.0041311 − 0.0012262 = −0.0053573 /day   (×0.9632/week)
```

That is then shrunk toward pure persistence (`r = 0`):

```
r0 = (1 − GROWTH_PERSISTENCE_WEIGHT) × r_fit = 0.50 × (−0.0053573) = −0.0026786 /day
                                                              = ×0.98142 /week
```

**`GROWTH_PERSISTENCE_WEIGHT` 0.54 → 0.50**, by the same rule as every previous round: the
case-bias zero-crossing of the rolling-origin backtest in this round's frame (backtest
PART A, 24 origins, lag 4):

| w | 0.00 | 0.30 | 0.45 | **0.50** | 0.55 | 0.60 | 0.70 | 1.00 |
|---|---|---|---|---|---|---|---|---|
| case bias | −0.0481 | −0.0194 | −0.0051 | **+0.0000** | +0.0045 | +0.0093 | +0.0188 | +0.0473 |
| case MAE | 0.2279 | 0.2110 | 0.2048 | **0.2028** | 0.2009 | 0.1995 | 0.1959 | 0.1872 |

The crossing is at **0.500**. **What is given up is stated**: case MAE falls monotonically in
w, so on a plateau pure persistence is the better *point* forecast — exactly what the
published rolling-origin evaluation of this outbreak found. The bias-centring rule is kept
anyway, because a centred median is what the nineteen quantile columns are built around, and
because the whole-distribution score is what this forecast is judged on (§6.2: the shipped
distribution beats flat persistence on weighted interval score by 16 % for cases and 15 %
for deaths, while losing to it by 4 % on median MAE).

The drawn growth rate is damped weekly (`DAMP = 0.85`, symmetric, so a drawn rebound damps
too). **Deceleration is applied to the RATE, never imposed on the LEVEL** — no saturating
curve is fitted, following the published finding that the Gompertz candidate was the
worst-calibrated at every horizon in this outbreak.

### 4.2 Case level — the 11.4 % dip

Each trailing window's mean daily rate is re-centred from its own midpoint to the anchor at
`r0`, then blended:

| window | 7 d | 14 d | 21 d | 28 d |
|---|---|---|---|---|
| raw /day | 58.2857 | 64.1429 | 62.4762 | 64.4286 |
| re-centred to anchor | 57.7418 | 62.9514 | 60.7435 | 62.0572 |
| **weight** | **0.40** | **0.30** | **0.20** | **0.10** |

```
L0 = 0.40(57.7418) + 0.30(62.9514) + 0.20(60.7435) + 0.10(62.0572)
   = 23.0967 + 18.8854 + 12.1487 + 6.2057 = 60.3366 cases/day = 422.4 /week
```

**`LEVEL_WINDOW_WEIGHTS` {7:.50, 14:.30, 21:.20} → {7:.40, 14:.30, 21:.20, 28:.10}.**
Three reasons, in order of weight:

1. **Backtest.** Case MAE 0.2043 (7-only), 0.2014 (old set), **0.1998 (this set)**, 0.1993
   ({7:.35,.30,.20,28:.15}), 0.1972 (equal-4), 0.2039 (14-only); cumulative cov90 0.94/0.92
   here against 0.94/0.90 at the old set (backtest PART D, widthcheck PART E). MAE improves
   monotonically toward equal weighting.
2. **The 28-day window is day-of-week complete.** All four windows are whole numbers of
   weeks back from the anchor, so none of them is contaminated by the anchor falling on a
   Friday this round and a Saturday last round.
3. **Equal-4 is not taken**, despite having the best MAE, because diag block P (§3.1) says a
   dipped week is followed by a partial rebound toward the dip, not a reversion to the
   four-week mean, and because equal-4 has the *worst* `new` cov50 in the column (0.67).

**Live the whole column is worth 1.7 %**: 7-only puts the `+1`…`+4` medians at
[509, 393, 393, 386] and 14-only at [555, 428, 428, 421], with the shipped set at
[532, 411, 410, 403] (trace §7; the trace's own simulation differs from the shipped CSV's
by at most one count at +1/+2 — Monte Carlo noise at 200 000 paths, not a discrepancy). Against last round's 6.5 % spread this is a small call.

### 4.3 Death level — the ratio

`rho` is a **direct** quotient: the weighted trailing death rate over the weighted trailing
case rate, both over the *same* window set `{7:.35, 14:.30, 21:.20, 28:.15}`, so the
re-centring factor cancels exactly.

```
D0_raw = .35(32.1429) + .30(36.5000) + .20(36.9048) + .15(36.6071) = 35.0720 deaths/day
L0_raw = .35(58.2857) + .30(64.1429) + .20(62.4762) + .15(64.4286) = 61.8024 cases/day
rho_direct = 35.0720 / 61.8024 = 0.567487
rho        = 0.95 × 0.567487 + 0.05 × (1498/2688 = 0.557292) = 0.566977
```

**The window set is HELD**, and this round it barely matters: live `rho` spans only 0.5515
({7:1.0}) to 0.5701 (equal-4) — **3.4 %, against 12.8 % a round ago**. The standing tension
is unchanged in direction: the whole-model backtest prefers recency (death MAE 0.2506 at
{7:1.0} vs 0.2561 here, PART A4) while the direct ratio-prediction measurement prefers
smoothing (1-week ratio MAE 0.03543 at {7:1.0} *even at its own best shrinkage*, vs 0.03247
at {7:.30,.30,.25,.15} and 0.03242 at equal-4; 4-week 0.03002 vs 0.0262; rhocheck PART A).
The direct measurement isolates the question being decided and is the larger effect, so it
wins, as at every previous round. `RHO_SHRINK_LONG = 0.05` is held as a token six-week
stabiliser; live it moves rho by 0.09 %.

### 4.4 Ratio drift — `RHO_BETA` held at +0.012

On each path `rho` drifts as `rho0 × (RHO_BETA + RHO_SLOPE_SD·t₅) × weeks` plus per-window
Student-t(4) noise, clipped to [0.25, 0.95].

* **Direct measurements** (§3.2): ×1.0083 to ×1.0253 per week across 6–18-week OLS windows,
  t up to +3.24; QP differential ×1.0106/week.
* **Whole-model crossings** (rhodrift PART B): all-origin death bias +0.0239 at β = 0.012,
  +0.0136 at 0.016 → crossing **≈ +0.021**; the 14 plateau origins give +0.0006 at 0.008 and
  −0.0104 at 0.012 → crossing **≈ +0.008**.
* **+0.012 sits between the two crossings and below their midpoint (+0.0145)**, deliberately,
  because the weekly d/c has now fallen twice running and only the long-run trend is left to
  carry. Worth ~3.3 % of the death level at +4, about 8 deaths in that week.
* `RHO_ADJ` is still **not** used. A level correction of 1.03 would zero the all-origin death
  bias, but on the plateau origins the bias is already −0.010 at the shipped set, so a level
  correction would over-shoot exactly where the live forecast sits.
* The `RHO_MAX = 0.95` guard binds on **0.08 % / 0.12 % / 0.29 % / 0.76 %** of paths at
  +1…+4 (trace §4) — a guard, not a forecast.

### 4.5 Width — the one real change this round

**Two independent instruments said the bands were too wide, and they are not the same
instrument.**

* The rolling-origin backtest re-running *today's* procedure on history (24 origins, lag 4):
  `new` cov50 **0.66** cases / **0.59** deaths against a 0.50 target; cov90 **0.96 / 0.93**
  against 0.90.
* `numbers_priorcheck_2026-12-22.py` scoring the **21 forecasts this task actually issued**
  against what the series has since reported — 148 closed windows: cases cov50 **0.70**,
  cov90 **0.96**; deaths cov50 **0.66**, cov90 **0.96**.

**Every calibratable width term was therefore multiplied by 0.90:**

| term | was | now |
|---|---|---|
| `LEVEL_LOGSD` | 0.065 | **0.059** |
| `GROWTH_SD` | 0.021 | **0.019** |
| `RW_SD` | 0.0145 | **0.0131** |
| `WIN_SHOCK_SD` | 0.122 | **0.110** |
| `REGIME_SHIFT_SD` | 0.105 | **0.095** |
| `RHO_EPS_SD` | 0.075 | **0.068** |
| `RHO_SLOPE_SD` | 0.050 | **0.045** |

**Why ×0.90 and not more.** The trim ladder (widthcheck PART C) shows the binding constraint
is **cumulative cov90**, not `new` cov50:

| trim | C `new` c50/c90 | D `new` c50/c90 | **cum c90 (cases/deaths)** |
|---|---|---|---|
| ×1.00 | 0.66 / 0.96 | 0.59 / 0.93 | 0.94 / 0.90 |
| ×0.95 | 0.63 / 0.96 | 0.57 / 0.93 | 0.93 / 0.90 |
| **×0.90** | **0.59 / 0.96** | **0.57 / 0.92** | **0.92 / 0.89** |
| ×0.85 | 0.58 / 0.96 | 0.52 / 0.92 | 0.91 / 0.87 |
| ×0.80 | 0.54 / 0.93 | 0.50 / 0.92 | 0.88 / 0.84 |
| ×0.70 | 0.51 / 0.93 | 0.47 / 0.90 | 0.83 / 0.82 |

**×0.90 is the largest trim at which the deaths cumulative cov90 is still at its target.**

**The structural tension is published, not resolved.** `new` cov50 only falls 0.66 → 0.59
(cases) and 0.59 → 0.57 (deaths), because most of that width lives in `LEVEL_LOGSD` and
`REGIME_SHIFT_SD`, which are *per-path multipliers common to all four windows*: they inflate
`new` and `cumulative` together. Trimming the terms that affect `new` alone does almost
nothing — widthcheck PART D moves `WIN_SHOCK_SD` 0.122 → 0.090 and `new` cov50 goes 0.66 →
0.64; PART A moves `K_DAY_CASES` 30 → 42 and it goes 0.66 → 0.64. So the only way to centre
`new` cov50 is to shrink the shared terms, which takes cumulative cov90 to 0.88/0.84. That
trade is declined.

**Counter-evidence, published not hidden.** On the 11 plateau origins alone the model is far
wider still — `new` cov50 0.87/0.87, cov90 1.00/1.00, cumulative cov90 1.00/1.00 — which
would argue for a much larger trim. It is not taken, for two reasons: the all-origin record
is the one that contains the regime changes a four-week forecast has to survive, and WHO said
on 2026-12-07/08 that escalating conflict is expected to drive resurgence in areas previously
under control (§3.5), i.e. the calm stretch is exactly what is at risk.

**Measured, not chosen.** `K_DAY_CASES` held at **30.0** (middle of the 14/42/56 cluster:
29.4/29.4/30.7); `K_DAY_DEATHS` **34.0 → 37.0** (middle of the 28/42/56 cluster:
37.3/37.6/47.9). Both are worth ≤ 0.01 of any coverage reading and are reported because the
rule is the rule.

**How the width changes across horizons.** The implied log-sd of the predictive distribution
(trace §3):

| | +1 | +2 | +3 | +4 |
|---|---|---|---|---|
| `new` cases | 0.219 | 0.304 | 0.367 | 0.424 |
| `new` deaths | 0.267 | 0.353 | 0.421 | 0.490 |
| `cumulative` cases | 0.0085 | 0.0148 | 0.0227 | 0.0320 |
| `cumulative` deaths | 0.0117 | 0.0194 | 0.0293 | 0.0412 |

`new` widens with horizon because the drawn growth rate compounds and the random walk
accumulates; deaths are always wider than cases at the same horizon because the ratio carries
its own per-window noise *and* its own drift uncertainty on top of the case noise.
`cumulative` is far tighter in relative terms because the anchor (13 566 / 6 800) is known
and only the increment is uncertain; it widens with horizon because more increments
accumulate. `+1` is the widest `new` band per *day* of any horizon relative to its own
length because it carries the holiday reporting term (§4.6) on top of a nine-day window.

### 4.6 The year-end windows — uncertainty only, never a level shift

`+1` covers 2026-12-19 → 12-27 (Christmas inside) and `+2` covers 12-28 → 2027-01-03
(New Year inside); `+3` is the catch-up week.

**The series begins 2026-05-14 and contains no previous year-end. There is no in-repo
evidence with which to size a holiday effect, and none is invented.** Therefore:

* **NO holiday effect is put into the LEVEL.** The medians are not moved down for Christmas
  or New Year, because nothing measurable says they should be. If reporting does pause over
  the holidays, these medians will be too high at `+1`/`+2` and too low at `+3` — that is the
  single most likely way this forecast is wrong, and it is stated here rather than hedged
  into the median.
* **Extra reporting-schedule UNCERTAINTY is added, and only there.** The chance that the
  horizon-date sitrep is missing is doubled (`HOLIDAY_MISS_PROB = 0.10` vs `MISS_PROB = 0.05`)
  on `+1` and `+2`; the per-window reporting shock is widened in quadrature
  (`HOLIDAY_WIN_SHOCK_EXTRA = 0.045`, giving √(0.110² + 0.045²) = 0.1189, +8.1 % of band
  width) on `+1`, `+2` **and** `+3`, because a catch-up week is as irregular as the weeks it
  catches up for. The missed-report mechanism **conserves counts** — whatever one window
  loses the next gains — so it moves the `+1` median by a handful of cases and leaves the
  later medians essentially unchanged.
* `HOLIDAY_WIN_SHOCK_EXTRA` is **held at 0.045** even though `WIN_SHOCK_SD` itself was
  trimmed 10 %, so the holiday term is now a larger share of the `+1` band than it was of
  last round's `+2` band. That is deliberate: the uncertainty it represents did not shrink
  because the backtest said *ordinary* weeks are quiet.
* **Both parameters are inert at every backtest origin** (every backtest horizon date is
  before 2026-12-24), so **no score in any sweep is affected by them**. They are a declared
  judgment call, sized small.

### 4.7 Dependence between horizons — and why quantiles are not added

The CSV's four `new` rows and four `cumulative` rows per metric are **marginals of one joint
distribution over 200 000 sample paths**. The dependence is carried by four mechanisms:

1. **`LEVEL_LOGSD = 0.059`** — one anchor-level draw per path, shared by all four windows and
   both metrics.
2. **`REGIME_SHIFT_SD = 0.095`** — one persistent multiplicative step per path, shared by all
   four windows and both metrics. In quadrature with (1) this is √(0.059² + 0.095²) =
   **0.1118**, which is what the cumulative bands actually see (0.1235 last round).
3. **`GROWTH_SD = 0.019` with t(5) tails and `RW_SD = 0.0131`** — a per-path growth rate and
   a random walk, both of which compound with horizon, so a path that is high at +2 is more
   likely to be high at +4.
4. **`RHO_SLOPE_SD = 0.045`** — one death-specific ratio slope per path; this is the only
   term that makes the *death* cumulative band wider than the case one in relative terms.

Independent across windows, and therefore averaging out in `cumulative`:
`WIN_SHOCK_SD = 0.110` (shared by cases and deaths within a window, because they come out of
the same sitrep), the negative-binomial counting noise, the missed-sitrep draw and the bulk
reclassification hazard (`DUMP_HAZARD_PER_DAY = 0.004`, median +250 cases with 0.60 of that
in deaths — one event in 211 days, 149 dump-free days since).

**Consequently `cumulative = anchor + Σ new` holds on every path but NOT quantile by
quantile.** Only at `+1` does each cumulative quantile equal anchor + the matching `new`
quantile, because there is only one increment; the generator re-asserts that identity exactly
after rounding, and the validator checks all nineteen columns. At +2…+4 the cumulative
quantiles are genuinely narrower than the sum of the `new` quantiles, which is correct.

---

## 5. Interventions inside the forecast window

**No pharmaceutical intervention effect is modelled, because the evidence says there is none
to model.** The CDC CFA assessment (2026-11-02, re-fetched at this cutoff and unchanged)
records that **no vaccine approved for this virus exists**, that whether existing or candidate
vaccines are effective against it is unclear, and that an effective option *would* speed
control if one arrived. Nothing published at or before the cutoff reports one arriving.

**Non-pharmaceutical effects are modelled only as uncertainty, in both directions, and not as
a median shift.** The relevant published signals are:

* **Deteriorating case-finding** — contact follow-up 85.1 % → 81.6 % → **74.4 %** over three
  ECDC cuts; 69/178 health zones unchanged. This cuts *reported* counts downward and true
  incidence upward; the forecast is of reported counts, so it is one reason the level stays
  near the recent dip rather than rebounding (§4.2), and a reason not to trim width further.
* **Conflict** — WHO (2026-12-07/08) expects escalating conflict to drive resurgence in areas
  previously under control, with facilities closed and supply movement blocked in Ituri. This
  cuts upward on true incidence and ambiguously on reported counts. It is carried in
  `REGIME_SHIFT_SD` (a persistent per-path step in either direction) and in the holiday
  reporting term, not in the median.
* **No geographic expansion** in four consecutive ECDC cuts, and CDC CFA's observation that
  reported numbers have "recently stabilized".

A median that moved for any of these would be a judgment the data cannot support at four
weeks. **A turning point is not imposed** (§3.1: no QP window from 17 to 84 days reaches
|t| = 1.8). What the model *does* carry is a mild fitted decline, shrunk by half toward
persistence — `r0 = ×0.98142/week` — which is what the series itself says.

---

## 6. Benchmarks, calibration, and the previous round

### 6.1 The three series-only baselines, at this anchor

Computed by `nm.baselines()` from the series alone, each scaled to its own window length
(`+1` = 9 days):

| | +1 (9 d) | +2 | +3 | +4 |
|---|---|---|---|---|
| **B1** flat last-7-day total — cases | 525 | 408 | 408 | 408 |
| **B1** — deaths | 289 | 225 | 225 | 225 |
| **B2** two-week growth continued — cases | 415 | 268 | 224 | 186 |
| **B2** — deaths | 213 | 130 | 102 | 80 |
| **B3** 8-week log-linear trend — cases | 535 | 408 | 399 | 391 |
| **B3** — deaths | 327 | 255 | 256 | 257 |
| **SHIPPED median** — cases | **533** | **412** | **410** | **403** |
| **SHIPPED median** — deaths | **305** | **238** | **239** | **237** |

The shipped case path sits essentially **on B3 and just above B1** — it is a flat path with a
1.9 %/week decline, between the dip (408) and the four-week mean (460). **B2 is rejected on
its face**: it reads the single ratio 408/490 = 0.833 as a growth rate and extrapolates it to
186 cases a week by +4, which is a 54 % collapse off two noisy weekly totals. The shipped
death path sits **between B1 (225, the dipped week) and B3 (255, the 8-week trend)**, because
the modelled ratio 0.5670 is between the anchor week's 0.5515 and the 21-day 0.5907.

### 6.2 Do the baselines beat the model? Scored on 90 identical points

Rolling-origin, 24 origins, this round's frame (`numbers_confirm_2026-12-22.json`, C3b/C3c):

| | cases MAE | cases bias | **cases mean WIS** | deaths MAE | deaths bias | **deaths mean WIS** |
|---|---|---|---|---|---|---|
| **SHIPPED** | 0.2013 | **+0.0008** | **88.19** | 0.2565 | +0.0191 | **56.76** |
| B1 flat | **0.1942** | +0.0490 | 102.55 | **0.2492** | +0.0854 | 65.45 |
| B2 growth-continued | 0.4834 | −0.0213 | 533.34 | 0.6408 | +0.0112 | 339.46 |
| B3 8-week trend | 0.2633 | −0.1401 | 176.04 | 0.4666 | −0.3282 | 217.40 |

**This is reported honestly in both directions.** On **median point accuracy** B1 beats the
shipped model by 3.5 % for cases and 2.8 % for deaths — the known result for a naive
persistence baseline on a plateau, and the same result the published rolling-origin
evaluation of this outbreak reported. On the **whole-distribution score that this task
actually asks for** — a 19-quantile forecast — the shipped model beats every baseline:

| relative mean WIS | cases | deaths |
|---|---|---|
| B1 / SHIPPED | **1.163** | **1.153** |
| B2 / SHIPPED | 6.048 | 5.981 |
| B3 / SHIPPED | 1.996 | 3.830 |

B1 also carries a **+0.049 case bias and +0.085 death bias** against the shipped model's
+0.001 and +0.019, i.e. the flat baseline systematically over-forecasts because it anchors on
whatever the last week happened to be. The shipped model's advantage is calibration and
centring, not point sharpness, and that is the right trade for this deliverable.

### 6.3 What the previous rounds actually did — and the prior forecast for this window

`numbers_priorcheck_2026-12-22.py` scores all 21 prior rounds. A window counts only when
**both** endpoints are reported dates for that metric; nothing is interpolated.

**148 fully-closed windows:**

| | n | bias (mean log obs/median) | MAE | cov50 | cov90 |
|---|---|---|---|---|---|
| cases | 74 | +0.0067 | 0.162 | **0.70** | **0.96** |
| deaths | 74 | +0.0435 | 0.178 | **0.66** | **0.96** |
| cases, last 5 rounds | 14 | +0.0229 | 0.040 | 1.00 | 1.00 |
| deaths, last 5 rounds | 14 | +0.1182 | 0.120 | 0.86 | 1.00 |

Two things follow, and both changed this round's parameters:

1. **The intervals have been too wide, on issued forecasts, over 148 windows** — §4.5's trim.
2. **Deaths have been under-forecast recently** (+0.118 over the last five rounds) — which is
   the drift the late-November/early-December d/c surge created, and which `RHO_BETA = +0.012`
   is already carrying. Since that surge has now reverted (§3.2), the parameter is held rather
   than raised.

**The prior forecast for a horizon that has since passed.** Round 2026-12-15's `+1` horizon
is **2026-12-20**, which the series has **not yet reached** (it ends 12-18), so it cannot be
scored — it is reported pro-rated and excluded from every aggregate:

| round | metric | window | elapsed | observed | pro-rated | prior median | ratio |
|---|---|---|---|---|---|---|---|
| 2026-12-15 | cases +1 | 12-12 → 12-20 | 6/8 d | 356 | 474.7 | 515 | **0.922** |
| 2026-12-15 | deaths +1 | 12-12 → 12-20 | 6/8 d | 202 | 269.3 | 302 | **0.892** |
| 2026-12-08 | cases +2 | 12-13 → 12-20 | 5/7 d | 288 | 403.2 | 450 | 0.896 |
| 2026-12-08 | deaths +2 | 12-13 → 12-20 | 5/7 d | 165 | 231.0 | 262 | 0.882 |
| 2026-12-01 | cases +3 | 12-13 → 12-20 | 5/7 d | 288 | 403.2 | 465 | 0.867 |

Windows that **did** close since the last round was issued:

| round | metric | window | observed | median | ratio | in 50 %? |
|---|---|---|---|---|---|---|
| 2026-12-08 | cases +1 | 12-05 → 12-13 (8 d) | 520 | 513 | 1.014 | yes |
| 2026-12-08 | deaths +1 | 12-05 → 12-13 (8 d) | 303 | 297 | 1.020 | yes |
| 2026-12-01 | cases +2 | 12-06 → 12-13 | 438 | 467 | 0.938 | yes |
| 2026-12-01 | deaths +2 | 12-06 → 12-13 | 251 | 245 | 1.024 | yes |
| 2026-11-24 | cases +3 | 12-06 → 12-13 | 438 | 433 | 1.012 | yes |
| 2026-11-24 | deaths +3 | 12-06 → 12-13 | 251 | 232 | 1.082 | yes |

**What this round changed as a result.** The pro-rated readings all cluster at **0.87–0.92**,
i.e. the issued forecasts are running 8–13 % *above* what the series is printing — a mild,
consistent over-forecast concentrated in the most recent days, which is the same 11.4 % case
dip §3.1 measures. Two responses, both already described:

* The level moved **toward** the recent data, not away from it — `GROWTH_PERSISTENCE_WEIGHT`
  0.54 → 0.50 (more weight on persistence at `r = 0`, less on the fitted trend) and a level
  set whose live value is 422/week, between the dip (408) and the four-week mean (460). The
  `+1` **per-day** median accordingly fell 64.4 → 59.2.
* The **width trim** (§4.5), driven by the cov50 = 0.70 / cov90 = 0.96 readings in the same
  file.

**What this round deliberately did NOT change.** The under-forecasting of deaths in the last
five rounds is not answered with a further `RHO_BETA` increase or a `RHO_ADJ` level
correction, because the ratio excursion that caused it has reverted (§3.2) and the plateau
origins already show a slightly *negative* death bias at the shipped set.

### 6.4 Final scorecard at the shipped set

24 origins, 90 scored points per metric per type, this round's frame
(`numbers_confirm_2026-12-22.json`, C3). Coverage SEs are quoted at the origin level.

| | bias | MAE | RMSE | cov50 (target 0.50) | cov90 (target 0.90) |
|---|---|---|---|---|---|
| `new` cases | +0.0008 | 0.2013 | 0.2735 | 0.58 (SE 0.102) | 0.96 (SE 0.061) |
| `new` deaths | +0.0191 | 0.2565 | 0.3573 | 0.53 (SE 0.102) | 0.92 (SE 0.061) |
| `cumulative` cases | +0.0070 | 0.0488 | 0.0802 | 0.51 (SE 0.102) | 0.93 (SE 0.061) |
| `cumulative` deaths | +0.0220 | 0.0750 | 0.1319 | 0.52 (SE 0.102) | 0.89 (SE 0.061) |

By horizon, `new` cases cov50 0.58/0.65/0.59/0.48 and cov90 0.96/0.96/0.95/0.95; `new` deaths
cov50 0.58/0.52/0.50/0.52 and cov90 0.92/0.91/0.91/0.95. PIT histograms are close to flat
(cases `new` [3,11,11,11,13,10,12,7,8,4]; deaths `new` [2,12,13,8,14,10,9,9,5,8]) with a
residual deficit in the top decile, which the Student-t(4) ratio noise is there to carry.

Before/after, like for like in this frame (C0):

| | C bias | C MAE | C c50 | D bias | D MAE | D c50 | cum c90 |
|---|---|---|---|---|---|---|---|
| round 2026-12-15 set | +0.0036 | 0.2015 | 0.64 | +0.0239 | 0.2561 | 0.61 | 0.94/0.90 |
| **SHIPPED 2026-12-22** | **+0.0008** | **0.2013** | **0.58** | **+0.0191** | 0.2565 | **0.53** | 0.93/0.89 |

Each change on its own (C2): persistence 0.50 alone moves case bias +0.0036 → −0.0001; the
level set alone moves case MAE 0.2015 → 0.2000 and deaths cumulative cov90 0.90 → 0.92;
`K_DAY_DEATHS` alone moves nothing measurable; the width trim alone moves case `new` cov50
0.64 → 0.60 and deaths 0.61 → 0.57. The neighbours are shown too: untrimmed widths give
cov50 0.63/0.61, trim ×0.80 gives 0.52/0.48 but cumulative cov90 0.90/**0.86**.

### 6.5 Where this forecast sits among live scenarios

Every factor below is computed from the series at run time, not typed in (trace §6). The
percentile is the shipped predictive distribution's own percentile for the `+4` cumulative.

| case scenario | +1…+4 weekly | cum +4 | percentile |
|---|---|---|---|
| +10 %/week re-acceleration | 593, 507, 558, 614 | 15 838 | 82 |
| flat persistence (B1) ×1.000 | 525, 408, 408, 408 | 15 315 | 46 |
| 42-day QP fit ×0.9937 | 520, 402, 400, 397 | 15 285 | 44 |
| 84-day QP fit ×0.9914 | 519, 400, 397, 393 | 15 275 | 43 |
| **SHIPPED MEDIAN** | **533, 412, 410, 403** | **15 355** | **50** |
| 28-day QP fit ×0.9644 | 501, 376, 362, 349 | 15 154 | 32 |
| renewed −15 %/week decline | 426, 281, 239, 203 | 14 716 | 4 |
| 14-day QP fit ×0.8310 | 413, 267, 222, 185 | 14 653 | 3 |

The shipped median sits just above flat persistence and just above every medium-window QP
fit, because the level blend (422/week) is above the dipped anchor week (408). A **renewed
−15 %/week decline is given about 4 %** of probability on the cumulative at +4, and a
**+10 %/week re-acceleration about 18 %** — the distribution is not symmetric in log space
about the plateau; it leans slightly to the upside, which is the `REGIME_SHIFT_SD` term and
the fat-tailed growth draw.

Selected probabilities (trace §4): P(all four weeks below the anchor week's rate) **0.215**;
P(all four above) **0.240**; P(`+4` weekly cases < 350) **0.357**; P(> 550) **0.217**;
P(cumulative cases on 2027-01-10 > 15 000) **0.811**, > 15 500 **0.379**;
P(cumulative deaths on 2027-01-10 > 7 500) **0.911**, > 8 000 **0.309**. The implied median
window d/c ratio runs **0.574 / 0.581 / 0.588 / 0.593** across the four horizons — the
`RHO_BETA` drift, visible.

---

## 7. Key assumptions, and where the data are too thin

1. **No holiday level effect** (§4.6). The series contains no previous year-end. This is the
   largest single way this forecast could be wrong, and it is left in the uncertainty rather
   than guessed into the median.
2. **The ledger is append-only and not revised.** Block N finds no revisions in six re-read
   rows, and the cumulative series never decreases. If DRC harmonises its figures downward
   within the window — which ECDC's standing note explicitly allows — a reported cumulative
   could fall below this forecast's lower bound in a way no term here models. The bulk
   *upward* reclassification hazard is modelled; a downward one is not.
3. **Deaths are posted with cases, not lagged.** Block L: the correlation between 7-day log
   cases and 7-day log deaths peaks at lag 0 (0.889) and falls monotonically to 0.301 at lag
   14. `DEATH_LAG_DAYS = 0`.
4. **The anchor is taken as final.** The 2026-12-19 row carries recovered and isolation but
   no confirmed metrics; this forecast assumes that gap is a reporting lag that the next
   sitrep fills inside the `+1` window, not a change in what is published. If instead the
   confirmed series is being discontinued or re-based, nothing here would catch it.
5. **Plateau persistence is assumed, not a turn.** Eleven weeks at 465.8 ± 38.7, no QP window
   from 17 to 84 days at |t| ≥ 1.8. The model carries a mild decline (×0.981/week) and a
   symmetric regime term; it does **not** encode either the WHO resurgence warning or the
   CDC Scenario-C assessment as a median shift, because neither comes with a number.
6. **Too thin to forecast, and so not forecast:** any holiday reporting pause; any effect of
   the contact-follow-up decline on *reported* counts specifically (the direction is clear,
   the magnitude is not); province-level paths (the series is national only); and the
   relationship between reported and true counts, which is a different task.
7. **Monte Carlo noise.** 200 000 paths; the `+3`/`+4` death medians (239, 237) differ by one
   count from a perfectly monotone path, which is simulation noise, not signal.

---

## 8. Self-check

Run by `numbers_validate_2026-12-22.py` (**1 138 assertions, 0 failures**) and re-run
independently against the written file:

* Header matches the specification exactly, character for character; **16 rows**.
* `forecast_date` 2026-12-22, `anchor_date` 2026-12-18, `country` DRC on every row;
  `days_from_anchor` 9/16/23/30 matching `horizon_date` − `anchor_date` exactly.
* All four `horizon_date`s are Sundays strictly after the forecast date.
* Every value is a **non-negative integer**; every row is **ascending**
  `lo90 ≤ lo80 ≤ … ≤ median ≤ … ≤ hi90`.
* `new` at `+1` covers the **9-day** bridging interval 2026-12-19 → 2026-12-27 inclusive;
  `new` at +2…+4 covers 7 days each.
* **`+1` cumulative = anchor + `+1` new at every one of the nineteen quantiles**
  (13 566 + 375 = 13 941 … 13 566 + 771 = 14 337 for cases; 6 800 + 196 = 6 996 …
  6 800 + 471 = 7 271 for deaths).
* Cumulative quantiles are **≥ anchor** and **non-decreasing across horizons** at every
  quantile, for both metrics.
* Every CSV value is a quantile of the simulated joint predictive distribution written by
  `numbers_forecast_2026-12-22.py`; **nothing is hand-entered**, and the frame is re-derived
  from the series independently by the validator.
* Every current-outbreak figure traces to `data/processed/DRC_numerical_data_daily.csv`;
  every web input is cited with URL and date in §1.2 and is used for context only.
