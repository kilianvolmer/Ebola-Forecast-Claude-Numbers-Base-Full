#!/usr/bin/env python3
"""Stage-2 focused tuning, round 2026-11-10.  Same 19 rolling origins, same scoring
rule, same procedure as the shipped forecast.  Each stage conditions on the one above.

S1  CASE level set x DEATH level set   (the judgment call of this round: the trailing
    7-day case rate is 7% below the 21-day rate, so the level-window choice moves the
    shipped numbers by ~4%, where last round it moved them by 0.2%)
S2  REGIME_SHIFT_SD   (the cumulative-band width, which the prior-round check says has
    been running too narrow at +2..+4)
S3  RHO_SLOPE_SD x RHO_EPS_SD  (the death-side compounding width, weak at +4)
S4  RHO_SHRINK_LONG at the chosen level sets
S5  final confirm of the shipped block, with PIT and by-horizon detail, plus the
    matched-bias comparison against baseline B1

Writes reasoning/code/numbers_sweep_2026-11-10.json.
"""
from __future__ import annotations
import datetime, importlib.util, json, math, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
_b = importlib.util.spec_from_file_location(
    "bt", os.path.join(HERE, "numbers_backtest_2026-11-10.py"))

# reuse the backtest's machinery without re-running it: import the model directly and
# re-declare the (small) harness, so this script is self-contained and cheap.
_s = importlib.util.spec_from_file_location(
    "nm", os.path.join(HERE, "numbers_model_2026-11-10.py"))
nm = importlib.util.module_from_spec(_s); _s.loader.exec_module(nm)

REPORT_LAG = 3
N_PATHS_BT = 30_000
FD = datetime.date(2026, 11, 10)
FULL = nm.load_rows(FD)
LAST = FULL[-1][0]
REP = {"cases": {r[0]: r[1] for r in FULL if r[1] is not None},
       "deaths": {r[0]: r[2] for r in FULL if r[2] is not None}}
ORIGINS = []
d = datetime.date(2026, 6, 30)
while d <= datetime.date(2026, 11, 3):
    ORIGINS.append(d); d += datetime.timedelta(days=7)
OUT = {"n_origins": len(ORIGINS)}


def frame_at(origin, lag=REPORT_LAG):
    rows = nm.load_rows(origin - datetime.timedelta(days=lag))
    if len(rows) < 40:
        return None
    a_date, ac, ad, hz = nm.frame(rows, origin)
    return rows, a_date, ac, ad, hz


def run(P, collect_pit=False):
    keys = [("new", "cases"), ("new", "deaths"), ("cum", "cases"), ("cum", "deaths")]
    recs = {k: [] for k in keys}
    pit = {k: [] for k in keys}
    for origin in ORIGINS:
        fr = frame_at(origin)
        if fr is None:
            continue
        rows, a_date, ac, ad, hz = fr
        est = nm.estimate(rows, a_date, P)
        sim = nm.simulate(est, a_date, hz, P, n_paths=N_PATHS_BT,
                          seed=int(origin.strftime("%Y%m%d")))
        ends = [a_date] + list(hz)
        for kind, m in keys:
            rep = REP[m]
            arr = sim[{"new": {"cases": "new_c", "deaths": "new_d"},
                       "cum": {"cases": "cum_c", "deaths": "cum_d"}}[kind][m]]
            for h in range(4):
                if kind == "new":
                    s, e = ends[h], ends[h + 1]
                    o = (rep[e] - rep[s]) if (s in rep and e in rep and e <= LAST) else None
                else:
                    e = hz[h]
                    o = rep[e] if (e in rep and e <= LAST) else None
                if o is None or o <= 0:
                    continue
                col = arr[:, h]
                med = float(np.median(col))
                q = np.percentile(col, [5, 25, 75, 95])
                recs[(kind, m)].append(dict(h=h + 1, logerr=math.log(o / max(med, 1e-9)),
                                            in50=bool(q[1] <= o <= q[2]),
                                            in90=bool(q[0] <= o <= q[3])))
                if collect_pit:
                    pit[(kind, m)].append(float((col < o).mean() + 0.5 * (col == o).mean()))
    res = {}
    for k, r in recs.items():
        if not r:
            continue
        name = f"{k[1]}_{k[0]}"
        e = np.array([x["logerr"] for x in r])
        res[name] = dict(n=len(r), bias=float(e.mean()), mae=float(np.abs(e).mean()),
                         cov50=float(np.mean([x["in50"] for x in r])),
                         cov90=float(np.mean([x["in90"] for x in r])))
        res[name]["by_horizon"] = {
            h: dict(n=len([x for x in r if x["h"] == h]),
                    bias=float(np.mean([x["logerr"] for x in r if x["h"] == h])),
                    cov50=float(np.mean([x["in50"] for x in r if x["h"] == h])),
                    cov90=float(np.mean([x["in90"] for x in r if x["h"] == h])))
            for h in (1, 2, 3, 4) if any(x["h"] == h for x in r)}
        if collect_pit and pit[k]:
            res[name]["pit_deciles"] = list(
                np.histogram(pit[k], bins=10, range=(0, 1))[0].astype(int))
    return res


def with_(**kw):
    P = dict(nm.PARAMS); P.update(kw); return P


def show(tag, r):
    c, dn = r["cases_new"], r["deaths_new"]
    cc, dc = r["cases_cum"], r["deaths_cum"]
    print(f"  {tag:34s} C bias {c['bias']:+.4f} MAE {c['mae']:.4f} c50 {c['cov50']:.2f} "
          f"c90 {c['cov90']:.2f} | D bias {dn['bias']:+.4f} MAE {dn['mae']:.4f} "
          f"c50 {dn['cov50']:.2f} c90 {dn['cov90']:.2f} || cumC90 {cc['cov90']:.2f} "
          f"cumD90 {dc['cov90']:.2f}")


CASE_SETS = {
    "L7only": {7: 1.0},
    "L7.65": {7: 0.65, 14: 0.25, 21: 0.10},
    "L7.50": {7: 0.50, 14: 0.30, 21: 0.20},
    "Lprev": {7: 0.35, 14: 0.30, 21: 0.20, 28: 0.15},
}
DEATH_SETS = {
    "D7only": {7: 1.0},
    "D7.70": {7: 0.70, 14: 0.30},
    "D7.55": {7: 0.55, 14: 0.45},
}

# -------------------------------------------------------------------------- S1
print("S1  CASE level set x DEATH level set")
OUT["S1"] = {}
for cl, cw in CASE_SETS.items():
    for dl, dw in DEATH_SETS.items():
        r = run(with_(LEVEL_WINDOW_WEIGHTS=cw, DEATH_LEVEL_WINDOW_WEIGHTS=dw))
        OUT["S1"][f"{cl}|{dl}"] = r
        show(f"{cl} | {dl}", r)

# -------------------------------------------------------------------------- S2
print("\nS2  REGIME_SHIFT_SD  (at L7.50 | D7.70)")
BASE = dict(LEVEL_WINDOW_WEIGHTS=CASE_SETS["L7.50"],
            DEATH_LEVEL_WINDOW_WEIGHTS=DEATH_SETS["D7.70"])
OUT["S2"] = {}
for reg in (0.050, 0.065, 0.075, 0.090, 0.105):
    r = run(with_(REGIME_SHIFT_SD=reg, **BASE))
    OUT["S2"][str(reg)] = r
    show(f"REGIME_SHIFT_SD {reg}", r)

# -------------------------------------------------------------------------- S3
print("\nS3  RHO_SLOPE_SD x RHO_EPS_SD  (at REGIME_SHIFT_SD 0.075)")
BASE2 = dict(BASE, REGIME_SHIFT_SD=0.075)
OUT["S3"] = {}
for sl in (0.028, 0.036, 0.045):
    for ep in (0.060, 0.070, 0.080):
        r = run(with_(RHO_SLOPE_SD=sl, RHO_EPS_SD=ep, **BASE2))
        OUT["S3"][f"sl{sl}_ep{ep}"] = r
        dn = r["deaths_new"]
        byh = dn["by_horizon"]
        print(f"  slope {sl} eps {ep}  D bias {dn['bias']:+.4f} MAE {dn['mae']:.4f} "
              f"c50 {dn['cov50']:.2f} c90 {dn['cov90']:.2f}  byh c50 " +
              "/".join(f"{byh[h]['cov50']:.2f}" for h in sorted(byh)) +
              f"  cumD90 {r['deaths_cum']['cov90']:.2f}")

# -------------------------------------------------------------------------- S4
print("\nS4  RHO_SHRINK_LONG at the chosen sets")
OUT["S4"] = {}
for s in (0.0, 0.10, 0.15, 0.20, 0.30, 0.45):
    r = run(with_(RHO_SHRINK_LONG=s, **BASE2))
    OUT["S4"][str(s)] = r
    dn = r["deaths_new"]
    print(f"  s={s:.2f}  D bias {dn['bias']:+.4f} MAE {dn['mae']:.4f} "
          f"c50 {dn['cov50']:.2f} c90 {dn['cov90']:.2f}")

p = os.path.join(HERE, "numbers_sweep_2026-11-10.json")
with open(p, "w") as f:
    json.dump(OUT, f, indent=1, default=str)
print("\nwrote", p)
