#!/usr/bin/env python3
"""FINAL CONFIRMATION of the candidate shipped set, round 2026-12-29.

Everything runs at REPORT_LAG = 4 on Tuesday origins, which reproduces this round's
frame exactly: anchor = the latest reported date on or before forecast_date - 3,
which is a SATURDAY, so the `+1` window is an EIGHT-DAY bridge (2026-12-13 .. 12-20)
and +2..+4 are Sunday-to-Sunday weeks.  23 origins, 2026-06-30 .. 2026-12-08 -- the
same frame as round 2026-12-08, with one further origin now scorable, so the scores
here ARE comparable with that round's.

C0  the SHIPPED candidate vs round 2026-12-08's set, like for like, all + plateau
C1  death-level window set x RHO_SHRINK_LONG
C2  this round's seven changes, one at a time and together; REGIME_DF re-tested
C3  final scorecard: bias / MAE / coverage / PIT / by-horizon
C3b the three series-only baselines on IDENTICAL points

Writes reasoning/code/numbers_confirm_2026-12-29.json.
"""
from __future__ import annotations
import datetime, importlib.util, json, math, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = "/home/user/Ebola-Forecast-Claude-Numbers-Base-Full"
_s = importlib.util.spec_from_file_location("nm", os.path.join(HERE, "numbers_model_2026-12-29.py"))
nm = importlib.util.module_from_spec(_s); _s.loader.exec_module(nm)

REPORT_LAG = 4
N_PATHS_BT = 40_000
FD = datetime.date(2026, 12, 29)
OUT = {}

FULL = nm.load_rows(FD)
LAST = FULL[-1][0]
REP_C = {r[0]: r[1] for r in FULL if r[1] is not None}
REP_D = {r[0]: r[2] for r in FULL if r[2] is not None}

ORIGINS, d = [], datetime.date(2026, 6, 30)
while d <= datetime.date(2026, 12, 15):
    ORIGINS.append(d); d += datetime.timedelta(days=7)
PLATEAU = [o for o in ORIGINS if o >= datetime.date(2026, 9, 29)]

SHIPPED = dict(nm.PARAMS)
# Round 2026-12-22's shipped set, for the like-for-like before/after.  Scored in
# THIS round's frame (REPORT_LAG = 4, Friday anchor, 9-day bridge) -- which is ALSO
# last round's frame, so unlike last round the comparison is parameters-only AND the
# headline numbers are directly comparable with the previous round's scorecard.
PREV = dict(SHIPPED, GROWTH_PERSISTENCE_WEIGHT=0.50,
            LEVEL_WINDOW_WEIGHTS={7: 0.40, 14: 0.30, 21: 0.20, 28: 0.10},
            K_DAY_CASES=30.0, K_DAY_DEATHS=37.0,
            LEVEL_LOGSD=0.059, GROWTH_SD=0.019, RW_SD=0.0131,
            WIN_SHOCK_SD=0.110, REGIME_SHIFT_SD=0.095,
            RHO_EPS_SD=0.068, RHO_SLOPE_SD=0.045,
            HOLIDAY_MISS_PROB=0.10, HOLIDAY_WIN_SHOCK_EXTRA=0.045)

print(f"{len(ORIGINS)} origins {ORIGINS[0]}..{ORIGINS[-1]}  ({len(PLATEAU)} plateau), "
      f"REPORT_LAG={REPORT_LAG}")
_fr = []
for o in ORIGINS:
    rows = nm.load_rows(o - datetime.timedelta(days=REPORT_LAG))
    a, ac, ad, hz = nm.frame(rows, o)
    _fr.append((a.strftime("%a"), (hz[0] - a).days))
print("anchor weekdays:", sorted({x[0] for x in _fr}),
      "| +1 bridge lengths:", sorted({x[1] for x in _fr}))
OUT["frames"] = [dict(origin=str(o), anchor_weekday=w, bridge=b)
                 for o, (w, b) in zip(ORIGINS, _fr)]


def run(P, origins=None, want_pit=False):
    recs = {k: [] for k in (("new", "cases"), ("new", "deaths"),
                            ("cum", "cases"), ("cum", "deaths"))}
    for origin in (origins or ORIGINS):
        rows = nm.load_rows(origin - datetime.timedelta(days=REPORT_LAG))
        if len(rows) < 40:
            continue
        a_date, ac, ad, hz = nm.frame(rows, origin)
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
                recs[key].append(dict(origin=str(origin), h=h + 1, obs=int(o), med=med,
                                      logerr=float(math.log(o / max(med, 1e-9))),
                                      in50=bool(lo50 <= o <= hi50),
                                      in90=bool(lo90 <= o <= hi90),
                                      pit=float((col < o).mean())))
    out = {}
    for key, rs in recs.items():
        if not rs:
            continue
        le = np.array([r["logerr"] for r in rs])
        # Effective sample size for COVERAGE: the four horizons of one origin share the
        # same level/regime draw and the same realised weeks, so they are NOT four
        # independent tests.  n_origins is the honest denominator for a coverage SE.
        no = len({r["origin"] for r in rs})
        e = dict(n=len(rs), n_origins=no,
                 bias=round(float(le.mean()), 4), mae=round(float(np.abs(le).mean()), 4),
                 rmse=round(float(np.sqrt((le ** 2).mean())), 4),
                 cov50=round(float(np.mean([r["in50"] for r in rs])), 3),
                 cov90=round(float(np.mean([r["in90"] for r in rs])), 3),
                 by_h={str(h): dict(
                     n=len([r for r in rs if r["h"] == h]),
                     bias=round(float(np.mean([r["logerr"] for r in rs if r["h"] == h])), 4),
                     cov50=round(float(np.mean([r["in50"] for r in rs if r["h"] == h])), 2),
                     cov90=round(float(np.mean([r["in90"] for r in rs if r["h"] == h])), 2))
                     for h in (1, 2, 3, 4)})
        e["cov50_se_origins"] = round(math.sqrt(0.25 / max(no, 1)), 3)
        e["cov90_se_origins"] = round(math.sqrt(0.09 / max(no, 1)), 3)
        if want_pit:
            e["pit_deciles"] = [int(x) for x in np.histogram(
                [r["pit"] for r in rs], bins=10, range=(0, 1))[0]]
        out["_".join(key)] = e
    return out


def line(tag, r):
    c, dd = r["new_cases"], r["new_deaths"]
    cc, cd = r.get("cum_cases", {}), r.get("cum_deaths", {})
    print(f"  {tag:<36} C bias {c['bias']:+.4f} MAE {c['mae']:.4f} c50 {c['cov50']:.2f} "
          f"c90 {c['cov90']:.2f} | D bias {dd['bias']:+.4f} MAE {dd['mae']:.4f} "
          f"c50 {dd['cov50']:.2f} c90 {dd['cov90']:.2f} || cum c90 "
          f"{cc.get('cov90',0):.2f}/{cd.get('cov90',0):.2f}")


# ------------------------------------------------------------------ C0 before/after
print("\nC0  SHIPPED candidate vs round 2026-12-22's set, like for like")
OUT["C0"] = {}
for tag, P in (("SHIPPED 2026-12-29", SHIPPED), ("round 2026-12-22 set", PREV)):
    r = run(P); rp = run(P, PLATEAU)
    OUT["C0"][tag] = dict(all=r, plateau=rp)
    line(tag + ", all", r); line(tag + ", plateau", rp)

# ------------------------------------------------------------------ C1 death level
print("\nC1  DEATH_LEVEL_WINDOW_WEIGHTS x RHO_SHRINK_LONG (whole-model framework)")
OUT["C1"] = {}
for tag, dw, s in (("{7:1.0} s=.05", {7: 1.0}, 0.05),
                   ("{7:.4,14:.35,21:.25} s=.05", {7: .4, 14: .35, 21: .25}, 0.05),
                   ("SHIPPED {7:.35,14:.30,21:.20,28:.15} s=.05",
                    {7: .35, 14: .30, 21: .20, 28: .15}, 0.05),
                   ("SHIPPED set s=.00", {7: .35, 14: .30, 21: .20, 28: .15}, 0.00),
                   ("SHIPPED set s=.15", {7: .35, 14: .30, 21: .20, 28: .15}, 0.15),
                   ("equal-4 s=.05", {7: .25, 14: .25, 21: .25, 28: .25}, 0.05),
                   ("{14:1.0} s=.05", {14: 1.0}, 0.05)):
    P = dict(SHIPPED, DEATH_LEVEL_WINDOW_WEIGHTS=dw, RHO_SHRINK_LONG=s)
    est = nm.estimate(FULL, FULL[-1][0], P)
    r = run(P)
    OUT["C1"][tag] = dict(all=r, live_rho=round(est["rho"], 4))
    print(f"  {tag:<44} death bias {r['new_deaths']['bias']:+.4f} "
          f"MAE {r['new_deaths']['mae']:.4f} c50 {r['new_deaths']['cov50']:.2f} "
          f"| live rho {est['rho']:.4f}")

# ------------------------------------------------------------------ C2 widths
print("\nC2  this round's five changes, one at a time and together;"
      " then the trim ladder's two neighbours and REGIME_DF")
OUT["C2"] = {}
BASE_PREV = dict(GROWTH_PERSISTENCE_WEIGHT=0.50,
                 LEVEL_WINDOW_WEIGHTS={7: 0.40, 14: 0.30, 21: 0.20, 28: 0.10},
                 K_DAY_CASES=30.0, K_DAY_DEATHS=37.0,
                 LEVEL_LOGSD=0.059, GROWTH_SD=0.019, RW_SD=0.0131,
                 WIN_SHOCK_SD=0.110, REGIME_SHIFT_SD=0.095,
                 RHO_EPS_SD=0.068, RHO_SLOPE_SD=0.045,
                 HOLIDAY_MISS_PROB=0.10, HOLIDAY_WIN_SHOCK_EXTRA=0.045)
TRIM = dict(LEVEL_LOGSD=0.056, GROWTH_SD=0.018, RW_SD=0.0124,
            WIN_SHOCK_SD=0.1045, REGIME_SHIFT_SD=0.090,
            RHO_EPS_SD=0.065, RHO_SLOPE_SD=0.043)
UNTRIM = dict(LEVEL_LOGSD=0.059, GROWTH_SD=0.019, RW_SD=0.0131,
              WIN_SHOCK_SD=0.110, REGIME_SHIFT_SD=0.095,
              RHO_EPS_SD=0.068, RHO_SLOPE_SD=0.045)
TRIM90 = dict(LEVEL_LOGSD=0.0531, GROWTH_SD=0.0171, RW_SD=0.0118,
              WIN_SHOCK_SD=0.0990, REGIME_SHIFT_SD=0.0855,
              RHO_EPS_SD=0.0612, RHO_SLOPE_SD=0.0405)
W = {
 "round 2026-12-22 set":          dict(BASE_PREV),
 "+ persistence .52 only":        dict(BASE_PREV, GROWTH_PERSISTENCE_WEIGHT=0.52),
 "+ level set {.35,.30,.20,.15}": dict(BASE_PREV,
                                       LEVEL_WINDOW_WEIGHTS={7: .35, 14: .30, 21: .20, 28: .15}),
 "+ K_DAY 38/36 only":            dict(BASE_PREV, K_DAY_CASES=38.0, K_DAY_DEATHS=36.0),
 "+ width trim x0.95 only":       dict(BASE_PREV, **TRIM),
 "+ holiday terms cut only":      dict(BASE_PREV, HOLIDAY_MISS_PROB=0.07,
                                       HOLIDAY_WIN_SHOCK_EXTRA=0.035),
 "ALL FIVE (SHIPPED)":            dict(),
 "SHIPPED but untrimmed widths":  dict(UNTRIM),
 "SHIPPED but trim x0.90":        dict(TRIM90),
 "SHIPPED but RHO_BETA .008":     dict(RHO_BETA=0.008),
 "SHIPPED but RHO_BETA .018":     dict(RHO_BETA=0.018),
 "SHIPPED but RHO_ADJ 1.02":      dict(RHO_ADJ=1.02),
 "SHIPPED but level equal-4":     dict(LEVEL_WINDOW_WEIGHTS={7: .25, 14: .25, 21: .25, 28: .25}),
 "SHIPPED + REGIME_DF 4":         dict(REGIME_DF=4.0),
}
for tag, over in W.items():
    P = dict(SHIPPED); P.update(over)
    r = run(P); OUT["C2"][tag] = r; line(tag, r)

# ------------------------------------------------------------------ C3 scorecard
print("\nC3  final scorecard at the SHIPPED set")
sc = run(SHIPPED, want_pit=True)
scp = run(SHIPPED, PLATEAU, want_pit=True)
OUT["C3"] = dict(all=sc, plateau=scp)
for k in ("new_cases", "new_deaths", "cum_cases", "cum_deaths"):
    e = sc[k]
    print(f"  {k:<11} n {e['n']:>3} ({e['n_origins']} origins)  bias {e['bias']:+.4f}  "
          f"MAE {e['mae']:.4f}  RMSE {e['rmse']:.4f}  cov50 {e['cov50']:.2f} "
          f"(SE {e['cov50_se_origins']:.3f})  cov90 {e['cov90']:.2f} "
          f"(SE {e['cov90_se_origins']:.3f})")
    print(f"              PIT {e['pit_deciles']}  byh c50 " +
          " ".join(f"{h}:{e['by_h'][h]['cov50']:.2f}" for h in "1234") + "  byh c90 " +
          " ".join(f"{h}:{e['by_h'][h]['cov90']:.2f}" for h in "1234"))
print("  plateau only:")
for k in ("new_cases", "new_deaths"):
    e = scp[k]
    print(f"  {k:<11} n {e['n']:>3} ({e['n_origins']} origins)  bias {e['bias']:+.4f}  "
          f"MAE {e['mae']:.4f}  cov50 {e['cov50']:.2f}  cov90 {e['cov90']:.2f}")

# ------------------------------------------------------------------ C3b baselines
print("\nC3b  the three series-only baselines on IDENTICAL points")
bl = {b: {m: [] for m in ("cases", "deaths")} for b in ("B1", "B2", "B3")}
md = {m: [] for m in ("cases", "deaths")}
for origin in ORIGINS:
    rows = nm.load_rows(origin - datetime.timedelta(days=REPORT_LAG))
    if len(rows) < 40:
        continue
    a_date, ac, ad, hz = nm.frame(rows, origin)
    base = nm.baselines(rows, a_date, hz)
    if base is None:
        continue
    est = nm.estimate(rows, a_date, SHIPPED)
    sim = nm.simulate(est, a_date, hz, SHIPPED, n_paths=N_PATHS_BT,
                      seed=int(origin.strftime("%Y%m%d")))
    ends = [a_date] + list(hz)
    for mi, (mname, rep, arr) in enumerate((("cases", REP_C, sim["new_c"]),
                                            ("deaths", REP_D, sim["new_d"]))):
        for h in range(4):
            s, e = ends[h], ends[h + 1]
            if not (s in rep and e in rep and e <= LAST):
                continue
            o = rep[e] - rep[s]
            if o <= 0:
                continue
            md[mname].append(math.log(o / max(float(np.median(arr[:, h])), 1e-9)))
            for b in ("B1", "B2", "B3"):
                bl[b][mname].append(math.log(o / max(base[b][mname][h], 1e-9)))
OUT["C3b"] = {}
for name, src in (("SHIPPED", md),) + tuple((b, bl[b]) for b in ("B1", "B2", "B3")):
    row = {}
    for m in ("cases", "deaths"):
        a = np.array(src[m])
        row[m] = dict(n=len(a), bias=round(float(a.mean()), 4),
                      mae=round(float(np.abs(a).mean()), 4),
                      rmse=round(float(np.sqrt((a ** 2).mean())), 4))
    OUT["C3b"][name] = row
    print(f"  {name:<9} cases  n {row['cases']['n']:>3} bias {row['cases']['bias']:+.4f} "
          f"MAE {row['cases']['mae']:.4f} RMSE {row['cases']['rmse']:.4f} | "
          f"deaths bias {row['deaths']['bias']:+.4f} MAE {row['deaths']['mae']:.4f} "
          f"RMSE {row['deaths']['rmse']:.4f}")


# ------------------------------------------------------------------ C3c  WIS
# "Beat the baselines" done properly.  MAE of a median compares two POINTS; the
# shipped object is a DISTRIBUTION.  The weighted interval score (Bracher et al.
# 2021) is the standard proper score that puts the two on one scale: for a point
# forecast WIS reduces exactly to the absolute error, so B1/B2/B3 are scored as the
# point forecasts they are, and the shipped model is scored on the same 19 quantile
# levels it actually publishes.  Lower is better; units are counts.
print("\nC3c  weighted interval score, shipped distribution vs baseline points")
ALPHAS = [0.9, 0.8, 0.7, 0.6, 0.5, 0.4, 0.3, 0.2, 0.1]   # central interval widths


def wis_from_quantiles(qs, y):
    """qs: dict alpha -> (lo, hi) plus qs['med']; y: observation."""
    K = len(ALPHAS)
    tot = 0.5 * abs(y - qs["med"])
    for a in ALPHAS:
        lo, hi = qs[a]
        alpha = 1.0 - a                      # total tail mass
        iscore = (hi - lo) + (2.0 / alpha) * (lo - y) * (y < lo) \
                 + (2.0 / alpha) * (y - hi) * (y > hi)
        tot += (alpha / 2.0) * iscore
    return tot / (K + 0.5)


wis = {k: {m: [] for m in ("cases", "deaths")}
       for k in ("SHIPPED", "B1", "B2", "B3")}
for origin in ORIGINS:
    rows = nm.load_rows(origin - datetime.timedelta(days=REPORT_LAG))
    if len(rows) < 40:
        continue
    a_date, ac, ad, hz = nm.frame(rows, origin)
    base = nm.baselines(rows, a_date, hz)
    if base is None:
        continue
    est = nm.estimate(rows, a_date, SHIPPED)
    sim = nm.simulate(est, a_date, hz, SHIPPED, n_paths=N_PATHS_BT,
                      seed=int(origin.strftime("%Y%m%d")))
    ends = [a_date] + list(hz)
    for mname, rep, arr in (("cases", REP_C, sim["new_c"]),
                            ("deaths", REP_D, sim["new_d"])):
        for h in range(4):
            s_, e_ = ends[h], ends[h + 1]
            if not (s_ in rep and e_ in rep and e_ <= LAST):
                continue
            y = rep[e_] - rep[s_]
            if y <= 0:
                continue
            col = arr[:, h]
            qs = {"med": float(np.median(col))}
            for a in ALPHAS:
                qs[a] = tuple(np.percentile(col, [50 - 50 * a, 50 + 50 * a]))
            wis["SHIPPED"][mname].append(wis_from_quantiles(qs, y))
            for b in ("B1", "B2", "B3"):
                wis[b][mname].append(abs(y - base[b][mname][h]))
OUT["C3c_wis"] = {}
for name in ("SHIPPED", "B1", "B2", "B3"):
    row = {m: dict(n=len(wis[name][m]),
                   wis=round(float(np.mean(wis[name][m])), 2),
                   median=round(float(np.median(wis[name][m])), 2))
           for m in ("cases", "deaths")}
    OUT["C3c_wis"][name] = row
    print(f"  {name:<9} cases  n {row['cases']['n']:>3} meanWIS {row['cases']['wis']:>7.2f} "
          f"medWIS {row['cases']['median']:>7.2f} | deaths meanWIS "
          f"{row['deaths']['wis']:>7.2f} medWIS {row['deaths']['median']:>7.2f}")
ref = OUT["C3c_wis"]["SHIPPED"]
for name in ("B1", "B2", "B3"):
    for m in ("cases", "deaths"):
        r = OUT["C3c_wis"][name][m]["wis"] / ref[m]["wis"]
        print(f"    relative WIS {name} / SHIPPED, {m:<6} {r:.3f}"
              f"   ({'shipped better' if r > 1 else 'BASELINE better'})")

p = os.path.join(HERE, "numbers_confirm_2026-12-29.json")
with open(p, "w") as f:
    json.dump(OUT, f, indent=1, default=str)
print("\nwrote", p)
