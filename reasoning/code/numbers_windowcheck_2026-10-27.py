#!/usr/bin/env python3
"""Window-set sensitivity of the shipped central path, and the named-scenario percentile
tables quoted in the reasoning document.  Round 2026-10-27.

PART A  growth-window weight sets -> shipped medians and the +4 cumulative
PART B  level-window weight sets, and the death-level / shrinkage choice
PART C  named scenarios carried forward from the anchor week, as percentiles of the
        SHIPPED predictive distribution for new cases and the +4 cumulative
PART D  the same for deaths
Writes numbers_windowcheck_2026-10-27.json.
"""
from __future__ import annotations
import copy, datetime, importlib.util, json, math, os
import numpy as np

ROOT = "/home/user/Ebola-Forecast-Claude-Numbers-Base-Full"
spec = importlib.util.spec_from_file_location("nm", os.path.join(ROOT, "reasoning/code/numbers_model_2026-10-27.py"))
M = importlib.util.module_from_spec(spec); spec.loader.exec_module(M)
OUT = os.path.join(ROOT, "reasoning/code/numbers_windowcheck_2026-10-27.json")

FD = datetime.date(2026, 10, 27)
obs = M.load_series(FD)
ad, A_C, A_D, hz = M.frame(obs, FD)
days = [(h - ad).days for h in hz]
wl = [days[0], 7, 7, 7]
P0 = copy.deepcopy(M.PARAMS)
R = dict(anchor=str(ad), anchor_cases=A_C, anchor_deaths=A_D, window_lengths=wl)


def path_for(P):
    est = M.estimate(obs, ad, P)
    T = days[-1]
    k = np.arange(1, T + 1)
    mu = est["L0"] * np.exp(est["r0"] * np.cumsum(P["DAMP"] ** ((k - 1) / 7.0)))
    lag = int(P["DEATH_LAG_DAYS"])
    mu_d = np.concatenate([np.full(lag, est["L0"]), mu[:T - lag]]) if lag else mu
    st = [0] + days[:3]
    c = [float(mu[st[i]:days[i]].sum()) for i in range(4)]
    d = [float(est["rho"] * mu_d[st[i]:days[i]].sum()) for i in range(4)]
    return est, c, d


print("PART A  growth-window weight sets")
GSETS = {
    "shipped {14,21,28@.12; 35,42,49,56@.16}": P0["GROWTH_WINDOW_WEIGHTS"],
    "short-weighted {7,10,14,21,28}": {7: .2, 10: .2, 14: .2, 21: .2, 28: .2},
    "long-weighted {28,35,42,49,56}": {28: .2, 35: .2, 42: .2, 49: .2, 56: .2},
    "equal {14,21,28,42,56}": {14: .2, 21: .2, 28: .2, 42: .2, 56: .2},
    "medium only {21,35,49}": {21: 1/3, 35: 1/3, 49: 1/3},
    "prior round {10,14,21,28,42,56}": {10: 1/6, 14: 1/6, 21: 1/6, 28: 1/6, 42: 1/6, 56: 1/6},
}
R["A_growth_sets"] = {}
for nm, g in GSETS.items():
    P = copy.deepcopy(P0); P["GROWTH_WINDOW_WEIGHTS"] = g
    est, c, d = path_for(P)
    cum4 = A_C + sum(c)
    R["A_growth_sets"][nm] = dict(r_fit=est["r_fit"], weekly=math.exp(7 * est["r_fit"]),
                                  r0=est["r0"], new_cases=c, cum4=cum4, L0=est["L0"])
    print("   %-40s r_fit %+.5f (x%.4f/wk)  new %s  +4 cum %.0f"
          % (nm, est["r_fit"], math.exp(7 * est["r_fit"]), " ".join("%.0f" % x for x in c), cum4))

print("\nPART B  level-window / death-level sets")
LSETS = {
    "shipped {7:.35,14:.30,21:.20,28:.15}": P0["LEVEL_WINDOW_WEIGHTS"],
    "7-day only": {7: 1.0},
    "flat {7,14,21,28}": {7: .25, 14: .25, 21: .25, 28: .25},
    "{7:.50,14:.30,21:.20}": {7: .50, 14: .30, 21: .20},
    "long {14:.30,21:.30,28:.25,42:.15}": {14: .30, 21: .30, 28: .25, 42: .15},
}
R["B_level_sets"] = {}
for nm, g in LSETS.items():
    P = copy.deepcopy(P0); P["LEVEL_WINDOW_WEIGHTS"] = g
    est, c, d = path_for(P)
    R["B_level_sets"][nm] = dict(L0=est["L0"], rho=est["rho"], new_cases=c, new_deaths=d,
                                 cum4=A_C + sum(c), cum4_d=A_D + sum(d))
    print("   %-38s L0 %.3f rho %.4f  cases %s  +4 cum %.0f | deaths %s"
          % (nm, est["L0"], est["rho"], " ".join("%.0f" % x for x in c), A_C + sum(c),
             " ".join("%.0f" % x for x in d)))

print("\n   death-level shrinkage (RHO_SHRINK_LONG), shipped case level")
R["B_shrink"] = {}
for s_ in [0.0, 0.25, 0.50, 0.75, 1.0]:
    P = copy.deepcopy(P0); P["RHO_SHRINK_LONG"] = s_
    est, c, d = path_for(P)
    R["B_shrink"]["%.2f" % s_] = dict(rho=est["rho"], new_deaths=d, cum4_d=A_D + sum(d))
    print("      shrink %.2f  rho %.4f  deaths %s  +4 cum deaths %.0f"
          % (s_, est["rho"], " ".join("%.0f" % x for x in d), A_D + sum(d)))

# ---------------------------------------------------------------- scenarios
print("\nPART C/D  named scenarios as percentiles of the SHIPPED distribution")
est0 = M.estimate(obs, ad, P0)
sim = M.simulate(est0, ad, hz, P0, n_paths=200_000)
cum = M.daily_cum(obs)
last7c = cum[ad][0] - cum[ad - datetime.timedelta(days=7)][0]
last7d = cum[ad][1] - cum[ad - datetime.timedelta(days=7)][1]
print("   anchor week: %.0f cases, %.0f deaths (Sat-to-Sat)" % (last7c, last7d))
R["anchor_week"] = dict(cases=last7c, deaths=last7d)

SCEN = {
    "+10%/week re-acceleration": 1.100,
    "35-day QP fit continues": 1.0499,
    "21-day QP fit continues": 1.0389,
    "5-week weekly regression": 1.0520,
    "4-week weekly regression": 1.0293,
    "28-day QP fit continues": 1.0257,
    "42-day QP fit continues": 1.0238,
    "flat persistence (B1)": 1.000,
    "56-day QP fit continues": 0.9773,
    "8-week weekly regression (B3)": 0.9778,
    "10-week weekly regression": 0.9769,
    "renewed -8%/week decline": 0.920,
    "renewed -15%/week decline": 0.850,
}
R["C_scenarios"], R["D_scenarios"] = {}, {}
cum_c4 = sim["cum_c"][:, 3]; cum_d4 = sim["cum_d"][:, 3]


def pct_of(arr, v):
    return float((arr < v).mean() * 100)


print("\n   CASES: scenario  x/wk |  +1  +2  +3  +4 (new) | percentile of each | +4 cum | pct")
for nm, g in SCEN.items():
    wkn = [last7c * g ** (sum(wl[:i + 1]) / 7.0) * wl[i] / 7.0 for i in range(4)]
    p = [pct_of(sim["new_c"][:, i], wkn[i]) for i in range(4)]
    c4 = A_C + sum(wkn)
    R["C_scenarios"][nm] = dict(weekly=g, new=wkn, pct=p, cum4=c4, cum4_pct=pct_of(cum_c4, c4))
    print("   %-32s %.3f | %4.0f %4.0f %4.0f %4.0f | %2.0f %2.0f %2.0f %2.0f | %6.0f | %2.0f"
          % (nm, g, *wkn, *p, c4, pct_of(cum_c4, c4)))
med = [float(np.median(sim["new_c"][:, i])) for i in range(4)]
print("   %-32s   -   | %4.0f %4.0f %4.0f %4.0f | 50 50 50 50 | %6.0f | 50"
      % ("SHIPPED MEDIAN", *med, float(np.median(cum_c4))))

print("\n   DEATHS: scenario  x/wk |  +1  +2  +3  +4 (new) | percentile | +4 cum | pct")
for nm, g in SCEN.items():
    wkn = [last7d * g ** (sum(wl[:i + 1]) / 7.0) * wl[i] / 7.0 for i in range(4)]
    p = [pct_of(sim["new_d"][:, i], wkn[i]) for i in range(4)]
    d4 = A_D + sum(wkn)
    R["D_scenarios"][nm] = dict(weekly=g, new=wkn, pct=p, cum4=d4, cum4_pct=pct_of(cum_d4, d4))
    print("   %-32s %.3f | %4.0f %4.0f %4.0f %4.0f | %2.0f %2.0f %2.0f %2.0f | %6.0f | %2.0f"
          % (nm, g, *wkn, *p, d4, pct_of(cum_d4, d4)))
medd = [float(np.median(sim["new_d"][:, i])) for i in range(4)]
print("   %-32s   -   | %4.0f %4.0f %4.0f %4.0f | 50 50 50 50 | %6.0f | 50"
      % ("SHIPPED MEDIAN", *medd, float(np.median(cum_d4))))

# the d/c-ratio scenarios, which are the real death question this round
print("\n   DEATHS by assumed weekly d/c ratio, with the shipped case path")
R["D_ratio_scenarios"] = {}
for nm, rr in (("anchor week ratio 0.550 held", 0.5501),
               ("shipped rho 0.5222", est0["rho"]),
               ("13-week mean 0.5064", 0.5064),
               ("42-day ratio 0.4942", 0.494211),
               ("Sep-Oct low 0.4700", 0.470)):
    wkn = [float(np.median(sim["new_c"][:, i])) * rr for i in range(4)]
    p = [pct_of(sim["new_d"][:, i], wkn[i]) for i in range(4)]
    R["D_ratio_scenarios"][nm] = dict(ratio=rr, new=wkn, pct=p)
    print("   %-32s %.4f | %4.0f %4.0f %4.0f %4.0f | %2.0f %2.0f %2.0f %2.0f"
          % (nm, rr, *wkn, *p))

json.dump(R, open(OUT, "w"), indent=1, default=str)
print("\nwrote", OUT)
