# DRC — reported confirmed case & death numbers forecast
## Round 2026-12-15 (2026 Bundibugyo virus disease outbreak)

**Deliverable** `forecasts/numbers/2026-12-15_full.csv` — 16 rows, `country = DRC`,
`metric ∈ {cases, deaths}`, `type ∈ {new, cumulative}`, `horizon ∈ {+1…+4}`, median plus
central 10 %…90 % intervals.

**Frame** `forecast_date` 2026-12-15 · information cutoff 2026-12-15T01:07Z ·
`anchor_date` **2026-12-12 (Saturday)** · anchors **13 210 confirmed cases / 6 598 confirmed
deaths** · horizons 2026-12-20 (+1), 2026-12-27 (+2), 2027-01-03 (+3), 2027-01-10 (+4),
`days_from_anchor` **8 / 15 / 22 / 29**. **`+1` is an eight-day bridge, not a week** (§2);
**Christmas falls inside `+2`, New Year inside `+3`, and `+4` is the first week after the
holiday** (§4.5).

**Headline** (medians; `new` first, `cumulative` in brackets)

| | +1 2026-12-20 (8 d) | +2 2026-12-27 | +3 2027-01-03 | +4 2027-01-10 |
|---|---|---|---|---|
| cases `new` | **515** (90 % 357–754) | **449** (269–756) | **451** (238–858) | **455** (215–967) |
| cases `cumulative` | **13 725** (13 567–13 964) | **14 182** (13 882–14 646) | **14 646** (14 161–15 421) | **15 112** (14 411–16 309) |
| deaths `new` | **302** (191–473) | **266** (144–479) | **270** (126–549) | **273** (112–627) |
| deaths `cumulative` | **6 900** (6 789–7 071) | **7 173** (6 969–7 489) | **7 452** (7 129–7 975) | **7 733** (7 268–8 543) |

Per day the four case medians are **64.4 / 64.1 / 64.4 / 65.0**, i.e. an essentially flat
path; the `+1` total is larger only because its window is eight days long. The four death
medians are **37.8 / 38.0 / 38.6 / 39.0** per day — a path that rises slightly, because the
death:case ratio is modelled as drifting (§4.2b) while the case level is flat.

This forecasts **reported confirmed counts only**. It is not a statement about true
incidence, about under-ascertainment, about where the curve turns, or about spillover.

---

## 1. Sources

### 1.1 In-repo — the only source of current-outbreak figures

| File | What it gives, and what was taken from it |
|---|---|
| `data/processed/DRC_numerical_data_daily.csv` | **The reference series and the only source of every current-outbreak count in this forecast.** 202 rows, `nom = DRC`, 2026-05-14 → **2026-12-12**. Both `national_cumulative_confirmed_cases` and `national_cumulative_confirmed_deaths` are populated on the last row: **13 210 / 6 598**. The anchor, every trailing window, every growth fit, every ratio, every dispersion estimate and every baseline come from this file and nothing else. |
| `data/processed/DRC_numerical_data_daily_metadata.json` | Provenance only — the feed mirror and its `latest_date`. No counts taken beyond confirming the last row. |
| `forecasts/numbers/2026-07-28_full.csv` … `2026-12-08_full.csv` (20 files) | The prior rounds of this task. **There is no `prior_forecasts/` mount in this session, so these in-repo CSVs are the priors.** All 20 read and scored in §6.3 by `numbers_priorcheck_2026-12-15.py`; 19 have at least one fully-closed window. |
| `reasoning/2026-12-08_numbers-forecast-full.md` | The previous round's reasoning — read as a prior, not copied. Its parameter settings are the starting point that §4 then changes where this round's evidence asks for a change. |
| `data/processed/uganda/`, `outdated_INSP_reports.csv`, `README_bdbv2026_mobility_data.md` | Inspected; **not used**. Uganda is a different country (out of frame), the outdated INSP file is superseded by the daily series, and the mobility README carries no counts. |

### 1.2 Web — qualitative, programme and methodological context only, never a count

All retrieved 2026-12-15; all published at or before the 2026-12-15T01:07Z cutoff. Each was
checked **against** the in-repo series rather than used in place of it.

| Source | Date | What was taken, and how it is used |
|---|---|---|
| [ECDC — event page, 2026-EIP-00026](https://www.ecdc.europa.eu/en/public-health-events/2026-eip-00026) | retrieved 2026-12-15 | The update ladder. The newest update at the cutoff is **2026-12-10**; nothing later exists. ECDC updates this event weekly on Thursdays. |
| [ECDC — update of 2026-12-10](https://www.ecdc.europa.eu/en/public-health-events/2026-eip-00026/2026-12-10) | published **2026-12-10**, DRC data to **2026-12-08** | **12 956 confirmed cases / 6 445 deaths — identical to the in-repo 2026-12-08 row.** The strongest independent corroboration available at this cutoff, four days before the anchor. Province split: Ituri 8 491/4 032 (28 of 36 zones), Nord-Kivu 3 716/2 116 (18 of 34), Haut-Uélé 601/252 (8 of 13), Tshopo 120/38 (7 of 23), Bas-Uélé 13/4, Nord Ubangi 10/1, Sud-Kivu 3/1, Sud Ubangi 2/1 — summing to exactly 12 956/6 445. **69 of 178 health zones** (unchanged across the 11-24, 12-01 and 12-08 cuts). **Contact follow-up 81.6 %** (81.2 % at the 12-01 cut, 85.1 % at 11-24). Standing note retained: DRC figures are "under continuous review and harmonisation". Used in §3.3, §3.5 and §5. |
| [ECDC — update of 2026-12-03](https://www.ecdc.europa.eu/en/public-health-events/2026-eip-00026/2026-12-03) | published 2026-12-03, data to 2026-12-01 | Carried forward from last round (12 484/6 162 — again the in-repo row exactly). Used **only** as the earlier endpoint of the province-increment arithmetic in §3.3. |
| [Al Jazeera / Reuters — "Ebola outbreak set to worsen in DRC amid ongoing clashes, WHO warns"](https://www.aljazeera.com/news/2026/12/8/ebola-outbreak-set-to-worsen-in-drc-amid-ongoing-clashes-who-warns) | published **2026-12-08** | **New this round, and it changes two parameters.** Population-level only: WHO expects escalating armed conflict in eastern DRC to drive a resurgence "in areas that had previously been under control"; the WHO Director-General said on 2026-12-07 that conflict is making containment "nearly impossible"; in the Nizi area north of Bunia (Ituri) violence closed **18 health facilities** and displaced about 80 % of the population; supply movement was blocked for about two weeks; insecurity, transport, connectivity and displacement constrain surveillance. Its quoted totals (12 550/6 209 as of 2026-12-02) match the in-repo 2026-12-02 row exactly, but are **not** used as counts. Used in §4.3 (`REGIME_SHIFT_SD`), §4.5 and §5. |
| [CDC CFA — scenario assessment, Ebola (Bundibugyo), DRC](https://www.cdc.gov/cfa-qualitative-assessments/php/data-research/eboladrc2026-scenarioassessment.html) | published/reviewed **2026-11-02**, counts to 2026-10-31 | **Re-fetched at this cutoff and still not updated** — still the only published forward-looking assessment covering this window. Three qualitative scenarios through January 2027: A rapid control; B multiple persistent clusters, no clear decline; C very large sustained outbreak, cases still rising. **C most likely, with moderate confidence**, several indicators consistent with B, none with A. **It gives no quantitative case or death projection**, so there is still no external numeric forecast to compare this CSV against. It also records that **no vaccine or therapeutic has been approved against this virus** (§5), and names its own data gaps (unknown detected/isolated proportions; Africa CDC estimated 30–40 % detection as of 2026-08-20; 67 % of deaths in the community as of 2026-09-10). |
| [IRC — "Ebola deaths in eastern DRC's grand nord Kivu region far higher than elsewhere"](https://www.rescue.org/press-release/ebola-deaths-eastern-drcs-grand-nord-kivu-region-far-higher-elsewhere) | July 2026 | Population-level context only: reported case fatality in Nord-Kivu far above Ituri's. A **July snapshot**, so it is used for **direction, never magnitude** — it is the standing mechanism behind the province-mix arithmetic of §3.3, and one reason the ratio drift is kept non-negative. No figure from it enters the model. |
| WHO Disease Outbreak News | searched 2026-12-15 | **No DON newer than `2026-DON630` (published 2026-11-20, data to 2026-11-17) exists at this cutoff**, and it is superseded as the latest surveillance cut by ECDC's 2026-12-10 update. DON630's 2026-11-17 figures (11 613/5 678) match the in-repo row for that date exactly — retained as a second corroboration point. |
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
| `numbers_model_2026-12-15.py` | **The model.** Loader, frame rule, estimators, joint simulator, and the three series-only baselines. Every judgment call is a named entry in `PARAMS` with its evidence beside it. Imported *identically* by the generator, the backtest, the width study, the drift study, the confirmation, the trace and the validator, so what is scored is what ships. | — |
| `numbers_diag_2026-12-15.py` | 21 diagnostic blocks A–Q on the series alone: frame, intervals, rolling and anchor-aligned weekly totals, QP growth fits, weekly regressions, dispersion, trailing rates and ratios, artefact census, baselines, day-of-week, case→death lag, ratio z-scores at one-week **and fortnight** scale, revision check, excursion persistence, dip reversion, level-set comparison, estimator at inherited parameters. | `numbers_diag_2026-12-15.json` |
| `numbers_priorcheck_2026-12-15.py` | Scores all **20** prior rounds of this task against what the series has since reported (19 have at least one closed window). A window is scored only when **both** endpoints are reported dates for that metric — no interpolation enters any score. Partially-elapsed windows are reported pro-rated and excluded from every aggregate. | `numbers_priorcheck_2026-12-15.json` |
| **`numbers_rhodrift_2026-12-15.py`** | **This round's central study: how fast reported deaths are pulling away from reported cases.** PART A measures the death-minus-case growth differential three independent ways; PART B sweeps `RHO_BETA` through the whole model on all and on plateau origins; PART C splits the death bias by origin block and by horizon; PART D compares a LEVEL correction (`RHO_ADJ`) with the DRIFT one and scores the candidate pairings. | `numbers_rhodrift_2026-12-15.json` |
| `numbers_rhocheck_2026-12-15.py` | Model-free, direct measurement: which trailing window set, at which shrinkage, best predicts the d/c ratio actually realised over the next 1 and 4 weeks. | `numbers_rhocheck_2026-12-15.json` |
| `numbers_widthcheck_2026-12-15.py` | PART A `K_DAY` at the measured values; PART B `RHO_EPS_SD` × `RHO_SLOPE_SD`; PART C death-level set × `RHO_SHRINK_LONG` × `RHO_BETA` (60 whole-model runs, all-origin and plateau); PART D `WIN_SHOCK_SD` vs `REGIME_SHIFT_SD`; PART E the candidate sets. | `numbers_widthcheck_2026-12-15.json` |
| `numbers_backtest_2026-12-15.py` | Rolling-origin backtest of the shipped procedure over **23 weekly origins (2026-06-30 … 2026-12-01) at `REPORT_LAG = 3`**, which reproduces this round's frame exactly (Saturday anchor, 8-day `+1`). Parts A–F sweep persistence, level sets, death-level sets, ratio shrinkage, widths, growth-window sets, dependence and report lag, and score the three baselines on identical points. Run once at the **inherited** set to locate the crossings, then re-run at the chosen set; the JSON in the repo is the second run. | `numbers_backtest_2026-12-15.json` |
| `numbers_confirm_2026-12-15.py` | Final confirmation of the **candidate shipped set** before anything is written: like-for-like against round 2026-12-08's set in this round's frame, the death-level/shrinkage grid, **this round's seven changes one at a time and together**, the final scorecard with PIT, by-horizon coverage and origin-level coverage SEs, the baselines on identical points, and **C3c, the weighted interval score against all three baselines**. | `numbers_confirm_2026-12-15.json` |
| `numbers_forecast_2026-12-15.py` | **The generator.** Writes the CSV. Every value is a quantile of the simulated joint predictive distribution; nothing is hand-entered. | `forecasts/numbers/2026-12-15_full.csv`, `numbers_params_2026-12-15.json` |
| `numbers_trace_2026-12-15.py` | The audit trail: the deterministic central path, the dependence matrix, implied band widths, probabilities, scenario placement (every scenario factor **computed live from the series**, not hand-typed), the level sensitivity, the realised `RHO_MAX` clip fractions, and the comparison with the previous round. | `numbers_trace_2026-12-15.json` |
| `numbers_validate_2026-12-15.py` | Independent re-derivation of the frame from the series and **1 137 assertions** on the written file. | stdout: `1137 checks, 0 failures` |

---

## 2. Frame

* `forecast_date` = **2026-12-15** (pipeline runtime contract; today, UTC).
* Information cutoff = **2026-12-15T01:07Z**. Everything used was published at or before it.
* Country = **DRC** only.
* `anchor_date` = the latest date on or before the cutoff on which the DRC series reports
  either cumulative confirmed cases or deaths = **2026-12-12 (Saturday)**. Both metrics are
  present on that row, so each metric's anchor is its own value on that date:
  **cases 13 210**, **deaths 6 598**. Re-derived independently from the file by
  `numbers_validate_2026-12-15.py`, which asserts all three values, and corroborated four
  days back by the ECDC update of 2026-12-10 (12 956/6 445 at 2026-12-08 — the series row
  exactly), ten days back by Al Jazeera/Reuters quoting WHO (12 550/6 209 at 2026-12-02 —
  again exactly) and twenty-five days back by WHO DON630 (11 613/5 678 at 2026-11-17).
* Horizons = the first four Sundays strictly after `forecast_date`:

| horizon | `horizon_date` | `days_from_anchor` | `new` covers | days |
|---|---|---|---|---|
| +1 | 2026-12-20 | **8** | 2026-12-13 → 2026-12-20 inclusive | **8** |
| +2 | 2026-12-27 | 15 | 2026-12-21 → 2026-12-27 | 7 |
| +3 | 2027-01-03 | 22 | 2026-12-28 → 2027-01-03 | 7 |
| +4 | 2027-01-10 | 29 | 2027-01-04 → 2027-01-10 | 7 |

`cumulative` = the reported cumulative count on `horizon_date`.

**Two frame facts drive this round and must be stated.**

1. **`+1` is an eight-day bridge, exactly as last round.** The feed lags the forecast date by
   three days and lands on a **Saturday**, so `+1` runs Sunday-to-Sunday-inclusive over eight
   days while +2…+4 are plain seven-day weeks. Three consequences:
   * The `+1` `new` medians **are** comparable with last round's, because that round had the
     same 8-day bridge: 513 → **515** cases, 297 → **302** deaths.
   * Every backtest, sweep and confirmation runs at **`REPORT_LAG = 3`** on Tuesday origins,
     which reproduces the live frame: `numbers_confirm_2026-12-15.json` records
     `anchor weekdays: ['Sat'] | +1 bridge lengths: [8]` for all 23 origins. **Because the
     frame is unchanged from round 2026-12-08, every score in §6 IS comparable with that
     round's.** One further origin (2026-12-01) has become scorable.
   * The eight-day window covers Sunday **twice**, and Sunday is the highest reporting day for
     cases (diag K: Sunday relative 1.0869 for cases, 0.9249 for deaths). The implied `+1`
     day-of-week factor is **1.0136 (cases) / 0.9931 (deaths)**. **No correction is applied**
     — the weekday relatives rest on 7–9 observations each (SE on a single weekday mean is
     ≈ 8 % of it), the two metrics point in opposite directions, and the effect is 1.4 % of a
     median whose 90 % interval is −31 %/+46 %. It is recorded, not used, as in every
     previous round.
2. **The year end now sits in the middle of the window, not at its edge.** `+2` covers
   2026-12-21 → 12-27 (Christmas), `+3` covers 12-28 → 2027-01-03 (New Year), and **`+4`
   (01-04 → 01-10) is the first week after the holiday** — the week in which any catch-up
   reporting would land. The series begins 2026-05-14 and contains **no previous year-end**,
   so there is **no in-repo evidence with which to size a holiday effect**. §4.5 says exactly
   what was and was not done about it.

---

## 3. What the series says

### 3.1 Cases: the plateau held, and the anchor week is near its centre

Anchor-aligned (Saturday-to-Saturday) weekly confirmed-case totals
(`numbers_diag_2026-12-15.json` D):

| week ending | 10-03 | 10-10 | 10-17 | 10-24 | 10-31 | 11-07 | 11-14 | 11-21 | 11-28 | 12-05 | **12-12** |
|---|---|---|---|---|---|---|---|---|---|---|---|
| cases | 477 | 434 | 477 | 509 | 503 | 453 | 456 | 445 | 497 | 440 | **452** |
| deaths | 213 | 222 | 225 | 280 | 262 | 220 | 245 | 242 | 246 | 276 | **266** |
| d/c | .447 | .512 | .472 | .550 | .521 | .486 | .537 | .544 | .495 | .627 | **.589** |

Over these eleven weeks the case mean is **467.5** with sd **26.5** (CV 5.7 %), and the anchor
week sits at z = **−0.59** — ordinary. Non-overlapping four-week blocks: 10-24…11-14 mean
480.25, 11-21…12-12 mean 458.5, a block ratio of **0.9547** (×0.98848/week). So the
medium-term tilt is still very slightly down, and the last four weeks are 445 → 497 → 440 →
452: noise around a flat level, not a trend.

Trailing per-day case rates at the anchor (block H): **7 d 64.571**, 14 d 63.714,
21 d 66.143, 28 d 65.500, 35 d 65.429, 42 d 65.310, 56 d 67.054, 70 d 66.657. **The level
question that dominated last round has gone away**: the candidate sets now span `L0_raw`
**63.71** (14-only) to **64.98** (equal-4) — a **2.0 %** spread, against 6.5 % last round —
with the shipped blend at 64.63 (block P2). Block P records the live dip directly: the anchor
week is only **1.63 %** below its own trailing four-week mean of 459.5, so the dip-reversion
rule that decided last round's level set is barely active here.

### 3.2 Growth: still flat, with no window reaching |t| = 1.4

Interval-censored quasi-Poisson log-linear fits of the reported case increments, by trailing
window (block E; weekly multiplier and t-statistic), with last round's weekly multiplier
beside it:

| window | 14 d | 21 d | 28 d | 35 d | 42 d | 49 d | 56 d | 70 d | 84 d |
|---|---|---|---|---|---|---|---|---|---|
| weekly × | 1.0389 | 0.9673 | 0.9898 | 0.9950 | 0.9976 | 0.9867 | 0.9827 | 0.9939 | 1.0022 |
| t | +0.38 | −0.70 | −0.27 | −0.19 | −0.13 | −0.88 | −1.39 | −0.70 | +0.32 |
| *(round 12-08)* | *0.9789* | *0.9993* | *1.0011* | *1.0015* | *0.9852* | *0.9803* | *0.9848* | *0.9958* | *1.0024* |

**Not one window from 14 to 84 days reaches |t| = 1.4**, and the signs alternate. OLS on log
weekly totals (block F) says the same: ×0.954 over 3 weeks, ×0.993 over 4, ×0.997 over 5,
×1.000 over 6, ×0.990 over 7, ×0.985 over 8, ×0.996 over 10, ×1.003 over 12. The honest
reading is unchanged for the sixth round running: **this is a flat series with noise.**

The shipped central growth is the weighted blend of the seven fits, then shrunk 54 % toward
pure persistence (§4.1): **r₀ = −0.00044473/day = ×0.99689 per week**. That is a **0.31 %
weekly decline, damped** — smaller than last round's 0.46 % — and **the model re-aimed itself
from the data; the one parameter that moved (0.55 → 0.54) is the backtest's own
zero-crossing, not a view.**

### 3.3 Deaths: last round's excursion did not revert — and that is the whole story

**The reading.** The weekly d/c ran **0.4950 → 0.6273 → 0.5885** over the last three weeks.
Against the eight-week baseline that now ends at the anchor (mean 0.52898, sd 0.04895,
block M) the single anchor week is z = **+1.22** — unremarkable — while the **fortnight** is
0.6079 at z = **+3.26**.

**This is the exact mirror image of last round**, when the one-week z was +3.94 and the
fortnight z only +1.42, and the distinction decides how much to carry. Block O, measured on
136 grid points of this series:

| excursion scale | threshold | n | mean persistence into the next period | median |
|---|---|---|---|---|
| one week | \|z\| ≥ 1.0 | 49 | 0.51 | 0.50 |
| one week | \|z\| ≥ 2.0 | 14 | **0.39** | 0.58 |
| fortnight | \|z\| ≥ 1.0 | 46 | 0.77 | 0.75 |
| fortnight | \|z\| ≥ 1.5 | 11 | 0.89 | 0.90 |
| fortnight | \|z\| ≥ 2.0 | 5 | **1.06** | **1.30** |

A one-week spike mostly washes out; a fortnight-scale one does not. **Last round the model
carried about 45 % of the excursion because it was the one-week kind. It has turned out to be
the fortnight kind, and the estimator re-aimed itself without any parameter change: rho moved
0.5765 → 0.5837.**

**The trailing ladder is no longer monotone, and the 14-day window is now the top of it**
(block H):

| window | 7 d | 14 d | 21 d | 28 d | 35 d | 42 d | 56 d | 70 d |
|---|---|---|---|---|---|---|---|---|
| d/c | 0.5885 | **0.6076** | 0.5673 | 0.5616 | 0.5568 | 0.5450 | 0.5425 | 0.5324 |

That matters for §4.2a: the smoothed death-level set now sits **below** both short windows,
where last round it sat below only the 7-day one.

**It is not a one-day artefact.** The last 14 daily death increments (11-29 → 12-12) are
26, 40, 40, 47, 49, 31, 43, 52, 32, 29, 50, 50, 30, 23 — a maximum of **52** against a
trailing mean of **38.71**, i.e. ×1.34. The 2026-07-22 bulk step was ×5.86 of its own
trailing median, which is what an artefact actually looks like.

**The province picture agrees with the series again, and the mix shift has continued.**
ECDC's cut of 2026-12-10 (data to 12-08) against the cut of 2026-12-03 (data to 12-01) gives
a clean seven-day province interval:

| province | cases added 12-01 → 12-08 | deaths added | d/c on the interval | share of new cases |
|---|---|---|---|---|
| Ituri | 8 491 − 8 320 = **171** | 4 032 − 3 932 = **100** | 0.585 | 36.2 % |
| Nord-Kivu | 3 716 − 3 431 = **285** | 2 116 − 1 941 = **175** | **0.614** | **60.4 %** |
| Haut-Uélé | 601 − 586 = **15** | 252 − 245 = **7** | 0.467 | 3.2 % |
| Tshopo | 120 − 119 = **1** | 38 − 37 = **1** | — | 0.2 % |
| **total** | **472** | **283** | **0.5996** | 100 % |

(472 and 283 are exactly 12 956 − 12 484 and 6 445 − 6 162, so the province rows close
against the in-repo series.) **Nord-Kivu now supplies 60.4 % of new confirmed cases at a d/c
of 0.614, against Ituri's 0.585**, where a week earlier it was 54.0 % at 0.648 against
Ituri's 0.494. Two things moved in opposite directions and the mix won: **Nord-Kivu's share
rose again (54.0 % → 60.4 %) while its own ratio eased (0.648 → 0.614), and Ituri's own ratio
rose sharply (0.494 → 0.585) while its case count fell (180 → 171)**. The national interval
ratio went 0.557 → 0.600. Sizing the mix as (1−s)·0.585 + s·0.614 at s = 0.604 gives
**0.6025** against the interval's actual **0.5996** — the two provinces' own rates and their
mix account for the national level almost exactly, with no residual to attribute to a
reconciliation. The mix arithmetic and the national series point the same way.

**This agreement is used for the SIGN of the ratio drift and never for its SIZE** (§4.2b).
One week-boundary difference is recorded rather than smoothed over: ECDC's seven-day national
increment to 12-08 is d/c **0.5996**, while the series' own seven days to 12-12 is **0.5885**.
The two windows overlap by three days and differ by about 2 %. Splitting the series' own last
seven days shows why, and shows the elevation is not fading: 12-06…12-08 ran 198 cases and
113 deaths (d/c 0.570) and **12-09…12-12 ran 254 cases and 153 deaths (d/c 0.602)**. The last
four reported days are the *higher* half of the anchor week.

### 3.4 Dispersion — cases steady, deaths roughly twice as ragged as a round ago

Daily-increment negative-binomial dispersion over trailing windows (block G), with last
round beside it:

| window | 14 d | 21 d | 28 d | 42 d | 56 d |
|---|---|---|---|---|---|
| cases k | 35.1 | 52.0 | 25.6 | 32.3 | 29.7 |
| *(round 12-08)* | *61.5* | *22.8* | *29.0* | *29.9* | *29.8* |
| deaths k | 24.1 | 29.1 | 30.6 | 34.1 | **49.0** |
| *(round 12-08)* | *52.8* | *47.5* | *65.2* | *62.4* | *71.0* |

`K_DAY_CASES` moves **29 → 30** and `K_DAY_DEATHS` **62 → 34**, both the middle of the stable
28/42/56-day cluster (29.7 and 34.1). The death reading has roughly halved: at a mean of
38.0 deaths/day the observed daily variance is 72.7–81.1, which k = 34 reproduces (38 + 38²/34
= 80.5) and k = 62 does not (61.3). **Both are measured, not chosen** (§4.3) — and §4.3 also
records that the death one is immaterial to the published bands.

### 3.5 Reporting artefacts checked

* **Backlog dumps.** One bulk reclassification in the whole record: 2026-07-22 posted +369
  cases and +236 deaths against a trailing median of 63/day (×5.86). (Three much smaller
  early steps, 2026-05-28/29 and 06-04, are at 8–23/day base rates and are not treated as
  dumps.) It stays in the cumulative anchor — the anchor is the *reported* figure — but is
  excluded from every level, growth, ratio and dispersion estimate here and at every backtest
  origin. **143 dump-free days have now followed.** A forward hazard is still carried (§4.3);
  ECDC's standing note that DRC figures are "under continuous review and harmonisation" is
  the live reason to keep it rather than retire it.
* **Is the death rise an artefact?** Checked again and the check comes back negative on every
  available test: no single-day step (max 50 against a 38.0 mean), a smooth two-week
  elevation rather than a spike, and an independent province decomposition that attributes it
  to a mix shift toward Nord-Kivu **plus** a rise in Ituri's own ratio. It is therefore
  modelled as signal (§4.2), not excluded. **If a later harmonisation reveals a
  reconciliation, the death medians here will be too high — that risk is in the bands, which
  at +1 run 191–473 against a median of 302.**
* **Gaps.** 11 missing dates in 213 days; **only one since 2026-09-01** (2026-11-02, a
  whole-row gap the cumulative ledger spans as a single 2-day interval). **No metric-level
  blanks remain.** All four horizon dates are Sundays, and **all 12 Sundays in the last 90
  days carry both metrics**, so the missed-report probability stays low (§4.3).
* **Right-truncation.** None at the anchor: the series' last row carries both metrics.
* **Testing scale-up.** No step change. Health zones stayed at **69 of 178** across three
  consecutive ECDC cuts (11-24, 12-01, 12-08). Contact follow-up moved 81.2 % → **81.6 %**,
  inside the band it has oscillated in all autumn (86.0 % at 11-03, 69.8 % at 11-07, 83.1 %
  at 11-14, 85.1 % at 11-24). **Neither is a change in ascertainment large enough to bend the
  reported curve inside four weeks**, and neither is built in.
* **A documented access/reporting disruption, which is new.** WHO (via Al Jazeera/Reuters,
  2026-12-08) reports 18 health facilities closed in the Nizi area of Ituri, about 80 % of
  that population displaced, supply movement blocked for about two weeks, and mobile-network
  connectivity problems constraining surveillance. **This cuts both ways for REPORTED counts**
  — it can suppress ascertainment in Ituri while WHO simultaneously expects a conflict-driven
  resurgence — so it is put into the persistent-shift width term and the holiday/disruption
  window shock (§4.3, §4.5) and **not** into the median.
* **Revisions.** The revision check (block N) finds no retrospective edits to previously
  published rows: six probe dates spanning 10-04 → 10-31 all still carry the values earlier
  rounds recorded.
* **Day of week.** `+1` is eight days and covers Sunday twice; factor 1.0136 / 0.9931
  (block K). No correction (§2).

---

## 4. Method, and every judgment call in it

One model generates all 16 rows. Daily log-intensity paths are simulated forward from the
anchor; each path accumulates its own increments, so `cumulative` is built **on the path**
and quantiles are never added across horizons. 200 000 paths, seed 20261215.

Per path: a shared level draw, a Student-t(5) growth-rate draw damped weekly, a daily random
walk on log intensity, one shared persistent regime step, a per-window reporting shock shared
by the two metrics, negative-binomial counting noise, a death ratio that drifts and jitters
around rho, a missed-report mechanism on each horizon date, and a bulk-reclassification
hazard.

### 4.1 Central level and growth — the arithmetic

**Growth.** Seven interval-censored QP fits, weighted {14:0.12, 21:0.12, 28:0.12, 35:0.16,
42:0.16, 49:0.16, 56:0.16} (the spread of windows *is* the robustness device — no single
window is treated as the answer; 7- and 10-day windows are excluded because off seven points
they read within-week shape, not a trend — this round ×0.733/week at 14 intervals):

```
r_fit = 0.12(+0.0054507) + 0.12(−0.0047524) + 0.12(−0.0014708)
      + 0.16(−0.0007107) + 0.16(−0.0003462) + 0.16(−0.0019135) + 0.16(−0.0024928)
      = 0.12(−0.0007725) + 0.16(−0.0054632)
      = −0.00009270 − 0.00087411
      = −0.00096681 / day   (×0.99326 per week)
```

Shrunk toward naive persistence with `GROWTH_PERSISTENCE_WEIGHT = 0.54`:

```
r0 = (1 − 0.54) × (−0.00096681) = −0.00044473 / day   (×0.99689 per week)
```

*Judgment call — persistence weight 0.55 → 0.54.* **The same rule as every previous round:**
the case-bias zero-crossing of the rolling-origin backtest in this round's frame (23 origins,
`REPORT_LAG = 3`): bias −0.0584 at w = 0, −0.0261 at 0.30, −0.0096 at 0.45,
**−0.0041 at 0.50, +0.0011 at 0.55**, +0.0067 at 0.60, +0.0174 at 0.70, +0.0499 at w = 1.0.
**The crossing is at 0.539.** *The counter-evidence is published rather than hidden:* case
MAE improves monotonically with w (0.2017 at 0.50, 0.2001 at 0.55, 0.1866 at w = 1.0), i.e.
MAE alone would want pure persistence; bias is the statistic this rule uses, as at every
previous round. The move is worth about **0.1 %** on the `+4` weekly total — it is reported
because the rule is the rule, not because it changes anything.

Applied forward, the rate is damped at `DAMP = 0.85` per week, **symmetrically** — a drawn
rebound damps too — and the deceleration is applied to the **rate**, never imposed on the
**level**, because the published rolling-origin evaluation of this outbreak found the
saturating Gompertz the worst-calibrated candidate at every horizon.

**Level.** Trailing-window mean daily rates, each re-centred from its own midpoint to the
anchor by exp(r₀ · W/2), then averaged with `LEVEL_WINDOW_WEIGHTS = {7:0.50, 14:0.30,
21:0.20}`:

| W | raw rate/day | re-centre ×exp(r₀·W/2) | re-centred | weight | contribution |
|---|---|---|---|---|---|
| 7 | 64.57143 | 0.9984447 | 64.47099 | 0.50 | 32.23550 |
| 14 | 63.71429 | 0.9968917 | 63.51625 | 0.30 | 19.05488 |
| 21 | 66.14286 | 0.9953412 | 65.83468 | 0.20 | 13.16694 |
| | | | | | **L₀ = 64.45732 /day** |

L₀ = 64.45732/day = **451.20 cases/week** = **515.66 over the eight-day `+1` window**.

*Judgment call — level set held, and this round it is immaterial.* The candidate sets span
`L0_raw` 63.71–64.98, a **2.0 %** spread (last round 6.5 %), and the end-to-end effect is
visible but tiny: in 60 000-path re-runs the `+4` cumulative case median is **15 116**
(7-only), **15 116** (shipped), **15 121** (equal-4) and **15 087** (14-only) — a span of
**0.2 %** (`numbers_trace_2026-12-15.json` §7; the shipped 200 000-path figure is 15 112).
The all-origin backtest separates the whole column by 0.002 of case bias and 4 % of MAE
(PART D). **There is nothing to decide, and the round's level choice is therefore not a
source of risk.**

**Deterministic central path** (`numbers_trace_2026-12-15.json` §2). With drift(k) =
r₀ · Σⱼ₌₁..ₖ 0.85^((j−1)/7) and mean daily intensity L₀·exp(drift):

| horizon | days | mean rate/day | deterministic `new` cases | simulated median |
|---|---|---|---|---|
| +1 | 8 | 64.3351 | 514.68 | **515** |
| +2 | 7 | 64.1553 | 449.09 | **449** |
| +3 | 7 | 64.0142 | 448.10 | **451** |
| +4 | 7 | 63.8945 | 447.26 | **455** |

The simulated medians exceed their deterministic centres by 0.1 % (+1), 0.0 % (+2), 0.6 %
(+3) and 1.7 % (+4) — the right-skew of the multiplicative shocks compounding with horizon,
plus the missed-report mechanism conserving counts forward out of `+2`/`+3` (whose horizon
dates carry the doubled holiday miss probability) into `+4`. **Nothing is added by hand;
every deviation is mechanical.**

### 4.2 The death ratio — this round's central decision

`DEATH_LEVEL_MODE = "direct"`: rho is the quotient of the weighted trailing **death** rate
and the weighted trailing **case** rate over the *same* window set, so the re-centring
factor cancels exactly.

```
DEATH_LEVEL_WINDOW_WEIGHTS = {7:.35, 14:.30, 21:.20, 28:.15}   (held)

D0_raw = 0.35(38.00000) + 0.30(38.71429) + 0.20(37.52381) + 0.15(36.78571)
       = 13.30000 + 11.61429 + 7.50476 + 5.51786 = 37.93691 deaths/day
L0_raw = 0.35(64.57143) + 0.30(63.71429) + 0.20(66.14286) + 0.15(65.50000)
       = 22.60000 + 19.11429 + 13.22857 + 9.82500 = 64.76786 cases/day
rho_short = 37.93691 / 64.76786 = 0.585737
rho_long  = 42-day aggregate ratio = 1495 / 2743 = 0.545024
rho       = 0.95 × 0.585737 + 0.05 × 0.545024 = 0.583701
central death rate = 0.583701 × 64.45732 = 37.624/day = 263.37/week
```

#### (a) The level — the choice has become much less consequential

The two measurements still disagree in the same directions, but **the live spread has
collapsed from 12.8 % to 4.6 %**:

| death-level set | live rho | whole-model death bias / MAE | direct 1-wk ratio MAE (at its own best s) |
|---|---|---|---|
| {7:1.0}, s = 0.05 | 0.5863 | **+0.0067 / 0.2486** | 0.03600 |
| {7:.4,14:.35,21:.25}, s = 0.05 | 0.5874 | +0.0115 / 0.2562 | 0.03340 |
| **{7:.35,.30,.20,.15}, s = 0.05 — shipped** | **0.5837** | **+0.0142 / 0.2588** | **≈0.0330** |
| {7:.35,…,28:.15}, s = 0.00 | 0.5857 | +0.0122 / 0.2570 | ≈0.0330 |
| equal-4, s = 0.05 | 0.5792 | +0.0169 / 0.2620 | 0.03286 |
| {14:1.0}, s = 0.05 | 0.6045 | +0.0136 / 0.2599 | **0.03312** |

(`numbers_backtest_2026-12-15.json` A4/A5; `numbers_confirm_2026-12-15.json` C1;
`numbers_rhocheck_2026-12-15.json` A.)

* The **whole-model rolling origin prefers recency** — {7:1.0} is best on both death bias
  (+0.0067) and death MAE (0.2486), a 5 % MAE spread end to end.
* The **direct ratio-prediction measurement prefers smoothing** — {7:1.0} is worst at 0.03600
  even at its own best shrinkage (s = 0.5), against 0.0329–0.0334 for every smoothed set; the
  4-week figures rank the same way (0.02892 against 0.0250–0.0270).

The direct measurement isolates the question actually being decided, so the smoothed set
wins — as it has at every previous round. **The price runs the other way from last round and
is stated rather than hidden:** the 14-day window is now the *highest* reading (0.6076), so
the shipped set sits **below** both short windows. If the fortnight ratio is the true level,
this set under-forecasts deaths by about **4 %**, i.e. ~11 deaths at `+1`; §6.5 places that
alternative at the 51st–55th percentile of the shipped death distribution, i.e. comfortably
inside the 50 % band.

`RHO_SHRINK_LONG` is held at **0.05**. Both measurements want it near zero: the whole-model
death bias is monotone in it (+0.0122 at s = 0, +0.0142 at 0.05, +0.0182 at 0.15, +0.0551 at
s = 1; backtest PART A5) and rhocheck's optimum is s = 0.0 for every smoothed set. A token
0.05 is kept as a four-week stabiliser against exactly the kind of one-week excursion the
series printed on 2026-12-05; it moves rho 0.5857 → 0.5837, i.e. **0.35 %**, about one death
a week at `+1`.

#### (b) The drift — `RHO_BETA` +0.008 → +0.012

`rho` drifts multiplicatively through the window at `RHO_BETA` per week, with fat-tailed
noise on the slope. **Every direct measurement of the death-minus-case growth differential is
positive for the second round running, and the medium-window ones are significant**
(`numbers_rhodrift_2026-12-15.json` A):

| measurement | 6 wk | 8 wk | 10 wk | 12 wk | 14 wk | 18 wk |
|---|---|---|---|---|---|---|
| OLS on log weekly d/c, weekly × | 1.0388 | 1.0177 | **1.0181** | **1.0174** | **1.0143** | 1.0054 |
| t | +2.09 | +1.44 | **+2.24** | **+2.81** | **+3.03** | +1.41 |
| *(round 12-08, same measurement)* | *1.0289* | *1.0204* | *1.0208 (t 2.47)* | *1.0156 (t 2.54)* | *1.0128 (t 2.76)* | *1.0017* |

and the `GROWTH_WINDOW_WEIGHTS`-weighted QP death-minus-case differential is
**+0.003352/day = ×1.0237/week**.

The whole-model sweep gives the usual tension, and **+0.012 is placed essentially at the
midpoint of the two crossings and below every medium-window direct measurement**:

| RHO_BETA | −0.002 | +0.004 | +0.008 | +0.010 | +0.012 | +0.016 |
|---|---|---|---|---|---|---|
| all-origin death bias (23 origins) | +0.0503 | +0.0347 | +0.0249 | +0.0197 | **+0.0145** | +0.0045 |
| plateau-origin death bias (13 origins from 09-08) | +0.0227 | +0.0074 | −0.0026 | — | **−0.0124** | −0.0222 |

All-origin crossing **+0.0162**; 13-origin plateau crossing **≈ +0.0067**; midpoint
**+0.0115**. At `+4` the parameter is worth **×(1 + 0.012 × 4.143) = 1.0497**, about
**13 deaths** in that week.

*The counter-evidence, published not hidden.* On the **10 origins from 2026-09-29** — the flat
stretch itself — the death bias at +0.012 is still **+0.061**, but the case bias on the same
subset is **+0.034**, so the death-specific excess there is **+0.027** and that subset would
want more drift, not less. The three readings of the death-specific excess at +0.012 are
+0.027 (10-origin plateau), **+0.014** (all 23 origins) and +0.010 (13-origin plateau) — all
positive, which is why the parameter rose, and all small, which is why it did not rise
further. *The province arithmetic of §3.3 is used only to keep the sign positive, never to
size it.*

#### (c) `RHO_ADJ` stays at 1.000

A LEVEL correction was re-built and re-scored (`numbers_rhodrift_2026-12-15.json` D):
`RHO_ADJ` 1.02 buys 0.020 of all-origin death bias, about the same as the drift change. It is
again **not** used, because the evidence describes a **trend** in d/c — six consecutive
positive OLS slopes, three of them significant, and a province mix that keeps shifting — not
a level offset, and the drift parameter keeps the correction proportional to horizon.

### 4.3 Widths, and why they are still not trimmed

| term | value | what it is, and what moved |
|---|---|---|
| `LEVEL_LOGSD` | 0.065 | anchor-level uncertainty, shared across windows **and** metrics. Held. |
| `REGIME_SHIFT_SD` | **0.095 → 0.105** | one persistent step per path, shared — the **across-horizon dependence** term, which widens `cumulative` without touching per-window `new`. Two reasons: cases cumulative cov90 was 0.88 against a 0.90 target and 0.105 lifts it to **0.90** with `new` cov50 unchanged (widthcheck PART D, backtest PART F) — a weak gradient, 0.3 SE at 23 origins, but it is the binding constraint and the sign is right; and WHO's 2026-12-07/08 statement that conflict is expected to drive a resurgence in previously-controlled areas, with facilities closed and supply blocked, is **precisely a persistent-shift risk in either direction**. Quadrature total with `LEVEL_LOGSD`: **0.1235** (was 0.115). |
| `GROWTH_SD` / `GROWTH_DF` | 0.021 / t(5) | compounding growth spread. Held; backtest PART C shows 0.020 → 0.030 moving case `new` cov50 0.63 → 0.76 **and** cumulative cov90 0.88/0.90 → 0.95/0.93, i.e. the two targets pull opposite ways and 0.021 is the standing compromise. |
| `RW_SD` | 0.0145 | daily random walk. Held. |
| `WIN_SHOCK_SD` | 0.122 | per-window reporting shock, shared by the two metrics, independent across windows. Held: the backtest runs in the bridge frame and says `+1` is the best-calibrated horizon there (case `new` cov50 **0.57** / cov90 **0.91** at +1 against 0.77 / 0.95 at +2); on the PART C grid at `GROWTH_SD` 0.020, raising WIN 0.12 → 0.14 → 0.16 pushes case `new` cov50 0.63 → 0.65 → 0.70 and death cov50 0.60 → 0.63 → 0.63, away from the 0.50 target. |
| `K_DAY_CASES` | **29 → 30** | **Measured** (§3.4): middle of the stable 28/42/56-day cluster (25.6/32.3/29.7). Worth ~0.1 % of any band. |
| `K_DAY_DEATHS` | **62 → 34** | **Measured**: middle of 30.6/34.1/49.0; reproduces the observed daily death variance, where 62 does not. **Honest note: it is immaterial to the published bands.** widthcheck PART A: kD 62 / 49 / 40 / 34 / 28 all give death `new` cov50 0.60–0.62, cov90 0.94, and death bias within 0.001, because deaths in this model inherit the case counting noise and the ratio noise as well and those dominate. The measurement is taken anyway, because it is a measurement. |
| `RHO_EPS_SD` | 0.075 | **Re-measured and unchanged**: the residual log-sd of the weekly d/c series about its own fitted trend is 0.0760 (6 wk), 0.0790 (8), 0.0728 (10), 0.0736 (12), 0.0708 (14), 0.0843 (18) — middle 0.0748. |
| `RHO_EPS_DF` | 4 | fat upper tail on the per-window ratio noise; repairs the death PIT's decile-10 bulge without widening the middle. Held. |
| `RHO_SLOPE_SD` | 0.050 | the **death-specific compounding** width, which acts on death cumulative and nowhere else. **Held**: deaths cumulative cov90 has come back to target (0.90 overall; 0.91/0.91/0.90/0.85 by horizon) after last round's lift, and widthcheck PART B shows 0.058 would push death `new` cov50 to 0.63, further from the 0.50 target. |
| `RHO_MIN` / `RHO_MAX` | 0.25 / **0.80 → 0.85 → 0.95** | **Guards, not a forecast.** With rho at 0.5837 drifting up at 1.2 %/week, the simulated ratio path's 95th percentile reaches **0.8365** at `+4` (trace §4), so the 0.85 clip would have bitten **4.25 % of draws at +4** — inside the published 90 % interval — instead of only catching runaway draws. At 0.95 the clip fractions are **0.14 / 0.23 / 0.55 / 1.29 %**. The effect on the file is small and is stated: the `+4` death `hi90` moves 623 → **627** (+0.6 %). Binds on no backtest origin (rho was 0.50–0.55 throughout). |
| `MISS_PROB` / `MISS_2DAY_SHARE` | 0.05 / 0.25 | missed horizon-date sitrep; conserves counts into the next window. Held (11 gaps in 213 days, one since 2026-09-01, all 12 recent Sundays complete). |
| `DUMP_*` | 0.004/day, median 250, logsd 0.55, death share 0.60 | bulk-reclassification hazard, one event in 213 days, 143 dump-free days since. Held. |

**Why the bands are not trimmed, for the fifth round running.** `new` cov50 runs **0.66**
(cases) / **0.62** (deaths) against a 0.50 target in the backtest, and **0.69 / 0.64** over
70 closed windows of the shipped record (§6.3). Taken at n = 86 that looks like ~3 SE. **It
is not 86 independent tests.** The four horizons of one origin share the same level draw, the
same regime draw and the same realised weeks, so the honest denominator for a coverage
statistic is the **23 origins**: SE = √(.25/23) = **0.104**, and case cov50 0.66 is **1.5 SE**
from target, death cov50 0.62 is **1.2 SE**, cov90 0.94 is **0.6 SE** (SE 0.063). Meanwhile
**both cumulative cov90 readings are exactly at target** (0.90 / 0.90) and they are the
binding constraint. `numbers_confirm_2026-12-15.json` C2 shows exactly what a uniform trim
costs: scaling the four width terms by 0.85 does put `new` cov50 near target (**0.56 /
0.55**) but drives cumulative cov90 to **0.87 / 0.87** — a clear mis-calibration where the
task's own output includes cumulative rows. `REGIME_DF` (a Student-t shared regime step) was
re-tested at df 4 and sd 0.105/0.125 and again changed `new` cov50 by ≤ 0.01 and cumulative
cov90 by 0.00, so it stays off. Calibrating instead to the ten plateau origins (cov50
0.94/0.88, cov90 1.00/1.00) would mean roughly halving the widths. That is refused: the only
published forward-looking assessment of this outbreak (CDC CFA, still dated 2026-11-02 at
this cutoff) rates a very large sustained outbreak the most likely course through January
2027, and WHO warned on 2026-12-07/08 that armed conflict is expected to drive a resurgence
in areas previously under control.

### 4.4 Dependence between horizons

The four windows are **not** independent, and the CSV's cumulative rows depend on exactly how
dependent they are. Each path draws, **once**, a level multiplier (`LEVEL_LOGSD` 0.065), a
growth rate (`GROWTH_SD` 0.021, t(5), damped at 0.85/week) and a regime step
(`REGIME_SHIFT_SD` 0.105) that apply to **all four windows and both metrics**; on top of that
each window draws its **own** reporting shock (`WIN_SHOCK_SD` 0.122, raised in quadrature to
0.1300 on +2/+3/+4, shared by the two metrics within a window), its own counting noise and
its own ratio noise. The shared block has quadrature sd √(0.065² + 0.105²) = **0.1235**,
which is what the cumulative bands see; the per-window block averages away across four
windows, which is why `cumulative` is relatively much tighter than `new`.

The dependence this produces is measured on the simulated paths
(`numbers_trace_2026-12-15.json` §2, Spearman rank correlation of `new` cases):

| | +1 | +2 | +3 | +4 |
|---|---|---|---|---|
| **+1** | 1.00 | 0.46 | 0.47 | 0.47 |
| **+2** | 0.46 | 1.00 | 0.62 | 0.67 |
| **+3** | 0.47 | 0.62 | 1.00 | 0.73 |
| **+4** | 0.47 | 0.67 | 0.73 | 1.00 |

`+1` is less correlated with the rest (≈ 0.47) than +2…+4 are with each other (0.62–0.73)
because it is the one window whose length differs and whose own reporting shock is a larger
share of its total; the later windows additionally share the accumulated growth draw, which
is why the correlation rises with separation among them. Cases and deaths within the same
window correlate **0.80 / 0.85 / 0.86 / 0.86** — they come out of the same sitrep and share
its shock, and the rise with horizon is the growth draw again.
**Cumulative is accumulated on each path**, so no quantile is ever added to another.

### 4.5 The year-end and the access disruption — a declared judgment call, deliberately small

Christmas sits inside `+2` (2026-12-21 → 12-27), New Year inside `+3` (12-28 → 2027-01-03),
and `+4` (01-04 → 01-10) is the first week after the holiday. **The series begins 2026-05-14
and contains no previous year-end**, so there is **no in-repo evidence with which to size a
holiday effect**, and none is invented. Three named parameters:

* `HOLIDAY_FROM 2026-12-24` / `HOLIDAY_TO 2027-01-04` with `HOLIDAY_MISS_PROB = 0.10`
  (against `MISS_PROB` 0.05 on an ordinary Sunday) — a doubled chance that the horizon-date
  sitrep is missing, on **+2 and +3 only**. **The mechanism conserves counts**: whatever one
  window loses, the next one gains, which is why the `+4` simulated median sits 1.7 % above
  its own deterministic centre (§4.1).
* `HOLIDAY_SHOCK_TO 2027-01-10` with `HOLIDAY_WIN_SHOCK_EXTRA = 0.045` — the per-window
  reporting shock extra runs **one week longer** than the missed-sitrep doubling, so the
  post-holiday **catch-up week `+4`** carries it too: a catch-up week is as irregular as the
  weeks it catches up for. √(0.122² + 0.045²) = **0.1300**, i.e. **+6.6 %** of band width at
  +2, +3 and +4. It rose from 0.030 because two windows now sit inside the holiday instead of
  one, and because the WHO-reported closure of 18 health facilities, two-week supply blockage
  and connectivity problems in Ituri are a reporting-schedule risk on top of the calendar one.

**No holiday or disruption effect is put into the LEVEL.** The medians are not moved down for
Christmas, New Year or the conflict, because nothing measurable says which way they should
move: a reporting slowdown would be *made up* inside the same four-week window on most
plausible schedules (and the missed-report mechanism already represents that), while WHO
expects the conflict to *raise* true incidence in previously-controlled areas and the same
disruption would *lower* ascertainment. These parameters are **inert at every backtest
origin** (all horizon dates are before 2026-12-24), so **no score anywhere in §6 is affected
by them**; they cannot be calibrated and are not claimed to be. **This is the one place in
this round where the data were too thin for a defensible point estimate, and the response was
to widen, not to guess.**

---

## 5. Interventions inside the forecast window

Assessed, not assumed either way. At the population level the CDC CFA assessment (reviewed
2026-11-02, the newest at this cutoff) records that **no vaccine or therapeutic has been
approved against this virus**, and reports no population-level vaccination campaign against
it; ECDC's event page records a ring/frontline-worker campaign using a vaccine licensed
against a *different* ebolavirus species, begun 2026-08-27 in Kisangani — Tshopo province,
which contributed **1 of the 472** confirmed cases in the latest clean province week (0.2 %).
Nothing in the reported series shows a break attributable to it: the eleven anchor-aligned
weekly case totals from 10-03 to 12-12 sit at 467.5 ± 26.5 with no step.

Non-pharmaceutical response is active and is the reason the plateau is a plateau rather than
a renewed exponential, but it is **already in the fitted growth rate** — it is not added a
second time. Two response indicators are explicitly *not* extrapolated into the median:
health zones affected (69 of 178, flat across three cuts) and contact follow-up (81.6 %,
inside its autumn band). **The one genuinely new intervention-relevant fact this round runs
the other way**: WHO stated on 2026-12-07/08 that escalating armed conflict is expected to
drive a resurgence in areas previously brought under control, that containment is "nearly
impossible" in the affected areas, and that insecurity, transport, connectivity and
displacement are constraining surveillance. Combined with the CDC CFA assessment that a very
large sustained outbreak remains the most likely course through January 2027, that is the
qualitative reason **no turning point is imposed**: nothing in the series or in any source
published at or before the cutoff supports one inside four weeks, so the central path is
flat-to-very-slightly-declining and the possibility of a turn lives in the lower tail (the
`+4` `new`-case 5th percentile of **215** is **53 %** below the median, which is a renewed
decline of roughly 15 %/week sustained for four weeks; §6.5 places that scenario at the 7th
percentile of `+4` cumulative). The matching upside — a conflict-driven re-acceleration of
+10 %/week — sits at the **80th** percentile of `+4` cumulative, so both of WHO's stated
directions are inside the published bands.

---

## 6. Benchmarks, backtest and the prior record

### 6.1 The three series-only baselines, at this anchor

Computed by `nm.baselines()` from the series alone, each scaled to its own window length
(so `+1` is eight days; diag block J):

| baseline | definition | `new` cases +1…+4 | `new` deaths +1…+4 |
|---|---|---|---|
| **B1** | last 7-day total held flat (452 cases, 266 deaths) | 517, 452, 452, 452 | 304, 266, 266, 266 |
| **B2** | week-on-week growth continued | 533, 479, 492, 505 | 291, 246, 237, 228 |
| **B3** | 8-week log-linear trend | 500, 431, 425, 418 | 294, 258, 258, 259 |
| | **shipped medians** | **515, 449, 451, 455** | **302, 266, 270, 273** |

B2 is unstable by construction at a plateau (it compounds a one-week 452/440 = 1.027 case
ratio and a 266/276 = 0.964 death ratio out to four weeks, which is why it reaches 505 cases
and 228 deaths in the same week — an implied d/c of 0.45, below anything the series has
printed since October). The shipped case path sits between B1 and B3 at `+1` and just above
B1 later; the shipped death path sits on B1 at `+1`/`+2` and slightly above it at `+3`/`+4`,
which is the `RHO_BETA` drift and nothing else.

### 6.2 Rolling-origin backtest — 23 origins, this round's exact frame

`numbers_backtest_2026-12-15.py` / `numbers_confirm_2026-12-15.py`, `REPORT_LAG = 3`,
Tuesday origins 2026-06-30 … 2026-12-01; every origin has a **Saturday anchor and an 8-day
`+1`**, matching the live frame.

| | n | bias | MAE | RMSE | cov50 (SE 0.104) | cov90 (SE 0.063) |
|---|---|---|---|---|---|---|
| cases `new` | 86 | **+0.0003** | 0.2004 | 0.2811 | 0.67 | 0.94 |
| deaths `new` | 86 | **+0.0142** | 0.2586 | 0.3549 | 0.62 | 0.94 |
| cases `cumulative` | 86 | +0.0068 | 0.0491 | 0.0833 | 0.59 | **0.90** |
| deaths `cumulative` | 86 | +0.0189 | 0.0730 | 0.1275 | 0.59 | **0.90** |

PIT deciles, cases `new`: [4, 8, 10, 12, 11, 15, 6, 13, 3, 4]; deaths `new`:
[3, 8, 15, 7, 10, 15, 6, 11, 4, 7] — no systematic tail failure either side.
By-horizon case cov50 0.57 / 0.77 / 0.71 / 0.65, cov90 0.91 / 0.95 / 0.95 / 0.95.
**Both cumulative cov90 readings are on target for the first time in five rounds**
(0.88 → 0.90 for cases; 0.90 held for deaths), which is what `REGIME_SHIFT_SD` was moved for.

**Against the baselines on identical points** (confirm C3b, mean log error and MAE of the
median):

| | cases bias | cases MAE | cases RMSE | deaths bias | deaths MAE | deaths RMSE |
|---|---|---|---|---|---|---|
| **SHIPPED** | **+0.0003** | 0.2004 | **0.2811** | **+0.0142** | 0.2586 | 0.3549 |
| B1 | +0.0490 | **0.1919** | 0.2901 | +0.0716 | **0.2447** | **0.3490** |
| B2 | −0.0402 | 0.4498 | 0.7031 | −0.0718 | 0.5158 | 0.8182 |
| B3 | −0.1159 | 0.2501 | 0.3350 | −0.3041 | 0.4457 | 0.5863 |

**This comparison is reported honestly: B1 (flat persistence) has the lower MAE of the
median**, by 4 % on cases and 5 % on deaths, while the shipped model has case bias two orders of
magnitude smaller (+0.0003 against +0.0490), ~**5×** less death bias, and the better case
RMSE. That is the expected trade at a
plateau, and it is also why MAE-of-a-median is the wrong yardstick here: it compares two
*points*, while the object this task ships is a *distribution*.

**So the comparison is also done with a proper score** (confirm **C3c**). The weighted
interval score (Bracher et al. 2021) reduces exactly to the absolute error for a point
forecast, so B1/B2/B3 are scored as the point forecasts they are and the shipped model is
scored on the same 19 quantile levels it publishes. Lower is better; units are counts:

| | cases mean WIS | ratio to shipped | deaths mean WIS | ratio to shipped |
|---|---|---|---|---|
| **SHIPPED** | **89.37** | 1.000 | **57.18** | 1.000 |
| B1 | 99.87 | **1.117** | 65.87 | **1.152** |
| B2 | 503.83 | 5.638 | 305.55 | 5.344 |
| B3 | 163.82 | 1.833 | 190.90 | 3.339 |

**The shipped forecast beats all three baselines on the proper score — B1 by 12 % on cases
and 15 % on deaths, B3 by 83 % / 234 %, B2 by ~5.5×** — which is the sense in which it beats
them: not by guessing the median better than persistence on a flat series, but by saying how
uncertain it is and being right about that.

### 6.3 The prior record — all 20 rounds scored

`numbers_priorcheck_2026-12-15.py`, scoring only windows whose **both** endpoints are
reported dates (140 fully-closed windows: 70 case, 70 death):

| | n | bias | MAE | cov50 | cov90 |
|---|---|---|---|---|---|
| cases `new` | 70 | +0.0079 | 0.169 | 0.69 | 0.96 |
| deaths `new` | 70 | **+0.0428** | 0.185 | 0.64 | 0.96 |
| cases `cumulative` | 70 | −0.0030 | 0.030 | 0.64 | 0.86 |
| deaths `cumulative` | 70 | +0.0020 | 0.033 | 0.59 | 0.89 |
| cases, last 5 rounds | 14 | +0.0014 | 0.058 | 1.00 | 1.00 |
| deaths, last 5 rounds | 14 | **+0.0794** | 0.127 | 0.86 | 1.00 |

**The standing death bias — the shipped record under-predicts deaths, by 4.3 % over the whole
record and 7.9 % over the last five rounds — is the single biggest reason `RHO_BETA` rose
again** (§4.2b). By horizon the death bias grows with horizon (+0.030 at +1, +0.039 at +2,
+0.050 at +3, +0.055 at +4), which is the signature of a drift rather than a level offset and
is why §4.2c again declines `RHO_ADJ`.

### 6.4 The 2026-12-08 round against what has happened since, and what changed because of it

Two things closed this week.

**(i) The window 2026-11-29 → 2026-12-06 closed** (474 cases, 302 deaths reported). Four
rounds had forecast it:

| round | horizon | case median | ratio | death median | ratio | death pctile | in 50 %? |
|---|---|---|---|---|---|---|---|
| 2026-12-01 | +1 | 466 | 1.017 | 243 | **1.243** | 80 | **no** |
| 2026-11-24 | +2 | 436 | 1.087 | 233 | **1.296** | 77 | **no** |
| 2026-11-17 | +3 | 446 | 1.063 | 229 | 1.319 | 74 | yes |
| 2026-11-10 | +4 | 449 | 1.056 | 216 | 1.398 | 74 | yes |

**The case side was close to right; the death side was badly low, and the miss grew with the
horizon at which it was made** — exactly the pattern §6.3 describes.

**(ii) The 2026-12-08 round's `+1` is 7 of its 8 days** (2026-12-06 → 12-13; the series stops
at 12-12), so it is **NOT scored** and is excluded from every aggregate above. Pro-rated to
eight days:

| round | horizon | window | observed (7/8 d) | pro-rated | median | ratio |
|---|---|---|---|---|---|---|
| 2026-12-08 | +1 | 12-05 → 12-13 | 452 cases | 516.6 | **513** | **1.007** |
| 2026-12-08 | +1 | 12-05 → 12-13 | 266 deaths | 304.0 | **297** | **1.024** |

**Last round's death correction worked.** Raising rho from 0.5235 to 0.5765 and `RHO_BETA`
from +0.004 to +0.008 turned a run of 20–35 % death under-predictions into a 2.4 % one. That
is the main evidence that the death-side machinery is now aimed correctly, and it is why this
round's changes to it are incremental rather than structural.

**What changed because of it**, in order of effect on the numbers:

1. **`RHO_BETA` +0.008 → +0.012.** All three direct measurements stayed positive and
   significant, the whole-model crossings both moved up, and the record's death bias still
   grows with horizon (§4.2b, §6.3).
2. **The rho level rose from 0.5765 to 0.5837 on its own** — no parameter change; the
   estimator read the second elevated week. The *decision* this round was whether to damp it,
   and block O's fortnight-persistence reading (1.06/1.30 at |z| ≥ 2.0) says no.
3. **`REGIME_SHIFT_SD` 0.095 → 0.105** — cumulative cov90 was the one reading under target and
   WHO's conflict warning is a persistent-shift risk (§4.3).
4. **`RHO_MAX` 0.85 → 0.95** — the guard had started to bite inside the published interval.
5. **`K_DAY_DEATHS` 62 → 34, `K_DAY_CASES` 29 → 30, `GROWTH_PERSISTENCE_WEIGHT` 0.55 → 0.54**
   — re-measured, not chosen; the first is immaterial, the third worth 0.1 %.
6. **The holiday window moved to +2/+3 and its shock term was extended to +4** (§4.5).

**On the shared horizon dates** (the like-for-like comparison; `numbers_trace_2026-12-15.json`
§5):

| | 2026-12-20 | 2026-12-27 | 2027-01-03 |
|---|---|---|---|
| cases `cumulative` prev → now | 13 731 → **13 725** (×0.9996) | 14 188 → **14 182** (×0.9996) | 14 647 → **14 646** (×0.9999) |
| deaths `cumulative` prev → now | 6 898 → **6 900** (×1.0003) | 7 166 → **7 173** (×1.0010) | 7 436 → **7 452** (×1.0022) |

**The cumulative paths are essentially unchanged** — the anchor week came in almost exactly
where last round's path put it (observed 452 cases against an implied ~451 for the seven days
to 12-12, and 266 deaths against ~260). The small upward tilt on deaths is the larger
`RHO_BETA`. The `new` rows on the shared dates are not directly comparable at `+1` because the
window shifted by a week, but **both rounds' `+1` windows are 8 days**, so 513 → 515 cases
and 297 → 302 deaths is a like-for-like reading of the one-week change.

### 6.5 Where the shipped path sits among the alternatives

`numbers_trace_2026-12-15.json` §6, every scenario factor **computed live from the series**:

* **Cases.** The shipped median path (515/449/451/455) sits at the **50th percentile** by
  construction. A flat-persistence path (×1.0000) lands at the 48th–51st; the 12-week weekly
  regression (×1.0032) at the 49th–52nd; the 14-day QP fit (×1.0389) at the 59th–64th; the
  21-day QP fit (×0.9673) at the 37th–44th; a renewed −15 %/week decline at the **7th**
  percentile of `+4` cumulative; a +10 %/week re-acceleration at the **80th**. **The bands
  contain every trend reading the series supports, in both directions, and both directions
  WHO named.**
* **Deaths.** Applying the fortnight ratio (0.6076) to the shipped case path gives
  313/273/274/276, which lands at the **51st–55th** percentile of the shipped death
  distribution; the anchor week's own ratio (0.5885) gives 303/264/265/268 at the
  **48th–51st**; the 21-day trailing ratio (0.5673) at the **45th**; the 42-day ratio
  (0.5450) at the **39th–42nd**; last round's shipped rho (0.5765) at the **46th–47th**; the
  cumulative reported CFR (0.4995) at the **28th–36th**; the mean of the last 13 weekly ratios
  (0.5203) at the **32nd–39th**. **The shipped rho is placed so that "the fortnight level
  holds" and "the ratio reverts most of the way to its autumn level" are both inside the 50 %
  band**, which is the correct treatment of a quantity this round still cannot resolve.
* **Implied ratios.** The median window d/c implied by the CSV is **0.590 / 0.596 / 0.602 /
  0.609**, against the 0.5885 just reported and the 0.6076 fortnight. The model is not
  forecasting a new regime; it is forecasting the one that has printed for two weeks, tilted
  up by the measured drift.

---

## 7. The CSV, and how to trace any value in it

`forecasts/numbers/2026-12-15_full.csv` — 16 rows + header, written by
`numbers_forecast_2026-12-15.py`. Every number is a percentile of the 200 000-path joint
predictive distribution; **nothing is typed in.** The post-processing, in order:

1. round to non-negative integers;
2. enforce ascending order within each row (a quantile vector can only tie, never invert,
   after rounding — belt and braces);
3. re-assert `cumulative = anchor + new` at `+1` **at every quantile** (it holds exactly on
   every path before rounding; rounding the two independently could break it by 1);
4. enforce `cumulative ≥ anchor` and non-decreasing across horizons at each quantile.

**How the band widths move across horizons, and why.** Implied log-sd of the predictive
distribution (`numbers_trace_2026-12-15.json` §3):

| | +1 | +2 | +3 | +4 |
|---|---|---|---|---|
| cases `new` | 0.227 | 0.314 | 0.390 | 0.457 |
| cases `cumulative` | 0.009 | 0.016 | 0.026 | 0.038 |
| deaths `new` | 0.276 | 0.365 | 0.447 | 0.524 |
| deaths `cumulative` | 0.012 | 0.022 | 0.034 | 0.049 |

* `new` widens by roughly **0.08 of log-sd per week** because the growth draw compounds, the
  random walk accumulates and the regime step has more time to matter. In 90 %-interval terms
  the case `new` band goes from **357–754** (77 % of the median) at `+1` to **215–967**
  (165 %) at `+4`.
* `new` at `+1` is **wider than a seven-day week would be** on two counts: it is an eight-day
  window, and its length itself is the thing most exposed to a missed sitrep on 2026-12-20.
  The backtest, run in this same frame, says this is right: `+1` is the best-calibrated
  horizon in it (case `new` cov50 0.57, cov90 0.91).
* **Deaths are wider than cases at every horizon** (0.276 vs 0.227 at `+1`; 0.524 vs 0.457 at
  `+4`) because deaths carry the case uncertainty *plus* the ratio's own level, drift and
  per-window noise. The gap widens with horizon because `RHO_SLOPE_SD` compounds.
* `cumulative` is far tighter in relative terms because **87 %** of the `+4` cumulative case
  median (13 210 of 15 112) is the anchor itself, which is known; and because the per-window
  shocks partly average out, leaving the shared level/regime block (quadrature sd 0.1235) as
  the dominant source. That block is 7 % wider than last round's 0.115, which is why the `+4`
  cumulative case 90 % interval runs 14 411–16 309, i.e. **−4.6 % / +7.9 %** around the
  median, against last round's −4.7 % / +8.0 % on an anchor one week earlier.
* `+2`, `+3` and `+4` carry the year-end / disruption shock extra of §4.5, worth **+6.6 %** of
  the per-window shock term; `+2` and `+3` additionally carry the doubled missed-sitrep
  probability, which moves counts forward rather than destroying them.

**Self-check performed** (`numbers_validate_2026-12-15.py`, **1 137 assertions, 0 failures**,
plus an independent re-check of the written file):

* header matches the specification exactly; 16 rows; `country = DRC` on all;
* `metric × type × horizon` is a complete 2 × 2 × 4 grid with no duplicates;
* `forecast_date` 2026-12-15 and `anchor_date` 2026-12-12 on every row, both re-derived from
  the series rather than copied;
* `days_from_anchor` = 8 / 15 / 22 / 29 and `horizon_date` = 2026-12-20 / 12-27 / 2027-01-03 /
  2027-01-10, each a Sunday strictly after the forecast date;
* every value a non-negative integer; `lo90 ≤ lo80 ≤ … ≤ median ≤ … ≤ hi90` in all 16 rows;
* `cumulative` ≥ anchor everywhere and non-decreasing across horizons at **every** quantile;
* `+1` `cumulative` = anchor + `+1` `new` at **every** quantile, both metrics
  (13 567 = 13 210 + 357 … 13 964 = 13 210 + 754; 6 789 = 6 598 + 191 … 7 071 = 6 598 + 473);
* `new` covers the **8-day** bridging interval at `+1` and **7 days** at `+2…+4`.

---

## 8. Key assumptions, and where the data were too thin

1. **The reported series is the target.** Everything here forecasts what the DRC national
   series will *report*. Under-ascertainment is real — ECDC's standing note, the CDC CFA
   assessment and WHO's description of surveillance constraints all say the true outbreak is
   larger — but it is explicitly out of scope.
2. **No turning point is imposed.** Growth is a damped rate, never a saturating curve. The
   possibility of a turn lives in the lower tail, not in the median (§5, §6.5).
3. **The death:case rise is treated as a sustained level plus a measured drift, not an
   excursion.** This is the round's largest judgment call. It rests on block O's finding that
   fortnight-scale d/c excursions persist (1.06 mean / 1.30 median at |z| ≥ 2.0) where
   one-week ones do not (0.39 / 0.58), and on the live reading being a fortnight z of +3.26
   sitting on a one-week z of only +1.22 — the reverse of last round. **If the ratio reverts
   to its autumn level the death medians here are about 7 % high; if the fortnight level is
   the floor and the drift continues they are about 4 % low.** Both land inside the 50 % band
   (§6.5).
4. **The province mix is used for direction only.** The ECDC cuts are not Sunday-aligned with
   the national weeks and are harmonised on their own schedule, so they size nothing.
5. **The year end and the conflict disruption are declared gaps.** The series contains no
   previous year-end and no previous conflict-driven reporting interruption of known size, so
   the holiday/disruption terms are uncertainty-only, uncalibrated and deliberately small
   (§4.5). **This is the one place in this round where the data were too thin for a defensible
   point estimate, and the response was to widen, not to guess.** The named risk is a
   genuinely thinner year-end or conflict-suppressed reporting week that the model does not
   anticipate in the median.
6. **No day-of-week correction** is applied to the 8-day `+1` window, although it covers
   Sunday twice and the raw factor is 1.0136 for cases (§2).
7. **`K_DAY_DEATHS` was halved on a measurement that does not matter.** It is recorded as a
   change for completeness; widthcheck PART A shows it moves no published band materially
   (§4.3). Readers tracing a death band should look at `RHO_EPS_SD`, `RHO_SLOPE_SD`,
   `WIN_SHOCK_SD` and `REGIME_SHIFT_SD` instead.
8. **The two metrics are forecast jointly but reported separately.** Deaths are generated
   from the same paths as cases via rho, so the CSV's four blocks are mutually coherent; no
   cross-metric constraint is imposed on the published quantiles beyond that.
9. **Nothing beyond 29 days.** The published evaluation of this outbreak recommends 21 days
   as the operational maximum; `+4` is 29 days from the anchor and its bands are
   correspondingly wide (case `new` 90 % interval 215–967).
