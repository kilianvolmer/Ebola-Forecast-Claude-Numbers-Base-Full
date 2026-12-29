#!/usr/bin/env python3
"""Traceability dump for round 2026-12-29: every number quoted in sections 4 and 7 of
reasoning/2026-12-29_numbers-forecast-full.md, recomputed from the shipped model.

1  the estimator, term by term (growth blend, level blend, rho arithmetic)
2  the deterministic central path and the dependence between horizons
3  band widths and implied log-sd, per horizon, for new and cumulative
4  tail probabilities from the shipped simulation
5  comparison with the previous round on the shared horizon dates
6  named scenarios and where they fall in the shipped distribution
7  central-path sensitivity to the level estimator

Writes reasoning/code/numbers_trace_2026-12-29.json.
"""
from __future__ import annotations
import csv, datetime, importlib.util, json, math, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = "/home/user/Ebola-Forecast-Claude-Numbers-Base-Full"
_s = importlib.util.spec_from_file_location(
    "nm", os.path.join(HERE, "numbers_model_2026-12-29.py"))
nm = importlib.util.module_from_spec(_s); _s.loader.exec_module(nm)

FD = datetime.date(2026, 12, 29)
P = dict(nm.PARAMS)
rows = nm.load_rows(FD)
anchor_date, A_C, A_D, horizons = nm.frame(rows, FD)
est = nm.estimate(rows, anchor_date, P)
sim = nm.simulate(est, anchor_date, horizons, P)
OUT = {}

# -------------------------------------------------------------------- 1 estimator
terms = []
racc = wsum = 0.0
for W, w in sorted(P["GROWTH_WINDOW_WEIGHTS"].items()):
    r = est["fits"][W][0]
    terms.append(dict(window=W, weight=w, r_per_day=round(r, 7),
                      weekly=round(math.exp(7 * r), 5),
                      contribution=round(w * r, 9)))
    racc += w * r; wsum += w
lvl = []
lacc = lw = 0.0
for W, w in sorted(P["LEVEL_WINDOW_WEIGHTS"].items()):
    raw, rec = est["levels"][W]
    lvl.append(dict(window=W, raw_rate=round(raw, 5),
                    recentre_factor=round(math.exp(est["r0"] * W / 2.0), 6),
                    recentred=round(rec, 5), weight=w,
                    contribution=round(w * rec, 5)))
    lacc += w * rec; lw += w
dl = []
for W, w in sorted(P["DEATH_LEVEL_WINDOW_WEIGHTS"].items()):
    s = anchor_date - datetime.timedelta(days=W)
    cumc = nm.cum_of(nm.metric_points(rows, nm.CASES))
    cumd = nm.cum_of(nm.metric_points(rows, nm.DEATHS))
    dl.append(dict(window=W, weight=w,
                   death_rate=round(est["dlevels"][W], 5),
                   case_rate=round((cumc[anchor_date] - cumc[s]) / W, 5)))
OUT["1_estimator"] = dict(
    anchor_date=str(anchor_date), anchor_cases=A_C, anchor_deaths=A_D,
    growth_terms=terms, r_fit=round(est["r_fit"], 9),
    r_fit_weekly=round(math.exp(7 * est["r_fit"]), 5),
    growth_persistence_weight=P["GROWTH_PERSISTENCE_WEIGHT"],
    r0=round(est["r0"], 9), r0_weekly=round(math.exp(7 * est["r0"]), 5),
    level_terms=lvl, L0=round(est["L0"], 5),
    L0_per_week=round(7 * est["L0"], 3),
    L0_per_plus1_window=round((horizons[0] - anchor_date).days * est["L0"], 3),
    death_level_terms=dl,
    D0_raw=round(est["D0_raw"], 6), L0_raw=round(est["L0_raw"], 6),
    rho_short=round(est["rho_short"], 6), rho_long=round(est["rho_long"], 6),
    rho_shrink_long=P["RHO_SHRINK_LONG"], rho=round(est["rho"], 6),
    central_death_rate=round(est["rho"] * est["L0"], 5),
    central_deaths_per_week=round(7 * est["rho"] * est["L0"], 3))

# --------------------------------------------------- 2 central path + dependence
T = (horizons[-1] - anchor_date).days
k = np.arange(1, T + 1)
damp = P["DAMP"] ** ((k - 1) / 7.0)
cs = np.cumsum(damp)
mu = est["L0"] * np.exp(est["r0"] * cs)
bounds = [(h - anchor_date).days for h in horizons]
starts = [0] + bounds[:3]
det_c = [float(mu[starts[i]:bounds[i]].sum()) for i in range(4)]
OUT["2_central_path"] = dict(
    window_days=[bounds[0]] + [7, 7, 7],
    deterministic_new_cases=[round(x, 2) for x in det_c],
    deterministic_new_deaths=[round(est["rho"] * x, 2) for x in det_c],
    per_day_cases=[round(det_c[i] / ([bounds[0], 7, 7, 7][i]), 4) for i in range(4)],
    simulated_median_cases=[int(round(float(np.median(sim["new_c"][:, h]))))
                            for h in range(4)],
    simulated_median_deaths=[int(round(float(np.median(sim["new_d"][:, h]))))
                             for h in range(4)],
    simulated_median_cum_cases=[int(round(float(np.median(sim["cum_c"][:, h]))))
                                for h in range(4)],
    simulated_median_cum_deaths=[int(round(float(np.median(sim["cum_d"][:, h]))))
                                 for h in range(4)])


def spearman(a, b):
    ra = np.argsort(np.argsort(a)).astype(float)
    rb = np.argsort(np.argsort(b)).astype(float)
    return float(np.corrcoef(ra, rb)[0, 1])


sub = slice(0, 40000)
OUT["2_dependence"] = dict(
    spearman_new_cases=[[round(spearman(sim["new_c"][sub, i], sim["new_c"][sub, j]), 4)
                         for j in range(4)] for i in range(4)],
    spearman_cases_deaths_within_window=[
        round(spearman(sim["new_c"][sub, h], sim["new_d"][sub, h]), 4) for h in range(4)])

# ------------------------------------------------------------------ 3 band widths
def band(col):
    q = np.percentile(col, [5, 25, 50, 75, 95])
    return dict(lo90=int(round(q[0])), lo50=int(round(q[1])), median=int(round(q[2])),
                hi50=int(round(q[3])), hi90=int(round(q[4])),
                implied_logsd=round(float(math.log(q[4] / max(q[0], 1e-9)) / 3.2897), 4),
                ratio_lo=round(float(q[0] / q[2]), 3), ratio_hi=round(float(q[4] / q[2]), 3))


OUT["3_widths"] = {
    "new_cases": [band(sim["new_c"][:, h]) for h in range(4)],
    "new_deaths": [band(sim["new_d"][:, h]) for h in range(4)],
    "cum_cases": [band(sim["cum_c"][:, h]) for h in range(4)],
    "cum_deaths": [band(sim["cum_d"][:, h]) for h in range(4)]}

# ----------------------------------------------------------------- 4 probabilities
nc, nd, cc, cd = sim["new_c"], sim["new_d"], sim["cum_c"], sim["cum_d"]
anchor_week_cases, anchor_week_deaths = 435.0, 266.0   # week ending 2026-12-25
wl = np.array([bounds[0], 7, 7, 7], dtype=float)
rate_c = nc / wl[None, :] * 7.0
rate_d = nd / wl[None, :] * 7.0
OUT["4_probabilities"] = dict(
    anchor_week_cases=anchor_week_cases, anchor_week_deaths=anchor_week_deaths,
    p_plus4_week_below_plus2=round(float((nc[:, 3] < nc[:, 1]).mean()), 4),
    p_all_four_below_anchor_week_rate=round(
        float((rate_c < anchor_week_cases).all(axis=1).mean()), 4),
    p_all_four_above_anchor_week_rate=round(
        float((rate_c > anchor_week_cases).all(axis=1).mean()), 4),
    p_all_four_deaths_below_anchor_week=round(
        float((rate_d < anchor_week_deaths).all(axis=1).mean()), 4),
    p_plus4_weekly_cases_below_350=round(float((nc[:, 3] < 350).mean()), 4),
    p_plus4_weekly_cases_above_550=round(float((nc[:, 3] > 550).mean()), 4),
    p_cum_cases_2027_01_10_above_14500=round(float((cc[:, 3] > 14500).mean()), 4),
    p_cum_cases_2027_01_10_above_15000=round(float((cc[:, 3] > 15000).mean()), 4),
    p_cum_cases_2027_01_10_above_15500=round(float((cc[:, 3] > 15500).mean()), 4),
    p_cum_cases_2027_01_10_above_16000=round(float((cc[:, 3] > 16000).mean()), 4),
    p_cum_deaths_2027_01_10_above_7250=round(float((cd[:, 3] > 7250).mean()), 4),
    p_cum_deaths_2027_01_10_above_7500=round(float((cd[:, 3] > 7500).mean()), 4),
    p_cum_deaths_2027_01_10_above_8000=round(float((cd[:, 3] > 8000).mean()), 4),
    p_plus2_ratio_above_0_60=round(float((nd[:, 1] / np.maximum(nc[:, 1], 1) > 0.60).mean()), 4),
    p_plus2_ratio_below_0_50=round(float((nd[:, 1] / np.maximum(nc[:, 1], 1) < 0.50).mean()), 4),
    implied_median_window_ratio=[round(float(np.median(nd[:, h] / np.maximum(nc[:, h], 1))), 4)
                                 for h in range(4)],
    implied_cum_cfr_2027_01_10=round(float(np.median(cd[:, 3] / cc[:, 3])), 4),
    rho_clip_hi=[round(float(x), 5) for x in sim["rho_clip_hi"]],
    rho_clip_lo=[round(float(x), 5) for x in sim["rho_clip_lo"]],
    rho_path_q05_q50_q95=[[round(float(v), 4) for v in row] for row in sim["rho_q"]])

# --------------------------------------------- 5 comparison with the previous round
prev = {}
pp = os.path.join(ROOT, "forecasts/numbers/2026-12-22_full.csv")
with open(pp) as f:
    for row in csv.DictReader(f):
        prev[(row["metric"], row["type"], row["horizon_date"])] = float(row["median"])
cur = {}
cp = os.path.join(ROOT, "forecasts/numbers/2026-12-29_full.csv")
with open(cp) as f:
    for row in csv.DictReader(f):
        cur[(row["metric"], row["type"], row["horizon_date"])] = float(row["median"])
shared = []
for key in sorted(set(prev) & set(cur)):
    shared.append(dict(metric=key[0], type=key[1], date=key[2],
                       prev_median=prev[key], now_median=cur[key],
                       ratio=round(cur[key] / prev[key], 4)))
OUT["5_vs_previous_round"] = shared

# ------------------------------------------------------------------- 6 scenarios
scen_c, scen_d = [], []
# Every weekly factor below is COMPUTED from the live series at this anchor -- the
# interval-censored QP fits over each trailing window, and OLS on log weekly totals
# over the last k anchor-aligned weeks -- so no scenario number is hand-entered.
ivc_all = nm.intervals_of(nm.metric_points(rows, nm.CASES))


def qp_weekly(W):
    lo = anchor_date - datetime.timedelta(days=W)
    sub = [iv for iv in ivc_all if iv[1] > lo and iv[1] != nm.DUMP_END]
    f = nm.qp_growth(sub, anchor_date)
    return math.exp(7 * f[0]) if f else None


def wkreg_weekly(k):
    tot = []
    for b in range(k):
        a = anchor_date - datetime.timedelta(days=7 * (b + 1))
        z = anchor_date - datetime.timedelta(days=7 * b)
        if a not in cumc or z not in cumc:
            return None
        tot.append(cumc[z] - cumc[a])
    tot.reverse()
    x = np.arange(len(tot), dtype=float)
    bb, _ = np.polyfit(x, np.log(np.maximum(tot, 1.0)), 1)
    return float(math.exp(bb))


SCEN_C = [("+10%/week re-acceleration", 1.10),
          ("8-week weekly regression", wkreg_weekly(8)),
          ("7-week weekly regression", wkreg_weekly(7)),
          ("56-day QP fit", qp_weekly(56)),
          ("42-day QP fit", qp_weekly(42)),
          ("35-day QP fit", qp_weekly(35)),
          ("flat persistence (B1)", 1.000),
          ("anchor week at the shipped growth rate", math.exp(7 * est["r0"])),
          ("84-day QP fit", qp_weekly(84)),
          ("12-week weekly regression", wkreg_weekly(12)),
          ("28-day QP fit", qp_weekly(28)),
          ("14-day QP fit", qp_weekly(14)),
          ("21-day QP fit", qp_weekly(21)),
          ("renewed -15%/week decline", 0.850)]
SCEN_C = [(f"{lab} x{fac:.4f}", fac) for lab, fac in SCEN_C if fac is not None]
SCEN_C.sort(key=lambda t: -t[1])
for label, fac in SCEN_C:
    path, cum = [], 0.0
    for i in range(4):
        wk_index = (sum([bounds[0], 7, 7, 7][:i + 1])) / 7.0
        wkly = anchor_week_cases * fac ** wk_index
        v = wkly * ([bounds[0], 7, 7, 7][i]) / 7.0
        path.append(v); cum += v
    pct = [round(float((nc[:, h] < path[h]).mean()) * 100, 1) for h in range(4)]
    scen_c.append(dict(scenario=label, weekly_factor=round(fac, 5),
                       new_cases=[int(round(x)) for x in path],
                       pctiles=pct, cum_cases_plus4=int(round(A_C + cum)),
                       cum_pctile=round(float((cc[:, 3] < A_C + cum).mean()) * 100, 1)))
# Likewise every death:case ratio below is computed live from the series.
def trail_ratio(W):
    a = anchor_date - datetime.timedelta(days=W)
    if a not in cumc or a not in cumd:
        return None
    c = cumc[anchor_date] - cumc[a]
    return ((cumd[anchor_date] - cumd[a]) / c) if c > 0 else None


_wk = []
for b in range(13):
    a = anchor_date - datetime.timedelta(days=7 * (b + 1))
    z = anchor_date - datetime.timedelta(days=7 * b)
    if a in cumc and z in cumc and (cumc[z] - cumc[a]) > 0:
        _wk.append((cumd[z] - cumd[a]) / (cumc[z] - cumc[a]))
# the previous round's shipped rho, READ from its params file rather than typed
with open(os.path.join(HERE, "numbers_params_2026-12-22.json")) as _f:
    PREV_RHO = float(json.load(_f)["estimates"]["rho"])
SCEN_D = [("anchor week's own ratio", trail_ratio(7)),
          ("14-day trailing ratio", trail_ratio(14)),
          ("21-day trailing ratio", trail_ratio(21)),
          ("28-day trailing ratio", trail_ratio(28)),
          ("42-day trailing ratio (rho_long)", trail_ratio(42)),
          ("56-day trailing ratio", trail_ratio(56)),
          ("SHIPPED rho", est["rho"]),
          ("previous round's shipped rho", PREV_RHO),
          ("cumulative reported CFR", A_D / A_C),
          (f"mean of the last {len(_wk)} weekly ratios",
           float(np.mean(_wk)) if _wk else None)]
SCEN_D = [(f"{lab} {r:.4f}", r) for lab, r in SCEN_D if r is not None]
for label, r in SCEN_D:
    med_c = [float(np.median(nc[:, h])) for h in range(4)]
    path = [r * m for m in med_c]
    pct = [round(float((nd[:, h] < path[h]).mean()) * 100, 1) for h in range(4)]
    scen_d.append(dict(assumed_ratio=label, value=round(r, 5),
                       new_deaths=[int(round(x)) for x in path], pctiles=pct))
# the shipped median itself, for the same column (it is NOT a scenario: its level is
# the weighted trailing blend L0 (printed in block 1), which differs from the anchor
# week's own rate, which is why it does not coincide with the "flat persistence" row)
scen_c.append(dict(scenario="SHIPPED MEDIAN (level blend, not the anchor week)",
                   weekly_factor=None,
                   new_cases=[int(round(float(np.median(nc[:, h])))) for h in range(4)],
                   pctiles=[50.0, 50.0, 50.0, 50.0],
                   cum_cases_plus4=int(round(float(np.median(cc[:, 3])))),
                   cum_pctile=50.0))
OUT["6_scenarios"] = dict(cases=scen_c, deaths=scen_d)

# ------------------------------------------------- 7 central-path level sensitivity
sens = []
for label, wts in (("7-day only", {7: 1.0}),
                   ("SHIPPED {7:.35,14:.30,21:.20,28:.15} (= the DEATH-level set)",
                    dict(P["LEVEL_WINDOW_WEIGHTS"])),
                   ("round 2026-12-22 set {7:.40,.30,.20,28:.10}",
                    {7: 0.40, 14: 0.30, 21: 0.20, 28: 0.10}),
                   ("flat equal {7,14,21,28}", {7: .25, 14: .25, 21: .25, 28: .25}),
                   ("14-day only", {14: 1.0})):
    P2 = dict(P); P2["LEVEL_WINDOW_WEIGHTS"] = wts
    e2 = nm.estimate(rows, anchor_date, P2)
    s2 = nm.simulate(e2, anchor_date, horizons, P2, n_paths=60_000, seed=P["SEED"])
    sens.append(dict(level_set=label, L0=round(e2["L0"], 4),
                     new_cases=[int(round(float(np.median(s2["new_c"][:, h]))))
                                for h in range(4)],
                     cum_cases_plus4=int(round(float(np.median(s2["cum_c"][:, 3]))))))
OUT["7_level_sensitivity"] = sens

# --------------------------------- 8 PARTIAL_POST_ANCHOR: the shipped-OFF judgment call
# The metadata records INSP sitreps N226 (2026-12-26: 47 new cases / 34 new deaths) and
# N227 (2026-12-27: 59 / 26) as published.  Those two days sit inside the live `+1`
# window but are NOT in the reference series, so they are NOT used (PARAMS entry).
# This block prices the call: what the forecast would be if they WERE conditioned on.
PART_ON = dict(P, PARTIAL_POST_ANCHOR=dict(days=2, cases=106, deaths=60))
e8 = nm.estimate(rows, anchor_date, PART_ON)
s8 = nm.simulate(e8, anchor_date, horizons, PART_ON, n_paths=60_000, seed=P["SEED"])
s8off = nm.simulate(est, anchor_date, horizons, P, n_paths=60_000, seed=P["SEED"])
OUT["8_partial_post_anchor"] = dict(
    sitreps=dict(N226=dict(date="2026-12-26", new_cases=47, new_deaths=34),
                 N227=dict(date="2026-12-27", new_cases=59, new_deaths=26)),
    observed_2day=dict(cases=106, deaths=60, cases_per_day=53.0, deaths_per_day=30.0),
    trailing_7day_per_day=dict(cases=62.1429, deaths=38.0),
    OFF_medians=dict(
        new_cases=[int(round(float(np.median(s8off["new_c"][:, h])))) for h in range(4)],
        new_deaths=[int(round(float(np.median(s8off["new_d"][:, h])))) for h in range(4)],
        cum_cases=[int(round(float(np.median(s8off["cum_c"][:, h])))) for h in range(4)],
        cum_deaths=[int(round(float(np.median(s8off["cum_d"][:, h])))) for h in range(4)]),
    ON_medians=dict(
        new_cases=[int(round(float(np.median(s8["new_c"][:, h])))) for h in range(4)],
        new_deaths=[int(round(float(np.median(s8["new_d"][:, h])))) for h in range(4)],
        cum_cases=[int(round(float(np.median(s8["cum_c"][:, h])))) for h in range(4)],
        cum_deaths=[int(round(float(np.median(s8["cum_d"][:, h])))) for h in range(4)]),
    ON_plus1_band=dict(
        cases=[int(round(x)) for x in np.percentile(s8["new_c"][:, 0], [5, 50, 95])],
        deaths=[int(round(x)) for x in np.percentile(s8["new_d"][:, 0], [5, 50, 95])]),
    OFF_plus1_band=dict(
        cases=[int(round(x)) for x in np.percentile(s8off["new_c"][:, 0], [5, 50, 95])],
        deaths=[int(round(x)) for x in np.percentile(s8off["new_d"][:, 0], [5, 50, 95])]))

p = os.path.join(HERE, "numbers_trace_2026-12-29.json")
with open(p, "w") as f:
    json.dump(OUT, f, indent=1, default=str)

e1 = OUT["1_estimator"]
print("1  r_fit %+.7f (x%.5f/wk) -> r0 %+.7f (x%.5f/wk)"
      % (e1["r_fit"], e1["r_fit_weekly"], e1["r0"], e1["r0_weekly"]))
print("   L0 %.5f/day = %.2f/week = %.2f over the %d-day +1 window"
      % (e1["L0"], e1["L0_per_week"], e1["L0_per_plus1_window"], bounds[0]))
print("   rho_short %.6f  rho_long %.6f  s %.2f  -> rho %.6f ; central deaths %.2f/week"
      % (e1["rho_short"], e1["rho_long"], e1["rho_shrink_long"], e1["rho"],
         e1["central_deaths_per_week"]))
print("2  deterministic new cases", OUT["2_central_path"]["deterministic_new_cases"],
      "-> simulated medians", OUT["2_central_path"]["simulated_median_cases"])
print("   deterministic new deaths", OUT["2_central_path"]["deterministic_new_deaths"],
      "-> simulated medians", OUT["2_central_path"]["simulated_median_deaths"])
print("   per-day cases", OUT["2_central_path"]["per_day_cases"])
print("3  new-case implied log-sd",
      [b["implied_logsd"] for b in OUT["3_widths"]["new_cases"]],
      "| cum-case", [b["implied_logsd"] for b in OUT["3_widths"]["cum_cases"]])
print("   new-death implied log-sd",
      [b["implied_logsd"] for b in OUT["3_widths"]["new_deaths"]],
      "| cum-death", [b["implied_logsd"] for b in OUT["3_widths"]["cum_deaths"]])
print("4  probs", json.dumps(OUT["4_probabilities"]))
print("5  vs previous round (shared horizon dates):")
for s in shared:
    print("     %-7s %-10s %s  prev %8.0f -> now %8.0f  ratio %.4f"
          % (s["metric"], s["type"], s["date"], s["prev_median"], s["now_median"],
             s["ratio"]))
print("6  case scenarios:")
for s in scen_c:
    print("     %-36s %s  pct %s  cum+4 %d (pct %.0f)"
          % (s["scenario"], s["new_cases"], s["pctiles"], s["cum_cases_plus4"],
             s["cum_pctile"]))
print("   death scenarios:")
for s in scen_d:
    print("     %-34s %s  pct %s" % (s["assumed_ratio"], s["new_deaths"], s["pctiles"]))
print("7  level sensitivity:")
for s in sens:
    print("     %-44s L0 %.4f  %s  cum+4 %d"
          % (s["level_set"], s["L0"], s["new_cases"], s["cum_cases_plus4"]))
b = OUT["8_partial_post_anchor"]
print("8  PARTIAL_POST_ANCHOR (shipped OFF) -- N226 47/34, N227 59/26, i.e. 106 cases /")
print("   60 deaths over 2 days = 53.0 / 30.0 per day against trailing 7-day 62.14 / 38.00")
print("     OFF (SHIPPED)  new cases %s  new deaths %s" %
      (b["OFF_medians"]["new_cases"], b["OFF_medians"]["new_deaths"]))
print("     ON             new cases %s  new deaths %s" %
      (b["ON_medians"]["new_cases"], b["ON_medians"]["new_deaths"]))
print("     +1 90%% band OFF cases %s deaths %s | ON cases %s deaths %s" %
      (b["OFF_plus1_band"]["cases"], b["OFF_plus1_band"]["deaths"],
       b["ON_plus1_band"]["cases"], b["ON_plus1_band"]["deaths"]))
print("\nwrote", p)
