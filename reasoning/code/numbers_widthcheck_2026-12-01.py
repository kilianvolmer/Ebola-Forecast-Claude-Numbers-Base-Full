#!/usr/bin/env python3
"""WIDTH STUDY -- round 2026-12-01.  THE CENTRAL QUESTION THIS ROUND.

Two independent readings say the shipped bands are too wide IN THE MIDDLE:

  (a) rolling origin at REPORT_LAG = 2 (22 origins, this round's frame):
      `new` cov50 0.65 (cases) / 0.61 (deaths) against a 0.50 target,
      cov90 0.94 / 0.94 against 0.90.  n = 82, SE ~ 0.055 on cov50.
  (b) the shipped-forecast record (numbers_priorcheck_2026-12-01.json):
      cov50 0.67 / 0.65 on 66 closed `new` windows, cov90 0.95 / 0.95.

Both are ~2.8 SE above the cov50 target but only ~1.2 SE above the cov90 target.
A UNIFORM narrowing cannot fix both: matching cov50 under a normal needs a 28%
trim, matching cov90 needs only 13%.  THAT GAP IS THE SIGNATURE OF A HEAVY-TAILED
ERROR DISTRIBUTION -- long runs of calm weeks punctuated by one bulk
reclassification (2026-07-22) and one regime turn (2026-08/09) -- so the fix has
to move width OUT of the Gaussian core and INTO the tails, not shrink everything.

PART A   uniform scale on the four width terms (the naive fix, for reference)
PART B   REGIME_DF: Student-t shared regime step, at several df and sd
PART C   K_DAY_CASES / K_DAY_DEATHS at the MEASURED values (diag G)
PART D   candidate combinations, all-origin and plateau-only
PART E   the chosen candidate vs the previous round's set, like for like

Writes reasoning/code/numbers_widthcheck_2026-12-01.json.
"""
from __future__ import annotations
import datetime, importlib.util, json, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = "/home/user/Ebola-Forecast-Claude-Numbers-Base-Full"
_s = importlib.util.spec_from_file_location("nm", os.path.join(HERE, "numbers_model_2026-12-01.py"))
nm = importlib.util.module_from_spec(_s); _s.loader.exec_module(nm)

REPORT_LAG = 2
N_PATHS_BT = 30_000
FD = datetime.date(2026, 12, 1)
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

# ---------------------------------------------------------------- A uniform scale
print("\nPART A  uniform scale on LEVEL_LOGSD / REGIME_SHIFT_SD / GROWTH_SD / WIN_SHOCK_SD")
OUT["A_uniform_scale"] = {}
for sc in (1.00, 0.95, 0.90, 0.85, 0.80, 0.75, 0.70):
    P = dict(BASE)
    for k in ("LEVEL_LOGSD", "REGIME_SHIFT_SD", "GROWTH_SD", "WIN_SHOCK_SD"):
        P[k] = BASE[k] * sc
    r = run(P); OUT["A_uniform_scale"][f"{sc:.2f}"] = r; line(f"scale {sc:.2f}", r)

# ---------------------------------------------------------------- B regime df
print("\nPART B  REGIME_DF (Student-t shared regime step), at matched/raised sd")
OUT["B_regime_df"] = {}
for df_, sd in ((None, 0.095), (6.0, 0.095), (4.0, 0.095), (3.0, 0.095),
                (4.0, 0.110), (4.0, 0.125), (3.0, 0.110), (4.0, 0.140)):
    P = dict(BASE); P["REGIME_DF"] = df_; P["REGIME_SHIFT_SD"] = sd
    tag = f"df {df_} sd {sd}"
    r = run(P); OUT["B_regime_df"][tag] = r; line(tag, r)

# ---------------------------------------------------------------- C counting noise
print("\nPART C  K_DAY at the MEASURED values (diag G: cases 17.8/24.1/26.9/29.4/30.6,"
      " deaths 52.7/66.9/71.5/76.5/63.2)")
OUT["C_kday"] = {}
for kc, kd in ((24.0, 50.0), (24.0, 62.0), (27.0, 50.0), (27.0, 62.0),
               (27.0, 70.0), (30.0, 62.0)):
    P = dict(BASE); P["K_DAY_CASES"] = kc; P["K_DAY_DEATHS"] = kd
    tag = f"kC {kc:.0f} kD {kd:.0f}"
    r = run(P); OUT["C_kday"][tag] = r; line(tag, r)

# ---------------------------------------------------------------- D combinations
print("\nPART D  candidate combinations")
CANDS = {
 "prev (2026-11-24 set)": {},
 "t4 core-trim A": dict(REGIME_DF=4.0, REGIME_SHIFT_SD=0.105, LEVEL_LOGSD=0.050,
                        WIN_SHOCK_SD=0.112, GROWTH_SD=0.018,
                        K_DAY_CASES=27.0, K_DAY_DEATHS=62.0),
 "t4 core-trim B": dict(REGIME_DF=4.0, REGIME_SHIFT_SD=0.110, LEVEL_LOGSD=0.045,
                        WIN_SHOCK_SD=0.105, GROWTH_SD=0.017,
                        K_DAY_CASES=27.0, K_DAY_DEATHS=62.0),
 "t4 core-trim C": dict(REGIME_DF=4.0, REGIME_SHIFT_SD=0.115, LEVEL_LOGSD=0.040,
                        WIN_SHOCK_SD=0.098, GROWTH_SD=0.016,
                        K_DAY_CASES=27.0, K_DAY_DEATHS=62.0),
 "t3 core-trim B": dict(REGIME_DF=3.0, REGIME_SHIFT_SD=0.105, LEVEL_LOGSD=0.045,
                        WIN_SHOCK_SD=0.105, GROWTH_SD=0.017,
                        K_DAY_CASES=27.0, K_DAY_DEATHS=62.0),
 "normal uniform 0.85": dict(LEVEL_LOGSD=0.0553, REGIME_SHIFT_SD=0.0808,
                             GROWTH_SD=0.0179, WIN_SHOCK_SD=0.1122,
                             K_DAY_CASES=27.0, K_DAY_DEATHS=62.0),
 "normal uniform 0.80": dict(LEVEL_LOGSD=0.052, REGIME_SHIFT_SD=0.076,
                             GROWTH_SD=0.0168, WIN_SHOCK_SD=0.1056,
                             K_DAY_CASES=27.0, K_DAY_DEATHS=62.0),
}
OUT["D_candidates"] = {}
for tag, over in CANDS.items():
    P = dict(BASE); P.update(over)
    r = run(P); rp = run(P, PLATEAU)
    OUT["D_candidates"][tag] = dict(all=r, plateau=rp)
    line(tag, r); line(tag + " [plat]", rp)

p = os.path.join(HERE, "numbers_widthcheck_2026-12-01.json")
with open(p, "w") as f:
    json.dump(OUT, f, indent=1, default=str)
print("\nwrote", p)

# ---------------------------------------------------------------- E targeted split
# PART A says a UNIFORM trim buys almost no cov50 and costs cumulative coverage fast
# (cum c90 0.90/0.87 -> 0.84/0.84 by scale 0.70), and PART B says REGIME_DF buys
# nothing at all.  The only clearly-wide reading is the `new` MIDDLE.  So trim the
# PER-WINDOW INDEPENDENT term (WIN_SHOCK_SD), which the `new` bands see in full and
# the CUMULATIVE bands see only ~1/4 of (it averages over the four windows), while
# RAISING the SHARED pair (LEVEL_LOGSD / REGIME_SHIFT_SD), which is a single
# multiplicative constant per path and therefore propagates fully into cumulative.
print("\nPART E  targeted split: trim the per-window term, hold/raise the shared one")
SPLIT = {
 "prev                     ": dict(),
 "WIN .120 REG .095        ": dict(WIN_SHOCK_SD=0.120),
 "WIN .115 REG .100        ": dict(WIN_SHOCK_SD=0.115, REGIME_SHIFT_SD=0.100),
 "WIN .110 REG .105        ": dict(WIN_SHOCK_SD=0.110, REGIME_SHIFT_SD=0.105),
 "WIN .105 REG .110        ": dict(WIN_SHOCK_SD=0.105, REGIME_SHIFT_SD=0.110),
 "WIN .095 REG .115        ": dict(WIN_SHOCK_SD=0.095, REGIME_SHIFT_SD=0.115),
 "WIN .110 REG .105 +kmeas ": dict(WIN_SHOCK_SD=0.110, REGIME_SHIFT_SD=0.105,
                                   K_DAY_CASES=27.0, K_DAY_DEATHS=62.0),
 "WIN .105 REG .110 +kmeas ": dict(WIN_SHOCK_SD=0.105, REGIME_SHIFT_SD=0.110,
                                   K_DAY_CASES=27.0, K_DAY_DEATHS=62.0),
 "WIN .110 REG .105 +k +rs ": dict(WIN_SHOCK_SD=0.110, REGIME_SHIFT_SD=0.105,
                                   K_DAY_CASES=27.0, K_DAY_DEATHS=62.0,
                                   RHO_SLOPE_SD=0.042),
 "WIN .110 REG .105 +k +G  ": dict(WIN_SHOCK_SD=0.110, REGIME_SHIFT_SD=0.105,
                                   K_DAY_CASES=27.0, K_DAY_DEATHS=62.0,
                                   GROWTH_SD=0.023),
}
OUT["E_split"] = {}
for tag, over in SPLIT.items():
    P = dict(BASE); P.update(over)
    r = run(P); rp = run(P, PLATEAU)
    OUT["E_split"][tag.strip()] = dict(all=r, plateau=rp)
    line(tag, r); line(tag + "[plat]", rp)

with open(p, "w") as f:
    json.dump(OUT, f, indent=1, default=str)
print("\nrewrote", p)
