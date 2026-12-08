#!/usr/bin/env python3
"""WIDTH + RATIO STUDY -- round 2026-12-08.  THE CENTRAL QUESTION THIS ROUND.

The series has done something it has not done before.  Over the seven days ending at
the 2026-12-05 anchor the reported weekly CASE total fell 497 -> 440 (-11.5 %) while
the reported weekly DEATH total rose 246 -> 276 (+12.2 %), taking the weekly
death:case ratio to 0.6273 -- z = +3.94 against its own eight-week baseline
(mean 0.5145, sd 0.0286), the largest one-week d/c excursion in the record.  The
trailing ladder is now MONOTONE in window length for the first time:
0.6273 (7 d) 0.5571 (14) 0.5528 (21) 0.5490 (28) 0.5365 (35) 0.5336 (42)
0.5280 (56) 0.5182 (70).

This file asks how much of that to carry, and how wide the death bands should be:

PART A   K_DAY_CASES / K_DAY_DEATHS at the MEASURED values (diag G)
PART B   RHO_EPS_SD x RHO_SLOPE_SD -- the two death-ratio width terms
PART C   the central death candidates: death-level set x RHO_SHRINK_LONG x RHO_BETA
PART D   WIN_SHOCK_SD vs REGIME_SHIFT_SD, with the `+1` 8-day bridge back in frame
PART E   the chosen candidate against the previous round's set, like for like,
         all-origin and plateau-only

All at REPORT_LAG = 3 on Tuesday origins, which reproduces this round's frame
exactly (Saturday anchor, 8-day `+1` bridge).  Scores are NOT comparable with the
REPORT_LAG = 2 figures quoted in round 2026-12-01.

Writes reasoning/code/numbers_widthcheck_2026-12-08.json.
"""
from __future__ import annotations
import datetime, importlib.util, json, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = "/home/user/Ebola-Forecast-Claude-Numbers-Base-Full"
_s = importlib.util.spec_from_file_location("nm", os.path.join(HERE, "numbers_model_2026-12-08.py"))
nm = importlib.util.module_from_spec(_s); _s.loader.exec_module(nm)

REPORT_LAG = 3
N_PATHS_BT = 30_000
FD = datetime.date(2026, 12, 8)
OUT = {}

FULL = nm.load_rows(FD)
LAST = FULL[-1][0]
REP_C = {r[0]: r[1] for r in FULL if r[1] is not None}
REP_D = {r[0]: r[2] for r in FULL if r[2] is not None}

ORIGINS, d = [], datetime.date(2026, 6, 30)
while d <= datetime.date(2026, 11, 24):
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
print("\nPART A  K_DAY at the MEASURED values (diag G: cases 61.5/22.8/29.0/29.9/29.8,"
      " deaths 52.8/47.5/65.2/62.4/71.0)")
OUT["A_kday"] = {}
for kc, kd in ((27.0, 62.0), (29.0, 62.0), (29.0, 56.0), (29.0, 70.0),
               (24.0, 62.0), (33.0, 62.0)):
    P = dict(BASE); P["K_DAY_CASES"] = kc; P["K_DAY_DEATHS"] = kd
    tag = f"kC {kc:.0f} kD {kd:.0f}"
    r = run(P); OUT["A_kday"][tag] = r; line(tag, r)

# ---------------------------------------------------------------- B ratio widths
print("\nPART B  RHO_EPS_SD x RHO_SLOPE_SD  (the death-specific width terms)")
OUT["B_rho_widths"] = {}
for eps, slope in ((0.070, 0.042), (0.078, 0.042), (0.086, 0.042),
                   (0.078, 0.050), (0.078, 0.058), (0.086, 0.050),
                   (0.070, 0.050)):
    P = dict(BASE); P["RHO_EPS_SD"] = eps; P["RHO_SLOPE_SD"] = slope
    tag = f"eps {eps:.3f} slope {slope:.3f}"
    r = run(P); OUT["B_rho_widths"][tag] = r; line(tag, r)

# ---------------------------------------------------------------- C central death
print("\nPART C  death-level set x RHO_SHRINK_LONG x RHO_BETA (live rho in brackets)")
DSETS = {
 "{7:1.0}":                      {7: 1.0},
 "{7:.4,14:.35,21:.25}":         {7: .40, 14: .35, 21: .25},
 "shipped {7:.35,.30,.20,.15}":  {7: .35, 14: .30, 21: .20, 28: .15},
 "{7:.25,.25,.25,.25}":          {7: .25, 14: .25, 21: .25, 28: .25},
 "{14:1.0}":                     {14: 1.0},
}
OUT["C_central_death"] = {}
rows_live = nm.load_rows(FD)
a_live, _ac, _ad, _hz = nm.frame(rows_live, FD)
for tag, dset in DSETS.items():
    for s in (0.00, 0.05, 0.20):
        for beta in (0.004, 0.008):
            P = dict(BASE); P["DEATH_LEVEL_WINDOW_WEIGHTS"] = dset
            P["RHO_SHRINK_LONG"] = s; P["RHO_BETA"] = beta
            est = nm.estimate(rows_live, a_live, P)
            t = f"{tag} s{s:.2f} b{beta:.3f} [rho {est['rho']:.4f}]"
            r = run(P); rp = run(P, PLATEAU)
            OUT["C_central_death"][t] = dict(all=r, plateau=rp, live_rho=est["rho"])
            line(t, r); line(t + " [plat]", rp)

# ---------------------------------------------------------------- D bridge widths
print("\nPART D  WIN_SHOCK_SD vs REGIME_SHIFT_SD, with the 8-day `+1` bridge in frame")
OUT["D_split"] = {}
for win, reg in ((0.122, 0.095), (0.128, 0.095), (0.134, 0.095),
                 (0.116, 0.095), (0.122, 0.105), (0.128, 0.105), (0.122, 0.085)):
    P = dict(BASE); P["WIN_SHOCK_SD"] = win; P["REGIME_SHIFT_SD"] = reg
    tag = f"WIN {win:.3f} REG {reg:.3f}"
    r = run(P); OUT["D_split"][tag] = r; line(tag, r)

p = os.path.join(HERE, "numbers_widthcheck_2026-12-08.json")
with open(p, "w") as f:
    json.dump(OUT, f, indent=1, default=str)
print("\nwrote", p)

# ---------------------------------------------------------------- E final candidates
print("\nPART E  candidate shipped sets, all-origin and plateau-only")
CANDS = {
 "prev round 2026-12-01 set": dict(),
 "w.55 only":                 dict(GROWTH_PERSISTENCE_WEIGHT=0.55),
 "w.55 +kmeas":               dict(GROWTH_PERSISTENCE_WEIGHT=0.55,
                                   K_DAY_CASES=29.0),
 "w.55 +kmeas +beta.008":     dict(GROWTH_PERSISTENCE_WEIGHT=0.55,
                                   K_DAY_CASES=29.0, RHO_BETA=0.008),
 "CANDIDATE (w.55 k29 b.008 eps.078 slope.050)":
                              dict(GROWTH_PERSISTENCE_WEIGHT=0.55,
                                   K_DAY_CASES=29.0, RHO_BETA=0.008,
                                   RHO_EPS_SD=0.078, RHO_SLOPE_SD=0.050),
 "CANDIDATE + WIN .128":      dict(GROWTH_PERSISTENCE_WEIGHT=0.55,
                                   K_DAY_CASES=29.0, RHO_BETA=0.008,
                                   RHO_EPS_SD=0.078, RHO_SLOPE_SD=0.050,
                                   WIN_SHOCK_SD=0.128),
}
OUT["E_candidates"] = {}
for tag, over in CANDS.items():
    P = dict(BASE); P.update(over)
    r = run(P); rp = run(P, PLATEAU)
    OUT["E_candidates"][tag] = dict(all=r, plateau=rp)
    line(tag, r); line(tag + " [plat]", rp)

with open(p, "w") as f:
    json.dump(OUT, f, indent=1, default=str)
print("\nrewrote", p)
