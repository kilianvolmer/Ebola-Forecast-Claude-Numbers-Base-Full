#!/usr/bin/env python3
"""Rolling-origin backtest of the SHIPPED generator, round 2026-10-20.

Replays numbers_model_2026-10-20.estimate() + .simulate() at historical pseudo forecast
dates.  At each origin the series is truncated at (origin - REPORT_LAG) days, because at
real forecast time the feed lags the forecast date; REPORT_LAG = 2 reproduces THIS round's
frame exactly (forecast_date Tuesday, anchor the preceding Sunday, +1 a 7-day Sun->Sun
bridging interval, +2..+4 seven-day Sun->Sun windows).

PART A  central-path accuracy vs GROWTH_PERSISTENCE_WEIGHT        (deterministic, cheap)
PART A2 central-path accuracy of the three SERIES-ONLY BASELINES  (the bar to beat)
PART A3 central-path accuracy vs the GROWTH_WINDOW_WEIGHTS set
PART A4 central-path accuracy vs the LEVEL_WINDOW_WEIGHTS set
PART B  full predictive distribution under the shipped parameters
PART C  width sweep GROWTH_SD x WIN_SHOCK_SD
PART D  LEVEL_LOGSD x REGIME_SHIFT_SD
PART E  RHO_ADJ sweep (death bias)
PART F  REPORT_LAG = 3 sensitivity
"""
from __future__ import annotations
import datetime, importlib.util, json, math, os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = "/home/user/Ebola-Forecast-Claude-Numbers-Base-Full"
spec = importlib.util.spec_from_file_location("nm", os.path.join(HERE, "numbers_model_2026-10-20.py"))
nm = importlib.util.module_from_spec(spec); spec.loader.exec_module(nm)

CUTOFF = datetime.date(2026, 10, 20)
FULL = nm.load_series(CUTOFF)
FULL_MAP = {d: (c, k) for d, c, k in FULL}
LAST = FULL[-1][0]
REPORT_LAG = int(os.environ.get("REPORT_LAG", "2"))

ORIGIN_START = datetime.date(2026, 6, 30)     # first Tuesday with >= 6 weeks of history
ORIGIN_END = datetime.date(2026, 10, 13)      # last Tuesday whose +1 is already reported
ORIGINS = []
d = ORIGIN_START
while d <= ORIGIN_END:
    ORIGINS.append(d)
    d += datetime.timedelta(days=7)

N_BT = int(os.environ.get("N_BT", "20000"))

# Alternative growth-window weight sets compared in PART A3.
WINDOW_SETS = {
    "shipped 14-56 spread":   {14: 0.12, 21: 0.12, 28: 0.12, 35: 0.16, 42: 0.16, 49: 0.16, 56: 0.16},
    "prior round 10..56":     {10: 0.10, 14: 0.15, 21: 0.20, 28: 0.25, 42: 0.15, 56: 0.15},
    "short-weighted":         {7: 0.20, 10: 0.20, 14: 0.25, 21: 0.20, 28: 0.15},
    "long-weighted":          {28: 0.10, 35: 0.15, 42: 0.20, 49: 0.25, 56: 0.30},
    "equal 14/21/28/42/56":   {14: 0.20, 21: 0.20, 28: 0.20, 42: 0.20, 56: 0.20},
    "medium only 21/35/49":   {21: 0.34, 35: 0.33, 49: 0.33},
}
LEVEL_SETS = {
    "shipped 7/14/21/28":     {7: 0.35, 14: 0.30, 21: 0.20, 28: 0.15},
    "prior round 7/10/14/21": {7: 0.40, 10: 0.25, 14: 0.20, 21: 0.15},
    "7-day only":             {7: 1.00},
    "flat 7/14/21/28":        {7: 0.25, 14: 0.25, 21: 0.25, 28: 0.25},
    "long 14/21/28/42":       {14: 0.30, 21: 0.30, 28: 0.25, 42: 0.15},
}


def targets(origin, lag=None):
    """(obs, anchor_date, horizons, [(i, metric_idx, win_start, win_end, actual)])."""
    lag = REPORT_LAG if lag is None else lag
    vis = origin - datetime.timedelta(days=lag)
    obs = [r for r in FULL if r[0] <= vis]
    if len(obs) < 30:
        return None
    ad, ac, adh, h = nm.frame(obs, origin)
    tg = []
    for i, hd in enumerate(h):
        ws = ad if i == 0 else h[i - 1]          # +1 bridges from the anchor; +2..+4 are 7-day
        if ws not in FULL_MAP or hd not in FULL_MAP:
            continue
        for mi in (0, 1):
            tg.append((i, mi, ws, hd, FULL_MAP[hd][mi] - FULL_MAP[ws][mi]))
    return obs, ad, h, tg


def central_path(est, ad, h, P):
    """Deterministic central new-case / new-death path (no noise)."""
    T = (h[-1] - ad).days
    mu, s = [], 0.0
    for k in range(1, T + 1):
        s += P["DAMP"] ** ((k - 1) / 7.0)
        mu.append(est["L0"] * math.exp(est["r0"] * s))
    lag = int(P["DEATH_LAG_DAYS"])
    mu_d = [est["L0"]] * lag + mu[:T - lag] if lag else list(mu)
    out, prev = [], 0
    for bb in [(x - ad).days for x in h]:
        out.append((sum(mu[prev:bb]), est["rho"] * sum(mu_d[prev:bb])))
        prev = bb
    return out


def score_central(make_pred, label, P=None):
    """make_pred(obs, ad, h, P) -> [(cases, deaths)] x4.  Returns bias/MAE over all origins."""
    P = P or dict(nm.PARAMS)
    acc = {0: [], 1: []}; late = {0: [], 1: []}
    for o in ORIGINS:
        t = targets(o)
        if not t:
            continue
        obs, ad, h, tg = t
        cp = make_pred(obs, ad, h, P)
        for i, mi, ws, hd, actual in tg:
            pred = cp[i][mi]
            if pred <= 0 or actual <= 0:
                continue
            e = math.log(actual / pred)
            acc[mi].append(e)
            if i >= 2:
                late[mi].append(e)
    return dict(label=label,
                n=len(acc[0]),
                bias_c=float(np.mean(acc[0])), mae_c=float(np.mean(np.abs(acc[0]))),
                late_c=float(np.mean(late[0])),
                bias_d=float(np.mean(acc[1])), mae_d=float(np.mean(np.abs(acc[1]))),
                late_d=float(np.mean(late[1])))


def model_pred(obs, ad, h, P):
    return central_path(nm.estimate(obs, ad, P), ad, h, P)


def _weekly(obs, ad, n):
    cum = nm.daily_cum(obs)
    out = []
    for i in range(n, 0, -1):
        e = ad - datetime.timedelta(days=7 * (i - 1))
        s = e - datetime.timedelta(days=7)
        if s in cum and e in cum:
            out.append((cum[e][0] - cum[s][0], cum[e][1] - cum[s][1]))
    return out


def baseline_flat(obs, ad, h, P):
    """B1: last 7-day total held constant, scaled to the length of each window."""
    w = _weekly(obs, ad, 1)
    if not w:
        return [(0, 0)] * 4
    c, d = w[-1]
    spans = [(h[0] - ad).days, 7, 7, 7]
    return [(c * s / 7.0, d * s / 7.0) for s in spans]


def baseline_ratio2(obs, ad, h, P):
    """B2: growth of the last two weekly totals continued."""
    w = _weekly(obs, ad, 2)
    if len(w) < 2:
        return baseline_flat(obs, ad, h, P)
    gc = w[1][0] / w[0][0] if w[0][0] > 0 else 1.0
    gd = w[1][1] / w[0][1] if w[0][1] > 0 else 1.0
    gc, gd = min(max(gc, 0.5), 2.0), min(max(gd, 0.5), 2.0)
    spans = [(h[0] - ad).days, 7, 7, 7]
    out, c, d = [], w[1][0], w[1][1]
    for i, s in enumerate(spans):
        k = (s / 7.0) if i == 0 else (i + s / 7.0 - 1 + 1)
        k = (s / 7.0) if i == 0 else (i + 1)
        out.append((c * gc ** k * s / 7.0, d * gd ** k * s / 7.0))
    return out


def baseline_trend8(obs, ad, h, P):
    """B3: 8-week log-linear trend in weekly totals continued."""
    w = _weekly(obs, ad, 8)
    if len(w) < 4:
        return baseline_flat(obs, ad, h, P)
    x = np.arange(len(w), dtype=float)
    gc = math.exp(np.polyfit(x, np.log(np.maximum([a for a, _ in w], 1)), 1)[0])
    gd = math.exp(np.polyfit(x, np.log(np.maximum([b for _, b in w], 1)), 1)[0])
    gc, gd = min(max(gc, 0.5), 2.0), min(max(gd, 0.5), 2.0)
    spans = [(h[0] - ad).days, 7, 7, 7]
    out, c, d = [], w[-1][0], w[-1][1]
    for i, s in enumerate(spans):
        k = (s / 7.0) if i == 0 else (i + 1)
        out.append((c * gc ** k * s / 7.0, d * gd ** k * s / 7.0))
    return out


def score_dist(P, n=None, label="", verbose=True, seed_base=7000, lag=None):
    n = n or N_BT
    rec = {0: [], 1: []}
    per = {(i, mi): [] for i in range(4) for mi in (0, 1)}
    for oi, o in enumerate(ORIGINS):
        t = targets(o, lag=lag)
        if not t:
            continue
        obs, ad, h, tg = t
        est = nm.estimate(obs, ad, P)
        sim = nm.simulate(est, ad, h, P, n_paths=n, seed=seed_base + oi)
        arr = {0: sim["new_c"], 1: sim["new_d"]}
        for i, mi, ws, hd, actual in tg:
            x = arr[mi][:, i]
            med = float(np.median(x))
            if med <= 0 or actual <= 0:
                continue
            pit = float(np.mean(x < actual) + 0.5 * np.mean(x == actual))
            lo50, hi50 = np.percentile(x, [25, 75])
            lo90, hi90 = np.percentile(x, [5, 95])
            r = dict(err=math.log(actual / med), pit=pit,
                     c50=int(lo50 <= actual <= hi50), c90=int(lo90 <= actual <= hi90))
            rec[mi].append(r); per[(i, mi)].append(r)
    out = {}
    for mi, lab in ((0, "cases"), (1, "deaths")):
        R = rec[mi]
        out[lab] = dict(n=len(R), bias=float(np.mean([r["err"] for r in R])),
                        mae=float(np.mean([abs(r["err"]) for r in R])),
                        cov50=float(np.mean([r["c50"] for r in R])),
                        cov90=float(np.mean([r["c90"] for r in R])))
    if verbose:
        print(f"\n{label}")
        for lab in ("cases", "deaths"):
            s = out[lab]
            print(f"  {lab:>6}: n={s['n']:>3} bias={s['bias']:+.3f} MAE={s['mae']:.3f} "
                  f"cov50={s['cov50']:.2f} cov90={s['cov90']:.2f}")
        for mi, lab in ((0, "cases"), (1, "deaths")):
            parts = []
            for i in range(4):
                R = per[(i, mi)]
                if R:
                    parts.append(f"+{i+1}:n={len(R)},b={np.mean([r['err'] for r in R]):+.2f},"
                                 f"c50={np.mean([r['c50'] for r in R]):.2f},"
                                 f"c90={np.mean([r['c90'] for r in R]):.2f}")
            print(f"    {lab:>6} per-horizon: " + " | ".join(parts))
        for mi, lab in ((0, "cases"), (1, "deaths")):
            dec = np.histogram([r["pit"] for r in rec[mi]], bins=np.linspace(0, 1, 11))[0]
            print(f"    {lab:>6} PIT deciles: {list(dec)}")
    return out, rec, per


def _hdr():
    print(f"{'variant':>26} {'n':>4} {'bias_c':>8} {'MAE_c':>7} {'b+3/4_c':>8} | "
          f"{'bias_d':>8} {'MAE_d':>7} {'b+3/4_d':>8}")


def _row(r):
    print(f"{r['label']:>26} {r['n']:>4} {r['bias_c']:>+8.3f} {r['mae_c']:>7.3f} "
          f"{r['late_c']:>+8.3f} | {r['bias_d']:>+8.3f} {r['mae_d']:>7.3f} {r['late_d']:>+8.3f}")


if __name__ == "__main__":
    RES = {}
    print(f"origins: {len(ORIGINS)} Tuesdays {ORIGINS[0]} .. {ORIGINS[-1]}   "
          f"REPORT_LAG={REPORT_LAG}d   series through {LAST}")
    t0 = targets(ORIGINS[-1])
    print(f"  example (last origin {ORIGINS[-1]}): anchor {t0[1]} ({t0[1].strftime('%A')}), "
          f"horizons {[str(x) for x in t0[2]]}, +1 spans {(t0[2][0]-t0[1]).days} days")

    print()
    print("=" * 96)
    print("PART A -- central-path accuracy vs GROWTH_PERSISTENCE_WEIGHT")
    print("=" * 96)
    _hdr()
    rowsA = {}
    for w in (0.0, 0.15, 0.30, 0.40, 0.50, 0.60, 0.70, 0.85, 1.0):
        P = dict(nm.PARAMS); P["GROWTH_PERSISTENCE_WEIGHT"] = w
        r = score_central(model_pred, f"persistence w={w:.2f}", P)
        rowsA[w] = r; _row(r)
    RES["partA"] = rowsA

    print()
    print("=" * 96)
    print("PART A2 -- SERIES-ONLY BASELINES (the bar the forecast must beat)")
    print("=" * 96)
    _hdr()
    rowsB = {}
    for fn, lab in ((baseline_flat, "B1 flat 7-day total"),
                    (baseline_ratio2, "B2 last-2-week growth"),
                    (baseline_trend8, "B3 8-week log trend"),
                    (model_pred, "MODEL (shipped params)")):
        r = score_central(fn, lab)
        rowsB[lab] = r; _row(r)
    RES["partA2"] = rowsB

    print()
    print("=" * 96)
    print("PART A3 -- central-path accuracy vs the GROWTH_WINDOW_WEIGHTS set")
    print("=" * 96)
    _hdr()
    rowsC = {}
    for name, ws in WINDOW_SETS.items():
        P = dict(nm.PARAMS); P["GROWTH_WINDOW_WEIGHTS"] = ws
        r = score_central(model_pred, name, P)
        rowsC[name] = r; _row(r)
    RES["partA3"] = rowsC

    print()
    print("=" * 96)
    print("PART A4 -- central-path accuracy vs the LEVEL_WINDOW_WEIGHTS set")
    print("=" * 96)
    _hdr()
    rowsD = {}
    for name, ws in LEVEL_SETS.items():
        P = dict(nm.PARAMS); P["LEVEL_WINDOW_WEIGHTS"] = ws
        r = score_central(model_pred, name, P)
        rowsD[name] = r; _row(r)
    RES["partA4"] = rowsD

    print()
    print("=" * 96)
    print("PART B -- shipped parameters, full predictive distribution")
    print("=" * 96)
    oB, _, _ = score_dist(dict(nm.PARAMS), label="SHIPPED")
    RES["partB"] = oB

    print()
    print("=" * 96)
    print("PART C -- width sweep: GROWTH_SD x WIN_SHOCK_SD")
    print("=" * 96)
    print(f"{'gSD':>7} {'wSD':>6} | {'c_bias':>7} {'c50':>5} {'c90':>5} | {'d_bias':>7} {'d50':>5} {'d90':>5}")
    rowsE = {}
    for g in (0.014, 0.019, 0.024, 0.029):
        for w in (0.070, 0.100, 0.130, 0.160):
            P = dict(nm.PARAMS); P["GROWTH_SD"] = g; P["WIN_SHOCK_SD"] = w
            o, _, _ = score_dist(P, n=8000, verbose=False)
            rowsE[f"{g}_{w}"] = o
            print(f"{g:>7.3f} {w:>6.3f} | {o['cases']['bias']:>+7.3f} {o['cases']['cov50']:>5.2f} "
                  f"{o['cases']['cov90']:>5.2f} | {o['deaths']['bias']:>+7.3f} "
                  f"{o['deaths']['cov50']:>5.2f} {o['deaths']['cov90']:>5.2f}")
    RES["partC"] = rowsE

    print()
    print("=" * 96)
    print("PART D -- LEVEL_LOGSD x REGIME_SHIFT_SD")
    print("=" * 96)
    print(f"{'lSD':>7} {'rSD':>6} | {'c50':>5} {'c90':>5} | {'d50':>5} {'d90':>5}")
    for l in (0.050, 0.075, 0.100):
        for rr in (0.030, 0.050, 0.070):
            P = dict(nm.PARAMS); P["LEVEL_LOGSD"] = l; P["REGIME_SHIFT_SD"] = rr
            o, _, _ = score_dist(P, n=8000, verbose=False)
            print(f"{l:>7.3f} {rr:>6.3f} | {o['cases']['cov50']:>5.2f} {o['cases']['cov90']:>5.2f} "
                  f"| {o['deaths']['cov50']:>5.2f} {o['deaths']['cov90']:>5.2f}")

    print()
    print("=" * 96)
    print("PART E -- RHO_ADJ sweep (death bias)")
    print("=" * 96)
    rowsF = {}
    for ra in (0.96, 0.98, 0.995, 1.01, 1.03):
        P = dict(nm.PARAMS); P["RHO_ADJ"] = ra
        o, _, _ = score_dist(P, n=8000, verbose=False)
        rowsF[ra] = o
        print(f"  RHO_ADJ={ra:.3f}  death bias={o['deaths']['bias']:+.3f}  "
              f"cov50={o['deaths']['cov50']:.2f} cov90={o['deaths']['cov90']:.2f}  "
              f"(case bias {o['cases']['bias']:+.3f})")
    RES["partE"] = rowsF

    print()
    print("=" * 96)
    print("PART G -- death structure: DEATH_LEVEL_MODE, K_DAY_DEATHS, RHO_EPS_SD")
    print("=" * 96)
    print(f"{'mode':>8} {'kD':>6} {'rhoEps':>7} {'coup':>5} | {'d_bias':>7} {'d_MAE':>6} {'d50':>5} {'d90':>5}")
    rowsG = {}
    for mode in ("ratio", "direct"):
        for kd, re_, cp in ((120.0, 0.025, 0.85), (60.0, 0.025, 0.85), (40.0, 0.025, 0.85),
                            (40.0, 0.045, 0.85), (40.0, 0.045, 0.60), (25.0, 0.045, 0.85)):
            P = dict(nm.PARAMS)
            P["DEATH_LEVEL_MODE"] = mode; P["K_DAY_DEATHS"] = kd
            P["RHO_EPS_SD"] = re_; P["DEATH_CASE_NOISE_SHARE"] = cp
            o, _, _ = score_dist(P, n=8000, verbose=False)
            rowsG[f"{mode}_{kd}_{re_}_{cp}"] = o
            print(f"{mode:>8} {kd:>6.0f} {re_:>7.3f} {cp:>5.2f} | {o['deaths']['bias']:>+7.3f} "
                  f"{o['deaths']['mae']:>6.3f} {o['deaths']['cov50']:>5.2f} {o['deaths']['cov90']:>5.2f}")
    RES["partG"] = rowsG

    print()
    print("=" * 96)
    print("PART G2 -- central death accuracy, ratio vs direct (vs baseline B1)")
    print("=" * 96)
    _hdr()
    for mode in ("ratio", "direct"):
        P = dict(nm.PARAMS); P["DEATH_LEVEL_MODE"] = mode
        _row(score_central(model_pred, f"MODEL death={mode}", P))
    _row(score_central(baseline_flat, "B1 flat 7-day total"))

    print()
    print("=" * 96)
    print("PART F -- REPORT_LAG = 3 sensitivity (shipped params)")
    print("=" * 96)
    o3, _, _ = score_dist(dict(nm.PARAMS), label="SHIPPED, lag 3", lag=3)
    RES["partF"] = o3

    with open(os.path.join(ROOT, "reasoning/code/numbers_backtest_2026-10-20.json"), "w") as f:
        json.dump(RES, f, indent=1, default=str)
    print("\nwrote reasoning/code/numbers_backtest_2026-10-20.json")
