#!/usr/bin/env python3
"""Traceability dump for round 2026-10-27: everything quoted in sections 4.3 and 7 of
reasoning/2026-10-27_numbers-forecast-full.md that is not already in the params JSON.

  1  the estimator arithmetic, term by term
  2  dependence between horizons (Spearman) and between metrics within a horizon
  3  band widths and implied log-sd by horizon
  4  tail probabilities
  5  comparison with the previous round's forecast for the overlapping horizons
Writes numbers_trace_2026-10-27.json.
"""
from __future__ import annotations
import csv, datetime, importlib.util, json, math, os
import numpy as np

ROOT = "/home/user/Ebola-Forecast-Claude-Numbers-Base-Full"
spec = importlib.util.spec_from_file_location("nm", os.path.join(ROOT, "reasoning/code/numbers_model_2026-10-27.py"))
M = importlib.util.module_from_spec(spec); spec.loader.exec_module(M)
OUT = os.path.join(ROOT, "reasoning/code/numbers_trace_2026-10-27.json")

FD = datetime.date(2026, 10, 27)
P = dict(M.PARAMS)
obs = M.load_series(FD)
ad, A_C, A_D, hz = M.frame(obs, FD)
days = [(h - ad).days for h in hz]
est = M.estimate(obs, ad, P)
R = {}

print("1  ESTIMATOR ARITHMETIC")
print("   growth blend r_fit = sum_W w_W * r_W :")
tot = 0.0
R["growth_terms"] = {}
for W, w in sorted(P["GROWTH_WINDOW_WEIGHTS"].items()):
    r = est["fits"][W][0]
    tot += w * r
    R["growth_terms"][str(W)] = dict(w=w, r=r, term=w * r, weekly=math.exp(7 * r))
    print("      %2dd  w=%.2f  r=%+.6f (x%.4f/wk)  ->  %+.7f" % (W, w, r, math.exp(7 * r), w * r))
print("      ------------------------------------------------  r_fit = %+.7f/day (x%.5f/wk)"
      % (tot, math.exp(7 * tot)))
print("      r0 = (1 - %.2f) * r_fit = %+.7f/day (x%.5f/wk)"
      % (P["GROWTH_PERSISTENCE_WEIGHT"], est["r0"], math.exp(7 * est["r0"])))
R["r_fit"] = est["r_fit"]; R["r0"] = est["r0"]

print("\n   level L0 = sum_W w_W * (trailing mean) * exp(r0 * W/2):")
acc = 0.0
R["level_terms"] = {}
for W, w in sorted(P["LEVEL_WINDOW_WEIGHTS"].items()):
    raw, rec = est["levels"][W]
    acc += w * rec
    R["level_terms"][str(W)] = dict(w=w, raw=raw, recentred=rec, term=w * rec)
    print("      %2dd  raw %7.5f  x exp(%.7f*%.1f)=%7.5f  w=%.2f  ->  %8.5f"
          % (W, raw, est["r0"], W / 2, rec, w, w * rec))
print("      ------------------------------------------------  L0 = %.5f cases/day = %.2f per 7 d"
      % (acc, acc * 7))
R["L0"] = est["L0"]

print("\n   death ratio:")
print("      rho_short  = trailing 7-day deaths/cases       = %.6f" % est["rho_short"])
print("      rho_long   = trailing %d-day deaths/cases      = %.6f" % (P["RHO_LONG_WINDOW"], est["rho_long"]))
print("      rho_raw    = (1-%.2f)*%.6f + %.2f*%.6f      = %.6f"
      % (P["RHO_SHRINK_LONG"], est["rho_short"], P["RHO_SHRINK_LONG"], est["rho_long"], est["rho_raw"]))
print("      rho        = rho_raw * RHO_ADJ(%.3f)           = %.6f" % (P["RHO_ADJ"], est["rho"]))
print("      central death level = rho * L0 = %.5f/day = %.2f per 7 d"
      % (est["rho"] * est["L0"], est["rho"] * est["L0"] * 7))
R["rho"] = dict(short=est["rho_short"], long=est["rho_long"], raw=est["rho_raw"], final=est["rho"],
                ratio_estimator=est["rho_ratio"], weekly_deaths=est["rho"] * est["L0"] * 7)

sim = M.simulate(est, ad, hz, P)

print("\n2  DEPENDENCE BETWEEN HORIZONS")


def spear(a, b):
    ra = np.argsort(np.argsort(a)); rb = np.argsort(np.argsort(b))
    return float(np.corrcoef(ra, rb)[0, 1])


S = [[spear(sim["new_c"][:, i], sim["new_c"][:, j]) for j in range(4)] for i in range(4)]
R["spearman_cases"] = S
print("   new cases, Spearman:        +1     +2     +3     +4")
for i in range(4):
    print("                        +%d  %s" % (i + 1, " ".join("%6.3f" % x for x in S[i])))
R["spearman_cases_deaths"] = [spear(sim["new_c"][:, i], sim["new_d"][:, i]) for i in range(4)]
print("   cases vs deaths within a horizon: %s"
      % " ".join("%.3f" % x for x in R["spearman_cases_deaths"]))

print("\n3  BAND WIDTHS")
R["widths"] = {}
for nm, key, lab in (("cases", "new_c", "new"), ("deaths", "new_d", "new"),
                     ("cases", "cum_c", "cumulative"), ("deaths", "cum_d", "cumulative")):
    row = []
    for i in range(4):
        q = np.percentile(sim[key][:, i], [5, 25, 50, 75, 95])
        row.append(dict(lo90=float(q[0]), lo50=float(q[1]), med=float(q[2]),
                        hi50=float(q[3]), hi90=float(q[4]),
                        logsd90=float((math.log(q[4]) - math.log(q[0])) / (2 * 1.6449)),
                        ratio_lo=float(q[0] / q[2]), ratio_hi=float(q[4] / q[2])))
    R["widths"]["%s %s" % (nm, lab)] = row
    print("   %-6s %-10s 90%% bands: %s" % (nm, lab,
          "  ".join("[%.0f-%.0f]" % (r["lo90"], r["hi90"]) for r in row)))
    print("   %-6s %-10s implied log-sd: %s" % ("", "",
          "  ".join("%.3f" % r["logsd90"] for r in row)))

print("\n4  TAIL PROBABILITIES")
nc, nd, cc, cd = sim["new_c"], sim["new_d"], sim["cum_c"], sim["cum_d"]
T = {
  "P(+4 weekly new cases < +2 weekly new cases)": float((nc[:, 3] < nc[:, 1]).mean()),
  "P(all four case windows below the anchor week rate)": float(
      ((nc[:, 0] < 509 * days[0] / 7) & (nc[:, 1] < 509) & (nc[:, 2] < 509) & (nc[:, 3] < 509)).mean()),
  "P(all four case windows above it)": float(
      ((nc[:, 0] > 509 * days[0] / 7) & (nc[:, 1] > 509) & (nc[:, 2] > 509) & (nc[:, 3] > 509)).mean()),
  "P(+4 weekly new cases < 350)": float((nc[:, 3] < 350).mean()),
  "P(+4 weekly new cases > 650)": float((nc[:, 3] > 650).mean()),
  "P(cumulative cases on 2026-11-22 > 11500)": float((cc[:, 3] > 11500).mean()),
  "P(cumulative cases on 2026-11-22 > 12000)": float((cc[:, 3] > 12000).mean()),
  "P(cumulative cases on 2026-11-22 > 13000)": float((cc[:, 3] > 13000).mean()),
  "P(cumulative cases cross 11000 by 2026-11-08)": float((cc[:, 1] > 11000).mean()),
  "P(cumulative deaths on 2026-11-22 > 5500)": float((cd[:, 3] > 5500).mean()),
  "P(cumulative deaths on 2026-11-22 > 6000)": float((cd[:, 3] > 6000).mean()),
  "P(cumulative deaths cross 5000 by 2026-11-01)": float((cd[:, 0] > 5000).mean()),
  "P(+1 weekly death rate stays at or above the anchor week's 40.0/day)": float(
      (nd[:, 0] / days[0] >= 40.0).mean()),
  "P(implied +2 d/c ratio > 0.55)": float((nd[:, 1] / np.maximum(nc[:, 1], 1) > 0.55).mean()),
  "P(implied +2 d/c ratio < 0.47)": float((nd[:, 1] / np.maximum(nc[:, 1], 1) < 0.47).mean()),
}
R["tails"] = T
for k, v in T.items():
    print("   %-62s %.3f" % (k, v))

print("\n   implied median deaths/cases by horizon: %s"
      % " ".join("%.4f" % (np.median(nd[:, i]) / np.median(nc[:, i])) for i in range(4)))
R["implied_median_dc"] = [float(np.median(nd[:, i]) / np.median(nc[:, i])) for i in range(4)]
print("   implied cumulative reported CFR on 2026-11-22 (medians): %.4f"
      % (np.median(cd[:, 3]) / np.median(cc[:, 3])))
R["implied_cum_cfr"] = float(np.median(cd[:, 3]) / np.median(cc[:, 3]))

print("\n5  COMPARISON WITH THE PREVIOUS ROUND (2026-10-20) ON SHARED HORIZON DATES")
prev = {}
with open(os.path.join(ROOT, "forecasts/numbers/2026-10-20_full.csv")) as f:
    for r in csv.DictReader(f):
        prev[(r["metric"], r["type"], r["horizon_date"])] = r
cur = {}
with open(os.path.join(ROOT, "forecasts/numbers/2026-10-27_full.csv")) as f:
    for r in csv.DictReader(f):
        cur[(r["metric"], r["type"], r["horizon_date"])] = r
R["vs_prev"] = []
for k in sorted(set(prev) & set(cur)):
    a, b = float(prev[k]["median"]), float(cur[k]["median"])
    R["vs_prev"].append(dict(key=list(k), prev=a, now=b, ratio=b / a))
    print("   %-6s %-10s %s   prev median %8.0f -> now %8.0f  (x%.3f)" % (k[0], k[1], k[2], a, b, b / a))

json.dump(R, open(OUT, "w"), indent=1, default=str)
print("\nwrote", OUT)
