# DRC — reported confirmed case & death numbers forecast
## Round 2026-10-27 (2026 Bundibugyo virus disease outbreak)

**Output:** `forecasts/numbers/2026-10-27_full.csv` — 16 rows, DRC only
**Forecast date:** 2026-10-27  **Information cutoff:** 2026-10-27 (pipeline shared issue time)
**Anchor:** 2026-10-24 — cumulative confirmed **cases 9964**, cumulative confirmed **deaths 4841**

This forecasts **reported confirmed counts only** — what the national series will print on
2026-11-01, -11-08, -11-15 and -11-22. It is not a forecast of true infections, of curve shape or
turning points, of geographic spread, or of under-ascertainment. No under-reporting correction is
applied anywhere. No clinical, laboratory, diagnostic, treatment or sample-handling content enters
at any point; the only non-repository material used is population-level epidemiology, programme
status and forecasting methodology.

**The one-line summary of this round:** cases are on the same ~480–510/week plateau they have held
for six weeks and the case forecast is essentially unchanged from last week once the longer bridging
interval is accounted for; **deaths stepped up sharply in the anchor week** (280 against 225, 222,
213 in the three weeks before, a weekly death:case ratio of 0.550 against a previous-eight-week mean
of 0.487) and the whole difficult judgment of this round is how much of that step to carry forward.

---

## 1. Sources

### 1.1 In-repo — the only source of current-outbreak figures

| File | What it was used for |
|---|---|
| `data/processed/DRC_numerical_data_daily.csv` (**154 DRC rows carrying both confirmed metrics**, 2026-05-14 → 2026-10-24; a 163-day record) | **Every** current-outbreak number in this document: the anchor, all levels, all growth fits, dispersion, death:case ratios, the reporting-gap census, the baselines, and every backtest and prior-round actual. Columns used: `national_cumulative_confirmed_cases`, `national_cumulative_confirmed_deaths`. The `national_suspected_cases_in_isolation` column is quoted once, in §1.2, only to confirm an external source matches the repo. |
| `data/processed/DRC_numerical_data_daily_metadata.json` | Provenance only (INRB-UMIE/BDBV2026-Data feed, INSP sitrep fallback). The CSV is the reference. |
| `data/processed/outdated_INSP_reports.csv` | Retrospective-revision census: five superseded sitreps, the most recent n140 (2026-10-01) replaced on 2026-10-05. **No new supersession since the previous round.** |
| `forecasts/numbers/2026-07-28_full.csv` … `2026-10-20_full.csv` and the matching `reasoning/*_numbers-forecast-full.md` | The thirteen prior rounds of this task, scored in §6.3. No `prior_forecasts/` mount exists in this session, so the in-repo copies are the priors. |

The series is **unrevised over the whole overlap with the previous round**: 2026-10-04 is still
8603/4148, 2026-10-11 still 9066/4381, 2026-10-18 still 9552/4602 — the exact figures the previous
round anchored on (`numbers_diag2_2026-10-27.py` block N).

### 1.2 Web — qualitative, programme and methodological context only, never a count

| Source | Published / retrieved | What it contributed |
|---|---|---|
| [ECDC — Ebola disease: Multi-country outbreak 2026](https://www.ecdc.europa.eu/en/ebola-disease-multi-country-outbreak-2026) | page last updated **2026-10-26 16:30** (pre-cutoff); retrieved 2026-10-27 | DRC **9 964 confirmed cases as of 25 October, data up to 24 October** — **identical to the in-repo anchor row**. Deaths given as **4 851**, which is **10 above** the in-repo 4 841; see the disagreement note below. **Eight** provinces: Ituri, Nord-Kivu, Sud-Kivu, Tshopo, Haut-Uélé, Bas-Uélé, Sud-Ubangi, Nord-Ubangi. |
| [ECDC — Updates for Ebola disease outbreak caused by Bundibugyo virus, multi-country 2026](https://www.ecdc.europa.eu/en/public-health-events/2026-EIP-00026) | update of **2026-10-23**, data to 2026-10-20; retrieved 2026-10-27 | **9 704 confirmed cases / 4 687 deaths as of 21 October (data to 20 October)** — **identical to the in-repo row for 2026-10-20**; also **1 041 in isolation** and **2 595 recovered**, which match the in-repo `national_suspected_cases_in_isolation` and `national_cumulative_recovered_cases` for 2026-10-20 exactly. Province split at that date: Ituri 7 040 / 3 271, Nord-Kivu 2 146 / 1 199. ECDC labels counts "as of" the day **after** the data cut — a labelling convention, not a disagreement. |
| [ECDC Communicable Disease Threats Report, week 42 2026](https://www.ecdc.europa.eu/sites/default/files/documents/communicable-disease-threats-report-week-42-2026.pdf) | week 42 (10–16 Oct 2026) | 9 277 / 4 478 as of 2026-10-15 (data to 10-14) — identical to the in-repo row for 2026-10-14. No week-43 edition was published before the cutoff (searched 2026-10-27). |
| [Wikipedia — 2026 Central Africa Ebola epidemic](https://en.wikipedia.org/wiki/2026_Central_Africa_Ebola_epidemic) | retrieved 2026-10-27 | Population-level context only: **9 964 / 4 841 at 2026-10-24** (matches the in-repo anchor on **both** metrics); **66 health zones** affected as of 2026-10-18; province table Ituri 7 179 / 3 355, Nord-Kivu 2 251 / 1 262, Haut-Uélé 436, Tshopo 77, the other four provinces ≤13 each; DRC CFR quoted at 48.6%; response constraints — M23/ADF/CODECO fighting, displacement, disrupted burials, limited access, and **repeated health-worker strikes over unpaid wages**; funding pledges (US $112 m, UK £20 m, EU €15 m); Ervebo Phase 3 trial opened 2026-07-31 with **2 007** health and frontline workers vaccinated as of 2026-09-06; and the statement that **"the true scale of the outbreak exceeds the confirmed numbers"**. |
| [WHO DON 2026-DON618](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON618) (as quoted in this repository's earlier rounds) | 2026-09-25, data to 2026-09-23 | 7 890 / 3 799 for 2026-09-23 — identical to the in-repo row. Qualitative: Ituri declining gradually from its mid-August peak but still elevated; North Kivu peaked mid-September; Haut-Uélé sustained; Tshopo showing renewed transmission; conflict, insecurity and displacement degrade surveillance. **No newer DON was published before this cutoff** (searched 2026-10-27). |
| [medRxiv 10.64898/2026.07.28.26359159v1](https://www.medrxiv.org/content/10.64898/2026.07.28.26359159v1.full) (as quoted in this repository's 2026-10-06 round) | preprint 2026-07-28 | Rolling-origin evaluation of short-term forecast models for **this** outbreak: the naive "recent seven-day mean increment" baseline had the **best point accuracy** for confirmed cases at 7/14/21 days; the saturating **Gompertz curve was the worst-calibrated candidate at every horizon**; un-recalibrated 80% intervals decayed to 29% coverage at 21 days; **21 days is the recommended operational maximum horizon**. |

**The one disagreement to report.** ECDC's 2026-10-26 page gives DRC deaths as **4 851** at the same
data cut (2026-10-24) where the in-repo series gives **4 841** — ECDC is **10 deaths (0.21%) higher**.
Its case count agrees exactly, and so does Wikipedia on *both* metrics (9 964 / 4 841). ECDC's
wording is "related deaths", which in its earlier updates has been a slightly broader envelope than
the national "confirmed deaths" column; at 0.21% it is immaterial to any figure in the CSV. **Per the
task specification the in-repo series governs, so 4 841 is the anchor.** Every other external figure
that quotes a DRC cumulative count agrees with the in-repo series exactly (9 066 / 4 381 at
2026-10-11, 9 277 / 4 478 at 2026-10-14, 9 704 / 4 687 at 2026-10-20, 9 964 at 2026-10-24).

Nothing operational, biological or clinical was read, retained or used from any of these sources.

### 1.3 Code — all under `reasoning/code/`, all executed

| Script | Role | Output |
|---|---|---|
| `numbers_diag_2026-10-27.py` | Series diagnostics A–J: frame, reported intervals, rolling and anchor-aligned weekly totals, interval-censored quasi-Poisson growth fits over thirteen windows, weekly-total regressions, dispersion, trailing rates and death:case ratios, gap and bulk-step census, and **the three series-only baselines**. | `numbers_diag_2026-10-27.json` |
| `numbers_diag2_2026-10-27.py` | Supplementary diagnostics K–O, all new this round: day-of-week structure (because the `+1` window is 8 days), the case→death lag, how unusual the anchor week's death step is, anchor-row sanity, and **the AR(1) persistence of the weekly death:case ratio**. | `numbers_diag2_2026-10-27.json` |
| `numbers_priorcheck_2026-10-27.py` | Scores all thirteen prior rounds against what the series has since reported, on the correct window definition, counting a window only when **both** endpoints are reported dates. | `numbers_priorcheck_2026-10-27.json` |
| `numbers_model_2026-10-27.py` | **The model.** The named `PARAMS` block, the estimator (`estimate`), the Monte Carlo (`simulate`) and the three baselines (`baselines`). Imported identically by the backtest, the sweep, the window check, the trace and the generator, so the backtest scores exactly the procedure that ships. | — |
| `numbers_backtest_2026-10-27.py` | Stage-1 rolling-origin backtest at 17 historical pseudo-forecast dates. PARTS A/A2/A3/A4/B/C/D/E/G/G2/G3/F. | `numbers_backtest_2026-10-27.json` |
| `numbers_sweep_2026-10-27.py` | Stage-2 focused tuning (S1–S6) on the same origins, each stage conditioning on the one above. | `numbers_sweep_2026-10-27.json` |
| `numbers_rhocheck_2026-10-27.py` | **The death-step decision.** A model-free measurement of how much of a weekly death:case excursion the next week keeps, plus a backtest split on the anchor week's own ratio z-score. | `numbers_rhocheck_2026-10-27.json` |
| `numbers_windowcheck_2026-10-27.py` | Growth-window and level-window sensitivity of the shipped central path, the death-shrinkage sensitivity, and the named-scenario percentile tables of §7.2. | `numbers_windowcheck_2026-10-27.json` |
| `numbers_forecast_2026-10-27.py` | **The generator.** Writes the shipped CSV and the params JSON. | `forecasts/numbers/2026-10-27_full.csv`, `numbers_params_2026-10-27.json` |
| `numbers_trace_2026-10-27.py` | The traceability dump of §4.3 and §7: estimator arithmetic term by term, horizon dependence, band widths, tail probabilities and the comparison with the previous round. | `numbers_trace_2026-10-27.json` |
| `numbers_validate_2026-10-27.py` | **Independent self-check.** Imports nothing from the model and uses no third-party package; re-derives the anchor, the horizons and the window lengths from the series and the specification text and tests every condition on the shipped CSV. **1618 checks, 0 failures.** | — |
| `numbers_confirm_2026-10-27.py` | Re-scores the **final, shipped** parameter block (stage 1 and stage 2 each ran while the block was still moving): the §6.1 headline table and §6.2 baselines, the report-lag 2/3/4 sensitivity, and the growth- and level-window sets of §4.1. Reuses the backtest's own frame/score/baseline machinery so there is one definition of each in this round. | `numbers_backtest_confirm_2026-10-27.json`, `numbers_lagcheck_2026-10-27.json`, `numbers_setcheck_2026-10-27.json` |

**No value in the CSV was typed by hand.** Every figure is a quantile of the simulated joint
distribution, written by the generator. Run order:

```
python3.13 reasoning/code/numbers_diag_2026-10-27.py          # §3
python3.13 reasoning/code/numbers_diag2_2026-10-27.py         # §3.3, §3.5
python3.13 reasoning/code/numbers_priorcheck_2026-10-27.py    # §6.3
python3.13 reasoning/code/numbers_backtest_2026-10-27.py      # §4.1, §6.1, §6.2   (~8 min)
python3.13 reasoning/code/numbers_sweep_2026-10-27.py         # §4.1               (~5 min)
python3.13 reasoning/code/numbers_rhocheck_2026-10-27.py      # §4.2
python3.13 reasoning/code/numbers_windowcheck_2026-10-27.py   # §4.1, §7.2
python3.13 reasoning/code/numbers_forecast_2026-10-27.py      # writes the shipped CSV
python3.13 reasoning/code/numbers_trace_2026-10-27.py         # §4.4, §7.1, §7.3
python3.13 reasoning/code/numbers_confirm_2026-10-27.py       # §4.1, §6.1, §6.2   (~6 min)
python3   reasoning/code/numbers_validate_2026-10-27.py       # 1618 checks, 0 failures
```

This environment's `python3` is 3.11 without numpy; `python3.13` has numpy 2.5.3 (scipy is not
installed and nothing here needs it). The validator deliberately runs on plain `python3`.

---

## 2. Frame

- **`anchor_date` = 2026-10-24**, the latest date ≤ the cutoff on which the DRC series reports
  either cumulative confirmed metric. Both metrics report on that date, so both anchors share it:
  **cases 9964, deaths 4841** (cumulative reported CFR 4841/9964 = **0.4858**).
- **2026-10-24 is a Saturday.** The series runs three days behind the forecast date this round
  (last round it ran two days behind and landed on a Sunday), so the `+1` bridging interval is
  **8 days, not 7**.

| horizon | `horizon_date` | weekday | `days_from_anchor` | interval that `new` covers |
|---|---|---|---|---|
| +1 | 2026-11-01 | Sunday | **8** | **8 days**, 2026-10-25 … 2026-11-01 (the bridging interval) |
| +2 | 2026-11-08 | Sunday | 15 | 7 days, 2026-11-02 … 2026-11-08 |
| +3 | 2026-11-15 | Sunday | 22 | 7 days, 2026-11-09 … 2026-11-15 |
| +4 | 2026-11-22 | Sunday | 29 | 7 days, 2026-11-16 … 2026-11-22 |

Two consequences, both checked rather than assumed:

1. **The `+1` median is mechanically inflated by the 8/7 ratio.** The shipped `+1` case median of
   565 and the `+2` median of 499 are *the same weekly rate*: 565 × 7/8 = 494. Every comparison in
   this document between `+1` and the other horizons, and between `+1` and the previous round, is
   made after that rescaling.
2. **An 8-day window is not day-of-week neutral a priori**, and it contains **two Sundays**
   (2026-10-25 and 2026-11-01). `numbers_diag2_2026-10-27.py` block K measures the day-of-week
   relatives over the last 56 one-day reported intervals (Mon ×1.000, Tue ×0.899, Wed ×1.082,
   Thu ×1.001, Fri ×0.985, Sat ×1.062, Sun ×0.980 for cases) and evaluates them over the actual
   `+1` composition: the window factor is **×0.9986 for cases and ×1.0108 for deaths**, i.e. a flat
   daily rate times 8 mis-states the `+1` case window by **−0.1%**. **No day-of-week correction is
   applied**; it would be smaller than the rounding.
   Trailing windows of 7/14/21/28 days ending on the anchor are whole numbers of weeks, so they are
   day-of-week complete regardless of which weekday the anchor falls on — that is the property the
   level estimator needs, and it still holds.

All four frame values were re-derived independently from the series by
`numbers_validate_2026-10-27.py` and matched.

---

## 3. What the series says

### 3.1 Cases: a six-week plateau at ≈480 per week, with the anchor week at its top

Anchor-aligned weekly totals — 7-day blocks counted back from 2026-10-24, so each is day-of-week
complete (diag D; the 2026-10-07/08 gap is filled by linear interpolation of the cumulative, the
only interpolation used anywhere, and it never touches the anchor):

| week ending | 08-01 | 08-08 | 08-15 | 08-22 | 08-29 | 09-05 | 09-12 | 09-19 | 09-26 | 10-03 | 10-10 | 10-17 | **10-24** |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| cases | 548 | 546 | 651 | 569 | 527 | 563 | 596 | 472 | **395** | 477 | 434 | 477 | **509** |
| deaths | 252 | 303 | 365 | 317 | 269 | 264 | 300 | 224 | **202** | 213 | 222 | 225 | **280** |
| deaths/cases | .460 | .555 | .561 | .557 | .510 | .469 | .503 | .475 | **.511** | .447 | .512 | .472 | **.550** |

The case shape is: a mid-August peak (651), a fall through September to a trough week of 395 (ending
2026-09-26), and then **four weeks that do not trend** — 477, 434, 477, **509**. Those four average
474.25 and span −8.5% to +7.3% about it. The anchor week is the highest since 2026-09-12, but 509 is
only 6.7% above the preceding week and 7.3% above the four-week mean.

Two non-overlapping four-week blocks (diag D):

```
four weeks ending 2026-09-26 : 563 596 472 395  mean 506.50 cases/week   deaths 247.50
four weeks ending 2026-10-24 : 477 434 477 509  mean 474.25 cases/week   deaths 235.00
block ratio 474.25/506.50 = 0.9363 over 4 weeks  ->  0.9363^(1/4) = x0.9837/week
deaths        235.00/247.50 = 0.9495             ->  0.9495^(1/4) = x0.9871/week
```

— a medium-run −1.3 to −1.6%/week (deaths −1.3%, cases −1.6%), **weaker than the −4%/week the same calculation gave last round**,
because the trough week has now moved one block earlier.

Per-day rates at the anchor over anchor-aligned windows (diag H):
**7 d 72.71, 14 d 70.43, 21 d 67.62, 28 d 67.75, 42 d 65.81, 56 d 70.05 cases/day.**
The 7-day rate is 7.5% above the 21-day rate and 10.5% above the 42-day rate — a mild recent uptick,
nothing like a break.

### 3.2 The growth windows still disagree in sign, and still for alignment reasons

Interval-censored quasi-Poisson log-linear fits of the reported increments evaluated at the anchor
(gap-weighted, so the 2026-10-07/08 gap does not bend the slope; the 2026-07-22 reclassification
interval dropped) — diag E:

| window | cases r/day | ×/week | t | | window | cases r/day | ×/week | t |
|---|---|---|---|---|---|---|---|---|
| 7 d | **−0.04576** | ×0.726 | −1.01 | | 28 d | +0.00363 | ×1.026 | +0.70 |
| 10 d | +0.00291 | ×1.021 | +0.10 | | 35 d | **+0.00696** | ×1.050 | **+1.84** |
| 14 d | −0.00899 | ×0.939 | −0.59 | | 42 d | +0.00336 | ×1.024 | +1.21 |
| 17 d | +0.00244 | ×1.017 | +0.24 | | 49 d | −0.00213 | ×0.985 | −0.94 |
| 21 d | +0.00545 | ×1.039 | +0.73 | | 56 d | −0.00328 | ×0.977 | −1.82 |
| 24 d | −0.00155 | ×0.989 | −0.24 | | 70 d | −0.00328 | ×0.977 | **−2.69** |

The 7-day fit of ×0.726/week is **not a signal**: it is the within-week shape of a single week
(97, 85, 67, 61, 51, 60, 88 cases/day) fitted through seven points, t = −1.01. It gets **zero
weight** (§4.1). The informative pattern is the same as last round, shifted one week: **the 21–42-day
windows read +2.4% to +5.0%/week** because they open on or just after the 2026-09-21…26 trough and
close on a recovered anchor, and only the **49–70-day windows**, long enough to contain the
mid-August peak as well, read **−1.5 to −2.3%/week**, with t of −0.9 to −2.7.

Log-linear regressions on the anchor-aligned weekly totals say the same from the other side (diag F):
×1.083/wk over 3 weeks, ×1.029 over 4, ×1.052 over 5, ×1.025 over 6, ×0.987 over 7, ×0.978 over 8,
×0.977 over 10, ×0.975 over 12. The sign flips between 6 and 7 weeks — exactly where the trough
enters.

**So: a medium-run decline of roughly −2 to −2.5%/week that has been flat-to-slightly-up for four
weeks.** No single window is the answer; §4.1 averages across seven of them and then shrinks.

### 3.3 Deaths: a genuine step up in the anchor week, with the ratio at the top of its range

This is the new fact of the round. The weekly death total went 202 → 213 → 222 → 225 → **280**, and
the rolling 7-day death total climbed on six consecutive days: 221 (ending 10-18), 236, 246, 249,
247, 267, **280** (diag C). The anchor week's daily deaths are 41, 44, 41, 40, 30, 46, 38 — a
25–46/day band against the previous week's 25, 26, 29, 31, 32, 37, 45. **No single day is a dump**;
every day of the anchor week except one sits at or above the previous week's median. The
2026-10-24 row itself posts +38 deaths against a trailing 7-day mean of 40.0/day, i.e. the anchor
row is not carrying the step on its own.

How unusual is it (`numbers_diag2_2026-10-27.py` block M)?

- Against the **previous eight weeks** (d/c mean 0.4873, sd 0.0250), the anchor week's **0.5501 is
  z = +2.51**.
- Against the **full thirteen-week history** (0.460 … 0.561, mean 0.5064, sd 0.0393), it is only
  **z ≈ +1.1** — the August weeks ran at 0.555–0.561.
- The weekly death **total** of 280 is log-z **+1.19** against the previous eight weeks.

So it is a large move by the standards of the recent plateau, and an ordinary one by the standards
of the whole outbreak. Both readings are carried into §4.2.

Deaths do **not** lag cases in this series. Block L regresses the correlation of log rolling 7-day
deaths on log rolling 7-day cases at lags 0–20 days: **0.960 at lag 0**, falling monotonically to
0.727 at lag 20. In a sitrep ledger deaths and cases are posted together, whatever the underlying
clinical course. `DEATH_LAG_DAYS` is therefore **0** this round (it was 1 last round); the backtest
agrees, and the difference is small either way (death bias +0.006 at lag 0 vs +0.010 at lag 1).

**The persistence question — how much of a weekly ratio excursion survives into the next week — is
measured four ways in `numbers_diag2_2026-10-27.py` block O and `numbers_rhocheck_2026-10-27.py`
block A, and the four answers genuinely conflict.** That is §4.2, and it is the single most
consequential judgment in this round.

### 3.4 Dispersion

- Daily increments (1-day intervals only, diag G): over 14 days cases mean 70.43, variance 242.57 →
  implied negative-binomial **k = 28.8**; over 21 days k = 35.9; 28 days k = 29.7; 42 days k = 29.6;
  56 days k = 28.8. That is unusually consistent, so `K_DAY_CASES` = **30**. Deaths: k = 87.2 (14 d),
  53.6 (21 d), 60.5 (28 d), 40.9 (42 d), 30.9 (56 d); `K_DAY_DEATHS` = **50**, mid-range.
- Weekly case totals scatter about a fitted exponential with log-sd 0.130 over 8 weeks and 0.086
  over 6; deaths 0.150 and 0.088 (diag F). Pure Poisson at a 500-case week would give only 0.045.

### 3.5 Reporting artefacts checked

- **One bulk reclassification in the whole 163-day record** (diag I): 2026-07-22, +369 cases and
  +236 deaths against a trailing median of 58/day (ratio 6.4, within-step death share 236/369 =
  0.640). It stays in the cumulative anchor (the anchor is the *reported* figure) but is excluded
  from every level, growth, ratio and dispersion estimate, in the shipped run and at every backtest
  origin alike. It is carried forward only as an explicit forward hazard (§4.3 item 8). The four
  other flagged steps (2026-05-28/29/31, 2026-06-04) all belong to the early exponential phase,
  where a ×3–7 jump over a trailing median of 10/day is not a dump.
- **Reporting gaps have gone.** Seven gap intervals in the record; **zero unreported days in the
  last 14** and two in the last 60 (2026-10-07 and 2026-10-08). *Sundays* have been reported **22 of
  23 times** over the record and **12 of 12** over the last 90 days. Because all four horizon dates
  are Sundays, this is modelled as a small explicit probability (`MISS_PROB` = 0.04, down from 0.05)
  that a horizon date carries no sitrep — in which case the reported cumulative on that date is the
  previous day's figure and the missed days are picked up by the next window. The mechanism
  preserves cumulative monotonicity and the `+1 cumulative = anchor + +1 new` identity exactly.
- **No right-truncation adjustment.** The series is a cumulative sitrep ledger, not a line list by
  onset date. The anchor row posts **+88 cases and +38 deaths**, above the trailing 7-day case mean
  of 72.7/day and just below the death mean of 40.0/day — the opposite of a visibly partial count.
  ECDC independently publishes the same 9 964 for the same data cut.
- **The feed is retrospectively revised, but has not been revised since the last round**
  (`outdated_INSP_reports.csv` unchanged; the overlap test in §1.1). ECDC's standing "under
  continuous review and harmonisation" caveat is a reason not to narrow the bands.

---

## 4. Method, and every judgment call in it

A Monte Carlo over the four reported increments, **200 000 paths, seed 20261027**
(`numbers_model_2026-10-27.py` + `numbers_forecast_2026-10-27.py`). Every parameter is a named entry
in the `PARAMS` block with the evidence it rests on beside it, and is echoed to
`reasoning/code/numbers_params_2026-10-27.json`.

### 4.1 Central level and growth — the arithmetic

**Growth.** `r_fit` is a weighted mean of the quasi-Poisson fits of §3.2 across seven windows. The
window *set* is the judgment call. The 7- and 10-day windows are excluded entirely (one week of
within-week shape, t ≈ ±1); weight is held down on the trough-aligned 14/21/28-day windows and
spread onto 35–56 days (`numbers_trace_2026-10-27.py` §1):

```
r_fit = 0.12(-0.008990) + 0.12(+0.005450) + 0.12(+0.003628)              [14, 21, 28 d]
      + 0.16(+0.006957) + 0.16(+0.003364) + 0.16(-0.002126) + 0.16(-0.003283)   [35, 42, 49, 56 d]
      = -0.0010788 + 0.0006540 + 0.0004354
        + 0.0011132 + 0.0005382 - 0.0003401 - 0.0005253
      = +0.0007965 /day            (weekly x1.00559)
```

That blend is then **shrunk toward the naive persistence baseline** (r = 0):

```
r0 = (1 - GROWTH_PERSISTENCE_WEIGHT) x r_fit = 0.45 x (+0.0007965)
   = +0.0003584 /day              (weekly x1.00251)
```

`GROWTH_PERSISTENCE_WEIGHT = 0.55` was **chosen by backtest**, not asserted — 17 rolling origins,
58 scored case points and 58 death points spanning the July growth phase, the August plateau, the
September fall and the October plateau (`numbers_backtest_2026-10-27.py` PART A, refined by
`numbers_sweep_2026-10-27.py` S1):

| persistence weight | case bias (all) | case bias (+3/+4) | case MAE (log) | death bias (all) | death MAE |
|---|---|---|---|---|---|
| 0.00 — pure fitted trend | −0.108 | −0.153 | 0.292 | −0.073 | 0.361 |
| 0.30 | −0.049 | −0.072 | 0.272 | −0.014 | 0.348 |
| 0.45 | −0.020 | −0.032 | 0.264 | +0.016 | 0.342 |
| 0.50 | −0.010 | −0.019 | 0.262 | +0.025 | 0.340 |
| **0.55 — shipped** | **−0.0001** | **−0.005** | 0.260 | +0.035 | 0.339 |
| 0.60 | +0.010 | +0.008 | 0.258 | +0.045 | 0.338 |
| 0.70 | +0.029 | +0.035 | 0.254 | +0.064 | 0.335 |
| 1.00 — pure persistence | +0.087 | +0.115 | 0.246 | +0.123 | 0.331 |

(bias = mean log(observed / central); negative means the central over-predicted.) **0.55 is the case-bias
zero-crossing to three decimals**, for all horizons and for +3/+4 separately. Case MAE is flat across
the whole range (0.246–0.292, and 0.254–0.264 from 0.45 to 0.70), so nothing material is lost by
sitting at the bias-neutral point. It moved up from last round's 0.50 because one more flat week has
entered every long window, which pulls the fitted trend slightly up and therefore needs slightly more
shrinkage to stay unbiased. An unshrunk trend over-predicts because it over-extrapolates every swing;
pure persistence under-predicts; this is also the direction the published rolling-origin evaluation
of this outbreak points.

**Window-set sensitivity, reported openly** (`numbers_windowcheck_2026-10-27.py` PART A). Six weight
sets give fitted blends from ×0.942 to ×1.024 per week and **+4 cumulative case medians of
11 854 … 12 065, a spread of 1.8%**:

(backtest columns re-scored at the shipped `GROWTH_PERSISTENCE_WEIGHT` = 0.55 by
`numbers_confirm_2026-10-27.py` → `numbers_setcheck_2026-10-27.json`)

| growth window set | r_fit | ×/week | +1 … +4 new cases (central) | +4 cum | case bias | case MAE |
|---|---|---|---|---|---|---|
| **shipped {14,21,28 @.12; 35,42,49,56 @.16}** | +0.00080 | ×1.0056 | **564 495 496 497** | **12 016** | **−0.0001** | 0.2601 |
| short-weighted {7,10,14,21,28} | −0.00855 | ×0.9419 | 537 459 450 443 | 11 854 | −0.0130 | **0.3108** |
| long-weighted {28,35,42,49,56} | +0.00171 | ×1.0120 | 567 499 501 502 | 12 033 | −0.0009 | 0.2586 |
| equal {14,21,28,42,56} | +0.00003 | ×1.0002 | 562 492 492 492 | 12 002 | +0.0013 | 0.2630 |
| medium only {21,35,49} | +0.00343 | ×1.0243 | 572 506 510 513 | 12 065 | +0.0054 | 0.2610 |
| prior round {10,14,21,28,42,56} | +0.00051 | ×1.0036 | 564 494 494 495 | 12 011 | +0.0011 | 0.2597 |

The shipped set has the bias closest to zero of the six and sits near the middle of the +4 spread,
and every set except the short-weighted one scores within 0.005 of it on MAE. The short-weighted set
is the clear outlier — MAE 0.311 against 0.259–0.263 for everything else — precisely because it is
the only one that lets the uninformative 7-day fit speak. The level dominates the four-week horizon;
the growth disagreement moves the +4 cumulative by about ±0.9%.

**Damping.** `DAMP = 0.85`/week: the drawn rate is multiplied by 0.85 each week
(`r_eff(t) = r · 0.85^((t−1)/7)`), applied symmetrically so a drawn *rebound* damps as well as a
drawn *decline*. Deceleration is applied to the **rate**, never imposed on the **level** — the
published evaluation excluded the Gompertz curve for the worst calibration of all candidates at
every horizon.

**Level.** Each anchor-aligned window's mean daily rate is re-centred from its own midpoint
(W/2 days before the anchor) to the anchor at `r0`, then averaged (trace §1):

| window | raw rate (cases/day) | ×exp(r0·W/2) → re-centred | weight | contribution |
|---|---|---|---|---|
| 7 d | 72.71429 | 72.80556 | 0.35 | 25.48195 |
| 14 d | 70.42857 | 70.60550 | 0.30 | 21.18165 |
| 21 d | 67.61905 | 67.87401 | 0.20 | 13.57480 |
| 28 d | 67.75000 | 68.09083 | 0.15 | 10.21362 |

```
L0 = 70.45202 cases/day      (= 493.16 cases per 7-day week, 564.5 per the 8-day +1 window)
```

i.e. **3.1% below the trailing 7-day rate** and 4.0% above the trailing 28-day rate. The weighting
leans recent because the 7-day mean increment is the published best point predictor for this
outbreak; it does not go all the way there because a single-week estimator has no protection against
one anomalous week. PART A4 of the backtest measures the cost:

(all columns re-scored at the shipped settings by `numbers_confirm_2026-10-27.py`)

| level window set | L0 | case bias | case MAE | death bias | death MAE | +4 cum cases |
|---|---|---|---|---|---|---|
| **shipped {7:.35, 14:.30, 21:.20, 28:.15}** | 70.45 | **−0.0001** | 0.2601 | +0.0379 | 0.3370 | **12 016** |
| 7-day only (= the B1 baseline's level) | 72.81 | +0.0013 | **0.2563** | +0.0393 | **0.3328** | 12 085 |
| flat {7,14,21,28 @ .25} | 69.84 | +0.0005 | 0.2601 | +0.0385 | 0.3380 | 11 998 |
| {7:.50, 14:.30, 21:.20} | 71.16 | −0.0006 | 0.2594 | +0.0374 | 0.3353 | 12 037 |
| long {14:.30, 21:.30, 28:.25, 42:.15} | 68.51 | +0.0062 | 0.2625 | +0.0441 | 0.3421 | 11 960 |

**Stated plainly: a pure 7-day level scores marginally better than the shipped blend on MAE** (0.2563
vs 0.2601 for cases, 0.3328 vs 0.3370 for deaths) — as it did last round, and as the published
evaluation of this outbreak reported. The blend is kept for robustness against a single anomalous
week, which is exactly the risk this round carries, and the disclosure is that the choice is worth
about **0.6% on the +4 cumulative** and **3.3% on L0**. A reader who prefers the pure-7-day estimator
should read the case rows about 3% higher. The whole column spans 11 960 … 12 085 on the +4
cumulative, a range of 1.0%.

### 4.2 The death step — the decision this round turns on

The death central path is `rho × L0`. `rho` is built from two numbers measured on the series and one
named judgment parameter (trace §1):

```
rho_short = trailing  7-day deaths/cases                     = 0.550098
rho_long  = trailing 42-day deaths/cases                     = 0.494211
rho_raw   = (1 - RHO_SHRINK_LONG) * rho_short + RHO_SHRINK_LONG * rho_long
          = 0.50 * 0.550098 + 0.50 * 0.494211                = 0.522155
rho       = rho_raw * RHO_ADJ (1.000)                        = 0.522155
central death level = rho * L0 = 0.522155 * 70.45202 = 36.78686 deaths/day = 257.51 per 7 days
```

Because the death level uses the 7-day window alone (`DEATH_LEVEL_WINDOW_WEIGHTS = {7: 1.0}`),
`rho_short` **is** the anchor week's own death:case ratio, so **`1 − RHO_SHRINK_LONG` is literally
the fraction of the anchor week's ratio excursion that is carried into the forecast.** That makes
the judgment legible: **the shipped forecast carries half of it.**

**The four pieces of evidence, which genuinely conflict:**

| evidence | what it measures | answer | implied `RHO_SHRINK_LONG` |
|---|---|---|---|
| **Model-free excursion analysis** (`numbers_rhocheck_2026-10-27.py` A). For every week with an 8-week same-phase baseline, the fraction of its log-ratio deviation that the **next** week kept. | Exactly the quantity in question. | At \|z\| ≥ 1.5: mean **+0.371**, median **+0.441** (n = 15). At \|z\| ≥ 2.0: mean +0.211, median +0.625 (n = 5). | **0.56 – 0.63** |
| **Full-record AR(1)** on log weekly d/c, seven interleaved non-overlapping phases (diag2 O). | Persistence over the whole outbreak. | φ = **0.578** ± 0.132 (individual phases 0.325 – 0.669, none negative). | **0.42** |
| **Last-13-week AR(1)**, anchor-aligned non-overlapping weeks (diag2 O). | Persistence in the current plateau regime only. | φ = **−0.097** (n = 13, se ≈ 0.3 — very weak). | **≈ 1.0** |
| **Unconditional rolling-origin backtest** (sweep S2). | Out-of-sample death MAE of the shipped procedure. | Monotone in favour of no shrinkage: MAE **0.297** at 0.00, 0.310 at 0.15, 0.320 at 0.30, 0.333 at 0.45; bias +0.007 → +0.035. | **0.00** |

The first two are the estimates aimed at the quantity actually in question, and they bracket
0.42–0.63. The third is the same estimator on one-sixth of the data and is not usable on its own.
The fourth is the only genuinely out-of-sample measurement, but it is **unconditional**: it is
dominated by origins whose anchor week was ordinary, where carrying the recent ratio is obviously
right. The conditional version (`numbers_rhocheck_2026-10-27.py` B) splits the origins on the anchor
week's own \|z\| and is **inconclusive** — the high-\|z\| group still prefers no shrinkage, but that
group has 18 points from five origins, four of which are *negative*-z anchors, so it does not test
the case at hand.

**`RHO_SHRINK_LONG = 0.50` is taken as the midpoint of the two direct estimates.** The price, stated
rather than hidden, is **+0.031 of death bias (+0.007 → +0.038) and +0.040 of death MAE
(0.297 → 0.337)** against the unconditionally-optimal setting, over the 58 backtest points (§6.1). What that buys, at this anchor:

| `RHO_SHRINK_LONG` | fraction of the excursion kept | rho | central deaths/week | +4 cumulative deaths |
|---|---|---|---|---|
| 0.00 (carry it all) | 1.00 | 0.5501 | 272 | 5 970 |
| 0.25 | 0.75 | 0.5361 | 265 | 5 941 |
| **0.50 — shipped** | **0.50** | **0.5222** | **258** | **5 913** |
| 0.75 | 0.25 | 0.5082 | 252 | 5 884 |
| 1.00 (discard it) | 0.00 | 0.4942 | 245 | 5 855 |

The whole range is **2.0% of the +4 cumulative death figure** (5 855 … 5 970), which is a tenth of
that row's 90% band. **The decision matters much less to the shipped numbers than the length of the
argument suggests**, and that is worth saying plainly: the `new`-deaths rows move by ±5% across it,
the `cumulative` rows by ±1%.

`RHO_ADJ = 1.000` — no further correction. The sweep S3 shows the death-bias zero-crossing sits at
about 1.021, but applying it would push `rho` back to 0.533 and undo most of the shrinkage just
argued for; the residual +0.035 backtest bias is left in and disclosed.
`RHO_LONG_WINDOW = 42` days: backtest PART G shows 28/35/42/49/56 all give `rho_long` between 0.4920
and 0.4983 at this anchor and death MAE within 0.013 of each other, so the choice is immaterial.

For comparison the previous rounds' ratio-of-trailing-ratios estimator would have given
`rho_ratio` = 0.20(0.5501) + 0.30(0.5122) + 0.30(0.5120) + 0.20(0.4955) = **0.516366**, and the
previous round's `direct` estimator over the shared case windows **0.523461** — both within 1.2% of
the shipped 0.522155. Every estimator that ends at this anchor contains the hot week, which is why
the explicit shrinkage parameter was needed to express the judgment at all.

### 4.3 The stochastic structure

Per path (all drawn once per path unless stated):

1. **Level** multiplier `lognormal(0, LEVEL_LOGSD = 0.075)` — the four re-centred estimators span
   67.9–72.8/day, i.e. −3.6% to +3.3% about L0, and the sampling error of a 7-day mean at ~500
   cases/week is ±4.5% under pure Poisson and ±8.2% at the measured over-dispersion
   (`K_DAY_CASES` = 30). Backtest PART D confirmed that moving this over 0.050–0.110 changes
   coverage by ≤2 points, so it keeps its measured value.
2. **Growth** `r ~ r0 + GROWTH_SD · t₅`, **`GROWTH_SD = 0.025`/day** (up from 0.0215), Student-t(5)
   tails rescaled to unit variance. The window estimates of §3.2 span 0.0102/day in sign-crossing
   disagreement excluding the 7-day fit; 0.025 puts a 90% interval of about ×0.76 … ×1.32 on the
   weekly factor. **This is the parameter that governs how fast the bands open with horizon**, and
   the backtest raised it above what the window spread alone implies because +2…+4 were otherwise
   under-covered (sweep S4: case `cov50` 0.50 at 0.0215, 0.53 at 0.024, 0.55 at 0.027).
3. **Random walk** on log-intensity, `RW_SD = 0.0145`/day — correlated drift that a single growth
   rate cannot represent. It is the structural counterpart of the staggered provincial epidemics
   (Ituri past peak but still ~72% of cases, North Kivu past its mid-September peak, Haut-Uélé
   sustained, Tshopo re-igniting, eight provinces and 66 health zones affected).
4. **Regime shift**, one `lognormal(0, REGIME_SHIFT_SD = 0.050)` per path shared by all four windows
   and both metrics — a persistent step in reporting or ascertainment. Health-worker strikes over
   unpaid wages and the access/insecurity constraints are exactly what this represents.
5. **Window reporting shock**, one `lognormal(0, WIN_SHOCK_SD = 0.140)` per window, **shared by
   cases and deaths** (they come out of the same sitrep), drawn independently across windows. Raised
   from the previous round's 0.130 because this round's `+1` window is a ragged 8-day bridge rather
   than a clean 7. The weekly scatter about the fitted exponential of §3.4 supports ≈0.130 for
   ordinary wobble.
6. **Missed horizon report**, `MISS_PROB = 0.04` per horizon date, 25% of misses lasting two days
   rather than one (§3.5; lowered from 0.05 as the recent gap rate fell to zero). Missed days are
   picked up by the following window, so the mechanism re-allocates counts between windows rather
   than destroying them, and the cumulative identities hold on every path.
7. **Counting noise**: window total ~ NegBin(mean, k = `K_DAY_CASES`(30) × n_days) for cases, and
   `K_DAY_DEATHS`(50) × n_days for deaths given the realised case count — the measured daily
   dispersions of §3.4 aggregated over the window.
8. **Deaths**: `mean_d = rho_path × (case intensity, DEATH_LAG_DAYS = 0) × window shock × regime ×
   dev^0.85`, where `dev` is the realised case count divided by its own mean.
   `DEATH_CASE_NOISE_SHARE = 0.85` is what makes deaths **track the realised noisy case count**
   rather than carry independent noise. `rho` drifts at `RHO_BETA = −0.002`/week relative with a
   fat-tailed slope (`RHO_SLOPE_SD = 0.012`) spanning both signs, plus **`RHO_EPS_SD = 0.060`
   per-window noise with Student-t(4) tails (`RHO_EPS_DF = 4.0`, new this round)**, clipped to
   [0.25, 0.80]. The fat tail is the targeted repair for the death PIT histogram's decile-10 bulge —
   occasional large *under*-predictions — which a uniformly wider Gaussian would have fixed only by
   over-widening the middle (sweep S5).
9. **Bulk reclassification hazard** `0.0040`/day (one event in 163 days, discounted because 94
   dump-free days have followed and the suspected-case pipeline has shrunk), median size 250 extra
   cases, log-sd 0.55, with 60% of them deaths — the 2026-07-22 step's own within-step ratio was
   236/369 = 0.640.

### 4.4 Dependence between horizons

The four intervals are **not independent**. Each path draws one level multiplier, one regime shift,
one growth rate and one continuous random walk, and the growth rate persists (damped) across all
four weeks, so a path that runs high at +1 tends to run high at +2…+4. Measured on the shipped
simulation (`numbers_trace_2026-10-27.py` §2), the Spearman rank correlation of `new` cases between
horizons is

```
        +1      +2      +3      +4
 +1   1.000   0.432   0.462   0.465
 +2   0.432   1.000   0.683   0.713
 +3   0.462   0.683   1.000   0.788
 +4   0.465   0.713   0.788   1.000
```

+1 is the least correlated with the rest because the independent window shock (0.140) dominates over
eight days while the persistent growth rate has barely had time to act; by +3/+4 the compounding
growth term dominates and the correlation rises to 0.79. Within a window, cases and deaths are
correlated (Spearman) **0.84 → 0.95** across +1 → +4, because they share the window shock and deaths
track the realised case count; the correlation rises with horizon because the shared persistent
components grow relative to the independent per-window noise. The window shock is **the one
deliberately independent component**: reporting wobble mostly re-allocates counts between weeks
rather than creating them, so it should partly average out of the cumulative.

Cumulative is accumulated **on each path** (`cum = anchor + cumsum(new)`) and only then quantiled.
Quantiles are therefore never added across horizons. Only at +1 does `cumulative = anchor + new`
hold quantile-by-quantile; the generator re-asserts that identity exactly after rounding, and the
validator confirms it at all 19 quantiles for both metrics.

---

## 5. Intervention effects within the window

Assessed at the population level and **not** added as a separate term.

*Pharmaceutical.* There is still **no licensed vaccine and no specific licensed treatment for
Bundibugyo virus disease**, and no public statement to the contrary appeared before this cutoff. What
exists in DRC is an occupational vaccination programme for health and frontline workers — the
Ervebo Phase 3 trial that opened 2026-07-31, with **2 007** workers vaccinated as of 2026-09-06 per
the Wikipedia summary, alongside the compassionate-use figures earlier rounds cited. A targeted
occupational programme of that size cannot bend a national reported curve running at ~500 confirmed
cases/week within four weeks. **No pharmaceutical step-change is modelled, and none is assumed to be
missing.** Even if the programme scaled inside the window, the effect would fall mostly outside it,
because reported confirmed counts lag any transmission change.

*Non-pharmaceutical.* Case finding, isolation, contact tracing and safe burial are already running,
and their net effect is **already visible in the fitted decline** — the ×0.977–0.985/week of §3.2
over 49–70 days *is* the observed net response effect, and the four-week plateau is what it
currently amounts to. Adding a further effect on top would double-count the same signal. Several
population-level items point the other way and are carried as spread, not as a median: the outbreak
now spans **eight provinces and 66 health zones**; **health-worker strikes over unpaid wages** are
reported; and M23/ADF/CODECO fighting, displacement and disrupted burials limit access. **No turning
point is imposed in either direction;** the series shows a step down in late September followed by
four flat-to-rising weeks, not a break.

---

## 6. Calibration, the baselines, and the prior rounds scored

### 6.1 Rolling-origin backtest (`numbers_backtest_2026-10-27.py`, confirmed at the shipped parameters by `numbers_confirm_2026-10-27.py`)

The **identical** estimator and simulator are replayed at **17** historical pseudo forecast dates
(every Tuesday 2026-06-30 → 2026-10-20). At each origin the series is truncated at
**origin − `REPORT_LAG` = 3 days**, because at real forecast time the feed lags the forecast date.
With Tuesday origins that lag reproduces **exactly this round's frame** — a **Saturday** anchor, an
**8-day** `+1` Saturday→Sunday bridge, and `+2…+4` seven-day Sunday-to-Sunday windows (the script
prints the anchor weekday and bridge length at every origin; all 17 are Sat / 8 d). Each origin
re-derives its own anchor and horizons by the shipped rules and is scored against whatever the
series has since reported — **58 case points and 58 death points**, at 30 000 paths per origin.

**Shipped parameter set:**

| | n | bias (mean log obs/median) | MAE (log) | cov50 | cov90 |
|---|---|---|---|---|---|
| cases, all | 58 | **−0.005** | 0.260 | **0.55** | **0.91** |
| deaths, all | 58 | **+0.044** | 0.336 | **0.50** | **0.90** |
| cases +1 / +2 / +3 / +4 | 16/15/14/13 | −0.00 / +0.01 / +0.00 / −0.03 | — | 0.44/0.67/0.57/0.54 | 0.88/0.93/0.93/0.92 |
| deaths +1 / +2 / +3 / +4 | 16/15/14/13 | +0.05 / +0.06 / +0.05 / +0.01 | — | 0.44/0.60/0.57/0.38 | 0.88/0.93/0.86/0.92 |

(The deterministic central path alone scores case bias **−0.0001**, case MAE 0.2601, death bias
+0.0379, death MAE 0.337.)

PIT deciles: cases `[2,10,10,5,5,6,5,7,4,4]`, deaths `[2,8,13,4,6,5,4,3,4,9]`. The case histogram is
acceptably flat. The death histogram is still mildly **bimodal** (a bulge in deciles 2–3 and another
in decile 10) — "usually a small over-prediction, occasionally a large under-prediction". The
Student-t(4) ratio noise introduced this round shrank the decile-10 bulge from 10 to 9 and lifted
death `cov90` from 0.86 to 0.90, but did not remove the shape; **the death side remains the weaker
half of this forecast.**

**Report-lag sensitivity** (`numbers_confirm_2026-10-27.py` → `numbers_lagcheck_2026-10-27.json`), shipped parameters:

| frame | anchor weekday | `+1` bridge | cases bias / MAE / cov50 / cov90 | deaths bias / MAE / cov50 / cov90 |
|---|---|---|---|---|
| `REPORT_LAG` = 2 | Sat & Sun | 7–8 d | +0.008 / 0.240 / 0.59 / 0.93 | +0.055 / 0.322 / 0.50 / 0.90 |
| **`REPORT_LAG` = 3 (this round's frame)** | Sat | 8 d | **−0.005 / 0.261 / 0.53 / 0.91** | **+0.043 / 0.335 / 0.47 / 0.88** |
| `REPORT_LAG` = 4 | Thu & Fri | 9–10 d | +0.005 / 0.265 / 0.55 / 0.93 | +0.063 / 0.351 / 0.47 / 0.90 |

The 90% bands hold up across all three frames and the central bias stays within ±0.01 for cases and
+0.04 to +0.06 for deaths, so the calibration is not an artefact of the particular lag.

**How the widths were reached.** Backtest PART C and sweep S4 sweep `GROWTH_SD` × `WIN_SHOCK_SD`. The
shortfall splits into a **horizon-flat** part, fixed by `WIN_SHOCK_SD` — at `GROWTH_SD` = 0.016,
raising it 0.105 → 0.160 lifts case `cov90` from 0.88 to 0.91 — and a **compounding** part, fixed by
`GROWTH_SD` — at `WIN_SHOCK_SD` = 0.140, raising it 0.0215 → 0.027 lifts case `cov50` from 0.52 to
0.55. 0.027/0.160 drove case `cov50` to 0.55 and would have been over-wide in the middle, so
**0.025 / 0.140** was taken. `LEVEL_LOGSD` and `REGIME_SHIFT_SD` were swept over 2× ranges (PART D):
coverage moves by ≤2 points across the whole 3×3 grid, so both keep their measured values.
`K_DAY_DEATHS` over 25–90 moves death `cov50` by 3 points and MAE by 0.001 (sweep S6), so 50 is
taken at the middle of the measured range.

### 6.2 The baselines this forecast has to beat (`numbers_backtest_2026-10-27.py` PART A2)

Three series-only baselines were built and replayed over the **same 17 origins and the same 58
points** as the model, with the `+1` window scaled to the bridging-interval length in every case:

| baseline | case bias | case MAE | case bias +3/+4 | death bias | death MAE |
|---|---|---|---|---|---|
| **B1** last 7-day total held flat | +0.072 | **0.249** | +0.098 | +0.079 | **0.297** |
| **B2** growth of the last two weekly totals continued | −0.055 | 0.537 | −0.086 | −0.117 | 0.619 |
| **B3** 8-week log-linear weekly trend continued | −0.207 | 0.310 | −0.301 | −0.518 | 0.569 |
| **MODEL (shipped)** | **−0.005** | 0.260 | **−0.005** | **+0.044** | 0.336 |

Read honestly:

- **B2 is hopeless** (MAE 0.54–0.62): a two-week ratio is almost pure noise in this series and
  extrapolating it four weeks is destructive. Beaten by a factor of two on case MAE and nearly two
  on deaths.
- **B3 is badly biased** (−0.21 cases, −0.52 deaths, and −0.30 at +3/+4 for cases): the 8-week trend
  keeps projecting a decline that has not materialised for four weeks. Beaten on both bias and MAE
  for both metrics.
- **B1 is genuinely hard to beat on point accuracy** — as the published rolling-origin evaluation of
  this outbreak also found. **The model loses to B1 on MAE for both metrics this round** (0.260 vs
  0.249 for cases, 0.336 vs 0.297 for deaths) while carrying roughly **one-fourteenth of its case
  bias** (−0.005 vs +0.072) and **just over half its death bias** (+0.044 vs +0.079), with the case
  gap widening at +3/+4 (−0.005 vs +0.098). That trade-off is the right one here for two reasons: a
  bias of +0.07 is a systematic 7% shift of the *whole* predictive distribution, which costs
  interval coverage as well as point accuracy; and because `cumulative` compounds four increments, a
  +7% per-window bias becomes a ≈7% error in every `cumulative` row, where a symmetric MAE
  difference of 0.011 in log units largely cancels. B1 also produces **no intervals at all**, so it
  cannot answer the question this task asks. **The MAE loss to B1 on both metrics is a real
  limitation of this round and is stated rather than hidden**; no attempt was made to blend the two,
  because tuning a blend on 58 overlapping points would be over-fitting. The 0.011 case-MAE gap over
  58 autocorrelated points is within sampling noise; the 0.039 death-MAE gap is not, and §4.2 says
  exactly what was bought with it.

At this anchor the baselines sit at (diag J / params JSON): **B1** 582 / 509 / 509 / 509 new cases
and 320 / 280 / 280 / 280 deaths (+4 cumulative 12 073 and 6 001); **B2** 627 / 585 / 624 / 666 cases
and 411 / 447 / 557 / 693 deaths; **B3** 501 / 429 / 419 / 410 cases and 259 / 224 / 221 / 218
deaths. The shipped medians (565 / 499 / 500 / 501 and 293 / 258 / 258 / 258) sit **just below B1 and
well above B3 on both metrics**. §7.2 gives the percentile of each.

### 6.3 The prior rounds of this task (`numbers_priorcheck_2026-10-27.py`)

Across all thirteen previous rounds, **84 windows have now closed completely** (42 per metric). A
window is counted only when **both** its endpoints are reported dates in the series — no
interpolation is used in scoring, which is stricter than previous rounds' count.

| | n | mean log(obs/median) | median ratio | MAE (log) | cov50 | cov90 |
|---|---|---|---|---|---|---|
| cases | 42 | −0.005 | 1.00 | 0.221 | 0.50 | 0.95 |
| deaths | 42 | +0.002 | 0.98 | 0.208 | 0.55 | 0.95 |
| cases, last 5 rounds | 14 | +0.003 | 1.00 | 0.238 | 0.43 | 0.93 |
| deaths, last 5 rounds | 14 | −0.003 | 1.00 | 0.210 | 0.50 | 0.86 |

The medians have been **unbiased on average** and the 90% bands are, if anything, slightly wide
(0.95). Round by round the medians still whipsaw (−0.336, +0.076, +0.489, −0.176, −0.084, +0.122,
−0.107, −0.320, −0.069, +0.411, +0.120, +0.083 for the twelve rounds with closed windows).

**What has closed since the previous round was issued:**

| round | metric | hz | window | days | observed `new` | prior median | ratio | ≈ pctile | in 50% | in 90% |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026-09-22 | cases | +4 | 10-11 → 10-18 | 7 | 486 | 478 | 1.017 | 75 | yes | yes |
| 2026-09-22 | deaths | +4 | 10-11 → 10-18 | 7 | 221 | 225 | 0.982 | 50 | yes | yes |
| 2026-09-29 | cases | +3 | 10-11 → 10-18 | 7 | 486 | 272 | **1.787** | 95 | no | yes |
| 2026-09-29 | deaths | +3 | 10-11 → 10-18 | 7 | 221 | 135 | **1.637** | 95 | no | yes |
| 2026-10-06 | cases | +2 | 10-11 → 10-18 | 7 | 486 | 423 | 1.149 | 70 | yes | yes |
| 2026-10-06 | deaths | +2 | 10-11 → 10-18 | 7 | 221 | 202 | 1.094 | 65 | yes | yes |
| 2026-10-13 | cases | +1 | 10-10 → 10-18 | 8 | 574 | 519 | 1.106 | 70 | yes | yes |
| 2026-10-13 | deaths | +1 | 10-10 → 10-18 | 8 | 266 | 249 | 1.068 | 65 | yes | yes |

**And the previous round's `+1` window, which has not quite closed.** Its horizon date 2026-10-25
is one day beyond the series' last reported date (2026-10-24), so it cannot be scored exactly. Six
of its seven days have elapsed, and pro-rating the elapsed part to the full window gives:

| 2026-10-20 round, `+1` 2026-10-18 → 2026-10-25 | elapsed | observed in 6 d | pro-rated to 7 d | prior median | ratio |
|---|---|---|---|---|---|
| cases | 6/7 d | 412 | 480.7 | 480 | **1.001** |
| deaths | 6/7 d | 239 | 278.8 | 226 | **1.234** |

**What the comparison says, and what changed because of it.**

1. **The case side is working and was left alone.** The previous round's `+1` case median of 480
   pro-rates to a ratio of **1.001** — as close as this gets. The case method this round is the same
   method with one more week of data: the only case-side change is `GROWTH_PERSISTENCE_WEIGHT`
   0.50 → **0.55**, which is where the backtest's case-bias zero-crossing has moved, and it changes
   the central path by well under 1%. The cumulative case medians on the three shared horizon dates
   are **essentially identical to last round's** (10 527 → 10 529 at 2026-11-01, 11 029 → 11 039 at
   2026-11-08, 11 532 → 11 552 at 2026-11-15 — `numbers_trace_2026-10-27.py` §5). That coherence
   across an independent re-estimation is the strongest single check in this document.
2. **The death side under-predicted by 23% and has been rebuilt.** This is the same sign of error the
   previous round diagnosed (six windows all above the median at percentiles 61–74) and tried to fix
   with `RHO_ADJ` 0.995 → 1.010; it was not enough, because the problem is not a constant lag
   correction but a *level* that moved. Changes made as a direct result:
   - the death level is now estimated on the **7-day window alone**
     (`DEATH_LEVEL_WINDOW_WEIGHTS = {7: 1.0}`, new), instead of sharing the case level's blend, which
     sweep S2 shows is better on death MAE at every shrinkage setting (0.297 vs 0.317 at shrink 0,
     0.333 vs 0.345 at shrink 0.45);
   - an **explicit shrinkage parameter** (`RHO_SHRINK_LONG`, new) now carries the judgment about how
     much of a ratio excursion persists, set at **0.50** on the evidence of §4.2 rather than left
     implicit in a window-weight choice;
   - `DEATH_LAG_DAYS` 1 → **0**, on the measured lag-0 peak of §3.3;
   - `RHO_ADJ` 1.010 → **1.000**, because the shrinkage already supplies the needed restraint;
   - `RHO_EPS_SD` 0.045 → **0.060** with **Student-t(4) tails** (`RHO_EPS_DF`, new), lifting death
     `cov90` from 0.86 to 0.90.
   Net effect: the death medians on the three shared horizon dates rise **12.7%** (229 → 258 per
   week) and the cumulative death medians rise 1.4–2.4%.
3. **Widths were re-tuned for an 8-day bridge**, not uniformly widened: `WIN_SHOCK_SD`
   0.130 → 0.140 (ragged `+1`), `GROWTH_SD` 0.0215 → 0.025 (+2…+4 were under-covered),
   `K_DAY_CASES` 27 → 30 and `K_DAY_DEATHS` 40 → 50 (both at the measured daily dispersions, which
   tightened), `MISS_PROB` 0.05 → 0.04 (no unreported day in the last fortnight).
4. **The two 2026-09-29 `+3` misses are a reminder, not a correction.** That round's medians (272
   cases, 135 deaths for the week ending 2026-10-18) were roughly 40% below what came — it forecast
   a continuing steep decline that stalled. Both outturns still landed inside the 90% band. Nothing
   in this round is tuned to that episode, but it is why `GROWTH_SD` is kept generous.

A note on the shipped file format: rounds up to and including 2026-10-20 wrote CRLF line endings
(`csv.writer`'s default). **This round writes LF**, so the header matches the specification line
byte-for-byte and no consumer that splits on commas picks up a stray `\r` in `hi90`. The validator
now checks this.

---

## 7. Tracing every CSV value

### 7.1 The deterministic central path (`numbers_params_2026-10-27.json`)

`mu(t) = L0 · exp(r0 · Σ_{k≤t} 0.85^((k−1)/7))` with **L0 = 70.45202** and **r0 = +0.0003584**;
deaths are `rho · mu` with **rho = 0.522155** and no lag:

| horizon | days | Σ mu = central `new` cases | central `new` deaths | shipped median cases | shipped median deaths |
|---|---|---|---|---|---|
| +1 | **8** | **564.48** | **294.75** | **565** | **293** |
| +2 | 7 | **495.03** | **258.48** | **499** | **258** |
| +3 | 7 | **495.91** | **258.94** | **500** | **258** |
| +4 | 7 | **496.66** | **259.33** | **501** | **258** |

The simulated medians reproduce the deterministic path to within 0.8% for cases and 0.6% for deaths;
the small differences are the median-vs-mean shift of a right-skewed compounded distribution, the
~1% downward pull of the missed-report mechanism and the upward pull of the dump hazard, acting in
opposite directions. **On a per-day basis the four windows are 70.6, 71.3, 71.4, 71.6 cases/day — the
central path is flat**, rising 0.6% in total from +1 to +4 (70.56 → 70.95 cases/day on the
deterministic path); the `+1` figure is larger only
because its window is 8 days (565 × 7/8 = 494, the same weekly rate as +2…+4).

Cumulative medians follow by path-wise accumulation, **not** by adding medians:
9964 + 565 = **10 529** at +1 (this identity holds at *every* quantile, by construction), then
**11 039**, **11 552**, **12 065**. Deaths: 4841 + 293 = **5 134**, then **5 399**, **5 666**,
**5 932**. The implied median deaths/cases per window is 0.5186 / 0.5170 / 0.5160 / 0.5150 — the
`RHO_BETA` drift, visible and small — and the implied cumulative reported CFR on 2026-11-22 is
**0.4917**, against 0.4858 at the anchor.

Central 50% bands, which are the more useful statement than the 90%:

| | +1 (11-01, 8 d) | +2 (11-08) | +3 (11-15) | +4 (11-22) |
|---|---|---|---|---|
| cases `new` 50% | 488 – 656 | 404 – 616 | 383 – 655 | 364 – 692 |
| deaths `new` 50% | 247 – 348 | 204 – 325 | 194 – 343 | 184 – 362 |
| cases `cumulative` 50% | 10 452 – 10 620 | 10 887 – 11 219 | 11 300 – 11 856 | 11 691 – 12 531 |
| deaths `cumulative` 50% | 5 088 – 5 189 | 5 314 – 5 502 | 5 529 – 5 834 | 5 732 – 6 183 |

### 7.2 Where the named scenarios fall in the shipped distribution

Each scenario carries the anchor-week totals (**509 cases, 280 deaths**, Saturday-to-Saturday)
forward at a stated weekly factor, scaled to each window's own length
(`numbers_windowcheck_2026-10-27.py` PARTS C–D):

| scenario | ×/week | +1 | +2 | +3 | +4 | percentiles of `new` cases | +4 cum cases | pctile |
|---|---|---|---|---|---|---|---|---|
| +10%/week re-acceleration | 1.100 | 649 | 624 | 687 | 755 | 73 / 76 / 79 / 80 | 12 679 | 80 |
| 5-week weekly regression | 1.052 | 616 | 567 | 597 | 628 | 65 / 66 / 67 / 68 | 12 373 | 68 |
| 35-day QP fit continues | 1.050 | 615 | 565 | 593 | 623 | 65 / 65 / 67 / 68 | 12 360 | 67 |
| 21-day QP fit continues | 1.039 | 608 | 552 | 574 | 596 | 63 / 63 / 64 / 64 | 12 294 | 64 |
| 4-week weekly regression | 1.029 | 601 | 541 | 557 | 574 | 61 / 60 / 61 / 61 | 12 238 | 61 |
| 28-day QP fit continues | 1.026 | 599 | 537 | 551 | 565 | 60 / 60 / 60 / 60 | 12 217 | 59 |
| 42-day QP fit continues | 1.024 | 598 | 535 | 548 | 561 | 60 / 59 / 59 / 59 | 12 206 | 59 |
| **flat persistence (B1)** | 1.000 | 582 | 509 | 509 | 509 | 55 / 53 / 52 / 51 | 12 073 | 51 |
| **shipped median** | — | **565** | **499** | **500** | **501** | **50 / 50 / 50 / 50** | **12 065** | **50** |
| 8-week weekly regression (B3 rate) | 0.978 | 567 | 485 | 474 | 464 | 50 / 47 / 45 / 43 | 11 954 | 43 |
| 56-day QP fit continues | 0.977 | 567 | 485 | 474 | 463 | 50 / 46 / 44 / 43 | 11 952 | 43 |
| 10-week weekly regression | 0.977 | 566 | 484 | 473 | 462 | 50 / 46 / 44 / 43 | 11 950 | 42 |
| renewed −8%/week decline | 0.920 | 529 | 426 | 392 | 360 | 38 / 31 / 27 / 24 | 11 671 | 24 |
| renewed −15%/week decline | 0.850 | 483 | 359 | 305 | 260 | 24 / 15 / 11 / 9 | 11 371 | 9 |

**This is the single most useful table for judging the forecast.** The shipped median sits
essentially **at flat persistence** (within 1–5 percentiles at every horizon), a touch below it
because the 55% shrinkage toward persistence leaves a trend of only ×1.0025/week while the anchor
week sits 3.2% above the blended level. A reader who believes the medium-run −2 to −2.5%/week decline
will resume should read the **42nd–45th percentile** column (+4 weekly new cases ≈ 460–475, +4
cumulative ≈ 11 950–11 960); a reader who believes the trough-aligned positive fits should read the
**64th–68th** (+4 weekly new cases ≈ 595–630, cumulative ≈ 12 290–12 375). Both are inside the band
by design.

The death table runs in parallel: **flat persistence (280/week) is the 58th percentile** of the +4
cumulative-death distribution, the 8-week regression the 50th, the 28-day QP fit the 66th, and a
renewed −8%/week decline the 31st. The shipped death median is therefore deliberately **below** flat
persistence, by 8%, which is §4.2's half-shrinkage made visible. The parallel ratio table makes the
same point from the other side, holding the shipped case path fixed:

| assumed weekly d/c ratio | +1 | +2 | +3 | +4 | percentiles of `new` deaths |
|---|---|---|---|---|---|
| anchor week's 0.5501 held | 311 | 274 | 275 | 276 | 59 / 57 / 56 / 55 |
| **shipped rho 0.5222** | **295** | **261** | **261** | **262** | **51 / 51 / 51 / 51** |
| 13-week mean 0.5064 | 286 | 253 | 253 | 254 | 46 / 47 / 48 / 49 |
| 42-day ratio 0.4942 | 279 | 247 | 247 | 248 | 42 / 45 / 46 / 47 |
| Sep–Oct low 0.4700 | 266 | 235 | 235 | 235 | 35 / 39 / 41 / 43 |

Every one of those readings is between the 35th and 59th percentile of the shipped distribution —
i.e. **the whole live range of the death-ratio question sits inside the shipped 50% band.**

Other probabilities from the shipped distribution (`numbers_trace_2026-10-27.py` §4):
P(+4 week is lower than the +2 week) = **0.49**; P(every one of the four windows comes in below the
anchor-week rate) = **0.26**, P(all four above) = **0.21**; P(+4 weekly new cases < 350) = 0.22;
P(> 650) = 0.29; P(cumulative cases on 2026-11-22 > 11 500) = **0.86**, P(> 12 000) = **0.54**,
P(> 13 000) = 0.12; P(cumulative deaths on 2026-11-22 > 5 500) = **0.94**, P(> 6 000) = 0.42;
P(cumulative deaths cross 5 000 by 2026-11-01) = 0.99; P(the implied +2 d/c ratio exceeds 0.55) =
0.33, P(it falls below 0.47) = 0.23.

### 7.3 Why the bands widen the way they do

| | +1 (8 d) | +2 | +3 | +4 |
|---|---|---|---|---|
| cases `new` 90% band | 392–827 | 291–863 | 248–1010 | 213–1164 |
| implied log-sd | 0.227 | 0.330 | 0.427 | 0.516 |
| as a ratio to the median | ×0.69 … ×1.46 | ×0.58 … ×1.73 | ×0.50 … ×2.02 | ×0.43 … ×2.32 |
| deaths `new` 90% band | 190–453 | 142–466 | 122–540 | 105–619 |
| implied log-sd | 0.264 | 0.361 | 0.452 | 0.539 |
| cases `cumulative` 90% band | 10 356–10 791 | 10 701–11 564 | 10 989–12 486 | 11 233–13 583 |
| implied log-sd | 0.013 | 0.024 | 0.039 | 0.058 |
| deaths `cumulative` 90% band | 5 031–5 294 | 5 210–5 697 | 5 361–6 177 | 5 489–6 745 |
| implied log-sd | 0.015 | 0.027 | 0.043 | 0.063 |

At +1 the width is dominated by the window reporting shock (0.140), the anchor-level uncertainty
(0.075) and counting noise; the growth rate has had only eight days to diverge. From +2 the
persistent growth-rate uncertainty compounds, and by +4 it dominates: the `new` band spans
×0.43 … ×2.32 of the median. **The bands are 5–15% wider at every horizon than last round's**, for
three stated reasons: the `+1` window is a ragged 8 days rather than a clean 7, `GROWTH_SD` was
raised to repair +2…+4 coverage, and the horizons reach **29 days** rather than 28 — **beyond the
21-day maximum operational horizon that the published rolling-origin evaluation of this outbreak
recommends**, which is itself a reason the +4 band is this wide. Deaths are 4–16% wider than cases at
every horizon because the ratio carries its own slope and fat-tailed noise on top of the shared case
spread.

Cumulative bands are proportionally far tighter (+4: 11 233–13 583 around 12 065, ×0.93 … ×1.13)
because the 9 964 already banked at the anchor is certain; the uncertainty applies only to the
~2 100-case increment.

### 7.4 How to re-derive any single CSV cell

Row `cases,new,+2` column `hi70`, for example, is the 85th percentile of
`simulate(...)["new_c"][:, 1]` under seed 20261027 with the `PARAMS` block as printed in
`numbers_params_2026-10-27.json`; nothing between the series and that number is hand-entered. Run
`python3.13 reasoning/code/numbers_forecast_2026-10-27.py` to reproduce the whole file bit-for-bit,
and `python3 reasoning/code/numbers_validate_2026-10-27.py` to re-check it.

---

## 8. Key assumptions, and where the data are thin

1. **The case series stays on the ≈480–510/week plateau it has held for four weeks, flat.** This is
   the largest case-side assumption, and the data genuinely disagree about it: the 21- and 35-day
   fits say +3.9% to +5.0%/week, the 56- and 70-day say −2.3%/week, the three-week weekly regression
   says +8.3% and the eight-week says −2.2%, and the four-week block comparison says −1.6%. The
   central path takes a blend across seven windows (+0.56%/week) shrunk 55% toward persistence
   (+0.25%/week before damping). §7.2 gives the percentile of every alternative.
2. **Half of the anchor week's death:case excursion persists** (`RHO_SHRINK_LONG` = 0.50). The
   direct evidence brackets 0.42–0.63; the unconditional backtest prefers 0.00; the thin recent-regime
   AR(1) prefers ≈1.0. The whole live range moves the `new`-death rows by ±5% and the
   `cumulative`-death rows by ±1%, and every point in it sits inside the shipped 50% band (§7.2).
   **If the step is real and persists, the death rows are about 5% low; if it fully reverts, about
   5% high.**
3. **No turning point is imposed, in either direction.** The growth random walk and the Student-t
   growth draw let paths re-accelerate or break downward; nothing forces either. Essentially half the
   simulated paths (0.49) have a lower +4 week than +2 week.
4. **No saturating curve.** Explicitly rejected on published evidence for this outbreak.
5. **No pharmaceutical step-change within the window** — no licensed vaccine or specific treatment
   for this virus species exists, and the DRC programme is an occupational one of ~2 000 workers as
   of the last published figure. Non-pharmaceutical response effects are assumed to continue at
   their currently observed net strength, no more and no less.
6. **Reporting continues at roughly the current cadence.** Zero of the last fourteen days carry no
   sitrep; the model carries a 4% chance that a horizon Sunday is unreported, plus ordinary wobble
   through the window shock. A *sustained* reporting breakdown — plausible given the insecurity,
   access constraints and reported health-worker strikes over unpaid wages — is outside the modelled
   range and would push outturns below the band.
7. **The anchor row is taken at face value**, and here it is unusually well corroborated: ECDC's
   2026-10-26 page and the Wikipedia table both carry 9 964 for the 2026-10-24 data cut, and
   Wikipedia carries 4 841 for deaths as well.

**Where the data are too thin for a defensible forecast, stated plainly:**

- **+4 is a 29-day horizon**, eight days beyond the 21-day operational maximum the published
  rolling-origin evaluation of this outbreak recommends. The +4 row rests on a structural argument
  (compounding growth uncertainty) plus a backtest with only **13 non-overlapping +4 observations**.
  Treat the +4 median as a centre of mass, not a point prediction.
- **The death-step question cannot be resolved from 13 weekly observations.** Four estimators of the
  same persistence parameter give 0.37, 0.58, −0.10 and 1.00. The forecast does not claim to know;
  it takes the midpoint of the two aimed at the right quantity and shows (§7.2) that the whole live
  range sits inside its own 50% band. **This is the weakest link in this round's forecast.**
- **The sign conflict between growth windows cannot be resolved from 163 daily totals.** Whether the
  2026-09-28 → 10-24 recovery is a genuine stall of the decline, a catch-up after the 09-21/09-26
  dip, or noise, is not identifiable from the national series alone.
- **The flat baseline still beats the model on point accuracy for both metrics** (case MAE 0.249 vs
  0.260, death MAE 0.297 vs 0.336 over 58 rolling-origin points, §6.2). The model is kept because its
  case bias is fourteen times smaller and its death bias roughly half, which matters more for the
  cumulative rows and for interval coverage — and because B1 produces no intervals at all — but this
  is a known weakness and not a solved problem.
- **No sub-national detail is in the reference series.** The provincial staggering that keeps the
  national curve flat (Ituri past peak but still ~72% of cases, North Kivu past peak, Haut-Uélé
  sustained, Tshopo re-igniting, eight provinces and 66 health zones) is known only from ECDC and
  other narrative sources and is represented only crudely, through the random walk and the
  persistence shrinkage. A province-level model is not possible from this file.
- **The feed is revised retrospectively.** No revision has touched the confirmed series since the
  previous round, but ECDC's "continuous review and harmonisation" caveat stands, and its death count
  already sits 10 above the series at the same data cut (§1.2). A harmonisation step inside the window
  would move the reported counts independently of transmission. That risk is carried only through
  `REGIME_SHIFT_SD` and the bulk-reclassification hazard.

---

## 9. The shipped CSV

`forecasts/numbers/2026-10-27_full.csv` — 16 rows (2 metrics × 2 types × 4 horizons), DRC only,
header exactly as specified, LF line endings.

Self-check (`numbers_validate_2026-10-27.py`, which re-derives the anchor, the horizons and the
window lengths from the series without importing the model and without numpy): header matches
character-for-character; 16 rows; all values non-negative integers; `lo90 ≤ lo80 ≤ … ≤ median ≤ … ≤
hi90` at every row; `days_from_anchor` = 8/15/22/29 so `new` covers the 8-day bridging interval at +1
and 7 days at +2…+4; every cumulative quantile ≥ the anchor and non-decreasing across horizons;
`+1 cumulative = anchor + +1 new` at all 19 quantiles for both metrics; and every `new` median within
[0.25×, 3×] of the scaled anchor-week total. **1618 checks, 0 failures.**
