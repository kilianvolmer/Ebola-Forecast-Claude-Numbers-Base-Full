# DRC — reported confirmed case & death numbers forecast
## Round 2026-11-03 (2026 Bundibugyo virus disease outbreak)

**Output:** `forecasts/numbers/2026-11-03_full.csv` — 16 rows, DRC only
**Forecast date:** 2026-11-03  **Information cutoff:** 2026-11-03T06:21Z (pipeline shared issue time)
**Anchor:** 2026-10-31 — cumulative confirmed **cases 10 467**, cumulative confirmed **deaths 5 103**

This forecasts **reported confirmed counts only** — what the national series will print on
2026-11-08, -11-15, -11-22 and -11-29. It is not a forecast of true infections, of curve shape or
turning points, of geographic spread, or of under-ascertainment. No under-reporting correction is
applied anywhere. No clinical, laboratory, diagnostic, treatment or sample-handling content enters
at any point; the only non-repository material used is population-level epidemiology, programme
status and forecasting methodology.

**The one-line summary of this round:** cases printed a **fifth** flat week (503 against 509, 477,
434, 477) and the case forecast is, after re-estimation from a new anchor, **numerically identical
to last round's** on the three shared horizon dates; the death:case ratio that spiked to 0.550 in
the previous anchor week **came back to 0.521 rather than to its old 0.487**, so the elevated
fortnight is now a two-week regime rather than a one-week spike, and the death-side judgment has
moved from "how much of a spike survives" to "is this a new level".

---

## 1. Sources

### 1.1 In-repo — the only source of current-outbreak figures

| File | What it was used for |
|---|---|
| `data/processed/DRC_numerical_data_daily.csv` (**161 DRC rows carrying at least one confirmed metric**, 2026-05-14 → 2026-10-31; a 170-day record. 161 rows carry cumulative confirmed cases, 160 carry cumulative confirmed deaths) | **Every** current-outbreak number in this document: the anchor, all levels, all growth fits, dispersion, death:case ratios, the reporting-gap census, the baselines, and every backtest and prior-round actual. Columns used: `national_cumulative_confirmed_cases`, `national_cumulative_confirmed_deaths`. |
| `data/processed/DRC_numerical_data_daily_metadata.json` | Provenance only (the INRB-UMIE/BDBV2026-Data feed and the INSP sitrep fallback, `https://insp.cd/sitrep-n170-mve-bdbv-31-10-2026/`, report date 2026-10-31). The CSV is the reference. **Note:** the metadata's per-file `latest_date` fields still say 2026-10-29 while the CSV runs to 2026-10-31; the CSV is what the task specifies as the reference and is what is used. |
| `data/processed/outdated_INSP_reports.csv` | Retrospective-revision census: five superseded sitreps, the most recent n140 (2026-10-01) replaced on 2026-10-05. **No new supersession since the previous round.** |
| `forecasts/numbers/2026-07-28_full.csv` … `2026-10-27_full.csv` and the matching `reasoning/*_numbers-forecast-full.md` | The fourteen prior rounds of this task, scored in §6.3. No `prior_forecasts/` mount exists in this session, so the in-repo copies are the priors. |

**The series is unrevised.** `git diff` between the two most recent data syncs shows the file was
**purely appended** — seven new rows, 2026-10-25 … 2026-10-31, and not one byte changed above them.
Independently, `numbers_diag_2026-11-03.py` block N re-checks the four dates the previous round
anchored or reported on: 2026-10-04 is still 8603/4148, 2026-10-11 still 9066/4381, 2026-10-18
still 9552/4602, 2026-10-24 still 9964/4841. All match.

**The one data-handling complication of this round.** The row for **2026-10-30 reports cumulative
cases (10 414) but leaves cumulative deaths blank.** This is the first metric-level blank in the
record (the only other missing days, 2026-10-07 and 2026-10-08, are whole rows with neither metric).
It is handled structurally rather than by dropping the row — see §2 and §4.0.

### 1.2 Web — qualitative, programme and methodological context only, never a count

| Source | Published / retrieved | What it contributed |
|---|---|---|
| [ECDC — Ebola disease outbreak caused by Bundibugyo virus, update of 2026-10-30](https://www.ecdc.europa.eu/en/public-health-events/2026-eip-00026/2026-10-30) | update **2026-10-30**, data to 2026-10-28; retrieved 2026-11-03 | **10 274 confirmed cases / 4 992 deaths**, labelled "as of 29 October", data cut 28 October — **identical to the in-repo row for 2026-10-28 on both metrics**. **Eight provinces, 67 of 178 health zones** (one newly affected, Yakoma in Nord Ubangi). Province split: Ituri 7 318 / 3 418, Nord-Kivu 2 391 / 1 341, Haut-Uélé 450 / 199, Tshopo 91 / 27, Bas-Uélé 13 / 4, Nord Ubangi 6 / 1, Sud-Kivu 3 / 1, Sud Ubangi 2 / 1. Contacts under follow-up 87.2%. DRC data "under continuous review and harmonisation"; gaps in epidemiological information and limited contact follow-up mean the outbreak "is likely larger than reported"; insecurity and humanitarian challenges limit information on transmission chains. **No later update existed at the cutoff.** |
| [ECDC — update of 2026-10-28](https://www.ecdc.europa.eu/en/public-health-events/2026-eip-00026/2026-10-28) | update **2026-10-28**, data to 2026-10-26 | **10 141 / 4 928** — **identical to the in-repo row for 2026-10-26 on both metrics**. 66 of 178 health zones. The increment it reports (**78 new cases: Ituri 40, Nord-Kivu 30, Haut-Uélé 6, Tshopo 2**) is the provincial-composition datum used in §4.2. |
| [ECDC — Ebola disease: Multi-country outbreak 2026](https://www.ecdc.europa.eu/en/ebola-disease-multi-country-outbreak-2026) | page last updated **2026-10-30 16:00**; retrieved 2026-11-03 | Same DRC totals. Other countries, context only: Kenya 9 cases / 2 deaths as of 26 October, last case 20 October; Nigeria 1 imported case (20 October), medically evacuated; Uganda's outbreak **ended**. Four EU/EEA evacuated/imported cases since May, all health or humanitarian workers. |
| [WHO DON 2026-DON622](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON622) | **2026-10-23**, data to 2026-10-20 | **9 704 / 4 687** — identical to the in-repo row for 2026-10-20. Crude CFR 48.3%; 66 health zones in eight provinces; transmission "sustained and high-level"; **50 of 66 affected health zones reported at least one new case in the prior 21 days**. Nord-Kivu carries the **highest provincial CFR, 55.9%**, against Ituri's epicentre share. **307 of 482 recent deaths occurred in communities**, indicating late detection. Contact follow-up 79.7% against a 95% target. Critical funding gaps. **No newer DON before this cutoff** (searched 2026-11-03). |
| [Wikipedia — 2026 Central Africa Ebola epidemic](https://en.wikipedia.org/wiki/2026_Central_Africa_Ebola_epidemic) | retrieved 2026-11-03 | Population-level context only: **10 467 confirmed cases / 5 103 deaths as of 31 October** — **matches the in-repo anchor exactly on both metrics**; 494 suspected; 2 824 recovered; CFR 48.8%; **67 health zones**. Milestones: 8 000 on 27 Sep, 9 000 on 10 Oct, **10 000 on 25 Oct**; deaths 4 000 on 2 Oct, **5 000 on 29 Oct**. Response constraints — M23/ADF/CODECO fighting, M23 control of Goma and Bukavu, attacks on burial teams and ambulances, large-scale displacement, aid cuts after the USAID dismantling, **health-worker strikes over unpaid wages in Ituri in July–August**, patients leaving treatment facilities, and the statement that the true scale "likely exceeds confirmed counts". Ervebo trial: **2 007** health and frontline workers vaccinated as of 6 September. |
| [medRxiv 10.64898/2026.07.28.26359159v1](https://www.medrxiv.org/content/10.64898/2026.07.28.26359159v1.full) | preprint 2026-07-28 | Rolling-origin evaluation of short-term forecast models for **this** outbreak: the naive "recent seven-day mean increment" baseline had the **best point accuracy** for confirmed cases at 7/14/21 days; the saturating **Gompertz curve was the worst-calibrated candidate at every horizon**; un-recalibrated 80% intervals decayed to 29% coverage at 21 days; **21 days is the recommended operational maximum horizon**. |
| [Lancet Infect Dis — recalibrated stochastic modelling study](https://www.thelancet.com/journals/laninf/article/PIIS1473-3099(26)00320-8/fulltext) and [CDC MMWR modelled scenario projections](https://www.cdc.gov/mmwr/volumes/75/wr/mm7522e1.htm) | 2026 | Checked for an existing published projection covering this window. Both are calibrated to data through roughly June–July 2026 and their projection horizons have long since closed, so **neither supplies a live forecast for November 2026**. Searched 2026-11-03; **no published projection anchored later than July 2026 was found**, so there is no external forecast to compare the CSV with. |

**No disagreement to report this round.** Every external figure that quotes a DRC cumulative count
agrees with the in-repo series **exactly, on both metrics**: 9 704 / 4 687 at 2026-10-20 (WHO),
10 141 / 4 928 at 2026-10-26 (ECDC), 10 274 / 4 992 at 2026-10-28 (ECDC), 10 467 / 5 103 at
2026-10-31 (Wikipedia). Last round ECDC's death figure sat 10 above the series; that gap has closed.
ECDC continues to label its counts "as of" the day **after** the data cut — a labelling convention,
not a disagreement.

Nothing operational, biological or clinical was read, retained or used from any of these sources.

### 1.3 Code — all under `reasoning/code/`, all executed

| Script | Role | Output |
|---|---|---|
| `numbers_model_2026-11-03.py` | **The model.** The named `PARAMS` block, the per-metric loader, the estimator (`estimate`), the Monte Carlo (`simulate`) and the three baselines (`baselines`). Imported identically by every script below, so the backtest scores exactly the procedure that ships. | — |
| `numbers_diag_2026-11-03.py` | Series diagnostics A–O: frame, reported intervals, rolling and anchor-aligned weekly totals, interval-censored quasi-Poisson growth fits over thirteen windows, weekly-total regressions, dispersion, trailing rates and death:case ratios, gap and bulk-step census, the three baselines, day-of-week structure, the case→death lag, how unusual the elevated fortnight is, the revision check, and **the one- vs two-week excursion-persistence measurement**. | `numbers_diag_2026-11-03.json` |
| `numbers_priorcheck_2026-11-03.py` | Scores all fourteen prior rounds against what the series has since reported, counting a window only when **both** endpoints are reported dates **for that metric**. | `numbers_priorcheck_2026-11-03.json` |
| `numbers_rhocheck_2026-11-03.py` | **The death-ratio decision.** A direct, model-free measurement of `RHO_SHRINK_LONG` over 87 historical origins, a conditional split on the elevated-regime z-score, the anchor arithmetic by `s`, full-record and recent AR(1), and the death-level window-set column. | `numbers_rhocheck_2026-11-03.json` |
| `numbers_backtest_2026-11-03.py` | Stage-1 rolling-origin backtest at 18 historical pseudo-forecast dates. PARTS A/A2/A3/A4/A5/B/C/D/E. (~25 min) | `numbers_backtest_2026-11-03.json` |
| `numbers_sweep_2026-11-03.py` | Stage-2 focused tuning (S1–S5) on the same origins, each stage conditioning on the one above. (~12 min) | `numbers_sweep_2026-11-03.json` |
| `numbers_confirm_2026-11-03.py` | Re-scores the **final, shipped** parameter block (stages 1 and 2 each ran while the block was still moving): §6.1 headline, §6.2 baselines **including the matched-bias comparison with B1**, the death-level column, the shrinkage column, the growth-set column and report-lag 2/3/4. (~20 min) | `numbers_backtest_confirm_2026-11-03.json` |
| `numbers_forecast_2026-11-03.py` | **The generator.** Writes the shipped CSV and the params JSON. | `forecasts/numbers/2026-11-03_full.csv`, `numbers_params_2026-11-03.json` |
| `numbers_trace_2026-11-03.py` | The traceability dump of §4 and §7: estimator arithmetic term by term, horizon dependence, band widths, tail probabilities, the comparison with the previous round, the named scenarios and the central-path sensitivity table. | `numbers_trace_2026-11-03.json` |
| `numbers_validate_2026-11-03.py` | **Independent self-check.** Imports nothing from the model and uses no third-party package; re-derives the anchor, the horizons and the window lengths from the series and the specification text and tests every condition on the shipped CSV. **1130 checks, 0 failures.** | — |

**No value in the CSV was typed by hand.** Every figure is a quantile of the simulated joint
distribution, written by the generator. Run order:

```
python3.13 reasoning/code/numbers_diag_2026-11-03.py        # §3
python3.13 reasoning/code/numbers_priorcheck_2026-11-03.py  # §6.3
python3.13 reasoning/code/numbers_rhocheck_2026-11-03.py    # §4.2
python3.13 reasoning/code/numbers_backtest_2026-11-03.py    # §4.1, §6.1, §6.2   (~25 min)
python3.13 reasoning/code/numbers_sweep_2026-11-03.py       # §4.3               (~12 min)
python3.13 reasoning/code/numbers_confirm_2026-11-03.py     # §4.1, §6.1, §6.2   (~20 min)
python3.13 reasoning/code/numbers_forecast_2026-11-03.py    # writes the shipped CSV
python3.13 reasoning/code/numbers_trace_2026-11-03.py       # §4.5, §7
python3   reasoning/code/numbers_validate_2026-11-03.py     # 1130 checks, 0 failures
```

This environment's `python3` is 3.11 without numpy; `python3.13` has numpy 2.5.3 (scipy is not
installed and nothing here needs it). The validator deliberately runs on plain `python3`.
Re-running the generator reproduces the shipped CSV **byte-for-byte** (md5 `c0e1d6fc…`, checked).

---

## 2. Frame

- **`anchor_date` = 2026-10-31**, the latest date ≤ the cutoff on which the DRC series reports
  **either** cumulative confirmed metric. Both metrics report on that date, so both anchors are
  taken there: **cases 10 467, deaths 5 103** (cumulative reported CFR 5103/10467 = **0.4875**).
- **The 2026-10-30 blank does not move either anchor.** The task rule is "each metric's latest
  reported cumulative value on or before `anchor_date`". For cases that is 10 467 on 2026-10-31; for
  deaths it is 5 103, also on 2026-10-31, because 2026-10-31 reports deaths even though 2026-10-30
  does not. The blank affects only the *interior* of the death series — the last death interval is a
  **2-day** one (2026-10-29 → 2026-10-31, +77 deaths) rather than two 1-day ones — and §4.0 says how
  that is handled.
- **2026-10-31 is a Saturday**, three days behind the forecast date, exactly as last round. So the
  **`+1` bridging interval is 8 days, not 7**.

| horizon | `horizon_date` | weekday | `days_from_anchor` | interval that `new` covers |
|---|---|---|---|---|
| +1 | 2026-11-08 | Sunday | **8** | **8 days**, 2026-11-01 … 2026-11-08 (the bridging interval) |
| +2 | 2026-11-15 | Sunday | 15 | 7 days, 2026-11-09 … 2026-11-15 |
| +3 | 2026-11-22 | Sunday | 22 | 7 days, 2026-11-16 … 2026-11-22 |
| +4 | 2026-11-29 | Sunday | 29 | 7 days, 2026-11-23 … 2026-11-29 |

Two consequences, both checked rather than assumed:

1. **The `+1` median is mechanically inflated by the 8/7 ratio.** The shipped `+1` case median of
   570 and the `+2` median of 502 are *the same weekly rate*: 570 × 7/8 = 499. Every comparison in
   this document between `+1` and the other horizons, and between `+1` and the previous round, is
   made after that rescaling.
2. **An 8-day window is not day-of-week neutral a priori**, and it contains **two Sundays**
   (2026-11-01 and 2026-11-08). `numbers_diag_2026-11-03.py` block K measures the day-of-week
   relatives over the last 60 one-day reported intervals (Mon ×1.010, Tue ×0.875, Wed ×1.083,
   Thu ×1.006, Fri ×0.967, Sat ×1.021, Sun ×1.039 for cases) and evaluates them over the actual
   `+1` composition: the window factor is **×1.0049 for cases and ×1.0147 for deaths**. **No
   day-of-week correction is applied.** With roughly 8–9 one-day intervals per weekday the weekday
   relatives carry a sampling error of about ±5–6% each, so a ×1.005 / ×1.015 window factor is well
   inside the noise of its own estimate; applying it would add 3–4 deaths at `+1` on evidence that
   cannot distinguish it from 1.000.
   Trailing windows of 7/14/21/28 days ending on the anchor are whole numbers of weeks, so they are
   day-of-week complete regardless of which weekday the anchor falls on — that is the property the
   level estimator needs, and it still holds.

All four frame values were re-derived independently from the series by
`numbers_validate_2026-11-03.py` and matched, including the per-metric anchor rule against the
2026-10-30 blank.

---

## 3. What the series says

### 3.1 Cases: a fifth flat week, at ≈480 per week

Anchor-aligned weekly totals — 7-day blocks counted back from 2026-10-31, so each is day-of-week
complete (diag D; the 2026-10-07/08 gap is filled by linear interpolation of the cumulative, which
never touches the anchor or any window boundary used below):

| week ending | 08-08 | 08-15 | 08-22 | 08-29 | 09-05 | 09-12 | 09-19 | 09-26 | 10-03 | 10-10 | 10-17 | 10-24 | **10-31** |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| cases | 546 | 651 | 569 | 527 | 563 | 596 | 472 | **395** | 477 | 434 | 477 | 509 | **503** |
| deaths | 303 | 365 | 317 | 269 | 264 | 300 | 224 | **202** | 213 | 222 | 225 | **280** | **262** |
| deaths/cases | .555 | .561 | .557 | .510 | .469 | .503 | .475 | .511 | .447 | .512 | .472 | **.550** | **.521** |

The case shape is: a mid-August peak (651), a fall through September to a trough week of 395 (ending
2026-09-26), and then **five weeks that do not trend** — 477, 434, 477, 509, **503**. Those five
average 480.0 and span −9.6% to +6.0% about it. The anchor week is 1.2% *below* the week before it.

Two non-overlapping four-week blocks (diag D):

```
four weeks ending 2026-10-03 : 596 472 395 477   mean 485.00 cases/week   deaths (300 224 202 213) 234.75
four weeks ending 2026-10-31 : 434 477 509 503   mean 480.75 cases/week   deaths (222 225 280 262) 247.25
block ratio 480.75/485.00 = 0.9912 over 4 weeks  ->  0.9912^(1/4) = x0.9978/week
deaths        247.25/234.75 = 1.0532             ->  1.0532^(1/4) = x1.0131/week
```

— i.e. **cases flat to −0.2%/week over the medium run, deaths +1.3%/week**. The sign has separated
between the two metrics, which is the whole story of this round.

Per-day case rates at the anchor over anchor-aligned windows (diag H):
**7 d 71.86, 14 d 72.29, 21 d 70.91, 28 d 68.68, 35 d 68.57, 42 d 66.55, 56 d 68.98 cases/day.**
The 7-day rate is 1.4% above the 21-day rate and 8.0% above the 42-day rate. The 7- and 14-day rates
are within 0.6% of each other, which is why the level estimator is unusually stable this round.

### 3.2 The growth windows still disagree in sign, and still for alignment reasons

Interval-censored quasi-Poisson log-linear fits of the reported case increments evaluated at the
anchor (gap-weighted, so neither the 2026-10-07/08 gap nor the 2026-10-30 death blank bends the
slope; the 2026-07-22 reclassification interval dropped) — diag E:

| window | ×/week | t | | window | ×/week | t |
|---|---|---|---|---|---|---|
| 7 d | **×0.613** | −2.01 | | 28 d | ×1.026 | +0.73 |
| 10 d | ×0.947 | −0.29 | | 35 d | ×1.021 | +0.79 |
| 14 d | ×0.897 | −1.05 | | 42 d | **×1.039** | **+1.93** |
| 17 d | ×0.997 | −0.04 | | 49 d | ×1.023 | +1.47 |
| 21 d | ×0.973 | −0.49 | | 56 d | ×0.993 | −0.54 |
| 24 d | ×1.011 | +0.26 | | 70 d | ×0.986 | −1.63 |
| | | | | 84 d | ×0.976 | **−3.55** |

The 7-day fit of ×0.613/week is **not a signal**: it is the within-week shape of a single week
(96, 81, 52, 81, 77, 63, 53 cases/day) fitted through seven points. It gets **zero weight** (§4.1).
The pattern is the mirror image of last round's, shifted one week: the **14–21-day** windows now read
negative because they open on the 509-case week and close on the 503-case one, the **28–49-day**
windows read **+2.1% to +3.9%/week** because they open on or just after the 2026-09-21…26 trough,
and only the **56–84-day** windows, long enough to contain the mid-August peak, read **−0.7 to
−2.4%/week**, with the only |t| above 2 anywhere in the table at 84 days (−3.55).

Log-linear regressions on the anchor-aligned weekly totals say the same from the other side (diag F):
×1.027/wk over 3 weeks, ×1.052 over 4, ×1.027 over 5, ×1.044 over 6, ×1.025 over 7, ×0.996 over 8,
×0.986 over 10, ×0.977 over 12. The sign flips between 7 and 8 weeks — exactly where the trough
enters.

**So: a long-run decline of roughly −1.5 to −2.5%/week that has been flat for five weeks.** No single
window is the answer; §4.1 averages across seven of them and then shrinks. The blend lands at
**×0.9987/week — within 0.13% of exactly flat.**

### 3.3 Deaths: the step did not revert, so it is a regime, not a spike

This is the fact the round turns on. Last round reported a death step: the weekly death total went
202 → 213 → 222 → 225 → **280**, with the week's death:case ratio at 0.550, z = +2.51 against the
previous eight weeks. The question then was how much of a one-week excursion to carry forward;
`RHO_SHRINK_LONG = 0.50` carried half, giving a shipped `rho` of 0.5222.

**The week that has since printed came in at 262 deaths on 503 cases, a ratio of 0.5209** — within
0.25% of what was shipped. The excursion neither continued upward nor reverted to the old 0.487
level. What exists now is a **two-week elevated fortnight**:

- the anchor week alone is only **z = +0.87** against the previous eight weeks (diag M) — *because
  the 0.550 week is now inside that baseline, which it has lifted*;
- the **fortnight mean ratio of 0.5355 is z = +1.93** against the eight weeks that precede it
  (mean 0.4873, sd 0.0250) — that is the right comparison, and it is the number §4.2 uses;
- the trailing ratios now read **7 d 0.5209, 14 d 0.5356, 21 d 0.5151, 28 d 0.5143, 42 d 0.5023,
  56 d 0.4991**. Note that **the 14-day ratio is higher than the 7-day one**: the elevated fortnight
  straddles the 7-day window's edge.

Deaths do **not** lag cases in this series. Block L regresses the correlation of log rolling 7-day
deaths on log rolling 7-day cases at lags 0–20 days: **0.868 at lag 0**, falling monotonically to
0.399 at lag 7 and negative by lag 14. In a sitrep ledger deaths and cases are posted together,
whatever the underlying clinical course. `DEATH_LAG_DAYS` stays **0**.

**There is a population-level reason to expect part of the elevated ratio to be structural.**
WHO's 2026-10-23 DON gives Nord-Kivu the **highest provincial CFR, 55.9%**, against the national
48.3%; ECDC's 2026-10-30 province table implies Ituri at 3 418/7 318 = **46.7%** and Nord-Kivu at
1 341/2 391 = **56.1%**. ECDC's 2026-10-28 update reports the day's **78 new cases as Ituri 40,
Nord-Kivu 30, Haut-Uélé 6, Tshopo 2** — Nord-Kivu is **38% of incident cases against 23% of
cumulative cases**. A shift of incidence weight from a ~47%-CFR province to a ~56%-CFR one
mechanically raises the national reported death:case ratio. This is used as a **reason not to assume
full mean-reversion**, not as a quantitative input: the provincial figures are cumulative CFRs from
web sources, the in-repo series governs every count, and §4.2's parameter is set by measurement on
the series, not by this argument.

### 3.4 Dispersion

- Daily increments (1-day intervals only, diag G): over 14 days cases mean 72.29, variance 260.37 →
  implied negative-binomial **k = 27.8**; over 21 days k = 30.0; 28 days k = 34.3; 42 days k = 25.4;
  56 days k = 28.5. Consistent, so `K_DAY_CASES` = **30**. Deaths: k is undefined at 14 days (the
  variance is below the mean over that short, blank-shortened stretch), then 141.0 (21 d), 71.6
  (28 d), 35.0 (42 d), 38.4 (56 d); `K_DAY_DEATHS` = **50**, mid-range. Backtest S4 shows moving
  it over 25–90 changes death cov50 by ≤2 points and MAE by 0.002, so the choice is immaterial.
- Weekly case totals scatter about a fitted exponential with log-sd 0.129 over 8 weeks and 0.061
  over 6; deaths 0.152 and 0.060 (diag F). Pure Poisson at a 500-case week would give only 0.045.

### 3.5 Reporting artefacts checked

- **One bulk reclassification in the whole 170-day record** (diag I): 2026-07-22, +369 cases and
  +236 deaths against a trailing median of 63/day (ratio 5.9, within-step death share 236/369 =
  0.640). It stays in the cumulative anchor (the anchor is the *reported* figure) but is excluded
  from every level, growth, ratio and dispersion estimate, in the shipped run and at every backtest
  origin alike. It is carried forward only as an explicit forward hazard (§4.3 item 9). The three
  other flagged steps (2026-05-28, 05-29, 06-04) all belong to the early exponential phase, where a
  ×3–10 jump over a trailing median of 8–23/day is not a dump.
- **Reporting gaps are near zero but no longer exactly zero.** Seven date gaps in the record;
  **zero unreported case-days in the last 14** and two in the last 60, but **one unreported
  death-day in the last 14** (2026-10-30) and three in the last 60. *Sundays* have been reported
  **13 of 13** over the last 90 days for both metrics. Because all four horizon dates are Sundays,
  this is modelled as a small explicit probability (`MISS_PROB` = **0.05**, raised from last round's
  0.04) that a horizon date carries no usable figure — in which case the reported cumulative on that
  date is the previous day's figure and the missed days are picked up by the next window. The raise
  is the direct consequence of the 2026-10-30 blank: the record now demonstrates that a *metric* can
  be missing on a day the row exists, so the relevant hazard is slightly above the whole-row gap rate.
  The mechanism preserves cumulative monotonicity and the `+1 cumulative = anchor + +1 new` identity
  exactly.
- **No right-truncation adjustment.** The series is a cumulative sitrep ledger, not a line list by
  onset date. The anchor row posts **+53 cases** against a trailing 7-day mean of 71.9/day — low, but
  the two days before it posted +81 and +77, and Saturdays run ×1.02 on the day-of-week table, so
  this is ordinary daily wobble rather than a visibly partial count. The death side posts **+77 over
  two days = 38.5/day** against a trailing mean of 37.4/day, i.e. slightly *above* trend. ECDC
  independently publishes the same 10 274 / 4 992 for the 2026-10-28 cut and Wikipedia the same
  10 467 / 5 103 for 2026-10-31.
- **The feed is retrospectively revised, but has not been revised since the last round**
  (`outdated_INSP_reports.csv` unchanged; the `git diff` and the four-date overlap test in §1.1).
  ECDC's standing "under continuous review and harmonisation" caveat is a reason not to narrow the
  bands.

---

## 4. Method, and every judgment call in it

A Monte Carlo over the four reported increments, **200 000 paths, seed 20261103**
(`numbers_model_2026-11-03.py` + `numbers_forecast_2026-11-03.py`). Every parameter is a named entry
in the `PARAMS` block with the evidence it rests on beside it, and is echoed to
`reasoning/code/numbers_params_2026-11-03.json`.

### 4.0 The structural change: per-metric series handling

The previous round's loader required **both** metrics on a row and discarded any row missing either.
Applied to this round's data it would have thrown away 2026-10-30 entirely, converting a known 1-day
case increment (+63) into an interpolated 2-day one and **losing a real case observation**.

The loader now keeps each metric on its own observed dates and interpolates each independently:

- the **case** series has 161 points through 2026-10-31 and keeps 2026-10-30;
- the **death** series has 160 points and treats 2026-10-29 → 2026-10-31 as a single 2-day interval,
  which the interval-censored quasi-Poisson fit and the dispersion estimator already handle
  correctly (the former weights by `n_days`, the latter uses 1-day intervals only);
- window totals are unaffected either way, because every window boundary used (anchor − 7, 14, 21,
  28, 42 days = 2026-10-24, -10-17, -10-10, -10-03, 2026-09-19) is a reported date for both metrics;
- the anchor follows the task rule per metric, as §2 sets out.

This is a correctness fix, not a tuning choice, and it is applied identically at every backtest
origin.

### 4.1 Central level and growth — the arithmetic

**Growth.** `r_fit` is a weighted mean of the quasi-Poisson fits of §3.2 across seven windows. The
window *set* is the judgment call. The 7- and 10-day windows are excluded entirely (one week of
within-week shape); weight is held down on the trough-sensitive 14/21/28-day windows and spread onto
35–56 days (`numbers_trace_2026-11-03.py` §1):

```
r_fit = 0.12(-0.015458) + 0.12(-0.003920) + 0.12(+0.003627)              [14, 21, 28 d]
      + 0.16(+0.002906) + 0.16(+0.005521) + 0.16(+0.003237) + 0.16(-0.000996)  [35, 42, 49, 56 d]
      = -0.0018549 - 0.0004704 + 0.0004352
        + 0.0004650 + 0.0008834 + 0.0005180 - 0.0001593
      = -0.0001830 /day            (weekly x0.99872)
```

That blend is then **shrunk toward the naive persistence baseline** (r = 0):

```
r0 = (1 - GROWTH_PERSISTENCE_WEIGHT) x r_fit = 0.45 x (-0.0001830)
   = -0.0000823 /day              (weekly x0.99942)
```

`GROWTH_PERSISTENCE_WEIGHT = 0.55` was **chosen by backtest**, not asserted — 18 rolling origins,
62 scored case points and 62 death points spanning the July growth phase, the August plateau, the
September fall and the October plateau (`numbers_backtest_2026-11-03.py` PART A):

| persistence weight | case bias (all) | case bias (+3/+4) | case MAE (log) | death bias (all) | death MAE |
|---|---|---|---|---|---|
| 0.00 — pure fitted trend | −0.0915 | −0.1320 | 0.2871 | −0.0444 | 0.3522 |
| 0.30 | −0.0386 | −0.0601 | 0.2664 | +0.0093 | 0.3375 |
| 0.45 | −0.0122 | −0.0245 | 0.2587 | +0.0359 | 0.3315 |
| 0.50 | −0.0034 | −0.0128 | 0.2566 | +0.0448 | 0.3294 |
| **0.55 — shipped** | **+0.0054** | **−0.0004** | 0.2539 | +0.0537 | 0.3282 |
| 0.60 | +0.0146 | +0.0118 | 0.2519 | +0.0627 | 0.3271 |
| 0.70 | +0.0321 | +0.0354 | 0.2482 | +0.0803 | 0.3243 |
| 1.00 — pure persistence | +0.0845 | +0.1062 | 0.2383 | +0.1318 | 0.3188 |

(bias = mean log(observed / central); negative means the central over-predicted.) **0.55 is the
+3/+4 case-bias zero-crossing to three decimals** (−0.0004), and the all-horizon crossing sits
between 0.50 and 0.55. Case MAE is flat across the whole range (0.238–0.287, and 0.252–0.259 from
0.45 to 0.70), so nothing material is lost by sitting at the bias-neutral point. It is unchanged
from last round. An unshrunk trend over-predicts because it over-extrapolates every swing; pure
persistence under-predicts; this is also the direction the published rolling-origin evaluation of
this outbreak points.

**Window-set sensitivity, reported openly** (`numbers_confirm_2026-11-03.py` C5, all re-scored at
the shipped settings). Six weight sets give fitted blends from ×0.877 to ×1.020 per week and
**+4 cumulative case medians of 12 262 … 12 632, a spread of 3.0%**:

| growth window set | r_fit | ×/week | +1 … +4 new cases (median) | +4 cum | case bias | case MAE |
|---|---|---|---|---|---|---|
| **shipped {14,21,28 @.12; 35,42,49,56 @.16}** | −0.00018 | ×0.9987 | **569 501 502 501** | **12 574** | **+0.0056** | 0.2540 |
| short-weighted {7,10,14,21,28} | −0.01868 | ×0.8774 | 517 432 415 400 | 12 262 | −0.0134 | **0.3051** |
| long-weighted {28,35,42,49,56} | +0.00286 | ×1.0202 | 578 514 517 520 | 12 632 | +0.0059 | 0.2542 |
| equal {14,21,28,42,56} | −0.00225 | ×0.9844 | 563 493 491 489 | 12 536 | +0.0059 | 0.2560 |
| medium only {21,35,49} | +0.00074 | ×1.0052 | 572 506 506 506 | 12 591 | +0.0114 | 0.2562 |
| with 70 d added | −0.00053 | ×0.9963 | 569 500 498 499 | 12 566 | **−0.0003** | **0.2525** |

The shipped set sits in the middle of the +4 spread and within 0.002 of the best MAE in the table.
The short-weighted set is again the clear outlier — MAE 0.305 against 0.252–0.256 for everything
else — precisely because it is the only one that lets the uninformative 7-day fit speak, and it is
the one set that would have moved the forecast materially (−14% at +4). **Excluding it, the whole
column spans 12 536 … 12 632 on the +4 cumulative, a range of 0.8%.** The "with 70 d" set scores
marginally better on both bias and MAE and would have moved the +4 cumulative by −0.06%; it was not
adopted because the difference is far inside sampling noise and switching the window set on a
0.0015 MAE gain over 62 autocorrelated points is over-fitting. **The level dominates the four-week
horizon; the growth disagreement moves the +4 cumulative by about ±0.4%.**

**Damping.** `DAMP = 0.85`/week: the drawn rate is multiplied by 0.85 each week
(`r_eff(t) = r · 0.85^((t−1)/7)`), applied symmetrically so a drawn *rebound* damps as well as a
drawn *decline*. Deceleration is applied to the **rate**, never imposed on the **level** — the
published evaluation excluded the Gompertz curve for the worst calibration of all candidates at
every horizon.

**Level.** Each anchor-aligned window's mean daily rate is re-centred from its own midpoint
(W/2 days before the anchor) to the anchor at `r0`, then averaged (trace §1):

| window | raw rate (cases/day) | ×exp(r0·W/2) → re-centred | weight | contribution |
|---|---|---|---|---|
| 7 d | 71.85714 | ×0.999712 → 71.83644 | 0.35 | 25.14275 |
| 14 d | 72.28571 | ×0.999424 → 72.24407 | 0.30 | 21.67322 |
| 21 d | 70.90476 | ×0.999136 → 70.84349 | 0.20 | 14.16870 |
| 28 d | 68.67857 | ×0.998848 → 68.59945 | 0.15 | 10.28992 |

```
L0 = 71.27459 cases/day      (= 498.92 cases per 7-day week, 570.20 per the 8-day +1 window)
```

i.e. **0.8% below the trailing 7-day rate** and 3.8% above the trailing 28-day rate. The
re-centring factors are all within 0.09% of 1 because `r0` is essentially zero this round, so the
level is, in effect, a plain weighted average of four trailing means that agree with each other to
within 5%. That is why `LEVEL_LOGSD` and the level-window choice matter so little here: the
sensitivity table (`numbers_trace_2026-11-03.py` §7) shows a pure 7-day level gives L0 = 71.84 and a
+4 cumulative of 12 592, a flat equal-weight level gives 70.88 and 12 564, against the shipped 71.27
and 12 576 — **a total spread of 0.2%**, against last round's 1.0%. The published evaluation's
finding that a 7-day mean is the best point predictor and the robustness argument for a blend simply
do not conflict this week, because the two estimators agree.

### 4.2 The death ratio — the decision this round turns on

The death central path is `rho × L0`. `rho` is built from two numbers measured on the series and one
named judgment parameter (trace §1):

```
D0_raw    = 0.55 x (262/7) + 0.45 x (542/14) = 0.55 x 37.42857 + 0.45 x 38.71429 = 38.00714 deaths/day
L0_raw    = 0.55 x (503/7) + 0.45 x (1012/14) = 0.55 x 71.85714 + 0.45 x 72.28571 = 72.05000 cases/day
rho_short = D0_raw / L0_raw                                  = 0.527511
rho_long  = trailing 42-day deaths/cases = 1404/2795          = 0.502326
rho       = (1 - RHO_SHRINK_LONG) * rho_short + RHO_SHRINK_LONG * rho_long
          = 0.70 x 0.527511 + 0.30 x 0.502326                = 0.519955
rho       = rho_raw * RHO_ADJ (1.000)                        = 0.519955
central death level = rho * L0 = 0.519955 * 71.27459 = 37.05970 deaths/day = 259.42 per 7 days
```

**Two sub-decisions, both measured.**

**(a) The death LEVEL window set: `{7: 0.55, 14: 0.45}`, changed from last round's `{7: 1.0}`.**
Last round used the 7-day window alone because the ratio had spiked in the *final* week, so the
7-day window was genuinely the recency-weighted read. That is no longer true: the trailing 14-day
ratio (0.5356) is now **above** the 7-day (0.5209), because the elevated fortnight straddles the
7-day window's edge. A 7-day-only level is therefore no longer "the most recent reading"; it is an
arbitrary choice that discards the 0.550 week entirely.

`numbers_rhocheck_2026-11-03.py` PART E measures this directly — over 87 historical origins, how
well each window set's `rho_short` (blended at its own optimal `s`) predicts the *next* week's
realised ratio:

| death-level set | best `s` | ratio MAE at best | ratio MAE at s = 0.35 | live `rho_short` |
|---|---|---|---|---|
| `{7: 1.0}` (last round's) | 0.85 | **0.0608** | **0.0653** | 0.5209 |
| **shipped `{7:.55, 14:.45}`** | 0.60 | 0.0596 | 0.0606 | 0.5275 |
| `{14: 1.0}` | 0.50 | 0.0586 | 0.0589 | 0.5356 |
| `{7:.4, 14:.35, 21:.25}` | 0.50 | 0.0589 | 0.0591 | 0.5246 |
| the case-level set | 0.40 | **0.0585** | **0.0585** | 0.5232 |

**`{7: 1.0}` is the worst of the six on the question actually being asked.** The whole-model
backtest disagrees mildly — `numbers_confirm_2026-11-03.py` C3 gives death MAE 0.3168 for `{7: 1.0}`
against **0.3239** for the shipped blend, with cov50 0.48 against 0.50. **That 0.007 of log MAE over
62 overlapping points is well inside sampling noise, and the two measurements point opposite ways;
the blend is taken because the direct measurement isolates the ratio question while the whole-model
backtest confounds it with case-level error.** The disclosure is that it is worth **0.9% on `rho`**
(0.5200 against 0.5153) and about **0.2% on the +4 cumulative deaths** (6 189 against 6 180).

**(b) `RHO_SHRINK_LONG = 0.30`, lowered from last round's 0.50.** Because the death level uses the
7/14 blend, `1 − RHO_SHRINK_LONG` is literally the fraction of the elevated fortnight's ratio
reading that is carried into the forecast: **the shipped forecast carries 70% of it.**

The decisive new measurement is that **a one-week spike and a two-week regime behave differently**
(`numbers_diag_2026-11-03.py` block O, which measures, over every week-end in the record with an
8-week baseline, the fraction of a log-ratio deviation that the following week keeps):

| what is measured | threshold | n | mean kept | median kept | implied `RHO_SHRINK_LONG` |
|---|---|---|---|---|---|
| **one week's** deviation → next week | \|z\| ≥ 1.0 | 33 | 0.387 | 0.483 | 0.52 – 0.61 |
| | \|z\| ≥ 1.5 | 18 | 0.255 | 0.438 | 0.56 – 0.75 |
| **a two-week fortnight's** deviation → next week | \|z\| ≥ 1.0 | **29** | **0.733** | **0.744** | **0.26 – 0.27** |
| | \|z\| ≥ 1.5 | 4 | 0.904 | 0.899 | 0.10 |

**The live situation is a fortnight at z = +1.93**, so the n = 29 row is the relevant one, and it
says keep ≈ 0.73–0.74 — i.e. `RHO_SHRINK_LONG` ≈ 0.26–0.27. That is almost exactly where the shipped
0.30 sits, and it is the single best-powered estimate available. (The \|z\| ≥ 1.5 fortnight row has
n = 4 and is quoted only for completeness.)

Three further readings, which genuinely conflict:

| evidence | answer | implied `RHO_SHRINK_LONG` |
|---|---|---|
| **Direct ratio-MAE optimum** over 87 origins (`numbers_rhocheck_2026-11-03.py` A): predicting the **next 1 week**'s ratio | MAE 0.0651 at s = 0, 0.0596 at s = 0.6, 0.0614 at s = 1 — a shallow minimum | **0.60** |
| the same, predicting the **next 4 weeks**' ratio | MAE 0.0508 at s = 0, **0.0495 at s = 0.2**, 0.0597 at s = 1 | **0.20** |
| **Full-record AR(1)** on log weekly d/c, seven interleaved non-overlapping phases (`rhocheck` D) | φ = **0.620** (the last-13-week version gives φ = 0.219, n small) | **0.38** |
| **Unconditional rolling-origin backtest** (`numbers_confirm_2026-11-03.py` C4) | monotone in favour of no shrinkage: death bias +0.038 / MAE 0.305 at s = 0, +0.054 / 0.324 at s = 0.30, +0.097 / 0.373 at s = 1 | **0.00** |
| **Conditional backtest** (`rhocheck` B), origins whose `rho_short` is z ≥ 1.0 | **n = 2 — unusable**, reported so the reader knows it was looked for and found empty | — |

The fortnight measurement (0.26), the AR(1) (0.38) and the 4-week direct optimum (0.20) cluster at
**0.20 – 0.38**; the 1-week direct optimum (0.60) and the unconditional backtest (0.00) bracket it
from both sides. **`RHO_SHRINK_LONG = 0.30` is taken inside that cluster**, slightly below its
midpoint in deference to the backtest's consistently **positive** death bias — lower `s` reduces it.
The price, stated rather than hidden, is **+0.016 of death bias (+0.038 → +0.054) and +0.019 of
death MAE (0.305 → 0.324)** against the unconditionally-optimal setting, over the 62 backtest points.

What that buys, at this anchor (`numbers_confirm_2026-11-03.py` C4):

| `RHO_SHRINK_LONG` | fraction of the fortnight kept | rho | central deaths/week | +4 cumulative deaths |
|---|---|---|---|---|
| 0.00 (carry it all) | 1.00 | 0.5275 | 263.2 | 6 207 |
| 0.15 | 0.85 | 0.5237 | 261.3 | 6 199 |
| **0.30 — shipped** | **0.70** | **0.5200** | **259.4** | **6 192** |
| 0.45 | 0.55 | 0.5162 | 257.5 | 6 184 |
| 0.60 | 0.40 | 0.5124 | 255.6 | 6 176 |
| 1.00 (discard it) | 0.00 | 0.5023 | 250.6 | 6 155 |

**The whole live range is 5.0% of the weekly death figure and 0.8% of the +4 cumulative death
figure** (6 155 … 6 207, against a shipped median of 6 192), roughly a twenty-fifth of that row's
90% band (5 735 … 7 035). **Last round the same range was
11%; it has halved, because `rho_short` has itself come down from 0.550 to 0.528.** The decision
matters much less to the shipped numbers than the length of the argument suggests, and that is worth
saying plainly: the `new`-deaths rows move by ±2.5% across the whole range, the `cumulative`-death
rows by ±0.4%.

**`RHO_ADJ = 1.000` — no correction, and the sweep is the reason.** Stage-2 S1 shows that raising
`RHO_ADJ` does remove the residual death bias (+0.054 → +0.009 at 1.045) but **degrades cov50 from
0.45 to 0.39** at the same time. If the residual bias were a pure median-vs-mean artefact a level
shift would fix it without hurting coverage; it does not, so it is not, and the shift would simply
move the median away from the bulk of the outcomes. The residual +0.054 is left in and disclosed.
`RHO_LONG_WINDOW = 42` days: 28/35/42/49/56 all give `rho_long` between 0.499 and 0.514 at this
anchor and death MAE within ~0.01 of each other, so the choice is immaterial.

### 4.3 The stochastic structure

Per path (all drawn once per path unless stated):

1. **Level** multiplier `lognormal(0, LEVEL_LOGSD = 0.075)` — the four re-centred estimators span
   68.6–72.2/day, i.e. −3.8% to +1.4% about L0, and the sampling error of a 7-day mean at ~500
   cases/week is ±4.5% under pure Poisson and ±8.2% at the measured over-dispersion
   (`K_DAY_CASES` = 30). Backtest PART D confirms that moving it over 0.050–0.100 changes coverage
   by ≤2 points, so it keeps its measured value.
2. **Growth** `r ~ r0 + GROWTH_SD · t₅`, **`GROWTH_SD = 0.025`/day**, Student-t(5) tails rescaled to
   unit variance. The window estimates of §3.2 span 0.0085/day in sign-crossing disagreement
   excluding the 7- and 10-day fits; 0.025 puts a 90% interval of about ×0.76 … ×1.32 on the weekly
   factor. **This is the parameter that governs how fast the bands open with horizon.** Backtest
   PART C: at `WIN_SHOCK_SD` = 0.140, raising it 0.020 → 0.025 lifts case `cov50` from 0.52 to 0.58
   and death `cov50` from 0.39 to 0.45; 0.030 would push case `cov50` to 0.61 and `cov90` to 0.94,
   over-wide. 0.025 is taken.
3. **Random walk** on log-intensity, `RW_SD = 0.0145`/day — correlated drift that a single growth
   rate cannot represent. It is the structural counterpart of the staggered provincial epidemics
   (Ituri past peak but still ~71% of cumulative cases, Nord-Kivu past its mid-September peak but
   rising as a share of incidence, Haut-Uélé sustained, Tshopo re-igniting, eight provinces and 67
   health zones affected, 50 of 66 reporting a case in the prior 21 days).
4. **Regime shift**, one `lognormal(0, REGIME_SHIFT_SD = 0.050)` per path shared by all four windows
   and both metrics — a persistent step in reporting or ascertainment. Health-worker strikes over
   unpaid wages, the funding gaps WHO flags and the access/insecurity constraints are what this
   represents.
5. **Window reporting shock**, one `lognormal(0, WIN_SHOCK_SD = 0.140)` per window, **shared by
   cases and deaths** (they come out of the same sitrep), drawn independently across windows. Kept
   at 0.140 because this round's `+1` is again a ragged 8-day bridge. The weekly scatter about the
   fitted exponential of §3.4 supports ≈0.130 for ordinary wobble.
6. **Missed horizon report**, `MISS_PROB = 0.05` per horizon date, 25% of misses lasting two days
   rather than one (§3.5; raised from 0.04 because of the 2026-10-30 metric-level blank). Missed days
   are picked up by the following window, so the mechanism re-allocates counts between windows rather
   than destroying them, and the cumulative identities hold on every path.
7. **Counting noise**: window total ~ NegBin(mean, k = `K_DAY_CASES`(30) × n_days) for cases, and
   `K_DAY_DEATHS`(50) × n_days for deaths given the realised case count — the measured daily
   dispersions of §3.4 aggregated over the window.
8. **Deaths**: `mean_d = rho_path × (case intensity, DEATH_LAG_DAYS = 0) × window shock × regime ×
   dev^0.85`, where `dev` is the realised case count divided by its own mean.
   `DEATH_CASE_NOISE_SHARE = 0.85` is what makes deaths **track the realised noisy case count**
   rather than carry independent noise. `rho` drifts at `RHO_BETA = −0.002`/week relative with a
   fat-tailed slope, **`RHO_SLOPE_SD = 0.036` (raised from 0.012 — the one real width change this
   round)**, plus **`RHO_EPS_SD = 0.070` per-window noise with Student-t(4) tails
   (`RHO_EPS_DF = 4.0`)**, clipped to [0.25, 0.80]. See §4.4.
9. **Bulk reclassification hazard** `0.0040`/day (one event in 170 days, discounted because 101
   dump-free days have followed and the suspected-case pipeline has shrunk to 494 per the Wikipedia
   summary), median size 250 extra cases, log-sd 0.55, with 60% of them deaths — the 2026-07-22
   step's own within-step ratio was 236/369 = 0.640.

### 4.4 The one real width change: `RHO_SLOPE_SD` 0.012 → 0.036

Stage 1 left the death bands too narrow at the long horizons while the case bands were, if anything,
slightly wide — so no shared knob could fix both. `RHO_SLOPE_SD` is the **death-specific compounding
width**: the sd of the weekly relative drift of the death:case ratio. Sweep S2 isolates it:

| `RHO_SLOPE_SD` | death cov50 (all) | death cov50 by +1/+2/+3/+4 | death MAE |
|---|---|---|---|
| **0.012 (last round's)** | 0.45 | 0.41 / 0.56 / **0.53** / **0.29** | 0.3282 |
| 0.020 | 0.47 | 0.41 / 0.56 / 0.60 / 0.29 | 0.3276 |
| 0.028 | 0.48 | 0.41 / 0.56 / 0.67 / 0.29 | 0.3281 |
| **0.036 — shipped** | **0.50** | 0.41 / 0.56 / **0.67** / **0.36** | **0.3274** |
| 0.045 | 0.50 | 0.41 / 0.56 / 0.67 / 0.36 | 0.3269 |

It lifts death `cov50` from 0.45 to 0.50 — exactly on target — repairs +3 (0.53 → 0.67) and improves
+4 (0.29 → 0.36) **at no MAE cost and without touching the case bands at all**. It is also
well-supported rather than merely tuned: 3.6%/week of relative ratio drift is far *inside* what the
series shows, where the weekly d/c has gone .447 → .550 → .521 in three weeks. `RHO_EPS_SD` was
raised only modestly, 0.060 → 0.070, because S3 showed 0.090 would push death `cov90` to 0.94 —
over-wide.

The remaining weakness is honestly stated: **death `cov50` at +4 is 0.36 against a target of 0.50**
(13 points, standard error ≈ 0.14, so not significant on its own, but it is the same corner that was
weak last round). Widening further would have pushed the middle and the 90% bands past target.

### 4.5 Dependence between horizons

The four intervals are **not independent**. Each path draws one level multiplier, one regime shift,
one growth rate and one continuous random walk, and the growth rate persists (damped) across all
four weeks, so a path that runs high at +1 tends to run high at +2…+4. Measured on the shipped
simulation (`numbers_trace_2026-11-03.py` §2), the Spearman rank correlation of `new` cases between
horizons is

```
        +1      +2      +3      +4
 +1   1.000   0.418   0.460   0.461
 +2   0.418   1.000   0.676   0.711
 +3   0.460   0.676   1.000   0.785
 +4   0.461   0.711   0.785   1.000
```

+1 is the least correlated with the rest because the independent window shock (0.140) dominates over
eight days while the persistent growth rate has barely had time to act; by +3/+4 the compounding
growth term dominates and the correlation rises to 0.79. Within a window, cases and deaths are
correlated (Spearman) **0.81 → 0.91** across +1 → +4, because they share the window shock and deaths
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
Bundibugyo virus disease**, and no public statement to the contrary appeared before this cutoff.
What exists in DRC is an occupational vaccination programme for health and frontline workers — the
Ervebo trial that opened 2026-07-31, with **2 007** workers vaccinated as of 2026-09-06 per the
Wikipedia summary. A targeted occupational programme of that size cannot bend a national reported
curve running at ~500 confirmed cases/week within four weeks. **No pharmaceutical step-change is
modelled, and none is assumed to be missing.** Even if the programme scaled inside the window, the
effect would fall mostly outside it, because reported confirmed counts lag any transmission change.

*Non-pharmaceutical.* Case finding, isolation, contact tracing and safe burial are already running,
and their net effect is **already visible in the fitted long-run decline** — the ×0.976–0.993/week of
§3.2 over 56–84 days *is* the observed net response effect, and the five-week plateau is what it
currently amounts to. Adding a further effect on top would double-count the same signal. Contact
follow-up has improved on the figures WHO published for 2026-10-20 (79.7%) to ECDC's 87.2% at
2026-10-29, which is the kind of change that would show up as a gradual bend rather than a step, and
is inside the damped-growth envelope already. Several population-level items point the other way and
are carried as spread, not as a median: the outbreak now spans **eight provinces and 67 health
zones**, with one newly affected zone in the latest update; **50 of 66 affected health zones reported
a case in the prior 21 days**; **health-worker strikes over unpaid wages**, **critical funding gaps**,
and M23/ADF/CODECO fighting, displacement and attacks on burial teams limit access. **No turning
point is imposed in either direction;** the series shows a step down in late September followed by
five flat weeks, not a break.

---

## 6. Calibration, the baselines, and the prior rounds scored

### 6.1 Rolling-origin backtest (`numbers_confirm_2026-11-03.py` C1, at the shipped parameters)

The **identical** estimator and simulator are replayed at **18** historical pseudo forecast dates
(every Tuesday 2026-06-30 → 2026-10-27). At each origin the series is truncated at
**origin − `REPORT_LAG` = 3 days**, because at real forecast time the feed lags the forecast date.
With Tuesday origins that lag reproduces **exactly this round's frame** — the script prints the
anchor weekday and bridge length at every origin and **all 18 are Saturday / 8 days**. Each origin
re-derives its own anchor and horizons by the shipped rules and is scored against whatever the
series has since reported, counting a window only when both endpoints are reported dates for that
metric — **62 case points and 62 death points**, at 30 000 paths per origin.

| | n | bias (mean log obs/median) | MAE (log) | cov50 | cov90 |
|---|---|---|---|---|---|
| cases, all | 62 | **+0.0056** | 0.2540 | **0.58** | **0.92** |
| deaths, all | 62 | **+0.0543** | 0.3239 | **0.50** | **0.92** |
| cases +1 / +2 / +3 / +4 | 17/16/15/14 | +0.008 / +0.014 / +0.009 / −0.011 | — | 0.47/0.69/0.60/0.57 | 0.88/0.94/0.93/0.93 |
| deaths +1 / +2 / +3 / +4 | 17/16/15/14 | +0.056 / +0.066 / +0.057 / +0.036 | — | 0.41/0.56/0.67/**0.36** | 0.88/0.94/0.93/0.93 |

PIT deciles: cases `[2,10,10,5,5,7,5,10,4,4]`, deaths `[1,5,15,7,5,4,6,6,6,7]`. The case histogram is
acceptably flat. The death histogram has a **decile-3 bulge (15)** and a thin decile 1 — "a mild
systematic over-prediction in the lower-middle of the distribution" — which is the same residual the
+0.054 bias reports from the other side. **The death side remains the weaker half of this forecast**,
and §4.2(b) explains why `RHO_ADJ` was not used to paper over it. The `RHO_SLOPE_SD` change did lift
death `cov50` from 0.45 to 0.50 and `cov90` from 0.90 to 0.92 and removed last round's decile-10
bulge entirely.

**Report-lag sensitivity** (`numbers_confirm_2026-11-03.py` C6, shipped parameters):

| frame | anchor weekday | `+1` bridge | cases bias / MAE / cov50 / cov90 | deaths bias / MAE / cov50 / cov90 |
|---|---|---|---|---|
| `REPORT_LAG` = 2 | Sat & Sun | 7–8 d | +0.017 / 0.234 / 0.63 / 0.94 | +0.066 / 0.311 / 0.55 / 0.94 |
| **`REPORT_LAG` = 3 (this round's frame)** | Sat | 8 d | **+0.006 / 0.254 / 0.58 / 0.92** | **+0.054 / 0.324 / 0.50 / 0.92** |
| `REPORT_LAG` = 4 | Fri & Thu | 9–10 d | +0.016 / 0.258 / 0.58 / 0.94 | +0.072 / 0.337 / 0.52 / 0.92 |

The 90% bands hold up across all three frames and the central bias stays within ±0.02 for cases and
+0.05 to +0.07 for deaths, so the calibration is not an artefact of the particular lag.

### 6.2 The baselines this forecast has to beat (`numbers_confirm_2026-11-03.py` C2)

Three series-only baselines were built and replayed over the **same 18 origins and the same 62
points** as the model, with the `+1` window scaled to the bridging-interval length in every case:

| baseline | case bias | case MAE | death bias | death MAE |
|---|---|---|---|---|
| **B1** last 7-day total held flat | +0.0769 | **0.2423** | +0.0924 | **0.2963** |
| **B2** growth of the last two weekly totals continued | −0.0384 | 0.5325 | −0.0891 | 0.5998 |
| **B3** 8-week log-linear weekly trend continued | −0.1763 | 0.3079 | −0.4532 | 0.5635 |
| **MODEL (shipped)** | **+0.0056** | 0.2540 | **+0.0543** | 0.3239 |

Read honestly:

- **B2 is hopeless** (MAE 0.53–0.60): a two-week ratio is almost pure noise in this series and
  extrapolating it four weeks is destructive. Beaten by a factor of two on both metrics.
- **B3 is badly biased** (−0.18 cases, −0.45 deaths): the 8-week trend keeps projecting a decline
  that has not materialised for five weeks. Beaten on both bias and MAE for both metrics.
- **B1 is the hard one**, as the published rolling-origin evaluation of this outbreak also found.
  The model **loses to B1 on MAE** (0.254 vs 0.242 for cases, 0.324 vs 0.296 for deaths) while
  carrying **one-fourteenth of its case bias** (+0.006 vs +0.077) and **59% of its death bias**
  (+0.054 vs +0.092).

**The matched-bias comparison, which is the fair one and is new this round.** An MAE gap read across
a bias gap is not informative, so the model was re-run in the configuration whose bias is closest to
B1's — pure growth persistence and no ratio shrinkage, `GROWTH_PERSISTENCE_WEIGHT = 1.0`,
`RHO_SHRINK_LONG = 0.0` — and scored over the same points:

| | bias | MAE |
|---|---|---|
| **cases** — model at matched bias | +0.0842 | **0.2381** |
| **cases** — B1 | +0.0769 | 0.2423 |
| **deaths** — model at matched bias | +0.1168 | **0.2960** |
| **deaths** — B1 | +0.0924 | 0.2963 |

**At comparable bias the model beats B1 on case MAE (0.2381 vs 0.2423) and ties it on death MAE
(0.2960 vs 0.2963).** So the shipped configuration's MAE deficit is not a deficiency of the model
relative to the baseline — it is **the price paid, deliberately, for removing 0.071 of case bias and
0.038 of death bias.** That trade is the right one here for three reasons: a bias of +0.077 is a
systematic 8% shift of the *whole* predictive distribution, which costs interval coverage as well as
point accuracy; because `cumulative` compounds four increments, a +8% per-window bias becomes a ≈8%
error in every `cumulative` row, where a symmetric MAE difference of 0.012 in log units largely
cancels; and B1 produces **no intervals at all**, so it cannot answer the question this task asks.
No attempt was made to blend the two, because tuning a blend on 62 overlapping points would be
over-fitting.

At this anchor the baselines sit at (diag J): **B1** 575 / 503 / 503 / 503 new cases and
299 / 262 / 262 / 262 deaths (+4 cumulative 12 551 and 6 188); **B2** 567 / 490 / 485 / 479 cases and
278 / 227 / 213 / 199 deaths (12 488 and 6 019); **B3** 538 / 469 / 467 / 465 cases and
281 / 248 / 249 / 251 deaths (12 407 and 6 132). The shipped medians (570 / 502 / 502 / 501 and
294 / 257 / 256 / 255) sit **just below B1 and above B3 on both metrics**. §7.2 gives the percentile
of each.

### 6.3 The prior rounds of this task (`numbers_priorcheck_2026-11-03.py`)

Across all fourteen previous rounds, **92 windows have now closed completely** (46 per metric). A
window is counted only when **both** its endpoints are reported dates for that metric — no
interpolation is used in scoring.

| | n | mean log(obs/median) | median ratio | MAE (log) | cov50 | cov90 |
|---|---|---|---|---|---|---|
| cases | 46 | +0.019 | 1.02 | 0.225 | 0.52 | 0.93 |
| deaths | 46 | +0.039 | 1.01 | 0.227 | 0.50 | 0.93 |
| cases, last 5 rounds | 14 | **+0.174** | — | 0.220 | 0.64 | 0.93 |
| deaths, last 5 rounds | 14 | **+0.206** | — | 0.243 | 0.43 | 0.93 |
| cases +1 / +2 / +3 / +4 | 13/12/11/10 | +0.008 / +0.014 / +0.027 / +0.030 | — | — | 0.46/0.50/0.55/0.60 |
| deaths +1 / +2 / +3 / +4 | 13/12/11/10 | +0.036 / +0.037 / +0.046 / +0.036 | — | — | 0.38/0.42/0.55/0.70 |

Over the whole record the medians have been **essentially unbiased** (+0.02 cases, +0.04 deaths) and
the 90% bands slightly wide (0.93). **The last five rounds have run systematically low** (+0.17
cases, +0.21 deaths), but that aggregate is dominated by one round: 2026-09-29, which forecast a
continuing steep decline that stalled and whose +3/+4 windows came in at ratios of 1.79–2.32.

**What has closed since the previous round was issued** — all of it is the single week
2026-10-18 → 2026-10-25 (508 cases, 285 deaths), scored once per round that forecast it:

| round | hz | metric | observed | prior median | ratio | ≈ pctile | in 50% | in 90% |
|---|---|---|---|---|---|---|---|---|
| 2026-09-29 | +4 | cases | 508 | 249 | **2.040** | 95 | no | **no** |
| 2026-09-29 | +4 | deaths | 285 | 123 | **2.317** | 95 | no | **no** |
| 2026-10-06 | +3 | cases | 508 | 419 | 1.212 | 71 | yes | yes |
| 2026-10-06 | +3 | deaths | 285 | 199 | 1.432 | 83 | no | yes |
| 2026-10-13 | +2 | cases | 508 | 457 | 1.112 | 64 | yes | yes |
| 2026-10-13 | +2 | deaths | 285 | 219 | 1.301 | 81 | no | yes |
| 2026-10-20 | +1 | cases | 508 | 480 | 1.058 | 61 | yes | yes |
| 2026-10-20 | +1 | deaths | 285 | 226 | 1.261 | 84 | no | yes |

**And the previous round's `+1` window, which has not quite closed.** Its horizon date 2026-11-01 is
one day beyond the series' last reported date (2026-10-31), so it cannot be scored exactly. Seven of
its eight days have elapsed; pro-rating the elapsed part to the full window gives:

| 2026-10-27 round, `+1` 2026-10-24 → 2026-11-01 | elapsed | observed in 7 d | pro-rated to 8 d | prior median | ratio |
|---|---|---|---|---|---|
| cases | 7/8 d | 503 | 574.9 | 565 | **1.017** |
| deaths | 7/8 d | 262 | 299.4 | 293 | **1.022** |

(The three other rounds with a window ending 2026-11-01 pro-rate to: 2026-10-20 `+2` 0.977 cases /
1.105 deaths; 2026-10-13 `+3` 1.039 / 1.156; 2026-10-06 `+4` 1.141 / 1.279.)

**What the comparison says, and what changed because of it.**

1. **The death-side rebuild of the previous round worked, and was left alone.** The 2026-10-20 round
   under-predicted that week's deaths by 26% (ratio 1.261, 84th percentile) — the last round built
   on the old death estimator. The 2026-10-27 round rebuilt it (7-day death level, explicit
   `RHO_SHRINK_LONG = 0.50`, `DEATH_LAG_DAYS` 0, fat-tailed ratio noise) and its `+1` death median
   pro-rates to **1.022** — essentially exact, and its shipped `rho` of 0.5222 against a realised
   0.5209 is within 0.25%. **Nothing in the death method was reverted.** The two changes made are
   both consequences of the step having *aged*, not of it having been mis-handled: the level window
   widened from `{7: 1.0}` to `{7:.55, 14:.45}` because the elevated fortnight now straddles the
   7-day edge (§4.2a), and the shrinkage fell from 0.50 to 0.30 because block O shows a *two-week*
   regime persists about twice as strongly as a one-week spike (§4.2b).
2. **The case side is working and was left alone.** The previous round's `+1` case median pro-rates
   to **1.017**. `GROWTH_PERSISTENCE_WEIGHT` stays at 0.55, which is still the +3/+4 bias
   zero-crossing. The cumulative case medians on the three shared horizon dates are **numerically
   indistinguishable from last round's** — 11 039 → **11 037** at 2026-11-08, 11 552 → **11 549** at
   2026-11-15, 12 065 → **12 065** at 2026-11-22 (ratios 0.9998, 0.9997, 1.0000;
   `numbers_trace_2026-11-03.py` §5). Deaths likewise: 5 399 → 5 397, 5 666 → 5 663, 5 932 → 5 928
   (ratios 0.9996, 0.9995, 0.9993). **That agreement to within 0.07%, across an independent
   re-estimation from a new anchor with a changed death estimator and changed widths, is the
   strongest single check in this document.**
3. **The widths moved only where the backtest said they were wrong.** `RHO_SLOPE_SD` 0.012 → 0.036
   (death `cov50` 0.45 → 0.50, §4.4) and `RHO_EPS_SD` 0.060 → 0.070. `MISS_PROB` 0.04 → 0.05 for the
   metric-level blank. `GROWTH_SD`, `WIN_SHOCK_SD`, `LEVEL_LOGSD`, `REGIME_SHIFT_SD`, `K_DAY_CASES`
   and `K_DAY_DEATHS` are all unchanged.
4. **The 2026-09-29 round's two `+4` misses — the only two outturns to fall outside a 90% band in
   the whole 92-window record — remain a standing reminder, not a correction.** That round forecast
   a continuing steep decline that stalled within a week. Nothing here is tuned to that episode, but
   it is why `GROWTH_SD` is kept generous and why §8 item 3 refuses to impose a turning point.

---

## 7. Tracing every CSV value

### 7.1 The deterministic central path (`numbers_params_2026-11-03.json`)

`mu(t) = L0 · exp(r0 · Σ_{k≤t} 0.85^((k−1)/7))` with **L0 = 71.27459** and **r0 = −0.0000823**;
deaths are `rho · mu` with **rho = 0.519955** and no lag:

| horizon | days | Σ mu = central `new` cases | central `new` deaths | shipped median cases | shipped median deaths |
|---|---|---|---|---|---|
| +1 | **8** | **570.00** | **296.37** | **570** | **294** |
| +2 | 7 | **498.49** | **259.19** | **502** | **257** |
| +3 | 7 | **498.29** | **259.09** | **502** | **256** |
| +4 | 7 | **498.11** | **259.00** | **501** | **255** |

The simulated medians reproduce the deterministic path to within 0.8% for cases and 1.6% for deaths;
the small differences are the median-vs-mean shift of a right-skewed compounded distribution, the
downward pull of the missed-report mechanism and the upward pull of the dump hazard, acting in
opposite directions. **On a per-day basis the four windows are 71.25, 71.21, 71.18, 71.16 cases/day —
the central path is flat**, falling 0.13% in total from +1 to +4; the `+1` figure is larger only
because its window is 8 days (570 × 7/8 = 499, the same weekly rate as +2…+4).

Cumulative medians follow by path-wise accumulation, **not** by adding medians:
10 467 + 570 = **11 037** at +1 (this identity holds at *every* quantile, by construction), then
**11 549**, **12 065**, **12 577**. Deaths: 5 103 + 294 = **5 397**, then **5 663**, **5 928**,
**6 192**. The implied median deaths/cases per window is 0.516 / 0.512 / 0.510 / 0.509 — the
`RHO_BETA` drift, visible and small — and the implied cumulative reported CFR on 2026-11-29 is
**0.492**, against 0.4875 at the anchor.

Central 50% bands, which are the more useful statement than the 90%:

| | +1 (11-08, 8 d) | +2 (11-15) | +3 (11-22) | +4 (11-29) |
|---|---|---|---|---|
| cases `new` 50% | 492 – 661 | 406 – 619 | 384 – 657 | 364 – 692 |
| deaths `new` 50% | 245 – 351 | 202 – 328 | 190 – 345 | 178 – 363 |
| cases `cumulative` 50% | 10 959 – 11 128 | 11 398 – 11 729 | 11 812 – 12 369 | 12 204 – 13 045 |
| deaths `cumulative` 50% | 5 348 – 5 454 | 5 573 – 5 769 | 5 784 – 6 102 | 5 982 – 6 455 |

### 7.2 Where the named scenarios fall in the shipped distribution

Each scenario carries the anchor-week totals (**503 cases, 262 deaths**, Saturday-to-Saturday)
forward at a stated weekly factor, scaled to each window's own length
(`numbers_trace_2026-11-03.py` §6):

| scenario | ×/week | +1 | +2 | +3 | +4 | percentiles of `new` cases | +4 cum cases | pctile |
|---|---|---|---|---|---|---|---|---|
| +10%/week re-acceleration | 1.100 | 641 | 617 | 679 | 747 | 71 / 75 / 77 / 80 | 13 150 | 79 |
| 4-week weekly regression | 1.052 | 609 | 561 | 590 | 621 | 62 / 64 / 66 / 67 | 12 848 | 66 |
| 42-day QP fit continues | 1.039 | 601 | 546 | 568 | 590 | 59 / 61 / 62 / 64 | 12 773 | 62 |
| 3-week weekly regression | 1.027 | 593 | 532 | 547 | 561 | 57 / 58 / 59 / 60 | 12 700 | 58 |
| 28-day QP fit continues | 1.026 | 592 | 531 | 545 | 559 | 57 / 57 / 58 / 59 | 12 693 | 57 |
| **flat persistence (B1)** | 1.000 | 575 | 503 | 503 | 503 | 52 / 50 / 50 / 50 | 12 551 | 48 |
| **shipped median** | — | **570** | **502** | **502** | **501** | **50 / 50 / 50 / 50** | **12 577** | **50** |
| 8-week weekly regression | 0.996 | 572 | 499 | 497 | 495 | 51 / 49 / 49 / 49 | 12 529 | 47 |
| 56-day QP fit continues | 0.993 | 570 | 496 | 492 | 489 | 50 / 48 / 48 / 48 | 12 514 | 46 |
| 12-week weekly regression | 0.977 | 560 | 478 | 467 | 457 | 47 / 44 / 43 / 42 | 12 429 | 40 |
| renewed −8%/week decline | 0.920 | 523 | 421 | 387 | 356 | 35 / 29 / 26 / 24 | 12 153 | 22 |
| 14-day QP fit continues | 0.897 | 508 | 399 | 358 | 321 | 30 / 23 / 20 / 18 | 12 053 | 16 |
| renewed −15%/week decline | 0.850 | 477 | 355 | 302 | 257 | 21 / 14 / 11 / 9 | 11 858 | 8 |

**This is the single most useful table for judging the forecast.** The shipped median sits
essentially **at flat persistence** (within 0–2 percentiles at every horizon), a touch above B1 on
the +4 cumulative because the level blend (71.27/day) sits just above the pure 7-day rate implied by
B1 once the window-length scaling is applied. A reader who believes the long-run −1.5 to −2.5%/week
decline will resume should read the **40th–47th percentile** column (+4 weekly new cases ≈ 457–495,
+4 cumulative ≈ 12 429–12 529); a reader who believes the trough-aligned positive fits should read
the **57th–66th** (+4 weekly new cases ≈ 559–621, cumulative ≈ 12 693–12 848). Both are inside the
50% band by design.

The death table runs in parallel, holding the shipped case path fixed:

| assumed weekly d/c ratio | +1 | +2 | +3 | +4 | percentiles of `new` deaths |
|---|---|---|---|---|---|
| elevated fortnight 0.5356 (the 14-day ratio) | 305 | 269 | 269 | 268 | 56 / 55 / 54 / 54 |
| `rho_short` 0.5275 (no shrinkage at all) | 301 | 265 | 265 | 264 | 53 / 53 / 53 / 53 |
| anchor week's 0.5209 held | 297 | 261 | 261 | 261 | 51 / 52 / 52 / 52 |
| **shipped rho 0.5200** | **296** | **261** | **261** | **260** | **51 / 52 / 52 / 52** |
| 13-week mean 0.5036 | 287 | 253 | 253 | 252 | 47 / 48 / 49 / 49 |
| 42-day ratio 0.5023 | 286 | 252 | 252 | 252 | 46 / 48 / 49 / 49 |
| Sep–Oct low 0.4700 | 268 | 236 | 236 | 235 | 36 / 40 / 42 / 44 |

Every one of those readings is between the 36th and 56th percentile of the shipped distribution —
i.e. **the whole live range of the death-ratio question sits inside the shipped 50% band**, and the
shipped `rho` is within 0.2% of simply holding the anchor week's own ratio.

Other probabilities from the shipped distribution (`numbers_trace_2026-11-03.py` §4):
P(+4 week is lower than the +2 week) = **0.50**; P(every one of the four windows comes in below the
anchor-week rate) = **0.24**, P(all four above) = **0.23**; P(+4 weekly new cases < 350) = 0.22;
P(> 650) = 0.29; P(cumulative cases cross 11 000 by 2026-11-08) = **0.62**, by 2026-11-15 = **1.00**;
P(cumulative cases on 2026-11-29 > 11 500) = **0.99**, P(> 12 000) = **0.86**, P(> 12 500) = **0.55**,
P(> 13 000) = 0.27; P(cumulative deaths on 2026-11-29 > 5 500) = **1.00**, P(> 6 000) = **0.73**,
P(> 6 500) = 0.22; P(the implied +2 window d/c ratio exceeds 0.55) = 0.34, P(it falls below 0.47) =
0.28.

### 7.3 Why the bands widen the way they do

| | +1 (8 d) | +2 | +3 | +4 |
|---|---|---|---|---|
| cases `new` 90% band | 396–833 | 293–870 | 248–1015 | 214–1169 |
| implied log-sd | 0.226 | 0.331 | 0.428 | 0.516 |
| as a ratio to the median | ×0.69 … ×1.46 | ×0.58 … ×1.73 | ×0.49 … ×2.02 | ×0.43 … ×2.33 |
| deaths `new` 90% band | 186–461 | 138–475 | 116–550 | 99–630 |
| implied log-sd | 0.276 | 0.376 | 0.473 | 0.563 |
| cases `cumulative` 90% band | 10 863–11 300 | 11 209–12 080 | 11 498–13 007 | 11 743–14 099 |
| implied log-sd | 0.012 | 0.023 | 0.037 | 0.056 |
| deaths `cumulative` 90% band | 5 289–5 564 | 5 464–5 975 | 5 612–6 461 | 5 735–7 035 |
| implied log-sd | 0.015 | 0.027 | 0.043 | 0.062 |

At +1 the width is dominated by the window reporting shock (0.140), the anchor-level uncertainty
(0.075) and counting noise; the growth rate has had only eight days to diverge. From +2 the
persistent growth-rate uncertainty compounds, and by +4 it dominates: the `new` band spans
×0.43 … ×2.33 of the median. **The case bands are within 1% of last round's at every horizon** (the
frame is identical and no case-side width changed); **the death bands are about 4–5% wider at every
horizon in implied log-sd** (0.264/0.361/0.452/0.539 last round against 0.276/0.376/0.473/0.563
now), entirely because of the `RHO_SLOPE_SD` and `RHO_EPS_SD` changes of §4.4. Deaths are 9–22% wider than cases at every horizon because the ratio
carries its own slope and fat-tailed noise on top of the shared case spread. The +4 horizon reaches
**29 days — beyond the 21-day maximum operational horizon that the published rolling-origin
evaluation of this outbreak recommends**, which is itself a reason the +4 band is this wide.

Cumulative bands are proportionally far tighter (+4: 11 743–14 099 around 12 577, ×0.93 … ×1.12)
because the 10 467 already banked at the anchor is certain; the uncertainty applies only to the
~2 100-case increment.

### 7.4 How to re-derive any single CSV cell

Row `cases,new,+2` column `hi70`, for example, is the 85th percentile of
`simulate(...)["new_c"][:, 1]` under seed 20261103 with the `PARAMS` block as printed in
`numbers_params_2026-11-03.json`; nothing between the series and that number is hand-entered. Run
`python3.13 reasoning/code/numbers_forecast_2026-11-03.py` to reproduce the whole file
byte-for-byte, and `python3 reasoning/code/numbers_validate_2026-11-03.py` to re-check it.

---

## 8. Key assumptions, and where the data are thin

1. **The case series stays on the ≈480–510/week plateau it has held for five weeks, flat.** This is
   the largest case-side assumption, and the data genuinely disagree about it: the 28- and 42-day
   fits say +2.6% to +3.9%/week, the 70- and 84-day say −1.4 to −2.4%/week, the 14-day fit says
   −10.3%/week, the four-week weekly regression says +5.2% and the twelve-week says −2.3%, and the
   four-week block comparison says −0.2%. The central path takes a blend across seven windows
   (−0.13%/week) shrunk 55% toward persistence (−0.06%/week before damping). §7.2 gives the
   percentile of every alternative.
2. **70% of the elevated death:case fortnight persists** (`RHO_SHRINK_LONG` = 0.30). The
   best-powered direct measurement (block O, two-week excursions, n = 29) says 73%; the AR(1) says
   62%; the 4-week direct ratio optimum says 80%; the 1-week direct optimum says 40%; the
   unconditional backtest says 100%. The whole live range moves the `new`-death rows by ±2.5% and
   the `cumulative`-death rows by ±0.4%, and every point in it sits inside the shipped 50% band
   (§7.2). **If the elevated regime persists in full, the death rows are about 1.5% low; if it fully
   reverts to the 42-day ratio, about 3.5% high.** The provincial composition shift toward Nord-Kivu
   (§3.3) is a reason to lean toward persistence, but it is *not* quantified into the parameter.
3. **No turning point is imposed, in either direction.** The growth random walk and the Student-t
   growth draw let paths re-accelerate or break downward; nothing forces either. Exactly half the
   simulated paths (0.50) have a lower +4 week than +2 week.
4. **No saturating curve.** Explicitly rejected on published evidence for this outbreak.
5. **No pharmaceutical step-change within the window** — no licensed vaccine or specific treatment
   for this virus species exists, and the DRC programme is an occupational one of ~2 000 workers as
   of the last published figure. Non-pharmaceutical response effects are assumed to continue at
   their currently observed net strength, no more and no less.
6. **Reporting continues at roughly the current cadence.** Zero of the last fourteen days carry no
   case figure and one carries no death figure; all 13 Sundays in the last 90 days are reported for
   both metrics. The model carries a 5% chance that a horizon Sunday is unreported, plus ordinary
   wobble through the window shock. A *sustained* reporting breakdown — plausible given the
   insecurity, the funding gaps WHO flags and the reported health-worker strikes over unpaid wages —
   is outside the modelled range and would push outturns below the band.
7. **The anchor row is taken at face value**, and here it is unusually well corroborated: Wikipedia
   carries 10 467 / 5 103 for the 2026-10-31 cut on **both** metrics, and ECDC's 2026-10-30 page
   carries 10 274 / 4 992 for the 2026-10-28 cut, which the in-repo series matches exactly.
8. **Where the data are too thin to support a defensible answer, and what was done instead.**
   (a) The *conditional* backtest of the shrinkage parameter — origins whose own ratio reading was
   elevated — has **n = 2** and is unusable; the block-O excursion analysis was built precisely
   because that test cannot be run. (b) The two-week excursion measure at \|z\| ≥ 1.5 has **n = 4**;
   the \|z\| ≥ 1.0 version (n = 29) is the one relied on. (c) The 14-day death dispersion is
   undefined (variance below mean over a blank-shortened stretch), so `K_DAY_DEATHS` rests on the
   21–56-day readings, and the backtest confirms the choice is immaterial. (d) **No published
   forecast exists for this window** — every modelling study found is calibrated to data through
   June–July 2026 — so the CSV has no external forecast to be compared against, only the three
   series-only baselines of §6.2. (e) The +4 horizon at 29 days is beyond the 21-day operational
   maximum the published evaluation of this outbreak recommends; it is produced because the task
   asks for it, with a band that spans ×0.43 … ×2.33 of the median to say so.
