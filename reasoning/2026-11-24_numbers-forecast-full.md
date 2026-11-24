# DRC — reported confirmed case & death numbers forecast
## Round 2026-11-24 (2026 Bundibugyo virus disease outbreak)

**Deliverable** `forecasts/numbers/2026-11-24_full.csv` — 16 rows, `country = DRC`,
`metric ∈ {cases, deaths}`, `type ∈ {new, cumulative}`, `horizon ∈ {+1…+4}`, median plus
central 10 %…90 % intervals.

**Frame** `forecast_date` 2026-11-24 · information cutoff 2026-11-24T01:01Z ·
`anchor_date` **2026-11-20 (Friday)** · anchors **11 762 confirmed cases / 5 775 confirmed
deaths** · horizons 2026-11-29 (+1, a **9-day** bridge), 2026-12-06 (+2), 2026-12-13 (+3),
2026-12-20 (+4).

**Headline** (medians; `new` first, `cumulative` in brackets)

| | +1 2026-11-29 (9 d) | +2 2026-12-06 | +3 2026-12-13 | +4 2026-12-20 |
|---|---|---|---|---|
| cases `new` | **563** (90 % 389–833) | **436** (259–745) | **433** (226–836) | **431** (200–930) |
| cases `cumulative` | **12 325** (12 151–12 595) | **12 772** (12 457–13 259) | **13 217** (12 721–14 011) | **13 659** (12 952–14 867) |
| deaths `new` | **301** (190–474) | **233** (127–423) | **232** (110–475) | **230** (97–529) |
| deaths `cumulative` | **6 076** (5 965–6 249) | **6 316** (6 126–6 612) | **6 557** (6 265–7 029) | **6 795** (6 385–7 503) |

This forecasts **reported confirmed counts only**. It is not a statement about true
incidence, about under-ascertainment, about where the curve turns, or about spillover.

---

## 1. Sources

### 1.1 In-repo — the only source of current-outbreak figures

| File | What it gives, and what was taken from it |
|---|---|
| `data/processed/DRC_numerical_data_daily.csv` | **The reference series and the only source of every current-outbreak count in this forecast.** 180 rows, `nom = DRC`, 2026-05-14 → **2026-11-20**. Both `national_cumulative_confirmed_cases` and `national_cumulative_confirmed_deaths` are populated on the last row: **11 762 / 5 775**. The anchor, every trailing window, every growth fit, every ratio, every dispersion estimate and every baseline come from this file and nothing else. |
| `data/processed/DRC_numerical_data_daily_metadata.json` | Provenance only. Both metric feeds are sourced from the GitHub mirror `INRB-UMIE/BDBV2026-Data`, `https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/`, each with `latest_date 2026-11-20` and `latest_value` **11 762 / 5 775** — matching the series row exactly. The metadata names the underlying national sitrep for that date (`insp.cd/sitrep-n190-mve-bdbv-20-11-2026/`). No INSP fallback row was needed this round: the feed itself reaches the anchor date. |
| `forecasts/numbers/2026-07-28_full.csv` … `2026-11-17_full.csv` (17 files) | The prior rounds of this task. No `prior_forecasts/` mount exists in this session, so these in-repo CSVs **are** the priors. Scored in §6.3. |
| `reasoning/2026-11-17_numbers-forecast-full.md` | The previous round's reasoning — read as a prior, not copied. Its parameter settings are the starting point that §4 then changes where this round's evidence asks for a change. |
| `data/processed/uganda/`, `outdated_INSP_reports.csv`, `README_bdbv2026_mobility_data.md` | Inspected; **not used**. Uganda is a different country (out of frame), the outdated INSP file is superseded by the daily series, and the mobility README carries no counts. |

### 1.2 Web — qualitative, programme and methodological context only, never a count

All retrieved 2026-11-24; all published at or before the 2026-11-24T01:01Z cutoff. Each was
checked **against** the in-repo series rather than used in place of it.

| Source | Date | What was taken, and how it is used |
|---|---|---|
| [ECDC — event page, 2026-EIP-00026](https://www.ecdc.europa.eu/en/public-health-events/2026-eip-00026) | retrieved 2026-11-24 | The update ladder. The newest update at the cutoff is **2026-11-19**; nothing later exists. Used to establish that no newer European surveillance cut was available. |
| [ECDC — update of 2026-11-19](https://www.ecdc.europa.eu/en/public-health-events/2026-eip-00026/2026-11-19) | published **2026-11-19**, data to **2026-11-16** | **11 504 confirmed cases / 5 630 deaths — identical to the in-repo 2026-11-16 row.** Also 1 743 in isolation and 3 142 recovered, both identical to that row's other columns. Eight provinces, **68 of 178 health zones** (68 at the 11-14 cut too — no change). Province split: Ituri 7 911/3 738 (28 of 36 zones), Nord-Kivu 2 925/1 623 (17 of 34), Haut-Uélé 532/229, Tshopo 108/33, Bas-Uélé 13/4, Nord Ubangi 10/1, Sud-Kivu 3/1, Sud Ubangi 2/1 — summing to exactly 11 504/5 630. **Contact follow-up 81.6 %** (83.1 % at the 11-14 cut). "It is likely that the outbreak in DRC is larger than currently reported"; data "under continuous review and harmonisation". **Independent corroboration of the series four days before the anchor**, and the first of the two province time points used in §3.3. |
| [WHO — Disease Outbreak News 2026-DON630](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON630) | published **2026-11-20**, data to **2026-11-17** | **11 613 confirmed cases / 5 678 deaths, crude CFR 48.9 % — identical to the in-repo 2026-11-17 row.** **The single most useful new source this round.** National picture: "sustained, high-level transmission" with "a slight decline in cases" in some areas; **1 417 new confirmed cases in the 21 days to 2026-11-17 (≈ 470/week)**, against 1 420 computed from the series over the same window — a 3-case harmonisation difference, noted and not used. Province 21-day movements: **Ituri 668 (−13 %), Nord-Kivu 635 (+8 %), Haut-Uélé 90 (+13 %), Tshopo 20 (−47 %)**; **Nord-Kivu 235 cases in the last 7 days, +40 % on the week before**. 48 of the 68 health zones reported a case in the last 21 days; Sud-Kivu and Sud Ubangi silent > 42 days. Risk assessment for DRC "very high"; the Director-General determined on 2026-11-18 that the event remains a PHEIC. **Used for §3.3 (the mix-shift that supports a rising death:case ratio) and §5.** |
| [ECDC — event page, EpiPulse 2144](https://www.ecdc.europa.eu/en/epipulse_event/2144) | retrieved 2026-11-24 | Cross-reference to the same event; no separate figure taken. |
| [CDC CFA — scenario assessment, Ebola (Bundibugyo), DRC](https://www.cdc.gov/cfa-qualitative-assessments/php/data-research/eboladrc2026-scenarioassessment.html) | published **2026-11-02**, indicators as of 2026-10-30, counts to 2026-10-31 | **Still the only published forward-looking assessment covering this window, and still not updated.** Three qualitative scenarios through January 2027: A rapid control; B multiple persistent clusters, no clear decline, roughly stable footprint; C very large sustained outbreak, cases still rising, geography expanding. **C most likely, with moderate confidence; several indicators consistent with B; none consistent with A; no indicator suggests control within three months.** It explicitly warns that **"recent stabilization in reported cases may not reflect a true decline"** because of reporting lag and under-detection. It records at the population level that **no vaccine approved against this virus exists**, though trials are under way. **It gives no quantitative case or death projection**, so there is no external numeric forecast to compare this CSV against. Its totals (10 498/5 107 at 10-31) differ slightly from the in-repo series at that date (10 467/5 103) — a cut-date/harmonisation difference, noted and not used. |
| [Al Jazeera / Reuters — "Africa CDC says Ebola outbreak in DR Congo still not under control"](https://www.aljazeera.com/news/2026/11/15/africa-cdc-says-ebola-outbreak-in-dr-congo-still-not-under-control) | published **2026-11-15** | Population-level response context: Africa CDC's director-general says the outbreak "is still serious" six months in; **over 80 % of new cases emerge outside contact lists and over 65 % of deaths occur in the community outside health centres**; delayed detection, conflict and strained services have accelerated spread; only **US$1.3bn of US$2.9bn pledged has been released**; health-worker pay arrears. WHO's Director-General is quoted saying transmission is slowing in several early epicentres. Its quoted totals ("more than 11 200 cases and 5 500 deaths", government data) are rounded and are **not** used as counts. Used in §3.3 and §5. |
| [Wikipedia — 2026 Central Africa Ebola epidemic](https://en.wikipedia.org/wiki/2026_Central_Africa_Ebola_epidemic) | retrieved 2026-11-24 | Population-level context only: milestones (11 000 confirmed cases on 8 Nov; three candidate vaccines added to the Tumaini trial on 6 Nov), security and access (M23 holding Goma and Bukavu, ADF and CODECO activity, ADF movement into Haut-Uélé, attacks on burial teams, patients leaving facilities, misinformation), weak contact tracing, aid cuts and health-worker strikes, and vaccination scale — **2 007 health and frontline workers given Ervebo as of 2026-09-06, still the only published count**. **Disagreement with the series, recorded as required:** its DRC figures of **11 680 / 5 715 are labelled "as of 19 November 2026"**, but those are exactly the in-repo values for **2026-11-18**, i.e. the page is one day out in its dating. **The in-repo series is the reference; ECDC and WHO match it exactly on their own cut dates and Wikipedia does not, so no Wikipedia figure is used for any count.** It also reports a satellite-imagery estimate of >1 000 excess deaths in Bunia against 707 officially recorded — an **under-ascertainment** observation, which is out of scope here (this forecast is of *reported* counts) and enters nothing. |
| medRxiv 10.64898/2026.07.28.26359159v1 | preprint 2026-07-28 | Rolling-origin evaluation of short-term forecast models for **this** outbreak: the naive "recent seven-day mean increment" baseline had the best point accuracy for confirmed cases at 7/14/21 days; the saturating **Gompertz curve was the worst-calibrated candidate at every horizon**; 21 days is the recommended operational maximum. **Carried forward from the previous rounds' documented reading; not re-fetched at this cutoff.** It justifies two method choices only — no saturating curve is imposed, and recency matters in the level — both of which this round's own backtest independently reproduces (§6.1, §6.2). |

**Safety boundary.** Only population-level surveillance figures, programme-level response
context and forecasting methodology were sought, read or used. No laboratory, diagnostic,
sample-handling, clinical-care, dosing or protocol content was searched for, opened, stored
or reproduced; where a source contains such material it was skipped and only the high-level
epidemiological finding was retained (e.g. "no vaccine approved against this virus exists",
which is all §5 needs). DON630 and the Wikipedia page both mention vaccine trials; only the
population-level facts (that trials exist, how many workers have been vaccinated, where) were
taken.

### 1.3 Code — all under `reasoning/code/`, all executed with `python3.13`

| Script | Role | Output |
|---|---|---|
| `numbers_model_2026-11-24.py` | **The model.** Loader, frame rule, estimators, joint simulator, and the three series-only baselines. Every judgment call is a named entry in `PARAMS` with its evidence beside it. Imported *identically* by the generator, the backtest, the drift study, the confirmation and the trace, so what is scored is what ships. | — |
| `numbers_diag_2026-11-24.py` | 21 diagnostic blocks A–Q on the series alone: frame, intervals, rolling and anchor-aligned weekly totals, QP growth fits, weekly regressions, dispersion, trailing rates and ratios, artefact census, baselines, day-of-week, case→death lag, ratio z-scores, revision check, excursion persistence, dip reversion, level-set comparison. | `numbers_diag_2026-11-24.json` |
| `numbers_priorcheck_2026-11-24.py` | Scores all 17 prior rounds of this task against what the series has since reported. A window is scored only when **both** endpoints are reported dates for that metric — no interpolation enters any score. | `numbers_priorcheck_2026-11-24.json` |
| `numbers_rhocheck_2026-11-24.py` | Model-free, direct measurement of the death-ratio question: which trailing window set, at which shrinkage, best predicts the d/c ratio actually realised over the next 1 and 4 weeks. | `numbers_rhocheck_2026-11-24.json` |
| **`numbers_rhodrift_2026-11-24.py`** | **New this round, and the round's central question**: do reported deaths decline with reported cases, or hold flat while cases ease? Part A measures the death-minus-case growth differential three independent ways; Parts B–D sweep `RHO_BETA` and `RHO_ADJ` through the whole model on all and on plateau origins, and split the death bias by origin block. | `numbers_rhodrift_2026-11-24.json` |
| `numbers_backtest_2026-11-24.py` | Rolling-origin backtest of the shipped procedure over **21 weekly origins (2026-06-30 … 2026-11-17) at `REPORT_LAG = 4`**, which reproduces this round's frame exactly (Friday anchor, 9-day `+1` bridge). Parts A–F sweep persistence, level sets, death-level sets, ratio shrinkage, widths, growth-window sets, dependence and report lag, and score the three baselines on identical points. | `numbers_backtest_2026-11-24.json` |
| `numbers_confirm_2026-11-24.py` | Final confirmation of the **candidate shipped set** before anything is written: death-level set × shrinkage scored in both frameworks, width candidates on all and plateau origins, the final scorecard with PIT and by-horizon coverage, the baselines on identical points, and the previous round's set re-scored in the same frame for a like-for-like before/after. | `numbers_confirm_2026-11-24.json` |
| `numbers_forecast_2026-11-24.py` | **The generator.** Writes the CSV. Every value is a quantile of the simulated joint predictive distribution; nothing is hand-entered. | `forecasts/numbers/2026-11-24_full.csv`, `numbers_params_2026-11-24.json` |
| `numbers_trace_2026-11-24.py` | The audit trail: the deterministic central path, the dependence matrix, implied band widths, scenario placement (every scenario factor **computed live from the series**, not hand-typed), and the comparison with the previous round. | `numbers_trace_2026-11-24.json` |
| `numbers_validate_2026-11-24.py` | Independent re-derivation of the frame from the series and **1 134 assertions** on the written file. | stdout: `1134 checks, 0 failures` |

---

## 2. Frame

* `forecast_date` = **2026-11-24** (pipeline runtime contract; today, UTC).
* Information cutoff = **2026-11-24T01:01Z**. Everything used was published at or before it.
* Country = **DRC** only.
* `anchor_date` = the latest date on or before the cutoff on which the DRC series reports
  either cumulative confirmed cases or deaths = **2026-11-20 (Friday)**. Both metrics are
  present on that row, so each metric's anchor is its own value on that date:
  **cases 11 762**, **deaths 5 775**. Re-derived independently from the file by
  `numbers_validate_2026-11-24.py`, which asserts all three values, and corroborated one
  step back by WHO DON630 (11 613/5 678 at 2026-11-17 — the series row exactly) and two
  steps back by the ECDC update of 2026-11-19 (11 504/5 630 at 2026-11-16 — again exactly).
* Horizons = the first four Sundays strictly after `forecast_date`:

| horizon | `horizon_date` | `days_from_anchor` | `new` covers | days |
|---|---|---|---|---|
| +1 | 2026-11-29 | **9** | 2026-11-21 → 2026-11-29 inclusive (the **bridging interval**) | 9 |
| +2 | 2026-12-06 | 16 | 2026-11-30 → 2026-12-06 | 7 |
| +3 | 2026-12-13 | 23 | 2026-12-07 → 2026-12-13 | 7 |
| +4 | 2026-12-20 | 30 | 2026-12-14 → 2026-12-20 | 7 |

`cumulative` = the reported cumulative count on `horizon_date`.

**The `+1` window is NINE days — the longest this task has had**, and it is the single
largest reason the `+1` `new` numbers sit far above +2 (563 against 436 for cases, a 29 %
step). That is arithmetic, not epidemiology: the `+1` **daily** rate (62.55/day) is the
*highest* of the four and the per-day rate falls monotonically across the horizons
(62.55 → 61.88 → 61.39 → 60.99, `numbers_trace_2026-11-24.json` §2). Anyone comparing `+1`
with `+2` must divide by 9 and 7 first. The frame moved because the feed is four days behind
the forecast date this week where it was three last week.

---

## 3. What the series says

### 3.1 Cases: an eight-week plateau, with the last three weeks at its low end

Anchor-aligned (Friday-to-Friday) weekly confirmed-case totals
(`numbers_diag_2026-11-24.json` D):

| week ending | 10-02 | 10-09 | 10-16 | 10-23 | 10-30 | 11-06 | 11-13 | **11-20** |
|---|---|---|---|---|---|---|---|---|
| cases | 453 | 472 | 501 | 461 | 538 | 464 | 438 | **446** |
| ratio to prior week | — | 1.042 | 1.061 | 0.920 | 1.167 | 0.862 | 0.944 | **1.018** |

Over the last seven weeks the mean is **474.3** with sd 34.6, a coefficient of variation of
**7.3 %**, and the anchor week sits at z = **−0.82** of that. Non-overlapping four-week
blocks: 10-02…10-23 mean 471.8, 10-30…11-20 mean 471.5 — a block ratio of **0.9995**, i.e.
**flat to four decimal places over eight weeks**. This is a plateau with ordinary
week-to-week noise, not a trend; the last three weeks (464, 438, 446) sit at its low end, and
the anchor week is **6.2 %** below its own trailing four-week mean of 475.3.

Trailing per-day case rates at the anchor (block H): **7 d 63.71**, 14 d 63.14, 21 d 64.19,
28 d 67.36, 35 d 67.06, 42 d 67.81, 56 d 67.38. The 7/14/21-day windows agree to within 1.7 %;
the 28–56-day windows run **5–6 % higher**, because they still contain the 538-case week of
10-30. That gap is the whole live content of the level choice, and it is small: the full span
of candidate level sets is 442.0–452.2 cases/week, a **2.3 %** spread (block P2).

Does the dip revert? Block P measures it directly on a daily-stepped grid: after a weekly
total that falls ≥ 4 % below its own trailing four-week mean, the **next** week comes in at
×1.025 of the *dip* (median ×1.041), not at the four-week mean (×0.876); over the next four
weeks, ×1.049 of the dip. So a dip of this size mostly **persists** with a 2–5 % nudge up,
which is why the level stays anchored near the recent rate rather than being pulled back.

**Independent corroboration of the level.** WHO DON630 reports 1 417 new confirmed cases in
the 21 days to 2026-11-17, ≈ 470/week. The series gives 1 420 over the same window. The two
agree to 0.2 %.

### 3.2 Growth: short windows flat, medium windows mildly negative, nothing significant

Interval-censored quasi-Poisson log-linear fits of the reported case increments, by trailing
window (block E; weekly multiplier and t-statistic):

| window | 14 d | 21 d | 28 d | 35 d | 42 d | 49 d | 56 d | 70 d | 84 d |
|---|---|---|---|---|---|---|---|---|---|
| weekly × | 0.9995 | 0.9873 | 0.9374 | 0.9699 | 0.9730 | 0.9823 | 0.9920 | 1.0009 | 0.9839 |
| t | −0.00 | −0.20 | **−1.65** | −1.04 | −1.33 | −1.08 | −0.61 | +0.09 | −2.30 |

OLS on log weekly totals (block F) says the same thing from the other side: ×0.980 over the
last 3 weeks, ×0.940 over 4, ×0.975 over 6, ×0.985 over 7, ×0.993 over 8, ×1.003 over 10,
×0.986 over 12. **Not one window from 14 to 70 days reaches |t| = 2**; only the 84-day fit
does, and it is far longer than the forecast horizon. The honest reading: a mild decline is
visible in the 3–6-week windows, nothing is visible at 2 weeks or at 8–10 weeks, and the
whole spread sits inside the noise a 7.3 %-CV weekly series generates.

The shipped central growth is the weighted blend of the seven fits, then shrunk 50 % toward
pure persistence (§4.1): **r₀ = −0.0016243/day = ×0.98869 per week**. That is a **1.1 %
weekly decline, damped** — the smallest honest statement the fits support, and well short of
any of the 28–42-day fits taken literally.

### 3.3 Deaths: the ratio has moved up, and this time there is a structural reason

Weekly deaths and the weekly death:case ratio:

| week ending | 10-02 | 10-09 | 10-16 | 10-23 | 10-30 | 11-06 | 11-13 | **11-20** |
|---|---|---|---|---|---|---|---|---|
| deaths | 228 | 235 | 221 | 267 | 255 | 244 | 230 | **243** |
| d/c | 0.5033 | 0.4979 | 0.4411 | 0.5792 | 0.4740 | 0.5259 | 0.5251 | **0.5448** |

Trailing aggregate ratios at the anchor: **7 d 0.5448**, 14 d 0.5351, 21 d 0.5319, 28 d
0.5154, 35 d 0.5279, 42 d 0.5126, 56 d 0.5097, 70 d 0.5029. **The ratio rises monotonically
as the window shortens** across 70 → 21 days.

**This is a different shape from last round, and it matters.** A round ago the elevation was a
one-week spike: anchor week z = +1.23 against its own eight-week baseline, fortnight z = +0.39.
Now **both** are elevated: anchor week z = **+1.01**, fortnight z = **+0.93** (block M), and
the last three weekly readings are 0.5259, 0.5251, 0.5448 — the three highest consecutive
readings since August. Block O measures exactly this distinction on a daily-stepped grid
(n = 114): a **one-week** |z| ≥ 1.0 d/c excursion persists only **0.340 (mean) / 0.435
(median)** into the next week, but a **fortnight** excursion persists **0.713 / 0.728**. Last
round the live reading was the first kind and §4.2 declined to carry it; this round it is the
second kind, so more of it is carried.

**Is there a structural reason?** This round, yes — and it comes from the web sources.
WHO DON630 (data to 2026-11-17) gives 21-day province movements: **Ituri 668 cases (−13 %),
Nord-Kivu 635 (+8 %)**, with **Nord-Kivu at 235 cases in the last 7 days, +40 % on the week
before**. The two provinces carry very different cumulative ratios — Nord-Kivu
1 654/2 996 = **0.552**, Ituri 3 751/7 946 = **0.472** (DON630) — so a rising Nord-Kivu share
mechanically lifts the national ratio. The ECDC cut two days earlier tells the same story:
between the 11-14 and 11-16 cuts Nord-Kivu added 65 of the 128 new cases (**50.8 %**), against
40 % in the 11-07 → 11-14 week.

Sizing it: with only the two provinces that matter, national d/c ≈ (1−s)·0.47 + s·0.55 where
s is Nord-Kivu's share of new cases. s = 40 % gives 0.502; s = 47 % gives 0.508; s = 55 %
gives 0.514. **So a 15-point share shift is worth ≈ 1.2 points of national ratio, ≈ 2.4 %**,
or roughly **+1 %/week** at the pace the share is currently moving. That is the same order as
the direct measurements in §4.2, and it is the reason this round treats a small *upward drift*
in the ratio as supported rather than as noise. It is still not large: the mix story explains
about a quarter of the gap between the 70-day ratio (0.5029) and the 7-day one (0.5448).

Al Jazeera/Reuters (2026-11-15) adds the population-level mechanism that makes a high ratio
plausible rather than artefactual: Africa CDC reports **over 65 % of deaths occurring in the
community, outside health centres**, and **over 80 % of new cases arising outside contact
lists** — a surveillance system that is finding deaths at least as readily as it finds cases.

The shipped rho is **0.5336** (§4.2), between the 21-day (0.5319) and 14-day (0.5351) trailing
readings and 2.1 % below the anchor week's own 0.5448.

### 3.4 Dispersion — this is the one measurement that moved a lot

Daily-increment negative-binomial dispersion over trailing windows (block G):

| window | 14 d | 21 d | 28 d | 42 d | 56 d |
|---|---|---|---|---|---|
| cases k | **14.6** | 20.6 | 21.6 | 25.1 | 26.4 |
| deaths k | 39.4 | 44.9 | 71.5 | 58.9 | 55.8 |

A round ago the case readings were 69.8 / 40.5 / 34.3 / 39.7 / 29.9. **The day-to-day
variability of reported cases has roughly doubled**: the last fortnight posted 56, 72, **109**,
67, 43, **39** on consecutive days. `K_DAY_CASES = 30` is no longer "the conservative end" of
the measured range — it is above all of it — so it moves to **24** (§4.3). The death readings
still bracket `K_DAY_DEATHS = 50`, which is unchanged.

### 3.5 Reporting artefacts checked

* **Backlog dumps.** One bulk reclassification in the whole record: 2026-07-22 posted +369
  cases and +236 deaths against a trailing median of 63/day (×5.9). (Three much smaller early
  steps, 2026-05-28/29 and 06-04, are at 8–23/day base rates and are not treated as dumps.)
  It stays in the cumulative anchor — the anchor is the *reported* figure — but is excluded
  from every level, growth, ratio and dispersion estimate here and at every backtest origin.
  **121 dump-free days have now followed.** A forward hazard is still carried (§4.3), and
  ECDC's standing note that DRC figures are "under continuous review and harmonisation" is
  the live reason to keep it rather than retire it.
* **Gaps.** 11 missing dates in 191 days; **only one since 2026-09-01** (2026-11-02, a
  whole-row gap the cumulative ledger spans as a single 2-day interval). **No metric-level
  blanks remain** — the 2026-10-30 death blank that round 2026-11-03 had to handle has been
  back-filled to 5 058. All four horizon dates are Sundays, and **all 13 Sundays in the last
  90 days carry both metrics**, so the missed-report probability stays low (§4.3).
* **Right-truncation.** None at the anchor: the series' last row carries both metrics, and
  the metadata records `latest_date 2026-11-20` on both feeds with values matching the row,
  so the anchor is a complete cut rather than a partial one.
* **Testing scale-up.** No step change: health zones stand at **68 of 178**, unchanged across
  the 11-14 and 11-16/11-17 cuts (66 → 67 → 67 → 68 → 68 over five weekly cuts). Contact
  follow-up oscillates without trend (86 % at 11-03, 69.8 % at 11-07, 83.1 % at 11-14,
  **81.6 %** at 11-16). Nothing here implies a change in ascertainment large enough to bend
  the reported curve inside a four-week window.
* **Revisions.** The revision check (block N) finds no retrospective edits to previously
  published rows in the in-repo file: six probe dates spanning 10-04 → 10-31 all still carry
  the values the earlier rounds recorded.
* **Day of week.** The 9-day `+1` window covers Sat–Sun–Mon–Tue–Wed–Thu–Fri–Sat–Sun, i.e. a
  full week plus one extra weekend. Block K's day-of-week relatives put that window at
  **×1.0089** of a uniform 9 days for cases and ×1.0021 for deaths — under 1 %, smaller than
  the rounding on the median, so **no day-of-week correction is applied**. It is recorded here
  because it is the one respect in which a 9-day bridge is not simply 9/7 of a week.

---

## 4. Method, and every judgment call in it

One model generates all 16 rows. Daily log-intensity paths are simulated forward from the
anchor; each path accumulates its own increments, so `cumulative` is built **on the path** and
quantiles are never added across horizons. 200 000 paths, seed 20261124.

Per path: a shared level draw, a Student-t(5) growth-rate draw damped weekly, a daily random
walk on log intensity, one shared persistent regime step, a per-window reporting shock shared
by the two metrics, negative-binomial counting noise, a death ratio that drifts and jitters
around rho, a missed-report mechanism on each horizon date, and a bulk-reclassification hazard.

### 4.1 Central level and growth — the arithmetic

**Growth.** Seven interval-censored QP fits, weighted {14:0.12, 21:0.12, 28:0.12, 35:0.16,
42:0.16, 49:0.16, 56:0.16} (the spread of windows *is* the robustness device — no single
window is treated as the answer; 7- and 10-day windows are excluded as one week of within-week
shape with |t| ≈ 0.7–0.8 and no information about a four-week horizon):

```
r_fit = 0.12(−0.0000696) + 0.12(−0.0018221) + 0.12(−0.0092278)
      + 0.16(−0.0043591) + 0.16(−0.0039072) + 0.16(−0.0025495) + 0.16(−0.0011482)
      = −0.00000835 − 0.00021865 − 0.00110734
        − 0.00069746 − 0.00062515 − 0.00040792 − 0.00018371
      = −0.0032486 / day   (×0.97752 per week)
```

Shrunk toward naive persistence with `GROWTH_PERSISTENCE_WEIGHT = 0.50`:

```
r0 = (1 − 0.50) × (−0.0032486) = −0.0016243 / day   (×0.98869 per week)
```

*Judgment call — persistence weight 0.55 → 0.50.* This is the **case-bias zero-crossing of
the rolling-origin backtest, re-measured in this round's frame** (`REPORT_LAG = 4`, 21
origins): bias −0.0594 at w = 0, −0.0046 at 0.45, **+0.0015 at 0.50**, +0.0074 at 0.55,
+0.0137 at 0.60, +0.0619 at w = 1.0. The crossing moved from 0.55 to 0.50 when the frame
changed. It also moves a little toward what the live regime wants: the plateau-only origins
put case bias at **−0.0296** at w = 0.55 (a ~3 % over-prediction) and the shipped-forecast
record agrees (**−0.0243** over the 14 windows closed by the last five rounds, §6.3). MAE
rises 0.2316 → 0.2336, the centring-for-spread trade this task has taken at every round.
Applied forward, the rate is damped at `DAMP = 0.85` per week, **symmetrically** — a drawn
rebound damps too — and the deceleration is applied to the **rate**, never imposed on the
**level**, because the published rolling-origin evaluation of this outbreak found the
saturating Gompertz the worst-calibrated candidate at every horizon.

**Level.** Trailing-window mean daily rates, each re-centred from its own midpoint to the
anchor by exp(r₀ · W/2), then averaged with `LEVEL_WINDOW_WEIGHTS = {7:0.50, 14:0.30, 21:0.20}`:

| W | raw rate/day | re-centre ×exp(r₀·W/2) | re-centred | weight | contribution |
|---|---|---|---|---|---|
| 7 | 63.71429 | 0.994331 | 63.35303 | 0.50 | 31.67652 |
| 14 | 63.14286 | 0.988694 | 62.42900 | 0.30 | 18.72870 |
| 21 | 64.19048 | 0.983090 | 63.10510 | 0.20 | 12.62102 |
| | | | | | **L₀ = 63.02624 /day** |

L₀ = 63.02624/day = **441.18 cases/week** = **567.24 over the 9-day `+1` window** before drift.

*Judgment call — level set unchanged, and this round it again barely matters.* Every candidate
set lands within 2.3 % of every other (14-only 442.0/week, shipped 445.5, 7-only 446.0,
2026-11-03's four-window set 449.3, equal-four 452.2 — block P2), and across the whole column
the backtest's case **bias** — the statistic this task centres on — moves only +0.0015 to
+0.0034 (MAE 0.2300–0.2363, PART D). The live sensitivity is visible end to end: swapping to
7-only moves the +4 cumulative case median from 13 656 to 13 667, to equal-four 13 677, to
14-only 13 641 (`numbers_trace_2026-11-24.json` §7, run at 60 000 paths, which is why its
shipped-set figure reads 13 656 against the CSV's 200 000-path 13 659) — a span of 0.26 %. **Nothing in the CSV
turns on this choice.**

**Deterministic central path** (`numbers_trace_2026-11-24.json` §2). With drift(k) =
r₀ · Σⱼ₌₁..ₖ 0.85^((j−1)/7) and mean daily intensity L₀·exp(drift):

| horizon | days | mean rate/day | deterministic `new` cases | simulated median |
|---|---|---|---|---|
| +1 | **9** | 62.5468 | 562.92 | **563** |
| +2 | 7 | 61.8784 | 433.15 | **436** |
| +3 | 7 | 61.3939 | 429.76 | **433** |
| +4 | 7 | 60.9851 | 426.90 | **431** |

The simulated medians run 0.0–1.0 % above the deterministic path because the shocks are
multiplicative and the count distributions are right-skewed; nothing is added by hand.

### 4.2 The death ratio — this round's main judgment call, in two parts

`DEATH_LEVEL_MODE = "direct"`: rho is the quotient of the weighted trailing **death** rate and
the weighted trailing **case** rate over the *same* window set, so the re-centring factor
cancels exactly.

```
DEATH_LEVEL_WINDOW_WEIGHTS = {7:.35, 14:.30, 21:.20, 28:.15}   (was {7:.45,14:.35,21:.20})

D0_raw = 0.35(34.71429) + 0.30(33.78571) + 0.20(34.14286) + 0.15(34.71429)
       = 12.15000 + 10.13571 + 6.82857 + 5.20714 = 34.32143 deaths/day
L0_raw = 0.35(63.71429) + 0.30(63.14286) + 0.20(64.19048) + 0.15(67.35714)
       = 22.30000 + 18.94286 + 12.83810 + 10.10357 = 64.18452 cases/day
rho_short = 34.32143 / 64.18452 = 0.534731
rho_long  = 42-day aggregate ratio = 1460 / 2848 = 0.512640
rho       = 0.95 × 0.534731 + 0.05 × 0.512640 = 0.533626
central death rate = 0.533626 × 63.02624 = 33.633/day = 235.43/week
```

#### (a) The level: the two measurements agree this round, so the set is smoothed

Last round these pointed in opposite directions and the set was a forced midpoint. Now they
agree (`numbers_confirm_2026-11-24.json` C1, all scored at the shipped widths and frame):

| death-level set | whole-model death MAE | direct ratio MAE, 1 wk | direct ratio MAE, 4 wk | live rho |
|---|---|---|---|---|
| {7:1.0}, s = 0.05 | **0.2870** | 0.03586 | 0.03310 | 0.5432 |
| {7:.45,14:.35,21:.20}, s = 0.15 *(previous round's set)* | 0.2935 | 0.02916 | 0.02693 | 0.5349 |
| {7:.45,14:.35,21:.20}, s = 0.05 | 0.2892 | 0.02966 | 0.02695 | 0.5375 |
| **{7:.35,14:.30,21:.20,28:.15}, s = 0.05 — shipped** | **0.2929** | **0.02836** | **0.02658** | **0.5336** |
| {7:.35,14:.30,21:.20,28:.15}, s = 0.00 | 0.2910 | 0.02857 | 0.02651 | 0.5347 |
| equal-4, s = 0.05 | 0.2956 | **0.02740** | **0.02639** | 0.5306 |
| {14:1.0}, s = 0.05 | 0.2916 | 0.02860 | 0.02736 | 0.5339 |

Both frameworks now penalise the 7-only extreme (whole-model is nearly flat, 0.2870–0.2956,
a 3.0 % spread; the direct ratio measurement spans 0.02740–0.03586, a **31 %** spread and
strongly against recency). The shipped set is within **2.1 %** of the best whole-model score
and within **3.5 %** of the best ratio score. `RHO_SHRINK_LONG` drops **0.15 → 0.05**: the
backtest is monotone against shrinkage (death bias/MAE +0.0323/0.2913 at s = 0,
+0.0342/0.2930 at the shipped 0.05, +0.0382/0.2972 at s = 0.15, +0.0746/0.3340 at s = 1) and
the direct measurement's optimum is s = 0.0–0.1 for every smoothed set. A token 0.05 is kept
purely as a four-week stabiliser; it moves rho by 0.2 %.

Live, the whole column spans rho **0.5154** (28-day) to **0.5448** (7-day), a 5.7 % range, so
the decision is worth about 12 deaths per week at +4 — real, but not the dominant term.

#### (b) The drift: `RHO_BETA` −0.002 → **+0.004**, and why it is set so far below what is measured

`RHO_BETA` is the relative weekly drift of rho. It has been **negative** since it was
introduced, while **every** direct measurement of the death-minus-case growth differential is
**positive** (`numbers_rhodrift_2026-11-24.json`):

| measurement | result |
|---|---|
| **A1** QP fits of the two metrics over the *same* trailing windows, weighted by `GROWTH_WINDOW_WEIGHTS` | **+0.003293/day = ×1.0233/week** (per-window: 14 d ×1.0562, 21 d ×1.0131, 28 d ×1.0414, 35 d ×1.0019, 42 d ×1.0260, 49 d ×1.0210, 56 d ×1.0146, 70 d ×1.0143, 84 d ×1.0094 — **positive at every single window**) |
| **A2** OLS on log weekly d/c | ×1.0251/wk over 6 weeks (t +1.06), ×1.0138 over 8 (t +1.06), **×1.0142 over 10 (t +1.76)**, **×1.0100 over 12 (t +1.70)**, ×1.0027 over 14 (t +0.54), ×0.9987 over 18 (t −0.33) |
| **A3** death weekly factor ÷ case weekly factor, from the weekly-total regressions | ×1.0250 (6 wk), ×1.0138 (8), ×1.0142 (10), ×1.0100 (12), ×1.0027 (14), ×0.9987 (18) |
| **§3.3** province mix shift (DON630 + ECDC) | ≈ **+1 %/week** at the current pace of Nord-Kivu's share growth |

Four independent routes land on **+1 % to +2.3 %/week**, with t ≈ 1.7 at the 10–12-week
windows — suggestive, not significant, and **the sign is unambiguous**.

**So why ship only +0.004?** Because the plateau-origin backtest says more over-corrects, and
the reason is instructive. Over all 21 origins the previous round's set scores a death bias of
**+0.0577** against a case bias of +0.0070 — deaths under-predicted by ~6 %. But PART C splits
that by origin block (holding the rest of the shipped set, `RHO_BETA` = −0.002):

| origin block | n | death bias | case bias | ratio |
|---|---|---|---|---|
| 2026-06-30 … 08-17 (growth) | 28 | **+0.2338** | +0.1065 | 2.2× |
| 2026-08-18 … 09-28 (turn) | 24 | **−0.2232** | −0.1787 | 1.2× |
| 2026-09-29 … 11-17 (plateau) | 22 | **+0.1153** | +0.0647 | 1.8× |

**The sign flips with the regime**, and in every block the death bias is ~1.2–2.2× the case
bias — the signature of deaths *amplifying* case error through rho, not of a separate death
trend. On the plateau origins alone — the live regime — the previous round's set already
scored death bias **−0.0024** against case bias **−0.0296**: the two errors are of the same
sign and currently **cancel in the ratio**. Raising `RHO_BETA` without also fixing the case
side therefore pushes deaths high:

| `RHO_BETA` | all-origin death bias | plateau death bias |
|---|---|---|
| −0.002 (previous round) | +0.0503 | +0.0006 |
| **+0.004 (shipped)** | **+0.0342** | **−0.0151** |
| +0.008 | +0.0236 | −0.0252 |
| +0.016 | +0.0028 | −0.0458 |

(Plateau n = 44, SE ≈ 0.029; all-origin n = 84, SE ≈ 0.021.) **+0.004 removes a sign no
measurement supports, improves the all-origin death bias by a third, and leaves the plateau
reading at 0.5 SE from zero.** It is deliberately a quarter of the smallest direct
measurement. At +4 (≈ 4.3 weeks) it lifts rho by ~1.7 %, about 4 deaths.

**A `RHO_ADJ` level correction was built, scored and rejected** (PART D): `RHO_ADJ` = 1.03
would buy 0.029 of all-origin death bias but push the live regime ~3 % high, and a flat level
shift cannot be the right answer to a gap that grows with horizon (+0.029/+0.041/+0.041/+0.026
across +1…+4 at the shipped set).

Where the shipped rho sits among the alternatives (`numbers_trace_2026-11-24.json` §6, with
`new deaths` computed against the shipped case medians and the percentile each lands at in the
shipped death distribution):

| assumed ratio | value | `new` deaths +1…+4 | percentile in the shipped distribution |
|---|---|---|---|
| anchor week's own | 0.5448 | 307, 238, 236, 235 | 53, 52, 52, 52 |
| 14-day trailing | 0.5351 | 301, 233, 232, 231 | 50, 50, 50, 50 |
| **SHIPPED rho** | **0.5336** | **300, 233, 231, 230** | **50, 50, 50, 50** |
| 21-day trailing | 0.5319 | 299, 232, 230, 229 | 49, 49, 50, 50 |
| 28-day trailing | 0.5154 | 290, 225, 223, 222 | 45, 46, 47, 47 |
| 42-day trailing (rho_long) | 0.5126 | 289, 224, 222, 221 | 44, 45, 46, 46 |
| 56-day trailing | 0.5097 | 287, 222, 221, 220 | 43, 45, 45, 46 |
| previous round's shipped rho | 0.5222 | 294, 228, 226, 225 | 46, 47, 48, 48 |
| mean of the last 13 weekly ratios | 0.5036 | 284, 220, 218, 217 | 41, 43, 45, 45 |
| cumulative reported CFR | 0.4910 | 276, 214, 213, 212 | 38, 41, 42, 43 |

Every defensible ratio in the record lands between the **38th and 53rd percentile** of the
shipped death bands — i.e. **the ratio decision is comfortably inside the forecast's own
uncertainty**.

### 4.3 The stochastic structure

| term | value | what it is, and what it rests on |
|---|---|---|
| `LEVEL_LOGSD` | 0.065 | Per-path anchor-level uncertainty, shared by all four windows and both metrics. |
| `REGIME_SHIFT_SD` | **0.095** (was 0.085) | One persistent step per path, also shared by all windows and both metrics. **It is the same mathematical object as `LEVEL_LOGSD`** — a per-path multiplicative constant — so what the cumulative bands see is the quadrature total, √(0.065² + 0.095²) = **0.115**, against 0.107 last round. **Deliberately raised** (§4.4). |
| `GROWTH_SD`, `GROWTH_DF` | **0.021** (was 0.022), 5 | Per-path growth-rate spread with Student-t(5) tails; compounds with horizon. |
| `RW_SD` | 0.0145/day | Random walk on log intensity. |
| `WIN_SHOCK_SD` | **0.132** (was 0.135) | Per-window reporting shock, **shared by cases and deaths** (they come out of the same sitrep) and independent across windows. Trimmed less than `GROWTH_SD` because this round's `+1` is the longest, raggedest bridge the task has had. |
| `K_DAY_CASES`, `K_DAY_DEATHS` | **24** (was 30), 50 | Negative-binomial daily dispersion, **measured not chosen** (§3.4). 24 sits between the 28-day (21.6) and 56-day (26.4) readings and above the noisiest short one (14.6). The death k range (39–72) still brackets 50. |
| `RHO_BETA`, `RHO_SLOPE_SD` | **+0.004** (was −0.002), 0.036 | Relative weekly drift of rho and its spread, fat-tailed, both signs. §4.2(b). `RHO_SLOPE_SD` is unchanged: raising it to 0.045/0.055 pushes death `new` cov50 from 0.49 to 0.51/0.53, away from the 0.50 target, and does not move deaths-cumulative cov90 (confirm C2). |
| `RHO_EPS_SD`, `RHO_EPS_DF` | 0.070, t(4) | Per-window ratio noise. The last 13 anchor-aligned weekly d/c readings have log-sd ≈ 0.07. The fat upper tail repairs occasional large under-prediction of deaths without over-widening the middle. |
| `DEATH_CASE_NOISE_SHARE`, `DEATH_LAG_DAYS` | 0.85, 0 | How strongly the drawn deaths track the **realised** noisy case count in the same window. Block L re-confirms lag 0: the case/death correlation is 0.940 at lag 0 and falls monotonically to 0.34 by lag 14 — in a sitrep ledger the two are posted together. Together these produce within-window case/death Spearman correlations of **0.82 / 0.86 / 0.88 / 0.90**. |
| `MISS_PROB`, `MISS_2DAY_SHARE` | 0.05, 0.25 | Probability a horizon date carries no sitrep, so the reported cumulative on that date is the previous day's and the missed days fall into the next window. 11 whole-row gaps in 191 days but only one since 2026-09-01, no metric-level blanks left, and all 13 recent Sundays complete — the rate is held rather than cut because the back-filled 2026-10-30 death blank shows metric-level blanks do occur. |
| `DUMP_HAZARD_PER_DAY`, median, logsd, death share | 0.0040, 250, 0.55, 0.60 | Bulk-reclassification hazard: one event in the record, discounted because 121 dump-free days have followed and the suspected-case pipeline has shrunk; size and death share taken from the 2026-07-22 step itself (236/369 = 0.640). Kept rather than retired because ECDC still records DRC figures as "under continuous review and harmonisation". ≈ 3.5 % probability of a step inside the 9-day `+1` window, ≈ 2.8 % inside a weekly one. |
| `REGIME_DF` | **None** | A Student-t(4) shared regime step was re-tested this round at sd 0.088 and 0.100 (confirm C2). It left all-origin cumulative cov90 at 0.95/0.88 — identical to the normal step — and narrowed death `new` cov50 to 0.47, so **it is again not used**. It stays in the code as a documented, tested-and-rejected option. |

### 4.4 The width change: a small net trim of the middle, with the dependence deliberately raised

Three readings say the 50 % `new` bands are still a little wide, and one says the cumulative
bands are a little narrow:

1. **All-origin rolling-origin backtest at the previous round's widths** (`REPORT_LAG = 4`,
   n = 84/series): case `new` cov50 **0.57**, death `new` cov50 **0.55**, against 0.50;
   cov90 0.95/0.92 against 0.90. SE ≈ 0.055 on cov50, ≈ 0.033 on cov90, so the middle is wide
   by ~1.3 and ~0.9 SE — real but modest.
2. **Plateau-only origins** (n = 44): case `new` cov50 **0.74**, death **0.71**, cov90
   **1.00/1.00**.
3. **The shipped-forecast record itself** (§6.3): over the last five rounds, 14 closed case
   windows gave cov50 **1.00**, deaths cov50 0.86, cov90 1.00 on both.
4. **Against all of that**, deaths **cumulative** cov90 runs **0.88** overall and
   0.90/0.89/0.83/0.88 by horizon, i.e. *under* the 0.90 target, while cases cumulative is
   0.95. That is a statement about the **dependence between horizons**, not per-window width.

So the moves are deliberately **opposite**:

```
GROWTH_SD        0.022 → 0.021     narrows the COMPOUNDING term (acts at +2..+4)
WIN_SHOCK_SD     0.135 → 0.132     narrows the PER-WINDOW term (acts at +1 too)
K_DAY_CASES      30    → 24        WIDENS the per-window counting noise (measured, §3.4)
REGIME_SHIFT_SD  0.085 → 0.095     WIDENS the across-horizon dependence (cumulative bands)
```

Net effect, all origins: case `new` cov50 0.57 → **0.58**, death `new` cov50 0.55 → **0.49**,
cov90 0.95/0.92 unchanged; cumulative cov90 0.95/0.88 held, with death `new` now on target.
Confirm C2 shows the `REGIME_SHIFT_SD` move is essentially free — cum cov90 0.93/0.86 at 0.088
against 0.95/0.88 at both 0.095 and 0.105, with case `new` cov50 0.58 and MAE 0.2336 either
way — so 0.095 is taken and 0.105 adds nothing further. Tighter variants were scored and
rejected: `GROWTH_SD` 0.019 / `WIN_SHOCK_SD` 0.126 drops cumulative cov90 to 0.91/0.86, and
0.017/0.118 drops it to 0.89/0.81, both well below target.

**What was deliberately *not* done.** Calibrating to the plateau-only origins would mean
roughly **halving** the widths. That is refused. The only published forward-looking assessment
of this outbreak (CDC CFA, 2026-11-02) rates a **sustained, still-rising, expanding outbreak
the most likely course through January 2027, with moderate confidence**, states that **no
indicator suggests control within three months**, and warns explicitly that **recent
stabilization in reported cases may not reflect a true decline**. WHO DON630 (2026-11-20)
describes "sustained, high-level transmission" and has Nord-Kivu up 40 % week on week. An
eight-week plateau in the reported series is not a licence to price out a regime break. The
tails, the fat-tailed growth draw, the fat-tailed ratio noise and the bulk-reclassification
hazard all stay where they were.

### 4.5 Dependence between horizons

The four increments are **not** independent. Three mechanisms tie them together on each path:
the shared level/regime pair (quadrature 0.115, a single multiplicative constant for all four
windows and both metrics), the drawn growth rate (which compounds, so a high draw lifts later
windows more), and the daily random walk (which carries level from one window into the next).
The per-window reporting shock and the counting noise are the only independent pieces.

Realised Spearman correlations between the simulated `new`-case windows
(`numbers_trace_2026-11-24.json` §2):

```
        +1     +2     +3     +4
 +1   1.00   0.45   0.47   0.46
 +2   0.45   1.00   0.65   0.68
 +3   0.47   0.65   1.00   0.75
 +4   0.46   0.68   0.75   1.00
```

`+1` is the least correlated with the rest — its 9-day window carries proportionally more
independent reporting shock and counting noise. Within each window, cases and deaths correlate
at **0.82 / 0.86 / 0.88 / 0.90**, rising with horizon as the shared components dominate.

**This is why cumulative quantiles are not sums of `new` quantiles.** Cumulative is accumulated
on each path and then quantiled, so only at `+1` does `cumulative = anchor + new` hold at every
quantile (enforced exactly in the generator and asserted 19 times per metric by the validator).
At +4 the median cumulative is **13 659** while anchor + the four `new` medians is
11 762 + 563 + 436 + 433 + 431 = **13 625** — a 34-case gap that is exactly the right-skew of
the summed distribution, and that no amount of quantile addition could produce. For deaths the
same gap is 6 795 against 5 775 + 301 + 233 + 232 + 230 = 6 771, i.e. 24.

---

## 5. Intervention effects within the window

The question is not whether the response matters but whether anything in the evidence should
bend **reported confirmed counts** between 2026-11-21 and 2026-12-20.

* **Pharmaceutical.** The CDC CFA assessment (2026-11-02) records at the indicator level that
  **no vaccine approved against this virus exists**, though trials are under way; WHO DON630
  (2026-11-20) likewise refers to candidate vaccines and a trial without any population
  programme figures. The only published count of people vaccinated remains **2 007 health and
  frontline workers as of 2026-09-06**, from a frontline-worker campaign centred on Kisangani
  (Tshopo, Bas-Uélé, Haut-Uélé) — provinces holding **656 of 11 613 cases (5.6 %)** at the
  2026-11-17 cut (DON630, plus Bas-Uélé from the ECDC 11-19 update). Three
  further candidates were added to the Tumaini trial on 2026-11-06; a trial is not a
  population programme. In a 5.6 %-of-burden geography at that scale, **no detectable effect
  on national reported counts is expected inside a four-week window**, and none is built in.
* **Non-pharmaceutical.** Contact follow-up oscillates without trend (86 % at the 11-03 cut,
  69.8 % at 11-07, 83.1 % at 11-14, 81.6 % at 11-16). Health zones have been flat at 68 of 178
  across two cuts after 66 → 67 → 67. Africa CDC (2026-11-15) reports **over 80 % of new cases
  arising outside contact lists** and the response "still not under control", with under half
  of the pledged US$2.9bn disbursed. ECDC continues to describe gaps in epidemiological
  information and limited contact follow-up. Nothing here is a step change in either direction.
* **Composition, not control.** The one genuinely new signal is geographic: Ituri's 21-day
  cases are **down 13 %** while Nord-Kivu's are **up 8 %, and up 40 % in the last week**
  (DON630). That is a *redistribution* of transmission, and the national total has stayed flat
  while it happened. Its forecast consequence is on the **ratio**, not the level, and it is
  priced there (§3.3, §4.2b) — not as a turning point.
* **Therefore no turning point is imposed.** The mild decline the model carries
  (×0.98869/week, damped) is read **out of the case series itself** (§3.2), not assumed from
  the response. Equally, no saturating curve is fitted: the published rolling-origin evaluation
  of this outbreak found the Gompertz the worst-calibrated candidate at every horizon, and the
  deceleration here is applied to the **rate**, symmetrically, so a drawn rebound damps too.
* **The upside is priced, not excluded.** The shipped distribution puts **28.6 %** probability
  on the +4 week exceeding 550 confirmed cases and **19.3 %** on all four windows running above
  the anchor week's rate (`numbers_trace_2026-11-24.json` §4) — the band within which the CDC
  CFA Scenario C reading lives. It also puts **31.3 %** on the +4 week falling below 350.

---

## 6. Calibration, the baselines, and the prior rounds scored

### 6.1 Rolling-origin backtest at the shipped parameters

21 weekly origins, 2026-06-30 → 2026-11-17, `REPORT_LAG = 4` so every origin reproduces this
round's frame (anchor weekdays Fri/Thu, `+1` bridge 9–10 days, then 7-day Sunday-to-Sunday
windows). Each origin re-derives its own anchor and horizons by the shipped rules and is
scored against whatever the series has since reported; **a window is scored only when both
endpoints are reported dates for that metric**, so no interpolation enters any score
(`numbers_confirm_2026-11-24.json` C3).

| series | n | bias log(obs/median) | MAE | cov50 (target 0.50) | cov90 (target 0.90) |
|---|---|---|---|---|---|
| cases `new` | 84 | **+0.0015** | 0.2336 | 0.58 | 0.95 |
| deaths `new` | 84 | **+0.0342** | 0.2926 | **0.49** | 0.92 |
| cases `cumulative` | 84 | — | — | 0.46 | 0.95 |
| deaths `cumulative` | 84 | — | — | 0.46 | 0.88 |

Binomial standard errors at n = 84 are ≈ 0.055 on cov50 and ≈ 0.033 on cov90 — the yardstick
for every coverage comparison above.

**Before/after, in the same frame** (confirm C3): round 2026-11-17's parameter set scores
cases bias +0.0070 / MAE 0.2319 and deaths bias +0.0577 / MAE 0.2901. The shipped set improves
all-origin centring on **both** metrics (cases +0.0070 → +0.0015; deaths +0.0577 → +0.0342) at
a cost of 0.9 % on both MAEs. On the plateau origins the shipped set runs cases
−0.0266 / 0.1529 and deaths −0.0151 / 0.1693 against the previous set's −0.0296 / 0.1508 and
−0.0024 / 0.1667: the case side improves slightly, the death side gives up 0.015 of bias
(0.5 SE) in exchange for the 0.024 of all-origin bias it buys.

By horizon, case `new`: cov50 0.55 / 0.63 / 0.61 / 0.53, cov90 0.95 / 0.95 / 0.94 / 0.94.
PIT deciles for case `new`: `[2, 12, 11, 6, 9, 6, 9, 8, 7, 4]` — thin in both extreme deciles,
i.e. still slightly over-dispersed after the trim, which is the direction to err. Deaths
`new` PIT: `[1, 11, 11, 9, 7, 9, 5, 8, 6, 7]`.

### 6.2 The baselines this forecast has to beat

Three series-only baselines, all scaled to each window's own length (so the `+1` window is
**9 days** in every one of them), all scored on **identical points** to the model
(`numbers_confirm_2026-11-24.json` C3b):

* **B1** — the last 7 days' total held constant at every horizon.
* **B2** — the two-week growth ratio continued.
* **B3** — the 8-week log-linear trend in weekly totals continued.

Live at this anchor (`numbers_params_2026-11-24.json`):

| | +1 (9 d) | +2 | +3 | +4 | cum +4 cases / deaths |
|---|---|---|---|---|---|
| **B1** cases / deaths | 573 / 312 | 446 / 243 | 446 / 243 | 446 / 243 | 13 673 / 6 816 |
| **B2** cases / deaths | 587 / 335 | 465 / 276 | 473 / 291 | 482 / 308 | 13 769 / 6 985 |
| **B3** cases / deaths | 586 / 319 | 453 / 250 | 450 / 252 | 447 / 253 | 13 698 / 6 849 |
| **SHIPPED median** | **563 / 301** | **436 / 233** | **433 / 232** | **431 / 230** | **13 659 / 6 795** |

Scored over the backtest origins:

| | all origins (n = 84/metric) | | | plateau origins (n = 44/metric) | | |
|---|---|---|---|---|---|---|
| | bias | MAE | RMSE | bias | MAE | RMSE |
| **SHIPPED** cases | **+0.0015** | 0.2336 | **0.3010** | **−0.0266** | 0.1529 | 0.1906 |
| B1 cases | +0.0602 | **0.2225** | 0.3178 | −0.0445 | **0.1349** | **0.1752** |
| B2 cases | −0.0393 | 0.5185 | 0.7691 | −0.0477 | 0.4285 | 0.5515 |
| B3 cases | −0.1625 | 0.3030 | 0.3818 | +0.0458 | 0.1624 | 0.1938 |
| **SHIPPED** deaths | **+0.0342** | 0.2926 | **0.3920** | **−0.0151** | 0.1693 | 0.2173 |
| B1 deaths | +0.0924 | **0.2854** | 0.4184 | −0.0257 | **0.1573** | **0.1998** |
| B2 deaths | +0.0010 | 0.7325 | 1.0490 | −0.0092 | 0.4902 | 0.6281 |
| B3 deaths | −0.3984 | 0.5495 | 0.6951 | +0.0947 | 0.2208 | 0.2676 |

**Read honestly:** B2 and B3 are beaten decisively on every statistic in both origin sets —
B2 because continuing a two-week growth ratio amplifies weekly noise (its live death path runs
to 308/week by +4 purely because 243 > 230 last week), B3 because an 8-week log-linear trend
through a plateau extrapolates a slope that is not there. **B1 is a genuinely strong point
predictor and is not beaten on MAE**: the model is far better centred (cases +0.0015 against
+0.0602 all-origin, −0.0266 against −0.0445 on the plateau; deaths +0.0342 against +0.0924 and
−0.0151 against −0.0257) and better on **all-origin RMSE for both metrics**, but B1's MAE is
4–12 % lower. This reproduces the published finding for this outbreak that the naive
seven-day-mean baseline has the best point accuracy at short horizons, and it is why the
model's level is recency-weighted in the first place.

What the model adds, and what B1 cannot supply at all, is **the calibrated joint predictive
distribution**: 19 quantiles per row, coherent across the two metrics and the four horizons, a
cumulative built on the path rather than by adding quantiles, and the 9-day `+1` bridge
handled explicitly. On the point forecast it effectively **tracks** B1 — the shipped medians
are 1.7 % below B1 at +1 and 3.4 % below at +4 on cases, the whole difference being the
×0.98869/week drift — while the bands carry the information B1 omits.

### 6.3 The prior rounds of this task, scored

All 17 prior in-repo rounds, scored against what the series has since reported
(`numbers_priorcheck_2026-11-24.json`). **116 fully-closed `new` windows.**

| | n | bias log(obs/median) | median ratio | MAE | cov50 | cov90 |
|---|---|---|---|---|---|---|
| cases `new`, all rounds | 58 | +0.0068 | 0.99 | 0.193 | 0.62 | 0.95 |
| deaths `new`, all rounds | 58 | +0.0308 | 1.01 | 0.196 | 0.60 | 0.95 |
| cases `new`, last 5 rounds | 14 | **−0.0243** | 0.97 | 0.068 | **1.00** | 1.00 |
| deaths `new`, last 5 rounds | 14 | **+0.0270** | 1.04 | 0.093 | 0.86 | 1.00 |
| cases `new`, +1 only | 16 | +0.0001 | 1.02 | 0.154 | 0.56 | 1.00 |
| deaths `new`, +1 only | 16 | +0.0213 | 1.06 | 0.172 | 0.50 | 0.94 |

**Windows that closed since the 2026-11-17 round was issued** — all eight end 2026-11-15,
which was one day beyond the series when that round was written:

| round | metric | h | window | obs | median | ratio | pctile | in50 |
|---|---|---|---|---|---|---|---|---|
| 2026-10-20 | cases | +4 | 11-08 → 11-15 | 442 | 491 | 0.900 | 40 | yes |
| 2026-10-20 | deaths | +4 | 11-08 → 11-15 | 239 | 229 | 1.044 | 54 | yes |
| 2026-10-27 | cases | +3 | 11-08 → 11-15 | 442 | 500 | 0.884 | 38 | yes |
| 2026-10-27 | deaths | +3 | 11-08 → 11-15 | 239 | 258 | 0.926 | 43 | yes |
| 2026-11-03 | cases | +2 | 11-08 → 11-15 | 442 | 502 | 0.880 | 34 | yes |
| 2026-11-03 | deaths | +2 | 11-08 → 11-15 | 239 | 257 | 0.930 | 42 | yes |
| 2026-11-10 | cases | +1 | 11-07 → 11-15 (8 d) | 512 | 524 | 0.977 | 46 | yes |
| 2026-11-10 | deaths | +1 | 11-07 → 11-15 (8 d) | 270 | 256 | 1.055 | 58 | yes |

Every one landed inside its 50 % band. Two readings matter:

1. **The case side is consistently a little high at +2…+4** (ratios 0.88–0.90), which is what
   pushed the last-five-rounds case bias to **−0.0243** and is one of the two reasons
   `GROWTH_PERSISTENCE_WEIGHT` drops to 0.50 (§4.1).
2. **The 2026-11-10 round's `+1` closed at 0.977 on cases and 1.055 on deaths.** The 2026-11-17
   round had to *pro-rate* that window (7 of 8 days elapsed) and read it as 0.995 / **1.094**,
   concluding its death side was tracking ~9 % low. The closed figure is **+5.5 %**, not +9 %.
   **Pro-rating a partially elapsed window overstated the miss by about 4 points**, because the
   un-elapsed day happened to be a low one. That is a methodological lesson applied below.

**The 2026-11-17 round's own `+1` window (2026-11-15 → 2026-11-22) has not closed** — the
series runs to 2026-11-20, so 6 of its 8 days have elapsed. Pro-rating the elapsed part, with
the caveat just established:

| | elapsed | pro-rated to 8 days | that round's median | ratio |
|---|---|---|---|---|
| cases | 386 over 6 d | 514.7 | 516 | **0.997** |
| deaths | 207 over 6 d | 276.0 | 267 | **1.034** |

**What this changed.**

* **Case side: tracking essentially perfectly at +1, slightly high further out.** The only
  case-side change is `GROWTH_PERSISTENCE_WEIGHT` 0.55 → 0.50, worth ~0.5 % at +4, driven by
  the re-measured backtest zero-crossing in the new frame and corroborated by the −0.0243
  recent-round bias.
* **Death side: tracking ~3 % high on an unclosed window, and ~3 % high over the last five
  rounds (+0.0270) and all 58 windows (+0.0308).** Last round moved rho up from 0.4925 to
  0.5222 and that was the right direction but not far enough — the realised week came in at
  d/c 0.5448. This round moves it to **0.5336** and, for the first time, gives the *slope* the
  sign that every measurement of it has (§4.2b). Deliberately, that slope is set at a quarter
  of the smallest measurement, because §4.2b shows most of the all-origin death bias is a
  regime-turn artefact rather than a drift.
* **Widths: a further small trim of the middle, partly offset by the measured rise in daily
  dispersion, plus a deliberate *widening* of the across-horizon dependence** (§4.4), driven by
  the cov50 = 1.00 / cov90 = 1.00 readings in the "last 5 rounds" lines above together with the
  plateau-origin backtest and the under-target deaths-cumulative cov90.

### 6.4 Where the medians sit against the previous round

On the three horizon dates the two rounds share (`numbers_trace_2026-11-24.json` §5):

| metric | type | date | 2026-11-17 median | this round | ratio |
|---|---|---|---|---|---|
| cases | cumulative | 2026-11-29 | 12 351 | 12 325 | 0.998 |
| cases | cumulative | 2026-12-06 | 12 809 | 12 772 | 0.997 |
| cases | cumulative | 2026-12-13 | 13 265 | 13 217 | 0.996 |
| deaths | cumulative | 2026-11-29 | 6 074 | 6 076 | 1.000 |
| deaths | cumulative | 2026-12-06 | 6 311 | 6 316 | 1.001 |
| deaths | cumulative | 2026-12-13 | 6 546 | 6 557 | 1.002 |

**The cumulative path is almost unchanged** — cases 0.4 % lower, deaths 0.1 % higher — which is
the right outcome when a week of data has arrived and landed on the previous round's median.
The `new` columns look very different at 2026-11-29 (449 → 563, ×1.25) **only because that
date is now a 9-day bridge rather than a 7-day week**; per day the two rounds differ by 2 %.

---

## 7. Tracing every CSV value

### 7.1 From the series to the median

```
series (2026-11-20)                       anchor  cases 11 762   deaths 5 775
  trailing case rates   7/14/21 d         63.71429 / 63.14286 / 64.19048 per day
  7 QP growth fits, weighted              r_fit = −0.0032486/day
  × (1 − 0.50) persistence shrink         r0    = −0.0016243/day   (×0.98869/week)
  re-centred, weighted {.50,.30,.20}      L0    = 63.02624 cases/day = 441.18/week
  death/case over {.35,.30,.20,.15}       rho_short = 34.32143 / 64.18452 = 0.534731
  shrunk 5 % to the 42-day ratio          rho   = 0.533626   (drifting +0.4 %/week)
  ───────────────────────────────────────────────────────────────────────────────
  deterministic new cases   +1..+4        562.92   433.15   429.76   426.90
  × rho → deterministic new deaths        300.39   231.14   229.33   227.80
  200 000 simulated paths → medians       563/436/433/431   301/233/232/230
  accumulated ON EACH PATH → cum medians  12 325/12 772/13 217/13 659
                                           6 076/6 316/6 557/6 795
```

### 7.2 How to re-derive any single cell

Run `python3.13 reasoning/code/numbers_forecast_2026-11-24.py`. It imports
`numbers_model_2026-11-24.py`, re-reads only the in-repo series, re-derives the frame, draws
200 000 paths at seed 20261124, and writes the identical file. Post-processing, in order:
(1) round to non-negative integers; (2) enforce ascending order within each row; (3) re-assert
`cumulative = anchor + new` at `+1` at **every** quantile; (4) enforce cumulative
non-decreasing across horizons at each quantile and ≥ anchor. Each step is re-checked
independently by `numbers_validate_2026-11-24.py` (1 134 assertions, 0 failures).

For one cell by hand: `cases,new,+2,lo50 = 355` is the 25th percentile of the simulated
`new_c[:, 1]` column, whose median is 436 and whose deterministic centre is
L₀ × 7 × exp(mean drift over days 10–16) = 63.02624 × 7 × 0.98179 = 433.15. And
`cases,cumulative,+1,median = 12 325` = anchor 11 762 + 563, exactly, as it must be at `+1`.

### 7.3 Implied band widths

| | +1 (9 d) | +2 | +3 | +4 |
|---|---|---|---|---|
| cases `new` implied log-sd | 0.232 | 0.321 | 0.398 | 0.467 |
| deaths `new` implied log-sd | 0.278 | 0.366 | 0.445 | 0.516 |
| cases `cumulative` implied log-sd | 0.011 | 0.019 | 0.029 | 0.042 |
| deaths `cumulative` implied log-sd | 0.014 | 0.023 | 0.035 | 0.049 |

The `new` bands widen with horizon because the growth draw compounds and the regime step and
level draw stay in; the 90 % interval for `new` cases runs 0.69×–1.48× the median at +1 and
0.46×–2.16× at +4. Deaths are wider than cases at every horizon by the ratio noise
(`RHO_EPS_SD` 0.070, t(4)) and the ratio drift spread (`RHO_SLOPE_SD` 0.036/week), which is
why death bands widen faster. The **cumulative** bands are far narrower in relative terms
because 11 762 of the +4 total is already banked: at +4 only ~14 % of the cumulative case
count is forecast.

`+1` is wider than a simple 7/9 scaling of `+2` would suggest, because the 9-day bridge carries
a full extra weekend of reporting and one more day of bulk-reclassification hazard (3.5 %
against 2.8 %), and because the day-to-day case dispersion has roughly doubled (§3.4).

### 7.4 Where the named scenarios fall in the shipped distribution

Every weekly factor below is **computed from the live series** by `numbers_trace_2026-11-24.py`
(the QP fits and the weekly log-OLS), not typed in:

| case scenario | weekly × | `new` cases +1…+4 | percentile of each | cum +4 (pctile) |
|---|---|---|---|---|
| +10 %/week re-acceleration | 1.1000 | 658, 563, 620, 682 | 76, 80, 83, 85 | 14 285 (84) |
| **flat persistence (B1)** | 1.0000 | 582, 453, 453, 453 | 56, 55, 55, 55 | 13 703 (53) |
| 14-day QP fit | 0.9995 | 582, 452, 452, 452 | 56, 55, 55, 55 | 13 701 (53) |
| 8-week weekly regression | 0.9934 | 577, 446, 443, 440 | 55, 53, 53, 52 | 13 669 (51) |
| 56-day QP fit | 0.9920 | 576, 445, 441, 438 | 54, 53, 52, 51 | 13 662 (50) |
| **anchor week at the shipped growth rate** | **0.9887** | 574, 441, 436, 431 | 53, 52, 51, 50 | 13 645 (49) |
| 21-day QP fit | 0.9873 | 573, 440, 434, 429 | 53, 51, 51, 49 | 13 638 (48) |
| 12-week weekly regression | 0.9856 | 572, 438, 432, 426 | 53, 51, 50, 49 | 13 629 (48) |
| 84-day QP fit | 0.9839 | 570, 436, 429, 422 | 52, 50, 49, 48 | 13 621 (47) |
| 42-day QP fit | 0.9730 | 562, 426, 414, 403 | 50, 47, 45, 44 | 13 567 (43) |
| 35-day QP fit | 0.9699 | 560, 422, 410, 397 | 49, 46, 44, 43 | 13 552 (41) |
| 28-day QP fit | 0.9374 | 536, 391, 366, 343 | 41, 36, 33, 30 | 13 399 (29) |
| renewed −15 %/week decline | 0.8500 | 473, 312, 266, 226 | 22, 14, 10, 8 | 13 038 (8) |
| **SHIPPED MEDIAN** (level blend, not the anchor week) | — | **563, 436, 433, 431** | 50, 50, 50, 50 | **13 659 (50)** |

The shipped median sits just below flat persistence because its level is the weighted trailing
blend (441.2/week) rather than the anchor week alone (446/week), and because of the
×0.98869/week drift. Every growth reading in the record from the 28-day QP fit to +10 %/week
re-acceleration lands between the **29th and 84th percentile** of the shipped cumulative +4
distribution.

---

## 8. Key assumptions, and where the data were too thin

1. **The reported series is the target.** Everything here forecasts what the national sitrep
   ledger will print, not what is happening. ECDC says the outbreak "is likely larger than
   currently reported"; Wikipedia relays a satellite-imagery estimate of >1 000 excess deaths
   in Bunia against 707 officially recorded. **None of that enters**, by design.
2. **No turning point is imposed, and none is excluded.** The ×0.98869/week drift is read from
   the case series; it is not a control effect. The distribution puts 28.6 % on the +4 week
   above 550 cases and 31.3 % below 350.
3. **Deaths are modelled as rho × the case path, with rho drifting.** `DEATH_LAG_DAYS = 0` is
   re-confirmed (case/death correlation 0.940 at lag 0, falling monotonically). This structure
   means a case-side error propagates to deaths amplified — which §4.2(b) shows is exactly what
   the backtest's block-level biases look like.
4. **The ratio drift (+0.4 %/week) is the thinnest-supported number in the file.** Four
   measurements agree on the sign and give +1 % to +2.3 %/week, but the best t-statistics are
   only ≈ 1.7, and the plateau backtest prefers less. It is shipped at a quarter of the
   smallest measurement and is worth ~4 deaths at +4. **If one number here is wrong, it is
   this one** — which is why it is small.
5. **The province mix-shift evidence is two time points, not a series.** §3.3 uses DON630's
   21-day province movements and one ECDC two-day interval. A two-point mix shift is a weak
   basis for extrapolation; it is used only to corroborate a sign already measured from the
   national series, never as a quantitative input.
6. **Nothing is forecast about where in DRC the cases will be.** The model is national. The
   Ituri-down / Nord-Kivu-up redistribution enters only through rho.
7. **Harmonisation risk is live but unquantifiable.** ECDC records DRC figures as "under
   continuous review and harmonisation", and an earlier 314-death Ituri add-and-withdraw is on
   record. The bulk-reclassification hazard (≈ 3 % per weekly window) is a crude stand-in; the
   record contains exactly one such event, so the hazard rate rests on n = 1 and is
   deliberately conservative rather than estimated.
8. **The 9-day `+1` bridge is handled by arithmetic, not judgement**, apart from the explicit
   decision (§3.5) not to apply the +0.9 % day-of-week correction the extra weekend implies.
9. **Nothing was too thin to forecast at all.** The weakest areas — the ratio drift and the
   mix-shift corroboration — are flagged above and sized so that being wrong about them moves
   the CSV by a few deaths per week, well inside the published bands.

---

## 9. Self-check

* Ordering holds in all 32 quantile rows (`lo90 ≤ … ≤ median ≤ … ≤ hi90`); all values are
  non-negative integers. ✔
* `new` covers the **9-day** bridging interval at `+1` and 7 days at `+2…+4`;
  `days_from_anchor` = 9/16/23/30. ✔
* Cumulative quantiles ≥ anchor and non-decreasing across horizons; `+1` cumulative =
  anchor + `+1` new at **every** quantile (11 762 + 389 = 12 151 … 11 762 + 833 = 12 595;
  5 775 + 190 = 5 965 … 5 775 + 474 = 6 249). ✔
* 16 rows plus the header; header matches the specification exactly. ✔
* Every CSV value is a quantile of the simulated joint distribution produced by
  `numbers_forecast_2026-11-24.py`; nothing is hand-entered. ✔
* Every current-outbreak figure traces to `data/processed/DRC_numerical_data_daily.csv`;
  every web input is cited with URL and date in §1.2. ✔
* `numbers_validate_2026-11-24.py`: **1 134 checks, 0 failures.** ✔
