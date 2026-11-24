#!/usr/bin/env python3
"""Final confirmation for round 2026-11-24: score the CANDIDATE shipped parameter
sets end to end before anything is written to forecasts/.

Everything runs at REPORT_LAG = 4 on Tuesday origins, which reproduces this round's
frame exactly: a FRIDAY anchor and a NINE-day `+1` bridge, then 7-day Sunday-to-Sunday
windows.  21 origins, 2026-06-30 .. 2026-11-17.

C1  death-level window set x shrinkage, scored BOTH ways:
      - whole-model rolling origin (numbers_backtest_2026-11-24.py PART A4: death
        MAE 0.2888 at {7:1.0} -> 0.2969 at equal-4, a 2.8% spread);
      - direct ratio prediction (numbers_rhocheck_2026-11-24.py PART A: 1-week ratio
        MAE 0.03464 at {7:1.0} -> 0.03067 at {14:1.0}, a 13% spread).
    Unlike last round these now point the SAME way, toward smoothing; this block
    measures the candidate {7:.35,14:.30,21:.20,28:.15} at s = 0.05 in both
    frameworks so the choice is reported with numbers rather than asserted.

C2  width candidates, all origins AND plateau origins, including the two terms that
    moved for measured reasons (K_DAY_CASES) and for coverage reasons
    (REGIME_SHIFT_SD, RHO_SLOPE_SD), plus the rejected Student-t regime step.

C3  the final set, full scorecard + PIT + by-horizon, plus the baselines on the
    same points, and the live central path it implies.

Writes reasoning/code/numbers_confirm_2026-11-24.json.  Reads only the in-repo series.
"""
from __future__ import annotations
import datetime, importlib.util, json, math, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location(
    "nm", os.path.join(HERE, "numbers_model_2026-11-24.py"))
nm = importlib.util.module_from_spec(_s); _s.loader.exec_module(nm)

REPORT_LAG = 4
N_PATHS_BT = 40_000
FD = datetime.date(2026, 11, 24)
OUT = {}

FULL = nm.load_rows(FD)
LAST = FULL[-1][0]
REP = {"cases": {r[0]: r[1] for r in FULL if r[1] is not None},
       "deaths": {r[0]: r[2] for r in FULL if r[2] is not None}}
cumc = nm.cum_of(nm.metric_points(FULL, nm.CASES))
cumd = nm.cum_of(nm.metric_points(FULL, nm.DEATHS))

ORIGINS, d = [], datetime.date(2026, 6, 30)
while d <= datetime.date(2026, 11, 17):
    ORIGINS.append(d); d += datetime.timedelta(days=7)
RECENT = [o for o in ORIGINS if o >= datetime.date(2026, 9, 8)]

# ---- the candidate shipped set ---------------------------------------------------
# nm.PARAMS already IS this round's candidate, so SHIPPED is it verbatim: what is
# scored below is exactly what numbers_forecast_2026-11-24.py will write.
SHIPPED = dict(nm.PARAMS)
INHERITED = dict(nm.PARAMS)
INHERITED.update(                       # round 2026-11-17's set, for the before/after
    GROWTH_PERSISTENCE_WEIGHT=0.55,
    DEATH_LEVEL_WINDOW_WEIGHTS={7: 0.45, 14: 0.35, 21: 0.20},
    RHO_SHRINK_LONG=0.15, RHO_BETA=-0.002,
    GROWTH_SD=0.022, LEVEL_LOGSD=0.065, REGIME_SHIFT_SD=0.085,
    WIN_SHOCK_SD=0.135, K_DAY_CASES=30.0,
)
print(f"{len(ORIGINS)} origins {ORIGINS[0]}..{ORIGINS[-1]}, "
      f"{len(RECENT)} plateau, REPORT_LAG={REPORT_LAG}")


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


def with_(base=None, **kw):
    P = dict(base if base is not None else nm.PARAMS); P.update(kw); return P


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
                         rmse=float(np.sqrt((e ** 2).mean())),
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
    print(f"  {tag:32s} C bias {c['bias']:+.4f} MAE {c['mae']:.4f} c50 {c['cov50']:.2f}"
          f" c90 {c['cov90']:.2f} | D bias {d_['bias']:+.4f} MAE {d_['mae']:.4f}"
          f" c50 {d_['cov50']:.2f} c90 {d_['cov90']:.2f}"
          + (f" || cum c50 {cc['cov50']:.2f}/{dc['cov50']:.2f}"
             f" c90 {cc['cov90']:.2f}/{dc['cov90']:.2f}" if cc and dc else ""))


# ====================================================================== C1
print("C1  death-level window set, both measurements")


def ratio_mae(wts, s, weeks):
    """Direct ratio-prediction MAE, exactly the rhocheck construction."""
    LONG = 42
    errs = []
    d0 = datetime.date(2026, 7, 29)
    end = LAST - datetime.timedelta(days=7 * weeks)
    while d0 <= end:
        ok = True
        dacc = cacc = 0.0
        for W, w in wts.items():
            a = d0 - datetime.timedelta(days=W)
            if a not in cumc or d0 not in cumc or a not in cumd or d0 not in cumd:
                ok = False; break
            dacc += w * (cumd[d0] - cumd[a]) / W
            cacc += w * (cumc[d0] - cumc[a]) / W
        a = d0 - datetime.timedelta(days=LONG)
        if ok and a in cumc and (cumc[d0] - cumc[a]) > 0 and cacc > 0:
            rs = dacc / cacc
            rl = (cumd[d0] - cumd[a]) / (cumc[d0] - cumc[a])
            pred = (1 - s) * rs + s * rl
            b = d0 + datetime.timedelta(days=7 * weeks)
            if b in cumc and b in cumd and (cumc[b] - cumc[d0]) > 0:
                errs.append(abs(pred - (cumd[b] - cumd[d0]) / (cumc[b] - cumc[d0])))
        d0 += datetime.timedelta(days=1)
    return float(np.mean(errs)), len(errs)


OUT["C1"] = {}
SH = SHIPPED["RHO_SHRINK_LONG"]
for label, dww, sh in (("{7:1.0} s.05", {7: 1.0}, SH),
                       ("prev-round {7:.45,14:.35,21:.20} s.15",
                        {7: 0.45, 14: 0.35, 21: 0.20}, 0.15),
                       ("{7:.45,14:.35,21:.20} s.05", {7: 0.45, 14: 0.35, 21: 0.20}, SH),
                       ("SHIPPED {7:.35,.30,.20,28:.15} s.05",
                        {7: 0.35, 14: 0.30, 21: 0.20, 28: 0.15}, SH),
                       ("{7:.35,.30,.20,28:.15} s.00",
                        {7: 0.35, 14: 0.30, 21: 0.20, 28: 0.15}, 0.0),
                       ("equal-4 s.05", {7: .25, 14: .25, 21: .25, 28: .25}, SH),
                       ("{14:1.0} s.05", {14: 1.0}, SH)):
    r = score(with_(SHIPPED, DEATH_LEVEL_WINDOW_WEIGHTS=dww, RHO_SHRINK_LONG=sh), ORIGINS)
    m1, n1 = ratio_mae(dww, sh, 1)
    m4, n4 = ratio_mae(dww, sh, 4)
    est = nm.estimate(FULL, FULL[-1][0],
                      with_(SHIPPED, DEATH_LEVEL_WINDOW_WEIGHTS=dww, RHO_SHRINK_LONG=sh))
    OUT["C1"][label] = dict(whole_model=r["deaths_new"], ratio_mae_1wk=m1, n1=n1,
                            ratio_mae_4wk=m4, n4=n4, live_rho=est["rho"],
                            live_rho_short=est["rho_short"])
    print(f"  {label:38s} whole-model death MAE {r['deaths_new']['mae']:.4f}"
          f" bias {r['deaths_new']['bias']:+.4f} | ratio MAE 1wk {m1:.5f} 4wk {m4:.5f}"
          f" | live rho {est['rho']:.4f}")

# ====================================================================== C2
print("\nC2  width candidates")
OUT["C2"] = {}
CANDS = {
    "prev-round g.022 R.085 W.135 k30": dict(GROWTH_SD=0.022, REGIME_SHIFT_SD=0.085,
                                             WIN_SHOCK_SD=0.135, K_DAY_CASES=30.0),
    "prev widths, measured k24":        dict(GROWTH_SD=0.022, REGIME_SHIFT_SD=0.085,
                                             WIN_SHOCK_SD=0.135, K_DAY_CASES=24.0),
    "SHIPPED  g.021 R.095 W.132 k24":   dict(),
    "SHIPPED, REGIME .088":             dict(REGIME_SHIFT_SD=0.088),
    "SHIPPED, REGIME .105":             dict(REGIME_SHIFT_SD=0.105),
    "tighter  g.019 R.088 W.126 k24":   dict(GROWTH_SD=0.019, WIN_SHOCK_SD=0.126),
    "tightest g.017 R.088 W.118 k24":   dict(GROWTH_SD=0.017, WIN_SHOCK_SD=0.118),
    "SHIPPED, RHO_SLOPE_SD .045":       dict(RHO_SLOPE_SD=0.045),
    "SHIPPED, RHO_SLOPE_SD .055":       dict(RHO_SLOPE_SD=0.055),
    "SHIPPED + t(4) regime R.088":      dict(REGIME_DF=4.0),
    "SHIPPED + t(4) regime R.100":      dict(REGIME_SHIFT_SD=0.100, REGIME_DF=4.0),
}
for label, kw in CANDS.items():
    P = with_(SHIPPED, **kw)
    ra = score(P, ORIGINS)
    rr = score(P, RECENT)
    OUT["C2"][label] = dict(all=ra, recent=rr)
    line("ALL    " + label, ra)
    line("RECENT " + label, rr)

# ====================================================================== C3
print("\nC3  FINAL SET scorecard")
rf = score(SHIPPED, ORIGINS, collect_pit=True)
OUT["C3_final_all"] = rf
line("FINAL all origins", rf)
for k in ("cases_new", "deaths_new", "cases_cum", "deaths_cum"):
    print(f"    {k:11s} PIT {rf[k]['pit_deciles']}")
    print(f"    {k:11s} byh " + " ".join(
        f"{h}:c50 {v['cov50']:.2f}/c90 {v['cov90']:.2f}"
        for h, v in rf[k]["by_horizon"].items()))
rfr = score(SHIPPED, RECENT)
OUT["C3_final_recent"] = rfr
line("FINAL plateau origins", rfr)
ri = score(INHERITED, ORIGINS)
OUT["C3_inherited_all"] = ri
line("round 2026-11-17 set, all", ri)
rip = score(INHERITED, RECENT)
OUT["C3_inherited_recent"] = rip
line("round 2026-11-17 set, plateau", rip)

# baselines on the same points as the final set
print("\nC3b  FINAL vs baselines on identical points")
OUT["C3b_baselines"] = {}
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
        est = nm.estimate(rows, a_date, SHIPPED)
        sim = nm.simulate(est, a_date, hz, SHIPPED, n_paths=N_PATHS_BT,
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
    for name, rec in (("FINAL", mrecs), *[(b, brecs[b]) for b in ("B1", "B2", "B3")]):
        blk[name] = {}
        for m in ("cases", "deaths"):
            e = np.array(rec[m])
            blk[name][m] = dict(n=int(len(e)), bias=float(e.mean()),
                                mae=float(np.abs(e).mean()),
                                rmse=float(np.sqrt((e ** 2).mean())))
        print(f"  [{tag:6s}] {name:6s} cases bias {blk[name]['cases']['bias']:+.4f}"
              f" MAE {blk[name]['cases']['mae']:.4f} RMSE {blk[name]['cases']['rmse']:.4f}"
              f" | deaths bias {blk[name]['deaths']['bias']:+.4f}"
              f" MAE {blk[name]['deaths']['mae']:.4f} RMSE {blk[name]['deaths']['rmse']:.4f}")
    OUT["C3b_baselines"][tag] = blk

# live estimate at the shipped set
a_date, A_C, A_D, hz = nm.frame(FULL, FD)
est = nm.estimate(FULL, a_date, SHIPPED)
OUT["live_estimate"] = {k: (v if not isinstance(v, dict) else
                            {str(kk): vv for kk, vv in v.items()})
                        for k, v in est.items()}
OUT["live_baselines"] = nm.baselines(FULL, a_date, hz)
print(f"\nlive: anchor {a_date} cases {A_C} deaths {A_D}  L0 {est['L0']:.4f}"
      f"  r0 {est['r0']:+.6f}  rho {est['rho']:.5f}"
      f"  (short {est['rho_short']:.5f}, long {est['rho_long']:.5f})")

p = os.path.join(HERE, "numbers_confirm_2026-11-24.json")
with open(p, "w") as f:
    json.dump(OUT, f, indent=1, default=str)
print("wrote", p)
