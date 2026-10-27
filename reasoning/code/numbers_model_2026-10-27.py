#!/usr/bin/env python3
"""Shared estimator + simulator for the DRC confirmed case/death numbers forecast.

Round 2026-10-27.  Imported identically by
  numbers_forecast_2026-10-27.py   (the shipped forecast)
  numbers_backtest_2026-10-27.py   (rolling-origin calibration)
  numbers_windowcheck_2026-10-27.py / numbers_trace_2026-10-27.py
so the backtest scores exactly the procedure that ships.

Reads nothing but data/processed/DRC_numerical_data_daily.csv.
Every judgment call is a named entry in PARAMS with the evidence it rests on beside it.

WHAT CHANGED FROM ROUND 2026-10-20
  * The anchor is a SATURDAY, so the +1 bridging interval is 8 days, not 7.  Trailing
    windows of 7/14/21/28 days ending on the anchor are still day-of-week complete
    (a whole number of weeks), which is the property that matters; diag2 block K
    confirms the 8-day +1 window's day-of-week composition is within 0.2% of neutral
    for cases, so no day-of-week correction is applied.
  * The reported death level STEPPED UP in the anchor week (280 deaths vs 225/222/213,
    weekly d/c 0.550 against a previous-8-week mean of 0.487, z = +2.5).  A new named
    parameter RHO_SHRINK_LONG shrinks the short-window-weighted death:case ratio toward
    a long-window ratio, so that one hot week does not propagate at full strength.  The
    amount of shrinkage is chosen by backtest, not asserted.
  * DEATH_LAG_DAYS is now a tuned parameter: diag2 block L finds the case->death
    cross-correlation on rolling 7-day totals peaks at lag 0, not at a positive lag.
"""
from __future__ import annotations
import csv, datetime, math, os
import numpy as np

ROOT = "/home/user/Ebola-Forecast-Claude-Numbers-Base-Full"
SERIES = os.path.join(ROOT, "data/processed/DRC_numerical_data_daily.csv")

# The single bulk reclassification in the record (diag I): 2026-07-22 posted +369 cases
# and +236 deaths against a trailing median of 58/day (x6.4).  It stays in the cumulative
# anchor (the anchor is the *reported* figure) but is excluded from every level / growth /
# ratio / dispersion estimate, in the shipped run and at every backtest origin alike.
DUMP_END = datetime.date(2026, 7, 22)

# ----------------------------------------------------------------------------------
# PARAMETERS.  Values marked [BT] were chosen by numbers_backtest_2026-10-27.py.
# ----------------------------------------------------------------------------------
PARAMS = dict(

    # --- central growth -----------------------------------------------------------
    # Interval-censored quasi-Poisson log-linear fits over each trailing window,
    # averaged with these weights.  The spread of windows IS the robustness device.
    # diag E 2026-10-27: 14 d -0.9%/day-equivalent (x0.939/wk), 21 d x1.039, 28 d x1.026,
    # 35 d x1.050, 42 d x1.024, 49 d x0.985, 56 d x0.977, 70 d x0.977.  The sign still
    # flips with window length, and still for alignment reasons: windows that open on or
    # just after the 2026-09-21..27 trough read positive, windows long enough to contain
    # the mid-August peak read negative.  Weight is spread across short, medium and long.
    GROWTH_WINDOW_WEIGHTS={14: 0.12, 21: 0.12, 28: 0.12, 35: 0.16,
                           42: 0.16, 49: 0.16, 56: 0.16},

    # Shrinkage of the fitted blend toward the naive persistence baseline (r = 0).
    # 0 = pure fitted trend, 1 = pure persistence.  [BT]
    GROWTH_PERSISTENCE_WEIGHT=0.55,

    # Weekly damping of the (drawn) growth rate, symmetric so a drawn rebound damps too.
    # Deceleration is applied to the RATE, never imposed on the LEVEL -- the published
    # rolling-origin evaluation of this outbreak found the saturating Gompertz curve the
    # worst-calibrated candidate at every horizon.
    DAMP=0.85,

    # --- central level ------------------------------------------------------------
    # Trailing-window mean daily rates, each re-centred from its own midpoint to the
    # anchor at r0, then averaged with these weights.  7/14/21/28 are whole numbers of
    # weeks back from the anchor, so each is day-of-week complete.
    LEVEL_WINDOW_WEIGHTS={7: 0.35, 14: 0.30, 21: 0.20, 28: 0.15},

    # --- death level --------------------------------------------------------------
    # "direct": rho = (weighted trailing DEATH rate) / (weighted trailing CASE rate),
    # both over LEVEL_WINDOW_WEIGHTS -- the exact analogue of L0 for cases.
    # "ratio" : rho = weighted trailing deaths/cases ratio over RATIO_WINDOW_WEIGHTS.
    DEATH_LEVEL_MODE="direct",
    RATIO_WINDOW_WEIGHTS={7: 0.20, 14: 0.30, 21: 0.30, 28: 0.20},

    # NEW 2026-10-27.  Shrink the short-weighted rho toward the ratio measured over a
    # long trailing window, which the anchor week cannot dominate.  This is the named
    # judgment call for "how much of the 2026-10-18..24 death step do we carry forward".
    #   rho_raw = (1 - RHO_SHRINK_LONG) * rho_short + RHO_SHRINK_LONG * rho_long
    # RHO_SHRINK_LONG = 0 reproduces the previous round's estimator exactly.  [BT]
    RHO_LONG_WINDOW=42,       # [BT] PART G: 28/35/42/49/56 all give rho_long 0.492-0.498
                              # at this anchor and death MAE within 0.013 of each other.
    RHO_SHRINK_LONG=0.50,     # see numbers_rhocheck_2026-10-27.py.  With the death level
                              # set to the 7-day window, rho_short IS the trailing 7-day
                              # d/c (0.5501) and rho_long the trailing 42-day d/c (0.4942),
                              # so (1 - RHO_SHRINK_LONG) is literally the fraction of a
                              # weekly ratio excursion carried into the forecast.
                              # Evidence, four ways and genuinely in conflict:
                              #   model-free, |z|>=1.5 excursions keep  0.37 (mean) / 0.44
                              #     (median) of the deviation next week  -> shrink 0.56-0.63
                              #   full-record interleaved AR(1) on log weekly d/c: phi 0.58
                              #     +/- 0.13                              -> shrink 0.42
                              #   last-13-week anchor-aligned AR(1): phi -0.10 (n=13, se
                              #     ~0.3)                                 -> shrink ~1.0
                              #   unconditional backtest death MAE is monotone in favour of
                              #     shrink 0 (0.297 at 0, 0.333 at 0.45)  -> shrink 0
                              # 0.50 is the midpoint of the first two, which are the two
                              # estimates aimed at the quantity actually in question.  The
                              # backtest cost of taking it is +0.035 death bias and +0.036
                              # death MAE, stated in the reasoning rather than hidden.

    # NEW 2026-10-27.  The death LEVEL may be smoothed differently from the case level.
    # None = use LEVEL_WINDOW_WEIGHTS for both (the previous round's behaviour).  Backtest
    # PART A4 found the death side prefers a shorter, more recency-weighted level than the
    # case side does, so this is given its own named set rather than being forced to share.
    DEATH_LEVEL_WINDOW_WEIGHTS={7: 1.0},   # [BT]

    RHO_ADJ=1.000,            # [BT] residual lag / bias correction on the death level
    RHO_BETA=-0.002,          # relative drift of rho per week (fat-tailed, both signs)
    RHO_SLOPE_SD=0.012,       # sd of that weekly relative drift
    RHO_EPS_SD=0.060,         # [BT] per-window ratio noise.  The last 13 anchor-aligned
                              # weekly d/c readings are .460 .555 .561 .557 .510 .469 .503
                              # .475 .511 .447 .512 .472 .550 -- log-sd about 0.07 over 13
                              # weeks, 0.05 over the last 8 before the anchor week.
    RHO_EPS_DF=4.0,           # [BT] Student-t degrees of freedom for that per-window
                              # ratio noise (None = Gaussian).  The backtest death PIT
                              # histogram has a decile-10 bulge -- occasional large
                              # UNDER-predictions -- which a fat upper tail is the right
                              # repair for, rather than a uniformly wider Gaussian.
    RHO_MIN=0.25, RHO_MAX=0.80,
    DEATH_LAG_DAYS=0,         # [BT] diag2 L: corr(log 7-day cases, log 7-day deaths)
                              # peaks at lag 0 (0.960) and falls monotonically with lag.
                              # In a sitrep ledger deaths and cases are posted together.
    DEATH_CASE_NOISE_SHARE=0.85,   # how strongly deaths track the REALISED noisy case count

    # --- stochastic structure -----------------------------------------------------
    LEVEL_LOGSD=0.075,        # anchor-level uncertainty
    GROWTH_SD=0.025,          # [BT] sd of the per-path growth rate, Student-t(5) tails
    GROWTH_DF=5.0,
    RW_SD=0.0145,             # random walk on log intensity, per day
    REGIME_SHIFT_SD=0.050,    # one persistent step per path, shared by all windows/metrics
    WIN_SHOCK_SD=0.140,       # [BT] per-window reporting shock, shared by cases & deaths.
                              # Raised from the previous round's 0.130 because this round's
                              # +1 window is a ragged 8-day bridge, not a clean 7.
    K_DAY_CASES=30.0,         # diag G 2026-10-27: k = 28.8 (14 d), 35.9 (21 d), 29.7 (28 d),
                              # 29.6 (42 d), 28.8 (56 d) -- unusually consistent, so 30.
    K_DAY_DEATHS=50.0,        # [BT] diag G: k = 87.2 (14 d), 53.6 (21 d), 60.5 (28 d),
                              # 40.9 (42 d), 30.9 (56 d).  50 sits in the middle.

    # --- reporting artefacts ------------------------------------------------------
    # Probability that a horizon DATE carries no sitrep, so the reported cumulative on
    # that date is the previous day's figure and the missed days are picked up by the
    # next window.  diag I 2026-10-27: 0 unreported days in the last 14, 2 in the last 60;
    # Sundays reported 22/23 over the record and 12/12 over the last 90 days.
    MISS_PROB=0.04,
    MISS_2DAY_SHARE=0.25,

    # Bulk reclassification hazard: one event in the 163-day record, discounted because
    # 94 dump-free days have followed and the suspected-case pipeline has shrunk.
    # Median size and the within-step death share come from the 2026-07-22 step itself
    # (236/369 = 0.640).
    DUMP_HAZARD_PER_DAY=0.0040,
    DUMP_MEDIAN_CASES=250.0,
    DUMP_LOGSD=0.55,
    DUMP_DEATH_SHARE=0.60,

    # --- simulation ---------------------------------------------------------------
    N_PATHS=200_000,
    SEED=20261027,
)

QCOLS = ["lo90","lo80","lo70","lo60","lo50","lo40","lo30","lo20","lo10","median",
         "hi10","hi20","hi30","hi40","hi50","hi60","hi70","hi80","hi90"]
QPCT  = [5,10,15,20,25,30,35,40,45,50,55,60,65,70,75,80,85,90,95]


# ----------------------------------------------------------------------------------
# data
# ----------------------------------------------------------------------------------
def load_series(cutoff: datetime.date):
    """Observed (date, cum_cases, cum_deaths) rows carrying both metrics, date <= cutoff."""
    out = []
    with open(SERIES) as f:
        for r in csv.DictReader(f):
            if r["nom"] != "DRC":
                continue
            d = datetime.date.fromisoformat(r["date"])
            if d > cutoff:
                continue
            c = r["national_cumulative_confirmed_cases"].strip()
            k = r["national_cumulative_confirmed_deaths"].strip()
            if c and k:
                out.append((d, int(c), int(k)))
    out.sort()
    return out


def frame(obs, forecast_date: datetime.date):
    """anchor = the latest reported row <= cutoff; horizons = the next four Sundays."""
    anchor_date, ac, ad = obs[-1]
    h, d = [], forecast_date + datetime.timedelta(days=1)
    while len(h) < 4:
        if d.weekday() == 6:
            h.append(d)
        d += datetime.timedelta(days=1)
    return anchor_date, ac, ad, h


def daily_cum(obs):
    """Linear interpolation of the cumulative series onto every day (gap filling only)."""
    cum = {}
    for i in range(len(obs) - 1):
        a, b = obs[i], obs[i + 1]
        n = (b[0] - a[0]).days
        for j in range(n):
            cum[a[0] + datetime.timedelta(days=j)] = (a[1] + (b[1] - a[1]) * j / n,
                                                      a[2] + (b[2] - a[2]) * j / n)
    cum[obs[-1][0]] = (float(obs[-1][1]), float(obs[-1][2]))
    return cum


def intervals(obs):
    return [(obs[i-1][0], obs[i][0], (obs[i][0]-obs[i-1][0]).days,
             obs[i][1]-obs[i-1][1], obs[i][2]-obs[i-1][2]) for i in range(1, len(obs))]


# ----------------------------------------------------------------------------------
# estimators
# ----------------------------------------------------------------------------------
def qp_growth(ivs, anchor_date, metric_idx):
    """Interval-censored quasi-Poisson log-linear growth rate r (per day).

    E[count over (a,b]] = n_days * exp(alpha + r * t_mid), t_mid relative to the anchor.
    IRLS; returns (r, se) or None.
    """
    if len(ivs) < 3:
        return None
    t = np.array([((s - anchor_date).days + (e - anchor_date).days) / 2.0 for s, e, n, _, _ in ivs])
    nd = np.array([float(n) for _, _, n, _, _ in ivs])
    y = np.array([float(iv[3] if metric_idx == 0 else iv[4]) for iv in ivs])
    if y.sum() <= 0:
        return None
    beta = np.array([math.log(max(y.sum() / nd.sum(), 1e-6)), 0.0])
    X = np.column_stack([np.ones_like(t), t])
    for _ in range(100):
        mu = np.exp(np.clip(beta[0] + beta[1] * t + np.log(nd), -20, 20))
        z = (beta[0] + beta[1] * t) + (y - mu) / np.maximum(mu, 1e-9)
        W = np.diag(mu)
        try:
            new = np.linalg.solve(X.T @ W @ X, X.T @ W @ z)
        except np.linalg.LinAlgError:
            return None
        if np.max(np.abs(new - beta)) < 1e-11:
            beta = new
            break
        beta = new
    mu = np.exp(beta[0] + beta[1] * t + np.log(nd))
    phi = (((y - mu) ** 2) / np.maximum(mu, 1e-9)).sum() / max(len(y) - 2, 1)
    try:
        cov = phi * np.linalg.inv(X.T @ np.diag(mu) @ X)
        se = math.sqrt(max(cov[1, 1], 0.0))
    except np.linalg.LinAlgError:
        se = float('nan')
    return beta[1], se


def estimate(obs, anchor_date, P):
    """Return the central inputs (L0, r0, rho) plus everything needed to trace them."""
    cum = daily_cum(obs)
    ivs = intervals(obs)
    ac, ad = cum[anchor_date]

    def win(W):
        s = anchor_date - datetime.timedelta(days=W)
        if s not in cum:
            return None
        return (ac - cum[s][0], ad - cum[s][1])

    # --- growth -------------------------------------------------------------------
    fits, wsum, racc = {}, 0.0, 0.0
    for W, w in sorted(P["GROWTH_WINDOW_WEIGHTS"].items()):
        lo = anchor_date - datetime.timedelta(days=W)
        sub = [iv for iv in ivs if iv[1] > lo and iv[1] != DUMP_END]
        f = qp_growth(sub, anchor_date, 0)
        if f is None:
            continue
        fits[W] = f
        racc += w * f[0]
        wsum += w
    r_fit = racc / wsum if wsum > 0 else 0.0
    r0 = (1.0 - P["GROWTH_PERSISTENCE_WEIGHT"]) * r_fit

    # --- level (re-centred trailing means) ----------------------------------------
    lacc, lw, levels = 0.0, 0.0, {}
    for W, w in sorted(P["LEVEL_WINDOW_WEIGHTS"].items()):
        v = win(W)
        if v is None:
            continue
        raw = v[0] / W
        rec = raw * math.exp(r0 * (W / 2.0))   # midpoint -> anchor
        levels[W] = (raw, rec)
        lacc += w * rec
        lw += w
    L0 = lacc / lw if lw > 0 else 0.0

    # --- death : case ratio -------------------------------------------------------
    racc2, rw, ratios = 0.0, 0.0, {}
    for W, w in sorted(P["RATIO_WINDOW_WEIGHTS"].items()):
        v = win(W)
        if v is None or v[0] <= 0:
            continue
        ratios[W] = v[1] / v[0]
        racc2 += w * ratios[W]
        rw += w
    rho_ratio = racc2 / rw if rw > 0 else 0.48

    # "direct": the death level is estimated exactly the way the case level is, and rho
    # is the quotient of the two weighted trailing rates (the re-centring factor cancels).
    DWW = P.get("DEATH_LEVEL_WINDOW_WEIGHTS") or P["LEVEL_WINDOW_WEIGHTS"]
    dacc, dw, dlevels = 0.0, 0.0, {}
    cacc, cw = 0.0, 0.0
    for W, w in sorted(DWW.items()):
        v = win(W)
        if v is None:
            continue
        dlevels[W] = v[1] / W
        dacc += w * dlevels[W]
        cacc += w * (v[0] / W)        # the case rate over the SAME windows, so the
        dw += w                        # re-centring factor cancels in the quotient
        cw += w
    D0_raw = dacc / dw if dw > 0 else 0.0
    L0_raw = cacc / cw if cw > 0 else 0.0
    rho_direct = (D0_raw / L0_raw) if L0_raw > 0 else rho_ratio

    rho_short = rho_direct if P.get("DEATH_LEVEL_MODE", "ratio") == "direct" else rho_ratio

    # --- shrink the short-weighted ratio toward a long-window ratio ---------------
    LW = int(P.get("RHO_LONG_WINDOW", 42))
    vlong = win(LW)
    rho_long = (vlong[1] / vlong[0]) if (vlong is not None and vlong[0] > 0) else rho_short
    s = float(P.get("RHO_SHRINK_LONG", 0.0))
    rho_raw = (1.0 - s) * rho_short + s * rho_long
    rho = rho_raw * P["RHO_ADJ"]

    return dict(L0=L0, r0=r0, r_fit=r_fit, rho=rho, rho_raw=rho_raw,
                rho_short=rho_short, rho_long=rho_long,
                rho_ratio=rho_ratio, rho_direct=rho_direct,
                D0_raw=D0_raw, L0_raw=L0_raw, dlevels=dlevels,
                fits=fits, levels=levels, ratios=ratios,
                anchor_cases=int(round(ac)), anchor_deaths=int(round(ad)))


# ----------------------------------------------------------------------------------
# simulator
# ----------------------------------------------------------------------------------
def simulate(est, anchor_date, horizons, P, n_paths=None, seed=None):
    """Joint predictive distribution over the four reported increments.

    Returns dict with arrays (n_paths, 4): new_c, new_d, cum_c, cum_d.
    Cumulative is accumulated ON EACH PATH, so quantiles are never added across horizons.
    """
    rng = np.random.default_rng(P["SEED"] if seed is None else seed)
    N = P["N_PATHS"] if n_paths is None else n_paths
    L0, r0, rho0 = est["L0"], est["r0"], est["rho"]
    A_C, A_D = est["anchor_cases"], est["anchor_deaths"]

    T = (horizons[-1] - anchor_date).days                       # total days simulated
    bounds = [(horizons[i] - anchor_date).days for i in range(4)]

    # --- per-path global draws ----------------------------------------------------
    level = np.exp(rng.normal(0.0, P["LEVEL_LOGSD"], N))
    tdraw = rng.standard_t(P["GROWTH_DF"], N) / math.sqrt(P["GROWTH_DF"] / (P["GROWTH_DF"] - 2.0))
    r = r0 + P["GROWTH_SD"] * tdraw
    regime = np.exp(rng.normal(0.0, P["REGIME_SHIFT_SD"], N))
    rho_slope = rho0 * (P["RHO_BETA"] + P["RHO_SLOPE_SD"] *
                        rng.standard_t(5, N) / math.sqrt(5 / 3.0))

    # --- daily log-intensity path -------------------------------------------------
    k = np.arange(1, T + 1)
    damp = P["DAMP"] ** ((k - 1) / 7.0)
    drift = np.cumsum(damp)[None, :] * r[:, None]
    rw = np.cumsum(rng.normal(0.0, P["RW_SD"], (N, T)), axis=1)
    log_mu = np.log(L0) + np.log(level)[:, None] + drift + rw
    mu_day = np.exp(np.clip(log_mu, -20, 20))

    lag = int(P["DEATH_LAG_DAYS"])
    mu_day_d = (np.concatenate([np.full((N, lag), L0), mu_day[:, :T - lag]], axis=1)
                if lag else mu_day)

    # --- missed-report mechanism --------------------------------------------------
    miss = rng.random((N, 4)) < P["MISS_PROB"]
    miss_len = np.where(rng.random((N, 4)) < P["MISS_2DAY_SHARE"], 2, 1) * miss
    eff_end = np.array(bounds)[None, :] - miss_len
    eff_end[:, 3] = np.maximum(eff_end[:, 3], bounds[2] + 1)
    for j in (1, 2):
        eff_end[:, j] = np.maximum(eff_end[:, j], eff_end[:, j - 1] + 1)
    eff_end = np.clip(eff_end, 1, T)
    eff_start = np.concatenate([np.zeros((N, 1), int), eff_end[:, :3]], axis=1)

    # --- window means by cumulative sums ------------------------------------------
    cs_c = np.concatenate([np.zeros((N, 1)), np.cumsum(mu_day, axis=1)], axis=1)
    cs_d = np.concatenate([np.zeros((N, 1)), np.cumsum(mu_day_d, axis=1)], axis=1)
    idx = np.arange(N)[:, None]
    mean_c = cs_c[idx, eff_end] - cs_c[idx, eff_start]
    mean_d_base = cs_d[idx, eff_end] - cs_d[idx, eff_start]
    ndays = (eff_end - eff_start).astype(float)

    # --- window reporting shock (shared by cases and deaths), regime ---------------
    wshock = np.exp(rng.normal(0.0, P["WIN_SHOCK_SD"], (N, 4)))
    mean_c = mean_c * wshock * regime[:, None]
    mean_d_base = mean_d_base * wshock * regime[:, None]

    # --- counting noise: NegBin with k = K_DAY * n_days ---------------------------
    kc = P["K_DAY_CASES"] * np.maximum(ndays, 1.0)
    new_c = _nbinom(rng, np.maximum(mean_c, 1e-6), kc)

    # --- deaths: track the realised case deviation --------------------------------
    dev = np.maximum(new_c, 0.5) / np.maximum(mean_c, 1e-6)
    wk = (eff_end / 7.0)
    df = P.get("RHO_EPS_DF")
    if df:
        eps = (rng.standard_t(df, (N, 4)) / math.sqrt(df / (df - 2.0))) * P["RHO_EPS_SD"]
    else:
        eps = rng.normal(0.0, P["RHO_EPS_SD"], (N, 4))
    rho_path = np.clip(rho0 + rho_slope[:, None] * wk + eps, P["RHO_MIN"], P["RHO_MAX"])
    mean_d = rho_path * mean_d_base * dev ** P["DEATH_CASE_NOISE_SHARE"]
    kd = P["K_DAY_DEATHS"] * np.maximum(ndays, 1.0)
    new_d = _nbinom(rng, np.maximum(mean_d, 1e-6), kd)

    # --- bulk reclassification hazard ---------------------------------------------
    pday = P["DUMP_HAZARD_PER_DAY"]
    pwin = 1.0 - (1.0 - pday) ** ndays
    hit = rng.random((N, 4)) < pwin
    size = np.exp(np.log(P["DUMP_MEDIAN_CASES"]) + rng.normal(0.0, P["DUMP_LOGSD"], (N, 4)))
    new_c = new_c + np.where(hit, np.round(size), 0.0)
    new_d = new_d + np.where(hit, np.round(size * P["DUMP_DEATH_SHARE"]), 0.0)

    new_c = np.maximum(new_c, 0.0)
    new_d = np.maximum(new_d, 0.0)
    return dict(new_c=new_c, new_d=new_d,
                cum_c=A_C + np.cumsum(new_c, axis=1),
                cum_d=A_D + np.cumsum(new_d, axis=1))


def _nbinom(rng, mean, k):
    """NegBin(mean, dispersion k) via gamma-Poisson mixture; var = mean + mean^2/k."""
    return rng.poisson(rng.gamma(k, mean / k)).astype(float)


# ----------------------------------------------------------------------------------
# the three series-only baselines, used by the backtest and quoted in the reasoning
# ----------------------------------------------------------------------------------
def baselines(obs, anchor_date, horizons):
    """B1 flat last-7-day total; B2 two-week growth continued; B3 8-week log-linear trend.
    All scaled to each window's own length (the +1 window can be 7, 8 or 9 days)."""
    cum = daily_cum(obs)
    wl = [(horizons[0] - anchor_date).days, 7, 7, 7]

    def tot(W0, W1):
        a = anchor_date - datetime.timedelta(days=W1)
        b = anchor_date - datetime.timedelta(days=W0)
        if a not in cum or b not in cum:
            return None
        return (cum[b][0] - cum[a][0], cum[b][1] - cum[a][1])

    l7, p7 = tot(0, 7), tot(7, 14)
    if l7 is None:
        return None
    out = {"B1": dict(cases=[l7[0] * wl[i] / 7.0 for i in range(4)],
                      deaths=[l7[1] * wl[i] / 7.0 for i in range(4)])}
    gc = (l7[0] / p7[0]) if (p7 and p7[0] > 0) else 1.0
    gd = (l7[1] / p7[1]) if (p7 and p7[1] > 0) else 1.0
    out["B2"] = dict(cases=[l7[0] * gc ** (sum(wl[:i+1]) / 7.0) * wl[i] / 7.0 for i in range(4)],
                     deaths=[l7[1] * gd ** (sum(wl[:i+1]) / 7.0) * wl[i] / 7.0 for i in range(4)])
    wks = []
    for b in range(8):
        v = tot(7 * b, 7 * (b + 1))
        if v is None:
            break
        wks.append(v)
    wks.reverse()
    if len(wks) >= 4:
        x = np.arange(len(wks), dtype=float)
        b3 = {}
        for mi, name in ((0, "cases"), (1, "deaths")):
            y = np.log(np.array([max(w[mi], 1.0) for w in wks]))
            bb, aa = np.polyfit(x, y, 1)
            lastfit = math.exp(aa + bb * (len(wks) - 1))
            b3[name] = [lastfit * math.exp(bb * (sum(wl[:i+1]) / 7.0)) * wl[i] / 7.0
                        for i in range(4)]
        out["B3"] = b3
    else:
        out["B3"] = out["B1"]
    return out
