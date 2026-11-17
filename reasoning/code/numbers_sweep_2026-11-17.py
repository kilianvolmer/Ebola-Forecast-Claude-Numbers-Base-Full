#!/usr/bin/env python3
"""Targeted sweeps for round 2026-11-17, on top of numbers_backtest_2026-11-17.py.

The backtest answered the CENTRAL questions (persistence weight, level sets, growth
sets).  This script answers the three that were left open:

  S1  MODEL vs THE THREE SERIES-ONLY BASELINES, on ALL origins and on RECENT origins
      only.  The whole-period backtest mixes the June-August growth phase with the
      October-November plateau; the live regime is the plateau, so the recent-origin
      comparison is the one that bears on this round.  Scored on identical points.

  S2  WIDTH.  Two independent signals say the shipped 50% `new` bands are a little
      wide (rolling-origin cov50 0.63/0.60 against a 0.50 target; the prior-round
      check of the SHIPPED forecasts has cov50 1.00 on 14 recent case windows).  The
      sweep moves GROWTH_SD / WIN_SHOCK_SD / REGIME_SHIFT_SD together, because
      narrowing the first two alone collapses the CUMULATIVE 90% coverage, which the
      shared REGIME term controls.

  S3  The final shipped parameter set, scored end to end, all origins and recent.

Writes reasoning/code/numbers_sweep_2026-11-17.json.  Reads only the in-repo series.
"""
from __future__ import annotations
import datetime, importlib.util, json, math, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location(
    "nm", os.path.join(HERE, "numbers_model_2026-11-17.py"))
nm = importlib.util.module_from_spec(_s); _s.loader.exec_module(nm)

REPORT_LAG = 3
N_PATHS_BT = 40_000
FD = datetime.date(2026, 11, 17)
OUT = {}

FULL = nm.load_rows(FD)
LAST = FULL[-1][0]
REP = {"cases": {r[0]: r[1] for r in FULL if r[1] is not None},
       "deaths": {r[0]: r[2] for r in FULL if r[2] is not None}}

ORIGINS = []
d = datetime.date(2026, 6, 30)
while d <= datetime.date(2026, 11, 10):
    ORIGINS.append(d)
    d += datetime.timedelta(days=7)
# "recent" = origins whose anchor sits inside the plateau that began 2026-09-26
RECENT = [o for o in ORIGINS if o >= datetime.date(2026, 9, 8)]
print(f"{len(ORIGINS)} origins {ORIGINS[0]}..{ORIGINS[-1]};  "
      f"{len(RECENT)} recent {RECENT[0]}..{RECENT[-1]}")


def frame_at(origin, lag=REPORT_LAG):
    rows = nm.load_rows(origin - datetime.timedelta(days=lag))
    if len(rows) < 40:
        return None
    a_date, ac, ad, hz = nm.frame(rows, origin)
    return rows, a_date, ac, ad, hz


def observed_new(a_date, hz, rep):
    ends = [a_date] + list(hz)
    return [(rep[ends[i + 1]] - rep[ends[i]])
            if (ends[i] in rep and ends[i + 1] in rep and ends[i + 1] <= LAST) else None
            for i in range(4)]


def observed_cum(hz, rep):
    return [(rep[e] if (e in rep and e <= LAST) else None) for e in hz]


def with_(**kw):
    P = dict(nm.PARAMS); P.update(kw); return P


def score(P, origins, collect_pit=False):
    recs = {k: [] for k in (("new", "cases"), ("new", "deaths"),
                            ("cum", "cases"), ("cum", "deaths"))}
    pit = {k: [] for k in recs}
    for origin in origins:
        fr = frame_at(origin)
        if fr is None:
            continue
        rows, a_date, ac, ad, hz = fr
        est = nm.estimate(rows, a_date, P)
        sim = nm.simulate(est, a_date, hz, P, n_paths=N_PATHS_BT,
                          seed=int(origin.strftime("%Y%m%d")))
        obs = {("new", "cases"): observed_new(a_date, hz, REP["cases"]),
               ("new", "deaths"): observed_new(a_date, hz, REP["deaths"]),
               ("cum", "cases"): observed_cum(hz, REP["cases"]),
               ("cum", "deaths"): observed_cum(hz, REP["deaths"])}
        arr = {("new", "cases"): sim["new_c"], ("new", "deaths"): sim["new_d"],
               ("cum", "cases"): sim["cum_c"], ("cum", "deaths"): sim["cum_d"]}
        for key in recs:
            for h in range(4):
                o = obs[key][h]
                if o is None or o <= 0:
                    continue
                col = arr[key][:, h]
                med = float(np.median(col))
                q = np.percentile(col, [5, 25, 75, 95])
                recs[key].append(dict(h=h + 1, logerr=math.log(o / max(med, 1e-9)),
                                      in50=bool(q[1] <= o <= q[2]),
                                      in90=bool(q[0] <= o <= q[3])))
                if collect_pit:
                    pit[key].append(float((col < o).mean() + 0.5 * (col == o).mean()))
    res = {}
    for key, r in recs.items():
        if not r:
            continue
        e = np.array([x["logerr"] for x in r])
        name = f"{key[1]}_{key[0]}"
        res[name] = dict(n=len(r), bias=float(e.mean()), mae=float(np.abs(e).mean()),
                         cov50=float(np.mean([x["in50"] for x in r])),
                         cov90=float(np.mean([x["in90"] for x in r])))
        if collect_pit and pit[key]:
            res[name]["pit_deciles"] = [int(v) for v in
                                        np.histogram(pit[key], bins=10, range=(0, 1))[0]]
        res[name]["by_horizon"] = {}
        for h in (1, 2, 3, 4):
            rh = [x for x in r if x["h"] == h]
            if rh:
                eh = np.array([x["logerr"] for x in rh])
                res[name]["by_horizon"][h] = dict(
                    n=len(rh), bias=float(eh.mean()), mae=float(np.abs(eh).mean()),
                    cov50=float(np.mean([x["in50"] for x in rh])),
                    cov90=float(np.mean([x["in90"] for x in rh])))
    return res


def line(tag, r):
    c, d_ = r["cases_new"], r["deaths_new"]
    cc, dc = r.get("cases_cum"), r.get("deaths_cum")
    print(f"  {tag:34s} C bias {c['bias']:+.4f} MAE {c['mae']:.4f} c50 {c['cov50']:.2f}"
          f" c90 {c['cov90']:.2f} | D bias {d_['bias']:+.4f} MAE {d_['mae']:.4f}"
          f" c50 {d_['cov50']:.2f} c90 {d_['cov90']:.2f}"
          + (f" || cum c50 {cc['cov50']:.2f}/{dc['cov50']:.2f}"
             f" c90 {cc['cov90']:.2f}/{dc['cov90']:.2f}" if cc and dc else ""))


# ======================================================================= S1
# Model (inherited params) vs B1/B2/B3, identical scored points.
print("\nS1  MODEL vs BASELINES  (identical points)")
OUT["S1"] = {}
for tag, origins in (("all", ORIGINS), ("recent", RECENT)):
    brecs = {b: {"cases": [], "deaths": []} for b in ("B1", "B2", "B3")}
    mrecs = {"cases": [], "deaths": []}
    for origin in origins:
        fr = frame_at(origin)
        if fr is None:
            continue
        rows, a_date, ac, ad, hz = fr
        bl = nm.baselines(rows, a_date, hz)
        if bl is None:
            continue
        est = nm.estimate(rows, a_date, dict(nm.PARAMS))
        sim = nm.simulate(est, a_date, hz, dict(nm.PARAMS), n_paths=N_PATHS_BT,
                          seed=int(origin.strftime("%Y%m%d")))
        med = {"cases": [float(np.median(sim["new_c"][:, h])) for h in range(4)],
               "deaths": [float(np.median(sim["new_d"][:, h])) for h in range(4)]}
        obs = {m: observed_new(a_date, hz, REP[m]) for m in ("cases", "deaths")}
        for m in ("cases", "deaths"):
            for h in range(4):
                o = obs[m][h]
                if o is None or o <= 0:
                    continue
                mrecs[m].append(math.log(o / max(med[m][h], 1e-9)))
                for b in ("B1", "B2", "B3"):
                    brecs[b][m].append(math.log(o / max(bl[b][m][h], 1e-9)))
    blk = {}
    for name, rec in (("MODEL", mrecs), *[(b, brecs[b]) for b in ("B1", "B2", "B3")]):
        blk[name] = {}
        for m in ("cases", "deaths"):
            e = np.array(rec[m])
            blk[name][m] = dict(n=int(len(e)), bias=float(e.mean()),
                                mae=float(np.abs(e).mean()),
                                rmse=float(np.sqrt((e ** 2).mean())))
        print(f"  [{tag:6s}] {name:6s} cases n={blk[name]['cases']['n']:3d}"
              f" bias {blk[name]['cases']['bias']:+.4f} MAE {blk[name]['cases']['mae']:.4f}"
              f" RMSE {blk[name]['cases']['rmse']:.4f}"
              f" | deaths bias {blk[name]['deaths']['bias']:+.4f}"
              f" MAE {blk[name]['deaths']['mae']:.4f}"
              f" RMSE {blk[name]['deaths']['rmse']:.4f}")
    OUT["S1"][tag] = blk

# ======================================================================= S2
print("\nS2  WIDTH  (GROWTH_SD, WIN_SHOCK_SD, REGIME_SHIFT_SD)")
OUT["S2"] = {}
COMBOS = [
    (0.025, 0.140, 0.075),   # inherited
    (0.022, 0.125, 0.075),
    (0.022, 0.125, 0.095),
    (0.020, 0.120, 0.095),
    (0.020, 0.115, 0.110),
    (0.022, 0.130, 0.090),
    (0.018, 0.110, 0.110),
    (0.025, 0.125, 0.090),
]
for g, w, reg in COMBOS:
    r = score(with_(GROWTH_SD=g, WIN_SHOCK_SD=w, REGIME_SHIFT_SD=reg), ORIGINS)
    OUT["S2"][f"g{g}_w{w}_r{reg}"] = r
    line(f"G {g} W {w} REG {reg}", r)

p = os.path.join(HERE, "numbers_sweep_2026-11-17.json")
with open(p, "w") as f:
    json.dump(OUT, f, indent=1, default=str)
print("\nwrote", p)

# ======================================================================= S1b
# Where does the small point-accuracy gap to B1 on recent origins come from --
# the level smoothing or the growth term?  (Measured, not tuned on: 30 heavily
# overlapping points cannot support fitting a parameter.)
print("\nS1b  recent-origin decomposition of the gap to B1")
OUT["S1b"] = {}
for tag, kw in (("inherited", {}),
                ("level 7only", dict(LEVEL_WINDOW_WEIGHTS={7: 1.0})),
                ("persist 0.70", dict(GROWTH_PERSISTENCE_WEIGHT=0.70)),
                ("persist 1.00 (r0=0)", dict(GROWTH_PERSISTENCE_WEIGHT=1.0)),
                ("7only + r0=0", dict(LEVEL_WINDOW_WEIGHTS={7: 1.0},
                                      GROWTH_PERSISTENCE_WEIGHT=1.0))):
    r = score(with_(**kw), RECENT)
    OUT["S1b"][tag] = r
    line(tag, r)

# ======================================================================= S2b
# The excess 50% width sits at +2..+4, not at +1 (by-horizon cov50 0.53 / 0.72 /
# 0.65 / 0.62 at the inherited values), so it is the COMPOUNDING terms, not the
# per-window reporting shock.  Hold WIN_SHOCK_SD at 0.140 and move GROWTH_SD down
# against REGIME_SHIFT_SD up.
print("\nS2b  GROWTH_SD vs REGIME_SHIFT_SD at WIN_SHOCK_SD = 0.140")
OUT["S2b"] = {}
for g, reg in ((0.025, 0.075), (0.022, 0.085), (0.020, 0.095),
               (0.020, 0.110), (0.018, 0.095), (0.016, 0.110)):
    r = score(with_(GROWTH_SD=g, REGIME_SHIFT_SD=reg), ORIGINS)
    OUT["S2b"][f"g{g}_r{reg}"] = r
    line(f"G {g} REG {reg}", r)
    for k in ("cases_new", "deaths_new", "cases_cum", "deaths_cum"):
        print("      " + k.ljust(11) + " byh " + " ".join(
            f"{h}:{v['cov50']:.2f}/{v['cov90']:.2f}"
            for h, v in r[k]["by_horizon"].items()))

with open(p, "w") as f:
    json.dump(OUT, f, indent=1, default=str)
print("\nrewrote", p)
