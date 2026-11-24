#!/usr/bin/env python3
"""THE JUDGMENT CALL OF ROUND 2026-11-24: do reported DEATHS decline with reported
CASES, or do they hold flat while cases ease?

Why this question is live.  The shipped model builds deaths as

    new_deaths(window) = rho_path x (case intensity over the window)

so the death forecast inherits the CASE growth rate r0 in full.  If the two metrics
are actually drifting apart -- cases easing, deaths flat -- then the death side is
biased DOWN by construction, and the bias compounds with horizon.  Three independent
readings say exactly that is happening:

  * the whole-model rolling-origin backtest (numbers_backtest_2026-11-24.py PART B,
    21 origins at REPORT_LAG = 4) puts case `new` bias at +0.0067 -- well centred --
    while death `new` bias is +0.0577, i.e. deaths under-predicted by ~5.9%.  The
    death bias stays in the +0.05..+0.06 band at EVERY death-level window set and at
    EVERY RHO_SHRINK_LONG setting (PART A4/A5), so it is not a window-set artefact;
  * the SHIPPED-forecast record (numbers_priorcheck_2026-11-24.json) has case bias
    +0.0068 over 58 closed windows and death bias +0.0308 -- same sign, same story;
  * the trailing death:case ratio rises monotonically as the window shortens:
    70 d 0.5029, 56 d 0.5097, 42 d 0.5126, 28 d 0.5154, 21 d 0.5319, 14 d 0.5351,
    7 d 0.5448.

The model already carries the parameter for this: RHO_BETA, the RELATIVE weekly drift
of rho.  It has been sitting at -0.002 (a slight DOWNWARD drift) since it was
introduced.  This script measures what it should be, and scores it.

PART A  Direct measurement of the death-minus-case growth differential:
        A1 interval-censored QP log-linear growth of each metric, same windows;
        A2 OLS on log weekly d/c over trailing 6/8/10/12/14/18 weeks, with t;
        A3 the same differential computed as (death weekly factor)/(case weekly
           factor) from the weekly-total regressions.
PART B  Whole-model rolling-origin sweep of RHO_BETA, all origins and plateau-only.
PART C  Is the death bias period-specific?  Bias by origin block and by horizon,
        at RHO_BETA = -0.002 and at the candidate value.
PART D  RHO_ADJ sweep, for comparison -- a LEVEL correction instead of a DRIFT one.
        Reported so the choice between "shift the level" and "tilt the slope" is
        made with numbers.  A level shift cannot be right if the gap grows with
        horizon, which PART C tests directly.

Writes reasoning/code/numbers_rhodrift_2026-11-24.json.  Reads only the in-repo series.
"""
from __future__ import annotations
import datetime, importlib.util, json, math, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location(
    "nm", os.path.join(HERE, "numbers_model_2026-11-24.py"))
nm = importlib.util.module_from_spec(_s); _s.loader.exec_module(nm)

REPORT_LAG = 4                 # reproduces this round's frame: Friday anchor, 9-day +1
N_PATHS_BT = 40_000
FD = datetime.date(2026, 11, 24)
OUT = {}

FULL = nm.load_rows(FD)
LAST = FULL[-1][0]
REP_C = {r[0]: r[1] for r in FULL if r[1] is not None}
REP_D = {r[0]: r[2] for r in FULL if r[2] is not None}
PC, PD = nm.metric_points(FULL, nm.CASES), nm.metric_points(FULL, nm.DEATHS)
CUMC, CUMD = nm.cum_of(PC), nm.cum_of(PD)
ANCHOR = FULL[-1][0]

ORIGINS, d = [], datetime.date(2026, 6, 30)
while d <= datetime.date(2026, 11, 17):
    ORIGINS.append(d); d += datetime.timedelta(days=7)
# "plateau" = origins whose anchor sits inside the flat stretch that began 2026-09-26
PLATEAU = [o for o in ORIGINS if o >= datetime.date(2026, 9, 8)]
print(f"{len(ORIGINS)} origins {ORIGINS[0]}..{ORIGINS[-1]};  "
      f"{len(PLATEAU)} plateau {PLATEAU[0]}..{PLATEAU[-1]};  REPORT_LAG={REPORT_LAG}")


# =================================================================== PART A
def wtot(cum, end, off):
    """Total over the 7 days ending `off` weeks before `end`, or None."""
    a = end - datetime.timedelta(days=7 * (off + 1))
    b = end - datetime.timedelta(days=7 * off)
    if a not in cum or b not in cum:
        return None
    return cum[b] - cum[a]


print("\nPART A1  QP growth of each metric over the SAME trailing windows")
ivc, ivd = nm.intervals_of(PC), nm.intervals_of(PD)
a1 = {}
for W in (14, 21, 28, 35, 42, 49, 56, 70, 84):
    lo = ANCHOR - datetime.timedelta(days=W)
    sc = [iv for iv in ivc if iv[1] > lo and iv[1] != nm.DUMP_END]
    sd = [iv for iv in ivd if iv[1] > lo and iv[1] != nm.DUMP_END]
    fc, fd = nm.qp_growth(sc, ANCHOR), nm.qp_growth(sd, ANCHOR)
    if fc is None or fd is None:
        continue
    diff = fd[0] - fc[0]
    a1[W] = dict(case_r=round(fc[0], 7), death_r=round(fd[0], 7),
                 diff_per_day=round(diff, 7),
                 diff_weekly=round(math.exp(diff * 7), 5),
                 case_t=round(fc[0] / fc[1], 3) if fc[1] else None,
                 death_t=round(fd[0] / fd[1], 3) if fd[1] else None)
    print(f"  W={W:3d}  case r {fc[0]:+.6f}  death r {fd[0]:+.6f}  "
          f"diff {diff:+.6f}/day  = x{math.exp(diff*7):.5f}/week   "
          f"(t_case {fc[0]/fc[1]:+.2f}, t_death {fd[0]/fd[1]:+.2f})")
OUT["A1_qp_differential"] = a1
# the GROWTH_WINDOW_WEIGHTS-weighted differential, i.e. the one the model would see
gw = nm.PARAMS["GROWTH_WINDOW_WEIGHTS"]
num = sum(w * a1[W]["diff_per_day"] for W, w in gw.items() if W in a1)
den = sum(w for W, w in gw.items() if W in a1)
OUT["A1_weighted_diff_per_day"] = round(num / den, 7)
OUT["A1_weighted_diff_weekly"] = round(math.exp(num / den * 7), 5)
print(f"  GROWTH_WINDOW_WEIGHTS-weighted differential: {num/den:+.6f}/day "
      f"= x{math.exp(num/den*7):.5f}/week")

print("\nPART A2  OLS on log weekly d/c, trailing N weeks (t on the slope)")
a2 = {}
ratios_all = []
for off in range(0, 20):
    c, k = wtot(CUMC, ANCHOR, off), wtot(CUMD, ANCHOR, off)
    if c is None or k is None or c <= 0 or k <= 0:
        break
    ratios_all.append((off, k / c))
ratios_all.reverse()
OUT["A2_weekly_ratios_oldest_first"] = [
    dict(weeks_before_anchor=o, ratio=round(r, 5)) for o, r in ratios_all]
for N in (6, 8, 10, 12, 14, 18):
    sub = ratios_all[-N:] if len(ratios_all) >= N else None
    if sub is None:
        continue
    x = np.arange(len(sub), dtype=float)
    y = np.log(np.array([r for _, r in sub]))
    b, a = np.polyfit(x, y, 1)
    resid = y - (a + b * x)
    s2 = resid @ resid / max(len(x) - 2, 1)
    se = math.sqrt(s2 / ((x - x.mean()) @ (x - x.mean()))) if len(x) > 2 else float("nan")
    a2[N] = dict(weekly_factor=round(math.exp(b), 5), slope=round(b, 6),
                 se=round(se, 6), t=round(b / se, 3) if se else None,
                 resid_logsd=round(float(np.std(resid, ddof=2)), 5))
    print(f"  last {N:2d} weeks  d/c weekly x{math.exp(b):.5f}  "
          f"slope {b:+.5f}  t {b/se:+.2f}  resid logsd {np.std(resid, ddof=2):.4f}")
OUT["A2_ratio_ols"] = a2

print("\nPART A3  weekly-total log-linear regressions, death factor / case factor")
a3 = {}
for N in (6, 8, 10, 12, 14, 18):
    wc = [wtot(CUMC, ANCHOR, o) for o in range(N)]
    wd = [wtot(CUMD, ANCHOR, o) for o in range(N)]
    if any(v is None or v <= 0 for v in wc + wd):
        continue
    wc.reverse(); wd.reverse()
    x = np.arange(N, dtype=float)
    bc = np.polyfit(x, np.log(wc), 1)[0]
    bd = np.polyfit(x, np.log(wd), 1)[0]
    a3[N] = dict(case_weekly=round(math.exp(bc), 5), death_weekly=round(math.exp(bd), 5),
                 ratio_weekly=round(math.exp(bd - bc), 5))
    print(f"  last {N:2d} weeks  cases x{math.exp(bc):.5f}  deaths x{math.exp(bd):.5f}"
          f"   -> d/c x{math.exp(bd-bc):.5f}/week")
OUT["A3_weekly_regression_differential"] = a3


# =================================================================== backtest rig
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


def run(P, origins=None, keep=False):
    recs = {("new", "cases"): [], ("new", "deaths"): [],
            ("cum", "cases"): [], ("cum", "deaths"): []}
    for origin in (origins or ORIGINS):
        fr = frame_at(origin)
        if fr is None:
            continue
        rows, a_date, ac, ad, hz = fr
        est = nm.estimate(rows, a_date, P)
        sim = nm.simulate(est, a_date, hz, P, n_paths=N_PATHS_BT,
                          seed=int(origin.strftime("%Y%m%d")))
        obs = {("new", "cases"): observed_new(a_date, hz, REP_C),
               ("new", "deaths"): observed_new(a_date, hz, REP_D),
               ("cum", "cases"): observed_cum(hz, REP_C),
               ("cum", "deaths"): observed_cum(hz, REP_D)}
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
                recs[key].append(dict(origin=str(origin), h=h + 1, obs=o, med=med,
                                      logerr=math.log(o / max(med, 1e-9)),
                                      in50=bool(q[1] <= o <= q[2]),
                                      in90=bool(q[0] <= o <= q[3])))
    res = {}
    for key, r in recs.items():
        if not r:
            continue
        e = np.array([x["logerr"] for x in r])
        name = f"{key[1]}_{key[0]}"
        res[name] = dict(n=len(r), bias=float(e.mean()), mae=float(np.abs(e).mean()),
                         cov50=float(np.mean([x["in50"] for x in r])),
                         cov90=float(np.mean([x["in90"] for x in r])))
        res[name]["by_horizon"] = {
            h: dict(n=len([x for x in r if x["h"] == h]),
                    bias=float(np.mean([x["logerr"] for x in r if x["h"] == h])),
                    mae=float(np.mean([abs(x["logerr"]) for x in r if x["h"] == h])),
                    cov50=float(np.mean([x["in50"] for x in r if x["h"] == h])),
                    cov90=float(np.mean([x["in90"] for x in r if x["h"] == h])))
            for h in (1, 2, 3, 4) if any(x["h"] == h for x in r)}
        if keep:
            res[name]["records"] = r
    return res


def with_(**kw):
    P = dict(nm.PARAMS); P.update(kw); return P


def dline(tag, r):
    c, d_ = r["cases_new"], r["deaths_new"]
    dc = r.get("deaths_cum")
    byh = d_["by_horizon"]
    print(f"  {tag:22s} DEATHS bias {d_['bias']:+.4f} MAE {d_['mae']:.4f} "
          f"c50 {d_['cov50']:.2f} c90 {d_['cov90']:.2f} | byh bias "
          + " ".join(f"{h}:{byh[h]['bias']:+.3f}" for h in sorted(byh))
          + (f" | cum c90 {dc['cov90']:.2f}" if dc else "")
          + f" | CASES bias {c['bias']:+.4f} MAE {c['mae']:.4f}")


# =================================================================== PART B
print("\nPART B  RHO_BETA sweep (relative weekly drift of rho)")
OUT["B_rho_beta"] = {}
for rb in (-0.002, 0.000, 0.004, 0.006, 0.008, 0.010, 0.012, 0.016):
    r = run(with_(RHO_BETA=rb))
    OUT["B_rho_beta"][f"{rb:+.3f}"] = r
    dline(f"RHO_BETA {rb:+.3f}", r)

print("\nPART B2  RHO_BETA sweep, PLATEAU origins only")
OUT["B2_rho_beta_plateau"] = {}
for rb in (-0.002, 0.004, 0.008, 0.012, 0.016):
    r = run(with_(RHO_BETA=rb), origins=PLATEAU)
    OUT["B2_rho_beta_plateau"][f"{rb:+.3f}"] = r
    dline(f"plateau {rb:+.3f}", r)


# =================================================================== PART C
print("\nPART C  is the death bias period-specific, and does it grow with horizon?")
OUT["C_blocks"] = {}
for tag, rb in (("RHO_BETA -0.002 (prev round)", -0.002),
                ("RHO_BETA +0.004 (SHIPPED)", 0.004),
                ("RHO_BETA +0.008", 0.008)):
    r = run(with_(RHO_BETA=rb), keep=True)
    recs = r["deaths_new"].pop("records")
    cr = r["cases_new"].pop("records")
    blocks = {}
    for lo, hi, name in ((datetime.date(2026, 6, 30), datetime.date(2026, 8, 17), "jun30-aug17"),
                         (datetime.date(2026, 8, 18), datetime.date(2026, 9, 28), "aug18-sep28"),
                         (datetime.date(2026, 9, 29), datetime.date(2026, 11, 17), "sep29-nov17")):
        sel = [x for x in recs if lo <= datetime.date.fromisoformat(x["origin"]) <= hi]
        selc = [x for x in cr if lo <= datetime.date.fromisoformat(x["origin"]) <= hi]
        if sel:
            blocks[name] = dict(n=len(sel),
                                death_bias=round(float(np.mean([x["logerr"] for x in sel])), 4),
                                case_bias=round(float(np.mean([x["logerr"] for x in selc])), 4))
    OUT["C_blocks"][tag] = dict(blocks=blocks,
                                death_by_h={h: round(v["bias"], 4) for h, v
                                            in r["deaths_new"]["by_horizon"].items()},
                                case_by_h={h: round(v["bias"], 4) for h, v
                                           in r["cases_new"]["by_horizon"].items()})
    print(f"  {tag}:")
    for k, v in blocks.items():
        print(f"    {k}  n={v['n']:3d}  death bias {v['death_bias']:+.4f}  "
              f"case bias {v['case_bias']:+.4f}")
    print("    death bias by horizon: "
          + " ".join(f"{h}:{v['bias']:+.4f}" for h, v in r["deaths_new"]["by_horizon"].items()))


# =================================================================== PART D
print("\nPART D  RHO_ADJ sweep -- a LEVEL correction, for comparison with the DRIFT one")
OUT["D_rho_adj"] = {}
for ra in (1.000, 1.010, 1.020, 1.030, 1.040):
    r = run(with_(RHO_ADJ=ra))
    OUT["D_rho_adj"][f"{ra:.3f}"] = r
    dline(f"RHO_ADJ {ra:.3f}", r)

print("\nPART D2  the candidate pairing: RHO_BETA with the smoothed death-level set")
OUT["D2_candidates"] = {}
for tag, kw in (
        ("SHIPPED set", dict()),
        ("beta -0.002 (prev)", dict(RHO_BETA=-0.002)),
        ("beta.008 only", dict(RHO_BETA=0.008)),
        ("beta.008 + set + s.10", dict(RHO_BETA=0.008,
                                       DEATH_LEVEL_WINDOW_WEIGHTS={7: .35, 14: .30,
                                                                   21: .20, 28: .15},
                                       RHO_SHRINK_LONG=0.10)),
        ("beta.010 + set + s.10", dict(RHO_BETA=0.010,
                                       DEATH_LEVEL_WINDOW_WEIGHTS={7: .35, 14: .30,
                                                                   21: .20, 28: .15},
                                       RHO_SHRINK_LONG=0.10)),
        ("beta.008 + set + s.00", dict(RHO_BETA=0.008,
                                       DEATH_LEVEL_WINDOW_WEIGHTS={7: .35, 14: .30,
                                                                   21: .20, 28: .15},
                                       RHO_SHRINK_LONG=0.0)),
):
    r = run(with_(**kw))
    rp = run(with_(**kw), origins=PLATEAU)
    OUT["D2_candidates"][tag] = dict(all=r, plateau=rp)
    dline(tag, r)
    dline(tag + " [plat]", rp)

p = os.path.join(HERE, "numbers_rhodrift_2026-11-24.json")
with open(p, "w") as f:
    json.dump(OUT, f, indent=1, default=str)
print("\nwrote", p)
