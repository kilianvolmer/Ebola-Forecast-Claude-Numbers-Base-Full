# DRC — reported confirmed case & death numbers forecast
## Round 2026-12-01 (2026 Bundibugyo virus disease outbreak)

**Deliverable** `forecasts/numbers/2026-12-01_full.csv` — 16 rows, `country = DRC`,
`metric ∈ {cases, deaths}`, `type ∈ {new, cumulative}`, `horizon ∈ {+1…+4}`, median plus
central 10 %…90 % intervals.

**Frame** `forecast_date` 2026-12-01 · information cutoff 2026-12-01T00:56Z ·
`anchor_date` **2026-11-29 (Sunday)** · anchors **12 366 confirmed cases / 6 082 confirmed
deaths** · horizons 2026-12-06 (+1), 2026-12-13 (+2), 2026-12-20 (+3), 2026-12-27 (+4),
`days_from_anchor` **7 / 14 / 21 / 28**. **Every window is a plain Sunday-to-Sunday week
this round** — the `+1` nine-day bridge of round 2026-11-24 is gone (§2).

**Headline** (medians; `new` first, `cumulative` in brackets)

| | +1 2026-12-06 | +2 2026-12-13 | +3 2026-12-20 | +4 2026-12-27 |
|---|---|---|---|---|
| cases `new` | **466** (90 % 325–674) | **467** (291–764) | **465** (254–864) | **463** (225–968) |
| cases `cumulative` | **12 832** (12 691–13 040) | **13 308** (13 029–13 735) | **13 785** (13 323–14 519) | **14 259** (13 581–15 411) |
| deaths `new` | **243** (155–379) | **245** (139–427) | **244** (120–484) | **243** (105–544) |
| deaths `cumulative` | **6 325** (6 237–6 461) | **6 576** (6 409–6 834) | **6 828** (6 560–7 260) | **7 078** (6 689–7 750) |

This forecasts **reported confirmed counts only**. It is not a statement about true
incidence, about under-ascertainment, about where the curve turns, or about spillover.

---

## 1. Sources

### 1.1 In-repo — the only source of current-outbreak figures

| File | What it gives, and what was taken from it |
|---|---|
| `data/processed/DRC_numerical_data_daily.csv` | **The reference series and the only source of every current-outbreak count in this forecast.** 189 rows, `nom = DRC`, 2026-05-14 → **2026-11-29**. Both `national_cumulative_confirmed_cases` and `national_cumulative_confirmed_deaths` are populated on the last row: **12 366 / 6 082**. The anchor, every trailing window, every growth fit, every ratio, every dispersion estimate and every baseline come from this file and nothing else. |
| `data/processed/DRC_numerical_data_daily_metadata.json` | Provenance only. Both metric feeds are sourced from the GitHub mirror `INRB-UMIE/BDBV2026-Data`, `https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/`, each with `latest_date 2026-11-29` and `latest_value` **12 366 / 6 082** — matching the series row exactly. No INSP fallback row was needed: the feed itself reaches the anchor date. |
| `forecasts/numbers/2026-07-28_full.csv` … `2026-11-24_full.csv` (18 files) | The prior rounds of this task. No `prior_forecasts/` mount exists in this session, so these in-repo CSVs **are** the priors. All 18 scored in §6.3. |
| `reasoning/2026-11-24_numbers-forecast-full.md` | The previous round's reasoning — read as a prior, not copied. Its parameter settings are the starting point that §4 then changes where this round's evidence asks for a change. |
| `data/processed/uganda/`, `outdated_INSP_reports.csv`, `README_bdbv2026_mobility_data.md` | Inspected; **not used**. Uganda is a different country (out of frame), the outdated INSP file is superseded by the daily series, and the mobility README carries no counts. |

### 1.2 Web — qualitative, programme and methodological context only, never a count

All retrieved 2026-12-01; all published at or before the 2026-12-01T00:56Z cutoff. Each was
checked **against** the in-repo series rather than used in place of it.

| Source | Date | What was taken, and how it is used |
|---|---|---|
| [ECDC — event page, 2026-EIP-00026](https://www.ecdc.europa.eu/en/public-health-events/2026-eip-00026) | retrieved 2026-12-01 | The update ladder. The newest update at the cutoff is **2026-11-26**; nothing later exists. Used to establish that no newer European surveillance cut was available. |
| [ECDC — update of 2026-11-26](https://www.ecdc.europa.eu/en/public-health-events/2026-eip-00026/2026-11-26) | published **2026-11-26**, DRC data to **2026-11-24** | **12 021 confirmed cases / 5 904 deaths — identical to the in-repo 2026-11-24 row**, as are **3 332 recovered** and **1 092 in isolation**, i.e. all four columns of that row match exactly. **The strongest independent corroboration of the series this task has had, five days before the anchor.** Province split: Ituri 8 140/3 843 (28 of 36 zones), Nord-Kivu 3 181/1 779 (18 of 34), Haut-Uélé 561/240 (8 of 13), Tshopo 111/35 (7 of 23), Bas-Uélé 13/4, Nord Ubangi 10/1, Sud-Kivu 3/1, Sud Ubangi 2/1 — summing to exactly 12 021/5 904. **69 of 178 health zones** (68 at the 11-16 cut). **Contact follow-up 85.1 %** (81.6 % at the 11-16 cut). Standing notes retained: "it is likely that the outbreak in DRC is larger than currently reported", and DRC figures are still "being reviewed and harmonised, so the figures may change". Used for §3.3, §3.5 and §5. |
| [CDC CFA — scenario assessment, Ebola (Bundibugyo), DRC](https://www.cdc.gov/cfa-qualitative-assessments/php/data-research/eboladrc2026-scenarioassessment.html) | published/reviewed **2026-11-02**, indicators to 2026-10-30, counts to 2026-10-31 | **Re-fetched at this cutoff and still not updated** — still the only published forward-looking assessment covering this window. Three qualitative scenarios through January 2027: A rapid control; B multiple persistent clusters, no clear decline, roughly stable footprint; C very large sustained outbreak, cases still rising. **C most likely, with moderate confidence; several indicators consistent with B; none consistent with A.** It explicitly warns that **reported cases may have stabilised but that this "is not evidence of a true decline"**, citing reporting lags and under-detection. At the population level it records that **no vaccine or therapeutic has been approved against this virus** and that no population-level vaccination is reported. **It gives no quantitative case or death projection**, so there is still no external numeric forecast to compare this CSV against. Its totals (10 498/5 107 at 10-31) differ slightly from the in-repo series at that date (10 467/5 103) — a cut-date/harmonisation difference, noted and not used. |
| [CDC MMWR — "Modeled Scenario Projections for the Ebola Disease Outbreak Caused by Bundibugyo Virus, 2026"](https://www.cdc.gov/mmwr/volumes/75/wr/mm7522e1.htm) | June 2026 | Population-level scenario modelling from early in the outbreak, located while looking for any published forecast of this window. It is a **planning scenario set, not a forecast**, its horizon has long since passed, and CDC states so explicitly. **Recorded as searched; nothing taken into the model.** |
| [Al Jazeera / Reuters — "Africa CDC says Ebola outbreak in DR Congo still not under control"](https://www.aljazeera.com/news/2026/11/15/africa-cdc-says-ebola-outbreak-in-dr-congo-still-not-under-control) | published **2026-11-15** | Population-level response context, carried forward from last round and still the most recent of its kind: Africa CDC's director-general says the outbreak "is still serious" six months in; **over 80 % of new cases emerge outside contact lists and over 65 % of deaths occur in the community outside health centres**; delayed detection, conflict and strained services; only **US$1.3bn of US$2.9bn pledged released**. Its quoted totals are rounded and are **not** used as counts. Used in §3.3 and §5. |
| WHO Disease Outbreak News (`2026-DON630`, published 2026-11-20, data to 2026-11-17) | 2026-11-20 | Searched again at this cutoff; **no newer DON exists**, and DON630 is now superseded as the latest surveillance cut by the ECDC update of 2026-11-26. Its 2026-11-17 figures (11 613/5 678) match the in-repo row for that date exactly, which is re-recorded here as a second corroboration point. Its province 21-day movements are superseded by the ECDC 11-24 cut used in §3.3. |
| medRxiv 10.64898/2026.07.28.26359159v1 | preprint 2026-07-28 | Rolling-origin evaluation of short-term forecast models for **this** outbreak: the naive "recent seven-day mean increment" baseline had the best point accuracy for confirmed cases at 7/14/21 days; the saturating **Gompertz curve was the worst-calibrated candidate at every horizon**; 21 days is the recommended operational maximum. **Carried forward from previous rounds' documented reading; not re-fetched at this cutoff.** It justifies two method choices only — no saturating curve is imposed, and recency matters in the level — both of which this round's own backtest independently reproduces (§6.1, §6.2). |

**Safety boundary.** Only population-level surveillance figures, programme-level response
context and forecasting methodology were sought, read or used. No laboratory, diagnostic,
sample-handling, clinical-care, dosing or protocol content was searched for, opened, stored
or reproduced; where a source contains such material it was skipped and only the high-level
epidemiological finding was retained (e.g. "no vaccine or therapeutic has been approved
against this virus", which is all §5 needs).

### 1.3 Code — all under `reasoning/code/`, all executed with `python3.13`

| Script | Role | Output |
|---|---|---|
| `numbers_model_2026-12-01.py` | **The model.** Loader, frame rule, estimators, joint simulator, and the three series-only baselines. Every judgment call is a named entry in `PARAMS` with its evidence beside it. Imported *identically* by the generator, the backtest, the width study, the drift study, the confirmation and the trace, so what is scored is what ships. | — |
| `numbers_diag_2026-12-01.py` | 21 diagnostic blocks A–Q on the series alone: frame, intervals, rolling and anchor-aligned weekly totals, QP growth fits, weekly regressions, dispersion, trailing rates and ratios, artefact census, baselines, day-of-week, case→death lag, ratio z-scores, revision check, excursion persistence, dip reversion, level-set comparison. | `numbers_diag_2026-12-01.json` |
| `numbers_priorcheck_2026-12-01.py` | Scores all **18** prior rounds of this task against what the series has since reported. A window is scored only when **both** endpoints are reported dates for that metric — no interpolation enters any score. | `numbers_priorcheck_2026-12-01.json` |
| **`numbers_widthcheck_2026-12-01.py`** | **New this round, and the round's central question**: are the bands too wide? Part A sweeps a uniform scale on the four width terms; Part B re-tests the Student-t shared regime step; Part C puts `K_DAY` at the measured values; Part D scores candidate combinations on all and on plateau origins; Part E tests the targeted split (trim the per-window term, raise the shared one). | `numbers_widthcheck_2026-12-01.json` |
| `numbers_rhodrift_2026-12-01.py` | Re-measures the death-minus-case growth differential three independent ways (A1–A3), then sweeps `RHO_BETA` and `RHO_ADJ` through the whole model on all and on plateau origins, and splits the death bias by origin block. | `numbers_rhodrift_2026-12-01.json` |
| `numbers_rhocheck_2026-12-01.py` | Model-free, direct measurement: which trailing window set, at which shrinkage, best predicts the d/c ratio actually realised over the next 1 and 4 weeks. | `numbers_rhocheck_2026-12-01.json` |
| `numbers_backtest_2026-12-01.py` | Rolling-origin backtest of the shipped procedure over **22 weekly origins (2026-06-30 … 2026-11-24) at `REPORT_LAG = 2`**, which reproduces this round's frame exactly (Sunday anchor, 7-day `+1`). Parts A–F sweep persistence, level sets, death-level sets, ratio shrinkage, widths, growth-window sets, dependence and report lag, and score the three baselines on identical points. | `numbers_backtest_2026-12-01.json` |
| `numbers_confirm_2026-12-01.py` | Final confirmation of the **candidate shipped set** before anything is written: like-for-like against round 2026-11-24's set, death-level set × shrinkage in both frameworks, the four width changes one at a time and together, the final scorecard with PIT, by-horizon coverage and **origin-level coverage standard errors**, and the baselines on identical points. | `numbers_confirm_2026-12-01.json` |
| `numbers_forecast_2026-12-01.py` | **The generator.** Writes the CSV. Every value is a quantile of the simulated joint predictive distribution; nothing is hand-entered. | `forecasts/numbers/2026-12-01_full.csv`, `numbers_params_2026-12-01.json` |
| `numbers_trace_2026-12-01.py` | The audit trail: the deterministic central path, the dependence matrix, implied band widths, scenario placement (every scenario factor **computed live from the series**, not hand-typed), and the comparison with the previous round. | `numbers_trace_2026-12-01.json` |
| `numbers_validate_2026-12-01.py` | Independent re-derivation of the frame from the series and **1 134 assertions** on the written file. | stdout: `1134 checks, 0 failures` |

---

## 2. Frame

* `forecast_date` = **2026-12-01** (pipeline runtime contract; today, UTC).
* Information cutoff = **2026-12-01T00:56Z**. Everything used was published at or before it.
* Country = **DRC** only.
* `anchor_date` = the latest date on or before the cutoff on which the DRC series reports
  either cumulative confirmed cases or deaths = **2026-11-29 (Sunday)**. Both metrics are
  present on that row, so each metric's anchor is its own value on that date:
  **cases 12 366**, **deaths 6 082**. Re-derived independently from the file by
  `numbers_validate_2026-12-01.py`, which asserts all three values, and corroborated five
  days back by the ECDC update of 2026-11-26 (12 021/5 904 at 2026-11-24 — the series row
  exactly, including recovered and in-isolation) and twelve days back by WHO DON630
  (11 613/5 678 at 2026-11-17 — again exactly).
* Horizons = the first four Sundays strictly after `forecast_date`:

| horizon | `horizon_date` | `days_from_anchor` | `new` covers | days |
|---|---|---|---|---|
| +1 | 2026-12-06 | **7** | 2026-11-30 → 2026-12-06 inclusive | 7 |
| +2 | 2026-12-13 | 14 | 2026-12-07 → 2026-12-13 | 7 |
| +3 | 2026-12-20 | 21 | 2026-12-14 → 2026-12-20 | 7 |
| +4 | 2026-12-27 | 28 | 2026-12-21 → 2026-12-27 | 7 |

`cumulative` = the reported cumulative count on `horizon_date`.

**The frame change matters and must be stated.** Round 2026-11-24 had a **nine-day** `+1`
bridge off a Friday anchor, because the feed then lagged the forecast date by four days.
The feed now lags by **two** days and lands on a Sunday, so **`+1` is a plain seven-day
Sunday-to-Sunday week**, identical in shape to +2…+4. Three consequences run through this
file:

1. The `+1` `new` medians are **not** comparable with last round's. Last round's `+1` of
   563 cases covered 9 days (62.55/day); this round's 466 covers 7 (66.78/day). **Per day
   the level is 6.8 % higher, not 17 % lower.** The cumulative medians on the shared
   horizon dates are the like-for-like comparison (§6.4).
2. Every backtest, sweep and confirmation re-runs at **`REPORT_LAG = 2`** rather than 4.
   The shorter lag removes two days of extrapolation, so **all-origin case MAE falls from
   0.2336 to 0.1933 for that reason alone** — not because anything improved. No score in
   §6 is comparable with the corresponding number in the 2026-11-24 file.
3. The day-of-week correction question closes itself. Last round the extra weekend in the
   9-day bridge implied a +0.9 % factor (declined). This round the `+1` window covers each
   weekday exactly once, and diag block K puts its factor at **1.0027** (cases) /
   **1.0057** (deaths) — arithmetically 1.00. No correction, and no judgment call.

---

## 3. What the series says

### 3.1 Cases: a nine-week plateau, and the anchor week is its *high* side

Anchor-aligned (Sunday-to-Sunday) weekly confirmed-case totals
(`numbers_diag_2026-12-01.json` D):

| week ending | 10-04 | 10-11 | 10-18 | 10-25 | 11-01 | 11-08 | 11-15 | 11-22 | **11-29** |
|---|---|---|---|---|---|---|---|---|---|
| cases | 487 | 463 | 486 | 508 | 472 | 458 | 442 | 454 | **480** |
| deaths | 224 | 233 | 221 | 285 | 239 | 228 | 239 | 239 | **250** |

Over these nine weeks the case mean is **472.2** with sd **20.3**, a coefficient of
variation of **4.3 %** — the tightest this plateau has been — and the anchor week sits at
z = **+0.38**. Non-overlapping four-week blocks: 10-11…11-01 mean 482.25, 11-08…11-29 mean
458.5, a block ratio of **0.951** (×0.9875/week). So the medium-term tilt is still very
slightly down, while **the last three weeks have risen: 442 → 454 → 480**.

Trailing per-day case rates at the anchor (block H): **7 d 68.571**, 14 d 66.714,
21 d 65.524, 28 d 65.500, 35 d 65.886, 42 d 67.000, 56 d 67.196, 70 d 66.186. **This is the
mirror image of last round**, where the 7-day rate was the *lowest* of the short windows;
now it is the highest, **4.7 % above the 21-day**. Block P records the live reading
directly: the anchor week is **+5.15 % above its own trailing four-week mean** of 456.5.

The whole live content of the level choice is still small: the candidate sets span
`L0_raw` **66.58** (equal-4) to **68.57** (7-only), a **3.0 %** spread, with the shipped
blend at 67.40 (block P2).

### 3.2 Growth: the decline signal of last round has washed out

Interval-censored quasi-Poisson log-linear fits of the reported case increments, by trailing
window (block E; weekly multiplier and t-statistic), with last round's weekly multiplier
beside it:

| window | 14 d | 21 d | 28 d | 35 d | 42 d | 49 d | 56 d | 70 d | 84 d |
|---|---|---|---|---|---|---|---|---|---|
| weekly × | 0.9483 | 1.0038 | 0.9994 | 0.9922 | 0.9831 | 0.9857 | 0.9924 | 1.0053 | 0.9932 |
| t | −0.42 | +0.06 | −0.02 | −0.31 | −0.87 | −0.93 | −0.61 | +0.56 | −0.97 |
| *(round 11-24)* | *0.9995* | *0.9873* | *0.9374* | *0.9699* | *0.9730* | *0.9823* | *0.9920* | *1.0009* | *0.9839* |

**Every medium window has moved up.** The 28-day fit went from ×0.9374 (t −1.65) to
×0.99942 (t −0.02); the 35- and 42-day fits from ×0.970/×0.973 to ×0.992/×0.983.
**Not one window from 14 to 84 days now reaches |t| = 1**, where last round the 28-day and
84-day fits reached 1.65 and 2.30. OLS on log weekly totals (block F) says the same: ×1.042
over 3 weeks, ×1.017 over 4, ×1.002 over 5, ×0.988 over 6, ×0.988 over 7, ×0.994 over 8,
×1.006 over 10, ×0.995 over 12. The honest reading: **this is a flat series with noise, and
the mild decline visible a week ago is no longer visible at any window.**

The shipped central growth is the weighted blend of the seven fits, then shrunk 50 % toward
pure persistence (§4.1): **r₀ = −0.00096485/day = ×0.99327 per week**. That is a **0.67 %
weekly decline, damped** — smaller than last round's 1.13 %, and **the model re-aimed itself
from the data; no parameter was changed to produce it.**

### 3.3 Deaths: the ratio has settled, and the window ladder has gone flat

Weekly death:case ratio (same weeks as §3.1): 0.4600, 0.5032, 0.4547, 0.5610, 0.5064,
0.4978, **0.5407, 0.5264, 0.5208**.

Trailing aggregate ratios at the anchor: **7 d 0.5208**, 14 d 0.5236, 21 d 0.5291,
28 d 0.5213, 35 d 0.5182, 42 d 0.5259, 56 d 0.5140, 70 d 0.5072. **The monotone
rise-as-the-window-shortens that dominated last round is gone**: the whole ladder now sits
in a 0.507–0.529 band with no ordering, and the 7-day reading is no longer the extreme. The
anchor week's z against its own eight-week baseline is **+0.40** and the fortnight z is
**+0.57** (block M) — against +1.01 and +0.93 last round. Block O's thresholds for carrying
an excursion forward (|z| ≥ 1.0) are **not reached on either horizon**, so there is no
excursion to damp and no excursion to carry.

The shipped rho is **0.52345** (§4.2), between the 7-day (0.5208) and 14-day (0.5236)
trailing readings, and **1.9 % below last round's 0.5336** — again, read from the data.

**The province picture, and a disagreement that must be recorded.** The ECDC cut of
2026-11-26 (data to 11-24) against the cut of 2026-11-19 (data to 11-16) gives the first
clean eight-day province interval this task has had:

| province | cases added 11-17 → 11-24 | deaths added | d/c on the interval | share of new cases |
|---|---|---|---|---|
| Ituri | 8 140 − 7 911 = **229** | 3 843 − 3 738 = **105** | 0.459 | 44.3 % |
| Nord-Kivu | 3 181 − 2 925 = **256** | 1 779 − 1 623 = **156** | **0.609** | **49.5 %** |
| Haut-Uélé | 561 − 532 = 29 | 240 − 229 = 11 | 0.379 | 5.6 % |
| Tshopo | 111 − 108 = 3 | 35 − 33 = 2 | — | 0.6 % |
| **total** | **517** | **274** | **0.530** | 100 % |

(517 and 274 are exactly 12 021 − 11 504 and 5 904 − 5 630, so the province rows close.)
**Nord-Kivu is now adding more cases than Ituri for the first time**, at a d/c of 0.609
against Ituri's 0.459. Sizing it as before, national d/c ≈ (1−s)·0.459 + s·0.609 with s =
Nord-Kivu's share: s = 0.44 → 0.525, s = 0.495 → 0.533, s = 0.55 → 0.542. **So the mix
arithmetic implies the national ratio should be rising about 1.6 % per 5-point share
shift, i.e. roughly +1 to +1.5 %/week at the pace the share is moving.**

**The national series disagrees.** Its last four weekly d/c readings are 0.4978, **0.5407,
0.5264, 0.5208** — falling, not rising, over exactly the window in which Nord-Kivu's share
grew. **The series is the reference and wins.** The disagreement is recorded, not resolved:
plausible causes are that the ECDC province cuts (11-16, 11-24) are not Sunday-aligned with
the national weeks, that within-province ratios are themselves moving, or that province
figures are harmonised on a different schedule — ECDC's own note that DRC data are "still
being reviewed and harmonised" covers all three. **The practical consequence is that the
mix argument is used only to justify keeping the ratio drift non-negative, never to size
it** (§4.2b). Al Jazeera/Reuters (2026-11-15) supplies the population-level mechanism that
keeps a high ratio plausible rather than artefactual: **over 65 % of deaths occur in the
community outside health centres** and **over 80 % of new cases arise outside contact
lists** — a system finding deaths at least as readily as cases.

### 3.4 Dispersion — last round's doubling has unwound

Daily-increment negative-binomial dispersion over trailing windows (block G), with last
round beside it:

| window | 14 d | 21 d | 28 d | 42 d | 56 d |
|---|---|---|---|---|---|
| cases k | 17.8 | 24.1 | 26.9 | 29.4 | 30.6 |
| *(round 11-24)* | *14.6* | *20.6* | *21.6* | *25.1* | *26.4* |
| deaths k | 52.7 | 66.9 | 71.5 | 76.5 | 63.2 |
| *(round 11-24)* | *39.4* | *44.9* | *71.5* | *58.9* | *55.8* |

The ragged fortnight that drove last round's cut (109 cases on 11-17 against 39 on 11-20)
has been replaced by a steady run — the last nine daily case increments are 59, 65, 69, 66,
68, 87, 78, 64, 48. `K_DAY_CASES` moves **24 → 27** and `K_DAY_DEATHS` **50 → 62**; both are
**measured, not chosen** (§4.3).

### 3.5 Reporting artefacts checked

* **Backlog dumps.** One bulk reclassification in the whole record: 2026-07-22 posted +369
  cases and +236 deaths against a trailing median of 63/day (×5.9). (Three much smaller
  early steps, 2026-05-28/29 and 06-04, are at 8–23/day base rates and are not treated as
  dumps.) It stays in the cumulative anchor — the anchor is the *reported* figure — but is
  excluded from every level, growth, ratio and dispersion estimate here and at every
  backtest origin. **130 dump-free days have now followed.** A forward hazard is still
  carried (§4.3); ECDC's standing note that DRC figures are "still being reviewed and
  harmonised, so the figures may change" is the live reason to keep it rather than retire
  it.
* **Gaps.** 11 missing dates in 201 days; **only one since 2026-09-01** (2026-11-02, a
  whole-row gap the cumulative ledger spans as a single 2-day interval). **No metric-level
  blanks remain.** All four horizon dates are Sundays, and **all 13 Sundays in the last 90
  days carry both metrics**, so the missed-report probability stays low (§4.3).
* **Right-truncation.** None at the anchor: the series' last row carries both metrics, and
  the metadata records `latest_date 2026-11-29` on both feeds with values matching the row,
  so the anchor is a complete cut rather than a partial one.
* **Testing scale-up.** No step change. Health zones went **68 → 69 of 178** between the
  11-16 and 11-24 cuts (66 → 67 → 67 → 68 → 68 → 69 over six weekly cuts) — one zone, 1.4 %.
  Contact follow-up rose 81.6 % → **85.1 %**, within the band it has oscillated in all
  autumn (86.0 % at 11-03, 69.8 % at 11-07, 83.1 % at 11-14, 81.6 % at 11-16). **Neither is
  a change in ascertainment large enough to bend the reported curve inside four weeks**, and
  neither is built in. It is noted that a rising follow-up percentage is, if anything, a
  mild upside risk to *reported* counts; it is left in the bands, not in the median.
* **Revisions.** The revision check (block N) finds no retrospective edits to previously
  published rows: six probe dates spanning 10-04 → 10-31 all still carry the values earlier
  rounds recorded.
* **Day of week.** `+1` covers each weekday exactly once; factor 1.0027 / 1.0057 (block K).
  No correction (§2).

---

## 4. Method, and every judgment call in it

One model generates all 16 rows. Daily log-intensity paths are simulated forward from the
anchor; each path accumulates its own increments, so `cumulative` is built **on the path**
and quantiles are never added across horizons. 200 000 paths, seed 20261201.

Per path: a shared level draw, a Student-t(5) growth-rate draw damped weekly, a daily random
walk on log intensity, one shared persistent regime step, a per-window reporting shock shared
by the two metrics, negative-binomial counting noise, a death ratio that drifts and jitters
around rho, a missed-report mechanism on each horizon date, and a bulk-reclassification
hazard.

### 4.1 Central level and growth — the arithmetic

**Growth.** Seven interval-censored QP fits, weighted {14:0.12, 21:0.12, 28:0.12, 35:0.16,
42:0.16, 49:0.16, 56:0.16} (the spread of windows *is* the robustness device — no single
window is treated as the answer; 7- and 10-day windows are excluded as one week of
within-week shape with no information about a four-week horizon):

```
r_fit = 0.12(−0.0075784) + 0.12(+0.0005351) + 0.12(−0.0000836)
      + 0.16(−0.0011183) + 0.16(−0.0024388) + 0.16(−0.0020641) + 0.16(−0.0010943)
      = −0.00090941 + 0.00006421 − 0.00001003
        − 0.00017893 − 0.00039021 − 0.00033026 − 0.00017509
      = −0.0019297 / day   (×0.98658 per week)
```

Shrunk toward naive persistence with `GROWTH_PERSISTENCE_WEIGHT = 0.50`:

```
r0 = (1 − 0.50) × (−0.0019297) = −0.00096485 / day   (×0.99327 per week)
```

*Judgment call — persistence weight held at 0.50.* This is the **case-bias zero-crossing of
the rolling-origin backtest, re-measured in this round's frame** (`REPORT_LAG = 2`, 22
origins): bias −0.0527 at w = 0, −0.0216 at 0.30, −0.0065 at 0.45, **−0.0012 at 0.50**,
+0.0038 at 0.55, +0.0090 at 0.60, +0.0499 at w = 1.0. **The crossing is at 0.50 to two
decimal places** — it happened to move to 0.50 last round and has stayed there under a
different frame, which is the best evidence the task has that it is not an artefact of one
lag. No change. (The +3/+4-only crossing is a little higher, at w ≈ 0.56, bias −0.0087 at
0.50; the whole-horizon crossing is taken, as at every previous round.)
Applied forward, the rate is damped at `DAMP = 0.85` per week, **symmetrically** — a drawn
rebound damps too — and the deceleration is applied to the **rate**, never imposed on the
**level**, because the published rolling-origin evaluation of this outbreak found the
saturating Gompertz the worst-calibrated candidate at every horizon.

**Level.** Trailing-window mean daily rates, each re-centred from its own midpoint to the
anchor by exp(r₀ · W/2), then averaged with `LEVEL_WINDOW_WEIGHTS = {7:0.50, 14:0.30,
21:0.20}`:

| W | raw rate/day | re-centre ×exp(r₀·W/2) | re-centred | weight | contribution |
|---|---|---|---|---|---|
| 7 | 68.57143 | 0.996629 | 68.34025 | 0.50 | 34.17013 |
| 14 | 66.71429 | 0.993268 | 66.26522 | 0.30 | 19.87957 |
| 21 | 65.52381 | 0.989920 | 64.86334 | 0.20 | 12.97267 |
| | | | | | **L₀ = 67.02236 /day** |

L₀ = 67.02236/day = **469.16 cases/week**, which is also the pre-drift `+1` window total
because `+1` is seven days.

*Judgment call — level set held, and this round it matters a little more than last.* The
candidate sets span `L0_raw` 66.58–68.57, a **3.0 %** spread (last round 2.3 %), and the
live end-to-end effect is visible: the +4 cumulative case median moves from 14 234
(equal-4) to 14 261 (shipped) to 14 298 (7-only) — a span of **0.45 %**
(`numbers_trace_2026-12-01.json` §7). The backtest separates the column by 6.7 % of MAE
(7-only 0.1916, shipped 0.1937, 14-only 0.2044) while the **case bias — the statistic this
task centres on — moves only −0.0018 to +0.0017 across the whole column** (backtest PART
D). 7-only has the best MAE and the published evaluation of this outbreak prefers the naive
7-day mean; against that, the 7-day window is **not reliably the best single window** — two
rounds ago it was the lowest of the four and this round it is the highest, which is exactly
why some smoothing is kept. Held, and the sensitivity is published above rather than hidden.

**Deterministic central path** (`numbers_trace_2026-12-01.json` §2). With drift(k) =
r₀ · Σⱼ₌₁..ₖ 0.85^((j−1)/7) and mean daily intensity L₀·exp(drift):

| horizon | days | mean rate/day | deterministic `new` cases | simulated median |
|---|---|---|---|---|
| +1 | 7 | 66.7758 | 467.43 | **466** |
| +2 | 7 | 66.3927 | 464.75 | **467** |
| +3 | 7 | 66.0688 | 462.48 | **465** |
| +4 | 7 | 65.7947 | 460.56 | **463** |

**Why the simulated `+1` median (466) sits slightly *below* `+2` (467) when the
deterministic path declines.** It is the missed-report mechanism, and it is correct
modelling of a *reported* count on a *named date*. With `MISS_PROB = 0.05` and
`MISS_2DAY_SHARE = 0.25`, a window loses on average 0.05 × 1.25 = **0.0625 days** to a
missing sitrep on its own horizon date — and **gains** whatever the previous window lost.
`+1` has no predecessor to gain from, so it alone is depressed by ≈ 0.9 % of a week ≈ 4
cases: 467.4 − 4 ≈ 463, against +2's 464.8 unchanged. The remaining ~0.5 % by which all
four simulated medians exceed their deterministic centres is the right-skew of the
multiplicative shocks. **Nothing is added by hand, and the effect is 0.2 % of the median.**

### 4.2 The death ratio — settled this round, and the set is held

`DEATH_LEVEL_MODE = "direct"`: rho is the quotient of the weighted trailing **death** rate
and the weighted trailing **case** rate over the *same* window set, so the re-centring
factor cancels exactly.

```
DEATH_LEVEL_WINDOW_WEIGHTS = {7:.35, 14:.30, 21:.20, 28:.15}   (held)

D0_raw = 0.35(35.71429) + 0.30(34.92857) + 0.20(34.66667) + 0.15(34.14286)
       = 12.50000 + 10.47857 + 6.93333 + 5.12143 = 35.03333 deaths/day
L0_raw = 0.35(68.57143) + 0.30(66.71429) + 0.20(65.52381) + 0.15(65.50000)
       = 23.99999 + 20.01429 + 13.10476 + 9.82500 = 66.94405 cases/day
rho_short = 35.03333 / 66.94405 = 0.523323
rho_long  = 42-day aggregate ratio = 1480 / 2814 = 0.525942
rho       = 0.95 × 0.523323 + 0.05 × 0.525942 = 0.523454
central death rate = 0.523454 × 67.02236 = 35.083/day = 245.58/week
```

#### (a) The level: the decision is nearly moot this round

Both frameworks were re-run (`numbers_confirm_2026-12-01.json` C1 and
`numbers_rhocheck_2026-12-01.json` A):

| death-level set | whole-model death bias / MAE | direct ratio MAE, 1 wk | live rho |
|---|---|---|---|
| {7:1.0}, s = 0.05 | **+0.0189 / 0.2398** | 0.03388 | 0.5211 |
| {7:.4,14:.35,21:.25}, s = 0.05 | +0.0230 / 0.2442 | 0.03110 | 0.5239 |
| **{7:.35,14:.30,21:.20,28:.15}, s = 0.05 — shipped** | **+0.0252 / 0.2466** | **≈0.0304** | **0.5235** |
| {7:.35,…,28:.15}, s = 0.00 | +0.0230 / 0.2451 | ≈0.0304 | 0.5233 |
| {7:.35,…,28:.15}, s = 0.15 | +0.0289 / 0.2502 | — | 0.5237 |
| equal-4, s = 0.05 | +0.0284 / 0.2495 | **0.03025** | 0.5238 |
| {14:1.0}, s = 0.05 | +0.0240 / 0.2460 | 0.03047 | 0.5237 |

The two frameworks disagree in direction, as they did last round: the whole-model backtest
prefers **recency** ({7:1.0} best, by 2.8 % of MAE end to end) and the direct ratio
measurement prefers **smoothing** ({7:1.0} worst, by **12 %** end to end). The standing
rule is applied again — *the direct measurement isolates the question being decided and is
the larger effect, so it wins where they differ by this little* — and the smoothed set is
held. **It barely matters: every candidate lands between rho 0.5211 and 0.5239, a 0.5 %
span, worth about one death per week at any horizon.**

`RHO_SHRINK_LONG` is **held at 0.05** although both frameworks now put their optimum at
**s = 0** (whole-model +0.0230/0.2451 at 0 against +0.0252/0.2466 at 0.05; the direct
measurement's optimum is s = 0.0 for every smoothed set). The reason is that the live
difference is **0.0002 of rho — 0.04 %, under 0.1 deaths per week** — while the parameter
is the only damper the model has against a one-week d/c spike landing inside the `+1`
window, which diag block O shows persists 0.35 into the following week. A token 0.05 is
cheap insurance bought at a cost below measurement noise.

#### (b) The drift: `RHO_BETA` held at +0.004, but the evidence under it has changed shape

Last round this parameter moved from −0.002 to +0.004 because **all four** direct routes
said +1 % to +2.3 %/week. **Three of the four have now moved**
(`numbers_rhodrift_2026-12-01.json`):

| measurement | this round | *(round 11-24)* |
|---|---|---|
| **A1** QP fits of the two metrics over the *same* trailing windows, weighted by `GROWTH_WINDOW_WEIGHTS` | **−0.000352/day = ×0.99754/week** — per-window 14 d ×0.9849, 21 d ×0.9720, 28 d ×1.0026, 35 d ×1.0073, 42 d ×0.9911, 49 d ×1.0092, 56 d ×1.0080, 70 d ×1.0100, 84 d ×1.0092: **mixed sign at short windows, positive at long** | *+0.00329/day = ×1.0233/wk, positive at every window* |
| **A2** OLS on log weekly d/c | 6 wk ×0.9951 (t −0.43), 8 wk ×1.0101 (t +1.04), **10 wk ×1.0111 (t +1.68)**, **12 wk ×1.0097 (t +2.06)**, 14 wk ×1.0064 (t +1.66), 18 wk ×0.9998 (t −0.08) | *10 wk ×1.0142 (t +1.76), 12 wk ×1.0100 (t +1.70)* |
| **A3** death weekly factor ÷ case weekly factor | ×0.9951 (6 wk), ×1.0101 (8), ×1.0111 (10), ×1.0097 (12), ×1.0064 (14), ×0.9998 (18) | *×1.025 (6 wk), ×1.0138 (8)* |
| the trailing-window ladder itself | 0.5072 (70 d) → 0.5208 (7 d) over ten weeks ≈ **+0.3 %/week** | *0.5029 → 0.5448 ≈ +0.9 %/week* |
| **§3.3** province mix shift (ECDC 11-16 vs 11-24 cuts) | ≈ **+1 to +1.5 %/week** — **but contradicted by the national weekly series, which fell over the same window** | *≈ +1 %/week* |

**The measurements now straddle zero.** The short-window QP differential is mildly
*negative*, the 6-week d/c OLS is mildly negative, the 10–14-week OLS is mildly positive
and for the first time **statistically significant (t +2.06 at 12 weeks)**, and the window
ladder gives +0.3 %/week. The backtest brackets it from both sides: at the shipped +0.004,
all-origin death bias is **+0.025** (wants more) while plateau-origin death bias is
**−0.011** (wants less), with n = 82/30 and origin-level SEs that make both insignificant.

| `RHO_BETA` | all-origin death bias | plateau death bias |
|---|---|---|
| −0.002 | +0.0396 | +0.0043 |
| **+0.004 (shipped, held)** | **+0.0247** | **−0.0106** |
| +0.008 | +0.0155 | −0.0194 |
| +0.016 | −0.0034 | −0.0378 |

**+0.004 is held** because it is the only value inside the straddle that leaves both
backtest readings within about 1 SE of zero on opposite sides, and because it is worth
**~4 deaths at +4** either way. Changing it on evidence that has weakened in one direction
and strengthened in another would be churn.

**A `RHO_ADJ` level correction was re-built, re-scored and again rejected** (rhodrift PART
D). The death bias by horizon at the shipped set is +0.034 / +0.032 / +0.024 / +0.006 — it
*declines* with horizon, which a flat level shift cannot fit; and `RHO_ADJ` = 1.02 would buy
0.020 of all-origin bias while pushing the live regime, already at −0.011, about 2 % further
high.

Where the shipped rho sits among the alternatives (`numbers_trace_2026-12-01.json` §6, with
`new deaths` computed against the shipped case medians and the percentile each lands at in
the shipped death distribution):

| assumed ratio | value | `new` deaths +1…+4 | percentile in the shipped distribution |
|---|---|---|---|
| 21-day trailing | 0.5291 | 247, 247, 246, 245 | 52, 51, 51, 51 |
| 42-day trailing (rho_long) | 0.5259 | 245, 246, 245, 244 | 51, 50, 50, 50 |
| 14-day trailing | 0.5236 | 244, 244, 243, 242 | 50, 50, 50, 50 |
| **SHIPPED rho** | **0.5235** | **244, 244, 243, 242** | **50, 50, 50, 50** |
| 28-day trailing | 0.5213 | 243, 243, 242, 241 | 50, 50, 49, 50 |
| anchor week's own | 0.5208 | 243, 243, 242, 241 | 50, 50, 49, 50 |
| 56-day trailing | 0.5140 | 240, 240, 239, 238 | 48, 48, 48, 48 |
| previous round's shipped rho | 0.5336 | 249, 249, 248, 247 | 53, 52, 52, 52 |
| mean of the last 13 weekly ratios | 0.5006 | 233, 234, 233, 232 | 44, 44, 45, 46 |
| cumulative reported CFR | 0.4918 | 229, 230, 229, 228 | 41, 42, 44, 45 |

**Every defensible ratio in the record lands between the 41st and 53rd percentile** of the
shipped death bands — a tighter cluster than last round's 38–53, because the ratio ladder
itself has gone flat. The ratio decision is comfortably inside the forecast's own
uncertainty.

### 4.3 The stochastic structure

| term | value | what it is, and what it rests on |
|---|---|---|
| `LEVEL_LOGSD` | 0.065 *(held)* | Per-path anchor-level uncertainty, shared by all four windows and both metrics. |
| `REGIME_SHIFT_SD` | 0.095 *(held)* | One persistent step per path, also shared by all windows and both metrics. **It is the same mathematical object as `LEVEL_LOGSD`** — a per-path multiplicative constant — so what the cumulative bands see is the quadrature total, √(0.065² + 0.095²) = **0.115**. |
| `GROWTH_SD`, `GROWTH_DF` | 0.021, 5 *(held)* | Per-path growth-rate spread with Student-t(5) tails; compounds with horizon. |
| `RW_SD` | 0.0145/day *(held)* | Random walk on log intensity. |
| `WIN_SHOCK_SD` | **0.122** (was 0.132) | Per-window reporting shock, **shared by cases and deaths** (they come out of the same sitrep) and independent across windows. Last round it was trimmed *less* than the other width terms **for an explicit reason — the `+1` window was a ragged nine-day bridge carrying an extra weekend. That reason has expired** (§2). widthcheck PART E: the trim moves death `new` cov50 0.61 → 0.58 with case bias, case MAE and cumulative cov90 all unchanged. |
| `K_DAY_CASES` | **27** (was 24) | **MEASURED, NOT CHOSEN** (§3.4). The column is now 17.8 / 24.1 / 26.9 / 29.4 / 30.6 against 14.6 / 20.6 / 21.6 / 25.1 / 26.4 a round ago — last round's doubling of daily case dispersion has unwound. 27 sits between the 28-day and 42-day readings and above the noisiest short one, exactly the position 24 held against the previous column. |
| `K_DAY_DEATHS` | **62** (was 50) | **ALSO MEASURED.** The death column is 52.7 / 66.9 / 71.5 / 76.5 / 63.2 — **50 is now below every one of them**, where a round ago the column bracketed it. 62 is the middle of the current column. Holding 50 would mean carrying counting noise the series no longer shows. |
| `RHO_BETA` | +0.004 *(held)* | §4.2(b). |
| `RHO_SLOPE_SD` | **0.042** (was 0.036) | Spread of the weekly relative ratio drift, fat-tailed, both signs. This is the **death-specific compounding** width, so it acts on the death *cumulative* bands and nowhere else — and **deaths cumulative cov90 is the one coverage reading genuinely under target** (0.87 overall, 0.91/0.90/0.80/0.84 by horizon, against 0.90; cases cumulative is 0.90). widthcheck PART E shows the raise lifts it to 0.89 without touching the case bands or the death `new` middle. 4.2 %/week stays well inside what the series shows (last four weekly d/c: .4978 .5407 .5264 .5208). |
| `RHO_EPS_SD`, `RHO_EPS_DF` | 0.070, t(4) *(held)* | Per-window ratio noise. The last 13 anchor-aligned weekly d/c readings still have log-sd ≈ 0.07. The fat upper tail repairs occasional large under-prediction of deaths without over-widening the middle. |
| `DEATH_CASE_NOISE_SHARE`, `DEATH_LAG_DAYS` | 0.85, 0 *(held)* | How strongly the drawn deaths track the **realised** noisy case count in the same window. Block L re-confirms lag 0: the case/death correlation peaks at lag 0 and falls monotonically — in a sitrep ledger the two are posted together. Together these produce within-window case/death Spearman correlations of **0.80 / 0.84 / 0.87 / 0.88**. |
| `MISS_PROB`, `MISS_2DAY_SHARE` | 0.05, 0.25 *(held)* | Probability a horizon date carries no sitrep, so the reported cumulative on that date is the previous day's and the missed days fall into the next window. 11 whole-row gaps in 201 days but only one since 2026-09-01, no metric-level blanks left, and all 13 recent Sundays complete. §4.1 shows exactly how this depresses the `+1` median by ~4 cases. |
| `DUMP_HAZARD_PER_DAY`, median, logsd, death share | 0.0040, 250, 0.55, 0.60 *(held)* | Bulk-reclassification hazard: one event in the record, discounted because **130** dump-free days have now followed. Size and death share taken from the 2026-07-22 step itself (236/369 = 0.640). Kept rather than retired because ECDC still records DRC figures as under review and harmonisation. ≈ **2.8 %** probability of a step inside any of this round's four 7-day windows. |
| `REGIME_DF` | **None** *(re-tested, re-rejected)* | A Student-t shared regime step was re-tested this round at **df 3, 4 and 6 and sd 0.095, 0.110, 0.125, 0.140** (widthcheck PART B, confirm C2). **It changed case `new` cov50 by 0.00 at every single setting.** It stays off — now for a measured reason rather than an inherited one. |

### 4.4 The width question — why only four small, mostly measured changes

Two readings say the bands look wide in the middle:

1. **Rolling origin** at this round's frame (22 origins): case `new` cov50 **0.65**, death
   `new` cov50 **0.60**, against 0.50; cov90 0.94/0.94 against 0.90.
2. **The shipped-forecast record** (§6.3): cov50 **0.67** / **0.65** over 66 closed `new`
   windows, cov90 0.95/0.95.

Taken at n = 82 (or 66) windows those are ≈ 2.8 SE above target and would demand a large
trim. **They are not that many independent tests.** The four horizons of one origin share
the same level draw, the same regime draw and the same realised weeks, so the honest
denominator for a *coverage* statistic is the **22 origins** (18 rounds, in the shipped
record), giving SE = √(0.25/22) = **0.107**:

| reading | value | target | SE (origin-level) | distance |
|---|---|---|---|---|
| case `new` cov50 | 0.65 | 0.50 | 0.107 | **1.4 SE** |
| death `new` cov50 | 0.60 | 0.50 | 0.107 | **0.9 SE** |
| case `new` cov90 | 0.94 | 0.90 | 0.064 | **0.6 SE** |
| death `new` cov90 | 0.94 | 0.90 | 0.064 | 0.6 SE |
| case `cum` cov90 | 0.90 | 0.90 | 0.064 | 0.0 SE |
| death `cum` cov90 | **0.87** | 0.90 | 0.064 | **−0.5 SE** |

**None of it is significant, and the one reading that is below target is deaths
cumulative.** Three further findings point the same way:

* **widthcheck PART A** — a uniform trim barely moves cov50 (0.65 at scale 1.00, 0.65 at
  0.90, 0.63 at 0.85, 0.60 at 0.80, 0.56 at 0.70) **while cumulative cov90 collapses**
  (0.90/0.87 → 0.87/0.84 at 0.85, → 0.84/0.84 at 0.70). cov50 is insensitive to width
  because the *error* distribution is bimodal — tiny inside the plateau (MAE 0.093) and
  large across the regime turn (0.193 overall) — so shrinking the band leaves the small
  errors inside and the large ones outside either way.
* **Cumulative cov90 is the binding constraint**, and it is already at or below target. Any
  trim large enough to move cov50 breaks it.
* **REGIME_DF buys nothing** (above), so the "move width out of the core and into the tails"
  fix that the cov50/cov90 gap suggests is not actually available in this structure.

So the four changes are deliberately small, and **two of them are not width judgments at
all but measurements** (`K_DAY_CASES`, `K_DAY_DEATHS`), one retires an expired reason
(`WIN_SHOCK_SD`), and one repairs the single under-target reading (`RHO_SLOPE_SD`). Scored
together against round 2026-11-24's set, like for like (`numbers_confirm_2026-12-01.json`
C0), **they are a wash on every all-origin statistic** — cases bias −0.0012 vs −0.0011, MAE
0.1933 vs 0.1936; deaths bias +0.0252 vs +0.0247, MAE 0.2466 vs 0.2465 — which is the point:
they bring the parameters back onto the data without moving the forecast.

**What was deliberately *not* done.** Calibrating to the plateau-only origins (cov50 0.87,
cov90 1.00, MAE 0.093) would mean roughly halving the widths. That is refused for the third
round running. The only published forward-looking assessment of this outbreak (CDC CFA,
re-fetched at this cutoff and **still dated 2026-11-02**) rates a sustained, still-rising
outbreak the most likely course through January 2027 and warns explicitly that **reported
stabilisation "is not evidence of a true decline"**. A nine-week plateau in the reported
series is not a licence to price out a regime break. The tails, the fat-tailed growth draw,
the fat-tailed ratio noise and the bulk-reclassification hazard all stay where they were.

### 4.5 Dependence between horizons

The four increments are **not** independent. Three mechanisms tie them together on each
path: the shared level/regime pair (quadrature 0.115, a single multiplicative constant for
all four windows and both metrics), the drawn growth rate (which compounds, so a high draw
lifts later windows more), and the daily random walk (which carries level from one window
into the next). The per-window reporting shock and the counting noise are the only
independent pieces.

Realised Spearman correlations between the simulated `new`-case windows
(`numbers_trace_2026-12-01.json` §2):

```
        +1     +2     +3     +4
 +1   1.00   0.41   0.43   0.43
 +2   0.41   1.00   0.63   0.66
 +3   0.43   0.63   1.00   0.75
 +4   0.43   0.66   0.75   1.00
```

`+1` is the least correlated with the rest — a one-week window carries proportionally more
independent reporting shock and counting noise, and it alone absorbs the missed-report
depression. Within each window, cases and deaths correlate at **0.80 / 0.84 / 0.87 / 0.88**,
rising with horizon as the shared components dominate.

**This is why cumulative quantiles are not sums of `new` quantiles.** Cumulative is
accumulated on each path and then quantiled, so only at `+1` does `cumulative = anchor +
new` hold at every quantile (enforced exactly in the generator and asserted 19 times per
metric by the validator). At +4 the median cumulative is **14 259** while anchor + the four
`new` medians is 12 366 + 466 + 467 + 465 + 463 = **14 227** — a 32-case gap that is exactly
the right-skew of the summed distribution, and that no amount of quantile addition could
produce. For deaths the same gap is 7 078 against 6 082 + 243 + 245 + 244 + 243 = 7 057,
i.e. 21.

---

## 5. Intervention effects within the window

The question is not whether the response matters but whether anything in the evidence should
bend **reported confirmed counts** between 2026-11-30 and 2026-12-27.

* **Pharmaceutical.** The CDC CFA assessment, **re-fetched at this cutoff and unchanged
  since 2026-11-02**, records at the indicator level that **no vaccine or therapeutic has
  been approved against this virus** and that **no population-level vaccination is
  reported**; an Ervebo supply is allocated mainly to frontline workers and a trial, and its
  effect against this virus is stated to be unclear. The only published count of people
  vaccinated remains **2 007 health and frontline workers as of 2026-09-06**, in a
  frontline-worker campaign centred on Kisangani (Tshopo, Bas-Uélé, Haut-Uélé) — provinces
  holding **685 of 12 021 cases (5.7 %)** at the 2026-11-24 ECDC cut. **In a 5.7 %-of-burden
  geography at that scale, no detectable effect on national reported counts is expected
  inside a four-week window**, and none is built in.
* **Non-pharmaceutical.** Contact follow-up rose from 81.6 % to **85.1 %** between the
  11-16 and 11-24 cuts — the top of the band it has oscillated in all autumn (86.0 / 69.8 /
  83.1 / 81.6 / 85.1), not a step change. Health zones moved **68 → 69 of 178**, one zone.
  Africa CDC (2026-11-15) reports **over 80 % of new cases arising outside contact lists**
  and the response "still not under control", with under half of the pledged US$2.9bn
  disbursed. ECDC continues to describe gaps in epidemiological information and limited
  contact follow-up. **Nothing here is a step change in either direction.** It is noted that
  a rising follow-up percentage is, if anything, a mild *upside* risk to reported counts
  (better case-finding finds more cases); it is left in the bands, not in the median.
* **Composition, not control.** The genuinely new signal remains geographic: **Nord-Kivu
  overtook Ituri in new cases for the first time** over the 11-17 → 11-24 interval (49.5 %
  against 44.3 % of the national increment). That is a *redistribution* of transmission;
  the national weekly total rose 454 → 480 while it happened. Its forecast consequence would
  be on the **ratio**, not the level — and §3.3 records that **the national series did not
  follow the mix arithmetic**, which is why it is used only to keep the ratio drift
  non-negative, never to size it.
* **Therefore no turning point is imposed.** The mild decline the model carries
  (×0.99327/week, damped) is read **out of the case series itself** (§3.2), not assumed from
  the response — and it is *smaller* than last round's precisely because the series said so.
  Equally, no saturating curve is fitted: the published rolling-origin evaluation of this
  outbreak found the Gompertz the worst-calibrated candidate at every horizon, and the
  deceleration here is applied to the **rate**, symmetrically, so a drawn rebound damps too.
* **The upside is priced, not excluded.** The shipped distribution puts **33.9 %**
  probability on the +4 week exceeding 550 confirmed cases and **26.4 %** on all four windows
  running above the anchor week's rate (`numbers_trace_2026-12-01.json` §4) — the band within
  which the CDC CFA Scenario C reading lives. It also puts **24.5 %** on the +4 week falling
  below 350.

---

## 6. Calibration, the baselines, and the prior rounds scored

### 6.1 Rolling-origin backtest at the shipped parameters

22 weekly origins, 2026-06-30 → 2026-11-24, `REPORT_LAG = 2` so every origin reproduces this
round's frame (anchor weekday Sat/Sun, `+1` bridge 7–8 days, then 7-day Sunday-to-Sunday
windows). Each origin re-derives its own anchor and horizons by the shipped rules and is
scored against whatever the series has since reported; **a window is scored only when both
endpoints are reported dates for that metric**, so no interpolation enters any score
(`numbers_confirm_2026-12-01.json` C3).

| series | n (origins) | bias log(obs/median) | MAE | RMSE | cov50 (target 0.50) | cov90 (target 0.90) |
|---|---|---|---|---|---|---|
| cases `new` | 82 (22) | **−0.0012** | 0.1933 | 0.2725 | 0.65 | 0.94 |
| deaths `new` | 82 (22) | **+0.0252** | 0.2466 | 0.3508 | 0.60 | 0.94 |
| cases `cumulative` | 82 (22) | +0.0069 | 0.0456 | 0.0776 | 0.60 | 0.90 |
| deaths `cumulative` | 82 (22) | +0.0233 | 0.0715 | 0.1275 | 0.56 | **0.87** |

**Coverage standard errors are computed on the 22 origins, not the 82 windows** (§4.4):
**0.107** on cov50, **0.064** on cov90. On that yardstick every coverage reading above is
within 1.4 SE of its target. **These scores are not comparable with round 2026-11-24's**,
which ran at `REPORT_LAG = 4` (§2).

By horizon, case `new`: cov50 0.68 / 0.67 / 0.60 / 0.63, cov90 0.91 / 0.95 / 0.95 / 0.95.
PIT deciles for case `new`: `[4, 6, 11, 11, 12, 15, 9, 2, 8, 4]` — thin in both extreme
deciles, i.e. still slightly over-dispersed, which is the direction to err. Deaths `new`
PIT: `[3, 6, 15, 9, 8, 17, 4, 6, 7, 7]`.

**Before/after, in the same frame** (confirm C0): round 2026-11-24's parameter set scores
cases bias −0.0011 / MAE 0.1936 and deaths bias +0.0247 / MAE 0.2465. The shipped set is
**a wash on every all-origin statistic** (§4.4) — by design.

**Plateau-only origins** (9 origins, 30 windows, 2026-09-29 →): cases bias +0.0244 / MAE
0.0929 / cov50 0.87 / cov90 1.00; deaths bias +0.0578 / MAE 0.1090 / cov50 0.87 / cov90
1.00. **Note the sign.** Last round the plateau case bias was **−0.0296** (the model running
~3 % high); with a further week of data it is **+0.0244** (running ~2.4 % *low*). The
plateau reading flipped sign on one week of data, which is the best possible argument
against tuning to it.

### 6.2 The baselines this forecast has to beat

Three series-only baselines, all scaled to each window's own length (all four are 7 days
this round), all scored on **identical points** to the model
(`numbers_confirm_2026-12-01.json` C3b):

* **B1** — the last 7 days' total held constant at every horizon.
* **B2** — the two-week growth ratio continued.
* **B3** — the 8-week log-linear trend in weekly totals continued.

Live at this anchor (`numbers_params_2026-12-01.json`):

| | +1 | +2 | +3 | +4 | cum +4 cases / deaths |
|---|---|---|---|---|---|
| **B1** cases / deaths | 480 / 250 | 480 / 250 | 480 / 250 | 480 / 250 | 14 286 / 7 082 |
| **B2** cases / deaths | 507 / 262 | 537 / 274 | 567 / 286 | 600 / 299 | 14 577 / 7 203 |
| **B3** cases / deaths | 457 / 245 | 454 / 246 | 451 / 247 | 448 / 248 | 14 176 / 7 068 |
| **SHIPPED median** | **466 / 243** | **467 / 245** | **465 / 244** | **463 / 243** | **14 259 / 7 078** |

Scored over the backtest origins:

| | bias | MAE | RMSE | | bias | MAE | RMSE |
|---|---|---|---|---|---|---|---|
| **SHIPPED** cases | **−0.0012** | 0.1933 | **0.2725** | **SHIPPED** deaths | **+0.0252** | 0.2466 | 0.3508 |
| B1 cases | +0.0465 | **0.1875** | 0.2858 | B1 deaths | +0.0645 | **0.2341** | **0.3496** |
| B2 cases | −0.0515 | 0.4293 | 0.6418 | B2 deaths | −0.0737 | 0.5027 | 0.7332 |
| B3 cases | −0.1115 | 0.2469 | 0.3344 | B3 deaths | −0.3031 | 0.4350 | 0.5760 |

**Read honestly:** B2 and B3 are beaten decisively on every statistic — B2 because
continuing a two-week growth ratio amplifies weekly noise (its live case path runs to
600/week by +4 purely because 480 > 454 last week), B3 because an 8-week log-linear trend
through a plateau extrapolates a slope that is not there. **B1 is a genuinely strong point
predictor.** The model beats it clearly on **centring** (cases −0.0012 against +0.0465;
deaths +0.0252 against +0.0645) and on **case RMSE** (0.2725 against 0.2858, a 4.7 %
improvement), and ties it on death RMSE (0.3508 against 0.3496). **B1 keeps a 3 % edge on
case MAE and 5 % on death MAE** — reproducing the published finding for this outbreak that
the naive seven-day-mean baseline has the best point accuracy at short horizons, which is
why the model's level is recency-weighted in the first place.

What the model adds, and what B1 cannot supply at all, is **the calibrated joint predictive
distribution**: 19 quantiles per row, coherent across the two metrics and the four horizons,
and a cumulative built on the path rather than by adding quantiles. On the point forecast it
effectively **tracks** B1 — the shipped medians are 2.9 % below B1 at +1 and 3.5 % below at
+4 on cases, the whole difference being the gap between the level blend (469.2/week) and the
anchor week (480/week) plus the ×0.99327/week drift.

### 6.3 The prior rounds of this task, scored

All 18 prior in-repo rounds, scored against what the series has since reported
(`numbers_priorcheck_2026-12-01.json`). **132 fully-closed windows** (66 `new` + 66
cumulative per metric pair).

| `new` windows | n | bias log(obs/median) | median ratio | MAE | cov50 | cov90 |
|---|---|---|---|---|---|---|
| cases, all rounds | 66 | +0.0051 | 0.993 | 0.176 | 0.67 | 0.95 |
| deaths, all rounds | 66 | +0.0289 | 1.010 | 0.179 | 0.65 | 0.95 |
| cases, last 5 rounds | 14 | −0.0356 | 0.968 | 0.065 | 1.00 | 1.00 |
| deaths, last 5 rounds | 14 | −0.0201 | 0.977 | 0.071 | 1.00 | 1.00 |
| cases, +1 only | 18 | +0.0034 | 1.017 | 0.142 | 0.61 | 1.00 |
| deaths, +1 only | 18 | +0.0194 | 1.037 | 0.155 | 0.56 | 0.94 |

**Windows that closed since the 2026-11-24 round was issued** — all four end 2026-11-29,
which was beyond the series when that round was written:

| round | metric | h | window | obs | median | ratio | pctile | in50 |
|---|---|---|---|---|---|---|---|---|
| 2026-11-03 | cases | +4 | 11-22 → 11-29 | 480 | 501 | 0.958 | 46 | yes |
| 2026-11-03 | deaths | +4 | 11-22 → 11-29 | 250 | 255 | 0.980 | 48 | yes |
| 2026-11-10 | cases | +3 | 11-22 → 11-29 | 480 | 452 | **1.062** | 56 | yes |
| 2026-11-10 | deaths | +3 | 11-22 → 11-29 | 250 | 219 | **1.142** | 62 | yes |
| 2026-11-17 | cases | +2 | 11-22 → 11-29 | 480 | 449 | **1.069** | 59 | yes |
| 2026-11-17 | deaths | +2 | 11-22 → 11-29 | 250 | 232 | **1.078** | 59 | yes |
| **2026-11-24** | **cases** | **+1** | **11-20 → 11-29 (9 d)** | **604** | **563** | **1.073** | **62** | **yes** |
| **2026-11-24** | **deaths** | **+1** | **11-20 → 11-29 (9 d)** | **307** | **301** | **1.020** | **53** | **yes** |

**Every one landed inside its 50 % band, and the previous round's `+1` — the headline
number — landed at the 62nd percentile on cases and the 53rd on deaths.** Three readings
matter:

1. **The sign of the recent error has flipped.** The rounds of 2026-10-20 → 2026-11-03 ran
   *high* on cases (ratios 0.88–0.96), which is what pushed the "last 5 rounds" case bias to
   −0.0356 and drove `GROWTH_PERSISTENCE_WEIGHT` down to 0.50 last round. The three most
   recent closures run *low* (1.062, 1.069, 1.073). **The series dipped to 442 and has come
   back to 480, and the model followed it down and is now following it back up.**
2. **The 2026-11-24 round's `+1` under-predicted cases by 7.3 % and deaths by 2.0 %.** The
   case miss is almost entirely the level: that round's L₀ was 441.2 cases/week against a
   realised 9-day window implying 469.8/week. Its rho of 0.5336 was *above* the realised
   0.5083 for that window, which is why the death miss was smaller than the case miss —
   two errors of opposite sign partly cancelling in the ratio, exactly the structure §4.2(b)
   describes.
3. **The deaths-high pattern of previous rounds has reversed too.** The all-round death bias
   is still +0.0289, but over the last five rounds it is **−0.0201**, and the 2026-11-10
   round's +3 closed at 1.142. The ratio ladder flattening (§3.3) is the same fact seen from
   the other side.

**What this changed.**

* **Case side: no parameter change at all.** The level and the growth rate re-aimed
  themselves — L₀ 441.2 → 469.2 cases/week and the weekly drift ×0.98869 → ×0.99327 — purely
  because the anchor week came in at 480 and the QP fits flattened. The
  `GROWTH_PERSISTENCE_WEIGHT` zero-crossing was re-measured in the new frame and is still at
  0.50. **The right response to "the model under-predicted because the series rose" is to
  let the estimator see the rise, not to add a correction on top of it** — and the backtest
  bias of −0.0012 says the estimator is centred.
* **Death side: no level or drift change either.** rho fell 0.5336 → 0.5235 from the data.
  `RHO_BETA` is held at +0.004 because its evidence now straddles zero (§4.2b) rather than
  pointing one way.
* **Widths: four small changes, two of them pure measurements** (§4.3, §4.4), and a
  reframing of the coverage evidence on origin-level standard errors that says **no large
  trim is warranted** — against which the "last 5 rounds cov50 = 1.00" line above would, at
  face value, have argued for halving the bands.

### 6.4 Where the medians sit against the previous round

On the three horizon dates the two rounds share (`numbers_trace_2026-12-01.json` §5):

| metric | type | date | 2026-11-24 median | this round | ratio |
|---|---|---|---|---|---|
| cases | cumulative | 2026-12-06 | 12 772 | 12 832 | 1.005 |
| cases | cumulative | 2026-12-13 | 13 217 | 13 308 | 1.007 |
| cases | cumulative | 2026-12-20 | 13 659 | 13 785 | 1.009 |
| deaths | cumulative | 2026-12-06 | 6 316 | 6 325 | 1.001 |
| deaths | cumulative | 2026-12-13 | 6 557 | 6 576 | 1.003 |
| deaths | cumulative | 2026-12-20 | 6 795 | 6 828 | 1.005 |

**The cumulative path has moved up by about half a percent on cases and a tenth on deaths**,
widening with horizon as the flatter growth rate compounds. That is the right size of move
for a week in which the anchor landed 7 % above the previous median but the nine-week
plateau mean barely changed (472.2 against 474.3). The `new` columns look much more
different (436 → 466 at 2026-12-06, ×1.069) because that date is now a +1 seven-day window
rather than a +2, and because the level rose.

---

## 7. Tracing every CSV value

### 7.1 From the series to the median

```
series (2026-11-29)                       anchor  cases 12 366   deaths 6 082
  trailing case rates   7/14/21 d         68.57143 / 66.71429 / 65.52381 per day
  7 QP growth fits, weighted              r_fit = −0.0019297/day
  × (1 − 0.50) persistence shrink         r0    = −0.00096485/day  (×0.99327/week)
  re-centred, weighted {.50,.30,.20}      L0    = 67.02236 cases/day = 469.16/week
  death/case over {.35,.30,.20,.15}       rho_short = 35.03333 / 66.94405 = 0.523323
  shrunk 5 % to the 42-day ratio          rho   = 0.523454  (drifting +0.4 %/week)
  ───────────────────────────────────────────────────────────────────────────────
  deterministic new cases   +1..+4        467.43   464.75   462.48   460.56
  × rho → deterministic new deaths        244.68   243.27   242.09   241.08
  200 000 simulated paths → medians       466/467/465/463   243/245/244/243
  accumulated ON EACH PATH → cum medians  12 832/13 308/13 785/14 259
                                           6 325/6 576/6 828/7 078
```

### 7.2 How to re-derive any single cell

Run `python3.13 reasoning/code/numbers_forecast_2026-12-01.py`. It imports
`numbers_model_2026-12-01.py`, re-reads only the in-repo series, re-derives the frame, draws
200 000 paths at seed 20261201, and writes the identical file. Post-processing, in order:
(1) round to non-negative integers; (2) enforce ascending order within each row; (3)
re-assert `cumulative = anchor + new` at `+1` at **every** quantile; (4) enforce cumulative
non-decreasing across horizons at each quantile and ≥ anchor. Each step is re-checked
independently by `numbers_validate_2026-12-01.py` (1 134 assertions, 0 failures).

For one cell by hand: `cases,new,+2,lo50 = 387` is the 25th percentile of the simulated
`new_c[:, 1]` column, whose median is 467 and whose deterministic centre is
L₀ × 7 × exp(mean drift over days 8–14) = 67.02236 × 7 × 0.990601 = 464.75. And
`cases,cumulative,+1,median = 12 832` = anchor 12 366 + 466, exactly, as it must be at `+1`.

### 7.3 Implied band widths

| | +1 | +2 | +3 | +4 |
|---|---|---|---|---|
| cases `new` implied log-sd | 0.222 | 0.293 | 0.372 | 0.444 |
| deaths `new` implied log-sd | 0.272 | 0.341 | 0.424 | 0.500 |
| cases `cumulative` implied log-sd | 0.008 | 0.016 | 0.026 | 0.038 |
| deaths `cumulative` implied log-sd | 0.011 | 0.020 | 0.031 | 0.045 |

The `new` bands widen with horizon because the growth draw compounds and the regime step and
level draw stay in; the 90 % interval for `new` cases runs **0.70×–1.45×** the median at +1
and **0.49×–2.09×** at +4. Deaths are wider than cases at every horizon by the ratio noise
(`RHO_EPS_SD` 0.070, t(4)) and the ratio-drift spread (`RHO_SLOPE_SD` 0.042/week, raised this
round), which is why death bands widen faster. The **cumulative** bands are far narrower in
relative terms because 12 366 of the +4 total is already banked: at +4 only **13 %** of the
cumulative case count is forecast.

**`+1` is narrower this round than last, in two senses and for one reason.** Last round's
`+1` implied log-sd was 0.232 on a nine-day window; this round's is 0.222 on a seven-day one.
A nine-day bridge carries a full extra weekend of reporting, 29 % more counting-noise days,
and one more day of bulk-reclassification hazard (3.5 % against **2.8 %**). Removing the
bridge removes all three, and `WIN_SHOCK_SD` 0.132 → 0.122 removes the width that was being
held specifically for it (§4.3).

### 7.4 Where the named scenarios fall in the shipped distribution

Every weekly factor below is **computed from the live series** by
`numbers_trace_2026-12-01.py` (the QP fits and the weekly log-OLS), not typed in:

| case scenario | weekly × | `new` cases +1…+4 | percentile of each | cum +4 (pctile) |
|---|---|---|---|---|
| +10 %/week re-acceleration | 1.1000 | 498, 548, 603, 663 | 63, 72, 77, 80 | 14 679 (77) |
| 21-day QP fit | 1.0038 | 455, 456, 458, 460 | 45, 47, 48, 49 | 14 195 (45) |
| **flat persistence (B1)** | 1.0000 | 453, 453, 453, 453 | 45, 46, 47, 48 | 14 178 (43) |
| 28-day QP fit | 0.9994 | 453, 452, 452, 452 | 45, 46, 47, 48 | 14 175 (43) |
| 12-week weekly regression | 0.9946 | 451, 448, 446, 443 | 44, 44, 45, 46 | 14 154 (41) |
| 8-week weekly regression | 0.9936 | 450, 447, 444, 442 | 44, 44, 45, 45 | 14 149 (41) |
| **anchor week at the shipped growth rate** | **0.9933** | 450, 447, 444, 441 | 43, 44, 44, 45 | 14 148 (41) |
| 84-day QP fit | 0.9932 | 450, 447, 444, 441 | 43, 44, 44, 45 | 14 147 (41) |
| 56-day QP fit | 0.9924 | 450, 446, 443, 439 | 43, 44, 44, 45 | 14 144 (40) |
| 35-day QP fit | 0.9922 | 449, 446, 442, 439 | 43, 43, 44, 45 | 14 143 (40) |
| 42-day QP fit | 0.9831 | 445, 438, 430, 423 | 42, 41, 41, 41 | 14 103 (37) |
| 14-day QP fit | 0.9483 | 430, 407, 386, 366 | 35, 31, 30, 28 | 13 956 (25) |
| renewed −15 %/week decline | 0.8500 | 385, 327, 278, 236 | 19, 11, 8, 6 | 13 593 (5) |
| **SHIPPED MEDIAN** (level blend, not the anchor week) | — | **466, 467, 465, 463** | 50, 50, 50, 50 | **14 259 (50)** |

The shipped median sits **above** flat persistence at every horizon, which is new: its level
blend (469.2/week) is below the anchor week (480/week), but the simulated medians run above
the deterministic path by the right-skew of the multiplicative shocks, and the drift is now
only −0.67 %/week. Every growth reading in the record from the 14-day QP fit to +10 %/week
re-acceleration lands between the **25th and 77th percentile** of the shipped cumulative +4
distribution — a narrower spread of scenario placements than last round's 29–84, because the
growth fits themselves have converged.

---

## 8. Key assumptions, and where the data were too thin

1. **The reported series is the target.** Everything here forecasts what the national sitrep
   ledger will print, not what is happening. ECDC says the outbreak "is likely larger than
   currently reported"; CDC CFA says reported stabilisation "is not evidence of a true
   decline". **Neither enters**, by design.
2. **No turning point is imposed, and none is excluded.** The ×0.99327/week drift is read
   from the case series; it is not a control effect, and it is *smaller* than last round's
   because the fits flattened. The distribution puts 33.9 % on the +4 week above 550 cases
   and 24.5 % below 350.
3. **Deaths are modelled as rho × the case path, with rho drifting.** `DEATH_LAG_DAYS = 0`
   is re-confirmed. This structure means a case-side error propagates to deaths amplified —
   which §6.3 shows is exactly what the 2026-11-24 round's `+1` miss looked like.
4. **The ratio drift (+0.4 %/week) is again the thinnest-supported number in the file, and
   its evidence has weakened.** Last round four routes agreed on the sign; now they straddle
   zero (§4.2b), with only the 10–14-week d/c OLS clearly positive (t +2.06 at 12 weeks) and
   the short-window QP differential mildly negative. It is held rather than moved because
   both backtest readings bracket zero from opposite sides and it is worth ~4 deaths at +4.
   **If one number here is wrong, it is this one** — which is why it is small.
5. **The province mix-shift evidence contradicts the national series, and the series wins.**
   §3.3 shows Nord-Kivu overtaking Ituri in new cases at a much higher d/c, which implies a
   rising national ratio; the national weekly d/c fell over the same window. The mix argument
   is therefore used **only to keep the ratio drift non-negative, never to size it.** This is
   the one place in the file where two sources genuinely disagree, and it is recorded rather
   than reconciled.
6. **Nothing is forecast about where in DRC the cases will be.** The model is national.
7. **Coverage statistics are reported on origin-level standard errors** (§4.4). Treating 82
   windows as 82 independent tests would have made the cov50 readings look 2.8 SE off target
   and justified a large width trim; they are 22 origins, so the same readings are 1.4 SE
   off. **This reframing is the single biggest methodological change this round**, and it is
   the reason the bands are essentially held.
8. **Harmonisation risk is live but unquantifiable.** ECDC records DRC figures as still
   "being reviewed and harmonised, so the figures may change". The bulk-reclassification
   hazard (≈ 2.8 % per weekly window) is a crude stand-in; the record contains exactly one
   such event, so the hazard rate rests on n = 1 and is deliberately conservative rather than
   estimated.
9. **The plateau-origin backtest is not used to calibrate, and this round shows why.** Its
   case bias flipped from −0.0296 to +0.0244 on one week of data (§6.1). Nine origins is not
   enough to tune on.
10. **Nothing was too thin to forecast at all.** The weakest areas — the ratio drift and the
    contradicted mix-shift corroboration — are flagged above and sized so that being wrong
    about them moves the CSV by a few deaths per week, well inside the published bands.

---

## 9. Self-check

* Ordering holds in all 32 quantile rows (`lo90 ≤ … ≤ median ≤ … ≤ hi90`); all values are
  non-negative integers. ✔
* `new` covers **7 days at every horizon** this round — `days_from_anchor` = 7 / 14 / 21 / 28,
  the `+1` interval being 2026-11-30 → 2026-12-06 inclusive, a plain week rather than the
  9-day bridge of round 2026-11-24. ✔
* Cumulative quantiles ≥ anchor (12 366 / 6 082) and non-decreasing across horizons; `+1`
  cumulative = anchor + `+1` new at **every** quantile (12 366 + 325 = 12 691 … 12 366 + 674
  = 13 040; 6 082 + 155 = 6 237 … 6 082 + 379 = 6 461). ✔
* 16 rows; header matches the specification exactly, character for character. ✔
* Every CSV value is a quantile of the simulated joint predictive distribution produced by
  `numbers_model_2026-12-01.py`; nothing is hand-entered; §7.1–7.2 trace the path from the
  series to any cell. ✔
* Every current-outbreak figure traces to `data/processed/DRC_numerical_data_daily.csv`;
  every web input is cited with URL and date in §1.2, and none of them supplied a count. ✔
* `numbers_validate_2026-12-01.py`: **1 134 checks, 0 failures.** ✔
