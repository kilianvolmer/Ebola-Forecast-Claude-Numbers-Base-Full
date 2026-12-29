# DRC — reported confirmed case & death numbers forecast
## Round 2026-12-29 (2026 Bundibugyo virus disease outbreak)

**Deliverable** `forecasts/numbers/2026-12-29_full.csv` — 16 rows, `country = DRC`,
`metric ∈ {cases, deaths}`, `type ∈ {new, cumulative}`, `horizon ∈ {+1…+4}`, median plus
central 10 %…90 % intervals.

**Frame** `forecast_date` 2026-12-29 · information cutoff 2026-12-29T01:14Z ·
`anchor_date` **2026-12-25 (Friday)** · anchors **14 001 confirmed cases / 7 066 confirmed
deaths** · horizons 2027-01-03 (+1), 2027-01-10 (+2), 2027-01-17 (+3), 2027-01-24 (+4) ·
`days_from_anchor` **9 / 16 / 23 / 30**. **`+1` is a nine-day bridge, not a week** (§2);
**New Year falls inside `+1`, and `+2` is the post-holiday catch-up week; Christmas sits at
the anchor itself, just outside the window** — which is why the record finally contains a
year-end and §4.6 can be sized against evidence instead of against nothing.

**Headline** (medians; `new` first, `cumulative` in brackets)

| | +1 2027-01-03 (9 d) | +2 2027-01-10 | +3 2027-01-17 | +4 2027-01-24 |
|---|---|---|---|---|
| cases `new` | **548** (90 % 394–774) | **428** (271–690) | **424** (242–755) | **423** (218–827) |
| cases `cumulative` | **14 549** (14 395–14 775) | **14 986** (14 710–15 399) | **15 420** (14 985–16 083) | **15 852** (15 231–16 845) |
| deaths `new` | **328** (218–494) | **259** (150–443) | **259** (133–492) | **260** (119–544) |
| deaths `cumulative` | **7 394** (7 284–7 560) | **7 660** (7 468–7 946) | **7 926** (7 629–8 384) | **8 194** (7 772–8 875) |

Per day the four case medians are **60.9 / 61.1 / 60.6 / 60.4** — a flat path with a
0.8 %/week decline; the `+1` total is larger only because its window is nine days long. The
four death medians are **36.4 / 37.0 / 37.0 / 37.1** per day — flat to very slightly rising,
because the modelled death:case ratio drifts up by ~1.2 %/week while the case level drifts
down by ~0.8 %/week. The implied median window d/c runs **0.601 / 0.607 / 0.614 / 0.621**.

This forecasts **reported confirmed counts only**. It is not a statement about true
incidence, about under-ascertainment, about where the curve turns, or about spillover.

---

## 1. Sources

### 1.1 In-repo — the only source of current-outbreak figures

| File | What it gives, and what was taken from it |
|---|---|
| `data/processed/DRC_numerical_data_daily.csv` | **The reference series and the source of every current-outbreak count in this forecast.** 215 rows carrying at least one confirmed metric, `nom = DRC`, 2026-05-14 → 2026-12-25 (the file itself runs to 2026-12-27). The last row with either confirmed metric is **2026-12-25: 14 001 / 7 066**; the 2026-12-26 and 2026-12-27 rows carry `national_suspected_cases_in_isolation` (229, 900) and, on 12-27, `national_cumulative_recovered_cases` (3 963), but **neither confirmed metric**, which is why the anchor is 12-25 and the `+1` bridge is nine days. The anchor, every trailing window, every growth fit, every ratio, every dispersion estimate and every baseline come from this file and nothing else. |
| `data/processed/DRC_numerical_data_daily_metadata.json` | **Used this round, and for more than provenance.** (a) It confirms the GitHub-processed confirmed-case and confirmed-death files both end at **2026-12-25** with values 14 001 / 7 066 — the anchor, from the upstream file rather than from the combined CSV. (b) Its `insp_gap_fallbacks` / `insp_fallback` entries record that **INSP sitreps N226 (2026-12-26) and N227 (2026-12-27) were published**, with PDF-parsed boxes of **47 cases / 34 deaths** and **59 cases / 26 deaths**. §3.3 and §4.6 use (b) to establish that the year-end did **not** break the reporting schedule; §4.8 explains why those two days are **not** fed into the forecast. (c) Its `github_parser_conflicts` block is what proves the parser box is the sitrep's *daily-new* figure, not a cumulative (§3.3). |
| `forecasts/numbers/2026-07-28_full.csv` … `2026-12-22_full.csv` (22 files) | The prior rounds of this task. **There is no `prior_forecasts/` mount in this session, so these in-repo CSVs are the priors.** All 22 read and scored in §6.3 by `numbers_priorcheck_2026-12-29.py`; 21 have at least one fully-closed window; **156 closed windows** in all. |
| `reasoning/2026-12-22_numbers-forecast-full.md` | The previous round's reasoning — read as a prior, not copied. Its parameter settings are the starting point that §4 then changes where this round's evidence asks for a change. |
| `data/processed/uganda/`, `outdated_INSP_reports.csv`, `README_bdbv2026_mobility_data.md` | Inspected; **not used**. Uganda is a different country (out of frame), the outdated INSP file is superseded by the daily series, and the mobility README carries no counts. |

### 1.2 Web — qualitative, programme and methodological context only, never a count

All retrieved 2026-12-29; all published at or before the 2026-12-29T01:14Z cutoff. Each was
checked **against** the in-repo series rather than used in place of it.

| Source | Date | What was taken, and how it is used |
|---|---|---|
| [ECDC — event page, 2026-EIP-00026](https://www.ecdc.europa.eu/en/public-health-events/2026-eip-00026) | retrieved 2026-12-29 | The update ladder. The newest update at the cutoff is **2026-12-23**; nothing later exists. |
| [ECDC — update of 2026-12-23](https://www.ecdc.europa.eu/en/public-health-events/2026-eip-00026/2026-12-23) | published **2026-12-23**, data to **2026-12-21** | **13 759 confirmed cases / 6 917 deaths — exactly the in-repo 2026-12-21 row.** The strongest independent corroboration available, four days before the anchor. Province split: Ituri 8 761/4 193 (28 of 36 health zones), Nord-Kivu 4 233/2 423 (18/34), Haut-Uélé 615/255 (8/13), Tshopo 121/38 (7/23), Bas-Uélé 13/4, Nord Ubangi 11/2, Sud-Kivu 3/1, Sud Ubangi 2/1 — summing to exactly 13 759/6 917. **69 of 178 health zones** (unchanged across the 11-24, 12-01, 12-08, 12-15 and 12-23 cuts — a fifth consecutive flat reading). **Contact follow-up 78.6 %**, against 74.4 % at the 12-15 cut, 81.6 % at 12-08 and 85.1 % at 11-24 — i.e. the decline reversed. Standing note retained: DRC figures are "under continuous review and harmonisation", and gaps in epidemiological information mean the outbreak is likely larger than reported. Used in §3.4, §3.5 and §5. **No disagreement with the series** at this cut: the totals, the province sums and the week increments all match the in-repo rows exactly (§3.4). |
| [ECDC — update of 2026-12-17](https://www.ecdc.europa.eu/en/public-health-events/2026-eip-00026/2026-12-17) | published 2026-12-17, data to 2026-12-15 | Carried forward from last round (13 392/6 710 — the in-repo 12-15 row exactly). Used **only** as the earlier endpoint of the province-increment arithmetic in §3.4. |
| [WHO — Disease Outbreak News 2026-DON636](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON636) | published **2026-12-18**, data to 2026-12-15 | The newest DON at the cutoff. Figures 13 392/6 710 — **again the in-repo row for that date exactly**, a second independent corroboration. Population-level findings used in §3.5 and §5: 69 of 178 health zones; 41 of those 69 reported at least one new case in the 21 days to 12-15; contact follow-up 74.4 % (23 713/31 873) against a 95 % target; risk for DRC **very high**; **transmission interrupted in the four provinces without civil unrest and continuing in the four where it persists**; **125 verified attacks on health care** (7 deaths, 42 injuries) as of 12-17; Nord-Kivu reporting the most recent cases while Ituri remains ~64.5 % of the cumulative total. **"No approved vaccines or specific treatments currently exist for this virus; candidates are being evaluated in clinical trials."** That single high-level sentence is all §5 needs and all that was taken — no trial, protocol, clinical or dosing content was sought, opened or stored. |
| [CDC CFA — scenario assessment, Ebola (Bundibugyo), DRC](https://www.cdc.gov/cfa-qualitative-assessments/php/data-research/eboladrc2026-scenarioassessment.html) | published/reviewed **2026-11-02**, counts to 2026-10-31 | **Re-fetched at this cutoff and still not updated** — still the only published forward-looking assessment covering this window. Three qualitative scenarios through January 2027: A rapid control; B multiple persistent clusters, no clear decline; C very large sustained outbreak, rising counts, geographic expansion. **C most likely, moderate confidence**, with several indicators consistent with B and none with A. **It gives no quantitative case or death projection**, so there is still no external numeric forecast to compare this CSV against. It also names its own data gaps: detected fraction unknown (Africa CDC estimated 30–40 % as of 2026-08-20), isolated fraction unknown (67 % of deaths in the community as of 2026-09-10), 15–20 % of cases arising from known contacts as of 2026-07-12, and "recent case stabilization may not reflect the true trend" because of reporting lags and under-detection. |
| [CDC MMWR — Modeled Scenario Projections for the Ebola Disease Outbreak Caused by Bundibugyo Virus, 2026](https://www.cdc.gov/mmwr/volumes/75/wr/mm7522e1.htm) | published 2026-06-05 | The published branching-process scenario analysis for this outbreak. **Not usable as a near-term numeric benchmark for this window** — its projection horizon has passed and its scenarios are conditioned on an isolated fraction the surveillance data do not report. Recorded so that the absence of a comparable external numeric forecast is a finding, not an omission. |
| [Al Jazeera / Reuters — "Ebola outbreak set to worsen in DRC amid ongoing clashes, WHO warns"](https://www.aljazeera.com/news/2026/12/8/ebola-outbreak-set-to-worsen-in-drc-amid-ongoing-clashes-who-warns) | published 2026-12-08 | Carried forward. Population-level only: WHO expects escalating armed conflict in eastern DRC to drive resurgence "in areas that had previously been under control"; in the Nizi area north of Bunia violence closed 18 health facilities and displaced about 80 % of the population. Used in §4.5 (why the width trim stops where it does) and §5. |
| medRxiv 10.64898/2026.07.28.26359159v1 | preprint 2026-07-28 | Rolling-origin evaluation of short-term forecast models for **this** outbreak: the naive "recent seven-day mean increment" baseline had the best **point** accuracy for confirmed cases at 7/14/21 days; the saturating Gompertz curve was the worst-calibrated candidate at every horizon; 21 days is the recommended operational maximum. **Carried forward from previous rounds' documented reading; not re-fetched at this cutoff.** It justifies two method choices only — no saturating curve is imposed, and recency matters in the level — and §6.2 reproduces the first finding on this round's own backtest (B1 beats the model on MAE, loses on the whole-distribution score). |

**Safety boundary.** Only population-level surveillance figures, programme-level response
context and forecasting methodology were sought, read or used. No laboratory, diagnostic,
sample-handling, clinical-care, dosing, trial-design or protocol content was searched for,
opened, summarised or stored; where a source contains such material it was skipped and only
the high-level epidemiological finding was retained (e.g. "no approved vaccines or specific
treatments exist for this virus", which is all §5 needs).

### 1.3 Code — all under `reasoning/code/`, all executed with `python3.13`

| Script | Role | Output |
|---|---|---|
| `numbers_model_2026-12-29.py` | **The model.** Loader, frame rule, estimators, joint simulator, and the three series-only baselines. Every judgment call is a named entry in `PARAMS` with its evidence beside it. Imported *identically* by the generator, the backtest, the width study, the drift studies, the confirmation, the trace and the validator, so what is scored is what ships. | — |
| `numbers_diag_2026-12-29.py` | 21 diagnostic blocks A–Q on the series alone: frame, intervals, rolling and anchor-aligned weekly totals, QP growth fits, weekly regressions, dispersion, trailing rates and ratios, artefact census, baselines, day-of-week, case→death lag, ratio z-scores, revision check, excursion persistence, dip reversion, level-set comparison. | `numbers_diag_2026-12-29.json` |
| `numbers_priorcheck_2026-12-29.py` | Scores all **22** prior rounds of this task against what the series has since reported (21 have at least one closed window; **156 closed windows**). A window is scored only when **both** endpoints are reported dates for that metric — no interpolation enters any score. Partially-elapsed windows are reported pro-rated and excluded from every aggregate. | `numbers_priorcheck_2026-12-29.json` |
| `numbers_backtest_2026-12-29.py` | Rolling-origin backtest of the shipped procedure over **25 weekly origins (2026-06-30 … 2026-12-15) at `REPORT_LAG = 4`**, which reproduces this round's frame (Friday/Thursday anchors, 9- and 10-day `+1` bridges). Parts A–F sweep persistence, level sets, death-level sets, ratio shrinkage, widths, growth-window sets, dependence and report lag, and score the three baselines on identical points. | `numbers_backtest_2026-12-29.json` |
| **`numbers_widthcheck_2026-12-29.py`** | PART A K_DAY at the measured values; PART B the two death-ratio width terms; **PART C the TRIM LADDER** — one scalar on all seven calibratable width terms at once; PART D the WIN/REGIME split; PART E the case-level window set; PART F the candidate shipped sets, all-origin and plateau-only. | `numbers_widthcheck_2026-12-29.json` |
| `numbers_rhodrift_2026-12-29.py` | How fast reported deaths are pulling away from reported cases. PART A measures the death-minus-case growth differential three ways; PART B sweeps `RHO_BETA` through the whole model on all and on plateau origins; PART C splits the death bias by origin block and horizon; PART D compares a LEVEL correction (`RHO_ADJ`) with the DRIFT one. | `numbers_rhodrift_2026-12-29.json` |
| `numbers_rhocheck_2026-12-29.py` | Model-free, direct measurement: which trailing window set, at which shrinkage, best predicts the d/c ratio actually realised over the next 1 and 4 weeks. | `numbers_rhocheck_2026-12-29.json` |
| `numbers_confirm_2026-12-29.py` | Final confirmation of the candidate set before anything is written: like-for-like against round 2026-12-22's set **in the same frame as last round**, the death-level/shrinkage grid, **this round's five changes one at a time and together**, the trim ladder's two neighbours, `RHO_BETA`/`RHO_ADJ` neighbours, the final scorecard with PIT and origin-level coverage SEs, the baselines on identical points, and **C3c, the weighted interval score against all three baselines**. | `numbers_confirm_2026-12-29.json` |
| `numbers_forecast_2026-12-29.py` | **The generator.** Writes the CSV. Every value is a quantile of the simulated joint predictive distribution; nothing is hand-entered. | `forecasts/numbers/2026-12-29_full.csv`, `numbers_params_2026-12-29.json` |
| `numbers_trace_2026-12-29.py` | The audit trail: the deterministic central path, implied band widths, probabilities, scenario placement (every scenario factor computed live from the series), the level sensitivity, the realised `RHO_MAX` clip fractions, the comparison with the previous round, and **§8, the price of the `PARTIAL_POST_ANCHOR` judgment call**. | `numbers_trace_2026-12-29.json` |
| `numbers_validate_2026-12-29.py` | Independent re-derivation of the frame from the series and **1 138 assertions** on the written file. | stdout: `1138 checks, 0 failures` |

---

## 2. Frame

* `forecast_date` = **2026-12-29** (pipeline runtime contract; today, UTC).
* Information cutoff = **2026-12-29T01:14Z**. Everything used was published at or before it.
* Country = **DRC** only.
* `anchor_date` = the latest date on or before the cutoff on which the DRC series reports
  either cumulative confirmed metric = **2026-12-25 (Friday)**. Both metrics are present on
  that row, so each metric's anchor is its own value there: **cases 14 001**, **deaths
  7 066**. Re-derived independently from the file by `numbers_validate_2026-12-29.py`, which
  asserts all three values; corroborated four days back by the ECDC update of 2026-12-23
  (13 759/6 917 at the 12-21 row — exactly) and ten days back by WHO DON636 (13 392/6 710 at
  2026-12-15 — exactly).
* Horizons = the first four Sundays strictly after `forecast_date`:

| horizon | `horizon_date` | `days_from_anchor` | `new` covers | days |
|---|---|---|---|---|
| +1 | 2027-01-03 | **9** | 2026-12-26 → 2027-01-03 inclusive | **9** |
| +2 | 2027-01-10 | 16 | 2027-01-04 → 2027-01-10 | 7 |
| +3 | 2027-01-17 | 23 | 2027-01-11 → 2027-01-17 | 7 |
| +4 | 2027-01-24 | 30 | 2027-01-18 → 2027-01-24 | 7 |

`cumulative` = the reported cumulative count on `horizon_date`.

**Three frame facts drive this round.**

1. **`+1` is a NINE-day bridge, and the confirmed-metric feed lag is UNCHANGED at four
   days.** This matters because it is easy to misread the two blank rows at the end of the
   file as a holiday pause. Last round the feed's confirmed columns reached 12-18 against a
   12-22 forecast date (four days); this round they reach 12-25 against a 12-29 forecast date
   (four days again). The 12-26 and 12-27 rows are blank for the confirmed metrics for the
   same reason the 12-19 row was blank last round: the upstream processed cumulative files lag.
   §3.3 shows the sitreps for both days exist.
2. **The frame is IDENTICAL to last round's** — Friday anchor, nine-day bridge,
   `REPORT_LAG = 4`. So unlike last round, **this round's backtest scores ARE directly
   comparable with the previous round's**, and §6.4's before/after table is a parameters-only
   comparison on both axes.
3. **New Year falls inside `+1` (12-26 → 01-03) and `+2` (01-04 → 01-10) is the catch-up
   week. Christmas sits AT the anchor, just outside the window.** That placement is what makes
   §4.6 possible: the anchor-aligned week 12-19 → 12-25 *contains Christmas Day* and is fully
   reported, so for the first time the record prices a year-end.
   The `+1` window's day-of-week composition is nine days = two Saturdays, two Sundays, one
   each of Mon–Fri. Diag block K measures the day-of-week relatives over the 58 one-day
   intervals in the last 60 days; the implied `+1` window factor is **0.9965** for cases and
   **0.9838** for deaths. Both are inside the noise of 7–9 observations per weekday, so **no
   day-of-week correction is applied**; it is recorded so the choice is visible.

---

## 3. What the series says

Every figure in this section is computed by `numbers_diag_2026-12-29.py` from
`data/processed/DRC_numerical_data_daily.csv` and recorded in
`numbers_diag_2026-12-29.json`, except §3.3's sitrep-existence facts, which come from
`data/processed/DRC_numerical_data_daily_metadata.json`.

### 3.1 Cases: the dip closed, exactly as block P said it would

Anchor-aligned weekly totals (each ending on the anchor weekday, Friday), most recent last:

| week ending | 10-23 | 10-30 | 11-06 | 11-13 | 11-20 | 11-27 | 12-04 | 12-11 | 12-18 | **12-25** |
|---|---|---|---|---|---|---|---|---|---|---|
| cases | 461 | 538 | 464 | 438 | 446 | 492 | 414 | 490 | 408 | **435** |
| deaths | 267 | 255 | 244 | 230 | 243 | 250 | 264 | 286 | 225 | **266** |
| d/c | 0.579 | 0.474 | 0.526 | 0.525 | 0.545 | 0.508 | 0.638 | 0.584 | 0.552 | **0.612** |

Over the **twelve** plateau weeks since 2026-10-09 the case mean is **463.3 ± 38.0**
(cv 8.2 %); the anchor week's 435 is **z = −0.74**, and sits **3.55 % below its own trailing
four-week mean of 451**. Last round the same two readings were z = −1.49 and −11.4 %.

**This is block P working, and it is worth stating because it is a forecast rule that was
written down in advance and then tested.** Last round's diag block P measured, over all
weekly grid points in the record then available (n = 28), what follows a week that falls
≥ 10 % below its own trailing four-week mean: the next week runs at **1.067 (mean) / 1.093
(median) × the dip**, and at 0.867 / 0.907 × the four-week mean. Applied ex ante to last
round's dip (408, four-week mean 460.5) those give **435.3 / 446.0** for the "× dip" reading
and 399.2 / 417.7 for the "× mean" reading. **The week printed 435.** The "× dip" mean
reading was right to within 0.1 %; the "reversion to the four-week mean" reading was not.
(Re-measured with the new week included, block P now reads 1.070 / 1.087 × the dip, n = 31.) That is the evidence behind keeping real
weight on the recent week, and it is also why equal weighting is still not taken (§4.2).

The trailing per-day ladder now has **no outlier at all**:

| window | 7 d | 14 d | 21 d | 28 d | 35 d | 42 d | 56 d | 70 d |
|---|---|---|---|---|---|---|---|---|
| cases/day | 62.14 | 60.21 | 63.48 | 62.39 | 63.97 | 63.93 | 64.05 | 65.51 |
| deaths/day | 38.00 | 35.07 | 37.00 | 37.18 | 36.89 | 36.52 | 35.86 | 36.14 |

Every case window sits inside 60–66. A round ago the 7-day window sat 9 % below every longer
one. The consequence is that **the whole `LEVEL_WINDOW_WEIGHTS` column is worth 1.0 % of the
live level this round** (L0 61.28 to 61.87 per day across every non-degenerate candidate set,
429–433 a week; the degenerate 14-day-only set gives 59.72), against 1.7 % last round and
6.5 % two rounds ago.

Quasi-Poisson log-linear growth fits on the interval-censored case increments:

| window | 7 d | 14 d | 21 d | 28 d | 35 d | 42 d | 49 d | 56 d | 70 d | 84 d |
|---|---|---|---|---|---|---|---|---|---|---|
| ×/week | 0.808 | 1.026 | 0.926 | 0.987 | 0.973 | 0.983 | 0.992 | 0.992 | 0.986 | 0.988 |
| t | −0.89 | +0.29 | −1.55 | −0.41 | −1.27 | −0.87 | −0.50 | −0.66 | −1.59 | **−1.88** |

**No window from 7 to 84 days reaches |t| = 1.9.** The largest is the 84-day fit at
t = −1.875 (×0.9876/week) and the next is the 70-day at t = −1.594. The short windows
disagree with each other in *sign* (7-day ×0.808, 14-day ×1.026, 21-day ×0.926), which is
within-week shape, not trend. **There is no turning point in these data, and none is
imposed** (§4.1, §5).

### 3.2 Deaths: the ratio went up again, and the long-run drift is the reason

The weekly d/c ran **0.6377 → 0.5837 → 0.5515 → 0.6115** over the last four weeks. Against
its own preceding eight-week baseline (mean 0.5439, sd 0.0497) the anchor week is
**z = +1.36** and the fortnight **z = +0.67**. A round ago the same two readings were +0.08
and +0.63.

The decisive reading is not the one week but the **trailing ladder, which is now essentially
monotone toward the short end**: 0.5517 (70 d), 0.5598 (56), 0.5713 (42), 0.5766 (35),
0.5959 (28), 0.5829 (21), 0.5824 (14), **0.6115 (7)**. A spike shows up as one window out of
line; a drift shows up as a ladder. This is a ladder.

OLS on log weekly d/c (rhodrift PART A2):

| trailing | 6 wk | 8 wk | 10 wk | 12 wk | 14 wk | 18 wk |
|---|---|---|---|---|---|---|
| ×/week | 1.0212 | 1.0209 | 1.0158 | 1.0203 | 1.0182 | 1.0121 |
| t | +1.07 | +2.00 | +1.77 | +2.95 | **+3.58** | +3.43 |

Positive at every window and significant at 8–18 weeks, with the 14-week t at its highest
value yet recorded in this task. The QP death-minus-case differential over the growth-window
set is **+0.004740/day = ×1.0337/week** — up from ×1.0106 last round.

**`rho` rises 0.5670 → 0.5936 with no parameter change** (§4.3). The level change comes from
the data, not from a dial.

### 3.3 Reporting artefacts — and what the year-end actually did

* **No revisions.** Block N re-reads six historical rows and all six still carry exactly the
  values earlier rounds recorded. The ledger is append-only in practice.
* **One bulk reclassification of material size in the 226-day record** (2026-07-22: +369
  cases/+236 deaths against a trailing median of 63/day, ×5.9). **156 dump-free days** have
  followed. Block I also flags three steps in the outbreak's first three weeks (05-28, 05-29,
  06-04) against trailing medians of 8–23/day; those are early-epidemic ramp, not
  reclassification, and only 2026-07-22 is excluded from the estimators. The hazard is kept,
  not retired, because ECDC's standing note says DRC figures are "under continuous review and
  harmonisation" (§4.7).
* **11 whole-row gaps in the 226-day record** (215 rows carry at least one confirmed
  metric), one of them in the last 90 days (2026-11-02). **All 13 Sundays
  in the last 90 days carry both confirmed metrics**, which is what `MISS_PROB = 0.05` on a
  Sunday horizon date rests on.
* **THE YEAR-END DID NOT BREAK THE LEDGER.** This is new evidence and it is the single most
  important thing the metadata adds this round:
  * the metadata's `insp_gap_fallbacks` entry records **sitrep N226 for 2026-12-26**
    (`https://insp.cd/sitrep-n226-mve-bdbv-26-12-2026/`) and its `insp_fallback` entry records
    **sitrep N227 for 2026-12-27** (`https://insp.cd/sitrep-n227-mve-bdbv-27-12-2026/`). Both
    were **published**. The blank confirmed columns on those two rows are the ordinary
    four-day upstream lag, not a holiday pause (§2, fact 1).
  * the report numbers themselves are consecutive and track the calendar one-for-one over the
    whole of December (N206 = 12-06 … N225 = 12-25, N226 = 12-26, N227 = 12-27), so no sitrep
    is missing across Christmas.
* **The metadata's parser box is the sitrep's DAILY-NEW figure, not a cumulative.** Over the
  20 most recent `github_parser_conflicts` rows the parser value equals the series' own daily
  increment **exactly on 19/20 days for cases and 18/20 for deaths**, the exceptions being
  12-13 (67 vs 68 cases, 36 vs 37 deaths) and 12-24 (43 vs 47 deaths). This is what licenses
  reading N226/N227 as "47 and 59 new cases, 34 and 26 new deaths" at all — and §4.8 is where
  the decision not to feed them into the model is made and priced.
* **Right-truncation**: the live `+1` window begins the day after the anchor, so there is no
  partially-reported window inside the forecast. The four-day feed lag is carried in the frame
  (nine-day bridge), not in a nowcast.
* **Daily-increment negative-binomial dispersion** (block G): cases k = 64.8 (14 d), 37.8
  (21), 49.1 (28), 31.5 (42), 36.0 (56); deaths k = 35.6, 28.7, 32.6, 37.9, 38.5. Both feed
  §4.5 as measurements.

### 3.4 Cross-check against ECDC, and the province mix

The ECDC updates of 2026-12-17 and 2026-12-23 give province cuts that sum **exactly** to the
in-repo rows for 2026-12-15 and 2026-12-21:

* 12-15 cut: 8 647 + 3 982 + 613 + 121 + 13 + 11 + 3 + 2 = **13 392**; deaths **6 710**.
* 12-21 cut: 8 761 + 4 233 + 615 + 121 + 13 + 11 + 3 + 2 = **13 759**; deaths **6 917**.
* Increments over those six days: **+367 cases / +207 deaths**, and the in-repo series gives
  13 759 − 13 392 = **367** and 6 917 − 6 710 = **207**. Identical. No disagreement to note.

Within that span **Nord-Kivu supplied 251/367 = 68.4 % of new confirmed cases**, against
61.0 % the week before, 54 % the week before that and 49.5 % before that. Ituri supplied
114 (31.1 %) and Haut-Uélé 2. The within-span d/c was **0.598 in Nord-Kivu** (150/251) and
**0.491 in Ituri** (56/114). A rising Nord-Kivu share therefore raises the national ratio
mechanically — which is exactly what §3.2 measures. **This is used only to keep the sign of
`RHO_BETA` positive, never to size it** (§4.4); no ECDC number enters the model.

### 3.5 Programme context, and what it is allowed to do here

* **Contact follow-up rose back**: 85.1 % (11-24 cut) → 81.6 % (12-08) → 74.4 % (12-15) →
  **78.6 % (12-23)**. The three-cut decline that §3.5 of the last round leaned on is not
  monotone after all.
* **Health-zone extent unchanged at 69/178 for a fifth consecutive cut.** No geographic
  expansion in five weeks.
* **WHO DON636 (2026-12-18)**: transmission **interrupted in the four provinces without civil
  unrest** and continuing in the four where it persists; 41 of 69 health zones reported a new
  case in the 21 days to 12-15; **125 verified attacks on health care**; risk for DRC very
  high. The earlier WHO/Reuters report (2026-12-08) expects escalating conflict to drive
  resurgence in areas previously under control.
* **CDC CFA (2026-11-02, unchanged)** still assesses the large-sustained-outbreak scenario as
  most likely with moderate confidence, and records that reported case numbers have "recently
  stabilized" while the true growth rate remains uncertain.

Three consequences, and only three:

1. **It is a reason not to read a flat series as control.** DON636's split — interrupted where
   there is no unrest, continuing where there is — says the national plateau is a sum of a
   shrinking controlled part and a persisting conflict-affected part, not a uniformly
   decaying epidemic. A model that extrapolated the mild aggregate decline hard would be
   extrapolating a composition, not a trend. This is one reason `GROWTH_PERSISTENCE_WEIGHT`
   stays at roughly one-half (§4.1) rather than being pushed toward the fitted decline.
2. **It is a reason the width trim stops at ×0.95 and not further** (§4.5). The calm stretch
   the plateau origins describe is exactly what the conflict reporting says is at risk.
3. **It is a reason not to move any median.** Contact follow-up that falls and then rises,
   and a resurgence warning with no number attached, cannot size a shift at four weeks.

Neither moves a median by hand. No number from any web source is used as a count.

---

## 4. Method, and every judgment call in it

The model is a **joint path simulator over the four reported increments**. 200 000 paths; on
each path a daily log-intensity for cases is built, integrated over each window, hit with
reporting and counting noise, and converted to deaths through a drifting death:case ratio;
cumulative is accumulated **on each path**, so no quantile is ever added to another. All
`PARAMS` and their evidence live in `numbers_model_2026-12-29.py`; the shipped values are
mirrored into `numbers_params_2026-12-29.json`.

### 4.1 Growth — the trend, shrunk toward persistence

`r_fit` is the weighted mean of the QP fits of §3.1 over windows 14/21/28/35/42/49/56 with
weights 0.12/0.12/0.12/0.16/0.16/0.16/0.16:

```
r_fit = 0.12(+0.0036136 − 0.0109761 − 0.0018643)
      + 0.16(−0.0038807 − 0.0024049 − 0.0010952 − 0.0011275)
      = 0.12(−0.0092268) + 0.16(−0.0085083)
      = −0.00110722 − 0.00136133 = −0.00246854 /day   (×0.98287/week)
```

That is then shrunk toward pure persistence (`r = 0`):

```
r0 = (1 − GROWTH_PERSISTENCE_WEIGHT) × r_fit = 0.48 × (−0.00246854)
   = −0.00118490 /day = ×0.99174 /week
```

**`GROWTH_PERSISTENCE_WEIGHT` 0.50 → 0.52**, by the same rule as every previous round: the
case-bias zero-crossing of the rolling-origin backtest in this round's frame (backtest
PART A, 25 origins, lag 4):

| w | 0.00 | 0.30 | 0.45 | 0.50 | **0.52** | 0.55 | 0.60 | 0.70 | 1.00 |
|---|---|---|---|---|---|---|---|---|---|
| case bias | −0.0498 | −0.0208 | −0.0063 | −0.0018 | **≈0** | +0.0031 | +0.0078 | +0.0175 | +0.0456 |
| case MAE | 0.2220 | 0.2040 | 0.1973 | 0.1954 | — | 0.1936 | 0.1919 | 0.1884 | 0.1798 |

Linear interpolation between w = 0.50 (−0.0018) and w = 0.55 (+0.0031) puts the crossing at
**0.518**, so 0.52. Confirm C2 verifies it in isolation: persistence 0.52 alone moves the
case bias −0.0015 → +0.0002 and MAE 0.1953 → 0.1947.

**What is given up is stated**: case MAE falls monotonically in w, so on a plateau pure
persistence is the better *point* forecast — exactly what the published rolling-origin
evaluation of this outbreak found, and exactly what §6.2's B1 column shows. The bias-centring
rule is kept anyway, because a centred median is what the nineteen quantile columns are built
around, and because the whole-distribution score is what this forecast is judged on (§6.2:
the shipped distribution beats flat persistence on weighted interval score by 18 % for cases
and 16 % for deaths, while losing to it by 2.2 % on median MAE).

The drawn growth rate is damped weekly (`DAMP = 0.85`, symmetric, so a drawn rebound damps
too). **Deceleration is applied to the RATE, never imposed on the LEVEL** — no saturating
curve is fitted, following the published finding that the Gompertz candidate was the
worst-calibrated at every horizon in this outbreak.

### 4.2 Case level — now an almost inert column

Each trailing window's mean daily rate is re-centred from its own midpoint to the anchor at
`r0`, then blended:

| window | 7 d | 14 d | 21 d | 28 d |
|---|---|---|---|---|
| raw /day | 62.1429 | 60.2143 | 63.4762 | 62.3929 |
| re-centred to anchor | 61.8856 | 59.7169 | 62.6914 | 61.3663 |
| **weight** | **0.35** | **0.30** | **0.20** | **0.15** |

```
L0 = 0.35(61.8856) + 0.30(59.7169) + 0.20(62.6914) + 0.15(61.3663)
   = 21.6600 + 17.9151 + 12.5383 + 9.2049 = 61.3183 cases/day
   = 429.23 /week  =  551.87 over the nine-day +1 window
```

**`LEVEL_WINDOW_WEIGHTS` {7:.40, 14:.30, 21:.20, 28:.10} → {7:.35, 14:.30, 21:.20, 28:.15}** —
one notch toward smoothing. Three reasons:

1. **The thing that bought the extra recency last round has gone.** The anchor week is 3.55 %
   below its trailing four-week mean, not 11.4 %, and every trailing window now agrees
   (§3.1). There is no outlier to lean toward or away from.
2. **Backtest.** Case `new` MAE 0.2010 (7-only), 0.1982 ({7:.65,.25,.10}), 0.1968
   ({7:.50,.30,.20}), 0.1958 ({7:.45,.30,.15,28:.10}), 0.1954 (old set), **0.1948 (this set)**,
   0.1927 (equal-4), 0.1987 (14-only); and **deaths cumulative cov90 0.89 at the old set,
   0.90 — on target — here** (backtest PART D, widthcheck PART E).
3. It makes the case-level and death-level window sets **identical**, removing a difference
   between the two estimators that had no evidence behind it.

**Equal-4 has the best MAE (0.1927) and is still not taken.** Two reasons, both published:
it has the widest `new` cov50 in the column (0.61/0.57 against 0.57/0.56 here), and §3.1's
block-P test says the most recent week carries real information that equal weighting throws
away. **Live the whole column is worth 0.03 %**: L0 61.3443 at the old set, 61.3183 here,
61.4151 at equal-4, 61.8857 at 7-only, 59.7169 at 14-only — central `+1` medians
[547, 547, 547, 552, 532] respectively (trace §7). This is the smallest this call has ever
been in this task, and the reasoning says so rather than dressing it up.

### 4.3 Death level — the ratio

`rho` is a **direct** quotient: the weighted trailing death rate over the weighted trailing
case rate, both over the *same* window set `{7:.35, 14:.30, 21:.20, 28:.15}`, so the
re-centring factor cancels exactly.

```
D0_raw = .35(38.0000) + .30(35.0714) + .20(37.0000) + .15(37.1786) = 36.798214 deaths/day
L0_raw = .35(62.1429) + .30(60.2143) + .20(63.4762) + .15(62.3929) = 61.868455 cases/day
rho_direct = 36.798214 / 61.868455 = 0.594782
rho_long(42 d) = 1534 / 2685 = 0.571322
rho = 0.95 × 0.594782 + 0.05 × 0.571322 = 0.565043 + 0.028566 = 0.593609
```

Central deaths per week = 429.23 × 0.593609 = **254.79**.

**The window set is HELD.** The standing tension is unchanged in direction and the usual
instruments disagree the usual way:

* the whole-model rolling origin prefers recency — death `new` MAE 0.2431 at {7:1.0}, 0.2453
  at {7:.4,.35,.25}, **0.2478 here**, 0.2508 at equal-4, 0.2472 at {14:1.0} (confirm C1);
* the **direct** ratio-prediction measurement prefers smoothing — 1-week ratio MAE **0.03482
  at {7:1.0} even at its own best shrinkage (s = 0.5)**, against 0.03273 at {7:.4,.35,.25},
  0.03220 at {7:.30,.30,.25,.15} and 0.03207 at equal-4; the 4-week figures rank the same way
  (0.0312 against 0.0277–0.0281) (rhocheck PART A).

The direct measurement isolates the question being decided and is the larger effect (a 9 %
spread against a 2 % one), so it wins, as at every previous round. Live `rho` spans 0.5819
({14:1.0}) to 0.6095 ({7:1.0}) — **5.0 %**, worth about 15 deaths a week at +1.
`RHO_SHRINK_LONG = 0.05` is held as a token six-week stabiliser; live it moves rho 0.594782 →
0.593609, i.e. 0.20 %. Both measurements want it near zero (backtest PART A5: death bias
+0.0140 at s = 0 rising monotonically to +0.0549 at s = 1; rhocheck's optimum is s = 0.0 for
every smoothed set), so it is kept small and not removed.

### 4.4 Ratio drift — `RHO_BETA` held at +0.012, now exactly between the two crossings

On each path `rho` drifts as `rho0 × (RHO_BETA + RHO_SLOPE_SD·t₅) × weeks` plus per-window
Student-t(4) noise, clipped to [0.25, 0.95].

* **Direct measurements** (§3.2): ×1.0121 to ×1.0212 per week across 6–18-week OLS windows,
  t up to +3.58; QP differential ×1.0337/week.
* **Whole-model crossings** (rhodrift PART B): all-origin death bias +0.0157 at β = 0.012 and
  +0.0054 at 0.016 → crossing **≈ +0.018**; the 12 plateau origins give +0.0059 at 0.004 and
  −0.0050 at 0.008 → crossing **≈ +0.006**.
* **+0.012 is now exactly the midpoint of the two.** Last round it sat between crossings of
  +0.021 and +0.008 and was deliberately placed *below* their midpoint because the short-run
  ratio surge had just reverted. This round the ratio has turned back up and the long-run
  measurements have strengthened, so the midpoint is taken as-is. Worth ~3.3 % of the death
  level at +4, about 8 deaths in that week.
* **Not raised to the all-origin crossing (+0.018), and the counter-evidence is published.**
  The 22 issued rounds have under-forecast deaths (§6.3: bias +0.040 over 78 closed `new`
  windows, +0.070 over the last five rounds), and the all-origin backtest bias is +0.0173 at
  the shipped set — both would argue for more drift. But the **plateau** origins, which is
  where the live forecast sits, already read **−0.015** at +0.012 (rhodrift PART D2), and
  confirm C2 shows β = 0.018 takes the all-origin bias to +0.0016 while costing death MAE
  (0.2478 → 0.2499). Over-correcting on the regime the forecast is *not* in, to fix a bias
  measured largely on regimes it has left, is the error this parameter has to avoid.
* `RHO_ADJ` is still **not** used. A level correction of 1.02 would zero the all-origin death
  bias (+0.0173 → −0.0026, confirm C2) but the plateau bias is already negative at the shipped
  set, so a level correction would over-shoot exactly where this forecast lives. The drift
  parameter buys the same centring while staying proportional to horizon, which is what the
  evidence describes (a trend in d/c, not an offset).
* The `RHO_MAX = 0.95` guard binds on **0.09 % / 0.16 % / 0.41 % / 0.97 %** of paths at
  +1…+4 and `RHO_MIN` on 0.09 % / 0.13 % / 0.28 % / 0.57 % (trace §4) — guards, not a
  forecast. The simulated `rho` path's 5th/50th/95th percentiles run
  [0.491, 0.603, 0.715] at +1 to [0.424, 0.624, 0.824] at +4.

### 4.5 Width — a further 5 % trim, and where it stops

**Two independent instruments still say the bands are wide, and they are not the same
instrument.**

* The rolling-origin backtest re-running *today's* procedure on history at the **inherited**
  widths (25 origins, lag 4): `new` cov50 **0.60** cases / **0.54** deaths against a 0.50
  target; cov90 **0.96 / 0.93** against 0.90; cumulative cov90 0.94/0.89.
* `numbers_priorcheck_2026-12-29.py` scoring the **22 forecasts this task actually issued**
  against what the series has since reported — **156 closed windows**: cases cov50 **0.718**,
  cov90 **0.962**; deaths cov50 **0.679**, cov90 **0.962**; cumulative cov90 **0.872 / 0.897**.

**Every calibratable width term was therefore multiplied by 0.95** (last round they were
multiplied by 0.90; this is a deliberately smaller second step):

| term | was | now |
|---|---|---|
| `LEVEL_LOGSD` | 0.059 | **0.056** |
| `GROWTH_SD` | 0.019 | **0.018** |
| `RW_SD` | 0.0131 | **0.0124** |
| `WIN_SHOCK_SD` | 0.110 | **0.1045** |
| `REGIME_SHIFT_SD` | 0.095 | **0.090** |
| `RHO_EPS_SD` | 0.068 | **0.065** |
| `RHO_SLOPE_SD` | 0.045 | **0.043** |

**Why ×0.95 and not more.** The trim ladder (widthcheck PART C) shows the binding constraint
is **cumulative cov90**, and the deaths reading is *already* at 0.89 before any trim:

| trim | C `new` c50/c90 | D `new` c50/c90 | **cum c90 (cases/deaths)** |
|---|---|---|---|
| ×1.00 | 0.60 / 0.96 | 0.54 / 0.93 | 0.94 / 0.89 |
| **×0.95** | **0.56 / 0.96** | **0.53 / 0.93** | **0.93 / 0.89** |
| ×0.90 | 0.55 / 0.95 | 0.49 / 0.93 | 0.90 / 0.87 |
| ×0.85 | 0.54 / 0.95 | 0.47 / 0.93 | 0.89 / 0.84 |
| ×0.80 | 0.53 / 0.95 | 0.47 / 0.92 | 0.89 / 0.84 |
| ×0.75 | 0.53 / 0.93 | 0.47 / 0.90 | 0.83 / 0.83 |
| ×0.70 | 0.51 / 0.90 | 0.46 / 0.89 | 0.80 / 0.80 |

**×0.95 is the largest trim at which BOTH cumulative cov90 readings hold their untrimmed
values.** ×0.90 costs the deaths cumulative two points (0.89 → 0.87) and buys only 0.01 of
case `new` cov50. Confirm C2 scores the two neighbours at the full shipped set: untrimmed
gives `new` cov50 0.62/0.57 and cumulative cov90 0.94/0.90; ×0.90 gives 0.55/0.51 and
0.92/**0.87**.

**The ladder is read WITHIN one instrument, deliberately.** `numbers_widthcheck_2026-12-29.py`
pins its base to the **inherited** (round 2026-12-22) parameters, not to this round's, so that
"trim ×0.95" in PART C means the step actually taken and re-running the script after the
decision reproduces the table that justified it. Across instruments the same reading moves by
up to ±0.02 — widthcheck PART F puts the full candidate set's deaths cumulative cov90 at 0.87
on 30 000 paths while confirm C3 puts it at 0.89 on 40 000 — which is Monte Carlo spread on
94 scored points, not disagreement. The **within-instrument** comparison (PART C, identical
seeds and path counts down the column) is what the stopping rule uses, and the final
scorecard in §6.4 is quoted from the 40 000-path instrument.

**The structural tension is published, not resolved.** `new` cov50 only falls 0.60 → 0.56
(cases) and 0.54 → 0.53 (deaths), because most of that width lives in `LEVEL_LOGSD` and
`REGIME_SHIFT_SD`, which are *per-path multipliers common to all four windows*: they inflate
`new` and `cumulative` together. Trimming the terms that affect `new` alone does almost
nothing — widthcheck PART D moves `WIN_SHOCK_SD` 0.122 → 0.090 against `REGIME_SHIFT_SD`
0.095 → 0.120 and every reading stays inside 0.01. So the only way to centre `new` cov50 is
to shrink the shared terms, which takes cumulative cov90 to 0.83/0.83. That trade is declined.

**Counter-evidence, published not hidden.** On the 12 plateau origins alone the model is far
wider still — `new` cov50 0.86/0.83, cov90 1.00/1.00, cumulative cov90 1.00/1.00 — which
would argue for a much larger trim. It is not taken, for two reasons: the all-origin record
is the one that contains the regime changes a four-week forecast has to survive, and WHO's
DON636 reports 125 verified attacks on health care with transmission continuing in the four
provinces with civil unrest (§3.5), i.e. the calm stretch is exactly what is at risk.

**Measured, not chosen.** `K_DAY_CASES` 30 → **38** and `K_DAY_DEATHS` 37 → **36**, under one
rule stated once and applied to both metrics: **the median of the five measured
trailing-window daily-increment NegBin k values** (diag G). Cases 64.78/37.77/49.07/31.51/
35.95 → 37.77; deaths 35.61/28.70/32.61/37.85/38.52 → 35.61. (Last round's looser "middle of
the longest cluster" phrasing would give 36 and 38 instead — a difference of ≤ 2 either way.)
Widthcheck PART A sweeps kC 26–42 and kD 30–45 and **nothing moves by more than 0.01 of any
coverage reading**, so this is reporting discipline, not forecasting; it is reported because
the rule is the rule.

**How the width changes across horizons.** The implied log-sd of the predictive distribution
(trace §3):

| | +1 | +2 | +3 | +4 |
|---|---|---|---|---|
| `new` cases | 0.205 | 0.284 | 0.346 | 0.405 |
| `new` deaths | 0.249 | 0.329 | 0.398 | 0.462 |
| `cumulative` cases | 0.0079 | 0.0139 | 0.0215 | 0.0306 |
| `cumulative` deaths | 0.0113 | 0.0189 | 0.0287 | 0.0403 |

`new` widens with horizon because the drawn growth rate compounds and the random walk
accumulates; deaths are always wider than cases at the same horizon because the ratio carries
its own per-window noise *and* its own drift uncertainty on top of the case noise.
`cumulative` is far tighter in relative terms because the anchor (14 001 / 7 066) is known
and only the increment is uncertain; it widens with horizon because more increments
accumulate. `+1` is the widest `new` band per *day* of any horizon relative to its own length
because it carries the year-end reporting term (§4.6) on top of a nine-day window. Every
reading is 4–6 % narrower than last round's at the same horizon, which is the trim.

### 4.6 The year-end windows — the record finally prices them

`+1` covers 2026-12-26 → 2027-01-03 (New Year inside) and `+2` covers 01-04 → 01-10 (the
first post-holiday catch-up week). **Christmas Day sits inside the ANCHOR WEEK, which is
fully reported — so unlike last round, this is no longer a blind parameter.**

Two findings, both from the repo:

1. **The Christmas week did not depress the counts.** The anchor-aligned week 2026-12-19 →
   12-25, with Christmas Day inside it, printed **435 confirmed cases and 266 confirmed
   deaths** — 6.6 % **above** the preceding week (408/225) and only 3.55 % below its own
   trailing four-week mean (451). The daily increments on 12-24 and 12-25 were 71 and 55
   cases against a 60-day mean of 64.2. There is no holiday dip in the counts to carry into a
   median.
2. **The Christmas reporting schedule did not break.** Sitreps N226 (12-26) and N227 (12-27)
   were both published (§3.3), and the December report numbers track the calendar
   one-for-one.

Therefore:

* **NO holiday effect is put into the LEVEL — and now for a positive reason rather than for
  want of evidence.** Last round this was stated as "the series contains no previous year-end
  and none is invented". It now contains one, and it says the effect is absent.
* **The extra reporting-schedule UNCERTAINTY is CUT, not held.** `HOLIDAY_MISS_PROB` falls
  **0.10 → 0.07** (against `MISS_PROB = 0.05` on an ordinary Sunday) and applies to `+1`
  only, whose horizon date 2027-01-03 falls inside the declared window 2026-12-24 → 2027-01-04.
  `HOLIDAY_WIN_SHOCK_EXTRA` falls **0.045 → 0.035** and applies to `+1` and `+2`, giving
  √(0.1045² + 0.035²) = 0.1102, i.e. **+5.5 % of band width** on those two windows.
* **A residual excess is kept** because New Year is a distinct holiday from Christmas and
  because one episode is one episode. The missed-report mechanism **conserves counts** —
  whatever one window loses the next gains — so it moves the `+1` median by a handful of
  cases and leaves the later medians essentially unchanged.
* **Both parameters are inert at every backtest origin** (every backtest horizon date is
  before 2026-12-24), so **no score in any sweep is affected by them**; confirm C2 shows the
  holiday change alone moves every all-origin reading by 0.00. They are a declared judgment
  call, now sized against evidence.

### 4.7 Dependence between horizons — and why quantiles are not added

The CSV's four `new` rows and four `cumulative` rows per metric are **marginals of one joint
distribution over 200 000 sample paths**. The dependence is carried by four mechanisms:

1. **`LEVEL_LOGSD = 0.056`** — one anchor-level draw per path, shared by all four windows and
   both metrics.
2. **`REGIME_SHIFT_SD = 0.090`** — one persistent multiplicative step per path, shared by all
   four windows and both metrics. In quadrature with (1) this is √(0.056² + 0.090²) =
   **0.1060**, which is what the cumulative bands actually see (0.1118 last round).
3. **`GROWTH_SD = 0.018` with t(5) tails and `RW_SD = 0.0124`** — a per-path growth rate and
   a random walk, both of which compound with horizon, so a path that is high at +2 is more
   likely to be high at +4.
4. **`RHO_SLOPE_SD = 0.043`** — one death-specific ratio slope per path; this is the only
   term that makes the *death* cumulative band wider than the case one in relative terms.

Independent across windows, and therefore averaging out in `cumulative`:
`WIN_SHOCK_SD = 0.1045` (shared by cases and deaths **within** a window, because they come
out of the same sitrep), the negative-binomial counting noise, the missed-sitrep draw and the
bulk reclassification hazard (`DUMP_HAZARD_PER_DAY = 0.004`, median +250 cases with 0.60 of
that in deaths — one event in 215 days, 156 dump-free days since).

**Consequently `cumulative = anchor + Σ new` holds on every path but NOT quantile by
quantile.** Only at `+1` does each cumulative quantile equal anchor + the matching `new`
quantile, because there is only one increment; the generator re-asserts that identity exactly
after rounding, and the validator checks all nineteen columns. At +2…+4 the cumulative
quantiles are genuinely narrower than the sum of the `new` quantiles, which is correct: e.g.
the `+4` cumulative 90 % band is 15 231–16 845 (a span of 1 614), while naively adding the
four `new` lo90s and hi90s would give 15 126–17 047 (a span of 1 921).

### 4.8 The two post-anchor sitreps — a named judgment call, shipped OFF

`PARTIAL_POST_ANCHOR` is a new, documented parameter, **set to `None`**.

The metadata records that sitreps N226 (2026-12-26) and N227 (2026-12-27) were published with
daily-new boxes of **47 cases / 34 deaths** and **59 cases / 26 deaths** — together
**106 cases and 60 deaths over the first two of the nine days in the `+1` window**. That is
**53.0 cases/day against a trailing 7-day 62.14** (−0.98 sd of a 2-day mean) and **30.0
deaths/day against 38.00** (−1.35 sd). If the parameter is set to `dict(days=2, cases=106,
deaths=60)` the simulator treats those two days as observed and simulates only the remaining
seven.

**It is shipped OFF, for three stated reasons:**

1. the task names `data/processed/DRC_numerical_data_daily.csv` as the reference for all
   counts, and the pipeline itself declined to write these two values into it (they are
   daily-new boxes, not cumulatives, so they cannot be placed in a cumulative column);
2. the sitrep daily-new box and the cumulative ledger are different measurements that have
   already disagreed by up to 4 in a single day (§3.3), and the forecast is scored against
   the ledger;
3. it is two days of a nine-day window, and the deviation is about one standard deviation —
   noise, not a signal.

**The call is priced, not merely asserted** (trace §8, 60 000 paths):

| | `+1` cases | `+1` deaths | +2…+4 |
|---|---|---|---|
| **OFF (shipped)** | median 547, 90 % 395–775 | median 328, 90 % 217–492 | [427, 423, 422] / [258, 258, 260] |
| ON | median 529, 90 % 402–716 | median 313, 90 % 223–450 | [427, 424, 422] / [258, 259, 260] |

So the decision is worth **−3.3 % on the `+1` case median and −4.6 % on the `+1` death
median**, with a modestly narrower `+1` band, and **nothing at all at +2…+4**. If this
forecast is wrong at `+1` in the downward direction, this is the most likely single reason,
and it is recorded here rather than hedged into the median.

---

## 5. Interventions inside the forecast window

**No pharmaceutical intervention effect is modelled, because the evidence says there is none
to model.** WHO DON636 (2026-12-18) states plainly that **no approved vaccines or specific
treatments exist for this virus** and that candidates are being evaluated in clinical trials;
the CDC CFA assessment (2026-11-02, re-fetched at this cutoff and unchanged) records the
same, and that an effective option *would* speed control if one arrived. Nothing published at
or before the cutoff reports one arriving, licensed, or deployed at a scale that could change
national reported counts within four weeks. (No trial, protocol, dosing or clinical detail
was sought or used; the single high-level sentence above is the whole of what this section
needs.)

**Non-pharmaceutical effects are modelled only as uncertainty, in both directions, and not as
a median shift.** The relevant published signals are:

* **A two-speed epidemic.** DON636: transmission **interrupted in the four provinces without
  civil unrest**, continuing in the four where it persists; 41 of 69 health zones reported a
  new case in the 21 days to 12-15. A national plateau that is the sum of a shrinking part
  and a persisting part is not a uniformly decaying epidemic, which is a reason not to
  extrapolate the mild aggregate decline hard (§4.1) and a reason to keep the symmetric
  `REGIME_SHIFT_SD` term (§4.7).
* **Conflict.** 125 verified attacks on health care; WHO (2026-12-08) expects escalating
  conflict to drive resurgence in areas previously under control. This cuts upward on true
  incidence and ambiguously on reported counts. Carried in `REGIME_SHIFT_SD`, not in the
  median.
* **Case-finding is not deteriorating monotonically.** Contact follow-up 85.1 → 81.6 → 74.4 →
  **78.6 %**. Last round's three-cut decline reversed. With the direction no longer clear,
  nothing is done with it beyond declining to trim width further.
* **No geographic expansion** in five consecutive ECDC cuts (69/178 health zones), and CDC
  CFA's observation that reported numbers have "recently stabilized".

A median that moved for any of these would be a judgment the data cannot support at four
weeks. **A turning point is not imposed** (§3.1: no QP window from 7 to 84 days reaches
|t| = 1.9). What the model *does* carry is a very mild fitted decline, shrunk by roughly half
toward persistence — `r0 = ×0.99174/week` — which is what the series itself says.

---

## 6. Benchmarks, calibration, and the previous rounds

### 6.1 The three series-only baselines, at this anchor

Computed by `nm.baselines()` from the series alone, each scaled to its own window length
(`+1` = 9 days):

| | +1 (9 d) | +2 | +3 | +4 |
|---|---|---|---|---|
| **B1** flat last-7-day total — cases | 559 | 435 | 435 | 435 |
| **B1** — deaths | 342 | 266 | 266 | 266 |
| **B2** two-week growth continued — cases | 607 | 504 | 537 | 572 |
| **B2** — deaths | 424 | 390 | 461 | 545 |
| **B3** 8-week log-linear trend — cases | 553 | 426 | 423 | 419 |
| **B3** — deaths | 341 | 269 | 272 | 276 |
| **SHIPPED median** — cases | **548** | **428** | **424** | **423** |
| **SHIPPED median** — deaths | **328** | **259** | **259** | **260** |

The shipped case path sits essentially **on B3 and a shade below B1** — a flat path with a
0.8 %/week decline, between the anchor week (435) and the 14-day rate (421). **B2 is rejected
on its face**, and this round it fails in the opposite direction from last round: it reads the
single ratio 435/408 = 1.066 as a growth rate and extrapolates it to 572 cases
a week by +4 (a 32 % rise on the anchor week) and, off the separate death ratio
266/225 = 1.182, to 545 deaths a week (a 105 % rise) — all from two noisy weekly totals. The
shipped death path sits **below both B1 (266) and B3 (269–276)**, because the modelled ratio
0.5936 is below the anchor week's 0.6115 while the case level 429/week is below the anchor
week's 435.

### 6.2 Do the baselines beat the model? Scored on 94 identical points

Rolling-origin, 25 origins, this round's frame (`numbers_confirm_2026-12-29.json`, C3b/C3c):

| | cases MAE | cases bias | **cases mean WIS** | deaths MAE | deaths bias | **deaths mean WIS** |
|---|---|---|---|---|---|---|
| **SHIPPED** | 0.1938 | **+0.0004** | **84.64** | 0.2478 | +0.0173 | **54.84** |
| B1 flat | **0.1896** | +0.0441 | 100.02 | **0.2418** | +0.0787 | 63.63 |
| B2 growth-continued | 0.4772 | −0.0255 | 517.91 | 0.6225 | +0.0017 | 327.70 |
| B3 8-week trend | 0.2538 | −0.1352 | 169.37 | 0.4493 | −0.3168 | 208.88 |

**This is reported honestly in both directions.** On **median point accuracy** B1 beats the
shipped model by 2.2 % for cases and 2.4 % for deaths — the known result for a naive
persistence baseline on a plateau, and the same result the published rolling-origin
evaluation of this outbreak reported. On the **whole-distribution score that this task
actually asks for** — a 19-quantile forecast — the shipped model beats every baseline:

| relative mean WIS | cases | deaths |
|---|---|---|
| B1 / SHIPPED | **1.182** | **1.160** |
| B2 / SHIPPED | 6.119 | 5.976 |
| B3 / SHIPPED | 2.001 | 3.809 |

B1 also carries a **+0.044 case bias and +0.079 death bias** against the shipped model's
+0.0004 and +0.017, i.e. the flat baseline systematically over-forecasts because it anchors
on whatever the last week happened to be. The shipped model's advantage is calibration and
centring, not point sharpness, and that is the right trade for this deliverable. Both margins
widened against last round (1.163 → 1.182 for cases, 1.153 → 1.160 for deaths).

### 6.3 What the previous rounds actually did

`numbers_priorcheck_2026-12-29.py` scores all 22 prior rounds. A window counts only when
**both** endpoints are reported dates for that metric; nothing is interpolated.

**156 fully-closed `new` windows (78 cases, 78 deaths), plus the same 156 as `cumulative`:**

| | n | bias (mean log obs/median) | MAE | cov50 | cov90 |
|---|---|---|---|---|---|
| cases `new` | 78 | +0.0044 | 0.155 | **0.718** | **0.962** |
| deaths `new` | 78 | +0.0402 | 0.171 | **0.679** | **0.962** |
| cases `new`, last 5 rounds | 14 | +0.0058 | 0.040 | 1.00 | 1.00 |
| deaths `new`, last 5 rounds | 14 | +0.0697 | 0.092 | 0.86 | 1.00 |
| cases `cumulative` | 78 | −0.0027 | 0.027 | 0.679 | 0.872 |
| deaths `cumulative` | 78 | +0.0024 | 0.031 | 0.628 | 0.897 |

By horizon, the `new` death bias grows monotonically — +0.0245 (+1), +0.0326 (+2), +0.0491
(+3), +0.0576 (+4) — which is the signature of a missing positive drift in `rho`, and is what
`RHO_BETA` exists to carry. The case bias is flat and near zero at every horizon
(+0.0028/−0.0018/+0.0051/+0.0124).

**The eight windows that closed since the previous round was issued** (the series advanced
from 12-18 to 12-25, so every window ending 2026-12-20 closed):

| round | metric | window | observed | median | ratio | pct | in 50 %? |
|---|---|---|---|---|---|---|---|
| 2026-12-15 | cases +1 | 12-12 → 12-20 (8 d) | 499 | 515 | 0.969 | 44 | yes |
| 2026-12-15 | deaths +1 | 12-12 → 12-20 (8 d) | 281 | 302 | 0.930 | 39 | yes |
| 2026-12-08 | cases +2 | 12-13 → 12-20 | 431 | 450 | 0.958 | 44 | yes |
| 2026-12-08 | deaths +2 | 12-13 → 12-20 | 244 | 262 | 0.931 | 42 | yes |
| 2026-12-01 | cases +3 | 12-13 → 12-20 | 431 | 465 | 0.927 | 41 | yes |
| 2026-12-01 | deaths +3 | 12-13 → 12-20 | 244 | 244 | 1.000 | 50 | yes |
| 2026-11-24 | cases +4 | 12-13 → 12-20 | 431 | 431 | 1.000 | 50 | yes |
| 2026-11-24 | deaths +4 | 12-13 → 12-20 | 244 | 230 | 1.061 | 55 | yes |

**All eight inside the 50 % interval**, with percentiles clustered between 39 and 55 — the
tightest set of closures this task has recorded. The medians ran 0–7 % high on cases and
mixed on deaths.

**The previous round's own forecast cannot yet be scored**, and that is a frame fact rather
than an evasion: round 2026-12-22's `+1` horizon is **2026-12-27**, which the series has not
reached (it ends 12-25). It is reported pro-rated and excluded from every aggregate:

| round | metric | window | elapsed | observed | pro-rated | prior median | ratio |
|---|---|---|---|---|---|---|---|
| **2026-12-22** | **cases +1** | 12-18 → 12-27 | **7/9 d** | **435** | **559.3** | **533** | **1.049** |
| **2026-12-22** | **deaths +1** | 12-18 → 12-27 | **7/9 d** | **266** | **342.0** | **305** | **1.121** |
| 2026-12-15 | cases +2 | 12-20 → 12-27 | 5/7 d | 292 | 408.8 | 449 | 0.910 |
| 2026-12-15 | deaths +2 | 12-20 → 12-27 | 5/7 d | 187 | 261.8 | 266 | 0.984 |
| 2026-12-08 | cases +3 | 12-20 → 12-27 | 5/7 d | 292 | 408.8 | 446 | 0.917 |
| 2026-12-08 | deaths +3 | 12-20 → 12-27 | 5/7 d | 187 | 261.8 | 260 | 1.007 |
| 2026-12-01 | cases +4 | 12-20 → 12-27 | 5/7 d | 292 | 408.8 | 463 | 0.883 |
| 2026-12-01 | deaths +4 | 12-20 → 12-27 | 5/7 d | 187 | 261.8 | 243 | 1.077 |

**What this round changed as a result.**

* **The level moved UP with the data, not by hand.** Last round the pro-rated readings
  clustered at 0.87–0.92 (forecasts running 8–13 % above the series) and the response was to
  move the level *toward* the recent dip. This round the 12-22 `+1` pro-rate reads **1.049 on
  cases and 1.121 on deaths** — the opposite sign — and the `+1` per-day case median
  accordingly rose **59.2 → 60.9** and the per-day death median **33.9 → 36.4**, entirely
  through the estimator reading a higher anchor week (435 vs 408) and a higher ratio (0.5936
  vs 0.5670). No parameter was moved to produce it.
* **The width trim continued, but smaller.** cov50 0.718/0.679 and cov90 0.962/0.962 on 156
  issued windows say the bands are still wide, so a second trim was taken — ×0.95 rather than
  ×0.90, because the deaths cumulative cov90 slack is now spent (§4.5).
* **`LEVEL_WINDOW_WEIGHTS` moved back toward smoothing**, because the dip that justified
  extra recency closed (§4.2).
* **The year-end terms were CUT rather than held**, because the record now contains a
  year-end and it says the holiday did nothing (§4.6).

**What this round deliberately did NOT change.** The persistent under-forecasting of deaths
(+0.040 over 78 windows, +0.070 over the last five rounds) is **not** answered with a further
`RHO_BETA` increase or a `RHO_ADJ` level correction, because the plateau origins — where this
forecast sits — already read −0.015 at the shipped β (§4.4). It is answered by the estimator
itself: `rho` rose 4.7 % this round because the data moved.

### 6.4 Final scorecard at the shipped set

25 origins, 94 scored points per metric per type, this round's frame
(`numbers_confirm_2026-12-29.json`, C3). Coverage SEs are quoted at the origin level, because
the four horizons of one origin share a level draw and are not four independent tests.

| | bias | MAE | RMSE | cov50 (target 0.50) | cov90 (target 0.90) |
|---|---|---|---|---|---|
| `new` cases | +0.0004 | 0.1938 | 0.2675 | 0.56 (SE 0.100) | 0.96 (SE 0.060) |
| `new` deaths | +0.0173 | 0.2478 | 0.3504 | 0.54 (SE 0.100) | 0.93 (SE 0.060) |
| `cumulative` cases | +0.0077 | 0.0467 | 0.0785 | 0.52 (SE 0.100) | 0.92 (SE 0.060) |
| `cumulative` deaths | +0.0223 | 0.0719 | 0.1294 | 0.53 (SE 0.100) | 0.89 (SE 0.060) |

By horizon, `new` cases cov50 0.60/0.58/0.57/0.50 and cov90 0.96/0.96/0.96/0.95; `new` deaths
cov50 0.56/0.58/0.52/0.50 and cov90 0.92/0.92/0.91/0.95. PIT histograms are close to flat
(cases `new` [5,9,14,11,13,10,12,6,9,5]; deaths `new` [2,15,11,9,14,13,7,9,6,8]) with a
residual deficit in the bottom decile for deaths, which the Student-t(4) ratio noise carries.

Before/after, like for like, **in the same frame on both sides** (confirm C0):

| | C bias | C MAE | C c50 | D bias | D MAE | D c50 | cum c90 |
|---|---|---|---|---|---|---|---|
| round 2026-12-22 set | −0.0015 | 0.1953 | 0.60 | +0.0157 | 0.2486 | 0.54 | 0.94/0.89 |
| **SHIPPED 2026-12-29** | **+0.0004** | **0.1938** | **0.56** | +0.0173 | **0.2478** | 0.54 | 0.92/0.89 |

Each change on its own (confirm C2, against the 2026-12-22 base): persistence 0.52 alone
moves case bias −0.0015 → +0.0002 and MAE 0.1953 → 0.1947; the level set alone moves case MAE
to 0.1944, case cov50 0.60 → 0.57 and deaths cumulative cov90 0.89 → 0.90; `K_DAY` 38/36 alone
moves case cov50 0.60 → 0.58 and nothing else; the width trim alone moves case cov50 0.60 →
0.56 and cases cumulative cov90 0.94 → 0.93; the holiday cut alone moves every all-origin
reading by at most 0.0001, because its two parameters touch no scored backtest point (the
only backtest horizon dates inside the declared year-end window belong to the last two
origins, at horizons the series has not reached and which are therefore unscored). `REGIME_DF = 4` was re-tested and again changes every all-origin
reading by ≤ 0.01, so it stays rejected.

### 6.5 Where this forecast sits among live scenarios

Every factor below is computed from the series at run time, not typed in (trace §6). The
percentile is the shipped predictive distribution's own percentile for the `+4` cumulative.

| case scenario | +1…+4 weekly | cum +4 | percentile |
|---|---|---|---|
| +10 %/week re-acceleration | 632, 541, 595, 654 | 16 424 | 86 |
| 14-day QP fit ×1.0256 | 578, 461, 473, 485 | 15 997 | 62 |
| flat persistence (B1) ×1.000 | 559, 435, 435, 435 | 15 865 | 51 |
| **SHIPPED MEDIAN** | **548, 428, 424, 423** | **15 852** | **50** |
| 56-day QP fit ×0.9921 | 554, 427, 424, 421 | 15 826 | 48 |
| 8-week weekly regression ×0.9917 | 553, 427, 423, 420 | 15 824 | 47 |
| 84-day QP fit ×0.9876 | 550, 423, 418, 412 | 15 804 | 46 |
| 28-day QP fit ×0.9870 | 550, 422, 417, 411 | 15 801 | 45 |
| 42-day QP fit ×0.9833 | 547, 419, 412, 405 | 15 783 | 44 |
| 21-day QP fit ×0.9260 | 507, 365, 338, 313 | 15 524 | 21 |
| renewed −15 %/week decline | 454, 300, 255, 217 | 15 227 | 5 |

The shipped median sits just below flat persistence and just above every medium- and
long-window QP fit — i.e. it is a plateau with a 0.8 %/week decline, which is the whole of
what the series supports. A **renewed −15 %/week decline is given about 5 %** of probability
on the cumulative at +4, and a **+10 %/week re-acceleration about 14 %**.

Selected probabilities (trace §4): P(all four weeks below the anchor week's rate) **0.262**;
P(all four above) **0.210**; P(`+4` weekly cases < 350) **0.304**; P(> 550) **0.242**;
P(cumulative cases on 2027-01-10 > 15 000) **0.990**, > 15 500 **0.812**, > 16 000 **0.375**;
P(cumulative deaths on 2027-01-10 > 7 500) **0.998**, > 8 000 **0.753**; P(`+2` window d/c
ratio > 0.60) **0.529**, < 0.50 **0.122**. The implied cumulative reported CFR on 2027-01-10
is **0.517**, against 0.5047 at the anchor — the `RHO_BETA` drift, visible.

---

## 7. Key assumptions, and where the data are too thin

1. **The two post-anchor sitreps are not used** (§4.8). Worth −3.3 % / −4.6 % on the `+1`
   medians if they were. This is the single most likely way `+1` is wrong, and it is priced
   in the trace rather than hedged into the median.
2. **No holiday level effect**, now for a positive reason (§4.6): the one year-end the record
   contains depressed neither the counts nor the reporting schedule. If New Year behaves
   differently from Christmas, `+1` will be too high and `+2` too low; the holiday terms carry
   that as uncertainty, not as a shift.
3. **The ledger is append-only and not revised.** Block N finds no revisions in six re-read
   rows, and the cumulative series never decreases. If DRC harmonises its figures downward
   within the window — which ECDC's standing note explicitly allows — a reported cumulative
   could fall below this forecast's lower bound in a way no term here models. The bulk
   *upward* reclassification hazard is modelled; a downward one is not.
4. **Deaths are posted with cases, not lagged.** Block L: the correlation between 7-day log
   cases and 7-day log deaths peaks at lag 0 (0.883) and falls monotonically to 0.306 at lag
   14. `DEATH_LAG_DAYS = 0`.
5. **The anchor is taken as final.** This forecast assumes the 12-26/12-27 confirmed gap is
   the ordinary upstream lag that the next refresh fills inside the `+1` window — which §3.3's
   sitrep evidence supports — not a change in what is published. If instead the confirmed
   series is being discontinued or re-based, nothing here would catch it.
6. **Plateau persistence is assumed, not a turn.** Twelve weeks at 463.3 ± 38.0, no QP window
   from 7 to 84 days at |t| ≥ 1.9. The model carries a mild decline (×0.9917/week) and a
   symmetric regime term; it does **not** encode either the WHO resurgence warning or the CDC
   Scenario-C assessment as a median shift, because neither comes with a number.
7. **The national series hides a two-speed epidemic** (§5). DON636 says transmission is
   interrupted in the four provinces without civil unrest and continuing in the four with it,
   and the province cuts show Nord-Kivu's share of new cases rising 49.5 → 54 → 61 → 68 %
   over four weeks. A national model cannot forecast that composition; it can only note that
   the composition is drifting toward a higher-d/c province, which is one reason `RHO_BETA`
   stays positive.
8. **Too thin to forecast, and so not forecast:** any New Year reporting pause; the effect of
   contact-follow-up changes on *reported* counts specifically (the direction is no longer
   even clear, §5); province-level paths (the series is national only); and the relationship
   between reported and true counts, which is a different task.
9. **Monte Carlo noise.** 200 000 paths; the `+3`/`+4` death medians (259, 260) and the
   `+2`/`+3` case medians (428, 424) differ from a perfectly smooth path by one or two counts,
   which is simulation noise, not signal.

---

## 8. Self-check

Run by `numbers_validate_2026-12-29.py` (**1 138 assertions, 0 failures**) against the
written file, re-deriving the frame independently from the series:

* Header matches the specification exactly, character for character; **16 rows**.
* `forecast_date` 2026-12-29, `anchor_date` 2026-12-25, `country` DRC on every row;
  `days_from_anchor` 9/16/23/30 matching `horizon_date` − `anchor_date` exactly.
* All four `horizon_date`s are Sundays strictly after the forecast date.
* Every value is a **non-negative integer**; every row is **ascending**
  `lo90 ≤ lo80 ≤ … ≤ median ≤ … ≤ hi90`.
* `new` at `+1` covers the **9-day** bridging interval 2026-12-26 → 2027-01-03 inclusive;
  `new` at +2…+4 covers 7 days each.
* **`+1` cumulative = anchor + `+1` new at every one of the nineteen quantiles**
  (14 001 + 394 = 14 395 … 14 001 + 774 = 14 775 for cases; 7 066 + 218 = 7 284 …
  7 066 + 494 = 7 560 for deaths).
* Cumulative quantiles are **≥ anchor** and **non-decreasing across horizons** at every
  quantile, for both metrics.
* Every CSV value is a quantile of the simulated joint predictive distribution written by
  `numbers_forecast_2026-12-29.py`; **nothing is hand-entered**.
* Every current-outbreak figure traces to `data/processed/DRC_numerical_data_daily.csv` or
  (for the two post-anchor sitreps, which are reported but **not used**) to
  `data/processed/DRC_numerical_data_daily_metadata.json`; every web input is cited with URL
  and date in §1.2 and is used for context only.
