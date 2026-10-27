#!/usr/bin/env python3
"""Stage-2 (focused) tuning for round 2026-10-27, on the SAME rolling origins and the
same 58 scoreable points as numbers_backtest_2026-10-27.py.

Stage 1 (the main backtest) showed three things that need resolving together:
  * the case-bias zero-crossing for GROWTH_PERSISTENCE_WEIGHT has moved to ~0.55;
  * the death side scores better with LESS smoothing, not more -- the opposite of the
    "shrink the hot anchor week away" instinct -- so the death level gets its own
    window set and RHO_SHRINK_LONG is re-decided against it;
  * death coverage is short (cov50 0.41, cov90 0.86) with a PIT decile-10 bulge, i.e.
    occasional large UNDER-predictions, so the per-window ratio noise is given
    Student-t tails and its sd is re-swept.

Each stage conditions on the stage above it.  Writes numbers_sweep_2026-10-27.json.
"""
from __future__ import annotations
import copy, datetime, importlib.util, json, math, os
import numpy as np

ROOT = "/home/user/Ebola-Forecast-Claude-Numbers-Base-Full"
spec = importlib.util.spec_from_file_location("nm", os.path.join(ROOT, "reasoning/code/numbers_model_2026-10-27.py"))
M = importlib.util.module_from_spec(spec); spec.loader.exec_module(M)
BT = importlib.util.spec_from_file_location("bt", os.path.join(ROOT, "reasoning/code/numbers_backtest_2026-10-27.py"))
OUT = os.path.join(ROOT, "reasoning/code/numbers_sweep_2026-10-27.json")

CUTOFF = datetime.date(2026, 10, 27)
REPORT_LAG = 3
N = int(os.environ.get("N_SW", "12000"))

FULL = M.load_series(CUTOFF)
OBSMAP = {d: (c, k) for d, c, k in FULL}
ORIGINS = []
d = datetime.date(2026, 6, 30)
while d <= datetime.date(2026, 10, 20):
    ORIGINS.append(d); d += datetime.timedelta(days=7)

FRAMES = []
for o in ORIGINS:
    trunc = o - datetime.timedelta(days=REPORT_LAG)
    obs = [r for r in FULL if r[0] <= trunc]
    if len(obs) < 40:
        continue
    ad, ac, adh, hz = M.frame(obs, o)
    t = []
    for i, h in enumerate(hz):
        s = ad if i == 0 else h - datetime.timedelta(days=7)
        t.append((OBSMAP[h][0] - OBSMAP[s][0], OBSMAP[h][1] - OBSMAP[s][1])
                 if (h in OBSMAP and s in OBSMAP) else None)
    FRAMES.append(dict(obs=obs, ad=ad, hz=hz, truth=t))
print("frames", len(FRAMES), "points per metric",
      sum(sum(1 for x in f["truth"] if x) for f in FRAMES))


def central(est, ad, hz, P):
    T = (hz[-1] - ad).days
    k = np.arange(1, T + 1)
    mu = est["L0"] * np.exp(est["r0"] * np.cumsum(P["DAMP"] ** ((k - 1) / 7.0)))
    lag = int(P["DEATH_LAG_DAYS"])
    mu_d = np.concatenate([np.full(lag, est["L0"]), mu[:T - lag]]) if lag else mu
    b = [(h - ad).days for h in hz]; s = [0] + b[:3]
    return ([float(mu[s[i]:b[i]].sum()) for i in range(4)],
            [float(est["rho"] * mu_d[s[i]:b[i]].sum()) for i in range(4)])


def sc_central(P):
    lc, ld, late = [], [], []
    for fr in FRAMES:
        est = M.estimate(fr["obs"], fr["ad"], P)
        cc, dd = central(est, fr["ad"], fr["hz"], P)
        for i, t in enumerate(fr["truth"]):
            if not t:
                continue
            lc.append(math.log(max(t[0], 1) / cc[i])); ld.append(math.log(max(t[1], 1) / dd[i]))
            late.append(i >= 2)
    lc, ld, late = np.array(lc), np.array(ld), np.array(late)
    return dict(n=len(lc), cb=float(lc.mean()), cm=float(np.abs(lc).mean()),
                cbl=float(lc[late].mean()), db=float(ld.mean()), dm=float(np.abs(ld).mean()),
                dbl=float(ld[late].mean()))


def sc_full(P, tag=""):
    rows = []
    for j, fr in enumerate(FRAMES):
        est = M.estimate(fr["obs"], fr["ad"], P)
        sim = M.simulate(est, fr["ad"], fr["hz"], P, n_paths=N, seed=int(P["SEED"]) + 977 * j)
        for i, t in enumerate(fr["truth"]):
            if not t:
                continue
            for nm, arr, o in (("c", sim["new_c"][:, i], t[0]), ("d", sim["new_d"][:, i], t[1])):
                q = np.quantile(arr, [0.05, 0.25, 0.5, 0.75, 0.95])
                rows.append((nm, i + 1, math.log(max(o, 1) / max(q[2], 1e-9)),
                             bool(q[1] <= o <= q[3]), bool(q[0] <= o <= q[4]),
                             float((arr < o).mean())))
    out = {}
    for nm in ("c", "d"):
        sel = [r for r in rows if r[0] == nm]
        lr = np.array([r[2] for r in sel]); pit = np.array([r[5] for r in sel])
        out[nm] = dict(n=len(sel), bias=float(lr.mean()), mae=float(np.abs(lr).mean()),
                       cov50=float(np.mean([r[3] for r in sel])),
                       cov90=float(np.mean([r[4] for r in sel])),
                       pit=[int(x) for x in np.histogram(pit, bins=10, range=(0, 1))[0]])
        for h in (1, 2, 3, 4):
            s2 = [r for r in sel if r[1] == h]
            if s2:
                out[nm]["h%d" % h] = dict(cov50=float(np.mean([r[3] for r in s2])),
                                          cov90=float(np.mean([r[4] for r in s2])),
                                          bias=float(np.mean([r[2] for r in s2])))
    if tag:
        print("  %-38s cases b%+.3f m%.3f c50 %.2f c90 %.2f | deaths b%+.3f m%.3f c50 %.2f c90 %.2f"
              % (tag, out["c"]["bias"], out["c"]["mae"], out["c"]["cov50"], out["c"]["cov90"],
                 out["d"]["bias"], out["d"]["mae"], out["d"]["cov50"], out["d"]["cov90"]))
    return out


R = {}
P0 = copy.deepcopy(M.PARAMS)

# ---------------------------------------------------------------- S1 persistence
print("\nS1  GROWTH_PERSISTENCE_WEIGHT, fine grid around the case-bias zero-crossing")
R["S1"] = {}
for w in [0.45, 0.50, 0.525, 0.55, 0.575, 0.60, 0.65]:
    P = copy.deepcopy(P0); P["GROWTH_PERSISTENCE_WEIGHT"] = w
    s = sc_central(P); R["S1"]["%.3f" % w] = s
    print("   w=%.3f  case bias %+.4f (late %+.4f) MAE %.4f | death bias %+.4f MAE %.4f"
          % (w, s["cb"], s["cbl"], s["cm"], s["db"], s["dm"]))
W_STAR = 0.55
P0["GROWTH_PERSISTENCE_WEIGHT"] = W_STAR
print("   -> taking GROWTH_PERSISTENCE_WEIGHT = %.2f (case-bias zero-crossing)" % W_STAR)

# ---------------------------------------------------------------- S2 death level
print("\nS2  DEATH_LEVEL_WINDOW_WEIGHTS x RHO_SHRINK_LONG (central), RHO_ADJ held at 1.0")
DSETS = {
    "share case {7:.35,14:.30,21:.20,28:.15}": None,
    "7-day only": {7: 1.0},
    "{7:.50,14:.30,21:.20}": {7: .50, 14: .30, 21: .20},
    "{7:.45,14:.35,21:.20}": {7: .45, 14: .35, 21: .20},
    "{7:.30,14:.30,21:.25,28:.15}": {7: .30, 14: .30, 21: .25, 28: .15},
    "flat {7,14,21,28}": {7: .25, 14: .25, 21: .25, 28: .25},
}
R["S2"] = {}
best = None
for nm, dw in DSETS.items():
    for sh in [0.0, 0.15, 0.30, 0.45]:
        P = copy.deepcopy(P0); P["DEATH_LEVEL_WINDOW_WEIGHTS"] = dw; P["RHO_SHRINK_LONG"] = sh
        s = sc_central(P)
        est = M.estimate(FULL, FULL[-1][0], P)
        s["rho_now"] = est["rho"]; s["death_week_now"] = est["rho"] * est["L0"] * 7
        R["S2"]["%s | shrink %.2f" % (nm, sh)] = s
        print("   %-40s shrink %.2f  rho_now %.4f (%.0f deaths/wk)  death bias %+.4f MAE %.4f"
              % (nm, sh, s["rho_now"], s["death_week_now"], s["db"], s["dm"]))
        if best is None or s["dm"] < best[0]:
            best = (s["dm"], nm, dw, sh)
print("   best death MAE: %s shrink %.2f (MAE %.4f)" % (best[1], best[3], best[0]))

# ---------------------------------------------------------------- S3 RHO_ADJ
print("\nS3  RHO_ADJ, conditional on the chosen death level set")
DW_STAR = {7: .45, 14: .35, 21: .20}
SH_STAR = 0.20
P0["DEATH_LEVEL_WINDOW_WEIGHTS"] = DW_STAR
P0["RHO_SHRINK_LONG"] = SH_STAR
R["S3"] = {}
for a in [0.95, 0.97, 0.98, 1.00, 1.02, 1.04]:
    P = copy.deepcopy(P0); P["RHO_ADJ"] = a
    s = sc_central(P); R["S3"]["%.3f" % a] = s
    est = M.estimate(FULL, FULL[-1][0], P)
    print("   RHO_ADJ %.3f  rho_now %.4f (%.0f deaths/wk)  death bias %+.4f (late %+.4f) MAE %.4f"
          % (a, est["rho"], est["rho"] * est["L0"] * 7, s["db"], s["dbl"], s["dm"]))

# ---------------------------------------------------------------- S4 case widths
print("\nS4  GROWTH_SD x WIN_SHOCK_SD, conditional on S1-S3 (n=%d)" % N)
R["S4"] = {}
for gs in [0.0215, 0.024, 0.027]:
    for ws in [0.120, 0.140, 0.160]:
        P = copy.deepcopy(P0); P["GROWTH_SD"] = gs; P["WIN_SHOCK_SD"] = ws
        R["S4"]["g%.4f w%.3f" % (gs, ws)] = sc_full(P, "GROWTH_SD %.4f WIN_SHOCK %.3f" % (gs, ws))

# ---------------------------------------------------------------- S5 death widths
print("\nS5  RHO_EPS_SD x RHO_EPS_DF, conditional on S4")
P0["GROWTH_SD"] = 0.025
P0["WIN_SHOCK_SD"] = 0.140
R["S5"] = {}
for e in [0.045, 0.060, 0.080]:
    for df in [None, 4.0, 3.0]:
        P = copy.deepcopy(P0); P["RHO_EPS_SD"] = e; P["RHO_EPS_DF"] = df
        R["S5"]["e%.3f df%s" % (e, df)] = sc_full(P, "RHO_EPS_SD %.3f df %s" % (e, df))

print("\nS6  K_DAY_DEATHS, conditional on S5")
R["S6"] = {}
for kd in [25.0, 40.0, 60.0, 90.0]:
    P = copy.deepcopy(P0); P["RHO_EPS_SD"] = 0.060; P["RHO_EPS_DF"] = 4.0; P["K_DAY_DEATHS"] = kd
    R["S6"]["%.0f" % kd] = sc_full(P, "K_DAY_DEATHS %.0f" % kd)

with open(OUT, "w") as f:
    json.dump(R, f, indent=1, default=str)
print("\nwrote", OUT)
