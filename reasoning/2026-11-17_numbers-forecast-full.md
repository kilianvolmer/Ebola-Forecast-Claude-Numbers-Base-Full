# DRC — reported confirmed case & death numbers forecast
## Round 2026-11-17 (2026 Bundibugyo virus disease outbreak)

**Deliverable** `forecasts/numbers/2026-11-17_full.csv` — 16 rows, `country = DRC`,
`metric ∈ {cases, deaths}`, `type ∈ {new, cumulative}`, `horizon ∈ {+1…+4}`, median plus
central 10 %…90 % intervals.

**Frame** `forecast_date` 2026-11-17 · information cutoff 2026-11-17T00:53Z ·
`anchor_date` **2026-11-14 (Saturday)** · anchors **11 376 confirmed cases / 5 568 confirmed
deaths** · horizons 2026-11-22 (+1, an **8-day** bridge), 2026-11-29 (+2), 2026-12-06 (+3),
2026-12-13 (+4).

**Headline** (medians; `new` first, `cumulative` in brackets)

| | +1 2026-11-22 (8 d) | +2 2026-11-29 | +3 2026-12-06 | +4 2026-12-13 |
|---|---|---|---|---|
| cases `new` | **516** (90 % 358–756) | **449** (270–758) | **446** (234–859) | **445** (205–964) |
| cases `cumulative` | **11 892** (11 734–12 132) | **12 351** (12 052–12 811) | **12 809** (12 325–13 588) | **13 265** (12 561–14 479) |
| deaths `new` | **267** (169–421) | **232** (127–418) | **229** (109–469) | **227** (94–525) |
| deaths `cumulative` | **5 835** (5 737–5 989) | **6 074** (5 898–6 349) | **6 311** (6 038–6 761) | **6 546** (6 156–7 231) |

This forecasts **reported confirmed counts only**. It is not a statement about true
incidence, about under-ascertainment, about where the curve turns, or about spillover.

---

## 1. Sources

### 1.1 In-repo — the only source of current-outbreak figures

| File | What it gives, and what was taken from it |
|---|---|
| `data/processed/DRC_numerical_data_daily.csv` | **The reference series and the only source of every current-outbreak count in this forecast.** 176 rows, `nom = DRC`, 2026-05-14 → **2026-11-14**. Both `national_cumulative_confirmed_cases` and `national_cumulative_confirmed_deaths` are populated on the last row: **11 376 / 5 568**. The anchor, every trailing window, every growth fit, every ratio, every dispersion estimate and every baseline come from this file and nothing else. |
| `data/processed/DRC_numerical_data_daily_metadata.json` | Provenance only. Both metric feeds are sourced from the GitHub mirror `INRB-UMIE/BDBV2026-Data`, `https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/`, each with `latest_date 2026-11-14` and `latest_value` 11 376 / 5 568. Unlike round 2026-11-10, **no INSP-sitrep fallback row was needed this round** — the feed itself reaches the anchor date. |
| `forecasts/numbers/2026-07-28_full.csv` … `2026-11-10_full.csv` (16 files) | The prior rounds of this task. No `prior_forecasts/` mount exists in this session, so these in-repo CSVs **are** the priors. Scored in §6.3. |
| `reasoning/2026-11-10_numbers-forecast-full.md` | The previous round's reasoning — read as a prior, not copied. Its parameter settings are the starting point that §4 then changes where this round's evidence asks for a change. |
| `data/processed/uganda/`, `outdated_INSP_reports.csv`, `README_bdbv2026_mobility_data.md` | Inspected; **not used**. Uganda is a different country (out of frame), the outdated INSP file is superseded by the daily series, and the mobility README carries no counts. |

### 1.2 Web — qualitative, programme and methodological context only, never a count

Every web source below was checked against the in-repo series rather than used in place of
it. All were retrieved 2026-11-17 and all were published at or before the cutoff.

| Source | Date | What was taken, and how it is used |
|---|---|---|
| [ECDC — event page, update list, 2026-EIP-00026](https://www.ecdc.europa.eu/en/public-health-events/2026-eip-00026) | retrieved 2026-11-17 | The update ladder. The newest update at the cutoff is **2026-11-16** (data to 2026-11-14); nothing later existed. The ladder reproduces the in-repo series row-for-row at every recent cut: 10 990/5 354 at 11-08, 11 042/5 387 at 11-09, 11 114/5 433 at 11-10, 11 197/5 471 at 11-11, **11 376/5 568 at 11-14**. **Independent corroboration of the anchor on both metrics.** |
| [ECDC — update of 2026-11-16](https://www.ecdc.europa.eu/en/public-health-events/2026-eip-00026/2026-11-16) | published **2026-11-16**, data to 2026-11-14 | **11 376 confirmed cases / 5 568 deaths — identical to the in-repo anchor.** Eight provinces, **68 of 178 health zones** (67 at the 11-09 update, 67 at 11-01, 66 at 10-18 — slow, steady geographic creep, not acceleration). Province split (cases/deaths): Ituri 7 858/3 715, Nord-Kivu 2 860/1 590, Haut-Uélé 523/223, Tshopo 107/33, Bas-Uélé 13/4, Nord Ubangi 10/1, Sud-Kivu 3/1, Sud Ubangi 2/1 — summing to exactly 11 376/5 568. **Contact follow-up 83.1 %.** "Community transmission is ongoing"; "it is likely that the outbreak in DRC is larger than currently reported"; "gaps in epidemiological information and limited follow-up of contacts"; a "complex context of insecurity and humanitarian challenges". **No trend classification is offered.** Used for §3.3 (the province decomposition of the death ratio) and §5. |
| [ECDC — update of 2026-11-03](https://www.ecdc.europa.eu/en/public-health-events/2026-eip-00026/2026-11-03) | published 2026-11-03, data to 2026-11-01 | Province split at 11-01: Ituri 7 431/3 492, Nord-Kivu 2 518/1 395, Haut-Uélé 467/205, Tshopo 92/27; 67 of 178 zones. Also the note that **314 deaths, all from Ituri, were added in an earlier report and then dropped from later ones**, so death figures "may still change as data is harmonised". Used for §3.3 and for keeping the bulk-reclassification hazard alive in §4.3. |
| [ECDC — update of 2026-10-20](https://www.ecdc.europa.eu/en/public-health-events/2026-eip-00026/2026-10-20) | published 2026-10-20, data to 2026-10-18 | Province split at 10-18: Ituri 6 960/3 217, Nord-Kivu 2 084/1 176; 66 of 178 zones. The third point of the province time series in §3.3. |
| [WHO — event page, 2026-e000253](https://www.who.int/emergencies/emergency-events/item/2026-e000253) | retrieved 2026-11-17 | The DON ladder, used to establish that **DON625 (2026-11-06, data to 2026-11-03) is still the most recent** Disease Outbreak News at the cutoff and that no newer WHO situation report existed. No new WHO figure entered this round. |
| [CDC CFA — scenario assessment, Ebola (Bundibugyo), DRC](https://www.cdc.gov/cfa-qualitative-assessments/php/data-research/eboladrc2026-scenarioassessment.html) | published **2026-11-02**, indicators as of 2026-10-30, counts as of 2026-10-31 | The one **published forward-looking assessment covering this window**. Three qualitative scenarios through January 2027: A rapid control; B multiple persistent clusters, **no clear decline**, roughly stable footprint; C very large sustained outbreak, cases still rising, expanding geography. **C assessed most likely, with moderate confidence; several indicators consistent with B; none of the indicators suggests rapid control within three months.** It also records, at the population level, that **no vaccine or therapeutic with demonstrated effectiveness against Bundibugyo virus** is available — the basis for assuming no pharmaceutical effect on reported counts inside the window (§5). **It gives no quantitative case or death projection for November–December 2026**, so there is no external numeric forecast to compare this CSV against. Its reported totals (10 498/5 107 at 10-31) are close to but not identical with the in-repo series at that date (10 467/5 103 on 10-31) — a cut-date/harmonisation difference, noted and not used. |
| [medRxiv 10.64898/2026.07.28.26359159v1](https://www.medrxiv.org/content/10.64898/2026.07.28.26359159v1.full) | preprint 2026-07-28 | Rolling-origin evaluation of short-term forecast models for **this** outbreak: the naive "recent seven-day mean increment" baseline had the **best point accuracy** for confirmed cases at 7/14/21 days; the saturating **Gompertz curve was the worst-calibrated candidate at every horizon**; 21 days is the recommended operational maximum horizon. **Carried forward from the previous round's documented reading; not re-fetched at this cutoff.** It is used only to justify two method choices — no saturating curve is imposed, and recency matters in the level — both of which this round's own backtest independently reproduces (§6.1, §6.2). |
| [Wikipedia — 2026 Central Africa Ebola epidemic](https://en.wikipedia.org/wiki/2026_Central_Africa_Ebola_epidemic) | retrieved 2026-11-17 | Population-level context only: milestones (10 000 cases 25 Oct, 11 000 cases 8 Nov), security and access constraints (M23 control of Goma and Bukavu, ADF and CODECO violence, attacks on burial teams, displacement, aid cuts, health-worker strikes in July–August), and vaccination scale (**2 007** health and frontline workers given Ervebo as of 2026-09-06 — still the only published count; the Phase 2/3 trial launched 2026-10-23 in Bunia). **Disagreement with the series, recorded as required:** its infobox gives **11 407 cases / 5 572 deaths as of 12 November**, against the in-repo DRC row for 2026-11-12 of **11 254 / 5 505**, and its country table gives 11 254/5 505 "as of 7 November" where the series puts those values on 11-12. The infobox excess (+153 cases) is far larger than the other countries' totals (Kenya 9, Nigeria 1, Uganda 20) can explain, so the page is internally inconsistent on dating. **The in-repo series is the reference; ECDC matches it exactly and Wikipedia does not, so no Wikipedia figure is used for any count.** |

**Safety boundary.** Only population-level surveillance figures, programme-level response
context and forecasting methodology were read or used. No laboratory, diagnostic, sample-
handling, clinical-care, dosing or protocol content was sought, opened, stored or
reproduced; where a source contains such material it was skipped and only the high-level
epidemiological finding was retained (e.g. "no product with demonstrated effectiveness
against this virus is available at scale", which is all §5 needs).

### 1.3 Code — all under `reasoning/code/`, all executed with `python3.13`

| Script | Role | Output |
|---|---|---|
| `numbers_model_2026-11-17.py` | **The model.** Loader, frame rule, estimators, joint simulator, and the three series-only baselines. Every judgment call is a named entry in `PARAMS` with its evidence beside it. Imported *identically* by the generator, the backtest, the sweeps and the confirmation, so what is scored is what ships. | — |
| `numbers_diag_2026-11-17.py` | 21 diagnostic blocks A–Q on the series alone: frame, intervals, rolling and anchor-aligned weekly totals, QP growth fits, weekly regressions, dispersion, trailing rates and ratios, artefact census, baselines, day-of-week, case→death lag, ratio z-scores, revision check, excursion persistence, dip reversion, level-set comparison. | `numbers_diag_2026-11-17.json` |
| `numbers_priorcheck_2026-11-17.py` | Scores all 16 prior rounds of this task against what the series has since reported. A window is scored only when **both** endpoints are reported dates for that metric — no interpolation enters any score. | `numbers_priorcheck_2026-11-17.json` |
| `numbers_rhocheck_2026-11-17.py` | Model-free, direct measurement of the death-ratio question: which trailing window set, at which shrinkage, best predicts the d/c ratio actually realised over the next 1 and 4 weeks. | `numbers_rhocheck_2026-11-17.json` |
| `numbers_backtest_2026-11-17.py` | Rolling-origin backtest of the shipped procedure over 20 weekly origins (2026-06-30 … 2026-11-10) at `REPORT_LAG = 3`, which reproduces this round's frame exactly (Saturday anchor, 8-day `+1` bridge). Parts A–F sweep persistence, level sets, death-level sets, ratio shrinkage, widths, growth-window sets and report lag, and score the three baselines on identical points. | `numbers_backtest_2026-11-17.json` |
| `numbers_sweep_2026-11-17.py` | The follow-ups the backtest left open: model vs baselines on **all** and on **plateau-only** origins; width sweeps including the shared/independent decomposition. | `numbers_sweep_2026-11-17.json` |
| `numbers_confirm_2026-11-17.py` | Final confirmation of the **candidate shipped set** before anything is written: death-level set scored in **both** disagreeing frameworks, width candidates on all and recent origins, the final scorecard with PIT and by-horizon coverage, and the baselines on identical points. | `numbers_confirm_2026-11-17.json` |
| `numbers_forecast_2026-11-17.py` | **The generator.** Writes the CSV. Every value is a quantile of the simulated joint predictive distribution; nothing is hand-entered. | `forecasts/numbers/2026-11-17_full.csv`, `numbers_params_2026-11-17.json` |
| `numbers_trace_2026-11-17.py` | The audit trail: the deterministic central path, the dependence matrix, implied band widths, scenario placement (every scenario factor **computed live from the series**, not hand-typed), and the comparison with the previous round. | `numbers_trace_2026-11-17.json` |
| `numbers_validate_2026-11-17.py` | Independent re-derivation of the frame from the series and **1 134 assertions** on the written file. | stdout: `1134 checks, 0 failures` |

---

## 2. Frame

* `forecast_date` = **2026-11-17** (pipeline runtime contract; today, UTC).
* Information cutoff = **2026-11-17T00:53Z**. Everything used was published at or before it.
* Country = **DRC** only.
* `anchor_date` = the latest date on or before the cutoff on which the DRC series reports
  either cumulative confirmed cases or deaths = **2026-11-14 (Saturday)**. Both metrics are
  present on that row, so each metric's anchor is its own value on that date:
  **cases 11 376**, **deaths 5 568**. Verified against the file (`numbers_validate_2026-11-17.py`
  re-derives it independently and asserts the three values) and corroborated by the ECDC
  update of 2026-11-16, which carries 11 376 / 5 568 with data to 2026-11-14.
* Horizons = the first four Sundays strictly after `forecast_date`:

| horizon | `horizon_date` | `days_from_anchor` | `new` covers | days |
|---|---|---|---|---|
| +1 | 2026-11-22 | **8** | 2026-11-15 → 2026-11-22 inclusive (the **bridging interval**) | 8 |
| +2 | 2026-11-29 | 15 | 2026-11-23 → 2026-11-29 | 7 |
| +3 | 2026-12-06 | 22 | 2026-11-30 → 2026-12-06 | 7 |
| +4 | 2026-12-13 | 29 | 2026-12-07 → 2026-12-13 | 7 |

`cumulative` = the reported cumulative count on `horizon_date`. The `+1` window is **8 days,
one day longer than a week**, which raises the `+1` median by roughly 1/7 and is the single
largest reason the `+1` `new` numbers sit well above +2 (516 against 449 for cases). That is
arithmetic, not an epidemiological statement: the +1 **daily rate** (64.4/day) is the
*highest* of the four, and the per-day rate declines monotonically across the horizons
(64.42 → 63.77 → 63.26 → 62.83, `numbers_trace_2026-11-17.json` §2).

---

## 3. What the series says

### 3.1 Cases: a seven-week plateau, with the last two weeks at its low end

Anchor-aligned weekly confirmed-case totals (`numbers_diag_2026-11-17.json` D):

| week ending | 09-26 | 10-03 | 10-10 | 10-17 | 10-24 | 10-31 | 11-07 | **11-14** |
|---|---|---|---|---|---|---|---|---|
| cases | 395 | 477 | 434 | 477 | 509 | 503 | 453 | **456** |
| ratio to prior week | 0.837 | 1.208 | 0.910 | 1.099 | 1.067 | 0.988 | 0.901 | **1.007** |

Over the last seven weeks the mean is **472.7** with sd 27.2, a coefficient of variation of
**5.75 %**, and the anchor week sits at z = −0.62 of that. This is a plateau with ordinary
week-to-week noise, not a trend. The last two weeks (453, 456) sit at its low end; the
anchor week is **6.1 %** below its own trailing four-week mean of 485.5.

Trailing per-day case rates at the anchor (block H): **7 d 65.14**, 14 d 64.93, 21 d 67.24,
28 d 68.61, 35 d 68.51, 42 d 67.43, 56 d 66.14. The 7- and 14-day windows agree to within
0.3 %; the 21–35-day windows run 3–5 % higher. **This round the level choice therefore
carries almost nothing**: the full span of candidate level sets is 454.5–465.4 cases/week,
a 2.4 % spread (block P2), against ~4 % last round. That is why §4.1 keeps the inherited set.

Does the dip revert? Block P measures it directly on a daily-stepped grid: after a weekly
total that falls ≥ 4 % below its own trailing four-week mean, the **next** week comes in at
×1.022 of the *dip* (median ×1.024), not at the four-week mean (×0.86); over the next four
weeks, ×1.049 of the dip. So the evidence says a dip of this size mostly **persists** with a
2–5 % nudge up, which is why the level stays anchored near the recent rate rather than being
pulled back to the four-week mean.

### 3.2 Growth: short windows negative, long windows flat, and the split is not significant

Interval-censored quasi-Poisson log-linear fits of the reported case increments, by trailing
window (block E; weekly multiplier and t-statistic):

| window | 14 d | 21 d | 28 d | 35 d | 42 d | 49 d | 56 d | 84 d |
|---|---|---|---|---|---|---|---|---|
| weekly × | 0.9648 | 0.9276 | 0.9430 | 0.9671 | 0.9940 | 0.9973 | 1.0125 | 0.9857 |
| t | −0.45 | −1.62 | −1.84 | −1.43 | −0.34 | −0.18 | +0.98 | −2.22 |

OLS on log weekly totals (block F) says the same thing from the other side: ×0.952 over the
last 3 weeks, ×0.957 over 4, ×1.000 over 7, ×1.015 over 8, ×0.987 over 12. **Not one
short-window fit reaches |t| = 2.** The honest reading is: a mild decline is visible in the
2–5-week windows, nothing is visible at 6–8 weeks, and the whole spread is inside the noise
that a 5.75 %-CV weekly series generates.

The shipped central growth is the weighted blend of the seven fits, then shrunk 55 % toward
pure persistence (§4.1): **r₀ = −0.0016156/day = ×0.9888 per week**. That is a **1.1 % weekly
decline, damped** — the smallest honest statement the fits support, and well short of any of
the short-window fits taken literally.

### 3.3 Deaths: the ratio bounced back up, and it is oscillation, not drift

Weekly deaths and the weekly death:case ratio:

| week ending | 10-03 | 10-10 | 10-17 | 10-24 | 10-31 | 11-07 | **11-14** |
|---|---|---|---|---|---|---|---|
| deaths | 213 | 222 | 225 | 280 | 262 | 220 | **245** |
| d/c | 0.4465 | 0.5115 | 0.4717 | 0.5501 | 0.5209 | 0.4857 | **0.5373** |

Trailing aggregate ratios at the anchor: **7 d 0.5373**, 14 d 0.5116, 21 d 0.5149, 28 d
0.5242, 42 d 0.5134, 56 d 0.5046, 70 d 0.5015.

The anchor week sits at **z = +1.23** against its own eight-week baseline (mean 0.4966, sd
0.0330); the fortnight sits at only **z = +0.39** (block M). So there is a one-week upward
excursion and essentially no fortnight one. Three independent measurements say an excursion
of that shape should mostly **not** be carried forward:

1. **Excursion persistence** (block O, daily-stepped grid, n = 34): a one-week |z| ≥ 1.0 d/c
   excursion persists only **0.335 (mean) / 0.438 (median)** into the next week, against
   **0.712 / 0.728** for a *fortnight* excursion. The live reading is the first kind.
2. **AR(1) on log weekly d/c** over interleaved non-overlapping phases: φ̄ = **0.106**, i.e.
   an implied shrink of 0.89 toward the long-run level (`numbers_rhocheck_2026-11-17.json` C).
3. **Direct ratio prediction** (`numbers_rhocheck_2026-11-17.json` A): predicting next week's
   realised d/c, a 7-day-only estimator has MAE **0.0349** against **0.0285–0.0289** for the
   smoothed sets — a 17–21 % penalty for recency; at four weeks, 0.0315 against 0.0248–0.0266.

The previous round made the mirror-image mistake and it cost: it read a **low** anchor week
(0.4857), shipped rho = 0.4925 on a 7-heavy set, and the week that has since printed came in
at 0.5373. Its `+1` death median is currently tracking ~9 % low (§6.3).

**Is there a structural reason the ratio should drift up?** This is the one place the web
sources do real work. The province decomposition from the ECDC updates (10-18, 11-01, 11-07,
11-14) gives, for new cases and new deaths per interval:

| interval | Ituri new cases / deaths (d/c) | Nord-Kivu new cases / deaths (d/c) | NK share of new cases |
|---|---|---|---|
| 10-18 → 11-01 (14 d) | +471 / +275 (0.584) | +434 / +219 (0.505) | 48.0 % |
| 11-01 → 11-07 (6 d) | +183 / +102 (0.557) | +179 / +83 (0.464) | 49.4 % |
| 11-07 → 11-14 (7 d) | +244 / +121 (0.496) | +163 / +112 (0.687) | **40.0 %** |

Nord-Kivu's cumulative d/c (0.556) does run above Ituri's (0.473), so a rising Nord-Kivu
share *would* push the national ratio up. But the two provinces' *interval* ratios swap rank
between periods, and Nord-Kivu's share of new cases **fell** in the anchor week (40 % against
48–49 % before). There is no clean mix-shift story, and the long-run national ratios are flat
to slightly falling (first nine weeks of the record 0.524, last nine 0.501). **Conclusion:
treat the anchor week's elevation as oscillation around ~0.51–0.52, not as drift.**

The shipped rho is **0.5222** (§4.2), between the 21-day (0.5149) and 28-day (0.5242) readings
and 2.8 % below the anchor week's own 0.5373.

### 3.4 Dispersion

Daily-increment negative-binomial dispersion measured over trailing windows (block G): cases
k = 69.8 (14 d), 40.5 (21 d), 34.3 (28 d), 39.7 (42 d), 29.9 (56 d); deaths k = 79.7, 93.7,
122.5, 75.0, 42.2. The shipped `K_DAY_CASES = 30` and `K_DAY_DEATHS = 50` sit at the
*conservative* (more dispersed) end of both ranges, deliberately.

### 3.5 Reporting artefacts checked

* **Backlog dumps.** One bulk reclassification in the whole record: 2026-07-22 posted +369
  cases and +236 deaths against a trailing median near 58/day (×6.4). It stays in the
  cumulative anchor — the anchor is the *reported* figure — but is excluded from every level,
  growth, ratio and dispersion estimate here and at every backtest origin. **115 dump-free
  days have now followed.** A forward hazard is still carried (§4.3), and the ECDC note that
  314 Ituri deaths were added and then withdrawn during harmonisation is the live reason to
  keep it rather than drop it.
* **Gaps.** Nine missing dates in 184 days; only one since 2026-09-01 (**2026-11-02**, a
  whole-row gap the cumulative ledger spans as a single 2-day interval). The metric-level
  blank that round 2026-11-03 had to handle (2026-10-30 deaths) has since been back-filled to
  5 058. All four horizon dates are **Sundays**; Sundays are reported throughout the recent
  record, so the missed-report probability stays low (§4.3).
* **Right-truncation.** None at the anchor: the series' last row carries both metrics and the
  ECDC update published 2026-11-16 reproduces it exactly, so the anchor is not a partial cut.
* **Testing scale-up.** No step change: health zones went 66 → 67 → 67 → 68 across four
  weekly cuts, and contact follow-up readings (86 % at the 11-03 cut, 69.8 % at 11-07, 83.1 %
  at 11-14) oscillate without a trend. Nothing here implies a change in ascertainment large
  enough to bend the reported curve inside the window.
* **Revisions.** The revision check (block N) finds no retrospective edits to previously
  published rows in the in-repo file.

---

## 4. Method, and every judgment call in it

One model generates all 16 rows. Daily log-intensity paths are simulated forward from the
anchor; each path accumulates its own increments, so `cumulative` is built **on the path**
and quantiles are never added across horizons. 200 000 paths, seed 20261117.

Per path: a shared level draw, a Student-t(5) growth-rate draw damped weekly, a daily random
walk on log intensity, one shared persistent regime step, a per-window reporting shock shared
by the two metrics, negative-binomial counting noise, a death ratio that drifts and jitters
around rho, a missed-report mechanism on each horizon date, and a bulk-reclassification hazard.

### 4.1 Central level and growth — the arithmetic

**Growth.** Seven interval-censored QP fits, weighted {14:0.12, 21:0.12, 28:0.12, 35:0.16,
42:0.16, 49:0.16, 56:0.16} (the spread of windows *is* the robustness device — no single
window is treated as the answer; 7- and 10-day windows are excluded as one week of
within-week shape with |t| ≈ 0.4 and no information about a four-week horizon):

```
r_fit = 0.12(−0.0051234) + 0.12(−0.0107360) + 0.12(−0.0083908)
      + 0.16(−0.0047781) + 0.16(−0.0008560) + 0.16(−0.0003884) + 0.16(+0.0017708)
      = −0.00061481 − 0.00128832 − 0.00100690
        − 0.00076449 − 0.00013696 − 0.00006215 + 0.00028333
      = −0.0035903 / day   (×0.97518 per week)
```

Shrunk toward naive persistence with `GROWTH_PERSISTENCE_WEIGHT = 0.55`:

```
r0 = (1 − 0.55) × (−0.0035903) = −0.0016156 / day   (×0.98875 per week)
```

*Judgment call — persistence weight 0.55, unchanged.* This is the **bias zero-crossing of the
rolling-origin backtest**: case bias −0.0028 at w = 0.50, +0.0043 at w = 0.55, +0.0115 at
0.60, +0.0681 at w = 1.0 (pure persistence). MAE falls monotonically toward w = 1 (0.2159 at
w = 1.0 against 0.2300 at 0.55), i.e. the fitted trend buys centring at a small cost in
spread; 0.55 takes the centring. Nothing this round argues for moving it. Applied forward, the
rate is damped at `DAMP = 0.85` per week, **symmetrically** — a drawn rebound damps too — and
the deceleration is applied to the **rate**, never imposed on the **level**, because the
published rolling-origin evaluation of this outbreak found the saturating Gompertz the
worst-calibrated candidate at every horizon.

**Level.** Trailing-window mean daily rates, each re-centred from its own midpoint to the
anchor by exp(r₀ · W/2), then averaged with `LEVEL_WINDOW_WEIGHTS = {7:0.50, 14:0.30, 21:0.20}`:

| W | raw rate/day | re-centre ×exp(r₀·W/2) | re-centred | weight | contribution |
|---|---|---|---|---|---|
| 7 | 65.14286 | 0.994361 | 64.77553 | 0.50 | 32.38777 |
| 14 | 64.92857 | 0.988754 | 64.19840 | 0.30 | 19.25952 |
| 21 | 67.23810 | 0.983179 | 66.10708 | 0.20 | 13.22142 |
| | | | | | **L₀ = 64.86870 /day** |

L₀ = 64.8687/day = **454.08 cases/week** = **518.95 over the 8-day `+1` window** before drift.

*Judgment call — level set unchanged, and this round it barely matters.* Every candidate set
lands within 2.4 % of every other (7-only 456.0/week, shipped 458.5, previous round's
four-window set 462.1, equal-four 465.4, 14-only 454.5 — block P2), and the backtest separates
them by under 0.6 % of MAE (7-only 0.2288, shipped 0.2300, equal-four 0.2297, 14-only 0.2392).
The shipped set keeps some smoothing rather than going 7-only because the 7-day window is not
always the best single window — last round it was the *highest* of the four and 7-only would
have been worse. The live sensitivity is visible end-to-end: swapping to 7-only moves the +4
cumulative case median from 13 264 to 13 261, swapping to equal-four moves it to 13 284
(`numbers_trace_2026-11-17.json` §7). **Nothing in the CSV turns on this choice this round.**

**Deterministic central path** (`numbers_trace_2026-11-17.json` §2). With drift(k) =
r₀ · Σⱼ₌₁..ₖ 0.85^((j−1)/7) and mean daily intensity L₀·exp(drift):

| horizon | days | mean rate/day | deterministic `new` cases | simulated median |
|---|---|---|---|---|
| +1 | 8 | 64.4234 | 515.39 | **516** |
| +2 | 7 | 63.7716 | 446.40 | **449** |
| +3 | 7 | 63.2633 | 442.84 | **446** |
| +4 | 7 | 62.8345 | 439.84 | **445** |

The simulated medians run 0.1–1.2 % above the deterministic path because the shocks are
multiplicative and the count distributions are right-skewed; nothing is added by hand.

### 4.2 The death ratio — this round's main judgment call

`DEATH_LEVEL_MODE = "direct"`: rho is the quotient of the weighted trailing **death** rate and
the weighted trailing **case** rate over the *same* window set, so the re-centring factor
cancels exactly.

```
DEATH_LEVEL_WINDOW_WEIGHTS = {7:0.45, 14:0.35, 21:0.20}          (was {7:0.70, 14:0.30})

D0_raw = 0.45(35.00000) + 0.35(33.21429) + 0.20(34.61905)
       = 15.75000 + 11.62500 + 6.92381 = 34.29881 deaths/day
L0_raw = 0.45(65.14286) + 0.35(64.92857) + 0.20(67.23810)
       = 29.31429 + 22.72500 + 13.44762 = 65.48691 cases/day
rho_short = 34.29881 / 65.48691 = 0.523751
rho_long  = 42-day aggregate ratio = 1454 / 2832 = 0.513418
rho       = 0.85 × 0.523751 + 0.15 × 0.513418 = 0.522201
central death rate = 0.522201 × 64.8687 = 33.874/day = 237.12/week
```

*Judgment call — the window set moves from 7-heavy to a graded set, and it is a deliberate
midpoint between two measurements that disagree.*

The two frameworks point in opposite directions, and both are reported
(`numbers_confirm_2026-11-17.json` C1, all scored at the shipped widths):

| death-level set | whole-model death MAE | direct ratio MAE, 1 wk | direct ratio MAE, 4 wk | live rho |
|---|---|---|---|---|
| {7:1.0} | **0.2831** | 0.03491 | 0.03147 | 0.5337 |
| {7:.70,14:.30} *(previous round)* | 0.2871 | 0.03189 | 0.02832 | 0.5272 |
| **{7:.45,14:.35,21:.20} — shipped** | **0.2914** | **0.02965** | **0.02666** | **0.5222** |
| {7:.35,14:.30,21:.20,28:.15} | 0.2962 | **0.02850** | **0.02658** | 0.5216 |
| {14:1.0} | 0.2957 | 0.02882 | 0.02714 | 0.5118 |

**Why they disagree.** The shipped quantity is rho × *predicted* cases. A 7-heavy rho paired
with a 7-heavy case level very nearly collapses to pure persistence of the death **level**
(rho × L₀ ≈ d₇), which sheds the case-forecast error entirely and so is flattered in the
whole-model score. The direct measurement isolates the question actually being decided — how
much of the anchor week's ratio to carry forward — and it is the larger effect (a 17–21 %
spread against 4.6 %). The whole-model preference is also confounded with the period: deaths
trended up across much of the backtest window, which rewards recency for reasons that say
nothing about a one-week excursion.

**What was done.** Neither measurement is sacrificed. The shipped set is within **2.9 %** of
the best whole-model score and within **4.0 %** of the best ratio score, and its live rho
(0.5222) sits between the 21-day (0.5149) and 28-day (0.5242) trailing readings. The live
span of the whole column is rho 0.5118 → 0.5337, i.e. **4.3 %**, so the decision is worth about
10 deaths per week at the +4 horizon — real, but not the dominant term.

`RHO_SHRINK_LONG` stays at **0.15**. Both measurements agree for a *smoothed* set that the
optimum shrinkage is low (the whole-model backtest is monotone against shrinkage — death bias
+0.0343 at s = 0 rising to +0.0895 at s = 1; the ratio measurement's optimum is s = 0.0–0.2 for
every smoothed set), because the smoothing has already done the work. 0.15 keeps a small
stabiliser for the four-week horizon at a cost of 0.2 % on rho.

Where the shipped rho sits among the alternatives (`numbers_trace_2026-11-17.json` §6, with
`new deaths` computed against the shipped case medians and the percentile each lands at in the
shipped death distribution):

| assumed ratio | value | `new` deaths +1…+4 | percentile in the shipped distribution |
|---|---|---|---|
| anchor week's own | 0.5373 | 277, 241, 240, 239 | 56, 55, 54, 54 |
| 28-day trailing | 0.5242 | 270, 235, 234, 233 | 52, 52, 52, 52 |
| **SHIPPED rho** | **0.5222** | **269, 234, 233, 232** | **51, 51, 51, 52** |
| 21-day trailing | 0.5149 | 266, 231, 230, 229 | 49, 50, 50, 51 |
| 42-day trailing (rho_long) | 0.5134 | 265, 231, 229, 228 | 49, 49, 50, 51 |
| 14-day trailing | 0.5116 | 264, 230, 228, 228 | 48, 49, 50, 50 |
| mean of last 13 weekly ratios | 0.5038 | 260, 226, 225, 224 | 46, 47, 48, 49 |
| previous round's shipped rho | 0.4925 | 254, 221, 220, 219 | 43, 45, 46, 47 |
| cumulative reported CFR | 0.4895 | 253, 220, 218, 218 | 42, 44, 45, 47 |

Every defensible ratio in the record lands between the 42nd and 56th percentile of the shipped
death bands — i.e. **the ratio decision is comfortably inside the forecast's own uncertainty**.

### 4.3 The stochastic structure

| term | value | what it is, and what it rests on |
|---|---|---|
| `LEVEL_LOGSD` | **0.065** | Per-path anchor-level uncertainty, shared by all four windows and both metrics. |
| `REGIME_SHIFT_SD` | **0.085** | One persistent step per path, also shared by all windows and both metrics. **It is the same mathematical object as `LEVEL_LOGSD`** — a per-path multiplicative constant — so what the cumulative bands see is the quadrature total, √(0.065² + 0.085²) = **0.107**, against √(0.075² + 0.075²) = 0.106 last round, i.e. **the across-horizon dependence is deliberately unchanged**. |
| `GROWTH_SD`, `GROWTH_DF` | **0.022**, 5 | Per-path growth-rate spread with Student-t(5) tails; compounds with horizon. Lowered from 0.025 (§4.4). |
| `RW_SD` | 0.0145/day | Random walk on log intensity. |
| `WIN_SHOCK_SD` | **0.135** | Per-window reporting shock, **shared by cases and deaths** (they come out of the same sitrep) and independent across windows. Lowered from 0.140. |
| `K_DAY_CASES`, `K_DAY_DEATHS` | 30, 50 | Negative-binomial daily dispersion, at the conservative end of §3.4's measured ranges. |
| `RHO_BETA`, `RHO_SLOPE_SD` | −0.002, 0.036 | Relative weekly drift of rho, fat-tailed, both signs — the death-specific compounding width. 3.6 %/week is well inside what the series shows (d/c has gone .4857 → .5373 in one week). |
| `RHO_EPS_SD`, `RHO_EPS_DF` | 0.070, t(4) | Per-window ratio noise. The last 13 anchor-aligned weekly d/c readings have log-sd ≈ 0.07. The fat upper tail repairs occasional large under-prediction of deaths without over-widening the middle. |
| `DEATH_CASE_NOISE_SHARE` | 0.85 | How strongly the drawn deaths track the **realised** noisy case count in the same window. With `DEATH_LAG_DAYS = 0` (block L: the case/death correlation peaks at lag 0 and falls monotonically — in a sitrep ledger the two are posted together) this is what produces within-window case/death Spearman correlations of **0.80 / 0.86 / 0.88 / 0.89**. |
| `MISS_PROB`, `MISS_2DAY_SHARE` | 0.05, 0.25 | Probability a horizon date carries no sitrep, so the reported cumulative on that date is the previous day's and the missed days fall into the next window. All four horizon dates are Sundays, which are reported throughout the recent record; the rate reflects the 9-gaps-in-184-days record plus the chance of a metric-level blank. |
| `DUMP_HAZARD_PER_DAY`, median, logsd, death share | 0.0040, 250, 0.55, 0.60 | Bulk-reclassification hazard: one event in the record, discounted because 115 dump-free days have followed and the suspected-case pipeline has shrunk; size and death share taken from the 2026-07-22 step itself (236/369 = 0.640). Kept rather than retired because ECDC records a 314-death add-and-withdraw during harmonisation as recently as the 11-03 update. Contributes ≈ 3 % probability of a step inside any one weekly window. |
| `REGIME_DF` | **None** | A Student-t(4) shared regime step was built and scored this round at sd 0.085 / 0.095 / 0.105 on the theory that it would move width out of the middle and into the tails. It changed all-origin cumulative cov90 by **0.00** at every setting and slightly re-widened the case middle, so **it is not used**. It stays in the code as a documented, tested-and-rejected option. |

### 4.4 The width change: a ~10 % trim of the middle, with the tails and the dependence left alone

Three independent readings say the 50 % bands have been running wide:

1. **All-origin rolling-origin backtest at the inherited widths:** case `new` cov50 **0.63**,
   death `new` cov50 **0.57**, against a 0.50 target (cov90 0.93/0.93 against 0.90).
2. **Plateau-only origins** (2026-09-08 onward): case `new` cov50 **0.87**, death **0.80**,
   cov90 **1.00/1.00**.
3. **The shipped-forecast record itself** (`numbers_priorcheck_2026-11-17.json`): over the last
   five rounds, 14 closed case windows gave cov50 **1.00** and cov90 **1.00**; deaths cov50
   0.79, cov90 1.00.

The by-horizon split locates the excess: case `new` cov50 runs **0.47 / 0.72 / 0.65 / 0.56**
across +1…+4. **+1 is already on target**; the excess is at +2…+4, which is where the
*compounding* terms act and where the per-window reporting shock does not. So:

```
GROWTH_SD        0.025 → 0.022     (compounding; narrows +2..+4, leaves +1 alone)
WIN_SHOCK_SD     0.140 → 0.135     (small trim; +1 was already right)
LEVEL_LOGSD      0.075 → 0.065  \  shared pair: quadrature total 0.106 → 0.107,
REGIME_SHIFT_SD  0.075 → 0.085  /  i.e. the across-horizon dependence is UNCHANGED
```

Effect, all origins: case `new` cov50 0.63 → **0.60**, death `new` cov50 0.57 → **0.53**,
cov90 0.93 → 0.93 / 0.91; plateau-only case cov50 0.87 → **0.80**. Cumulative cov90 moves
0.91/0.90 → **0.87/0.86**, about 1.1 standard errors (n = 70, SE ≈ 0.036) and in the one
direction the change is not meant to go; against that, the recent shipped rounds' cumulative
cov90 is 1.00, so the live evidence does not support widening there either. A Student-t(4)
shared regime step was tried specifically to buy that coverage back without re-widening the
middle, and did not move it at all (§4.3), so the trade is taken as it stands.

**What was deliberately *not* done.** Calibrating to the plateau-only origins would mean
roughly **halving** the widths. That is rejected: the only published forward-looking
assessment of this outbreak (CDC CFA, 2026-11-02) rates a **sustained, still-rising, expanding
outbreak the most likely course through January 2027, with moderate confidence, and states
that no indicator suggests rapid control within three months**. A seven-week plateau in the
reported series is not a licence to price out a regime break. The tails, the fat-tailed growth
draw, the fat-tailed ratio noise and the bulk-reclassification hazard all stay where they were.

### 4.5 Dependence between horizons

The four increments are **not** independent. Three mechanisms tie them together on each path:
the shared level/regime pair (quadrature 0.107, a single multiplicative constant for all four
windows and both metrics), the drawn growth rate (which compounds, so a high draw lifts later
windows more), and the daily random walk (which carries level from one window into the next).
The per-window reporting shock and the counting noise are the only independent pieces.

Realised Spearman correlations between the simulated `new`-case windows
(`numbers_trace_2026-11-17.json` §2):

```
        +1     +2     +3     +4
 +1   1.00   0.42   0.45   0.44
 +2   0.42   1.00   0.64   0.67
 +3   0.45   0.64   1.00   0.75
 +4   0.44   0.67   0.75   1.00
```

`+1` is the least correlated with the rest — its 8-day window carries proportionally more
independent reporting shock and counting noise. Within each window, cases and deaths correlate
at **0.80 / 0.86 / 0.88 / 0.89**, rising with horizon as the shared components dominate.

**This is why cumulative quantiles are not sums of `new` quantiles.** Cumulative is accumulated
on each path and then quantiled, so only at `+1` does `cumulative = anchor + new` hold at every
quantile (enforced exactly in the generator and asserted 19 times per metric by the validator).
At +4 the median cumulative is **13 265** while anchor + the four `new` medians is 11 376 + 516
+ 449 + 446 + 445 = **13 232** — a 33-case gap that is exactly the right-skew of the summed
distribution, and that no amount of quantile addition could produce.

---

## 5. Intervention effects within the window

The question is not whether the response matters but whether anything in the evidence should
bend **reported confirmed counts** between 2026-11-15 and 2026-12-13.

* **Pharmaceutical.** The CDC CFA assessment of 2026-11-02 records, at the indicator level,
  that there is **no vaccine or therapeutic with demonstrated effectiveness against Bundibugyo
  virus**. The Ervebo campaign that began 2026-08-27 is a frontline-worker campaign centred on
  Kisangani (Tshopo, Bas-Uélé, Haut-Uélé) — provinces holding **643 of 11 376 cases (5.7 %)** —
  and the only published count of people vaccinated remains **2 007 as of 2026-09-06**. The
  Phase 2/3 trial launched 2026-10-23 in Bunia is a trial, not a population programme. In a
  5.7 %-of-burden geography at that scale, **no detectable effect on national reported counts
  is expected inside a four-week window**, and none is built in.
* **Non-pharmaceutical.** Contact follow-up readings oscillate without trend (86 % at the
  11-03 cut, 69.8 % at 11-07, 83.1 % at 11-14). Health zones went 66 → 67 → 67 → 68 across four
  weekly cuts — slow creep, not acceleration. ECDC continues to describe ongoing community
  transmission, poorly documented transmission chains, and insecurity limiting information.
  Nothing here is a step change in either direction.
* **Therefore no turning point is imposed.** The mild decline the model carries
  (×0.9888/week, damped) is read **out of the case series itself** (§3.2), not assumed from
  the response. Equally, no saturating curve is fitted: the published rolling-origin
  evaluation of this outbreak found the Gompertz the worst-calibrated candidate at every
  horizon, and the deceleration here is applied to the **rate**, symmetrically, so a drawn
  rebound damps too.
* **The upside is priced, not excluded.** The shipped distribution puts **31.1 %** probability
  on the +4 week exceeding 550 confirmed cases and **22.2 %** on all four windows running above
  the anchor week's rate (`numbers_trace_2026-11-17.json` §4) — the band within which the CDC
  CFA Scenario C reading lives.

---

## 6. Calibration, the baselines, and the prior rounds scored

### 6.1 Rolling-origin backtest at the shipped parameters

20 weekly origins, 2026-06-30 → 2026-11-10, `REPORT_LAG = 3` so every origin reproduces this
round's frame (Saturday anchor, 8-day `+1` bridge, then 7-day Sunday-to-Sunday windows). Each
origin re-derives its own anchor and horizons by the shipped rules and is scored against
whatever the series has since reported; **a window is scored only when both endpoints are
reported dates for that metric**, so no interpolation enters any score
(`numbers_confirm_2026-11-17.json` C3).

| series | n | bias log(obs/median) | MAE | cov50 (target 0.50) | cov90 (target 0.90) |
|---|---|---|---|---|---|
| cases `new` | 70 | **+0.0047** | 0.2303 | 0.60 | 0.93 |
| deaths `new` | 70 | +0.0447 | 0.2914 | 0.53 | 0.91 |
| cases `cumulative` | 70 | +0.0093 | 0.0589 | 0.50 | 0.87 |
| deaths `cumulative` | 70 | +0.0316 | 0.0870 | 0.54 | 0.86 |

(70 of a possible 80 window-horizon points are scoreable: the remainder are windows whose
horizon date has not yet printed. Binomial standard errors at n = 70 are ≈ 0.060 on cov50 and
≈ 0.036 on cov90, which is the yardstick for every coverage comparison below.)

By horizon, case `new`: cov50 0.47 / 0.72 / 0.65 / 0.56, cov90 0.89 / 0.94 / 0.94 / 0.94.
PIT deciles for case `new`: `[4, 7, 11, 7, 6, 11, 5, 12, 3, 4]` — thin in both extreme
deciles, i.e. still slightly over-dispersed after the trim, which is the direction to err.

On the **plateau-only** origins (2026-09-08 onward, n = 30 per metric) the same set scores
cases bias −0.0263 / MAE 0.1352 and deaths bias −0.0055 / MAE 0.1690, with cov50 0.80/0.73 and
cov90 1.00/1.00 — i.e. **in the current regime the bands remain conservative**, which §4.4
treats as the price of not pricing out a regime break.

### 6.2 The baselines this forecast has to beat

Three series-only baselines, all scaled to each window's own length (so the `+1` window is
8 days in every one of them), all scored on **identical points** to the model
(`numbers_confirm_2026-11-17.json` C3b):

* **B1** — the last 7 days' total held constant at every horizon.
* **B2** — the two-week growth ratio continued.
* **B3** — the 8-week log-linear trend in weekly totals continued.

Live at this anchor (`numbers_params_2026-11-17.json`):

| | +1 (8 d) | +2 | +3 | +4 | cum +4 |
|---|---|---|---|---|---|
| **B1** cases / deaths | 521 / 280 | 456 / 245 | 456 / 245 | 456 / 245 | 13 265 / 6 583 |
| **B2** cases / deaths | 525 / 317 | 462 / 309 | 466 / 344 | 469 / 383 | 13 298 / 6 921 |
| **B3** cases / deaths | 565 / 300 | 502 / 270 | 510 / 277 | 517 / 285 | 13 470 / 6 700 |
| **SHIPPED median** | **516 / 267** | **449 / 232** | **446 / 229** | **445 / 227** | **13 265 / 6 546** |

Scored over the backtest origins:

| | all origins (n = 70/metric) | | | plateau origins (n = 30/metric) | | |
|---|---|---|---|---|---|---|
| | bias | MAE | RMSE | bias | MAE | RMSE |
| **SHIPPED** cases | **+0.0047** | 0.2303 | **0.3091** | **−0.0263** | 0.1352 | 0.1795 |
| B1 cases | +0.0660 | **0.2207** | 0.3195 | −0.0297 | **0.1293** | **0.1689** |
| B2 cases | −0.0475 | 0.5086 | 0.7700 | +0.0118 | 0.4165 | 0.4869 |
| B3 cases | −0.1384 | 0.2913 | 0.3695 | +0.0529 | 0.1634 | 0.1936 |
| **SHIPPED** deaths | **+0.0447** | 0.2914 | 0.3904 | **−0.0055** | 0.1690 | 0.2061 |
| B1 deaths | +0.0788 | **0.2737** | **0.3808** | −0.0181 | **0.1536** | **0.1912** |
| B2 deaths | −0.0996 | 0.5528 | 0.8755 | +0.0253 | 0.3360 | 0.4605 |
| B3 deaths | −0.3784 | 0.5254 | 0.6475 | +0.1004 | 0.2234 | 0.2712 |

**Read honestly:** B2 and B3 are beaten decisively on every statistic at every horizon set —
B2 because continuing a two-week growth ratio amplifies weekly noise (its live death path runs
to 383/week by +4 purely because 245 > 220 last week), B3 because an 8-week log-linear trend
through a plateau extrapolates a slope that is not there (its live case path *rises* to
517/week). **B1 is a genuinely strong point predictor and is not beaten on MAE**: the model
is better centred (bias +0.0047 against +0.0660 on cases over all origins, and better on both
metrics in both origin sets) and better on all-origin RMSE for cases, but B1's MAE is 4–6 %
lower. This reproduces the published finding for this outbreak that the naive seven-day-mean
baseline has the best point accuracy at short horizons, and it is why the model's level is
recency-weighted in the first place.

What the model adds, and what B1 cannot supply at all, is **the calibrated joint predictive
distribution**: 19 quantiles per row, coherent across the two metrics and the four horizons, a
cumulative built on the path rather than by adding quantiles, and the 8-day `+1` bridge handled
explicitly. On the point forecast it effectively **matches** B1 — the shipped medians are
within 1.0 % of B1 at +1 and 2.4 % below at +4, the whole difference being the ×0.9888/week
drift — while the bands carry the information B1 omits.

### 6.3 The prior rounds of this task, scored

All 16 prior in-repo rounds, scored against what the series has since reported
(`numbers_priorcheck_2026-11-17.json`). **108 fully-closed `new` windows** and 108 cumulative
rows.

| | n | bias log(obs/median) | median ratio | MAE | cov50 | cov90 |
|---|---|---|---|---|---|---|
| cases `new`, all rounds | 54 | +0.0143 | 1.01 | 0.200 | 0.59 | 0.94 |
| deaths `new`, all rounds | 54 | +0.0340 | 1.01 | 0.206 | 0.57 | 0.94 |
| cases `new`, last 5 rounds | 14 | +0.0443 | 1.05 | 0.082 | **1.00** | 1.00 |
| deaths `new`, last 5 rounds | 14 | +0.0858 | 1.08 | 0.131 | 0.79 | 1.00 |
| cases `cumulative`, all rounds | 54 | −0.0026 | — | 0.037 | 0.54 | 0.81 |
| deaths `cumulative`, all rounds | 54 | +0.0026 | — | 0.040 | 0.48 | 0.85 |
| cases `cumulative`, rounds ≥ 10-06 | 14 | +0.0064 | — | 0.008 | 1.00 | 1.00 |
| deaths `cumulative`, rounds ≥ 10-06 | 14 | +0.0108 | — | 0.013 | 0.79 | 1.00 |

**Windows that closed since the 2026-11-10 round was issued** (all five rounds that had a
window ending 2026-11-08):

| round | metric | h | window | obs | median | ratio | pctile | in50 |
|---|---|---|---|---|---|---|---|---|
| 2026-10-13 | cases | +4 | 11-01 → 11-08 | 458 | 456 | 1.004 | 50 | yes |
| 2026-10-13 | deaths | +4 | 11-01 → 11-08 | 228 | 218 | 1.046 | 54 | yes |
| 2026-10-20 | cases | +3 | 11-01 → 11-08 | 458 | 489 | 0.937 | 42 | yes |
| 2026-10-20 | deaths | +3 | 11-01 → 11-08 | 228 | 229 | 0.996 | 50 | yes |
| 2026-10-27 | cases | +2 | 11-01 → 11-08 | 458 | 499 | 0.918 | 39 | yes |
| 2026-10-27 | deaths | +2 | 11-01 → 11-08 | 228 | 258 | 0.884 | 36 | yes |
| 2026-11-03 | cases | +1 | 10-31 → 11-08 (8 d) | 523 | 570 | 0.918 | 35 | yes |
| 2026-11-03 | deaths | +1 | 10-31 → 11-08 (8 d) | 251 | 294 | 0.854 | 28 | yes |

Every one landed inside its 50 % band; the four-week-ahead call from 2026-10-13 landed at the
50th percentile on cases. The pattern in the nearer horizons is consistent **over**-prediction
(ratios 0.88–0.94), which the mild shipped decline this round partly answers.

**The 2026-11-10 round's own `+1` window (2026-11-07 → 2026-11-15) has not closed** — the
series runs to 2026-11-14, so 7 of its 8 days have elapsed. Pro-rating the elapsed part:

| | elapsed | pro-rated to 8 days | that round's median | ratio |
|---|---|---|---|---|
| cases | 456 over 7 d | 521.1 | 524 | **0.995** |
| deaths | 245 over 7 d | 280.0 | 256 | **1.094** |

**What this changed.** The case side is tracking essentially perfectly, so nothing on the case
side was changed beyond the width trim. The death side is tracking ~9 % **low**, and the cause
is identifiable: that round read a one-week **dip** in the d/c ratio (0.4857) and carried 70 %
of it forward on a 7-heavy window set; the next week printed 0.5373. The symmetric error is
available this round in the opposite direction — the anchor week is now a one-week **spike** —
and §4.2 declines to chase it, moving the death-level set from {7:.70, 14:.30} to
{7:.45, 14:.35, 21:.20}. The second change this round, the ~10 % width trim (§4.4), is driven
by the `cov50 = 1.00` / `cov90 = 1.00` readings in the "last 5 rounds" lines above together
with the plateau-origin backtest.

---

## 7. Tracing every CSV value

### 7.1 From the series to the median

```
series (2026-11-14)                       anchor  cases 11 376   deaths 5 568
  trailing case rates   7/14/21 d         65.14286 / 64.92857 / 67.23810 per day
  7 QP growth fits, weighted              r_fit = −0.0035903/day
  × (1 − 0.55) persistence shrink         r0    = −0.0016156/day   (×0.98875/week)
  re-centred, weighted {.50,.30,.20}      L0    = 64.86870 cases/day = 454.08/week
  death/case over {.45,.35,.20}           rho_short = 34.29881 / 65.48691 = 0.523751
  shrunk 15 % to the 42-day ratio         rho   = 0.522201
  ───────────────────────────────────────────────────────────────────────────────
  deterministic new cases   +1..+4        515.39   446.40   442.84   439.84
  × rho → deterministic new deaths        269.14   233.11   231.25   229.69
  200 000 simulated paths → medians       516/449/446/445   267/232/229/227
  accumulated ON EACH PATH → cum medians  11 892/12 351/12 809/13 265   5 835/6 074/6 311/6 546
```

### 7.2 How to re-derive any single cell

Run `python3.13 reasoning/code/numbers_forecast_2026-11-17.py`. It imports
`numbers_model_2026-11-17.py`, re-reads only the in-repo series, re-derives the frame, draws
200 000 paths at seed 20261117, and writes the identical file. Post-processing, in order:
(1) round to non-negative integers; (2) enforce ascending order within each row; (3) re-assert
`cumulative = anchor + new` at `+1` at **every** quantile; (4) enforce cumulative
non-decreasing across horizons at each quantile and ≥ anchor. Each step is re-checked
independently by `numbers_validate_2026-11-17.py`.

For one cell by hand: e.g. `cases,new,+2,lo50 = 368` is the 25th percentile of the simulated
`new_c[:, 1]` column, whose median is 449 and whose deterministic centre is
L₀ × 7 × exp(mean drift over days 9–15) = 64.8687 × 7 × 0.9832 = 446.40.

### 7.3 Where the named scenarios fall in the shipped distribution

Every weekly factor below is **computed from the live series** by `numbers_trace_2026-11-17.py`
(the QP fits and the weekly log-OLS), not typed in:

| case scenario | weekly × | `new` cases +1…+4 | percentile of each | cum +4 (pctile) |
|---|---|---|---|---|
| +10 %/week re-acceleration | 1.1000 | 577, 556, 611, 672 | 70, 76, 80, 83 | 13 792 (81) |
| 8-week weekly regression | 1.0150 | 527, 468, 475, 482 | 54, 55, 57, 57 | 13 327 (55) |
| 56-day QP fit | 1.0125 | 525, 465, 471, 477 | 53, 55, 56, 56 | 13 314 (54) |
| 7-week weekly regression | 1.0001 | 518, 453, 453, 453 | 51, 51, 52, 52 | 13 253 (49) |
| **flat persistence (B1)** | 1.0000 | 518, 453, 453, 453 | 51, 51, 52, 52 | 13 253 (49) |
| 42-day QP fit | 0.9940 | 514, 447, 445, 442 | 50, 49, 50, 49 | 13 224 (47) |
| **anchor week at the shipped rate** | **0.9888** | 511, 442, 437, 432 | 48, 48, 48, 48 | 13 199 (45) |
| 84-day QP fit | 0.9857 | 509, 439, 433, 427 | 48, 47, 47, 46 | 13 184 (44) |
| 35-day QP fit | 0.9671 | 498, 422, 408, 394 | 44, 41, 40, 39 | 13 098 (37) |
| 14-day QP fit | 0.9648 | 497, 419, 405, 390 | 43, 41, 39, 38 | 13 088 (36) |
| 28-day QP fit | 0.9430 | 484, 399, 377, 355 | 39, 35, 32, 30 | 12 991 (28) |
| 21-day QP fit | 0.9276 | 475, 386, 358, 332 | 36, 30, 27, 25 | 12 926 (23) |
| renewed −15 %/week decline | 0.8500 | 430, 320, 272, 231 | 20, 13, 10, 8 | 12 629 (7) |
| **SHIPPED MEDIAN** | — | **516, 449, 446, 445** | 50, 50, 50, 50 | **13 265 (50)** |

Every growth reading that the series actually supports — the 14- to 84-day QP fits, the 7-, 8-
and 12-week regressions, and flat persistence — lands between the **23rd and 55th** percentile
of the shipped `cum +4` distribution. The band has to reach beyond that, and does: a sustained
+10 %/week re-acceleration still sits at the 81st percentile, inside the 90 % interval, and a
renewed −15 %/week decline at the 7th.

Selected probabilities from the same distribution (`numbers_trace_2026-11-17.json` §4):
P(+4 week below the +2 week) = **0.514**; P(all four windows below the anchor week's rate) =
**0.237**; P(all four above) = **0.222** — i.e. the forecast is close to an even split on
direction, which is the right posture for a plateau. P(cumulative cases > 13 000 by 2026-12-06)
= 0.712; P(cumulative deaths > 6 250 by 2026-12-06) = 0.883. Implied median window d/c ratios
run 0.5205 → 0.5173 across the four horizons; implied cumulative reported CFR at 2026-12-06 is
**0.4937**, against 0.4895 reported today — a 0.4-point rise, consistent with deaths accruing
at a slightly higher ratio than the cumulative average.

### 7.4 Why the bands widen the way they do

Implied log-sd of the `new` distributions (`numbers_trace_2026-11-17.json` §3):

| | +1 | +2 | +3 | +4 |
|---|---|---|---|---|
| `new` cases | 0.227 | 0.314 | 0.395 | 0.471 |
| `new` deaths | 0.278 | 0.362 | 0.444 | 0.523 |
| `cumulative` cases | 0.010 | 0.019 | 0.030 | 0.043 |
| `cumulative` deaths | 0.013 | 0.022 | 0.034 | 0.049 |

Four things set the shape:

1. **`+1` is the narrowest `new` window despite being the longest (8 days)** — the level is
   known best closest to the anchor, and one extra day of counting adds mean faster than it
   adds relative spread. Its 90 % interval spans ×0.69 to ×1.47 of the median.
2. **Width grows roughly with √horizon plus compounding**, because the drawn growth rate and
   the random walk compound while the per-window shock does not. By +4 the 90 % interval spans
   ×0.46 to ×2.17.
3. **Deaths are always wider than cases at the same horizon** (0.278 vs 0.227 at +1, 0.523 vs
   0.471 at +4). Deaths inherit the case uncertainty through `DEATH_CASE_NOISE_SHARE = 0.85`
   and then add the ratio's own drift and per-window noise on top. The weekly d/c series
   (0.4465 → 0.5501 inside seven weeks) says that is real, and the ECDC note that 314 deaths
   were added and then withdrawn during harmonisation says the reported death series can also
   move for bookkeeping reasons.
4. **Cumulative bands are far narrower in relative terms** — 1.0 % log-sd at +1, 4.3 % at +4 —
   because 11 376 of the +4 cumulative total is already banked and only the four increments are
   uncertain. They widen monotonically and are non-decreasing across horizons at every
   quantile, as the self-check requires.

---

## 8. Key assumptions, and where the data are thin

1. **The series is the reported truth.** Everything is a forecast of the reported confirmed
   series, including its reporting artefacts. ECDC's exact match at the anchor (11 376 / 5 568,
   data to 2026-11-14) raises confidence that the anchor is the published figure and not a
   partial cut.
2. **The plateau is the central case, with a mild decline, and neither is strongly evidenced.**
   Seven weeks at 472.7 ± 27.2 cases with no fit reaching |t| = 2 means the central path is
   near-flat by construction. The shipped ×0.9888/week is the smallest coherent summary of
   seven growth fits whose *signs* disagree; it moves the +4 weekly median 2.4 % below flat
   persistence, which is inside the noise either way. **This is the thinnest part of the
   forecast and the bands are sized accordingly.**
3. **The anchor week's death ratio is treated as oscillation, not drift.** Three measurements
   (excursion persistence 0.33–0.44, AR(1) φ = 0.106, direct ratio-prediction MAE) support
   this, and the province decomposition gives no mix-shift story that would justify a drift.
   If instead the national ratio has genuinely stepped up to ~0.537, the shipped death medians
   are ~2.8 % low — which lands at roughly the 55th percentile of the shipped bands, i.e. well
   inside them.
4. **No intervention effect is built in** (§5), and none is excluded: the upside tail carries
   22 % on all four windows running above the anchor week's rate.
5. **The 8-day `+1` bridge is handled explicitly**, in the model, in all three baselines, and
   at every backtest origin (REPORT_LAG = 3 reproduces a Saturday anchor exactly). It raises
   the `+1` `new` figures by about one seventh relative to a 7-day window, which is why `+1`
   exceeds `+2` while the underlying daily rate falls.
6. **Where the data are too thin for a defensible call, none is made.** No province-level or
   health-zone-level forecast is attempted (the ECDC splits are published at irregular cuts and
   are explicitly "under continuous review and harmonisation"). No suspected-case or
   recovered-case forecast is attempted (the suspected series stops at 2026-08-04). No statement
   is made about true incidence, under-ascertainment, the turning point, or spillover — those
   are other artefacts. **No external numeric forecast exists for this window** to compare
   against; the CDC CFA assessment is qualitative by design.
7. **Residual bias the backtest still shows.** Death `new` bias is +0.045 over all origins —
   the model has historically under-predicted deaths slightly. It is left uncorrected rather
   than patched out with a fudge factor, because it is concentrated in the growth phase
   (plateau-origin death bias is −0.006) and `RHO_ADJ` exists but is held at 1.000.

---

## 9. Self-check

Run: `python3.13 reasoning/code/numbers_validate_2026-11-17.py` → **1 134 checks, 0 failures.**

* Frame re-derived independently from the series: anchor_date 2026-11-14 (Saturday), cases
  11 376, deaths 5 568; horizons all Sundays, all strictly after 2026-11-17; `+1` bridge = 8 days.
* Series integrity: 2026-11-02 absent as a whole row; 2026-10-30 carries 10 414 / 5 058;
  both metrics present on every row from 2026-11-03 on; the 2026-10-31 → 2026-11-07 week is
  +453 cases / +220 deaths and the anchor week is +456 / +245.
* File: LF line endings, trailing newline, **header matches the specification
  character-for-character**, 17 lines = header + **16 rows**, no duplicate
  metric × type × horizon, all 16 combinations present.
* Values: every one of the 19 quantile columns is a non-negative integer literal; ascending
  within every row (`lo90 ≤ lo80 ≤ … ≤ median ≤ … ≤ hi90`); `median` is the 10th quantile column.
* Coherence: `cumulative(+1) = anchor + new(+1)` at **every** quantile for both metrics;
  every cumulative quantile ≥ its anchor; cumulative non-decreasing across horizons at every
  quantile; cumulative medians strictly increase and each increase matches the corresponding
  `new` median to within tolerance.
* `new` covers the 8-day bridging interval at `+1` and exactly 7 days at `+2…+4`;
  `days_from_anchor` = 8 / 15 / 22 / 29.
* Provenance: every current-outbreak figure in this document traces to
  `data/processed/DRC_numerical_data_daily.csv`; every web input in §1.2 carries a URL and a date.
