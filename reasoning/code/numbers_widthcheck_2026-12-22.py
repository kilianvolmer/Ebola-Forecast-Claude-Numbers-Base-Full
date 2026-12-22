#!/usr/bin/env python3
"""WIDTH + LEVEL STUDY -- round 2026-12-22.

THE CENTRAL QUESTION THIS ROUND IS WIDTH, AND TWO INDEPENDENT INSTRUMENTS AGREE.

  * the rolling-origin backtest in THIS round's frame (24 origins, REPORT_LAG = 4,
    Friday anchor, 9-day `+1`) reads `new` cov50 0.66 for cases and 0.59 for deaths
    against a 0.50 target, and cov90 0.96 / 0.93 against 0.90;
  * scoring the 20 shipped prior rounds against what the series has since reported
    (numbers_priorcheck_2026-12-22.json, 148 closed windows) reads cases cov50 0.70
    / cov90 0.96 and deaths cov50 0.66 / cov90 0.96.

Those are different instruments -- one re-runs today's procedure on history, the
other scores forecasts that were actually issued -- and they say the same thing.
PART C is the response: a single scalar trim on every calibratable width term.

PART A   K_DAY_CASES / K_DAY_DEATHS at the MEASURED values (diag G)
PART B   RHO_EPS_SD x RHO_SLOPE_SD -- the two death-ratio width terms
PART C   THE TRIM LADDER -- one scalar on all seven width terms at once
PART D   WIN_SHOCK_SD vs REGIME_SHIFT_SD at the trimmed scale
PART E   LEVEL_WINDOW_WEIGHTS -- the live 11.4 % case dip
PART F   the candidate shipped sets, all-origin and plateau-only

All at REPORT_LAG = 4 on Tuesday origins, which reproduces this round's frame
exactly (24 origins, Friday anchor, 9-day `+1` bridge).  "plateau" here is the
11 origins from 2026-09-29, the flat stretch itself.

Writes reasoning/code/numbers_widthcheck_2026-12-22.json.
"""
from __future__ import annotations
import datetime, importlib.util, json, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = "/home/user/Ebola-Forecast-Claude-Numbers-Base-Full"
_s = importlib.util.spec_from_file_location("nm", os.path.join(HERE, "numbers_model_2026-12-22.py"))
nm = importlib.util.module_from_spec(_s); _s.loader.exec_module(nm)

REPORT_LAG = 4
N_PATHS_BT = 30_000
FD = datetime.date(2026, 12, 22)
OUT = {}

FULL = nm.load_rows(FD)
LAST = FULL[-1][0]
REP_C = {r[0]: r[1] for r in FULL if r[1] is not None}
REP_D = {r[0]: r[2] for r in FULL if r[2] is not None}

ORIGINS, d = [], datetime.date(2026, 6, 30)
while d <= datetime.date(2026, 12, 8):
    ORIGINS.append(d); d += datetime.timedelta(days=7)
PLATEAU = [o for o in ORIGINS if o >= datetime.date(2026, 9, 29)]
print(f"{len(ORIGINS)} origins, {len(PLATEAU)} plateau, REPORT_LAG={REPORT_LAG}")


def frame_at(origin):
    rows = nm.load_rows(origin - datetime.timedelta(days=REPORT_LAG))
    if len(rows) < 40:
        return None
    a_date, ac, ad, hz = nm.frame(rows, origin)
    return rows, a_date, ac, ad, hz


def run(P, origins=None):
    recs = {k: [] for k in (("new", "cases"), ("new", "deaths"),
                            ("cum", "cases"), ("cum", "deaths"))}
    for origin in (origins or ORIGINS):
        fr = frame_at(origin)
        if fr is None:
            continue
        rows, a_date, ac, ad, hz = fr
        est = nm.estimate(rows, a_date, P)
        sim = nm.simulate(est, a_date, hz, P, n_paths=N_PATHS_BT,
                          seed=int(origin.strftime("%Y%m%d")))
        ends = [a_date] + list(hz)
        for key, rep, arr in ((("new", "cases"), REP_C, sim["new_c"]),
                              (("new", "deaths"), REP_D, sim["new_d"]),
                              (("cum", "cases"), REP_C, sim["cum_c"]),
                              (("cum", "deaths"), REP_D, sim["cum_d"])):
            for h in range(4):
                if key[0] == "new":
                    s, e = ends[h], ends[h + 1]
                    o = (rep[e] - rep[s]) if (s in rep and e in rep and e <= LAST) else None
                else:
                    e = hz[h]
                    o = rep[e] if (e in rep and e <= LAST) else None
                if o is None or o <= 0:
                    continue
                col = arr[:, h]
                med = float(np.median(col))
                lo50, hi50 = np.percentile(col, [25, 75])
                lo90, hi90 = np.percentile(col, [5, 95])
                recs[key].append(dict(
                    h=h + 1, logerr=float(np.log(o / max(med, 1e-9))),
                    in50=bool(lo50 <= o <= hi50), in90=bool(lo90 <= o <= hi90),
                    pit=float((col < o).mean())))
    out = {}
    for key, rs in recs.items():
        if not rs:
            continue
        le = np.array([r["logerr"] for r in rs])
        out["_".join(key)] = dict(
            n=len(rs), bias=round(float(le.mean()), 4),
            mae=round(float(np.abs(le).mean()), 4),
            rmse=round(float(np.sqrt((le ** 2).mean())), 4),
            cov50=round(float(np.mean([r["in50"] for r in rs])), 3),
            cov90=round(float(np.mean([r["in90"] for r in rs])), 3),
            pit_deciles=[int(x) for x in
                         np.histogram([r["pit"] for r in rs], bins=10, range=(0, 1))[0]],
            by_h={str(h): dict(
                cov50=round(float(np.mean([r["in50"] for r in rs if r["h"] == h])), 2),
                cov90=round(float(np.mean([r["in90"] for r in rs if r["h"] == h])), 2))
                for h in (1, 2, 3, 4)})
    return out


def line(tag, r):
    c, dd = r["new_cases"], r["new_deaths"]
    cc, cd = r.get("cum_cases", {}), r.get("cum_deaths", {})
    print(f"  {tag:<34} C new c50 {c['cov50']:.2f} c90 {c['cov90']:.2f} "
          f"bias {c['bias']:+.4f} MAE {c['mae']:.4f} | "
          f"D new c50 {dd['cov50']:.2f} c90 {dd['cov90']:.2f} "
          f"bias {dd['bias']:+.4f} MAE {dd['mae']:.4f} || "
          f"cum c50 {cc.get('cov50',0):.2f}/{cd.get('cov50',0):.2f} "
          f"c90 {cc.get('cov90',0):.2f}/{cd.get('cov90',0):.2f}")



BASE = dict(nm.PARAMS)

# ---------------------------------------------------------------- A counting noise
print("\nPART A  K_DAY at the MEASURED values (diag G, round 2026-12-22:"
      " cases k 29.4/42.3/51.0/29.4/30.7, deaths k 25.1/30.8/37.3/37.6/47.9)")
OUT["A_kday"] = {}
for kc, kd in ((30.0, 34.0), (30.0, 37.0), (30.0, 45.0), (30.0, 30.0),
               (35.0, 37.0), (42.0, 37.0), (26.0, 34.0)):
    P = dict(BASE); P["K_DAY_CASES"] = kc; P["K_DAY_DEATHS"] = kd
    tag = f"kC {kc:.0f} kD {kd:.0f}"
    r = run(P); OUT["A_kday"][tag] = r; line(tag, r)

# ---------------------------------------------------------------- B ratio widths
print("\nPART B  RHO_EPS_SD x RHO_SLOPE_SD  (the death-specific width terms)")
OUT["B_rho_widths"] = {}
for eps, slope in ((0.075, 0.050), (0.070, 0.050), (0.065, 0.045),
                   (0.060, 0.040), (0.055, 0.035), (0.065, 0.050),
                   (0.070, 0.040)):
    P = dict(BASE); P["RHO_EPS_SD"] = eps; P["RHO_SLOPE_SD"] = slope
    tag = f"eps {eps:.3f} slope {slope:.3f}"
    r = run(P); OUT["B_rho_widths"][tag] = r; line(tag, r)

# ------------------------------------------------- C THE TRIM LADDER (this round)
# A SINGLE scalar multiplies every calibratable width term at once.  This is the
# instrument for THIS round's central question: both the rolling-origin backtest
# (new cov50 0.66 cases / 0.59 deaths, cov90 0.96/0.93 against targets 0.50/0.90)
# and the independent scoring of the 20 shipped prior rounds (cases cov50 0.70,
# cov90 0.96 over 74 closed windows; deaths 0.66/0.96) say the bands are too wide.
# The ladder shows what each trim level buys and what it costs on the CUMULATIVE
# cov90, which is the reading that breaks first.
print("\nPART C  TRIM LADDER -- one scalar on LEVEL_LOGSD, GROWTH_SD, RW_SD,"
      " WIN_SHOCK_SD, REGIME_SHIFT_SD, RHO_EPS_SD, RHO_SLOPE_SD")
TRIMMED = ("LEVEL_LOGSD", "GROWTH_SD", "RW_SD", "WIN_SHOCK_SD",
           "REGIME_SHIFT_SD", "RHO_EPS_SD", "RHO_SLOPE_SD")
OUT["C_trim_ladder"] = {}
for t in (1.00, 0.95, 0.90, 0.85, 0.80, 0.75, 0.70, 0.60):
    P = dict(BASE)
    for k in TRIMMED:
        P[k] = BASE[k] * t
    tag = f"trim x{t:.2f}"
    r = run(P); rp = run(P, PLATEAU)
    OUT["C_trim_ladder"][tag] = dict(all=r, plateau=rp)
    line(tag, r)

# --------------------------------------------- D which term to trim: WIN vs REGIME
print("\nPART D  WIN_SHOCK_SD vs REGIME_SHIFT_SD at the trimmed scale"
      "  (REGIME is the across-horizon dependence term: it moves CUMULATIVE only)")
OUT["D_split"] = {}
for win, reg in ((0.122, 0.105), (0.110, 0.105), (0.100, 0.105), (0.090, 0.105),
                 (0.100, 0.095), (0.100, 0.115), (0.090, 0.120), (0.110, 0.095)):
    P = dict(BASE); P["WIN_SHOCK_SD"] = win; P["REGIME_SHIFT_SD"] = reg
    tag = f"WIN {win:.3f} REG {reg:.3f}"
    r = run(P); OUT["D_split"][tag] = r; line(tag, r)

# ------------------------------------------------------- E the CASE LEVEL question
print("\nPART E  LEVEL_WINDOW_WEIGHTS -- live L0_raw in brackets (the 11.4 % dip)")
LSETS = {
 "{7:1.0}":                     {7: 1.0},
 "shipped {7:.50,.30,.20}":     {7: .50, 14: .30, 21: .20},
 "{7:.45,.30,.15,28:.10}":      {7: .45, 14: .30, 21: .15, 28: .10},
 "{7:.40,.30,.20,28:.10}":      {7: .40, 14: .30, 21: .20, 28: .10},
 "{7:.35,.30,.20,28:.15}":      {7: .35, 14: .30, 21: .20, 28: .15},
 "equal4":                      {7: .25, 14: .25, 21: .25, 28: .25},
}
OUT["E_level"] = {}
rows_live = nm.load_rows(FD)
a_live, _ac, _ad, _hz = nm.frame(rows_live, FD)
for tag, lset in LSETS.items():
    P = dict(BASE); P["LEVEL_WINDOW_WEIGHTS"] = lset
    est = nm.estimate(rows_live, a_live, P)
    t = f"{tag} [L0 {est['L0']:.2f}/d = {est['L0']*7:.0f}/wk]"
    r = run(P); rp = run(P, PLATEAU)
    OUT["E_level"][t] = dict(all=r, plateau=rp, live_L0=est["L0"])
    line(t, r)

p = os.path.join(HERE, "numbers_widthcheck_2026-12-22.json")
with open(p, "w") as f:
    json.dump(OUT, f, indent=1, default=str)
print("\nwrote", p)

# ---------------------------------------------------------------- F final candidates
print("\nPART F  candidate shipped sets, all-origin and plateau-only")
TRIM = dict(LEVEL_LOGSD=0.059, GROWTH_SD=0.019, RW_SD=0.0131,
            WIN_SHOCK_SD=0.102, REGIME_SHIFT_SD=0.100,
            RHO_EPS_SD=0.067, RHO_SLOPE_SD=0.045)
CANDS = {
 "prev round 2026-12-15 set":  dict(),
 "w.50 only":                  dict(GROWTH_PERSISTENCE_WEIGHT=0.50),
 "w.50 +kmeas(30/37)":         dict(GROWTH_PERSISTENCE_WEIGHT=0.50,
                                    K_DAY_CASES=30.0, K_DAY_DEATHS=37.0),
 "w.50 +kmeas +trim":          dict(GROWTH_PERSISTENCE_WEIGHT=0.50,
                                    K_DAY_CASES=30.0, K_DAY_DEATHS=37.0, **TRIM),
 "CANDIDATE (w.50 k30/37 trim lvl+28)":
                               dict(GROWTH_PERSISTENCE_WEIGHT=0.50,
                                    K_DAY_CASES=30.0, K_DAY_DEATHS=37.0,
                                    LEVEL_WINDOW_WEIGHTS={7: .40, 14: .30, 21: .20, 28: .10},
                                    **TRIM),
 "CANDIDATE but trim x0.75":   dict(GROWTH_PERSISTENCE_WEIGHT=0.50,
                                    K_DAY_CASES=30.0, K_DAY_DEATHS=37.0,
                                    LEVEL_WINDOW_WEIGHTS={7: .40, 14: .30, 21: .20, 28: .10},
                                    LEVEL_LOGSD=0.049, GROWTH_SD=0.016, RW_SD=0.0109,
                                    WIN_SHOCK_SD=0.092, REGIME_SHIFT_SD=0.090,
                                    RHO_EPS_SD=0.056, RHO_SLOPE_SD=0.038),
 "CANDIDATE but no trim":      dict(GROWTH_PERSISTENCE_WEIGHT=0.50,
                                    K_DAY_CASES=30.0, K_DAY_DEATHS=37.0,
                                    LEVEL_WINDOW_WEIGHTS={7: .40, 14: .30, 21: .20, 28: .10}),
}
OUT["F_candidates"] = {}
for tag, over in CANDS.items():
    P = dict(BASE); P.update(over)
    r = run(P); rp = run(P, PLATEAU)
    OUT["F_candidates"][tag] = dict(all=r, plateau=rp)
    line(tag, r); line(tag + " [plat]", rp)

with open(p, "w") as f:
    json.dump(OUT, f, indent=1, default=str)
print("\nrewrote", p)
