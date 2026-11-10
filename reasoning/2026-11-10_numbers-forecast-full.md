# DRC — reported confirmed case & death numbers forecast
## Round 2026-11-10 (2026 Bundibugyo virus disease outbreak)

**Output:** `forecasts/numbers/2026-11-10_full.csv` — 16 rows, DRC only
**Forecast date:** 2026-11-10  **Information cutoff:** 2026-11-10T00:36Z (pipeline shared issue time)
**Anchor:** 2026-11-07 — cumulative confirmed **cases 10 920**, cumulative confirmed **deaths 5 323**

This forecasts **reported confirmed counts only** — what the national series will print on
2026-11-15, -11-22, -11-29 and -12-06. It is not a forecast of true infections, of curve shape or
turning points, of geographic spread, or of under-ascertainment. No under-reporting correction is
applied anywhere. No clinical, laboratory, diagnostic, treatment or sample-handling content enters
at any point; the only non-repository material used is population-level epidemiology, programme
status and forecasting methodology.

**The one-line summary of this round:** both metrics stepped down — cases printed **453** against a
five-week run of 477/434/477/509/503, and deaths **220** against 213/222/225/280/262 — so the
**elevated death:case fortnight that dominated the previous round has fully reverted** (weekly d/c
.5501 → .5209 → **.4857**, below even the 42-day ratio), and the judgment that now carries the
round has moved from the death ratio to the **case level**: the trailing 7-day case rate sits 7.2%
below the trailing 21-day rate, where last round every window agreed to within 5%.

---

## 1. Sources

### 1.1 In-repo — the only source of current-outbreak figures

| File | What it was used for |
|---|---|
| `data/processed/DRC_numerical_data_daily.csv` (**167 DRC rows carrying at least one confirmed metric**, 2026-05-14 → 2026-11-07; a 177-day record. All 167 carry **both** cumulative confirmed cases and cumulative confirmed deaths) | **Every** current-outbreak number in this document: the anchor, all levels, all growth fits, dispersion, death:case ratios, the reporting-gap census, the baselines, and every backtest and prior-round actual. Columns used: `national_cumulative_confirmed_cases`, `national_cumulative_confirmed_deaths`. |
| `data/processed/DRC_numerical_data_daily_metadata.json` | Provenance only. The GitHub feed (INRB-UMIE/BDBV2026-Data, `https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/`) runs to **2026-11-06** (cases 10 878); the **2026-11-07 row came from the INSP sitrep fallback**, report n177, `https://insp.cd/sitrep-n177-mve-bdbv-07-11-2026/`. The CSV is the reference. |
| `data/processed/outdated_INSP_reports.csv` | Retrospective-revision census: five superseded sitreps, the most recent n140 (2026-10-01) replaced on 2026-10-05. **No new supersession since the previous round.** |
| `forecasts/numbers/2026-07-28_full.csv` … `2026-11-03_full.csv` and the matching `reasoning/*_numbers-forecast-full.md` | The **fifteen** prior rounds of this task, scored in §6.3. No `prior_forecasts/` mount exists in this session, so the in-repo copies are the priors. |

**The series was appended to, and one cell was back-filled.** `git diff` between the two most recent
data syncs shows six new rows (2026-11-01, -11-03 … -11-07) **and one change above them**: the
2026-10-30 deaths cell, which was blank at the previous cutoff and which that round had to handle
structurally, now reads **5 058**. No previously-populated cell changed. Independently,
`numbers_diag_2026-11-10.py` block N re-checks six dates the recent rounds anchored or reported on —
2026-10-04 is still 8 603/4 148, 2026-10-11 still 9 066/4 381, 2026-10-18 still 9 552/4 602,
2026-10-24 still 9 964/4 841, 2026-10-30 now 10 414/**5 058**, 2026-10-31 still 10 467/5 103. All
match. **The record now carries no metric-level blank anywhere since 2026-10-09.**

**The one data-handling complication of this round.** **2026-11-02 is a whole-row gap** — the first
since 2026-07-29, and the only gap inside the anchor week. It is not a lost observation: the series
is a cumulative ledger, so 2026-11-01 → 2026-11-03 is one 2-day interval carrying **+136 cases and
+72 deaths**, and the anchor-week totals of 453 and 220 are complete 7-day totals. The gap affects
only the *interior* of the week (one 2-day interval rather than two 1-day ones), which the
interval-censored growth fit weights by `n_days` and the daily-dispersion estimator excludes by
construction.

### 1.2 Web — qualitative, programme and methodological context only, never a count

| Source | Published / retrieved | What it contributed |
|---|---|---|
| [ECDC — Ebola disease outbreak caused by Bundibugyo virus, update of 2026-11-09](https://www.ecdc.europa.eu/en/public-health-events/2026-eip-00026/2026-11-09) | update **2026-11-09**, data to 2026-11-07; retrieved 2026-11-10 | **10 920 confirmed cases / 5 323 deaths** — **identical to the in-repo anchor on both metrics**. **Eight provinces, 67 of 178 health zones** (unchanged from 2026-10-30). Province split (cases/deaths/zones): Ituri 7 614 / 3 594 / 28 of 36, Nord-Kivu 2 697 / 1 478 / 17 of 34, Haut-Uélé 486 / 213 / 7 of 13, Tshopo 96 / 31 / 7 of 23, Bas-Uélé 13 / 4, Nord Ubangi 9 / 1, Sud-Kivu 3 / 1, Sud Ubangi 2 / 1. **Contact follow-up 69.8%**, down sharply from 87.2% at the 2026-10-29 cut. Community transmission ongoing; the outbreak "is likely larger than currently reported"; insecurity and humanitarian challenges limit information on transmission chains; DRC data "under continuous review and harmonisation". |
| [ECDC — update list for the event](https://www.ecdc.europa.eu/en/public-health-events/2026-eip-00026) | retrieved 2026-11-10 | The update ladder used to confirm no later publication existed at the cutoff, and that ECDC's DRC totals match the in-repo series row-for-row at every recent cut: 10 532/5 126 at 2026-11-01, 10 668/5 198 at 2026-11-03, 10 741/5 230 at 2026-11-04, 10 920/5 323 at 2026-11-07. **The 2026-11-09 update is the latest; nothing newer existed at 2026-11-10T00:36Z.** |
| [WHO DON 2026-DON625](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON625) | **2026-11-06**, data to 2026-11-03; retrieved 2026-11-10 | **10 668 / 5 198** — identical to the in-repo row for 2026-11-03. Crude CFR 48.7%. **51 of 67 affected health zones reported at least one new case in the prior 21 days** (was 50 of 66 in DON622). Transmission "sustained and high overall, **with some areas seeing a slight decline**" — the first explicit mention of decline in a DON for this outbreak. **335 of the 512 deaths reported since 21 October occurred in communities**, 177 in treatment centres. Contact follow-up 14-day daily average **86%** against a 95% target (Tshopo 71%, Nord-Kivu 82%, Haut-Uélé 85%, Ituri 91%). Substantial scale-up under way across response pillars; donors being engaged to close critical funding gaps. |
| [WHO event page for the outbreak](https://www.who.int/emergencies/emergency-events/item/2026-e000253) | retrieved 2026-11-10 | The DON ladder, used to establish that **DON625 (2026-11-06) is the most recent** and that no situation report newer than it existed at the cutoff. |
| [Wikipedia — 2026 Central Africa Ebola epidemic](https://en.wikipedia.org/wiki/2026_Central_Africa_Ebola_epidemic) | retrieved 2026-11-10 | Population-level context only: **10 920 confirmed cases / 5 323 deaths as of 7 November** — **matches the in-repo anchor exactly on both metrics**; 539 suspected; 2 940 recovered (also matches); CFR 48.7%. Milestones: 10 000 cases on 25 Oct, 5 000 deaths on 29 Oct. Response constraints — M23/ADF/CODECO fighting, M23 control of Goma and Bukavu, attacks on burial teams and ambulances, displacement, aid cuts after the USAID dismantling, health-worker strikes over unpaid wages in Ituri in July–August, patients leaving treatment facilities, limited and unverifiable data from M23-held areas, and the statement that the true scale likely exceeds confirmed counts. Vaccination: Ervebo trial from 2026-07-31, **2 007** health and frontline workers vaccinated as of 2026-09-06 (no newer figure); a combined Phase 2/3 trial (Tumaini) **launched 2026-10-23**, with three candidate vaccines approved for inclusion as of 2026-11-06. |
| [medRxiv 10.64898/2026.07.28.26359159v1](https://www.medrxiv.org/content/10.64898/2026.07.28.26359159v1.full) | preprint 2026-07-28 | Rolling-origin evaluation of short-term forecast models for **this** outbreak: the naive "recent seven-day mean increment" baseline had the **best point accuracy** for confirmed cases at 7/14/21 days; the saturating **Gompertz curve was the worst-calibrated candidate at every horizon**; un-recalibrated 80% intervals decayed to 29% coverage at 21 days; **21 days is the recommended operational maximum horizon**. **Carried forward from the previous round's documented reading — the server returned HTTP 429 on two attempts at this cutoff, so it was not re-verified today.** It is used only to justify two method choices (no saturating curve; recency matters in the level), both of which are independently supported by this round's own backtest. |
| [CDC MMWR modelled scenario projections](https://www.cdc.gov/mmwr/volumes/75/wr/mm7522e1.htm) | 2026 (data through early June) | Checked for an existing published projection covering this window. Calibrated to data through roughly June 2026 with a three-month horizon that closed in September, so it supplies **no live forecast for November–December 2026**. Searched 2026-11-10; **no published projection anchored later than July 2026 was found**, so there is no external forecast to compare the CSV with. |

**One small disagreement to report, and it is not about a cumulative count.** Every external source
that quotes a DRC cumulative total agrees with the in-repo series **exactly, on both metrics**, at
every recent cut (2026-11-01, -11-03, -11-04, -11-07). The one non-match is WHO DON625's statement
of **1 463 new confirmed cases in the 21 days to 2026-11-03**; the in-repo series gives
10 668 − 9 212 = **1 456** over 2026-10-13 → 2026-11-03, and 10 668 − 9 277 = **1 391** over
2026-10-14 → 2026-11-03. The 7-case gap is consistent with WHO counting from its own line list by a
slightly different window convention. **The series governs; nothing in this forecast uses WHO's
21-day figure.**

Nothing operational, biological or clinical was read, retained or used from any of these sources.

### 1.3 Code — all under `reasoning/code/`, all executed

| Script | Role | Output |
|---|---|---|
| `numbers_model_2026-11-10.py` | **The model.** The named `PARAMS` block, the per-metric loader, the estimator (`estimate`), the Monte Carlo (`simulate`) and the three baselines (`baselines`). Imported identically by every script below, so the backtest scores exactly the procedure that ships. | — |
| `numbers_diag_2026-11-10.py` | Series diagnostics A–Q: frame, reported intervals, rolling and anchor-aligned weekly totals, interval-censored quasi-Poisson growth fits over thirteen windows, weekly-total regressions, dispersion, trailing rates and death:case ratios, gap and bulk-step census, the three baselines, day-of-week structure, the case→death lag, the ratio z-scores, the revision check, excursion persistence, and — **new this round** — **block P, what a weekly case total does after a one-week dip**, plus block P2, what each candidate level set implies live. | `numbers_diag_2026-11-10.json` |
| `numbers_priorcheck_2026-11-10.py` | Scores all fifteen prior rounds against what the series has since reported, counting a window only when **both** endpoints are reported dates **for that metric**. **New this round: it also scores the `cumulative` rows**, which is what surfaced the width problem fixed in §4.4. | `numbers_priorcheck_2026-11-10.json` |
| `numbers_rhocheck_2026-11-10.py` | **The death-ratio measurement.** A direct, model-free measurement over 101 origins of which trailing window set's `rho_short`, blended at shrinkage `s`, best predicts the realised next-1-week and next-4-week ratio; the live arithmetic by `s`; AR(1); and the live excursion z-scores. | `numbers_rhocheck_2026-11-10.json` |
| `numbers_backtest_2026-11-10.py` | Stage-1 rolling-origin backtest at **19** historical pseudo-forecast dates. PARTS A/A2/A3/A4/A5/B/C/D/E/F. **Every part scores `cumulative` as well as `new`** — new this round. | `numbers_backtest_2026-11-10.json` |
| `numbers_sweep_2026-11-10.py` | Stage-2 focused tuning (S1–S4) on the same origins, each stage conditioning on the one above. | `numbers_sweep_2026-11-10.json` |
| `numbers_phasecheck_2026-11-10.py` | **The honesty check on this round's main judgment call.** Splits the same 19 origins into growth / decline / plateau and re-scores the shipped block, baseline B1 and every candidate level set within each phase. | `numbers_phasecheck_2026-11-10.json` |
| `numbers_confirm_2026-11-10.py` | Re-scores the **final, shipped** parameter block (stages 1 and 2 each ran while the block was still moving): §6.1 headline, §6.2 baselines **including the matched-bias comparison with B1**, and the death-level, shrinkage, case-level, growth-set and report-lag columns, each with its **live** medians. | `numbers_backtest_confirm_2026-11-10.json` |
| `numbers_forecast_2026-11-10.py` | **The generator.** Writes the shipped CSV and the params JSON. | `forecasts/numbers/2026-11-10_full.csv`, `numbers_params_2026-11-10.json` |
| `numbers_trace_2026-11-10.py` | The traceability dump of §4 and §7: estimator arithmetic term by term, horizon dependence, band widths, tail probabilities, the comparison with the previous round, the named scenarios and the level sensitivity table. | `numbers_trace_2026-11-10.json` |
| `numbers_validate_2026-11-10.py` | **Independent self-check.** Imports nothing from the model and uses no third-party package; re-derives the anchor, the horizons and the window lengths from the series and the specification text and tests every condition on the shipped CSV. **1134 checks, 0 failures.** | — |

**No value in the CSV was typed by hand.** Every figure is a quantile of the simulated joint
distribution, written by the generator. Run order:

```
python3.13 reasoning/code/numbers_diag_2026-11-10.py        # §3
python3.13 reasoning/code/numbers_priorcheck_2026-11-10.py  # §6.3
python3.13 reasoning/code/numbers_rhocheck_2026-11-10.py    # §4.2
python3.13 reasoning/code/numbers_backtest_2026-11-10.py    # §4.1, §6.1, §6.2
python3.13 reasoning/code/numbers_sweep_2026-11-10.py       # §4.1, §4.4
python3.13 reasoning/code/numbers_phasecheck_2026-11-10.py  # §4.1
python3.13 reasoning/code/numbers_confirm_2026-11-10.py     # §6.1, §6.2, §7
python3.13 reasoning/code/numbers_forecast_2026-11-10.py    # writes the shipped CSV
python3.13 reasoning/code/numbers_trace_2026-11-10.py       # §4.5, §7
python3   reasoning/code/numbers_validate_2026-11-10.py     # 1134 checks, 0 failures
```

This environment's `python3` is 3.11 without numpy; `python3.13` has numpy 2.5.3. The validator
deliberately runs on plain `python3`. Re-running the generator reproduces the shipped CSV
**byte-for-byte** (md5 `42dd0912…`, checked twice).

---

## 2. Frame

- **`anchor_date` = 2026-11-07**, the latest date ≤ the cutoff on which the DRC series reports
  **either** cumulative confirmed metric. Both metrics report on that date, so both anchors are
  taken there: **cases 10 920, deaths 5 323** (cumulative reported CFR 5323/10920 = **0.48745**).
- **2026-11-07 is a Saturday**, three days behind the forecast date, exactly as the last three
  rounds. So the **`+1` bridging interval is 8 days, not 7**.

| horizon | `horizon_date` | weekday | `days_from_anchor` | interval that `new` covers |
|---|---|---|---|---|
| +1 | 2026-11-15 | Sunday | **8** | **8 days**, 2026-11-08 … 2026-11-15 (the bridging interval) |
| +2 | 2026-11-22 | Sunday | 15 | 7 days, 2026-11-16 … 2026-11-22 |
| +3 | 2026-11-29 | Sunday | 22 | 7 days, 2026-11-23 … 2026-11-29 |
| +4 | 2026-12-06 | Sunday | 29 | 7 days, 2026-11-30 … 2026-12-06 |

Two consequences, both checked rather than assumed:

1. **The `+1` median is mechanically inflated by the 8/7 ratio.** The shipped `+1` case median of
   524 and the `+2` median of 455 are nearly *the same weekly rate*: 524 × 7/8 = 459. Every
   comparison in this document between `+1` and the other horizons, and between `+1` and the
   previous round, is made after that rescaling.
2. **An 8-day window is not day-of-week neutral a priori**, and it contains **two Sundays**
   (2026-11-08 and 2026-11-15). `numbers_diag_2026-11-10.py` block K measures the day-of-week
   relatives over the last 55 one-day reported intervals (Mon ×1.021, Tue ×0.856, Wed ×1.091,
   Thu ×0.987, Fri ×0.985, Sat ×0.996, Sun ×1.049 for cases) and evaluates them over the actual
   `+1` composition: the window factor is **×1.0043 for cases and ×1.0054 for deaths**. **No
   day-of-week correction is applied.** With 7–9 one-day intervals per weekday the relatives carry
   a sampling error of about ±6% each, so a ×1.004 / ×1.005 window factor is far inside the noise
   of its own estimate.
   Trailing windows of 7/14/21 days ending on the anchor are whole numbers of weeks, so each is
   day-of-week complete whatever weekday the anchor falls on — that is the property the level
   estimator needs, and it still holds.

All four frame values were re-derived independently from the series by
`numbers_validate_2026-11-10.py` and matched.

---

## 3. What the series says

### 3.1 Cases: a step down out of the five-week plateau, to ≈455/week

Anchor-aligned weekly totals — 7-day blocks counted back from 2026-11-07, so each is day-of-week
complete (diag D; the 2026-10-07/08 gap is filled by linear interpolation of the cumulative, which
never touches the anchor or any window boundary used below):

| week ending | 08-15 | 08-22 | 08-29 | 09-05 | 09-12 | 09-19 | 09-26 | 10-03 | 10-10 | 10-17 | 10-24 | 10-31 | **11-07** |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| cases | 651 | 569 | 527 | 563 | 596 | 472 | **395** | 477 | 434 | 477 | 509 | 503 | **453** |
| deaths | 365 | 317 | 269 | 264 | 300 | 224 | **202** | 213 | 222 | 225 | **280** | 262 | **220** |
| deaths/cases | .561 | .557 | .510 | .469 | .503 | .475 | .511 | .447 | .512 | .472 | **.550** | .521 | **.486** |

The six-week run since the 2026-09-26 trough is **477, 434, 477, 509, 503, 453** — mean 475.5,
sd 28.7, CV 6.0%. The anchor week sits at **z = −0.79** within that run, and is **9.9% below** the
week before it and **5.8% below** its own trailing four-week mean of 480.75.

**The step is not a single low day.** The rolling 7-day case total (diag C) for the seven daily
origins ending 2026-11-01 … 2026-11-07 reads **472, 459, 475, 467, 452, 464, 453** — a 452–475
band — against **489, 509, 535, 538, 503** for the five origins ending 2026-10-27 … 2026-10-31.
Whatever moved, moved for about a week, not for one print.

Two non-overlapping four-week blocks (diag D) nevertheless still read **positive**, because the
earlier block contains the 395 trough:

```
four weeks ending 2026-10-10 : 472 395 477 434   mean 444.50 cases/week   deaths (224 202 213 222) 215.25
four weeks ending 2026-11-07 : 477 509 503 453   mean 485.50 cases/week   deaths (225 280 262 220) 246.75
block ratio 485.50/444.50 = 1.0922 over 4 weeks  ->  1.0922^(1/4) = x1.0223/week
deaths        246.75/215.25 = 1.1463             ->  1.1463^(1/4) = x1.0347/week
```

That is the clearest statement of this round's difficulty: **the medium-run block comparison says
+2.2%/week, the most recent week says −9.9%, and both are reading the same thirteen numbers.**

Per-day case rates at the anchor over anchor-aligned windows (diag H):
**7 d 64.71, 14 d 68.29, 21 d 69.76, 28 d 69.36, 35 d 67.89, 42 d 67.93, 56 d 66.43 cases/day.**
The 7-day rate is **7.2% below the 21-day rate** and 6.7% below the 28-day. Last round the same
comparison read +1.4%. **This is the number that makes the level-window choice matter.**

### 3.2 The growth windows now disagree in sign along a clean short/long split

Interval-censored quasi-Poisson log-linear fits of the reported case increments evaluated at the
anchor (gap-weighted, so neither the 2026-10-07/08 gap nor the 2026-11-02 gap bends the slope; the
2026-07-22 reclassification interval dropped) — diag E:

| window | ×/week | t | | window | ×/week | t |
|---|---|---|---|---|---|---|
| 7 d | ×0.786 | −0.92 | | 28 d | ×0.960 | −1.17 |
| 10 d | ×0.898 | −0.77 | | 35 d | ×1.000 | +0.01 |
| 14 d | **×0.844** | **−1.92** | | 42 d | ×1.003 | +0.15 |
| 17 d | ×0.927 | −1.01 | | 49 d | ×1.021 | +1.32 |
| 21 d | **×0.914** | **−1.73** | | 56 d | ×1.012 | +0.99 |
| 24 d | ×0.966 | −0.74 | | 70 d | ×0.985 | −1.75 |
| | | | | 84 d | **×0.983** | **−2.69** |

This is a cleaner picture than last round's. The **14–28-day** windows read **−4.0% to −15.6%/week**,
the **35–56-day** windows read **flat to +2.1%** (they open on or just after the 2026-09-21…26
trough), and the **70–84-day** windows read **−1.5 to −1.7%/week**, with the only |t| above 2 in the
table at 84 days (−2.69). The 7- and 10-day fits are the within-week shape of a single week
(65, 68, 68, 73, 62, 75, 42 cases/day) and get **zero weight** (§4.1).

Log-linear regressions on the anchor-aligned weekly totals say the same from the other side (diag F):
×0.943/wk over 3 weeks, ×0.983 over 4, ×1.014 over 5, ×1.007 over 6, ×1.024 over 7, ×1.015 over 8,
×0.986 over 10, ×0.983 over 12.

The death-side fits run more negative at the short end (diag E): 14 d ×0.856 (t −1.68), 21 d ×0.890
(**t −2.69**), 28 d ×0.976, 42 d ×1.022, 56 d ×1.024, 84 d ×0.980 (t −2.76).

**So: a long-run decline of roughly −1.5 to −1.7%/week, a plateau that has lasted five weeks, and a
fresh short-window reading of −8 to −16%/week that rests on one week.** No single window is the
answer; §4.1 averages across seven of them and then shrinks. The blend lands at **×0.9865/week**.

### 3.3 Deaths: the elevated regime reverted, and the question has gone away

This is the fact that closes the previous round's argument. Round 2026-11-03 read a **two-week
elevated death:case fortnight** (.5501 then .5209 against a pre-step run near .487), measured that a
fortnight-long excursion keeps about 73% of its deviation into the following week, and shipped
`rho = 0.5200` — carrying 70% of it.

**The week that has since printed came in at 220 deaths on 453 cases, a ratio of 0.4857** — not only
below the shipped 0.5200 but below the then-42-day ratio of 0.5023 and below the pre-step run. The
excursion did not persist.

Where that leaves the live reading (diag M, rhocheck D):

- the anchor week's ratio is **z = −0.40** against its own previous eight weeks (mean 0.4988,
  sd 0.0328);
- the latest **fortnight** mean of 0.5033 is **z = +0.33** against the eight weeks that precede it;
- the trailing ratios now read **7 d 0.4857, 14 d 0.5042, 21 d 0.5201, 28 d 0.5082, 42 d 0.4984,
  56 d 0.4968, 70 d 0.4944**, against a cumulative reported CFR of **0.4875**.

**There is no excursion left to decide about.** On the shipped death window set `rho_short` is
0.4914 and `rho_long` (42 d) is 0.4984 — **1.4% apart**. The whole 0 → 1 range of
`RHO_SHRINK_LONG`, which carried the previous round, now moves `rho` by 1.4% and the `+4`
cumulative death row by **0.2%** (confirm C4). That is the single biggest change in the shape of
this round's reasoning relative to the last.

**The provincial composition argument that leaned toward persistence has also weakened.** Last round
used WHO's 55.9% Nord-Kivu CFR against Ituri's ~47%, plus a rising Nord-Kivu share of incidence, as
a population-level reason not to assume full mean-reversion. ECDC's province tables at the
2026-10-28 and 2026-11-07 cuts imply, over that 10-day span, **Ituri +296 cases / +176 deaths
(0.595) and Nord-Kivu +306 cases / +137 deaths (0.448)** — Nord-Kivu is now 47% of incident cases
but its *incident* death:case ratio over that window is **below** Ituri's, the reverse of the
cumulative CFRs. Those are small numbers and this is used as a reason **not to apply a composition
correction in either direction**, not as a quantitative input. The in-repo series governs every
count.

Deaths do **not** lag cases in this series. Diag block L regresses the correlation of log rolling
7-day deaths on log rolling 7-day cases at lags 0–20 days: it peaks at lag 0 and falls monotonically.
In a sitrep ledger deaths and cases are posted together, whatever the underlying clinical course.
`DEATH_LAG_DAYS` stays **0**.

### 3.4 Dispersion

- Daily increments (1-day intervals only, diag G): over 14 days cases mean 68.33, variance 227.5 →
  implied negative-binomial **k = 29.3**; 21 d k = 28.4; 28 d k = 30.6; 42 d k = 30.8; 56 d k = 30.2.
  Remarkably consistent, so `K_DAY_CASES` stays **30**. Deaths: k = 50.6 (14 d), 83.5 (21 d), 71.0
  (28 d), 60.8 (42 d), 43.7 (56 d); `K_DAY_DEATHS` stays **50**, at the low end of that range.
  Backtest PART C/S3 shows death coverage barely responds to it.
- Weekly case totals scatter about a fitted exponential with log-sd 0.075 over 8 weeks and 0.059
  over 6; deaths 0.092 and 0.101 (diag F). Pure Poisson at a 455-case week would give only 0.047.

### 3.5 Reporting artefacts checked

- **One bulk reclassification in the whole 177-day record** (diag I): 2026-07-22, +369 cases and
  +236 deaths against a trailing median of 63/day (ratio 5.9, within-step death share 236/369 =
  0.640). It stays in the cumulative anchor (the anchor is the *reported* figure) but is excluded
  from every level, growth, ratio and dispersion estimate, in the shipped run and at every backtest
  origin alike. It is carried forward only as an explicit forward hazard (§4.3 item 9). The three
  other flagged steps (2026-05-28, 05-29, 06-04) all belong to the early exponential phase.
- **Reporting gaps.** Eleven date gaps in the 177-day record; **one unreported day in the last 14**
  (2026-11-02, for both metrics) and three in the last 60. *Sundays* have been reported **12 of 12**
  over the last 90 days for both metrics. Because all four horizon dates are Sundays, this is
  modelled as a small explicit probability (`MISS_PROB` = **0.05**, unchanged) that a horizon date
  carries no usable figure — in which case the reported cumulative on that date is the previous
  day's and the missed days are picked up by the next window. The mechanism preserves cumulative
  monotonicity and the `+1 cumulative = anchor + +1 new` identity exactly.
- **The anchor DAY is low on both metrics, and this was looked at carefully.** 2026-11-07 posts
  **+42 cases** against a trailing 7-day mean of 64.7/day (−35%) and **+21 deaths** against 31.4/day
  (−33%). Saturdays carry a day-of-week relative of ×0.996 (cases) and ×0.981 (deaths), so this is
  not a weekday effect. It is, however, **inside the observed Saturday range**: the nine Saturdays
  in the last 60 days posted 42, 53, 88, 40, 64, 102, 78, 58, 87 cases — mean 68.0, and 2026-10-17
  posted 40. **No right-truncation adjustment is applied.** The series is a cumulative sitrep ledger,
  not a line list by onset date, so a low day does not create a backlog that must be caught up; the
  cumulative simply carries forward. What the low anchor day does justify is **not setting the level
  from the 7-day window alone** — the shipped level blend sits **2.0% above** the pure trailing
  7-day rate, and that premium is in part this hedge (§4.1).
- **The feed is retrospectively revised, and was revised once since the last round** — the
  2026-10-30 deaths blank was back-filled to 5 058, a gap being closed rather than a figure being
  changed. No populated cell moved. ECDC's standing "under continuous review and harmonisation"
  caveat is a reason not to narrow the bands.

---

## 4. Method, and every judgment call in it

A Monte Carlo over the four reported increments, **200 000 paths, seed 20261110**
(`numbers_model_2026-11-10.py` + `numbers_forecast_2026-11-10.py`). Every parameter is a named entry
in the `PARAMS` block with the evidence it rests on beside it, and is echoed to
`reasoning/code/numbers_params_2026-11-10.json`.

### 4.1 Central level and growth — the arithmetic, and this round's main judgment call

**Growth.** `r_fit` is a weighted mean of the quasi-Poisson fits of §3.2 across seven windows. The
window *set* is unchanged from the previous round: the 7- and 10-day windows are excluded entirely
(one week of within-week shape), weight is held down on the trough-sensitive 14/21/28-day windows
and spread onto 35–56 days (`numbers_trace_2026-11-10.py` §1):

```
r_fit = 0.12(-0.0242995) + 0.12(-0.0127935) + 0.12(-0.0057649)              [14, 21, 28 d]
      + 0.16(+0.0000206) + 0.16(+0.0004236) + 0.16(+0.0029790) + 0.16(+0.0017673)  [35, 42, 49, 56 d]
      = -0.00291595 - 0.00153522 - 0.00069179
        + 0.00000330 + 0.00006778 + 0.00047665 + 0.00028277
      = -0.004312454 /day          (weekly x0.97026)
```

That blend is then **shrunk toward the naive persistence baseline** (r = 0):

```
r0 = (1 - GROWTH_PERSISTENCE_WEIGHT) x r_fit = 0.45 x (-0.004312454)
   = -0.001940604 /day            (weekly x0.98651)
```

`GROWTH_PERSISTENCE_WEIGHT = 0.55` is **kept unchanged**, and the backtest's own crossing has moved
slightly (`numbers_backtest_2026-11-10.py` PART A, 19 rolling origins, 66 scored case points):

| persistence weight | case bias (all) | case bias (+3/+4) | case MAE (log) | death bias (all) | death MAE |
|---|---|---|---|---|---|
| 0.00 — pure fitted trend | −0.0836 | −0.1192 | 0.2720 | −0.0347 | 0.3332 |
| 0.30 | −0.0341 | −0.0526 | 0.2522 | +0.0147 | 0.3187 |
| 0.45 | −0.0093 | −0.0195 | 0.2452 | +0.0397 | 0.3122 |
| 0.50 | **−0.0012** | −0.0087 | 0.2431 | +0.0476 | 0.3111 |
| **0.55 — shipped** | **+0.0073** | **+0.0029** | 0.2406 | +0.0556 | 0.3095 |
| 0.60 | +0.0153 | +0.0136 | 0.2385 | +0.0643 | 0.3082 |
| 0.70 | +0.0318 | +0.0358 | 0.2347 | +0.0807 | 0.3054 |
| 1.00 — pure persistence | +0.0807 | +0.1016 | 0.2253 | +0.1293 | 0.3007 |

(bias = mean log(observed / central); negative means the central over-predicted.) The +3/+4 crossing
is now at **≈0.53** and the all-horizon crossing at **≈0.50**, against 0.55 and ~0.52 last round.
**0.55 is kept rather than re-tuned**: the live difference between 0.50 and 0.55 is
0.50 × (−0.004312) vs 0.45 × (−0.004312), i.e. **×0.98505 vs ×0.98651 per week — 0.15%/week, about
0.6% on the +4 cumulative** — and moving a parameter on a 0.008 bias shift over 66 autocorrelated
points is tuning to noise.

**Window-set sensitivity, reported openly** (`numbers_confirm_2026-11-10.py` C6, all re-scored at
the shipped settings, with the live medians each would have produced):

| growth window set | live r0 | ×/week | +1 … +4 new cases (median) | +4 cum | case bias | case MAE |
|---|---|---|---|---|---|---|
| **shipped {14,21,28 @.12; 35,42,49,56 @.16}** | −0.001941 | ×0.9865 | **523 456 453 450** | **12 837** | **+0.0067** | 0.2401 |
| short-weighted {7,10,14,21,28} | −0.008326 | ×0.9434 | 491 410 394 382 | 12 629 | −0.0144 | **0.2924** |
| long-weighted {28…56} | −0.000052 | ×0.9996 | 533 470 472 472 | 12 902 | +0.0085 | 0.2411 |
| equal {14,21,28,42,56} | −0.003660 | ×0.9747 | 514 443 436 430 | 12 777 | +0.0057 | 0.2420 |
| medium only {21,35,49} | −0.001469 | ×0.9898 | 526 459 457 455 | 12 853 | +0.0117 | 0.2417 |
| with 70 d and 84 d added | −0.001750 | ×0.9878 | 524 456 454 452 | 12 842 | **+0.0018** | **0.2389** |

The short-weighted set is again the clear outlier (MAE 0.292 against 0.239–0.242 for everything
else) precisely because it is the only one that lets the uninformative 7- and 10-day fits speak.
**Excluding it, the whole column spans 12 777 … 12 902 on the +4 cumulative, a range of 1.0%.** The
"with 70/84" set scores marginally better on both bias and MAE and would have moved the +4
cumulative by **+0.04%**; it was not adopted, for the same reason as last round — a 0.0012 MAE gain
over 66 autocorrelated points is not a reason to switch, and the live difference is nil.

**Damping.** `DAMP = 0.85`/week: the drawn rate is multiplied by 0.85 each week
(`r_eff(t) = r · 0.85^((t−1)/7)`), applied symmetrically so a drawn *rebound* damps as well as a
drawn *decline*. Deceleration is applied to the **rate**, never imposed on the **level** — the
published evaluation excluded the Gompertz curve for the worst calibration of all candidates at
every horizon.

#### The level, and the judgment this round turns on

Each anchor-aligned window's mean daily rate is re-centred from its own midpoint (W/2 days before
the anchor) to the anchor at `r0`, then averaged (trace §1):

| window | raw rate (cases/day) | ×exp(r0·W/2) → re-centred | weight | contribution |
|---|---|---|---|---|
| 7 d | 64.71429 | ×0.993231 → 64.27623 | **0.50** | 32.13811 |
| 14 d | 68.28571 | ×0.986508 → 67.36438 | 0.30 | 20.20931 |
| 21 d | 69.76190 | ×0.979830 → 68.35480 | 0.20 | 13.67096 |

```
L0 = 66.01839 cases/day      (= 462.13 cases per 7-day week, 528.15 per the 8-day +1 window)
```

**`LEVEL_WINDOW_WEIGHTS` moved from `{7:.35, 14:.30, 21:.20, 28:.15}` to `{7:.50, 14:.30, 21:.20}`**
— the 7-day weight rises from 0.35 to 0.50 and the 28-day window is dropped. Last round every
trailing window agreed to within 5% and the choice was worth 0.2%; this round the 7-day rate sits
7.2% below the 21-day, so the choice has to be made on evidence. Four lines of it, and they do not
all agree.

**For more recency:**

1. **The pooled rolling-origin backtest is monotone in the 7-day weight**
   (`numbers_confirm_2026-11-10.py` C5), case MAE: 7-only **0.2379**, {7:.65} 0.2395,
   **shipped {7:.50} 0.2401**, previous {7:.35} 0.2406, equal-4 0.2405, 14-only 0.2504 — with case
   bias essentially flat (+0.0067 … +0.0097) across the whole column.
2. **Diag block P: a weekly dip does not revert.** Over 101 daily-stepped origins, conditional on a
   trailing 7-day total coming in at least 4% below the mean of the four 7-day blocks before it,
   the *next* week lands at a median **1.063× the dip week** but only **0.857× the trailing
   four-week mean**; the next *four* weeks average 1.043× the dip and 0.865× the mean. The
   unconditional comparison is 1.059× / 0.919×, so **conditioning on a dip changes the
   dip-relative ratio by 0.4% and the mean-relative ratio by −6.8%**: after a dip, next week tracks
   the dip, not the four-week mean. Live, the dip is 5.8%.
3. **The published rolling-origin evaluation of this outbreak** found the naive trailing-7-day-mean
   increment the best point predictor at 7/14/21 days. Baseline **B1 — which is exactly that —
   has the lowest MAE of anything tested here** (0.2296 cases, 0.2839 deaths, §6.2).

**Against more recency, and this is real:**

4. **In the plateau phase — the regime the live anchor sits in — the previous, more smoothed set is
   marginally better** (`numbers_phasecheck_2026-11-10.py` B, cases):

   | level set | growth (n=28) | decline (n=24) | **plateau (n=14)** | of which trough rebound (n=8) | of which late plateau (n=6) | ALL (n=66) |
   |---|---|---|---|---|---|---|
   | 7-only | b+0.099 M0.336 | b−0.160 M0.189 | b+0.113 **M0.127** | b+0.137 **M0.152** | b+0.082 M0.093 | b+0.008 **M0.2379** |
   | {7:.65,14:.25,21:.10} | +0.105 0.349 | −0.169 0.185 | +0.111 0.114 | +0.131 0.134 | +0.085 0.088 | +0.007 0.2395 |
   | **shipped {7:.50,14:.30,21:.20}** | +0.109 0.354 | −0.172 **0.184** | +0.109 0.109 | +0.126 0.126 | +0.087 0.087 | +0.007 0.2401 |
   | previous {7:.35,…,28:.15} | +0.120 0.356 | −0.180 0.187 | **+0.101 M0.102** | **+0.109 M0.110** | +0.091 0.091 | +0.007 0.2406 |
   | 14-only | +0.119 0.369 | −0.181 0.190 | +0.116 0.116 | +0.143 0.143 | **+0.080 M0.081** | +0.010 0.2504 |

   **The pooled MAE advantage of recency comes almost entirely from the growth phase**, which is
   not the live regime. Within the plateau the ordering reverses, driven by the **trough-rebound**
   origins — and the series contains the concrete counter-example: the week ending 2026-09-26 came
   in at **395**, **26.8% below its trailing four-week mean of 539.5** (527, 563, 596, 472), and
   the next week printed **477**, a near-complete rebound. A 7-only level at that origin would have
   anchored on 395.

**What was done, and what it costs.** `{7:.50, 14:.30, 21:.20}` is taken as the midpoint of a
genuine disagreement: a real move toward recency where three measurements point, stopping well
short of the 7-only level that the one regime-matched measurement warns against. **The entire
decision is worth 0.7% of the shipped numbers**, because the re-centring at a negative `r0` damps
the longer windows most (confirm C5 / trace §7):

| level set | L0 | +1 … +4 new cases (median) | +4 cumulative |
|---|---|---|---|
| 7-day only | 64.276 | 509 444 441 438 | 12 787 |
| **shipped {7:.50,14:.30,21:.20}** | **66.018** | **523 456 453 450** | **12 837** |
| previous {7:.35,14:.30,21:.20,28:.15} | 66.502 | 527 459 456 453 | 12 849 |
| flat equal {7,14,21,28} | 66.873 | 530 462 458 457 | 12 862 |
| 14-day only | 67.364 | 533 464 462 459 | 12 874 |

(This column is run at 60 000 paths for comparability across its rows, so the shipped row differs
by 1–3 in the last digit from the 200 000-path shipped file, which reads 524 / 455 / 452 / 449 and
12 834.)

The whole column spans **12 787 … 12 874 on the +4 cumulative, a range of 0.68%**, and the move
from the previous set costs **0.09%** there and 0.7% on the weekly `new` rows. **The parameter that
looked like this round's big decision turns out to move the shipped file by less than 1%** — that
is worth saying plainly, and it is why the argument above is settled on balance rather than forced.

L0 = 66.018 is **2.0% above the trailing 7-day rate** and 5.4% below the trailing 21-day. The 2.0%
premium over the 7-day window is also the hedge against the low anchor day of §3.5.

### 4.2 The death ratio — now a small decision

The death central path is `rho × L0`. `rho` is built from two numbers measured on the series and one
named judgment parameter (trace §1):

```
D0_raw    = 0.70 x (220/7) + 0.30 x (482/14) = 0.70 x 31.42857 + 0.30 x 34.42857 = 32.328571 deaths/day
L0_raw    = 0.70 x (453/7) + 0.30 x (956/14) = 0.70 x 64.71429 + 0.30 x 68.28571 = 65.785714 cases/day
rho_short = D0_raw / L0_raw                                   = 0.491422
rho_long  = trailing 42-day deaths/cases = 1422/2853           = 0.498423
rho       = (1 - RHO_SHRINK_LONG) * rho_short + RHO_SHRINK_LONG * rho_long
          = 0.85 x 0.491422 + 0.15 x 0.498423                 = 0.492472
rho       = rho_raw * RHO_ADJ (1.000)                         = 0.492472
central death level = rho * L0 = 0.492472 * 66.01839 = 32.51223 deaths/day = 227.59 per 7 days
```

**(a) `DEATH_LEVEL_WINDOW_WEIGHTS` moved from `{7:.55, 14:.45}` to `{7:.70, 14:.30}`.** The previous
round's even blend existed for a specific structural reason — an elevated fortnight straddling the
7-day window's edge, so that the 14-day ratio sat *above* the 7-day. That is gone: the 14-day
window now carries one reverted week (0.4857) and one stale elevated one (0.5209). **The two
available measurements point in opposite directions and both are reported:**

| death-level set | whole-model death MAE (confirm C3) | direct 1-week ratio MAE (rhocheck A) | direct 4-week ratio MAE | live `rho` at s = 0.15 |
|---|---|---|---|---|
| `{7: 1.0}` | **0.2941** | 0.0363 | 0.0275 | 0.4876 |
| **shipped `{7:.70, 14:.30}`** | **0.2982** | **0.0348** | **0.0254** | **0.4925** |
| `{7:.55, 14:.45}` (previous round's) | 0.3001 | 0.0340 | 0.0246 | 0.4949 |
| `{14: 1.0}` | 0.3076 | **0.0318** | **0.0242** | 0.5033 |
| inherit the case set | 0.3027 | 0.0338 | 0.0244 | 0.4985 |

The whole-model backtest is monotone in favour of **more** recency; the direct measurement, which
isolates the ratio question and asks only which set best predicts the realised next-week ratio, is
monotone in favour of **less**. Both orderings are explicable — a smoothed ratio is a better
estimate of a noisy ratio, but `rho` is multiplied by a now 7-heavy case level, so a 14-day ratio
against a 7-day case rate is a hybrid. **`{7:.70, 14:.30}` is taken between them**, leaning to the
side the case level also leans. Live, the whole column spans `rho` 0.4876 … 0.5033 (3.2%) and the
+4 cumulative death row **6 250 … 6 279 (0.46%)**.

**(b) `RHO_SHRINK_LONG = 0.15`, lowered from 0.30.** The parameter exists to damp an excursion, and
§3.3 established there is none: the anchor week is z = −0.40, the fortnight z = +0.33, and
`rho_short` and `rho_long` are 1.4% apart. The rolling-origin backtest is monotone in favour of
less shrinkage (confirm C4):

| `RHO_SHRINK_LONG` | death bias | death MAE | live `rho` | live `new` deaths | +4 cumulative deaths |
|---|---|---|---|---|---|
| 0.00 | **+0.0396** | **0.2895** | 0.4914 | 255 221 219 216 | 6 257 |
| **0.15 — shipped** | **+0.0471** | **0.2982** | **0.4925** | **255 221 219 216** | **6 260** |
| 0.30 (previous round's) | +0.0545 | 0.3070 | 0.4935 | 256 221 220 217 | 6 261 |
| 0.45 | +0.0630 | 0.3164 | 0.4946 | 257 222 220 217 | 6 264 |
| 1.00 (discard the recent ratio) | +0.0961 | 0.3543 | 0.4984 | 259 223 222 219 | 6 270 |

and the direct ratio measurement's optimum is s = 0.0–0.3 depending on window set and horizon
(rhocheck A). **0.15 sits inside both, and the whole live range of the parameter is 0.2% of the +4
cumulative death row** — against 0.8% last round and 11% the round before. s = 0 is not taken
because the parameter is also a stabiliser for the 4-week horizon, where a single week's ratio
should not be carried unmodified; s = 0.30 is not kept because its justification has expired.

**`RHO_ADJ = 1.000` — no correction.** The residual death bias of +0.047 is left in and disclosed
(§6.1), for the same reason as last round: the previous round's sweep showed that removing it with a
level shift degrades `cov50` rather than improving it, so it is not a pure median-vs-mean artefact.
`RHO_LONG_WINDOW = 42` days: 28/35/42/49/56 give `rho_long` between 0.4944 and 0.5082 at this
anchor, so the choice is immaterial.

### 4.3 The stochastic structure

Per path (all drawn once per path unless stated):

1. **Level** multiplier `lognormal(0, LEVEL_LOGSD = 0.075)` — the three re-centred estimators span
   64.3–68.4/day, i.e. −2.6% to +3.5% about L0, and the sampling error of a 7-day mean at ~455
   cases/week is ±4.7% under pure Poisson and ±8.5% at the measured over-dispersion
   (`K_DAY_CASES` = 30). Unchanged.
2. **Growth** `r ~ r0 + GROWTH_SD · t₅`, **`GROWTH_SD = 0.025`/day**, Student-t(5) tails rescaled to
   unit variance. The window estimates of §3.2 span 0.027/day in sign-crossing disagreement
   excluding the 7- and 10-day fits; 0.025 puts a 90% interval of about ×0.76 … ×1.32 on the weekly
   factor. **This is the parameter that governs how fast the bands open with horizon.** Backtest
   PART C: 0.020 drops case `cov50` to 0.55 and cumulative `cov90` to 0.85/0.82; 0.030 lifts case
   `cov50` to 0.64 and `cov90` to 0.94, over-wide. 0.025 is kept.
3. **Random walk** on log-intensity, `RW_SD = 0.0145`/day — correlated drift that a single growth
   rate cannot represent. It is the structural counterpart of the staggered provincial epidemics
   (Ituri ~70% of cumulative cases but 46% of the last 10 days' increment, Nord-Kivu 25% of
   cumulative but 47% of the increment, Haut-Uélé sustained, Tshopo still adding, eight provinces
   and 67 health zones affected, 51 of 67 reporting a case in the prior 21 days).
4. **Regime shift**, one `lognormal(0, REGIME_SHIFT_SD = 0.075)` per path shared by all four windows
   and both metrics — a persistent step in reporting or ascertainment. **Raised from 0.050; see
   §4.4.** Health-worker strikes over unpaid wages, the funding gaps WHO flags, the contact
   follow-up fall from 87.2% to 69.8% on ECDC's measure, and the access and insecurity constraints
   are what this represents.
5. **Window reporting shock**, one `lognormal(0, WIN_SHOCK_SD = 0.140)` per window, **shared by
   cases and deaths** (they come out of the same sitrep), drawn independently across windows. Kept
   at 0.140 because this round's `+1` is again a ragged 8-day bridge containing a Sunday at each
   end. The weekly scatter about the fitted exponential of §3.4 supports ≈0.075–0.10 for ordinary
   wobble; the remainder is the gap and revision hazard.
6. **Missed horizon report**, `MISS_PROB = 0.05` per horizon date, 25% of misses lasting two days
   rather than one (§3.5). Missed days are picked up by the following window, so the mechanism
   re-allocates counts between windows rather than destroying them, and the cumulative identities
   hold on every path.
7. **Counting noise**: window total ~ NegBin(mean, k = `K_DAY_CASES`(30) × n_days) for cases, and
   `K_DAY_DEATHS`(50) × n_days for deaths given the realised case count — the measured daily
   dispersions of §3.4 aggregated over the window.
8. **Deaths**: `mean_d = rho_path × (case intensity, DEATH_LAG_DAYS = 0) × window shock × regime ×
   dev^0.85`, where `dev` is the realised case count divided by its own mean.
   `DEATH_CASE_NOISE_SHARE = 0.85` is what makes deaths **track the realised noisy case count**
   rather than carry independent noise. `rho` drifts at `RHO_BETA = −0.002`/week relative with a
   fat-tailed slope, `RHO_SLOPE_SD = 0.036`, plus `RHO_EPS_SD = 0.070` per-window noise with
   Student-t(4) tails (`RHO_EPS_DF = 4.0`), clipped to [0.25, 0.80]. All unchanged; sweep S3
   confirms (§6.1).
9. **Bulk reclassification hazard** `0.0040`/day (one event in 177 days, discounted because 108
   dump-free days have followed and the suspected-case pipeline stands at 539 per the Wikipedia
   summary), median size 250 extra cases, log-sd 0.55, with 60% of them deaths — the 2026-07-22
   step's own within-step ratio was 236/369 = 0.640.

### 4.4 The one real width change: `REGIME_SHIFT_SD` 0.050 → 0.075, and why

**This change was found by scoring something the previous rounds did not score.**
`numbers_priorcheck_2026-11-10.py` now scores the shipped `cumulative` rows as well as the `new`
rows, across all fifteen prior rounds. The result:

| | n | bias | MAE (log) | cov50 | **cov90** |
|---|---|---|---|---|---|
| cumulative cases, +1 / +2 / +3 / +4 | 14/13/12/11 | −0.000 / −0.002 / −0.003 / −0.006 | 0.018 / 0.034 / 0.047 / 0.063 | 0.50/0.46/0.42/0.64 | **0.93 / 0.77 / 0.75 / 0.73** |
| cumulative deaths, +1 / +2 / +3 / +4 | 14/13/12/11 | +0.002 / +0.003 / +0.003 / +0.001 | 0.021 / 0.039 / 0.051 / 0.066 | 0.43/0.31/0.50/0.47 | **0.86 / 0.85 / 0.83 / 0.82** |
| `new` cases, +1 / +2 / +3 / +4 | 14/13/12/11 | +0.008 / +0.011 / +0.028 / +0.039 | — | 0.50/0.54/0.58/0.64 | 1.00 / 0.85 / 1.00 / 0.91 |

The **cumulative** medians have been essentially unbiased, but the **cumulative 90% bands have been
running too narrow at +2…+4** (0.73–0.85 against a 0.90 target) while the `new` bands sat on target.
That is a statement about the **dependence between horizons**, not about per-window width: if
paths that run high in one week are more persistently correlated with the next than the model lets
them be, the four-increment sum concentrates too much.

`REGIME_SHIFT_SD` is the per-path component **shared by all four windows and both metrics**. A
shared multiplier carries one-for-one into the four-increment sum, whereas the independent window
shock averages down in it, so raising the shared term widens the sum proportionally about twice as
much as it widens any single window. Measured at this anchor, moving it 0.050 → 0.075 widens the
`+1` single-window case spread by 3.0% and the `+4` single-window spread by 0.8%, but the spread of
the **four-increment sum** by 1.7% — and what that buys in *coverage*, which is what was actually
wrong, is what sweep S2 isolates:

| `REGIME_SHIFT_SD` | cases `new` cov50/cov90 | deaths `new` cov50/cov90 | **cum cases cov90** | **cum deaths cov90** |
|---|---|---|---|---|
| **0.050 (previous round's)** | 0.61 / 0.92 | 0.53 / 0.92 | **0.89** | **0.86** |
| 0.065 | 0.61 / 0.92 | 0.53 / 0.92 | 0.89 | 0.88 |
| **0.075 — shipped** | **0.61 / 0.92** | **0.53 / 0.92** | **0.92** | **0.88** |
| 0.090 | 0.62 / 0.92 | 0.55 / 0.92 | 0.92 | 0.88 |
| 0.105 | 0.62 / 0.92 | 0.55 / 0.92 | 0.92 | 0.89 |

It does what it was meant to: cumulative `cov90` 0.89 → 0.92 (cases) and 0.86 → 0.88 (deaths)
**with `new` coverage unmoved at 0.61/0.92 and 0.53/0.92**. Beyond 0.075 there is no further
cumulative gain and the case `new` `cov50` starts to drift up from 0.61 to 0.62. **0.075 is taken.** Backtest PART F
separately confirms that *re-allocating* width between the shared term and the independent window
shock at fixed total does nothing (cumulative `cov90` stays at 0.91/0.85 across three such pairs),
so a genuine small increase was required rather than a re-balance.

Honest caveat: with 11–14 points per cell the prior-round cumulative `cov90` figures carry a
standard error of about 0.08, and the same observed cumulative value is re-scored by several rounds,
so the effective sample is smaller still. **This is a mild, consistent signal treated with a mild,
targeted change**, not a strong one.

### 4.5 Dependence between horizons

The four intervals are **not independent**. Each path draws one level multiplier, one regime shift,
one growth rate and one continuous random walk, and the growth rate persists (damped) across all
four weeks. Measured on the shipped simulation (`numbers_trace_2026-11-10.py` §2), the Spearman rank
correlation of `new` cases between horizons is

```
        +1      +2      +3      +4
 +1   1.000   0.442   0.474   0.471
 +2   0.442   1.000   0.682   0.712
 +3   0.474   0.682   1.000   0.780
 +4   0.471   0.712   0.780   1.000
```

+1 is the least correlated with the rest because the independent window shock (0.140) dominates over
eight days while the persistent growth rate has barely had time to act; by +3/+4 the compounding
growth term dominates and the correlation rises to 0.78. Within a window, cases and deaths are
correlated (Spearman) **0.80 → 0.91** across +1 → +4, because they share the window shock and deaths
track the realised case count. The window shock is **the one deliberately independent component**:
reporting wobble mostly re-allocates counts between weeks rather than creating them, so it should
partly average out of the cumulative — which is precisely why §4.4's fix had to go into the *shared*
term instead.

Cumulative is accumulated **on each path** (`cum = anchor + cumsum(new)`) and only then quantiled.
Quantiles are therefore never added across horizons. Only at +1 does `cumulative = anchor + new`
hold quantile-by-quantile; the generator re-asserts that identity exactly after rounding, and the
validator confirms it at all 19 quantiles for both metrics.

---

## 5. Intervention effects within the window

Assessed at the population level and **not** added as a separate term.

*Pharmaceutical.* There is still **no licensed vaccine and no specific licensed treatment for
Bundibugyo virus disease**, and no public statement to the contrary appeared before this cutoff.
Two population-level programme facts are on the record and both are assessed as too small and too
late to bend a national reported curve inside this window: the Ervebo trial opened 2026-07-31 with
**2 007** health and frontline workers vaccinated as of 2026-09-06 (no newer figure published), and
a **combined Phase 2/3 trial launched 2026-10-23**, with three candidate vaccines approved for
inclusion as of 2026-11-06. A trial that began three weeks before the anchor cannot move a national
series running at ~455 confirmed cases/week within four weeks: enrolment, any protective effect and
the reporting lag between transmission and a confirmed count all fall largely outside the horizon.
**No pharmaceutical step-change is modelled, and none is assumed to be missing.**

*Non-pharmaceutical.* Case finding, isolation, contact tracing and safe burial are already running,
and their net effect is **already visible in the fitted long-run decline** — the ×0.983–0.985/week of
§3.2 over 70–84 days *is* the observed net response effect. Adding a further effect on top would
double-count the same signal. WHO's 2026-11-06 DON reports a **substantial scale-up across response
pillars** and, for the first time, "**some areas seeing a slight decline**"; that is the kind of
change that shows up as a gradual bend rather than a step and is inside the damped-growth envelope
already. Several population-level items point the other way and are carried as spread, not as a
median: **contact follow-up has deteriorated** (ECDC 87.2% at 2026-10-29 → **69.8%** at 2026-11-07;
WHO's 14-day daily average 86% against a 95% target, with Tshopo at 71% and Nord-Kivu at 82%);
**335 of the 512 deaths since 21 October occurred in communities** rather than treatment centres,
indicating late detection; **51 of 67 affected health zones reported a case in the prior 21 days**;
critical funding gaps; and M23/ADF/CODECO fighting, displacement and attacks on burial teams limit
access. **No turning point is imposed in either direction**; the series shows a step down in late
September, five flat weeks, and now a second step down, not a break.

---

## 6. Calibration, the baselines, and the prior rounds scored

### 6.1 Rolling-origin backtest (`numbers_confirm_2026-11-10.py` C1, at the shipped parameters)

The **identical** estimator and simulator are replayed at **19** historical pseudo forecast dates
(every Tuesday 2026-06-30 → 2026-11-03). At each origin the series is truncated at
**origin − `REPORT_LAG` = 3 days**, because at real forecast time the feed lags the forecast date.
With Tuesday origins that lag reproduces **exactly this round's frame** — the script prints the
anchor weekday and bridge length at every origin and **all 19 are Saturday / 8 days**. Each origin
re-derives its own anchor and horizons by the shipped rules and is scored against whatever the
series has since reported, counting a window only when both endpoints are reported dates for that
metric — **66 case points and 66 death points** for `new`, and the same 66/66 for `cumulative`, at
30 000 paths per origin.

| | n | bias (mean log obs/median) | MAE (log) | cov50 | cov90 |
|---|---|---|---|---|---|
| cases `new`, all | 66 | **+0.0067** | 0.2401 | **0.61** | **0.92** |
| deaths `new`, all | 66 | **+0.0471** | 0.2982 | **0.58** | **0.92** |
| cases `cumulative`, all | 66 | +0.0096 | 0.0620 | 0.52 | **0.92** |
| deaths `cumulative`, all | 66 | +0.0316 | 0.0892 | 0.52 | **0.89** |
| cases `new` +1 / +2 / +3 / +4 | 18/17/16/15 | +0.007 / +0.014 / +0.014 / −0.009 | — | 0.50/0.71/0.62/0.60 | 0.89/0.94/0.94/0.93 |
| deaths `new` +1 / +2 / +3 / +4 | 18/17/16/15 | +0.043 / +0.058 / +0.053 / +0.033 | — | 0.56/0.59/0.69/**0.47** | 0.89/0.94/0.94/0.93 |
| cases `cum` +1 / +2 / +3 / +4 | 18/17/16/15 | +0.004 / +0.008 / +0.012 / +0.015 | — | 0.50/0.59/0.50/0.47 | 0.89/0.88/0.94/1.00 |
| deaths `cum` +1 / +2 / +3 / +4 | 18/17/16/15 | +0.015 / +0.028 / +0.039 / +0.047 | — | 0.56/0.53/0.50/0.47 | 0.89/0.88/0.94/0.87 |

PIT deciles: cases `new` `[3,7,12,5,4,12,6,10,3,4]`, deaths `new` `[2,4,14,7,5,6,10,7,4,7]`,
cases `cum` `[5,8,8,9,3,8,4,10,4,7]`, deaths `cum` `[5,6,6,10,6,3,10,4,5,11]`. The case histogram is
acceptably flat. The death histogram retains a **decile-3 bulge (14)** — "a mild systematic
over-prediction in the lower-middle of the distribution" — which is the same residual the +0.047
bias reports from the other side. **The death side remains the weaker half of this forecast**, and
§4.2 explains why `RHO_ADJ` is not used to paper over it.

**Three weaknesses stated rather than tuned away.**
(a) Case `new` `cov50` is **0.61** against a 0.50 target (66 autocorrelated points, SE ≈ 0.06, so
≈1.8 SE wide). Narrowing it — `GROWTH_SD` 0.020 — would drop cumulative `cov90` to 0.85/0.82, the
corner §4.4 just repaired, so it is left.
(b) Death `new` `cov50` at +4 is **0.47**, improved from 0.36 last round and 0.40 at the inherited
block, but the whole death `cov50` is now 0.58. Sweep S3 shows raising `RHO_SLOPE_SD` to 0.045 and
`RHO_EPS_SD` to 0.080 would lift the +4 corner to 0.53 while pushing the overall figure to 0.58 and
+1/+3 further above target; the widths are kept where they are.
(c) **The model under-predicts in the plateau phase.** `numbers_phasecheck_2026-11-10.py` A gives,
for the shipped block, case bias **+0.109** over the 14 plateau-phase points (+0.126 at the
trough-rebound origins, +0.087 at the late-plateau origins) and death bias +0.158. Baseline B1 has
the same sign there (+0.091 / +0.124). **Every level set in §4.1 shows it**, so it is not a level-set
artefact; it is mostly the September decline-extrapolation episode. **No correction is applied** —
classifying regimes retrospectively and fitting to 14 overlapping points from one of them is how
over-fitting happens — but it is the reason the central path is left at the anchor week's own rate
rather than pushed below it, and the reason the upper half of the distribution is left generous
(§7.2).

**Report-lag sensitivity** (confirm C7, shipped parameters):

| frame | `+1` bridge | cases `new` bias / MAE / cov50 / cov90 | deaths `new` bias / MAE / cov50 / cov90 | cum cov90 (C/D) |
|---|---|---|---|---|
| `REPORT_LAG` = 2 | 7–8 d | +0.014 / 0.222 / 0.62 / 0.92 | +0.054 / 0.287 / 0.61 / 0.92 | 0.92 / 0.88 |
| **`REPORT_LAG` = 3 (this round's frame)** | 8 d | **+0.007 / 0.240 / 0.61 / 0.92** | **+0.047 / 0.298 / 0.58 / 0.92** | **0.92 / 0.89** |
| `REPORT_LAG` = 4 | 9–10 d | +0.017 / 0.249 / 0.59 / 0.94 | +0.066 / 0.316 / 0.55 / 0.91 | 0.95 / 0.91 |

The 90% bands hold up across all three frames and the central bias stays within ±0.02 for cases and
+0.05 to +0.07 for deaths, so the calibration is not an artefact of the particular lag.

### 6.2 The baselines this forecast has to beat (`numbers_confirm_2026-11-10.py` C2)

Three series-only baselines were built and replayed over the **same 19 origins and the same 66
points** as the model, with the `+1` window scaled to the bridging-interval length in every case:

| baseline | case bias | case MAE | death bias | death MAE |
|---|---|---|---|---|
| **B1** last 7-day total held flat | +0.0728 | **0.2296** | +0.0888 | **0.2839** |
| **B2** growth of the last two weekly totals continued | −0.0471 | 0.5227 | −0.0912 | 0.5719 |
| **B3** 8-week log-linear weekly trend continued | −0.1536 | 0.3013 | −0.4084 | 0.5467 |
| **MODEL (shipped)** | **+0.0067** | 0.2401 | **+0.0471** | 0.2982 |

Read honestly:

- **B2 is hopeless** (MAE 0.52–0.57): a two-week ratio is almost pure noise in this series and
  extrapolating it four weeks is destructive. Beaten by a factor of two on both metrics. At this
  anchor it would project 459/362/326/294 cases and 206/151/127/107 deaths, because the last two
  weekly totals were 503 and 453 — i.e. it turns one 10% dip into a −10%/week collapse.
- **B3 is badly biased** (−0.15 cases, −0.41 deaths): the 8-week trend keeps projecting the growth
  phase. Beaten on both bias and MAE for both metrics.
- **B1 is the hard one**, as the published rolling-origin evaluation of this outbreak also found.
  The model **loses to B1 on MAE** (0.240 vs 0.230 for cases, 0.298 vs 0.284 for deaths) while
  carrying **one-eleventh of its case bias** (+0.007 vs +0.073) and **53% of its death bias**
  (+0.047 vs +0.089).

**The matched-bias comparison, which is the fair one.** An MAE gap read across a bias gap is not
informative, so the model was re-run in the configuration whose bias is closest to B1's — pure
growth persistence and no ratio shrinkage, `GROWTH_PERSISTENCE_WEIGHT = 1.0`,
`RHO_SHRINK_LONG = 0.0` — and scored over the same points:

| | bias | MAE |
|---|---|---|
| **cases** — model at matched bias | +0.0749 | **0.2255** |
| **cases** — B1 | +0.0728 | 0.2296 |
| **deaths** — model at matched bias | +0.1075 | **0.2809** |
| **deaths** — B1 | +0.0888 | 0.2839 |

**At comparable bias the model beats B1 on case MAE (0.2255 vs 0.2296) and on death MAE (0.2809 vs
0.2839).** So the shipped configuration's MAE deficit is not a deficiency relative to the baseline —
it is **the price paid, deliberately, for removing 0.068 of case bias and 0.060 of death bias.**
That trade is the right one here for three reasons: a bias of +0.073 is a systematic 7.5% shift of
the *whole* predictive distribution, which costs interval coverage as well as point accuracy;
because `cumulative` compounds four increments, a +7.5% per-window bias becomes a ≈7.5% error in
every `cumulative` row, where a symmetric MAE difference of 0.010 in log units largely cancels; and
B1 produces **no intervals at all**, so it cannot answer the question this task asks. No attempt was
made to blend the two, because tuning a blend on 66 overlapping points would be over-fitting.

At this anchor the baselines sit at (diag J, confirm C2): **B1** 518 / 453 / 453 / 453 new cases and
251 / 220 / 220 / 220 deaths (+4 cumulative 12 797 and 6 234); **B2** 459 / 362 / 326 / 294 cases and
206 / 151 / 127 / 107 deaths (12 361 and 5 914); **B3** 567 / 503 / 510 / 518 cases and
293 / 263 / 269 / 276 deaths (13 017 and 6 425). The shipped medians (524 / 455 / 452 / 449 and
256 / 222 / 219 / 216) sit **within 1% of B1 on both metrics at every horizon**, between B2 and B3,
with a mild downward tilt B1 does not have. §7.2 gives the percentile of each.

### 6.3 The prior rounds of this task (`numbers_priorcheck_2026-11-10.py`)

Across all fifteen previous rounds, **100 `new` windows have now closed completely** (50 per metric),
and **100 `cumulative` rows** (50 per metric). A window is counted only when **both** its endpoints
are reported dates for that metric — no interpolation is used in scoring.

| | n | mean log(obs/median) | median ratio | MAE (log) | cov50 | cov90 |
|---|---|---|---|---|---|---|
| `new` cases | 50 | +0.020 | 1.02 | 0.211 | 0.56 | 0.94 |
| `new` deaths | 50 | +0.042 | 1.01 | 0.216 | 0.54 | 0.94 |
| `new` cases, last 5 rounds | 14 | **+0.206** | — | 0.210 | 0.71 | 0.93 |
| `new` deaths, last 5 rounds | 14 | **+0.246** | — | 0.249 | 0.50 | 0.93 |
| `cumulative` cases | 50 | −0.003 | — | 0.039 | 0.50 | **0.80** |
| `cumulative` deaths | 50 | +0.003 | — | 0.043 | 0.44 | **0.84** |

Over the whole record the `new` medians have been **essentially unbiased** (+0.02 cases, +0.04
deaths) and the 90% bands slightly wide (0.94). The cumulative medians are **unbiased to three
decimal places** and their 90% bands too narrow — the finding that drove §4.4. The last five rounds
run systematically low (+0.21 cases, +0.25 deaths), but that aggregate is still dominated by
2026-09-29, which forecast a continuing steep decline that stalled and whose +3/+4 windows came in
at ratios of 1.79–2.32.

**What has closed since the previous round was issued** — the week 2026-10-25 → 2026-11-01 (472
cases, 239 deaths), scored once per round that forecast it:

| round | hz | metric | observed | prior median | ratio | ≈ pctile | in 50% | in 90% |
|---|---|---|---|---|---|---|---|---|
| 2026-10-06 | +4 | cases | 472 | 416 | 1.135 | 62 | yes | yes |
| 2026-10-06 | +4 | deaths | 239 | 197 | 1.213 | 67 | yes | yes |
| 2026-10-13 | +3 | cases | 472 | 457 | 1.033 | 54 | yes | yes |
| 2026-10-13 | +3 | deaths | 239 | 218 | 1.096 | 60 | yes | yes |
| 2026-10-20 | +2 | cases | 472 | 486 | 0.971 | 46 | yes | yes |
| 2026-10-20 | +2 | deaths | 239 | 228 | 1.048 | 56 | yes | yes |
| 2026-10-27 | +1 | cases | 568 (8 d) | 565 | **1.005** | 51 | yes | yes |
| 2026-10-27 | +1 | deaths | 285 (8 d) | 293 | **0.973** | 46 | yes | yes |

Also closed: the cumulative rows dated 2026-11-01 — the 2026-10-27 round's `+1` cumulative medians
were **10 529 cases / 5 134 deaths** against actuals of **10 532 / 5 126** (ratios 1.0003 and
0.9984, both at the 46th–51st percentile), and the 2026-10-20 round's `+2` cumulative **10 527 /
5 062** (ratios 1.0005 / 1.0126). **Eight of eight new windows and four of four cumulative rows
inside the 50% band — the best single week of scoring in the record.**

**The previous round's `+1` window, which has not quite closed.** Its horizon date 2026-11-08 is one
day beyond the series' last reported date (2026-11-07), so it cannot be scored exactly. Seven of its
eight days have elapsed; pro-rating the elapsed part to the full window gives:

| 2026-11-03 round, `+1` 2026-10-31 → 2026-11-08 | elapsed | observed in 7 d | pro-rated to 8 d | prior median | ratio |
|---|---|---|---|---|---|
| cases | 7/8 d | 453 | 517.7 | 570 | **0.908** |
| deaths | 7/8 d | 220 | 251.4 | 294 | **0.855** |

(The three other rounds with a window ending 2026-11-08 pro-rate, on six of seven elapsed days, to:
2026-10-27 `+2` 0.907 cases / 0.891 deaths; 2026-10-20 `+3` 0.926 / 1.004; 2026-10-13 `+4` 0.993 /
1.054.)

**What the comparison says, and what changed because of it.**

1. **The previous round over-predicted, by about 9% on cases and 15% on deaths.** The decomposition
   matters. Its `rho` was 0.5200 and the week realised 0.4857 — **7.1% of the death miss is the
   ratio**; the other ~9% is the case level, shared with the case metric. **On the case side there
   was no better choice available ex ante**: at that anchor the trailing 7-day rate was 71.86/day,
   the *highest* of the four windows, so a more recency-weighted level would have been **worse**,
   not better. The case miss is a genuine level change arriving inside the window, not an estimator
   error, and nothing on the case side was changed because of it.
2. **On the death side the shrinkage call was wrong, and it has been reversed — but only partly
   because it was wrong.** Even `RHO_SHRINK_LONG = 1.0` would have given 0.5023 at that anchor, 3.4%
   above the realised 0.4857, so **at most 3.5 of the 7.1 percentage points of ratio error was the
   parameter**; the rest was a genuinely low week. `RHO_SHRINK_LONG` goes 0.30 → **0.15** and the
   death level set goes `{7:.55,14:.45}` → **`{7:.70,14:.30}`**, both in the direction the error
   points and both now supported by the backtest independently (§4.2) — and both, this round, worth
   under 0.5% of the shipped death rows, because the excursion they were built for has gone.
3. **The real change this round is the one the prior-round check surfaced, not the one the miss
   pointed at.** Scoring the `cumulative` rows for the first time showed their 90% bands running at
   0.73–0.85 at +2…+4 against a 0.90 target while the `new` bands were on target.
   `REGIME_SHIFT_SD` goes 0.050 → **0.075** (§4.4), which lifts backtest cumulative `cov90` to
   0.92/0.89 without moving the `new` bands.
4. **The case level set moves toward recency**, 7-day weight 0.35 → 0.50, on the pooled backtest,
   the dip-persistence measurement and the published evaluation — against the plateau-phase
   sub-sample, which mildly prefers the old set. §4.1 states both sides and the 0.7% the decision is
   worth.
5. **The 2026-09-29 round's two `+4` misses remain the only two outturns outside a 90% band in the
   whole 100-window record.** That round forecast a continuing steep decline that stalled within a
   week. Nothing here is tuned to that episode, but it is why `GROWTH_SD` is kept generous, why the
   shipped growth blend is shrunk 55% toward persistence, and why §8 item 3 refuses to impose a
   turning point on the back of one low week.

---

## 7. Tracing every CSV value

### 7.1 The deterministic central path (`numbers_params_2026-11-10.json`, `numbers_trace_2026-11-10.json` §2)

`mu(t) = L0 · exp(r0 · Σ_{k≤t} 0.85^((k−1)/7))` with **L0 = 66.01839** and **r0 = −0.001940604**;
deaths are `rho · mu` with **rho = 0.492472** and no lag:

| horizon | days | Σ mu = central `new` cases | central `new` deaths | shipped median cases | shipped median deaths |
|---|---|---|---|---|---|
| +1 | **8** | **523.80** | **257.96** | **524** | **256** |
| +2 | 7 | **452.76** | **222.97** | **455** | **222** |
| +3 | 7 | **448.43** | **220.84** | **452** | **219** |
| +4 | 7 | **444.78** | **219.04** | **449** | **216** |

The simulated medians reproduce the deterministic path to within 0.8% for cases and 1.4% for deaths;
the small differences are the median-vs-mean shift of a right-skewed compounded distribution, the
downward pull of the missed-report mechanism and the upward pull of the dump hazard, acting in
opposite directions. **On a per-day basis the four windows are 65.47, 64.68, 64.06, 63.54
cases/day** — the central path declines 3.0% in total from +1 to +4; the `+1` figure is larger only
because its window is 8 days (524 × 7/8 = 459, almost the same weekly rate as +2).

Cumulative medians follow by path-wise accumulation, **not** by adding medians:
10 920 + 524 = **11 444** at +1 (this identity holds at *every* quantile, by construction), then
**11 910**, **12 374**, **12 834**. Deaths: 5 323 + 256 = **5 579**, then **5 808**, **6 035**,
**6 259**. The implied median deaths/cases per window is 0.4916 / 0.4902 / 0.4897 / 0.4885 — the
`RHO_BETA` drift, visible and small — and the implied cumulative reported CFR on 2026-12-06 is
**0.488**, against 0.48745 at the anchor.

Central 50% bands, which are the more useful statement than the 90%:

| | +1 (11-15, 8 d) | +2 (11-22) | +3 (11-29) | +4 (12-06) |
|---|---|---|---|---|
| cases `new` 50% | 449 – 611 | 367 – 565 | 344 – 594 | 324 – 620 |
| deaths `new` 50% | 212 – 309 | 173 – 283 | 161 – 297 | 150 – 309 |
| cases `cumulative` 50% | 11 369 – 11 531 | 11 767 – 12 081 | 12 139 – 12 660 | 12 488 – 13 264 |
| deaths `cumulative` 50% | 5 535 – 5 632 | 5 728 – 5 904 | 5 909 – 6 192 | 6 077 – 6 491 |

### 7.2 Where the named scenarios fall in the shipped distribution

Each scenario carries the **anchor-week totals (453 cases, 220 deaths**, Saturday-to-Saturday)
forward at a stated weekly factor, scaled to each window's own length
(`numbers_trace_2026-11-10.py` §6). Note the shipped median is **not** one of these rows: its level
is the weighted trailing blend L0 = 462.1/week, 2.0% above the anchor week's own 453, which is why
it sits above "flat persistence" at +1 despite a negative growth rate.

| scenario | ×/week | +1 | +2 | +3 | +4 | percentiles of `new` cases | +4 cum cases | pctile |
|---|---|---|---|---|---|---|---|---|
| +10%/week re-acceleration | 1.100 | 577 | 556 | 611 | 672 | 67 / 73 / 77 / 80 | 13 336 | 78 |
| 7-week weekly regression | 1.0245 | 532 | 477 | 489 | 501 | 53 / 56 / 58 / 59 | 12 919 | 56 |
| 56-day QP fit continues | 1.0125 | 525 | 465 | 471 | 477 | 51 / 53 / 54 / 55 | 12 858 | 52 |
| **SHIPPED MEDIAN** (level blend) | — | **524** | **455** | **452** | **449** | **50 / 50 / 50 / 50** | **12 834** | **50** |
| 42-day QP fit continues | 1.0030 | 519 | 456 | 457 | 459 | 49 / 50 / 51 / 52 | 12 811 | 48 |
| 35-day QP fit continues | 1.0001 | 518 | 453 | 453 | 453 | 48 / 50 / 50 / 51 | 12 797 | 47 |
| **flat persistence (B1)** | 1.000 | 518 | 453 | 453 | 453 | 48 / 49 / 50 / 51 | 12 797 | 47 |
| anchor week at the shipped growth rate | 0.9865 | 510 | 440 | 434 | 428 | 45 / 46 / 46 / 46 | 12 732 | 43 |
| 12-week weekly regression | 0.9833 | 508 | 437 | 430 | 423 | 45 / 45 / 45 / 45 | 12 717 | 42 |
| 84-day QP fit continues | 0.9827 | 507 | 436 | 429 | 421 | 45 / 45 / 45 / 45 | 12 714 | 41 |
| 28-day QP fit continues | 0.9605 | 494 | 415 | 399 | 383 | 40 / 39 / 38 / 37 | 12 612 | 34 |
| 21-day QP fit continues | 0.9143 | 467 | 374 | 342 | 313 | 31 / 27 / 24 / 23 | 12 416 | 20 |
| renewed −15%/week decline | 0.850 | 430 | 320 | 272 | 231 | 19 / 14 / 11 / 9 | 12 173 | 8 |
| 14-day QP fit continues | 0.8436 | 426 | 315 | 265 | 224 | 18 / 13 / 10 / 8 | 12 150 | 7 |

**This is the single most useful table for judging the forecast.** The shipped median sits **3
percentile points above flat persistence** at the +4 cumulative, because the level blend's +2.0%
premium slightly outweighs the −1.35%/week drift. A reader who believes the 14–21-day fits and
thinks the decline has resumed should read the **7th–20th percentile** (+4 weekly new cases ≈
224–313, +4 cumulative ≈ 12 150–12 416); a reader who believes the five-week plateau will simply
resume at ~480–500 should read the **52nd–58th** (+4 weekly new cases ≈ 477–489, cumulative ≈
12 858–12 919). Both are inside the 50% band by design.

The death table runs in parallel, holding the shipped case path fixed:

| assumed weekly d/c ratio | +1 | +2 | +3 | +4 | percentiles of `new` deaths |
|---|---|---|---|---|---|
| 21-day trailing ratio 0.5201 | 273 | 237 | 235 | 234 | 59 / 57 / 57 / 56 |
| 13-week mean 0.5045 | 264 | 230 | 228 | 227 | 55 / 54 / 54 / 54 |
| 14-day trailing ratio 0.5042 | 264 | 229 | 228 | 226 | 55 / 54 / 53 / 54 |
| 42-day trailing ratio 0.4984 | 261 | 227 | 225 | 224 | 53 / 53 / 53 / 53 |
| **shipped rho 0.4925** | **258** | **224** | **223** | **221** | **51 / 52 / 51 / 52** |
| cumulative reported CFR 0.4875 | 255 | 222 | 220 | 219 | 50 / 50 / 51 / 51 |
| anchor week's own 0.4857 | 254 | 221 | 220 | 218 | 49 / 50 / 50 / 51 |

Every one of those readings is between the **49th and 59th percentile** of the shipped distribution
— i.e. **the whole live range of the death-ratio question sits inside the shipped 20% interval**,
against last round's 36th–56th. The shipped `rho` is within 1.4% of simply holding the anchor week's
own ratio and within 1.2% of the cumulative reported CFR.

Other probabilities from the shipped distribution (`numbers_trace_2026-11-10.py` §4):
P(the +4 week is lower than the +2 week) = **0.52**; P(every one of the four windows comes in below
the anchor-week rate of 453) = **0.23**, P(all four above) = **0.25**; P(+4 weekly new cases < 350)
= 0.30; P(> 550) = 0.33; P(cumulative cases cross 11 500 by 2026-11-15) = **0.33**, cross 12 000 by
2026-11-22 = **0.36**; P(cumulative cases on 2026-12-06 > 12 000) = **0.97**, P(> 12 500) = **0.74**,
P(> 13 000) = **0.39**, P(> 13 500) = 0.17; P(cumulative deaths on 2026-12-06 > 6 000) = **0.84**,
P(> 6 250) = **0.51**, P(> 6 500) = 0.24; P(the implied +2 window d/c ratio exceeds 0.55) = 0.23,
P(it falls below 0.45) = 0.31.

### 7.3 Why the bands widen the way they do

| | +1 (8 d) | +2 | +3 | +4 |
|---|---|---|---|---|
| cases `new` 90% band | 359–778 | 263–799 | 222–924 | 190–1 053 |
| implied log-sd | 0.235 | 0.338 | 0.434 | 0.521 |
| as a ratio to the median | ×0.69 … ×1.49 | ×0.58 … ×1.76 | ×0.49 … ×2.04 | ×0.42 … ×2.35 |
| deaths `new` 90% band | 158–411 | 117–416 | 98–478 | 84–542 |
| implied log-sd | 0.291 | 0.386 | 0.482 | 0.567 |
| cases `cumulative` 90% band | 11 279–11 698 | 11 591–12 415 | 11 850–13 255 | 12 070–14 241 |
| implied log-sd | 0.011 | 0.021 | 0.034 | 0.050 |
| deaths `cumulative` 90% band | 5 481–5 734 | 5 632–6 092 | 5 758–6 510 | 5 862–6 998 |
| implied log-sd | 0.014 | 0.024 | 0.037 | 0.054 |

At +1 the width is dominated by the window reporting shock (0.140), the shared level/regime
uncertainty (0.075 and 0.075, combining to a 0.106 shared log-sd) and counting noise; the growth
rate has had only eight days to diverge. From +2 the persistent growth-rate uncertainty compounds,
and by +4 it dominates: the `new` band spans ×0.42 … ×2.35 of the median.

**The like-for-like effect of this round's one width change**, re-running the shipped block at
`REGIME_SHIFT_SD` = 0.050 and 0.075 on this same anchor: `new` case log-sd
0.228/0.331/0.429/0.516 → **0.235/0.338/0.434/0.521** (+3.0% / +2.0% / +1.1% / +0.8%), and the
log-sd of the four-increment *sum* 0.317 → **0.322** (+1.7%). The cumulative-row log-sds in the
table above are much smaller than the `new` ones only because the 10 920 already banked at the
anchor is certain and dilutes them. A cross-round comparison of absolute band widths is not
meaningful here — the anchor is 4.3% larger and the weekly increments 10% smaller than last
round's — so the evidence that the change did what was wanted is the backtest coverage of §4.4
(cumulative `cov90` 0.89 → 0.92 and 0.86 → 0.88, `new` coverage unmoved), not these widths. Deaths are 9–24% wider than cases at every horizon
because the ratio carries its own slope and fat-tailed noise on top of the shared case spread. The
+4 horizon reaches **29 days — beyond the 21-day maximum operational horizon that the published
rolling-origin evaluation of this outbreak recommends**, which is itself a reason the +4 band is
this wide.

Cumulative bands are proportionally far tighter (+4: 12 070–14 241 around 12 834, ×0.94 … ×1.11)
because the 10 920 already banked at the anchor is certain; the uncertainty applies only to the
~1 900-case increment.

### 7.4 How to re-derive any single CSV cell

Row `cases,new,+2` column `hi70`, for example, is the 85th percentile of
`simulate(...)["new_c"][:, 1]` under seed 20261110 with the `PARAMS` block as printed in
`numbers_params_2026-11-10.json`; nothing between the series and that number is hand-entered. Run
`python3.13 reasoning/code/numbers_forecast_2026-11-10.py` to reproduce the whole file
byte-for-byte (md5 `42dd0912…`), and `python3 reasoning/code/numbers_validate_2026-11-10.py` to
re-check it (1134 checks).

---

## 8. Key assumptions, and where the data are thin

1. **The case series settles at ≈450–460/week, i.e. at the anchor week's own rate rather than at the
   six-week mean of 475.5, and drifts down 1.35%/week from there.** This is the largest case-side
   assumption and the data genuinely disagree about it: the 14-day fit says −15.6%/week, the 21-day
   −8.6%, the 28-day −4.0%, the 35–56-day fits say flat to +2.1%, the 70- and 84-day say −1.5 to
   −1.7%, the four-week block comparison says **+2.2%**, and the three-week weekly regression says
   −5.7%. The central path takes a blend across seven windows (−3.0%/week) shrunk 55% toward
   persistence (−1.35%/week before damping), on a level that is 2.0% above the trailing 7-day rate
   and 5.4% below the trailing 21-day. §7.2 gives the percentile of every alternative.
2. **The anchor week's step down is real rather than a reporting artefact.** The supporting evidence
   is that the rolling 7-day total sat at 452–475 across the seven daily origins ending
   2026-11-01 … 2026-11-07, against 489–538 across the five ending 2026-10-27 … 2026-10-31 — it is a week-long shift, not one print. The qualifier is that the
   anchor *day* posts +42 cases and +21 deaths, about a third below trend on both metrics; that is
   inside the observed Saturday range (nine recent Saturdays: 40–102 cases) and the cumulative
   ledger means a low day creates no backlog, but it is the reason the level is **not** set from the
   7-day window alone.
3. **The elevated death:case regime is over and is not carried forward.** `rho` = 0.4925 sits
   between the anchor week's 0.4857 and the 42-day 0.4984, within 1.2% of the cumulative reported
   CFR. The whole live range of the death-ratio question — every trailing window from 7 to 70 days,
   at every value of `RHO_SHRINK_LONG` — spans rho 0.4857 … 0.5201 and moves the +4 cumulative death
   row by about **1%** (6 236 … 6 302 against a shipped 6 259), sitting between the 49th and 59th percentile of the shipped distribution. **If
   the elevated ratio returns in full (0.52), the death rows are about 5% low; if the ratio falls
   further to 0.47, about 4% high.**
4. **No turning point is imposed, in either direction.** The growth random walk and the Student-t
   growth draw let paths re-accelerate or break downward; nothing forces either. 52% of the
   simulated paths have a lower +4 week than +2 week, 23% have all four windows below the anchor-week
   rate and 25% all four above.
5. **No saturating curve.** Explicitly rejected on published evidence for this outbreak.
6. **No pharmaceutical step-change within the window** — no licensed vaccine or specific treatment
   for this virus species exists; the Ervebo programme is occupational (~2 000 workers at the last
   published figure) and the combined Phase 2/3 trial launched only 2026-10-23. Non-pharmaceutical
   response effects are assumed to continue at their currently observed net strength, no more and no
   less, which §5 argues is already inside the fitted long-run decline.
7. **Reporting continues at roughly the current cadence.** One of the last fourteen days carries no
   figure (2026-11-02, both metrics); all 12 Sundays in the last 90 days are reported for both. The
   model carries a 5% chance that a horizon Sunday is unreported, plus ordinary wobble through the
   window shock. A *sustained* reporting or surveillance breakdown — not implausible given the
   insecurity, the funding gaps WHO flags, the reported health-worker strikes over unpaid wages, and
   the fall in contact follow-up from 87.2% to 69.8% on ECDC's measure in ten days — is outside the
   modelled range and would push outturns below the band. Equally, a catch-up after such a period
   would push them above it.
8. **The anchor row is taken at face value**, and here it is unusually well corroborated: ECDC's
   2026-11-09 update and the Wikipedia summary both carry **10 920 / 5 323 for the 2026-11-07 cut on
   both metrics**, and WHO's DON625 carries 10 668 / 5 198 for 2026-11-03, which the in-repo series
   matches exactly.
9. **Where the data are too thin to support a defensible answer, and what was done instead.**
   (a) **The level-window decision cannot be settled on the evidence available.** The pooled backtest
   favours recency, the plateau-phase sub-sample (n = 14, perhaps 5 effectively independent) favours
   smoothing, and the series supplies one vivid counter-example in each direction. A midpoint was
   taken and the full sensitivity published; the decision is worth 0.7% of the shipped numbers.
   (b) **The model's plateau-phase bias of +0.109 (cases) / +0.158 (deaths) is disclosed, not
   corrected.** Fitting a correction to 14 overlapping points from a retrospectively-labelled regime
   would be over-fitting; it is instead the reason the central path is not pushed below the anchor
   week's own rate.
   (c) **The cumulative-band evidence is mild.** 11–14 points per cell, re-scored across rounds, so
   the effective sample is small; `REGIME_SHIFT_SD` was moved 0.050 → 0.075 and no further.
   (d) **The death `cov50` at +4 is 0.47 and the whole-death `cov50` is 0.58** — the +4 corner has
   improved but the middle is now slightly wide; both are left rather than traded against each other.
   (e) **No published forecast exists for this window.** Every modelling study found is calibrated
   to data through June–July 2026, so the CSV has no external forecast to be compared against, only
   the three series-only baselines of §6.2. The methodological preprint of §1.2 could not be
   re-fetched at this cutoff (HTTP 429) and is cited from the previous round's record.
   (f) **The +4 horizon at 29 days is beyond the 21-day operational maximum** the published
   evaluation of this outbreak recommends; it is produced because the task asks for it, with a band
   that spans ×0.42 … ×2.35 of the median to say so.
