#!/usr/bin/env python3
"""Rolling-origin backtest for the DRC numbers forecast, round 2026-10-27.

Replays the IDENTICAL estimator and simulator (numbers_model_2026-10-27.py) at a set of
historical pseudo-forecast dates.  At each origin the series is truncated at
origin - REPORT_LAG days, because at real forecast time the feed lags the forecast date.

THIS ROUND'S FRAME: forecast_date is a Tuesday and the series runs to the preceding
SATURDAY, i.e. REPORT_LAG = 3.  Tuesday origins with a 3-day lag therefore reproduce the
shipped frame exactly: Saturday anchor, +1 an 8-day Saturday->Sunday bridge, +2..+4 seven-
day Sunday-to-Sunday windows.

Each origin re-derives its own anchor and horizons by the shipped rules and is scored
against whatever the series has since reported.  A window is scored only when BOTH its
endpoints are reported dates (no interpolation is used in scoring).

PARTS
  A   GROWTH_PERSISTENCE_WEIGHT sweep (central bias / MAE)
  A2  the three series-only baselines on the same origins and the same points
  A3  growth-window weight sets
  A4  level-window weight sets
  B   full predictive distribution at the shipped parameters (bias/MAE/coverage/PIT)
  C   width sweep  GROWTH_SD x WIN_SHOCK_SD
  D   width sweep  LEVEL_LOGSD x REGIME_SHIFT_SD
  E   RHO_ADJ sweep
  G   death structure: RHO_SHRINK_LONG x DEATH_LAG_DAYS, then K_DAY_DEATHS x RHO_EPS_SD
  G2  DEATH_LEVEL_MODE direct vs ratio
  F   REPORT_LAG = 2 sensitivity at the shipped parameters

Writes numbers_backtest_2026-10-27.json.
"""
from __future__ import annotations
import copy, datetime, importlib.util, json, math, os, sys
import numpy as np

ROOT = "/home/user/Ebola-Forecast-Claude-Numbers-Base-Full"
spec = importlib.util.spec_from_file_location("nm", os.path.join(ROOT, "reasoning/code/numbers_model_2026-10-27.py"))
M = importlib.util.module_from_spec(spec); spec.loader.exec_module(M)
OUT = os.path.join(ROOT, "reasoning/code/numbers_backtest_2026-10-27.json")

CUTOFF = datetime.date(2026, 10, 27)
REPORT_LAG = 3            # the shipped frame's feed lag (forecast Tue, series to Sat)
N_BT = int(os.environ.get("N_BT", "8000"))
N_BT_FULL = int(os.environ.get("N_BT_FULL", "20000"))

FULL = M.load_series(CUTOFF)
OBSMAP = {d: (c, k) for d, c, k in FULL}

# origins: every Tuesday from 2026-06-30 whose +1 window can be at least partly scored
ORIGINS = []
d = datetime.date(2026, 6, 30)
while d <= datetime.date(2026, 10, 20):
    ORIGINS.append(d)
    d += datetime.timedelta(days=7)
print("origins:", len(ORIGINS), ORIGINS[0], "->", ORIGINS[-1], " REPORT_LAG =", REPORT_LAG)


def origin_frame(origin, lag=REPORT_LAG):
    trunc = origin - datetime.timedelta(days=lag)
    obs = [r for r in FULL if r[0] <= trunc]
    if len(obs) < 40:
        return None
    ad, ac, adh, hz = M.frame(obs, origin)
    return obs, ad, ac, adh, hz


def truth(ad, hz):
    """Observed `new` per horizon; None where an endpoint is not a reported date."""
    out = []
    for i, h in enumerate(hz):
        s = ad if i == 0 else h - datetime.timedelta(days=7)
        if h in OBSMAP and s in OBSMAP:
            out.append((OBSMAP[h][0] - OBSMAP[s][0], OBSMAP[h][1] - OBSMAP[s][1]))
        else:
            out.append(None)
    return out


FRAMES = []
for o in ORIGINS:
    f = origin_frame(o)
    if f is None:
        continue
    obs, ad, ac, adh, hz = f
    FRAMES.append(dict(origin=o, obs=obs, ad=ad, ac=ac, adh=adh, hz=hz, truth=truth(ad, hz)))
n_pts = sum(sum(1 for t in fr["truth"] if t is not None) for fr in FRAMES)
print("scoreable points per metric:", n_pts)
for fr in FRAMES:
    print("   origin %s  anchor %s (%s)  +1 bridge %d d  scoreable %d"
          % (fr["origin"], fr["ad"], fr["ad"].strftime("%a"),
             (fr["hz"][0] - fr["ad"]).days, sum(1 for t in fr["truth"] if t is not None)))

R = dict(report_lag=REPORT_LAG, n_origins=len(FRAMES), n_points=n_pts,
         origins=[str(f["origin"]) for f in FRAMES],
         anchors=[str(f["ad"]) for f in FRAMES],
         bridge_days=[(f["hz"][0] - f["ad"]).days for f in FRAMES])


# ---------------------------------------------------------------- central-only scoring
def central_path(est, ad, hz, P):
    """Deterministic mu(t) integral per window -- the simulation's median backbone."""
    T = (hz[-1] - ad).days
    k = np.arange(1, T + 1)
    damp = P["DAMP"] ** ((k - 1) / 7.0)
    mu = est["L0"] * np.exp(est["r0"] * np.cumsum(damp))
    lag = int(P["DEATH_LAG_DAYS"])
    mu_d = np.concatenate([np.full(lag, est["L0"]), mu[:T - lag]]) if lag else mu
    b = [(h - ad).days for h in hz]
    s = [0] + b[:3]
    return ([float(mu[s[i]:b[i]].sum()) for i in range(4)],
            [float(est["rho"] * mu_d[s[i]:b[i]].sum()) for i in range(4)])


def score_central(P, frames=None):
    frames = frames or FRAMES
    rec = []
    for fr in frames:
        est = M.estimate(fr["obs"], fr["ad"], P)
        cc, dd = central_path(est, fr["ad"], fr["hz"], P)
        for i, t in enumerate(fr["truth"]):
            if t is None or cc[i] <= 0 or dd[i] <= 0:
                continue
            rec.append(dict(hz=i + 1,
                            lc=math.log(max(t[0], 1) / cc[i]),
                            ld=math.log(max(t[1], 1) / dd[i])))
    lc = np.array([r["lc"] for r in rec]); ld = np.array([r["ld"] for r in rec])
    late = np.array([r["hz"] >= 3 for r in rec])
    return dict(n=len(rec), case_bias=float(lc.mean()), case_mae=float(np.abs(lc).mean()),
                case_bias_late=float(lc[late].mean()), death_bias=float(ld.mean()),
                death_mae=float(np.abs(ld).mean()), death_bias_late=float(ld[late].mean()))


def score_baselines():
    acc = {b: {"c": [], "d": []} for b in ("B1", "B2", "B3")}
    late = {b: {"c": [], "d": []} for b in ("B1", "B2", "B3")}
    for fr in FRAMES:
        bl = M.baselines(fr["obs"], fr["ad"], fr["hz"])
        if bl is None:
            continue
        for b in acc:
            for i, t in enumerate(fr["truth"]):
                if t is None or bl[b]["cases"][i] <= 0 or bl[b]["deaths"][i] <= 0:
                    continue
                lc = math.log(max(t[0], 1) / bl[b]["cases"][i])
                ld = math.log(max(t[1], 1) / bl[b]["deaths"][i])
                acc[b]["c"].append(lc); acc[b]["d"].append(ld)
                if i >= 2:
                    late[b]["c"].append(lc); late[b]["d"].append(ld)
    out = {}
    for b in acc:
        c = np.array(acc[b]["c"]); d = np.array(acc[b]["d"])
        out[b] = dict(n=len(c), case_bias=float(c.mean()), case_mae=float(np.abs(c).mean()),
                      case_bias_late=float(np.mean(late[b]["c"])),
                      death_bias=float(d.mean()), death_mae=float(np.abs(d).mean()),
                      death_mae_late=float(np.mean(np.abs(late[b]["d"]))))
    return out


# ---------------------------------------------------------------- full distribution
def score_full(P, n=N_BT, frames=None, tag=""):
    frames = frames or FRAMES
    rows = []
    for j, fr in enumerate(frames):
        est = M.estimate(fr["obs"], fr["ad"], P)
        sim = M.simulate(est, fr["ad"], fr["hz"], P, n_paths=n,
                         seed=int(P["SEED"]) + 977 * j)
        for i, t in enumerate(fr["truth"]):
            if t is None:
                continue
            for name, arr, o in (("cases", sim["new_c"][:, i], t[0]),
                                 ("deaths", sim["new_d"][:, i], t[1])):
                q = np.quantile(arr, [0.05, 0.25, 0.5, 0.75, 0.95])
                rows.append(dict(hz=i + 1, metric=name, obs=o, med=float(q[2]),
                                 logr=math.log(max(o, 1) / max(q[2], 1e-9)),
                                 in50=bool(q[1] <= o <= q[3]), in90=bool(q[0] <= o <= q[4]),
                                 pit=float((arr < o).mean() + 0.5 * (arr == o).mean())))
    out = {}
    for name in ("cases", "deaths"):
        sel = [r for r in rows if r["metric"] == name]
        lr = np.array([r["logr"] for r in sel])
        pit = np.array([r["pit"] for r in sel])
        out[name] = dict(n=len(sel), bias=float(lr.mean()), mae=float(np.abs(lr).mean()),
                         cov50=float(np.mean([r["in50"] for r in sel])),
                         cov90=float(np.mean([r["in90"] for r in sel])),
                         pit_deciles=[int(x) for x in np.histogram(pit, bins=10, range=(0, 1))[0]])
        for h in (1, 2, 3, 4):
            s2 = [r for r in sel if r["hz"] == h]
            if s2:
                out[name]["h%d" % h] = dict(
                    n=len(s2), bias=float(np.mean([r["logr"] for r in s2])),
                    cov50=float(np.mean([r["in50"] for r in s2])),
                    cov90=float(np.mean([r["in90"] for r in s2])))
    if tag:
        print("   %-34s cases bias %+.3f MAE %.3f cov50 %.2f cov90 %.2f | deaths bias %+.3f MAE %.3f cov50 %.2f cov90 %.2f"
              % (tag, out["cases"]["bias"], out["cases"]["mae"], out["cases"]["cov50"], out["cases"]["cov90"],
                 out["deaths"]["bias"], out["deaths"]["mae"], out["deaths"]["cov50"], out["deaths"]["cov90"]))
    return out


P0 = copy.deepcopy(M.PARAMS)

# ---------------------------------------------------------------- PART A
print("\nPART A  GROWTH_PERSISTENCE_WEIGHT sweep (deterministic central path)")
R["A_persistence"] = {}
for w in [0.0, 0.15, 0.30, 0.40, 0.50, 0.60, 0.70, 0.85, 1.0]:
    P = copy.deepcopy(P0); P["GROWTH_PERSISTENCE_WEIGHT"] = w
    s = score_central(P); R["A_persistence"]["%.2f" % w] = s
    print("   w=%.2f  case bias %+.3f (late %+.3f) MAE %.3f | death bias %+.3f (late %+.3f) MAE %.3f"
          % (w, s["case_bias"], s["case_bias_late"], s["case_mae"],
             s["death_bias"], s["death_bias_late"], s["death_mae"]))

# ---------------------------------------------------------------- PART A2
print("\nPART A2  series-only baselines on the same origins / same points")
R["A2_baselines"] = score_baselines()
R["A2_baselines"]["MODEL_central"] = score_central(P0)
for b, s in R["A2_baselines"].items():
    print("   %-14s n=%3d case bias %+.3f MAE %.3f (late bias %+.3f) | death bias %+.3f MAE %.3f"
          % (b, s["n"], s["case_bias"], s["case_mae"], s["case_bias_late"],
             s["death_bias"], s["death_mae"]))

# ---------------------------------------------------------------- PART A3
print("\nPART A3  growth-window weight sets")
GSETS = {
    "shipped {14,21,28@.12; 35,42,49,56@.16}": P0["GROWTH_WINDOW_WEIGHTS"],
    "short {7,10,14,21,28 equal}": {7: .2, 10: .2, 14: .2, 21: .2, 28: .2},
    "long {28,35,42,49,56 equal}": {28: .2, 35: .2, 42: .2, 49: .2, 56: .2},
    "equal {14,21,28,42,56}": {14: .2, 21: .2, 28: .2, 42: .2, 56: .2},
    "medium only {21,35,49}": {21: 1/3, 35: 1/3, 49: 1/3},
    "prior round {10,14,21,28,42,56}": {10: 1/6, 14: 1/6, 21: 1/6, 28: 1/6, 42: 1/6, 56: 1/6},
}
R["A3_growth_sets"] = {}
for name, g in GSETS.items():
    P = copy.deepcopy(P0); P["GROWTH_WINDOW_WEIGHTS"] = g
    s = score_central(P)
    est = M.estimate(FULL, FULL[-1][0], P)
    s["r_fit_now"] = est["r_fit"]; s["weekly_now"] = math.exp(7 * est["r_fit"])
    s["L0_now"] = est["L0"]
    R["A3_growth_sets"][name] = s
    print("   %-40s r_fit %+.5f (x%.4f/wk)  case bias %+.3f MAE %.3f  death bias %+.3f"
          % (name, s["r_fit_now"], s["weekly_now"], s["case_bias"], s["case_mae"], s["death_bias"]))

# ---------------------------------------------------------------- PART A4
print("\nPART A4  level-window weight sets")
LSETS = {
    "shipped {7:.35,14:.30,21:.20,28:.15}": P0["LEVEL_WINDOW_WEIGHTS"],
    "7-day only": {7: 1.0},
    "flat {7,14,21,28 @.25}": {7: .25, 14: .25, 21: .25, 28: .25},
    "{7:.50,14:.30,21:.20}": {7: .50, 14: .30, 21: .20},
    "long {14:.30,21:.30,28:.25,42:.15}": {14: .30, 21: .30, 28: .25, 42: .15},
    "{7:.25,14:.30,21:.25,28:.20}": {7: .25, 14: .30, 21: .25, 28: .20},
}
R["A4_level_sets"] = {}
for name, g in LSETS.items():
    P = copy.deepcopy(P0); P["LEVEL_WINDOW_WEIGHTS"] = g
    s = score_central(P)
    est = M.estimate(FULL, FULL[-1][0], P)
    s["L0_now"] = est["L0"]; s["rho_now"] = est["rho"]
    R["A4_level_sets"][name] = s
    print("   %-40s L0 %.2f rho %.4f | case bias %+.3f MAE %.3f | death bias %+.3f MAE %.3f"
          % (name, s["L0_now"], s["rho_now"], s["case_bias"], s["case_mae"],
             s["death_bias"], s["death_mae"]))

# ---------------------------------------------------------------- PART G
print("\nPART G  death structure: RHO_SHRINK_LONG x DEATH_LAG_DAYS (central)")
R["G_rho_shrink"] = {}
for s_ in [0.0, 0.2, 0.35, 0.5, 0.65, 0.8, 1.0]:
    for lag in (0, 1, 2):
        P = copy.deepcopy(P0); P["RHO_SHRINK_LONG"] = s_; P["DEATH_LAG_DAYS"] = lag
        sc = score_central(P)
        est = M.estimate(FULL, FULL[-1][0], P)
        sc["rho_now"] = est["rho"]
        R["G_rho_shrink"]["s=%.2f lag=%d" % (s_, lag)] = sc
        print("   shrink %.2f lag %d  rho_now %.4f  death bias %+.3f (late %+.3f) MAE %.3f"
              % (s_, lag, sc["rho_now"], sc["death_bias"], sc["death_bias_late"], sc["death_mae"]))

print("\nPART G: long-window choice for rho_long")
R["G_rho_long_window"] = {}
for LW in (28, 35, 42, 49, 56):
    P = copy.deepcopy(P0); P["RHO_LONG_WINDOW"] = LW
    sc = score_central(P)
    est = M.estimate(FULL, FULL[-1][0], P)
    sc["rho_now"] = est["rho"]; sc["rho_long_now"] = est["rho_long"]
    R["G_rho_long_window"][str(LW)] = sc
    print("   LW=%2d  rho_long_now %.4f rho_now %.4f  death bias %+.3f MAE %.3f"
          % (LW, sc["rho_long_now"], sc["rho_now"], sc["death_bias"], sc["death_mae"]))

# ---------------------------------------------------------------- PART G2
print("\nPART G2  DEATH_LEVEL_MODE")
R["G2_death_mode"] = {}
for mode in ("direct", "ratio"):
    P = copy.deepcopy(P0); P["DEATH_LEVEL_MODE"] = mode
    sc = score_central(P)
    est = M.estimate(FULL, FULL[-1][0], P)
    sc["rho_now"] = est["rho"]
    R["G2_death_mode"][mode] = sc
    print("   %-7s rho_now %.4f  death bias %+.3f MAE %.3f" % (mode, sc["rho_now"], sc["death_bias"], sc["death_mae"]))

# ---------------------------------------------------------------- PART E
print("\nPART E  RHO_ADJ sweep (central)")
R["E_rho_adj"] = {}
for a in [0.96, 0.98, 1.00, 1.01, 1.03, 1.05]:
    P = copy.deepcopy(P0); P["RHO_ADJ"] = a
    sc = score_central(P); R["E_rho_adj"]["%.3f" % a] = sc
    print("   RHO_ADJ %.3f  death bias %+.3f (late %+.3f) MAE %.3f"
          % (a, sc["death_bias"], sc["death_bias_late"], sc["death_mae"]))

# ---------------------------------------------------------------- PART C
print("\nPART C  width sweep GROWTH_SD x WIN_SHOCK_SD (full distribution, n=%d)" % N_BT)
R["C_width"] = {}
for gs in [0.016, 0.0215, 0.026]:
    for ws in [0.105, 0.135, 0.160]:
        P = copy.deepcopy(P0); P["GROWTH_SD"] = gs; P["WIN_SHOCK_SD"] = ws
        R["C_width"]["g=%.4f w=%.3f" % (gs, ws)] = score_full(P, tag="GROWTH_SD %.4f WIN_SHOCK %.3f" % (gs, ws))

# ---------------------------------------------------------------- PART D
print("\nPART D  width sweep LEVEL_LOGSD x REGIME_SHIFT_SD")
R["D_width2"] = {}
for ls in [0.050, 0.075, 0.110]:
    for rs in [0.030, 0.050, 0.075]:
        P = copy.deepcopy(P0); P["LEVEL_LOGSD"] = ls; P["REGIME_SHIFT_SD"] = rs
        R["D_width2"]["l=%.3f r=%.3f" % (ls, rs)] = score_full(P, tag="LEVEL_LOGSD %.3f REGIME %.3f" % (ls, rs))

# ---------------------------------------------------------------- PART G3
print("\nPART G3  death dispersion: K_DAY_DEATHS x RHO_EPS_SD")
R["G3_death_width"] = {}
for kd in [30.0, 50.0, 90.0]:
    for re_ in [0.035, 0.055, 0.075]:
        P = copy.deepcopy(P0); P["K_DAY_DEATHS"] = kd; P["RHO_EPS_SD"] = re_
        R["G3_death_width"]["k=%.0f e=%.3f" % (kd, re_)] = score_full(P, tag="K_DAY_DEATHS %.0f RHO_EPS %.3f" % (kd, re_))

# ---------------------------------------------------------------- PART B
print("\nPART B  shipped parameters, full distribution (n=%d)" % N_BT_FULL)
R["B_shipped"] = score_full(P0, n=N_BT_FULL, tag="SHIPPED")
for name in ("cases", "deaths"):
    b = R["B_shipped"][name]
    print("   %s PIT deciles %s" % (name, b["pit_deciles"]))
    for h in (1, 2, 3, 4):
        if "h%d" % h in b:
            x = b["h%d" % h]
            print("      +%d n=%2d bias %+.3f cov50 %.2f cov90 %.2f" % (h, x["n"], x["bias"], x["cov50"], x["cov90"]))

# ---------------------------------------------------------------- PART F
print("\nPART F  REPORT_LAG = 2 sensitivity at the shipped parameters")
F2 = []
for o in ORIGINS:
    f = origin_frame(o, lag=2)
    if f is None:
        continue
    obs, ad, ac, adh, hz = f
    F2.append(dict(origin=o, obs=obs, ad=ad, ac=ac, adh=adh, hz=hz, truth=truth(ad, hz)))
R["F_lag2"] = score_full(P0, n=N_BT, frames=F2, tag="REPORT_LAG=2")
R["F_lag2_central"] = score_central(P0, frames=F2)
print("   lag2 bridge days:", [(f["hz"][0] - f["ad"]).days for f in F2])

with open(OUT, "w") as f:
    json.dump(R, f, indent=1, default=str)
print("\nwrote", OUT)
