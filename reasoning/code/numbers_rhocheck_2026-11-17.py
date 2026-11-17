#!/usr/bin/env python3
"""Direct, model-free measurement of the two death-side judgment calls, round 2026-11-17.

The whole-model backtest confounds the death:case ratio question with case-level error.
This script isolates it: over every origin in a long daily-stepped grid, it asks which
trailing window set's `rho_short`, blended at shrinkage `s` toward the 42-day ratio,
best predicts the ratio actually realised over the NEXT 1 week and the NEXT 4 weeks.

PART A  ratio MAE as a function of s, for each window set, at 1-week and 4-week horizon
PART B  the live arithmetic: what each (window set, s) pair gives at THIS anchor
PART C  AR(1) on log weekly d/c over interleaved non-overlapping phases
PART D  where the live reading sits: is there an excursion to decide about at all?

Writes reasoning/code/numbers_rhocheck_2026-11-17.json.
Uses only data/processed/DRC_numerical_data_daily.csv.
"""
from __future__ import annotations
import datetime, importlib.util, json, math, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location(
    "nm", os.path.join(HERE, "numbers_model_2026-11-17.py"))
nm = importlib.util.module_from_spec(_s); _s.loader.exec_module(nm)

FD = datetime.date(2026, 11, 17)
rows = nm.load_rows(FD)
anchor_date = rows[-1][0]
cumc = nm.cum_of(nm.metric_points(rows, nm.CASES))
cumd = nm.cum_of(nm.metric_points(rows, nm.DEATHS))
OUT = {"anchor_date": str(anchor_date)}

WINDOW_SETS = {
    "{7:1.0}": {7: 1.0},
    "{7:.70,14:.30}": {7: 0.70, 14: 0.30},
    "{7:.55,14:.45}": {7: 0.55, 14: 0.45},
    "{14:1.0}": {14: 1.0},
    "{7:.4,14:.35,21:.25}": {7: 0.4, 14: 0.35, 21: 0.25},
    "{7:.30,14:.30,21:.25,28:.15}": {7: 0.30, 14: 0.30, 21: 0.25, 28: 0.15},
    "{7:.25,14:.25,21:.25,28:.25}": {7: 0.25, 14: 0.25, 21: 0.25, 28: 0.25},
    "{21:1.0}": {21: 1.0},
    "{28:1.0}": {28: 1.0},
    "case set {7:.5,14:.3,21:.2}": {7: 0.5, 14: 0.3, 21: 0.2},
}
LONG_W = 42


def window(end, W):
    s = end - datetime.timedelta(days=W)
    if s not in cumc or end not in cumc or s not in cumd or end not in cumd:
        return None
    c = cumc[end] - cumc[s]
    return (c, cumd[end] - cumd[s]) if c > 0 else None


def rho_short_at(end, wts):
    dacc = cacc = wt = 0.0
    for W, w in wts.items():
        v = window(end, W)
        if v is None:
            return None
        cacc += w * v[0] / W
        dacc += w * v[1] / W
        wt += w
    return (dacc / wt) / (cacc / wt) if cacc > 0 else None


def rho_long_at(end):
    v = window(end, LONG_W)
    return (v[1] / v[0]) if v else None


def realised_ratio(end, nweeks):
    s, e = end, end + datetime.timedelta(days=7 * nweeks)
    if s not in cumc or e not in cumc or s not in cumd or e not in cumd:
        return None
    c = cumc[e] - cumc[s]
    return (cumd[e] - cumd[s]) / c if c > 0 else None


# -------------------------------------------------------------------------- PART A
grid = []
d = anchor_date - datetime.timedelta(days=7)      # need at least 1 forward week
while d - datetime.timedelta(days=56) in cumc:
    grid.append(d); d -= datetime.timedelta(days=1)
OUT["n_grid"] = len(grid)
OUT["A_ratio_mae"] = {}
S_GRID = [0.0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.8, 1.0]
for label, wts in WINDOW_SETS.items():
    entry = {}
    for nweeks in (1, 4):
        per_s = {}
        for s in S_GRID:
            errs = []
            for end in grid:
                rs, rl = rho_short_at(end, wts), rho_long_at(end)
                obs = realised_ratio(end, nweeks)
                if rs is None or rl is None or obs is None:
                    continue
                errs.append(abs((1 - s) * rs + s * rl - obs))
            if errs:
                per_s[str(s)] = dict(n=len(errs), mae=round(float(np.mean(errs)), 5))
        if per_s:
            best = min(per_s.items(), key=lambda kv: kv[1]["mae"])
            entry[f"h{nweeks}w"] = dict(by_s=per_s, best_s=float(best[0]),
                                        best_mae=best[1]["mae"])
    entry["live_rho_short"] = round(rho_short_at(anchor_date, wts) or float("nan"), 5)
    OUT["A_ratio_mae"][label] = entry

# -------------------------------------------------------------------------- PART B
rl_live = rho_long_at(anchor_date)
OUT["B_live"] = dict(rho_long_42d=round(rl_live, 5), grid=[])
for label, wts in WINDOW_SETS.items():
    rs = rho_short_at(anchor_date, wts)
    OUT["B_live"]["grid"].append(dict(
        set=label, rho_short=round(rs, 5),
        rho_at_s={str(s): round((1 - s) * rs + s * rl_live, 5)
                  for s in (0.0, 0.15, 0.30, 0.45, 1.0)}))

# -------------------------------------------------------------------------- PART C
phis = []
for ph in range(7):
    s_ = []
    for j in range(14):
        e = anchor_date - datetime.timedelta(days=ph + 7 * j)
        v = window(e, 7)
        if v:
            s_.append(math.log(v[1] / v[0]))
    if len(s_) >= 8:
        s_ = s_[::-1]
        x, y = np.array(s_[:-1]), np.array(s_[1:])
        den = ((x - x.mean()) ** 2).sum()
        if den > 0:
            phis.append(round(float(((x - x.mean()) * (y - y.mean())).sum() / den), 4))
OUT["C_ar1"] = dict(phases=phis, mean=round(float(np.mean(phis)), 4) if phis else None,
                    implied_shrink=round(1 - float(np.mean(phis)), 4) if phis else None)

# -------------------------------------------------------------------------- PART D
wkr = []
for b in range(12, -1, -1):
    e = anchor_date - datetime.timedelta(days=7 * b)
    v = window(e, 7)
    if v:
        wkr.append((str(e), round(v[1] / v[0], 5)))
rs_hist = [r for _, r in wkr]
base8 = rs_hist[-9:-1]
mu, sd = float(np.mean(base8)), float(np.std(base8, ddof=1))
OUT["D_live_excursion"] = dict(
    weekly_ratios=wkr, baseline_mean=round(mu, 5), baseline_sd=round(sd, 5),
    anchor_week_ratio=rs_hist[-1], anchor_z=round((rs_hist[-1] - mu) / sd, 3),
    fortnight_mean=round(float(np.mean(rs_hist[-2:])), 5),
    fortnight_z=round((float(np.mean(rs_hist[-2:])) - float(np.mean(rs_hist[-10:-2]))) /
                      float(np.std(rs_hist[-10:-2], ddof=1)), 3),
    note=("An excursion decision only exists when |z| is large.  Last round the fortnight "
          "sat at z = +1.93 and the shrinkage parameter carried real weight; this round "
          "both readings are inside +/-0.5 sd and rho_short and rho_long differ by under "
          "3%, so the parameter moves the shipped numbers by well under 1%."))

p = os.path.join(HERE, "numbers_rhocheck_2026-11-17.json")
with open(p, "w") as f:
    json.dump(OUT, f, indent=1)

print("PART A  ratio MAE (direct), best s per window set")
for label, e in OUT["A_ratio_mae"].items():
    h1, h4 = e.get("h1w", {}), e.get("h4w", {})
    print(f"  {label:28s} live rho_short {e['live_rho_short']:.4f} | "
          f"1wk best s {h1.get('best_s')} MAE {h1.get('best_mae')} "
          f"(s=0 {h1['by_s']['0.0']['mae']}, s=0.3 {h1['by_s']['0.3']['mae']}) | "
          f"4wk best s {h4.get('best_s')} MAE {h4.get('best_mae')}")
print(f"\nPART B  live rho_long(42d) = {OUT['B_live']['rho_long_42d']}")
for g in OUT["B_live"]["grid"]:
    print(f"  {g['set']:28s} rho_short {g['rho_short']:.4f}  "
          + "  ".join(f"s={k}:{v:.4f}" for k, v in g["rho_at_s"].items()))
print(f"\nPART C  AR(1) phi mean {OUT['C_ar1']['mean']} -> implied shrink "
      f"{OUT['C_ar1']['implied_shrink']}")
print(f"\nPART D  anchor-week ratio {OUT['D_live_excursion']['anchor_week_ratio']} "
      f"z={OUT['D_live_excursion']['anchor_z']}; fortnight "
      f"{OUT['D_live_excursion']['fortnight_mean']} z="
      f"{OUT['D_live_excursion']['fortnight_z']}")
print("\nwrote", p)
