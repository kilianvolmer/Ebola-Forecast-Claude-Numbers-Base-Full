# DRC — reported confirmed case & death numbers forecast
## Round 2026-10-20 (2026 Bundibugyo virus disease outbreak)

**Output:** `forecasts/numbers/2026-10-20_full.csv` — 16 rows, DRC only
**Forecast date:** 2026-10-20  **Information cutoff:** 2026-10-20 (pipeline shared issue time)
**Anchor:** 2026-10-18 — cumulative confirmed **cases 9552**, cumulative confirmed **deaths 4602**

This forecasts **reported confirmed counts only** — what the national series will print on
2026-10-25, -11-01, -11-08 and -11-15. It is not a forecast of true infections, of curve shape or
turning points, of geographic spread, or of under-ascertainment. No under-reporting correction is
applied anywhere. No clinical, laboratory, diagnostic, treatment or sample-handling content enters
at any point; the only non-repository material used is population-level epidemiology, programme
status and forecasting methodology.

---

## 1. Sources

### 1.1 In-repo — the only source of current-outbreak figures

| File | What it was used for |
|---|---|
| `data/processed/DRC_numerical_data_daily.csv` (150 DRC rows, 2026-05-14 → 2026-10-18; **148** carry both confirmed metrics) | **Every** current-outbreak number in this document: the anchor, all levels, all growth fits, dispersion, the death:case ratio, the reporting-gap census, the baselines, and every backtest actual. Columns used: `national_cumulative_confirmed_cases`, `national_cumulative_confirmed_deaths`. |
| `data/processed/DRC_numerical_data_daily_metadata.json` | Provenance (INRB-UMIE/BDBV2026-Data GitHub feed, INSP sitrep fallback). Its `latest_date` field still says 2026-10-16 / 9415 / 4536 — that is the metadata of an **earlier** harvest; the combined CSV itself carries two further rows (2026-10-17 = 9455/4561 and 2026-10-18 = 9552/4602). The CSV is the reference, and both extra rows are independently corroborated (§1.2). |
| `data/processed/outdated_INSP_reports.csv` | Retrospective-revision census: five superseded sitreps, the most recent n140 (2026-10-01) replaced on 2026-10-05. **No new supersession since the previous round.** |
| `forecasts/numbers/2026-07-28_full.csv` … `2026-10-13_full.csv` and the matching `reasoning/*_numbers-forecast-full.md` | The twelve prior rounds of this task, scored in §6.2. No `prior_forecasts/` mount exists in this session, so the in-repo copies are the priors. |

### 1.2 Web — qualitative, programme and methodological context only, never a count

| Source | Published / retrieved | What it contributed |
|---|---|---|
| [ECDC — Ebola outbreak in DRC and Uganda](https://www.ecdc.europa.eu/en/ebola-outbreak-democratic-republic-congo-and-uganda) | page last updated **2026-10-19 14:35** (pre-cutoff); retrieved 2026-10-20 | 9 455 confirmed cases / 4 561 deaths "as of 18 October, data to 17 October" — **identical to the in-repo row for 2026-10-17**. Also: **eight** provinces now affected and **66 of 178** health zones, with **Nord-Ubangi new** (2 cases, Wapinda); Ituri 6 918 cases / 3 197 deaths in 28 of 36 zones; Nord-Kivu 2 036 / 1 156 in 17 of 34; Haut-Uélé 408 / 176; Tshopo 73 / 25; **~80% of identified contacts under follow-up** (was 83.4% in DON618); 178 cases and 83 deaths added since the 2026-10-16 update, i.e. the outbreak is still growing; figures "under continuous review and harmonisation", i.e. revisable. |
| [ECDC Communicable Disease Threats Report, week 42 2026](https://www.ecdc.europa.eu/sites/default/files/documents/communicable-disease-threats-report-week-42-2026.pdf) | week 42 (10–16 Oct 2026) | 9 277 confirmed cases / 4 478 deaths as of 2026-10-15 (data to 10-14) — **identical to the in-repo row for 2026-10-14**. A second confirmed case in Kenya on 2026-10-14 (a spillover item, not a DRC count). |
| [UKHSA — Outbreaks under monitoring, week 41 (ending 11 Oct 2026)](https://www.gov.uk/government/publications/outbreaks-under-monitoring-in-2026/outbreaks-under-monitoring-week-41-week-ending-11-october-2026) | week ending 2026-10-11 | 9 066 confirmed cases / 4 381 confirmed deaths as of 2026-10-11 — **identical to the in-repo row for 2026-10-11**. The DRC outbreak remains a PHEIC (Emergency Committee of 2026-08-18). No week-42 edition was published before the cutoff. |
| [Contagion Live — "Ebola deaths top 4,100 as Kenya confirms first imported Bundibugyo case"](https://www.contagionlive.com/view/ebola-deaths-top-4-100-as-kenya-confirms-first-imported-bundibugyo-case) | 2026-10-08 | 8 603 / 4 148 as of 2026-10-04 — identical to the in-repo row; 896 patients in isolation (the in-repo `national_suspected_cases_in_isolation` for 2026-10-04 is 896); reported CFR 48.2%. |
| [GNA/Xinhua — "New Ebola vaccine trials begin in Uganda amid deadly DR Congo outbreak"](https://gna.org.gh/2026/10/new-ebola-vaccine-trials-begin-in-uganda-amid-deadly-dr-congo-outbreak/) (as quoted in this repository's 2026-10-13 round) | 2026-10-09 | Population-level programme status used in §5: **no licensed vaccine and no specific licensed treatment for Bundibugyo virus**; in DRC 7 775 health and frontline workers vaccinated under a compassionate-use programme as of 2026-10-07, plus 848 under the BRAVO research protocol, **which is suspended for supply shortages**; candidate-vaccine Phase Ib trials started in **Uganda** on 2026-10-06/07. A search before this cutoff found no newer public statement on the DRC vaccination programme or on BRAVO. |
| [WHO DON 2026-DON618](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON618) (as quoted in this repository's 2026-10-06 round) | 2026-09-25, data to 2026-09-23 | 7 890 / 3 799 for 2026-09-23 — identical to the in-repo row. Qualitative: Ituri declining gradually from its mid-August peak but still elevated; North Kivu peaked mid-September; Haut-Uélé sustained; **Tshopo showing renewed transmission**; conflict, insecurity and displacement degrade surveillance. **No newer DON was published before this cutoff** (searched 2026-10-20). |
| [medRxiv 10.64898/2026.07.28.26359159v1](https://www.medrxiv.org/content/10.64898/2026.07.28.26359159v1.full) (as quoted in this repository's 2026-10-06 round) | preprint 2026-07-28 | Rolling-origin evaluation of short-term forecast models for **this** outbreak: the naive "recent seven-day mean increment" baseline had the **best point accuracy** for confirmed cases at 7/14/21 days; the saturating **Gompertz curve was the worst-calibrated candidate at every horizon** (0–34% empirical coverage against 80% nominal); un-recalibrated 80% intervals decayed to 29% coverage at 21 days; **21 days is the recommended operational maximum horizon**. |

**Every external figure that quotes a DRC cumulative count agrees with the in-repo series exactly**
(8 603 / 4 148 at 2026-10-04, 9 066 / 4 381 at 2026-10-11, 9 277 / 4 478 at 2026-10-14, 9 455 /
4 561 at 2026-10-17). ECDC labels its counts "as of" the day **after** the data cut-off, which is a
labelling convention, not a disagreement. **There is no source disagreement to report this round.**
The only thing the web does not yet carry is the anchor row itself (2026-10-18 = 9 552 / 4 602),
because ECDC's last pre-cutoff update was built on data to 2026-10-17. Nothing operational,
biological or clinical was read, retained or used from any of these sources.

### 1.3 Code — all under `reasoning/code/`, all executed

| Script | Role |
|---|---|
| `numbers_diag_2026-10-20.py` | Series diagnostics A–J: frame, reported intervals, rolling and Sunday-aligned weekly totals, interval-censored quasi-Poisson growth fits over twelve windows, weekly-total regressions, dispersion, death:case ratios, gap and backlog-dump census, and **the three series-only baselines**. Writes `numbers_diag_2026-10-20.json`. Quoted throughout §3. |
| `numbers_priorcheck_2026-10-20.py` | Scores all twelve prior rounds of this task against what the series has since reported, on the **correct** window definition (+1 = anchor→horizon, +2…+4 = the 7 days ending the horizon). Writes `numbers_priorcheck_2026-10-20.json`. §6.2. |
| `numbers_model_2026-10-20.py` | **The model.** Holds the named `PARAMS` block, the estimator (`estimate`) and the Monte Carlo (`simulate`). Imported identically by the generator and the backtest, so the backtest scores exactly the procedure that ships. |
| `numbers_backtest_2026-10-20.py` | Rolling-origin backtest at 16 historical pseudo-forecast dates (Tuesdays 2026-06-30 → 2026-10-13), each truncated at origin − `REPORT_LAG` days. **PART A** central accuracy vs the shrinkage weight; **PART A2** the three series-only baselines; **PART A3/A4** the growth- and level-window sets; **PART B** the full predictive distribution; **PART C/D** the width sweeps; **PART E** `RHO_ADJ`; **PART G/G2** the death structure; **PART F** the `REPORT_LAG` = 3 sensitivity. Writes `numbers_backtest_2026-10-20.json`. |
| `numbers_windowcheck_2026-10-20.py` | Window-set sensitivity of the shipped central path and the named-scenario percentile tables of §7.2. Writes `numbers_windowcheck_2026-10-20.json`. |
| `numbers_forecast_2026-10-20.py` | **The generator.** Writes the shipped CSV and `numbers_params_2026-10-20.json`. |
| `numbers_trace_2026-10-20.py` | The traceability dump quoted in §7: band widths, horizon dependence, comparison with the prior round, tail probabilities, and the full estimator arithmetic. |
| `numbers_validate_2026-10-20.py` | Independent self-check. Re-derives the anchor and horizons from the series without importing the model and tests every specification condition on the shipped CSV. **1647 checks, 0 failures.** |

**No value in the CSV was typed by hand.** Every figure is a quantile of the simulated joint
distribution, written by the generator. Run as `python3.13 reasoning/code/numbers_forecast_2026-10-20.py`
(this environment's `python3` is 3.11 without numpy; `python3.13` has numpy 2.5.3 — scipy is **not**
installed, and nothing here needs it. The validator deliberately runs on plain `python3`).

---

## 2. Frame

- **`anchor_date` = 2026-10-18**, the latest date ≤ the cutoff on which the DRC series reports
  either cumulative confirmed metric. Both metrics report on that date, so both anchors share it:
  **cases 9552, deaths 4602** (cumulative reported CFR 4602/9552 = **0.4818**).
- **2026-10-18 is a Sunday.** Unlike the previous five rounds, the anchor therefore falls on the
  same weekday as every horizon, and **the `+1` bridging interval is exactly 7 days, not 8 or 9.**

| horizon | `horizon_date` | weekday | `days_from_anchor` | interval that `new` covers |
|---|---|---|---|---|
| +1 | 2026-10-25 | Sunday | **7** | **7 days**, 2026-10-19 … 2026-10-25 (the bridging interval) |
| +2 | 2026-11-01 | Sunday | 14 | 7 days, 2026-10-26 … 2026-11-01 |
| +3 | 2026-11-08 | Sunday | 21 | 7 days, 2026-11-02 … 2026-11-08 |
| +4 | 2026-11-15 | Sunday | 28 | 7 days, 2026-11-09 … 2026-11-15 |

Two consequences, both acted on below:

1. **The `+1` median is not inflated by a long bridge this round.** Last round `+1` covered 8 days
   and its median (519) sat 14% above the +2…+4 medians (457) for purely arithmetic reasons. This
   round all four windows are 7 days, so the four medians (480, 486, 489, 491) are directly
   comparable with each other and with the trailing weekly totals.
2. **Every window is Sunday-to-Sunday, so day-of-week reporting structure cancels exactly.** That
   is why the level estimator was moved onto Sunday-aligned windows only (§4.1). It matters: the
   series posted +40 cases on Saturday 2026-10-17 and +97 on Sunday 2026-10-18 (137 over the two
   days, 68.5/day — right at the local mean), so single days are heavily weekday-contaminated while
   Sunday-ending weeks are not.

All four frame values were re-derived independently from the series by
`numbers_validate_2026-10-20.py` and matched.

---

## 3. What the series says

### 3.1 A five-week plateau at ≈480 cases/week, with one trough week inside it

Sunday-aligned weekly totals ending on the anchor and the eleven Sundays before it (diag D; the
2026-10-07/08 gap is filled by linear interpolation of the cumulative, the only interpolation used
anywhere, and it never touches the anchor):

| week ending | 08-02 | 08-09 | 08-16 | 08-23 | 08-30 | 09-06 | 09-13 | 09-20 | 09-27 | 10-04 | 10-11 | **10-18** |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| cases | 540 | 579 | 640 | 563 | 516 | 586 | 572 | 475 | **383** | 487 | 463 | **486** |
| deaths | 270 | 304 | 367 | 302 | 270 | 276 | 284 | 222 | **192** | 224 | 233 | **221** |
| deaths/cases | .500 | .525 | .573 | .536 | .523 | .471 | .497 | .467 | .501 | .460 | .503 | **.455** |

The shape is: a mid-August peak (640), a fall through September to a single trough week of 383
(ending 2026-09-27), and then **five weeks that do not trend** — 475, 383, 487, 463, 486. Drop the
trough week and the other four are 475 / 487 / 463 / 486, a range of ±2.5% about 478. The three most
recent weeks alone (487, 463, 486) fit a log-linear trend of **×0.999/week** (diag F).

Two non-overlapping four-week blocks still show the medium-run fall:

```
four weeks ending 2026-09-20 : mean 537.25 cases/week      deaths 263.00
four weeks ending 2026-10-18 : mean 454.75 cases/week      deaths 217.50
block ratio 454.75/537.25 = 0.8464 over 4 weeks  ->  0.8464^(1/4) = x0.9592/week
deaths        217.50/263.00 = 0.8270             ->  0.8270^(1/4) = x0.9536/week
```

— but that −4%/week is **entirely the step down into the trough week**, not something happening now.
The trailing 7-day total bottomed at 375 on 2026-09-25, climbed to 504 on 2026-10-06, fell back to
434 on 2026-10-10 (the previous round's anchor), and has since recovered to **486 at this anchor**
(diag C). The last nine trailing-7-day readings are 434, 463, 479, 484, 487, 496, 501, 477, 486 —
a flat band around 480.

Per-day rates at the anchor over Sunday-aligned windows (diag H):
**7 d 69.43, 14 d 67.79, 21 d 68.38, 28 d 64.96 cases/day**; deaths 31.57, 32.43, 32.29, 31.07/day.
The first three agree to within 2.4%; only the 28-day window, which swallows the trough, is lower.

### 3.2 The growth windows disagree in sign, and again it is where they *start*

Interval-censored quasi-Poisson log-linear fits of the reported increments evaluated at the anchor
(gap-weighted, so the 2026-10-07/08 gap does not bend the slope; the 2026-07-22 reclassification
interval dropped) — diag E:

| window | cases r/day | weekly factor | t | | window | cases r/day | weekly factor | t |
|---|---|---|---|---|---|---|---|---|
| 7 d | +0.00154 | ×1.011 | +0.03 | | 28 d | **+0.01050** | ×1.076 | +1.93 |
| 10 d | +0.00919 | ×1.066 | +0.46 | | 35 d | +0.00377 | ×1.027 | +1.00 |
| 14 d | **+0.01069** | ×1.078 | +0.75 | | 42 d | −0.00272 | ×0.981 | −0.93 |
| 17 d | −0.00032 | ×0.998 | −0.03 | | 49 d | **−0.00493** | ×0.966 | −2.25 |
| 21 d | +0.00335 | ×1.024 | +0.41 | | 56 d | −0.00379 | ×0.974 | −2.14 |
| 24 d | +0.00718 | ×1.052 | +1.04 | | 70 d | −0.00485 | ×0.967 | −3.83 |

The sign flips at about 40 days. It flips because of window **alignment**: the 14-day window opens
on 2026-10-04 and the 28-day window opens on 2026-09-20, so **both open at or just before the
2026-09-21…27 trough and close on a recovered anchor** — they read +7.6% to +7.8%/week with
t-statistics under 2. Only the 42–70-day windows are long enough to contain the mid-August peak as
well, and they settle at **−2 to −3.4%/week** with t of −0.9 to −3.8. Log-linear regressions on the
Sunday-ending weekly totals say the same from the other side: ×0.999/wk over 3 weeks, ×1.069 over 4
(the trough enters), ×1.024 over 5, ×0.982 over 6, ×0.966 over 7, ×0.973 over 8, ×0.967 over 10,
×0.975 over 12 (diag F).

**So: a medium-run decline of roughly −2.5 to −3.5%/week that has been flat for five weeks.** No
single window is the answer, which is why §4 averages across seven of them and then shrinks. Note
this is a **weaker** medium-run decline than the previous round read (−4 to −5%/week): one more flat
week has entered every long window.

### 3.3 Dispersion, and how deaths move with cases

- Daily increments (1-day intervals only, diag G): over 14 days cases mean 69.36, variance 220.05 →
  implied negative-binomial **k = 31.9**; over 21 days k = 29.6; 28 days k = 21.8; 42 days k = 26.1.
  Daily case scatter has **widened materially** since the previous round, which read k = 45–51.
  `K_DAY_CASES` is set to **27**, the middle of the 21.8–31.9 range. Deaths: k = 48.5 (14 d), 136.5
  (21 d), 30.5 (28 d), 38.2 (42 d) — unconditionally about 35.
- Weekly case totals scatter about a fitted exponential with log-sd 0.115 over 8 weeks and 0.124
  over 6; deaths 0.102 and 0.116 (diag F). Pure Poisson at a 486-case week would give only 0.045,
  so roughly **2.5× Poisson** at the weekly scale.
- Deaths/cases over matched Sunday-aligned windows at the anchor: 7 d **0.4547**, 10 d 0.4624,
  14 d **0.4784**, 21 d **0.4721**, 28 d **0.4783**, 35 d 0.4760, 42 d 0.4801, 56 d 0.4844;
  cumulative reported CFR 0.4818. The eight most recent Sunday weeks give .523, .471, .497, .467,
  .501, .460, .503, **.455** — mean 0.485, log-sd about 0.05, **no trend over seven weeks** but a
  slight downward tilt and a low reading in the anchor week itself. Against the previous round's anchor the short window has
  dropped sharply (7 d 0.4874 → **0.4547**, −6.7%) while the 14-day is unchanged (0.4775 → 0.4784)
  and the 21/28-day are 1–3% lower (0.4877 → 0.4721; 0.4843 → 0.4783) — the move is concentrated in
  the most recent week and is within that week's own historical scatter.

### 3.4 Reporting artefacts checked

- **One bulk reclassification in the whole 158-day record** (diag I): 2026-07-22, +369 cases and
  +236 deaths in one day against a trailing median of 51/day (ratio 7.2). It stays in the cumulative
  anchor (the anchor is the *reported* figure) but is excluded from every level, growth, ratio and
  dispersion estimate, in the shipped run and at every backtest origin alike. It is carried forward
  only as an explicit forward hazard (§4.2 item 9). The 2026-06-04 spike the scan also flags
  (ratio 3.8) belongs to the early exponential phase and is not treated as a dump.
- **Reporting gaps have receded again.** Seven gaps in the record; the last two weeks contain
  **two unreported days, 2026-10-07 and 2026-10-08** (the single gap 2026-10-06 → 10-09), and those
  are the only two in the last 60 days. *Sundays* have been reported **22 of 23 times** over the
  record (only 2026-06-28 missing) and **13 of 13** over the last 90 days. Because all four horizon
  dates are Sundays, this is modelled as a small explicit probability (`MISS_PROB = 0.05`, down from
  0.07, §4.2 item 6) that a horizon date carries no sitrep — in which case the reported cumulative
  on that date is the previous day's figure and the missed days are picked up by the next window.
  The mechanism preserves cumulative monotonicity and the `+1 cumulative = anchor + +1 new` identity
  exactly.
- **No right-truncation adjustment.** The series is a cumulative sitrep ledger, not a line list by
  onset date. The anchor row posts +97 cases and +41 deaths, **above** the local means (69.4 and
  31.6/day) — the opposite of a visibly partial count. The preceding Saturday posted only +40/+25,
  so the pair averages to 68.5/day; the Sunday-to-Sunday framing absorbs that split exactly.
- **The feed is retrospectively revised, but has not been revised since the last round.**
  `outdated_INSP_reports.csv` is unchanged (last supersession 2026-10-05). Over the whole overlap
  with the previous round the confirmed series is unchanged (2026-10-02 still 8442/4080, 2026-10-06
  still 8728/4205, 2026-10-10 still 8978/4336). ECDC nonetheless warns the figures are "under
  continuous review and harmonisation", which is a reason not to narrow the bands.

---

## 4. Method, and every judgment call in it

A Monte Carlo over the four reported increments, **200 000 paths, seed 20261020**
(`numbers_model_2026-10-20.py` + `numbers_forecast_2026-10-20.py`). Every parameter is a named entry
in the `PARAMS` block with the evidence it rests on beside it, and is echoed to
`reasoning/code/numbers_params_2026-10-20.json`.

### 4.1 Central level, growth and death ratio — the arithmetic

**Growth.** `r_fit` is a weighted mean of the quasi-Poisson fits of §3.2 across seven windows. The
window *set* is the judgment call. Because §3.2 shows the 14/21/28-day windows are the
trough-aligned ones, weight is deliberately spread **away** from them and onto the 35–56-day band,
while still letting the short end speak:

```
r_fit = 0.12(+0.010695) + 0.12(+0.003352) + 0.12(+0.010496)      [14, 21, 28 d]
      + 0.16(+0.003768) + 0.16(-0.002721) + 0.16(-0.004933) + 0.16(-0.003787)   [35, 42, 49, 56 d]
      = +0.0012834 + 0.0004022 + 0.0012595
        + 0.0006029 - 0.0004353 - 0.0007893 - 0.0006059
      = +0.0017175 /day            (weekly x1.01210)
```

That blend is then **shrunk toward the naive persistence baseline** (r = 0):

```
r0 = (1 - GROWTH_PERSISTENCE_WEIGHT) x r_fit = 0.50 x (+0.0017175)
   = +0.00085875 /day              (weekly x1.00603)
```

`GROWTH_PERSISTENCE_WEIGHT = 0.50` was **chosen by backtest**, not asserted
(`numbers_backtest_2026-10-20.py` PART A, 16 rolling origins, 58 scored case points and 58 death
points spanning the July growth phase, the August plateau, the September fall and the October
plateau):

| persistence weight | case bias (all) | case bias (+3/+4) | case MAE (log) | death bias (all) | death bias (+3/+4) |
|---|---|---|---|---|---|
| 0.00 — pure fitted trend | −0.076 | −0.115 | 0.270 | −0.064 | −0.111 |
| 0.15 | −0.052 | −0.081 | 0.255 | −0.041 | −0.078 |
| 0.30 | −0.027 | −0.048 | 0.246 | −0.018 | −0.045 |
| 0.40 | −0.011 | −0.025 | 0.243 | −0.002 | −0.023 |
| **0.50 — shipped** | **+0.005** | **−0.003** | **0.241** | **+0.014** | **−0.001** |
| 0.60 | +0.021 | +0.020 | 0.239 | +0.029 | +0.020 |
| 0.70 | +0.037 | +0.042 | 0.238 | +0.045 | +0.042 |
| 0.85 | +0.061 | +0.076 | 0.238 | +0.068 | +0.075 |
| 1.00 — pure persistence | +0.085 | +0.109 | 0.239 | +0.091 | +0.108 |

(bias = mean log(observed / central). Negative = the central over-predicted.) The case bias
zero-crossing is at ≈0.47, the death bias zero-crossing at ≈0.41, and the +3/+4 bias zero-crossing
for **both** metrics at ≈0.50; MAE is flat (0.238–0.241 cases, 0.305–0.308 deaths) from 0.50 all the
way to 1.00, so nothing is lost by sitting at the bias-neutral point. 0.50 is therefore the value
that makes the *longest* horizons — the ones with the least data behind them — unbiased for both
metrics simultaneously. (The death column is measured with `RHO_ADJ` already at its shipped 1.010;
the small all-horizon death residual of +0.014 is what `RHO_ADJ` could not remove without costing
interval coverage, see below.) An unshrunk trend **over**-predicts because it over-extrapolates every swing; pure persistence
**under**-predicts. It is also the direction the published rolling-origin evaluation of this
outbreak points: the naive 7-day baseline beat every model on point accuracy here, so the fitted
trend must not get full weight.

**The window set matters a little more than last round, and is reported openly**
(`numbers_windowcheck_2026-10-20.py` PART A). Six weight sets give fitted blends from ×0.991 to
×1.051 per week and **+4 cumulative case medians of 11 474 … 11 636, a spread of 1.4%**:

| growth window set | r_fit | ×/week | +1 … +4 new cases (median) | +4 cum | backtest case bias |
|---|---|---|---|---|---|
| **shipped {14,21,28 @.12; 35,42,49,56 @.16}** | +0.00172 | ×1.0121 | **479 487 489 491** | **11 532** | **+0.005** |
| prior round {10,14,21,28,42,56} | +0.00484 | ×1.0345 | 489 500 505 511 | 11 590 | +0.017 |
| short-weighted {7,10,14,21,28} | +0.00706 | ×1.0507 | 494 509 519 527 | 11 636 | +0.049 |
| long-weighted {28,35,42,49,56} | −0.00130 | ×0.9910 | 471 474 472 472 | 11 474 | −0.008 |
| equal {14,21,28,42,56} | +0.00361 | ×1.0256 | 484 494 499 503 | 11 566 | +0.011 |
| medium only {21,35,49} | +0.00076 | ×1.0053 | 477 482 483 484 | 11 512 | +0.010 |

The shipped set has the bias closest to zero of the six and sits almost exactly in the middle of the
+4 spread. The level still dominates the four-week horizon; the growth disagreement of §3.2 is real
but moves the +4 cumulative by only ±0.7%.

**Damping.** `DAMP = 0.85`/week: the drawn rate is multiplied by 0.85 each week
(`r_eff(t) = r · 0.85^((t−1)/7)`), applied symmetrically so a drawn *rebound* damps as well as a
drawn *decline*. Deceleration is applied to the **rate**, never imposed on the **level** — the
published evaluation excluded the Gompertz curve for the worst calibration of all candidates at
every horizon.

**Level.** `LEVEL_WINDOW_WEIGHTS` was moved to **Sunday-aligned windows only** this round, for the
reason in §2: with the anchor on a Sunday, the 7/14/21/28-day windows contain exactly 1/2/3/4
complete reporting weeks and carry no day-of-week residue, while the previous round's 10-day window
would have ended mid-week. Each window's mean daily rate is re-centred from its own midpoint
(W/2 days before the anchor) to the anchor at `r0`, then averaged:

| window | raw rate (cases/day) | ×exp(r0·W/2) → re-centred | weight | contribution | deaths raw |
|---|---|---|---|---|---|
| 7 d | 69.42857 | 69.63760 | 0.35 | 24.37316 | 31.5714 |
| 14 d | 67.78571 | 68.19443 | 0.30 | 20.45833 | 32.4286 |
| 21 d | 68.38095 | 69.00030 | 0.20 | 13.80006 | 32.2857 |
| 28 d | 64.96429 | 65.75000 | 0.15 | 9.86250 | 31.0714 |

```
L0 = 68.49404 cases/day      (= 479.46 cases per 7-day week)
```

i.e. **1.3% below the trailing 7-day rate** and 5.4% above the trailing 28-day rate. The weighting
leans recent because the 7-day mean increment is the published best point predictor for this
outbreak; it does not go all the way there because the 28-day window still contains the trough. PART A4 of the backtest measures the cost of that choice:

| level window set | L0 | case bias | case MAE | death bias | death MAE | +4 cum cases at this anchor |
|---|---|---|---|---|---|---|
| **shipped {7:.35, 14:.30, 21:.20, 28:.15}** | 68.49 | +0.005 | 0.241 | +0.014 | 0.305 | **11 532** |
| prior round {7:.40, 10:.25, 14:.20, 21:.15} | 69.42 | +0.006 | 0.241 | +0.013 | 0.298 | 11 557 |
| flat {7,14,21,28 @ .25} | 68.15 | +0.006 | 0.241 | +0.018 | 0.312 | 11 521 |
| long {14:.30, 21:.30, 28:.25, 42:.15} | 68.02 | +0.013 | 0.243 | +0.034 | 0.331 | 11 517 |
| {7:.50, 14:.30, 21:.20} | 69.08 | +0.003 | 0.240 | +0.009 | 0.297 | 11 548 |
| **7-day only (= the B1 baseline's level)** | 69.64 | **+0.003** | **0.237** | **+0.005** | **0.288** | 11 564 |

**Stated plainly: the pure 7-day level scores marginally better than the shipped blend on every one
of the four backtest measures**, which is the same finding the published rolling-origin evaluation of
this outbreak reported. It was not adopted because a single-week estimator has no protection against
one anomalous week, and the anchor week (486) sits at the top of the recent band — but the honest
summary is that this choice is worth about **0.3% on the +4 cumulative and ~1.7% on L0**, and a
reader who prefers the recency-weighted estimator should read the case rows about 1–2% higher and the
death rows about 0.5% lower (`rho` falls to 0.459 on a 7-day-only level, because the anchor week's
D/C ratio of 0.455 is the lowest of the last eight).

**Death level.** The death central path is set **directly**, not through a ratio of trailing totals
(`DEATH_LEVEL_MODE = "direct"`, new this round and chosen by backtest PART G2). The weighted
trailing death rate uses the *same* Sunday-aligned windows and weights as `L0`:

```
D0 = 0.35(31.5714) + 0.30(32.4286) + 0.20(32.2857) + 0.15(31.0714)
   = 11.05000 + 9.72857 + 6.45714 + 4.66071 = 31.89643 deaths/day
L0_raw (before re-centring) = 0.35(69.42857) + 0.30(67.78571) + 0.20(68.38095) + 0.15(64.96429)
                            = 68.05655 cases/day
rho_direct = 31.89643 / 68.05655 = 0.468675
rho        = 0.468675 x RHO_ADJ(1.010) = 0.473362
```

For comparison the previous rounds' ratio-of-trailing-ratios estimator would have given
`rho_ratio = 0.20(0.4547) + 0.30(0.4784) + 0.30(0.4721) + 0.20(0.4783) = 0.471766` — only 0.7%
different here, but across the whole backtest the direct form is better: death MAE **0.303 vs
0.309**, death bias **+0.029 vs +0.033** (PART G2), because it keeps the death central path exactly
equal to the weighted trailing death level instead of letting a ratio and a level drift apart.
`rho` lands between the trailing 7-day ratio (0.4547) and the trailing 14/21/28-day ratios
(0.472–0.478), and 1.8% below the cumulative reported CFR (0.4818).

`RHO_ADJ = 1.010` is the backtest-derived lag correction (PART E, in direct mode): death bias
+0.069 at 0.96, +0.049 at 0.98, +0.033 at 0.995, **+0.018 at 1.010**, −0.001 at 1.030 — but
`cov50` falls from 0.43 to 0.40 and the PIT histogram tilts further between 1.010 and 1.030, so
1.010 is taken and the residual +0.018 is left in. The previous round used
0.995. A correction **above** 1 is the right sign now because a trailing death window lags a case
level that has been climbing off the late-September trough: deaths follow cases, so the trailing
death mean under-states the death rate that the current case level implies.

### 4.2 The stochastic structure

Per path (all drawn once per path unless stated):

1. **Level** multiplier `lognormal(0, LEVEL_LOGSD = 0.075)` — the four re-centred estimators span
   65.8–69.6/day, i.e. −4.0% to +1.7% about L0, and the sampling error of a 7-day mean at ~486
   cases/week is ±4.5% under pure Poisson and ±8.6% at the measured over-dispersion
   (`K_DAY_CASES` = 27); level and trend are not separately identified over a fortnight. PART D
   confirmed that moving this over 0.050–0.100 changes coverage by ≤2 points, so it is left at the
   measured value.
2. **Growth** `r ~ r0 + GROWTH_SD · t₅`, `GROWTH_SD = 0.0215`/day, Student-t(5) tails rescaled to
   unit variance. The twelve window estimates of §3.2 span 0.0155/day in sign-crossing disagreement;
   0.0215 puts a 90% interval of about ×0.79 … ×1.27 on the weekly factor. **This is the parameter
   that governs how fast the bands open with horizon**, and the backtest raised it above what the
   window spread alone would imply because +2…+4 were otherwise under-covered.
3. **Random walk** on log-intensity, `RW_SD = 0.0145`/day — correlated drift that a single growth
   rate cannot represent. It is the structural counterpart of the staggered provincial epidemics
   (Ituri past peak but elevated, North Kivu past its mid-September peak, Haut-Uélé sustained,
   Tshopo re-igniting, **eight provinces and 66 health zones now affected, with Nord-Ubangi new**).
4. **Regime shift**, one `lognormal(0, REGIME_SHIFT_SD = 0.050)` per path shared by all four windows
   and both metrics — a persistent step in reporting or ascertainment (surveillance capacity,
   access, funding, security). Contact-tracing coverage slipping from 83.4% to ~80% is exactly the
   kind of move this represents.
5. **Window reporting shock**, one `lognormal(0, WIN_SHOCK_SD = 0.130)` per window, **shared by
   cases and deaths** (they come out of the same sitrep), drawn independently across windows. The
   weekly scatter about the fitted exponential of §3.3 supports ≈0.115 for ordinary wobble; the
   backtest needed 0.130 for the +1 90% band (PART C: at 0.120 the case `cov50` is 0.47 against
   0.50 nominal; at 0.130 it is 0.53). Lowered from the previous round's 0.140 because this round's
   `+1` window is a clean 7 days rather than a ragged 8.
6. **Missed horizon report**, `MISS_PROB = 0.05` per horizon date, 25% of misses lasting two days
   rather than one (§3.4; lowered from 0.07 as the recent gap rate fell). Missed days are picked up
   by the following window, so the mechanism re-allocates counts between windows rather than
   destroying them, and the cumulative identities hold on every path.
7. **Counting noise**: window total ~ NegBin(mean, k = `K_DAY_CASES`(27) × n_days) for cases — the
   measured daily dispersion of §3.3 aggregated over the window. Lowered from 45 because the
   measured daily scatter widened.
8. **Deaths**: `mean_d = rho_path × (case intensity lagged `DEATH_LAG_DAYS` = 1 day) × window shock
   × regime × dev^0.85`, where `dev` is the realised case count divided by its own mean, and the
   draw is NegBin given cases with `K_DAY_DEATHS = 40`. `DEATH_CASE_NOISE_SHARE = 0.85` is what
   makes deaths **track the realised noisy case count** rather than carry independent noise. `rho`
   drifts at `RHO_BETA = −0.002`/week relative with a fat-tailed slope (`RHO_SLOPE_SD = 0.010`)
   spanning both signs, plus `RHO_EPS_SD = 0.045` per-window noise (raised from 0.025 to match the
   ≈0.05 log-sd of the last eight weekly D/C ratios, §3.3), clipped to [0.25, 0.75].
   `K_DAY_DEATHS` was cut from 120 to **40** — deliberately down at the *unconditional* daily
   reading of diag G rather than at a higher conditional value — because the backtest left the death
   50% band narrow (`cov50` 0.43) at the near-Poisson setting; PART G shows that, with the direct death level, moving from
   (k = 120, `RHO_EPS_SD` 0.025) to the shipped (k = 40, `RHO_EPS_SD` 0.045) lifts death `cov50`
   from 0.41 to 0.43 and `cov90` from 0.88 to 0.90, with the death bias moving only +0.015 → +0.018.
   (PART G runs at 8 000 paths per origin; the 20 000-path PART B figure for the shipped set is
   `cov50` 0.45.) The same table shows the ratio-based death level is worse at every setting:
   MAE 0.310–0.312 against 0.304–0.305, and `cov50` 0.38–0.41 against 0.41–0.45.
9. **Bulk reclassification hazard** `0.0042`/day (one event in 158 days, discounted because 88
   dump-free days have followed and the suspected-case pipeline has shrunk), median size 250 extra
   cases, log-sd 0.55, with 60% of them deaths — the 2026-07-22 step's own within-step ratio was
   236/369 = 0.640.

### 4.3 Dependence between horizons

The four intervals are **not independent**. Each path draws one level multiplier, one regime shift,
one growth rate and one continuous random walk, and the growth rate persists (damped) across all
four weeks, so a path that runs high at +1 tends to run high at +2…+4. Measured on the shipped
simulation (`numbers_trace_2026-10-20.py` §2), the Spearman rank correlation of `new` cases between
horizons is

```
        +1      +2      +3      +4
 +1   1.000   0.365   0.394   0.397
 +2   0.365   1.000   0.614   0.652
 +3   0.394   0.614   1.000   0.738
 +4   0.397   0.652   0.738   1.000
```

+1 is the least correlated with the rest because the independent window shock (0.130) dominates over
seven days while the persistent growth rate has barely had time to act; by +3/+4 the compounding
growth term dominates and the correlation rises to 0.74. Within a window, cases and deaths are
correlated (Spearman) **0.81 → 0.94** across +1 → +4, because they share the window shock and deaths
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
What exists in DRC is a **compassionate-use programme for health and frontline workers — 7 775
people as of 2026-10-07** — plus 848 under the BRAVO research protocol, **which is suspended for
supply shortages**; candidate-vaccine Phase Ib trials began in **Uganda**, not DRC, on 2026-10-06/07.
A targeted occupational programme of that size, with its research arm suspended, cannot bend a
national reported curve running at ~486 confirmed cases/week within four weeks, and a Phase Ib trial
in another country cannot either. **No pharmaceutical step-change is modelled, and none is assumed
to be missing.** If the BRAVO protocol resumes at scale inside the window the effect would still
fall mostly outside it, because reported confirmed counts lag any transmission change.

*Non-pharmaceutical.* Case finding, isolation, contact tracing and safe burial are already running,
and their net effect is **already visible in the fitted decline** — the ×0.966–0.981/week of §3.2
over 42–70 days *is* the observed net response effect, and the five-week plateau is what it currently
amounts to. Adding a further effect on top would double-count the same signal. Two population-level
items point the other way and are carried as spread, not as a median: contact-tracing coverage has
slipped from **83.4% (DON618, 2026-09-25) to ~80% (ECDC, 2026-10-19)**, and the outbreak reached an
**eighth province (Nord-Ubangi)** with 66 health zones now affected. The possibility of a further
step gain — or of a loss through the insecurity, access and funding constraints WHO flags — is
carried in the growth distribution's spread and in `REGIME_SHIFT_SD`. **No turning point is imposed
in either direction;** the series shows a step down in late September followed by five flat weeks,
not a break.

---

## 6. Calibration, and the prior rounds scored

### 6.1 Rolling-origin backtest (`numbers_backtest_2026-10-20.py`)

The **identical** estimator and simulator are replayed at 16 historical pseudo forecast dates (every
Tuesday 2026-06-30 → 2026-10-13). At each origin the series is truncated at **origin − 2 days**,
because at real forecast time the feed lags the forecast date; with Tuesday origins that lag
reproduces **exactly this round's frame** — anchor on the preceding Sunday, `+1` a 7-day Sunday-to-
Sunday bridge, `+2…+4` seven-day Sunday-to-Sunday windows. Each origin re-derives its own anchor and
horizons by the shipped rules and is scored against whatever the series has since reported — 58 case
points and 58 death points, at 20 000 paths per origin (the script's `N_BT` default).

**Shipped parameter set:**

| | n | bias (mean log obs/median) | MAE (log) | cov50 | cov90 |
|---|---|---|---|---|---|
| cases, all | 58 | **+0.001** | 0.241 | **0.53** | **0.91** |
| deaths, all | 58 | **+0.019** | 0.303 | **0.45** | **0.90** |
| cases +1 / +2 / +3 / +4 | 16/15/14/13 | +0.01 / +0.01 / +0.01 / −0.03 | — | 0.56/0.60/0.43/0.54 | 0.88/0.93/0.93/0.92 |
| deaths +1 / +2 / +3 / +4 | 16/15/14/13 | +0.03 / +0.03 / +0.02 / −0.02 | — | 0.44/0.53/0.50/0.31 | 0.88/0.93/0.86/0.92 |

PIT deciles: cases `[3,8,10,6,3,6,9,2,6,5]`, deaths `[2,14,9,3,5,5,4,3,4,9]` — acceptably flat for
cases; the death histogram is mildly **bimodal** (a bulge in deciles 2–3 and another in decile 10),
meaning the death errors are "usually a small over-prediction, occasionally a large
under-prediction". That shape is inherited from mid-August, when the reported D/C ratio fell from
0.573 to 0.46 in three weeks; it is why `RHO_ADJ` is set at the coverage-preserving 1.010 rather
than the bias-zeroing 1.030.

A `REPORT_LAG = 3` replay at the shipped parameters (PART F) gives cases bias −0.015 / MAE 0.263 /
cov50 0.48 / cov90 0.91 and deaths bias +0.005 / MAE 0.319 / cov50 0.36 / cov90 0.90. The 90% bands
hold up and the central bias barely moves; the death 50% band is narrower than nominal under that
frame, which is one more reason the death side is described as the weaker half of this forecast.

**How the widths were reached.** PART C sweeps `GROWTH_SD` × `WIN_SHOCK_SD` over a 4×4 grid. The
shortfall splits into a **horizon-flat** part, fixed by `WIN_SHOCK_SD` — at `GROWTH_SD` = 0.014,
raising it 0.070 → 0.130 lifts case `cov90` from 0.84 to 0.90 — and a **compounding** part, fixed by
`GROWTH_SD` — at `WIN_SHOCK_SD` = 0.130, raising it 0.014 → 0.024 lifts case `cov50` from 0.41 to
0.53. Pushing further (`GROWTH_SD` 0.025 with `WIN_SHOCK_SD` 0.145) drove
case `cov50` to 0.59 and `cov90` to 0.93, i.e. over-wide, so it was not taken. `LEVEL_LOGSD` and
`REGIME_SHIFT_SD` were swept over 2× ranges (PART D): case coverage moves within 0.50–0.53 / 0.91–0.93
and death coverage within 0.41–0.45 / 0.88–0.90 across the whole 3×3 grid, so both keep their
measured values.

### 6.2 The baselines this forecast has to beat (`numbers_backtest_2026-10-20.py` PART A2)

Three series-only baselines were built and replayed over the **same 16 origins and the same 58
points** as the model, with the `+1` window scaled to the bridging-interval length in every case:

| baseline | case bias | case MAE | case bias +3/+4 | death bias | death MAE |
|---|---|---|---|---|---|
| **B1** last 7-day total held flat | +0.068 | **0.239** | +0.091 | +0.076 | **0.288** |
| **B2** growth of the last two weekly totals continued | −0.064 | 0.504 | −0.099 | −0.100 | 0.557 |
| **B3** 8-week log-linear weekly trend continued | −0.137 | 0.268 | −0.224 | −0.344 | 0.413 |
| **MODEL (shipped)** | **+0.005** | 0.241 | **−0.003** | **+0.014** | 0.305 |

Read honestly:

- **B2 is hopeless** (MAE 0.50–0.56): a two-week ratio is almost pure noise in this series and
  extrapolating it four weeks is destructive. It is beaten by a factor of two on MAE.
- **B3 is badly biased** (−0.14 cases, −0.34 deaths, and −0.22/−0.55 at +3/+4): the 8-week trend
  keeps projecting a decline that has not materialised for five weeks. Beaten on both bias and MAE.
- **B1 is genuinely hard to beat on point accuracy** — as the published rolling-origin evaluation of
  this outbreak also found. The model ties it on case MAE (0.241 vs 0.239) and **loses to it on
  death MAE (0.305 vs 0.288)**, but carries roughly **one-fifth of its bias** (+0.005 vs +0.068 for
  cases; +0.014 vs +0.076 for deaths), and the gap widens at +3/+4 (−0.003 vs +0.091). That
  trade-off is the right one here for two reasons: a bias of +0.07 is a systematic 7% shift of the
  *whole* predictive distribution, which costs interval coverage as well as point accuracy; and
  because `cumulative` compounds four increments, a +7% per-window bias becomes a ≈7% error in the
  cumulative row at every horizon, where a symmetric MAE difference of 0.017 in log units largely
  cancels. **The death-MAE loss to B1 is a real limitation of this round's forecast and is stated
  rather than hidden**; no attempt was made to blend the two, because tuning a blend on 58
  overlapping points would be over-fitting.

At this anchor the baselines sit at (diag J): **B1** 486 / 486 / 486 / 486 new cases and 221/week
deaths (+4 cumulative 11 496 / 5 486); **B2** 510 / 536 / 562 / 590 cases and 210 / 199 / 189 / 179
deaths; **B3** 473 / 460 / 448 / 436 cases and 213 / 205 / 198 / 191 deaths. The shipped medians
(480 / 486 / 489 / 491 and 226 / 228 / 229 / 229) sit between B1 and B3 on cases and just above B1
on deaths. §7.2 gives the percentile of each.

### 6.3 The prior rounds of this task (`numbers_priorcheck_2026-10-20.py`)

Across all twelve previous rounds, **70 windows have now closed completely**. Scored against the
series on the correct window definition:

| | n | mean log(obs/median) | median ratio | MAE (log) | cov50 | cov90 |
|---|---|---|---|---|---|---|
| cases | 70 | −0.005 | 1.00 | 0.221 | 0.30 | 0.57 |
| deaths | 70 | +0.002 | 0.98 | 0.208 | 0.33 | 0.57 |

The medians have been **unbiased on average**, but the coverage figure is dominated by the first
nine rounds, which published far narrower bands (only `lo50/hi50/lo90/hi90`) — for `+1` alone, where
the recent wide-band rounds are a larger share, `cov90` is 0.92 for cases and 0.85 for deaths. Round
by round the medians still whipsaw:

| round | mean log(obs/median), closed windows | | round | mean log(obs/median) |
|---|---|---|---|---|
| 2026-07-28 | **−0.336** | | 2026-09-15 | **−0.320** |
| 2026-08-04 | +0.076 | | 2026-09-22 | −0.069 |
| 2026-08-11 | **+0.489** | | 2026-09-29 | **+0.411** |
| 2026-08-18 | −0.176 | | 2026-10-06 | +0.120 |
| 2026-08-25 | −0.084 | | 2026-10-13 | +0.083 |
| 2026-09-01 | +0.122 | | | |
| 2026-09-08 | −0.107 | | | |

**The six windows that have closed since the method was overhauled, in detail:**

| round | metric | hz | window | days | observed `new` | prior median | ratio | ≈ percentile | in 50% | in 90% |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026-10-06 | cases | +1 | 10-02 → 10-11 | 9 | 624 | 551 | 1.13 | **74** | yes | yes |
| 2026-10-06 | deaths | +1 | 10-02 → 10-11 | 9 | 301 | 265 | 1.14 | **74** | yes | yes |
| 2026-10-06 | cases | +2 | 10-11 → 10-18 | 7 | 486 | 423 | 1.15 | **69** | yes | yes |
| 2026-10-06 | deaths | +2 | 10-11 → 10-18 | 7 | 221 | 202 | 1.09 | **62** | yes | yes |
| 2026-10-13 | cases | +1 | 10-10 → 10-18 | 8 | 574 | 519 | 1.11 | **68** | yes | yes |
| 2026-10-13 | deaths | +1 | 10-10 → 10-18 | 8 | 266 | 249 | 1.07 | **61** | yes | yes |

**What the comparison says, and what changed because of it.** All six landed inside both the 50% and
the 90% bands — the intervals are working — but **all six landed above the median**, at percentiles
61–74, with ratios 1.07–1.15 and a mean log ratio of **+0.108 (×1.114)**. That is not random: the
last two rounds' central paths both carried a mild *downward* tilt into a series that was flat and
then rose. The sign of the error is the same for both metrics and at both horizons.

Changes made this round as a direct result:

1. **The central path is no longer tilted down.** The growth blend now reads ×1.0121/week before
   shrinkage and ×1.0060/week after, against the previous round's ×0.9937 and ×0.9968. That is not a
   discretionary override — it is what the same seven-window estimator produces once one more flat
   week has entered the data — but it is the mechanism by which the under-prediction is corrected,
   and it is the reason the +1 median moves from 457 (previous round's forecast for 2026-10-25) to
   **480**, and the +3 (2026-11-08) from 456 to **489**.
2. **The level estimator was moved onto Sunday-aligned windows** (7/14/21/28 instead of
   7/10/14/21). With a Sunday anchor this removes day-of-week residue entirely. It is a
   *conservative* change — it lowers L0 from 69.42 (the previous round's window set, re-estimated on
   today's data) to 68.49, and a pure 7-day level would give 69.64 — and it therefore moves the
   medians the **opposite** way from the correction in item 1. PART A4 (§4.1) shows the cost is
   ≈0.3% on the +4 cumulative, and that the 7-day-only alternative scores marginally better on every
   backtest measure; the blend is kept for robustness against a single anomalous week, and the
   trade-off is disclosed rather than buried.
3. **The death level is now estimated directly instead of through a ratio** (`DEATH_LEVEL_MODE =
   "direct"`), and **`RHO_ADJ` moved 0.995 → 1.010.** Together these raise the death medians by
   about 3% relative to the previous parameterisation and cut the backtest death bias from +0.033 to
   +0.014 — the same direction as the six observed under-predictions.
4. **The growth window set was rebalanced away from the trough-aligned windows.** The previous
   round's set {10,14,21,28,42,56} puts 60% of its weight on windows that open inside or just before
   the 2026-09-21…27 trough; on today's data it would read ×1.0345/week, which this document judges
   too hot. The shipped set spreads 64% of the weight onto 35–56 days. §4.1 gives both answers.
5. **Widths were re-tuned, not uniformly widened.** `WIN_SHOCK_SD` 0.140 → 0.130 (the `+1` window is
   a clean 7 days this round, not a ragged 8), `GROWTH_SD` 0.0220 → 0.0215, `K_DAY_CASES` 45 → 27
   (measured daily case scatter has widened), `K_DAY_DEATHS` 120 → 40 and `RHO_EPS_SD` 0.025 → 0.045
   (the death 50% band was the one that was too narrow), `MISS_PROB` 0.07 → 0.05 (fewer recent
   reporting gaps). Net effect on the `+1` `new` case band in log terms: 0.217 this round against
   0.222 last round over a window one day shorter.

---

## 7. Tracing every CSV value

### 7.1 The deterministic central path (`numbers_params_2026-10-20.json`)

`mu(t) = L0 · exp(r0 · Σ_{k≤t} 0.85^((k−1)/7))` with **L0 = 68.49404** and **r0 = +0.00085875**;
deaths are `rho · mu` lagged one day, with **rho = 0.473362**:

| horizon | days | Σ mu = central `new` cases | central `new` deaths | shipped median cases | shipped median deaths |
|---|---|---|---|---|---|
| +1 | 7 | **481.03** | **227.52** | **480** | **226** |
| +2 | 7 | **483.50** | **228.72** | **486** | **228** |
| +3 | 7 | **485.61** | **229.74** | **489** | **229** |
| +4 | 7 | **487.41** | **230.61** | **491** | **229** |

The simulated medians reproduce the deterministic path to within 0.8% for cases and 0.7% for deaths;
the small differences are the median-vs-mean shift of a right-skewed compounded distribution, the
~1% downward pull of the missed-report mechanism and the upward pull of the dump hazard, acting in
opposite directions. The central path rises by 1.3% in total across four weeks — in practical terms
it is **flat**, and §7.2 shows it sits within 1 percentile of the flat-persistence baseline at every
horizon.

Cumulative medians follow by path-wise accumulation, **not** by adding medians:
9552 + 480 = **10 032** at +1 (this identity holds at *every* quantile, by construction), then
**10 527**, **11 029**, **11 532**. Deaths: 4602 + 226 = **4828**, then **5062**, **5298**, **5535**.
The implied median deaths/cases per window is 0.471 / 0.469 / 0.468 / 0.466 — the `RHO_BETA` drift,
visible and small — and the implied cumulative reported CFR on 2026-11-15 is **0.4800**, against
0.4818 at the anchor.

Central 50% bands, which are the more useful statement than the 90%:

| | +1 (10-25) | +2 (11-01) | +3 (11-08) | +4 (11-15) |
|---|---|---|---|---|
| cases `new` 50% | 417 – 552 | 403 – 586 | 387 – 619 | 372 – 651 |
| deaths `new` 50% | 192 – 264 | 186 – 279 | 179 – 293 | 171 – 307 |
| cases `cumulative` 50% | 9 969 – 10 104 | 10 402 – 10 674 | 10 818 – 11 278 | 11 217 – 11 913 |
| deaths `cumulative` 50% | 4 794 – 4 866 | 5 000 – 5 134 | 5 198 – 5 418 | 5 387 – 5 716 |

### 7.2 Where the named scenarios fall in the shipped distribution

Each scenario carries the trailing-7-day totals at the anchor (**486 cases, 221 deaths**, both
Sunday-to-Sunday) forward at a stated weekly factor
(`numbers_windowcheck_2026-10-20.py` PARTS C–D):

| scenario | ×/week | +1 | +2 | +3 | +4 | percentiles of `new` cases | +4 cumulative cases | pctile |
|---|---|---|---|---|---|---|---|---|
| +10%/week re-acceleration | 1.100 | 535 | 588 | 647 | 712 | 70 / 75 / 79 / 81 | 12 033 | 80 |
| 14-day QP fit continues | 1.0777 | 524 | 564 | 608 | 656 | 66 / 71 / 73 / 76 | 11 904 | 75 |
| 28-day QP fit continues | 1.0762 | 523 | 563 | 606 | 652 | 66 / 70 / 73 / 75 | 11 896 | 74 |
| 4-week weekly regression | 1.0687 | 519 | 555 | 593 | 634 | 65 / 69 / 71 / 73 | 11 854 | 72 |
| 21-day QP fit continues | 1.0237 | 498 | 509 | 521 | 534 | 57 / 57 / 57 / 58 | 11 614 | 56 |
| **flat persistence (B1)** | 1.000 | 486 | 486 | 486 | 486 | 52 / 50 / 49 / 49 | 11 496 | 47 |
| **shipped median** | — | **480** | **486** | **489** | **491** | **50 / 50 / 50 / 50** | **11 532** | **50** |
| 3-week weekly regression | 0.9990 | 486 | 485 | 485 | 484 | 52 / 50 / 49 / 49 | 11 491 | 47 |
| 42-day QP fit continues | 0.9811 | 477 | 468 | 459 | 450 | 49 / 44 / 43 / 42 | 11 406 | 40 |
| 56-day QP fit continues | 0.9738 | 473 | 461 | 449 | 437 | 47 / 42 / 40 / 39 | 11 372 | 37 |
| 8-week weekly regression (B3) | 0.9730 | 473 | 460 | 448 | 436 | 47 / 42 / 40 / 38 | 11 368 | 37 |
| 10-week weekly regression | 0.9666 | 470 | 454 | 439 | 424 | 46 / 40 / 38 / 36 | 11 339 | 35 |
| 49-day QP fit continues | 0.9661 | 470 | 454 | 438 | 423 | 46 / 40 / 38 / 36 | 11 337 | 34 |
| renewed −8%/week decline | 0.920 | 447 | 411 | 378 | 348 | 37 / 27 / 23 / 21 | 11 137 | 20 |
| renewed −15%/week decline | 0.850 | 413 | 351 | 298 | 254 | 24 / 12 / 9 / 7 | 10 868 | 6 |

The death table (PART D) runs in parallel: flat persistence (221/week) is the **42nd** percentile of
the +4 cumulative-deaths distribution, the 8-week regression the **32nd**, the 28-day QP fit the
**69th**, and a renewed −8%/week decline the **16th**.

**This is the single most useful table for judging the forecast.** The shipped median sits
essentially **at flat persistence** (within 1–3 percentiles at every horizon), with a very slight
upward tilt that comes from the 14/21/28-day fits. A reader who believes the medium-run −2.5 to
−3.5%/week decline will resume should read the **34th–40th percentile** column (+4 weekly new cases
≈ 420–450, +4 cumulative ≈ 11 340–11 410); a reader who believes the trough-aligned positive fits
should read the **72nd–76th** (+4 weekly new cases ≈ 630–660, cumulative ≈ 11 850–11 900). Both are
inside the band by design.

Other probabilities from the shipped distribution (`numbers_trace_2026-10-20.py` §4):
P(+4 week is lower than the +2 week) = **0.49**; P(every one of the four weeks comes in below the
anchor week's 486) = **0.22**, P(all four above) = **0.21**; P(+4 weekly new cases < 350) = 0.21;
P(> 600) = 0.31; P(cumulative cases on 2026-11-15 > 11 000) = **0.88**, P(> 12 000) = 0.21;
P(cumulative deaths on 2026-11-15 > 5 500) = 0.56.

### 7.3 Why the bands widen the way they do

| | +1 (7 d) | +2 | +3 | +4 |
|---|---|---|---|---|
| cases `new` 90% band | 338–690 | 303–791 | 266–907 | 234–1025 |
| implied log-sd | 0.217 | 0.292 | 0.373 | 0.449 |
| as a ratio to the median | ×0.70 … ×1.44 | ×0.62 … ×1.63 | ×0.54 … ×1.85 | ×0.48 … ×2.09 |
| deaths `new` 90% band | 152–338 | 137–383 | 121–434 | 107–490 |
| implied log-sd | 0.243 | 0.312 | 0.388 | 0.463 |
| cases `cumulative` 90% band | 9 890–10 242 | 10 244–10 954 | 10 552–11 774 | 10 821–12 718 |
| implied log-sd | 0.011 | 0.020 | 0.033 | 0.049 |
| deaths `cumulative` 90% band | 4 754–4 940 | 4 924–5 274 | 5 074–5 652 | 5 204–6 088 |
| implied log-sd | 0.012 | 0.021 | 0.033 | 0.048 |

At +1 the width is dominated by the window reporting shock (0.130), the anchor-level uncertainty
(0.075) and counting noise; the growth rate has had only seven days to diverge. From +2 the
persistent growth-rate uncertainty compounds, and by +4 it dominates: the `new` band spans
×0.48 … ×2.09 of the median. That is honest for a four-week-ahead reported count on a curve whose
14-day and 49-day fits disagree by 11 percentage points per week — and it is **beyond the 21-day
maximum operational horizon that the published rolling-origin evaluation of this outbreak
recommends**, which is itself a reason the +4 band is this wide. Deaths are 3–12% wider than cases
at every horizon because the ratio carries its own slope and noise on top of the shared case spread,
and because `K_DAY_DEATHS` was cut to 40 to repair the death 50% coverage.

Cumulative bands are proportionally far tighter (+4: 10 821–12 718 around 11 532, ×0.94 … ×1.10)
because the 9 552 already banked at the anchor is certain; the uncertainty applies only to the
~1 980-case increment.

### 7.4 How to re-derive any single CSV cell

```
python3.13 reasoning/code/numbers_diag_2026-10-20.py        # the series facts of §3
python3.13 reasoning/code/numbers_priorcheck_2026-10-20.py  # §6.3
python3.13 reasoning/code/numbers_backtest_2026-10-20.py    # §4.1, §6.1, §6.2  (~6 min)
python3.13 reasoning/code/numbers_windowcheck_2026-10-20.py # §4.1 sensitivity, §7.2
python3.13 reasoning/code/numbers_forecast_2026-10-20.py    # writes the shipped CSV
python3.13 reasoning/code/numbers_trace_2026-10-20.py       # §4.3, §7.1, §7.3
python3   reasoning/code/numbers_validate_2026-10-20.py     # 1647 checks, 0 failures
```

Row `cases,new,+2` column `hi70`, for example, is the 85th percentile of
`simulate(...)["new_c"][:, 1]` under seed 20261020 with the `PARAMS` block as printed in
`numbers_params_2026-10-20.json`; nothing between the series and that number is hand-entered.

---

## 8. Key assumptions, and where the data are thin

1. **The series stays on the ≈480 cases / ≈225 deaths per week plateau it has held for five weeks,
   with a token further *rise* rather than a further fall.** This is by far the largest assumption,
   and the data genuinely disagree about it: the 14- and 28-day fits say +7.6 to +7.8%/week, the
   49-day says −3.4%/week, the three-week weekly regression says exactly flat, and the four-week
   block comparison says −4%/week. The central path takes a blend across seven windows
   (+1.2%/week) shrunk 50% toward persistence (+0.6%/week before damping). §7.2 gives the percentile
   of every alternative so a reader can substitute their own view.
2. **No turning point is imposed, in either direction.** The growth random walk and the Student-t
   growth draw let paths re-accelerate or break downward; nothing in the specification forces either.
   Essentially half the simulated paths (0.49) have a lower +4 week than +2 week.
3. **No saturating curve.** Explicitly rejected on published evidence for this outbreak.
4. **No pharmaceutical step-change within the window** — no licensed vaccine or specific treatment
   for this virus species exists; the DRC programme is an occupational compassionate-use programme
   of ~7 800 workers with its research arm suspended for supply, and candidate Phase Ib trials are
   running in Uganda. Non-pharmaceutical response effects are assumed to continue at their currently
   observed net strength, no more and no less.
5. **The reported deaths/cases ratio stays near 0.47.** Flat across every trailing window length at
   the anchor (0.455–0.484) and essentially trendless for seven weeks, though every window has
   slipped 1–3% in the last week. A small continued downward drift is carried (`RHO_BETA`); the
   slope uncertainty spans both signs. If the anchor week's low 0.455 is the start of a real
   downward move rather than weekly noise, the death medians are 2–4% high.
6. **Reporting continues at roughly the current cadence.** Two of the last fourteen days carry no
   sitrep; the model carries a 5% chance that a horizon Sunday itself is unreported, and ordinary
   wobble through the window shock. A *sustained* reporting breakdown — plausible given the
   insecurity, access and funding constraints WHO flags — is outside the modelled range and would
   push outturns below the band.
7. **The anchor row is taken at face value.** 2026-10-18 posts +97 cases, well above the local mean,
   and is the one row in the frame that no external source had yet corroborated at the cutoff (ECDC's
   2026-10-19 update stops at 2026-10-17). If that row is later revised down, the `+1` `new` figures
   are correspondingly too low and all four `cumulative` rows shift with it.

**Where the data are too thin for a defensible forecast, stated plainly:**

- **+4 is a 28-day horizon.** The published rolling-origin evaluation of this outbreak recommends 21
  days as the operational maximum. The +4 row rests on a structural argument (compounding growth
  uncertainty) plus a backtest with only **13 non-overlapping +4 observations**, not on a
  well-sampled +4 error distribution. Treat the +4 median as a centre of mass, not a point
  prediction.
- **The sign conflict between windows cannot be resolved from 148 daily totals.** Whether the
  2026-09-28 → 10-18 recovery is a genuine stall of the decline, a catch-up after the 09-21/09-27
  dip, or noise, is not identifiable from the national series alone. The forecast does not claim to
  know; it spreads the distribution across all of them, and the five-week flat stretch is the single
  most important fact it leans on.
- **The flat baseline still beats the model on death point accuracy** (MAE 0.288 vs 0.305 over 58
  rolling-origin points, §6.2). The model is kept because its bias is five times smaller, which
  matters more for the cumulative rows and for interval coverage, but this is a known weakness of
  the death side and not a solved problem.
- **No sub-national detail is in the reference series.** The provincial staggering that keeps the
  national curve flat (Ituri past peak, North Kivu past peak, Haut-Uélé sustained, Tshopo
  re-igniting, Nord-Ubangi newly affected, 66 of 178 health zones and rising) is known only from WHO
  and ECDC narrative and is represented only crudely, through the random walk and the persistence
  shrinkage. A province-level model is not possible from this file.
- **The feed is revised retrospectively.** No revision has touched the confirmed series since the
  previous round, but ECDC's "continuous review and harmonisation" warning stands, and a
  harmonisation step inside the window would move the reported counts independently of transmission.
  That risk is carried only through `REGIME_SHIFT_SD` and the bulk-reclassification hazard.

---

## 9. The shipped CSV

`forecasts/numbers/2026-10-20_full.csv` — 16 rows (2 metrics × 2 types × 4 horizons), DRC only,
header exactly as specified. Self-check (`numbers_validate_2026-10-20.py`, which re-derives the
anchor and horizons from the series without importing the model): header matches; 16 rows; all
values non-negative integers; `lo90 ≤ lo80 ≤ … ≤ median ≤ … ≤ hi90` at every row; `days_from_anchor`
= 7/14/21/28 so `new` covers the 7-day bridging interval at +1 and 7 days at +2…+4; every cumulative
quantile ≥ the anchor and non-decreasing across horizons; `+1 cumulative = anchor + +1 new` at all
19 quantiles for both metrics. **1647 checks, 0 failures.**
