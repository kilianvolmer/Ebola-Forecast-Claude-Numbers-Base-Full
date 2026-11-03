#!/usr/bin/env python3
"""Traceability dump: every number the reasoning file quotes about the shipped run.

Round 2026-11-03.  Sections:
  1 estimator arithmetic, term by term
  2 horizon dependence (Spearman rank correlations)
  3 band widths and implied log-sds
  4 tail probabilities
  5 comparison with the previous round on the shared horizon dates
  6 named scenarios and where they fall in the shipped distribution
  7 shrinkage / window sensitivity of the shipped central path

Writes reasoning/code/numbers_trace_2026-11-03.json.
"""
from __future__ import annotations
import csv, datetime, importlib.util, json, math, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = "/home/user/Ebola-Forecast-Claude-Numbers-Base-Full"
_s = importlib.util.spec_from_file_location("nm", os.path.join(HERE, "numbers_model_2026-11-03.py"))
nm = importlib.util.module_from_spec(_s); _s.loader.exec_module(nm)

FD = datetime.date(2026, 11, 3)
P = dict(nm.PARAMS)
rows = nm.load_rows(FD)
A, A_C, A_D, HZ = nm.frame(rows, FD)
est = nm.estimate(rows, A, P)
sim = nm.simulate(est, A, HZ, P)
OUT = {}

# ----------------------------------------------------------------- 1 arithmetic
g = []
for W, w in sorted(P["GROWTH_WINDOW_WEIGHTS"].items()):
    r, se = est["fits"][W]
    g.append(dict(window=W, weight=w, r=r, weekly=math.exp(7 * r),
                  t=(r / se if se else None), contribution=w * r))
lv = [dict(window=W, weight=w, raw=est["levels"][W][0],
           recentre=math.exp(est["r0"] * W / 2), recentred=est["levels"][W][1],
           contribution=w * est["levels"][W][1])
      for W, w in sorted(P["LEVEL_WINDOW_WEIGHTS"].items())]
OUT["1_estimator"] = dict(
    anchor_date=str(A), anchor_cases=A_C, anchor_deaths=A_D,
    anchor_cum_cfr=A_D / A_C,
    growth_terms=g, r_fit=est["r_fit"], r_fit_weekly=math.exp(7 * est["r_fit"]),
    persistence_weight=P["GROWTH_PERSISTENCE_WEIGHT"],
    r0=est["r0"], r0_weekly=math.exp(7 * est["r0"]),
    level_terms=lv, L0=est["L0"], L0_per_7d=est["L0"] * 7, L0_per_8d=est["L0"] * 8,
    death_level_terms=[dict(window=W, weight=w, deaths_per_day=est["dlevels"][W])
                       for W, w in sorted(P["DEATH_LEVEL_WINDOW_WEIGHTS"].items())],
    D0_raw=est["D0_raw"], L0_raw=est["L0_raw"],
    rho_short=est["rho_short"], rho_long=est["rho_long"],
    rho_shrink_long=P["RHO_SHRINK_LONG"], rho_raw=est["rho_raw"], rho=est["rho"],
    central_deaths_per_day=est["rho"] * est["L0"],
    central_deaths_per_7d=est["rho"] * est["L0"] * 7)

T = (HZ[-1] - A).days
k = np.arange(1, T + 1)
mu = est["L0"] * np.exp(est["r0"] * np.cumsum(P["DAMP"] ** ((k - 1) / 7.0)))
b = [(h - A).days for h in HZ]
st = [0] + b[:3]
OUT["1_central_path"] = [
    dict(h=f"+{i+1}", date=str(HZ[i]), days=b[i] - st[i],
         deterministic_new_cases=float(mu[st[i]:b[i]].sum()),
         deterministic_new_deaths=float(mu[st[i]:b[i]].sum() * est["rho"]),
         cases_per_day=float(mu[st[i]:b[i]].sum() / (b[i] - st[i])),
         simulated_median_cases=float(np.median(sim["new_c"][:, i])),
         simulated_median_deaths=float(np.median(sim["new_d"][:, i])),
         simulated_median_cum_cases=float(np.median(sim["cum_c"][:, i])),
         simulated_median_cum_deaths=float(np.median(sim["cum_d"][:, i])))
    for i in range(4)]
for r in OUT["1_central_path"]:
    print(f"{r['h']} {r['date']} {r['days']}d  det new {r['deterministic_new_cases']:7.2f}"
          f" / {r['deterministic_new_deaths']:7.2f}   sim med"
          f" {r['simulated_median_cases']:6.0f} / {r['simulated_median_deaths']:6.0f}"
          f"   cum {r['simulated_median_cum_cases']:7.0f} / {r['simulated_median_cum_deaths']:6.0f}")


def spearman(a, b_):
    ra = np.argsort(np.argsort(a)).astype(float)
    rb = np.argsort(np.argsort(b_)).astype(float)
    return float(np.corrcoef(ra, rb)[0, 1])


# ----------------------------------------------------------------- 2 dependence
sub = slice(0, 40000)
OUT["2_dependence"] = dict(
    new_cases=[[spearman(sim["new_c"][sub, i], sim["new_c"][sub, j]) for j in range(4)]
               for i in range(4)],
    new_deaths=[[spearman(sim["new_d"][sub, i], sim["new_d"][sub, j]) for j in range(4)]
                for i in range(4)],
    cases_vs_deaths_same_window=[spearman(sim["new_c"][sub, i], sim["new_d"][sub, i])
                                 for i in range(4)])
print("\n2 Spearman new-case corr across horizons:")
for r in OUT["2_dependence"]["new_cases"]:
    print("   ", [round(x, 3) for x in r])
print("   cases vs deaths within window:",
      [round(x, 3) for x in OUT["2_dependence"]["cases_vs_deaths_same_window"]])

# ----------------------------------------------------------------- 3 widths
OUT["3_widths"] = {}
for name, key, anchor in (("new_cases", "new_c", None), ("new_deaths", "new_d", None),
                          ("cum_cases", "cum_c", A_C), ("cum_deaths", "cum_d", A_D)):
    rowsw = []
    for i in range(4):
        q = np.percentile(sim[key][:, i], [5, 25, 50, 75, 95])
        rowsw.append(dict(h=f"+{i+1}", lo90=float(q[0]), lo50=float(q[1]),
                          median=float(q[2]), hi50=float(q[3]), hi90=float(q[4]),
                          implied_log_sd=float((math.log(q[4]) - math.log(q[0])) / 3.2897),
                          ratio_lo=float(q[0] / q[2]), ratio_hi=float(q[4] / q[2])))
    OUT["3_widths"][name] = rowsw
print("\n3 widths:")
for name, rr in OUT["3_widths"].items():
    print(f"  {name:11s}", " | ".join(
        f"{x['h']} {x['lo90']:.0f}-{x['hi90']:.0f} (sd {x['implied_log_sd']:.3f})"
        for x in rr))

# ----------------------------------------------------------------- 4 tails
nc, nd2, cc, cd = sim["new_c"], sim["new_d"], sim["cum_c"], sim["cum_d"]
anchor_week_cases = 503.0
OUT["4_probabilities"] = dict(
    p_plus4_week_below_plus2=float(np.mean(nc[:, 3] < nc[:, 1])),
    p_all_four_below_anchor_week_rate=float(np.mean(
        (nc[:, 0] / 8 < anchor_week_cases / 7) & (nc[:, 1] / 7 < anchor_week_cases / 7) &
        (nc[:, 2] / 7 < anchor_week_cases / 7) & (nc[:, 3] / 7 < anchor_week_cases / 7))),
    p_all_four_above_anchor_week_rate=float(np.mean(
        (nc[:, 0] / 8 > anchor_week_cases / 7) & (nc[:, 1] / 7 > anchor_week_cases / 7) &
        (nc[:, 2] / 7 > anchor_week_cases / 7) & (nc[:, 3] / 7 > anchor_week_cases / 7))),
    p_plus4_weekly_cases_lt_350=float(np.mean(nc[:, 3] < 350)),
    p_plus4_weekly_cases_gt_650=float(np.mean(nc[:, 3] > 650)),
    p_cum_cases_gt_11500_on_plus4=float(np.mean(cc[:, 3] > 11500)),
    p_cum_cases_gt_12000_on_plus4=float(np.mean(cc[:, 3] > 12000)),
    p_cum_cases_gt_12500_on_plus4=float(np.mean(cc[:, 3] > 12500)),
    p_cum_cases_gt_13000_on_plus4=float(np.mean(cc[:, 3] > 13000)),
    p_cum_deaths_gt_5500_on_plus4=float(np.mean(cd[:, 3] > 5500)),
    p_cum_deaths_gt_6000_on_plus4=float(np.mean(cd[:, 3] > 6000)),
    p_cum_deaths_gt_6500_on_plus4=float(np.mean(cd[:, 3] > 6500)),
    p_cum_cases_cross_11000_by_plus1=float(np.mean(cc[:, 0] > 11000)),
    p_cum_cases_cross_11000_by_plus2=float(np.mean(cc[:, 1] > 11000)),
    p_implied_plus2_dc_gt_055=float(np.mean(nd2[:, 1] / np.maximum(nc[:, 1], 1) > 0.55)),
    p_implied_plus2_dc_lt_047=float(np.mean(nd2[:, 1] / np.maximum(nc[:, 1], 1) < 0.47)),
    implied_cum_cfr_on_plus4=float(np.median(cd[:, 3]) / np.median(cc[:, 3])),
    implied_median_window_dc=[float(np.median(nd2[:, i]) / np.median(nc[:, i]))
                              for i in range(4)])
print("\n4 probabilities:", json.dumps(
    {k: round(v, 3) if isinstance(v, float) else v
     for k, v in OUT["4_probabilities"].items() if not isinstance(v, list)}, indent=1))

# -------------------------------------------- 5 comparison with the previous round
prev = {}
with open(os.path.join(ROOT, "forecasts/numbers/2026-10-27_full.csv")) as f:
    for r in csv.DictReader(f):
        prev[(r["metric"], r["type"], r["horizon_date"])] = float(r["median"])
cmp_ = []
for i, h in enumerate(HZ):
    for m, key in (("cases", "cum_c"), ("deaths", "cum_d")):
        p0 = prev.get((m, "cumulative", str(h)))
        if p0:
            now = float(np.median(sim[key][:, i]))
            cmp_.append(dict(metric=m, date=str(h), prev_round_median=p0,
                             this_round_median=now, ratio=now / p0))
OUT["5_vs_previous_round"] = cmp_
print("\n5 shared horizon dates, cumulative medians vs the 2026-10-27 round:")
for c in cmp_:
    print(f"   {c['metric']:6s} {c['date']}  prev {c['prev_round_median']:7.0f}"
          f"  now {c['this_round_median']:7.0f}  ratio {c['ratio']:.4f}")

# ----------------------------------------------------------------- 6 scenarios
wlen = [(HZ[0] - A).days, 7, 7, 7]
AW_C, AW_D = 503.0, 262.0
scen = []
for label, f in (("+10%/week re-acceleration", 1.10),
                 ("4-week weekly regression", 1.0521),
                 ("42-day QP fit continues", 1.0394),
                 ("28-day QP fit continues", 1.0257),
                 ("3-week weekly regression", 1.0269),
                 ("flat persistence (B1)", 1.000),
                 ("8-week weekly regression", 0.9960),
                 ("56-day QP fit continues", 0.9931),
                 ("12-week weekly regression", 0.9769),
                 ("14-day QP fit continues", 0.8974),
                 ("renewed -8%/week decline", 0.920),
                 ("renewed -15%/week decline", 0.850)):
    cum = 0.0
    vals, pct = [], []
    for i in range(4):
        cum += wlen[i] / 7.0
        v = AW_C * (f ** cum) * wlen[i] / 7.0
        vals.append(v)
        pct.append(float((sim["new_c"][:, i] < v).mean() * 100))
    c4 = A_C + sum(vals)
    scen.append(dict(label=label, weekly=f, new_cases=[round(v) for v in vals],
                     percentiles=[round(p) for p in pct], cum4=round(c4),
                     cum4_pctile=float((sim["cum_c"][:, 3] < c4).mean() * 100)))
OUT["6_case_scenarios"] = scen
print("\n6 case scenarios (percentile of `new` cases at each horizon):")
for s in scen:
    print(f"   {s['label']:30s} x{s['weekly']:.4f}  {s['new_cases']}"
          f"  pct {s['percentiles']}  +4cum {s['cum4']} (p{s['cum4_pctile']:.0f})")

dscen = []
for label, rr in (("anchor week's 0.5209 held", 0.5209),
                  ("elevated fortnight 0.5356 (14d)", 0.5356),
                  ("rho_short 0.5275 (no shrinkage)", est["rho_short"]),
                  ("shipped rho", est["rho"]),
                  ("13-week mean", float(np.mean([0.5209, 0.5501, 0.4717, 0.5115,
                                                  0.4465, 0.5114, 0.4746, 0.5034,
                                                  0.4689, 0.5104, 0.5571, 0.5607,
                                                  0.4599]))),
                  ("42-day ratio 0.5023", est["rho_long"]),
                  ("Sep-Oct low 0.4700", 0.47)):
    vals = [float(np.median(sim["new_c"][:, i])) * rr for i in range(4)]
    pct = [float((sim["new_d"][:, i] < vals[i]).mean() * 100) for i in range(4)]
    dscen.append(dict(label=label, ratio=rr, new_deaths=[round(v) for v in vals],
                      percentiles=[round(p) for p in pct]))
OUT["6_death_scenarios"] = dscen
print("\n6 death-ratio scenarios (shipped case path held fixed):")
for s in dscen:
    print(f"   {s['label']:34s} {s['ratio']:.4f}  {s['new_deaths']}  pct {s['percentiles']}")

# ------------------------------------------------- 7 sensitivity of the central path
sens = {}
for label, kw in (("shipped", {}),
                  ("persistence 0.45", dict(GROWTH_PERSISTENCE_WEIGHT=0.45)),
                  ("persistence 0.70", dict(GROWTH_PERSISTENCE_WEIGHT=0.70)),
                  ("pure 7-day level", dict(LEVEL_WINDOW_WEIGHTS={7: 1.0})),
                  ("flat level {7,14,21,28}@.25",
                   dict(LEVEL_WINDOW_WEIGHTS={7: .25, 14: .25, 21: .25, 28: .25})),
                  ("shrink 0.00", dict(RHO_SHRINK_LONG=0.0)),
                  ("shrink 0.60", dict(RHO_SHRINK_LONG=0.60)),
                  ("death level {7:1.0}", dict(DEATH_LEVEL_WINDOW_WEIGHTS={7: 1.0}))):
    P2 = dict(P); P2.update(kw)
    e2 = nm.estimate(rows, A, P2)
    s2 = nm.simulate(e2, A, HZ, P2, n_paths=60_000, seed=20261103)
    sens[label] = dict(L0=e2["L0"], r0=e2["r0"], rho=e2["rho"],
                       new_cases=[float(np.median(s2["new_c"][:, i])) for i in range(4)],
                       new_deaths=[float(np.median(s2["new_d"][:, i])) for i in range(4)],
                       cum4_cases=float(np.median(s2["cum_c"][:, 3])),
                       cum4_deaths=float(np.median(s2["cum_d"][:, 3])))
OUT["7_sensitivity"] = sens
print("\n7 central-path sensitivity:")
for lab, v in sens.items():
    print(f"   {lab:28s} L0 {v['L0']:.2f} rho {v['rho']:.4f}"
          f"  cases {[round(x) for x in v['new_cases']]}"
          f"  deaths {[round(x) for x in v['new_deaths']]}"
          f"  +4cum {v['cum4_cases']:.0f}/{v['cum4_deaths']:.0f}")

p = os.path.join(HERE, "numbers_trace_2026-11-03.json")
with open(p, "w") as f:
    json.dump(OUT, f, indent=1, default=str)
print("\nwrote", p)
