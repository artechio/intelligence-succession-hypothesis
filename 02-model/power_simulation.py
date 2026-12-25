"""Power simulation for the ISH pre-registration (v0.8).

Question: if the model in 02-model/README.md is true, how often would the
registered confirmatory procedure (00-preregistration/hypothesis.md, section 6)
reach each outcome, with data that could become public after the lock?

What this script implements, and what it does not. It implements the primary
H1 and Q1 calculations of section 6 for complete simulated data: frontier
models (designated without the measured figure; every release is designated
unless designation_miss or designation_low says otherwise), yearly windows, slopes with an
intercept per suite version, the S cap, the gates, the fixed-effects
regression and its interval, the Q1 fit (v0.8: only suite versions with at
least 3 frontier models of the developer spanning at least 0.75 years) and the
decision rules. It does NOT simulate: quarter averages (S and K are point
values at the boundaries), the attribution-method and designation-date rules
(they act on the files; see the unit tests), source selection, the sensitivity analyses, or
developers that enter after L. Any difference between this script and the
primary calculations of section 6 is an error in one of them.

Data-generating process, per developer (t in years since lock), from
equation (1) of the model page:

    d ln C/dt = r = r0 * exp((phi - 1) * ln C + lam * (Z - Z0) + mu * ln K + shocks)

    S        AI share of AI R&D work: starts at 10-40 %; its logit rises by
             0.3-0.9 a year on average for each developer, varying from year
             to year (sd 0.3); Z = ln(1 / (1 - S)). Robustness: "smooth" uses
             the v0.3 paths (start 30-60 %, smooth rise 0.5-1 logit units a year).
    K        research compute: ln K grows 1.0-1.6 a year on average for each
             developer, varying from year to year (sd 0.3)
    phi      diminishing returns, calibrated so that with lam = 0 the growth
             rate stays roughly steady while compute grows:
             (1 - phi) * r0 = mu * 1.3
    releases random gaps of 2-6 months; ln C measured with noise sigma_c
    S, K     measured at yearly boundaries 1..5 (cutoff rule 1); S with noise
             sigma_s (reported as its standard error; scenarios with true error
             k times the reported one), ln K with noise 0.2

Scenario options (dict `sc`):
    variant   None, "smooth", "heterogeneous" (lam varies by developer),
              "industry shocks" (shared yearly shocks to compute, progress and
              adoption), "reverse" (adoption speeds up after fast growth)
    idio      sd of developer-specific yearly shocks to progress (ln r)
    turnover  None, "offset" (unlinked suite versions, each with its own
              offset, sd 0.5) or "scale" (each version also multiplies measured
              ln C by a factor); break times shared within an industry
    gap       years between suite versions, uniform (default 1-2)
    scale     range of the scale factor (default 0.85-1.15)
    selective reported S raised after fast capability growth
    s_mult    true S error / reported standard error
    k_sigma   measurement error on ln K
    rho_zk    (v0.7) correlation, across developers, between the average speed
              of AI adoption (logit slope of S) and the average growth of ln K
              (Gaussian copula on the two uniform draws). Developer fixed
              effects in H1 absorb this; see rho_zk_year
    rho_zk_year (v0.7) correlation of the year-to-year deviations (sd 0.3
              each) of the logit slope of S and of the growth of ln K, within
              each developer; it is not absorbed by developer fixed effects
    selective (v0.8) True = the v0.7 strength, or a number that scales it
    release_timing (v0.8) a: each gap between releases is multiplied by
              exp(-a (r / r0 - 1)), r the growth rate at the previous release,
              within 1-12 months (up to 61 releases)
    designation_miss (v0.8) probability that a frontier model is not designated
    designation_low (v0.8) probability that a model whose figure is below the
              developer's earlier best on the same suite version is not designated
    s_ar      (v0.8) year-to-year autocorrelation of the S error
    s_missing (v0.8) probability that a yearly S figure is not published
    s_missing_slow (v0.8) extra probability of non-publication after a year of
              capability growth below r0

Estimands, defined on TRUE quantities:

    beta     H1. Population coefficient on dZ in the regression of the true
             window growth (ln C at the window's end minus at its start) on the
             true dZ and dlnK, with developer fixed effects and
             industry-by-window fixed effects, over windows with true S <= 0.95
             at both ends. Computed from a large noise-free population.
    g        Q1 (v0.7). The REALISED within-version g of the developers
             studied, at their frontier release dates: the mean, over the
             developers that qualify in a replication, of the registered Q1 fit
             (without its gate) applied to their TRUE ln C at the release dates
             of the frontier models the procedure uses, each assigned to its
             suite version. Also reported: the v0.6 target (the same fit on the
             whole true path every four weeks) and the whole-period g, whose
             population mean is used to set lam.

Registered procedure (pre-registration v0.8, section 6):

    H1  windows w = 1..4. Window slope r: least squares of measured ln C on
        release time over the developer's frontier models in the window, with
        an intercept per suite version; needs >= 3 models and >= 1 residual
        degree of freedom. Window eligible if, in addition, measured S <= 0.95
        at both ends. A developer qualifies with >= 3 eligible windows; >= 3
        developers must qualify. OLS of r on dZ and dlnK with developer and
        window fixed effects; not identifiable if rank deficient or fewer than
        2 residual degrees of freedom. 95 % interval: the wider of the
        classical t interval and the interval clustered by developer (CR1,
        G - 1 degrees of freedom). Outcomes: supported (lower bound > 0.5),
        inconclusive, not identifiable.
    Q1  each developer's frontier models released in (0, 5], on suite versions
        with at least 3 of them spanning at least 0.75 years (v0.8):
        ln C = a_v + s_v (exp(g tau) - 1) / g, tau = t - 2.5, an intercept and
        a scale per suite version, one g, least squares (g profiled over
        [-3, 3]). Needs >= 6 models, >= 2 residual degrees of freedom, a
        version with >= 3 release dates, g inside the search range and every
        fitted scale positive. >= 3 developers must qualify. Estimate = mean
        g_d; 95 % t-interval across developers (D - 1 degrees of freedom).
        Outcomes: supported (lower bound > 0.105), contradicted (upper bound <
        0.105), inconclusive, not identifiable.

The lock grid (02-model/LOCK_GRID_v0.8.md) is run once, with its own seeds.
Each row runs in chunks of 5,000 replications from one random stream until
every tested rate has a denominator of at least 25,000 (or 400,000
replications are reached). Every tested rate, at whatever denominator n it
reaches, passes if its count is at most the 99.9 % quantile of
Binomial(n, 0.025); below 25,000 it is labelled "tested at reduced power";
with n = 0 it passes. Rows in REPORTED_ROWS are run and reported, not tested.
Rows run in parallel processes; each
row has its own seed, so the results do not depend on the number of processes.

Run:  python 02-model/power_simulation.py           (writes 02-model/power_results_v0.8.md)
      python 02-model/power_simulation.py out.md --smoke   (tiny run, seed 1, to check the code runs)
Fixed seeds: results are reproducible. Runtime: several hours.
"""

import math
import sys
from pathlib import Path

import numpy as np
from scipy import stats

SEED = 20261220                        # development seed (main and robustness tables)
SEED_LOCK = 20291223                   # v0.8 lock grid seed (02-model/LOCK_GRID_v0.8.md); v0.7 used 20281222; row i
                                       # uses SEED_LOCK + i. Earlier: 20261221 (v0.5),
                                       # 20261222 + i (v0.6), 20271222 + i (v0.6 confirmation)
REPS = 1000
CHUNK_LOCK = 5000                      # replications per chunk of a lock row
MIN_DENOM = 25000                      # every tested rate needs at least this denominator
MAX_REPS_LOCK = 400000                 # a row stops here even if a denominator is short
PASS_QUANTILE = 0.999                  # pass: count <= 99.9 % quantile of Binomial(n, 0.025)
SESOI_BETA = 0.5
SESOI_Q1 = 0.105                       # ln(1/0.9): intervals 10 % shorter a year
MU = 0.3
R0 = math.log(2) / (5 / 12)            # doubling every 5 months at lock
PHI = 1 - MU * 1.3 / R0
S_CAP = 0.95
LEVEL = 0.95
DT = 1 / 52
YEARS = 5
STEPS = int(round(YEARS / DT))
MAX_REL = 31
MAX_REL_TIMING = 61                    # v0.8: releases per developer with release_timing (1-month floor)
MAX_VERSIONS = 24                      # v0.8: was 16; gap >= 0.25 years allows up to 20 versions
G_GRID = np.linspace(-3, 3, 1201)      # Q1: values of g searched (step 0.005)
G_SAFE = np.where(np.abs(G_GRID) < 1e-9, 1e-9, G_GRID)
SIGMA_K = 0.2
MIN_MODELS_WINDOW = 3
MIN_WINDOWS = 3
MIN_DEVS = 3                           # gate for H1 and Q1
MIN_MODELS_Q1 = 6
Q1_MIN_VERSION_MODELS = 3              # v0.8: a suite version counts for Q1 only with at least
Q1_MIN_VERSION_SPAN = 0.75             # 3 frontier models of the developer spanning 0.75 years
NOMINAL = 0.025
# noise scenarios: (sigma on ln C per model, sigma on S in percentage points / 100)
NOISE = {
    "today": (0.3, 0.07),
    "precise S": (0.3, 0.015),
    "precise": (0.1, 0.015),
    "very precise": (0.1, 0.005),
}
POP = 20000                            # developers in the noise-free population


# ---------------------------------------------------------------- Q1 model

def g_basis(tau):
    """(exp(g tau) - 1) / g for every g in G_GRID: rows tau, columns g."""
    return np.expm1(G_SAFE[None, :] * tau[:, None]) / G_SAFE[None, :]


def refine(tot):
    """Minimiser of a curve over G_GRID, refined by a parabola through the
    lowest grid point and its neighbours; (g, index)."""
    i = int(np.argmin(tot))
    if i in (0, len(G_GRID) - 1):
        return float(G_GRID[i]), i
    y0, y1, y2 = tot[i - 1], tot[i], tot[i + 1]
    den = y0 - 2 * y1 + y2
    off = 0.5 * (y0 - y2) / den if den > 0 else 0.0
    return float(G_GRID[i] + off * (G_GRID[1] - G_GRID[0])), i


def true_g(t, ln_c, breaks=None):
    """g of each row of ln_c (true paths): the Q1 model fitted to the path over
    (0, 5] on a four-weekly grid (tau = t - 2.5), with an intercept and a scale
    per suite version if version break times are given (shared by the rows)."""
    sel = slice(4, None, 4)
    tau = t[sel] - 2.5
    ver = np.zeros(len(tau), int) if breaks is None else np.searchsorted(breaks, t[sel], side="right")
    parts = []
    for v in np.unique(ver):
        m = ver == v
        if m.sum() < 2:
            continue
        U = g_basis(tau[m])
        U = U - U.mean(0)
        parts.append((m, U, (U * U).sum(0)[None, :]))
    out = np.empty(ln_c.shape[0])
    for start in range(0, ln_c.shape[0], 2000):            # blocks, to bound memory
        rss = 0
        for m, U, suu in parts:
            Y = ln_c[start:start + 2000, sel][:, m]
            Yc = Y - Y.mean(1, keepdims=True)
            suy = Yc @ U
            rss = rss + (Yc * Yc).sum(1)[:, None] - suy ** 2 / suu
        out[start:start + len(rss)] = [refine(r)[0] for r in rss]
    return out


# ---------------------------------------------------------------- simulation

def simulate(rng, n, lam, sc=None, groups=1):
    """Simulate n developers (n = groups * devs; groups are separate industries).

    Returns true paths, release times and suite-version segments."""
    sc = sc or {}
    variant = sc.get("variant")
    devs = n // groups
    t = np.arange(STEPS + 1) * DT
    yr = np.minimum(t[:-1].astype(int), YEARS - 1)
    lam_d = np.full(n, lam)
    if variant == "heterogeneous":
        lam_d = rng.uniform(0, 2 * lam, n)
    if variant == "smooth":                            # v0.3 paths: high start, smooth rise
        s0 = rng.uniform(0.3, 0.6, n)
        slope = np.repeat(rng.uniform(0.5, 1.0, n)[:, None], YEARS, axis=1)
    else:                                              # uneven adoption, year by year
        s0 = rng.uniform(0.1, 0.4, n)
        slope = rng.uniform(0.3, 0.9, n)[:, None] + rng.normal(0, 0.3, (n, YEARS))
    logit = np.log(s0 / (1 - s0))
    gk_year = rng.uniform(1.0, 1.6, n)[:, None] + rng.normal(0, 0.3, (n, YEARS))
    rho = sc.get("rho_zk")
    if rho:                                            # v0.7: adoption speed and compute growth correlated
        z1 = rng.normal(0, 1, n)
        z2 = rho * z1 + math.sqrt(1 - rho * rho) * rng.normal(0, 1, n)
        slope = slope - slope.mean(1, keepdims=True) + (0.3 + 0.6 * stats.norm.cdf(z1))[:, None]
        gk_year = gk_year - gk_year.mean(1, keepdims=True) + (1.0 + 0.6 * stats.norm.cdf(z2))[:, None]
    rho_y = sc.get("rho_zk_year")
    if rho_y:                                          # v0.7: same, for the year-to-year deviations
        e1 = rng.normal(0, 0.3, (n, YEARS))
        e2 = rho_y * e1 + math.sqrt(1 - rho_y * rho_y) * rng.normal(0, 0.3, (n, YEARS))
        slope = slope.mean(1, keepdims=True) + e1
        gk_year = gk_year.mean(1, keepdims=True) + e2
    shock_r = np.zeros((n, YEARS))
    if variant == "industry shocks":
        common = rng.normal(0, 1, (groups, YEARS))
        common = np.repeat(common, devs, axis=0)
        gk_year = gk_year + 0.3 * common              # common compute shocks
        shock_r = 0.15 * common                        # common shocks to progress
        slope = slope + 0.3 * common                   # and to adoption of AI
    if sc.get("idio"):
        shock_r = shock_r + sc["idio"] * rng.normal(0, 1, (n, YEARS))

    ln_c = np.zeros((n, STEPS + 1))
    rate = np.full((n, STEPS + 1), R0)                 # instantaneous growth rate of ln C
    ln_k = np.zeros((n, STEPS + 1))
    z = np.zeros((n, STEPS + 1))
    s_path = np.zeros((n, STEPS + 1))
    lg = logit.copy()
    z0 = np.log(1 / (1 - 1 / (1 + np.exp(-lg))))
    for i in range(STEPS + 1):
        s_now = 1 / (1 + np.exp(-lg))
        s_path[:, i] = s_now
        z[:, i] = np.log(1 / (1 - s_now))
        if i == STEPS:
            break
        y = yr[i]
        r = R0 * np.exp((PHI - 1) * ln_c[:, i] + lam_d * (z[:, i] - z0) + MU * ln_k[:, i]
                        + shock_r[:, y])
        ln_c[:, i + 1] = ln_c[:, i] + r * DT
        rate[:, i] = r
        ln_k[:, i + 1] = ln_k[:, i] + gk_year[:, y] * DT
        rise = slope[:, y]
        if variant == "reverse":
            rise = rise + 1.0 * (r / R0 - 1)           # faster growth -> faster adoption
        lg = lg + rise * DT

    gaps = rng.uniform(2, 6, (n, MAX_REL)) / 12
    a_rt = sc.get("release_timing")
    if a_rt:
        # v0.8 (GPT-6.2 re-review of v0.7, finding 3): releases come sooner after fast
        # growth: each gap is scaled by exp(-a (r / R0 - 1)), r the growth rate at the
        # previous release, and kept within 1-12 months
        # extra gaps are drawn only with this option, so other scenarios keep their draws
        gaps = np.concatenate([gaps, rng.uniform(2, 6, (n, MAX_REL_TIMING - MAX_REL)) / 12], axis=1)
        rel = np.zeros((n, MAX_REL_TIMING))
        for j in range(1, MAX_REL_TIMING):
            i0 = np.minimum(np.round(rel[:, j - 1] / DT).astype(int), STEPS)
            r_prev = rate[np.arange(n), i0]
            rel[:, j] = rel[:, j - 1] + np.clip(gaps[:, j] * np.exp(-a_rt * (r_prev / R0 - 1)), 1 / 12, 1.0)
    else:
        rel = np.concatenate([np.zeros((n, 1)), np.cumsum(gaps, axis=1)], axis=1)[:, :MAX_REL]
    valid = rel <= YEARS
    idx = np.minimum(np.round(rel / DT).astype(int), STEPS)
    true_c_rel = np.take_along_axis(ln_c, idx, axis=1)

    # suite versions: one version unless turnover; breaks shared within an industry
    seg = np.zeros(rel.shape, int)
    seg_off = np.zeros((n, MAX_VERSIONS))
    seg_scale = np.ones((n, MAX_VERSIONS))
    all_breaks = []
    if sc.get("turnover"):
        gap = sc.get("gap", (1, 2))
        scale = sc.get("scale", (0.85, 1.15))
        for g in range(groups):
            rows = slice(g * devs, (g + 1) * devs)
            breaks, tb = [], 0.0
            while True:
                tb += rng.uniform(*gap)
                if tb >= YEARS:
                    break
                breaks.append(tb)
            seg[rows] = np.searchsorted(np.array(breaks), rel[rows], side="right")
            k = len(breaks) + 1
            seg_off[rows, :k] = rng.normal(0, 0.5, k)
            if sc["turnover"] == "scale":
                seg_scale[rows, :k] = rng.uniform(*scale, k)
            all_breaks.append(np.array(breaks))

    # Q1 targets, from the TRUE ln C on a four-weekly grid over (0, 5]:
    #   g_whole   the Q1 model with one version, fitted to the whole true path
    #   g_true    the Q1 estimand: the registered Q1 fit (intercept and scale per
    #             suite version, one g) applied to the whole true path, each grid
    #             point assigned to the version current at that time. Without
    #             suite turnover it equals g_whole.
    g_whole = true_g(t, ln_c)
    g_true = g_whole.copy()
    if sc.get("turnover"):
        for g, breaks in enumerate(all_breaks):
            rows = slice(g * devs, (g + 1) * devs)
            g_true[rows] = true_g(t, ln_c[rows], breaks)
    return dict(n=n, t=t, ln_c=ln_c, ln_k=ln_k, z=z, s=s_path, rel=rel, valid=valid,
                true_c_rel=true_c_rel, seg=seg, seg_off=seg_off, seg_scale=seg_scale,
                g_true=g_true, g_whole=g_whole)


def boundary(arr, b):
    return arr[:, int(round(b / DT))]


def measure(rng, sim, sigma_c, sigma_s, sc=None):
    """Add measurement noise. v0.7: frontier models are designated without the
    measured figure; every simulated release is a frontier-class model, so every
    valid release is a frontier model. (v0.6 used record-high selection within
    each suite version; it biased Q1 down, see 02-model/dev_v07/.)"""
    sc = sc or {}
    n = sim["n"]
    seg = sim["seg"]
    off = np.take_along_axis(sim["seg_off"], seg, axis=1)
    scale = np.take_along_axis(sim["seg_scale"], seg, axis=1)
    measured = scale * sim["true_c_rel"] + off + rng.normal(0, sigma_c, sim["true_c_rel"].shape)
    frontier = sim["valid"].copy()
    # v0.8 (finding 7): designations that miss some frontier models, at random or,
    # against the rule of section 3.1, more often when the figure is low
    if sc.get("designation_miss"):
        frontier &= rng.random(frontier.shape) >= sc["designation_miss"]
    if sc.get("designation_low"):
        low = np.zeros(frontier.shape, dtype=bool)     # figure below the developer's earlier best
        for k in np.unique(seg):                       # on the same suite version
            mk = sim["valid"] & (seg == k)
            best = np.maximum.accumulate(np.where(mk, measured, -np.inf), axis=1)
            best = np.concatenate([np.full((n, 1), -np.inf), best[:, :-1]], axis=1)
            low |= mk & (measured < best)
        frontier &= ~(low & (rng.random(frontier.shape) < sc["designation_low"]))
    s_obs = np.zeros((n, YEARS + 1))
    k_obs = np.zeros((n, YEARS + 1))
    s_err = sigma_s * sc.get("s_mult", 1.0)
    k_sig = sc.get("k_sigma", SIGMA_K)
    rho_s = sc.get("s_ar", 0.0)                        # v0.8: persistent S error, AR(1) across years
    prev = None
    for b in range(1, YEARS + 1):
        s_true = boundary(sim["s"], b)
        noise = rng.normal(0, s_err, n)                # without s_ar: the v0.7 draws, unchanged
        if rho_s and prev is not None:
            noise = rho_s * prev + math.sqrt(1 - rho_s * rho_s) * noise
        prev = noise
        sel = sc.get("selective")
        if sel and b >= 2:                                 # v0.8: a number scales the strength; True = 1
            growth = boundary(sim["ln_c"], b) - boundary(sim["ln_c"], b - 1)
            noise = noise + 0.05 * (1.0 if sel is True else float(sel)) * (growth - R0) / 0.3   # more credit to AI after good years
        s_obs[:, b] = np.clip(s_true + noise, 0.001, 0.999)
        k_obs[:, b] = boundary(sim["ln_k"], b) + rng.normal(0, k_sig, n)
        # v0.8 (finding 7): S figures not published, at random or after a slow year
        miss = np.zeros(n, dtype=bool)
        if sc.get("s_missing"):
            miss |= rng.random(n) < sc["s_missing"]
        if sc.get("s_missing_slow") and b >= 2:
            slow = boundary(sim["ln_c"], b) - boundary(sim["ln_c"], b - 1) < R0
            miss |= slow & (rng.random(n) < sc["s_missing_slow"])
        s_obs[miss, b] = np.nan
    return dict(measured=measured, frontier=frontier, s_obs=s_obs, k_obs=k_obs, sigma_s=sigma_s)


def seg_slopes(rel, y, mask, seg):
    """Per-row least-squares slope of y on rel over masked entries, with an
    intercept per suite version. nan unless >= 3 points and >= 1 residual df."""
    sxx = np.zeros(rel.shape[0])
    sxy = np.zeros(rel.shape[0])
    cnt = np.zeros(rel.shape[0])
    nsg = np.zeros(rel.shape[0])
    for k in np.unique(seg[mask]) if mask.any() else []:
        mk = mask & (seg == k)
        ck = mk.sum(1)
        with np.errstate(invalid="ignore", divide="ignore"):
            mx = np.where(ck > 0, (rel * mk).sum(1) / ck, 0)
            my = np.where(ck > 0, (np.where(mk, y, 0)).sum(1) / ck, 0)
        dx = np.where(mk, rel - mx[:, None], 0)
        dy = np.where(mk, y - my[:, None], 0)
        sxx += (dx * dx).sum(1)
        sxy += (dx * dy).sum(1)
        cnt += ck
        nsg += ck > 0
    ok = (cnt >= MIN_MODELS_WINDOW) & (cnt - nsg - 1 >= 1) & (sxx > 0)
    with np.errstate(invalid="ignore", divide="ignore"):
        return np.where(ok, sxy / np.where(sxx > 0, sxx, 1), np.nan)


# ---------------------------------------------------------------- estimands

def fe2_coef(y, X, g1, g2, iters=200, tol=1e-12):
    """OLS coefficients of y on X with two sets of fixed effects (g1, g2),
    by alternating within transformations (balanced or nearly balanced panel)."""
    Z = np.column_stack([y, X])
    _, i1 = np.unique(g1, return_inverse=True)
    _, i2 = np.unique(g2, return_inverse=True)
    n1, n2 = i1.max() + 1, i2.max() + 1
    c1 = np.bincount(i1, minlength=n1)[:, None]
    c2 = np.bincount(i2, minlength=n2)[:, None]
    for _ in range(iters):
        prev = Z.copy()
        m1 = np.zeros((n1, Z.shape[1]))
        np.add.at(m1, i1, Z)
        Z = Z - (m1 / c1)[i1]
        m2 = np.zeros((n2, Z.shape[1]))
        np.add.at(m2, i2, Z)
        Z = Z - (m2 / c2)[i2]
        if np.max(np.abs(Z - prev)) < tol:
            break
    return np.linalg.lstsq(Z[:, 1:], Z[:, 0], rcond=None)[0]


def fe_coef(y, X, g):
    """OLS coefficients of y on X with one set of fixed effects (within transform)."""
    yd, Xd = y.copy(), X.copy()
    for gg in np.unique(g):
        m = g == gg
        yd[m] -= yd[m].mean()
        Xd[m] -= Xd[m].mean(0)
    return np.linalg.lstsq(Xd, yd, rcond=None)[0]


def true_estimands(lam, sc=None, seed=1, pop=POP, window_fe=True):
    """True beta (population), population A, and the share of windows above the S cap."""
    sc = {k: v for k, v in (sc or {}).items() if k in ("variant", "idio", "rho_zk", "rho_zk_year")}
    rng = np.random.default_rng(seed)
    groups = pop // 10 if sc.get("variant") == "industry shocks" else 1
    sim = simulate(rng, pop, lam, sc, groups=groups)
    ys, dzs, dks, gs, ts = [], [], [], [], []
    industry = np.repeat(np.arange(groups), pop // groups)
    for w in range(1, YEARS):
        s0, s1 = boundary(sim["s"], w), boundary(sim["s"], w + 1)
        ok = (s0 <= S_CAP) & (s1 <= S_CAP)
        ys.append(np.where(ok, boundary(sim["ln_c"], w + 1) - boundary(sim["ln_c"], w), np.nan))
        dzs.append(boundary(sim["z"], w + 1) - boundary(sim["z"], w))
        dks.append(boundary(sim["ln_k"], w + 1) - boundary(sim["ln_k"], w))
        gs.append(np.arange(pop))
        ts.append(industry * YEARS + w)                    # industry-by-window cell
    y, dz, dk, g, tcell = (np.concatenate(a) for a in (ys, dzs, dks, gs, ts))
    keep = ~np.isnan(y)
    X = np.column_stack([dz[keep], dk[keep]])
    if window_fe:
        beta = fe2_coef(y[keep], X, g[keep], tcell[keep])[0]
    else:
        beta = fe_coef(y[keep], X, g[keep])[0]
    a_pop = float(np.mean(sim["g_true"]))
    return float(beta), a_pop, float(1 - keep.mean())


def solve_lam(target, which, sc=None, lo=0.2, hi=1.6, iters=12):
    """Find lam whose true estimand equals target (bisection; monotone in lam)."""
    for _ in range(iters):
        mid = (lo + hi) / 2
        b, a, _ = true_estimands(mid, sc)
        val = b if which == "beta" else a
        lo, hi = (mid, hi) if val < target else (lo, mid)
    return (lo + hi) / 2


# ---------------------------------------------------------------- analysis

def analyse_h1(sim, obs, rows):
    """Registered H1 procedure for one replication (developer rows `rows`).

    Returns dict(outcome, estimate, lo, hi, cause, capped, with_models)."""
    rel, meas, fr = sim["rel"][rows], obs["measured"][rows], obs["frontier"][rows]
    seg = sim["seg"][rows]
    s_obs, k_obs = obs["s_obs"][rows], obs["k_obs"][rows]
    recs = []
    capped = with_models = 0
    for w in range(1, YEARS):
        m = fr & (rel >= w) & (rel < w + 1)
        r = seg_slopes(rel, meas, m, seg)
        s0, s1 = s_obs[:, w], s_obs[:, w + 1]
        cap_ok = (s0 <= S_CAP) & (s1 <= S_CAP)          # False where an S figure is missing (nan)
        has = ~np.isnan(r)
        with_models += int(has.sum())
        capped += int((has & ~cap_ok).sum())
        dz = np.log(1 / (1 - s1)) - np.log(1 / (1 - s0))
        for d in np.nonzero(has & cap_ok)[0]:
            recs.append((d, r[d], dz[d], k_obs[d, w + 1] - k_obs[d, w], w))
    out = dict(outcome="not identifiable", estimate=None, lo=None, hi=None, cause="gate",
               capped=capped, with_models=with_models)
    if not recs:
        return out
    arr = np.array(recs)
    devs, counts = np.unique(arr[:, 0], return_counts=True)
    qual = devs[counts >= MIN_WINDOWS]
    if len(qual) < MIN_DEVS:
        return out
    arr = arr[np.isin(arr[:, 0], qual)]
    g, y, dz, dk, wi = (arr[:, i] for i in range(5))
    n = len(y)
    dummies = (g[:, None] == qual[None, :]).astype(float)
    wins = np.unique(wi)
    wdum = (wi[:, None] == wins[None, 1:]).astype(float)   # window fixed effects
    M = np.column_stack([dz, dk, dummies, wdum])
    p = M.shape[1]
    if n - p < 2 or np.linalg.matrix_rank(M) < p:
        out["cause"] = "df/rank"
        return out
    est, lo, hi = h1_interval(M, y, g)
    out.update(estimate=est, lo=lo, hi=hi, cause=None,
               outcome="supported" if lo > SESOI_BETA else "inconclusive")
    return out


def h1_interval(M, y, g):
    """Estimate of the first coefficient and its 95 % interval: the wider of
    (1) the classical OLS t interval, n - p df, and (2) the interval clustered
    by developer (CR1: G/(G-1) * (n-1)/(n-p) correction, G - 1 df)."""
    n, p = M.shape
    XtXi = np.linalg.inv(M.T @ M)
    coef = XtXi @ (M.T @ y)
    e = y - M @ coef
    se_ols = math.sqrt((e @ e / (n - p)) * XtXi[0, 0])
    half_ols = stats.t.ppf(0.5 + LEVEL / 2, n - p) * se_ols
    groups = np.unique(g)
    G = len(groups)
    meat = np.zeros((p, p))
    for gg in groups:
        m = g == gg
        u = M[m].T @ e[m]
        meat += np.outer(u, u)
    V = G / (G - 1) * (n - 1) / (n - p) * (XtXi @ meat @ XtXi)
    half_cr = stats.t.ppf(0.5 + LEVEL / 2, G - 1) * math.sqrt(max(V[0, 0], 0.0))
    half = max(half_ols, half_cr)
    est = float(coef[0])
    return est, est - half, est + half


def q1_keep(t, sv):
    """v0.8 (observer's decision, 2026-12-21): Q1 uses, for each developer, only
    the suite versions on which it has at least Q1_MIN_VERSION_MODELS frontier
    models whose release dates span at least Q1_MIN_VERSION_SPAN years; the
    other versions' models are dropped before the fit. Returns a boolean mask."""
    t, sv = np.asarray(t, dtype=float), np.asarray(sv)
    keep = np.zeros(len(t), dtype=bool)
    for v in np.unique(sv):
        m = sv == v
        if m.sum() >= Q1_MIN_VERSION_MODELS and t[m].max() - t[m].min() >= Q1_MIN_VERSION_SPAN:
            keep |= m
    return keep


def q1_fit(tau, y, sg):
    """The registered Q1 fit for one developer (section 6.2):
        ln C_i = a_v + s_v * (exp(g tau_i) - 1) / g
    with an intercept a_v and a scale s_v for each suite version v and one g,
    by least squares: g is profiled over G_GRID and refined by a parabola.
    Returns (g, reason); g is None if the developer does not qualify."""
    n = len(tau)
    if n < MIN_MODELS_Q1:
        return None, "fewer than 6 frontier models"
    vers = [sg == k for k in np.unique(sg)]
    n_scale = sum(int(m.sum() >= 2) for m in vers)
    if n - len(vers) - n_scale - 1 < 2:
        return None, "fewer than 2 residual degrees of freedom"
    if not any(len(np.unique(tau[m])) >= 3 for m in vers):
        return None, "no suite version with 3 release dates"
    tot = np.zeros(len(G_GRID))
    scales = []
    for m in vers:
        if m.sum() < 2:
            continue
        U = g_basis(tau[m])
        U = U - U.mean(0)
        yy = y[m] - y[m].mean()
        suu = (U * U).sum(0)
        suy = yy @ U
        tot += yy @ yy - suy * suy / suu
        scales.append(suy / suu)
    g, i = refine(tot)
    if i in (0, len(G_GRID) - 1):
        return None, "g at the edge of the search range"
    if np.any(np.array(scales)[:, i] <= 0):
        return None, "a fitted version scale not positive"
    return g, ""


def target_g(tau, y, sg):
    """g of the Q1 fit (intercept and scale per suite version, one g) without
    its gate; used for the noise-free release-date target (v0.7 estimand)."""
    tot = np.zeros(len(G_GRID))
    for k in np.unique(sg):
        m = sg == k
        if m.sum() < 2:
            continue
        U = g_basis(tau[m])
        U = U - U.mean(0)
        yy = y[m] - y[m].mean()
        suu = (U * U).sum(0)
        suy = yy @ U
        tot += yy @ yy - suy * suy / suu
    return refine(tot)[0]


def analyse_q1(sim, obs, rows):
    """Registered Q1 procedure: per-developer g, interval across developers.

    Returns dict(outcome, estimate, lo, hi, realised, realised_path,
    realised_whole): realised is the v0.7 Q1 estimand (mean, over the qualifying
    developers, of the Q1 fit to their true ln C at the frontier release dates
    used); realised_path is the v0.6 target (fit to the whole true path every
    four weeks) and realised_whole the whole-period g; both reported only."""
    rel, meas, fr = sim["rel"][rows], obs["measured"][rows], obs["frontier"][rows]
    seg = sim["seg"][rows]
    use = fr & (rel > 0)
    truec = sim["true_c_rel"][rows]
    acc, who, tgt = [], [], []
    for d in range(len(rows)):
        u = np.flatnonzero(use[d])
        u = u[q1_keep(rel[d][u], seg[d][u])]
        g_d, _ = q1_fit(rel[d][u] - 2.5, meas[d][u], seg[d][u])
        if g_d is not None:
            acc.append(g_d)
            who.append(d)
            tgt.append(target_g(rel[d][u] - 2.5, truec[d][u], seg[d][u]))
    out = dict(outcome="not identifiable", estimate=None, lo=None, hi=None, realised=None,
               realised_path=None, realised_whole=None)
    D = len(acc)
    if D < MIN_DEVS:
        return out
    a = float(np.mean(acc))
    se = float(np.std(acc, ddof=1) / math.sqrt(D))
    tq = stats.t.ppf(0.5 + LEVEL / 2, D - 1)
    lo, hi = a - tq * se, a + tq * se
    outcome = "supported" if lo > SESOI_Q1 else ("contradicted" if hi < SESOI_Q1 else "inconclusive")
    out.update(outcome=outcome, estimate=a, lo=lo, hi=hi,
               realised=float(np.mean(tgt)),
               realised_path=float(np.mean(sim["g_true"][rows][who])),
               realised_whole=float(np.mean(sim["g_whole"][rows][who])))
    return out


H1_CATS = ["supported", "inconclusive", "not identifiable"]
Q1_CATS = ["supported", "contradicted", "inconclusive", "not identifiable"]


def run(devs, lam, noise, reps, sc=None, seed=SEED, tests=("H1", "Q1"), rng=None):
    """Outcome counts for H1 and Q1 under the registered procedure. `tests`
    selects which analyses are run; the simulated data do not depend on it.
    If `rng` is given it is used (and advanced) instead of a new stream."""
    sc = sc or {}
    sigma_c, sigma_s = NOISE[noise]
    rng = np.random.default_rng(seed) if rng is None else rng
    h1 = dict.fromkeys(H1_CATS, 0)
    q1 = dict.fromkeys(Q1_CATS, 0)
    cause = dict(gate=0, rank=0)
    est_h1, est_q1, realised, whole = [], [], [], []
    q1_false_sup = q1_false_con = 0
    q1_n_est = q1_miss_lo = q1_miss_hi = q1_whole_lo = q1_whole_hi = 0
    q1_path_lo = q1_path_hi = 0
    capped = with_models = 0
    chunk = max(1, 4000 // devs)                       # replications simulated at once
    for start in range(0, reps, chunk):
        m = min(chunk, reps - start)
        sim = simulate(rng, m * devs, lam, sc, groups=m)
        obs = measure(rng, sim, sigma_c, sigma_s, sc)
        for k in range(m):
            rows = np.arange(k * devs, (k + 1) * devs)
            if "H1" not in tests:
                o = None
            else:
                o = analyse_h1(sim, obs, rows)
            if o is not None:
                h1[o["outcome"]] += 1
                capped += o["capped"]
                with_models += o["with_models"]
                if o["cause"] == "gate":
                    cause["gate"] += 1
                elif o["cause"] == "df/rank":
                    cause["rank"] += 1
                if o["estimate"] is not None:
                    est_h1.append(o["estimate"])
            if "Q1" not in tests:
                continue
            q = analyse_q1(sim, obs, rows)
            q1[q["outcome"]] += 1
            if q["estimate"] is not None:
                est_q1.append(q["estimate"])
                realised.append(q["realised"])
                whole.append(q["realised_whole"])
                q1_n_est += 1
                q1_miss_lo += q["lo"] > q["realised"]
                q1_miss_hi += q["hi"] < q["realised"]
                q1_whole_lo += q["lo"] > q["realised_whole"]
                q1_whole_hi += q["hi"] < q["realised_whole"]
                q1_path_lo += q["lo"] > q["realised_path"]
                q1_path_hi += q["hi"] < q["realised_path"]
                if q["outcome"] == "supported" and q["realised"] <= SESOI_Q1:   # v0.8: symmetric at 0.105
                    q1_false_sup += 1
                if q["outcome"] == "contradicted" and q["realised"] >= SESOI_Q1:
                    q1_false_con += 1
    med = lambda v: float(np.median(v)) if v else float("nan")
    return dict(reps=reps, h1=h1, q1=q1, cause=cause, est_h1=med(est_h1), est_q1=med(est_q1),
                realised=med(realised), realised_whole=med(whole), q1_false_sup=q1_false_sup, q1_false_con=q1_false_con,
                q1_n_est=q1_n_est, q1_miss_lo=q1_miss_lo, q1_miss_hi=q1_miss_hi,
                q1_whole_lo=q1_whole_lo, q1_whole_hi=q1_whole_hi,
                q1_path_lo=q1_path_lo, q1_path_hi=q1_path_hi,
                capped=capped / with_models if with_models else float("nan"),
                raw=dict(est_h1=est_h1, est_q1=est_q1, realised=realised, whole=whole,
                         capped=capped, with_models=with_models))


# ---------------------------------------------------------------- lock grid

def pass_count(n):
    """Pass rule (since v0.7): the largest count allowed for a tested rate with
    denominator n, the 99.9 % quantile of Binomial(n, 0.025). For n >= 25,000 a
    true rate of 2.5 % passes with probability >= 99.9 % and a true rate of
    3.0 % fails with probability >= 95 % (02-model/LOCK_GRID_v0.8.md)."""
    return int(stats.binom.ppf(PASS_QUANTILE, n, NOMINAL))


def power_at(n, p=0.030):
    """Chance that a rate whose true value is p fails the pass rule at denominator n."""
    return float(stats.binom.sf(pass_count(n), n, p)) if n else 0.0


def check_rate(k, n, min_n=MIN_DENOM):
    """Return (rate, limit as a rate, verdict). v0.8 rule (observer's decision,
    2026-12-21, replacing the v0.7 cap rule): every rate is tested with the same
    rule at the denominator it reaches. A rate whose denominator is below min_n is
    labelled "tested at reduced power", with its power against 3 % stated. With a
    denominator of 0 no run reached the analysis, no error is possible, and the
    rate passes (count 0 <= limit 0)."""
    if n == 0:
        return float("nan"), float("nan"), "pass (no run reached this analysis)"
    p = k / n
    lim = pass_count(n) / n
    v = "pass" if k <= pass_count(n) else "FAIL"
    if n < min_n:
        v += " (tested at reduced power: power against 3%% is %.0f%%)" % (100 * power_at(n))
    return p, lim, v


SC = {
    "main": {},
    "industry shocks": {"variant": "industry shocks"},
    "developer shocks": {"idio": 0.15},
    "industry shocks + developer shocks": {"variant": "industry shocks", "idio": 0.15},
    "S error 2×": {"s_mult": 2.0},
    "S error 3×": {"s_mult": 3.0},
    "S error 2× + industry shocks": {"s_mult": 2.0, "variant": "industry shocks"},
    "compute error 2×": {"k_sigma": 0.4},
    "suite turnover": {"turnover": "offset"},
    "suite turnover, scale 0.85–1.15": {"turnover": "scale"},
    "suite turnover, scale 0.7–1.3": {"turnover": "scale", "scale": (0.7, 1.3)},
    "suite turnover, scale 0.5–1.5": {"turnover": "scale", "scale": (0.5, 1.5)},
    "suite turnover, scale 0.85–1.15, every 0.5–1 years": {"turnover": "scale", "gap": (0.5, 1)},
    "suite turnover, scale 0.85–1.15, every 2–3 years": {"turnover": "scale", "gap": (2, 3)},
    "industry shocks + suite turnover, scale 0.85–1.15": {"variant": "industry shocks", "turnover": "scale"},
    "developer shocks + suite turnover, scale 0.7–1.3, every 0.75–1.5 years":
        {"idio": 0.15, "turnover": "scale", "scale": (0.7, 1.3), "gap": (0.75, 1.5)},
    "selective attribution + developer shocks, λ = 0": {"selective": True, "idio": 0.15},
    # v0.7: adoption speed correlated with compute growth, with compute error (GPT re-review of v0.6, finding 1)
    "compute error 2× + adoption–compute correlation 0.5": {"k_sigma": 0.4, "rho_zk": 0.5},
    "compute error 3× + adoption–compute correlation 0.5": {"k_sigma": 0.6, "rho_zk": 0.5},
    "compute error 2× + adoption–compute correlation 0.8": {"k_sigma": 0.4, "rho_zk": 0.8},
    "compute error 3× + adoption–compute correlation 0.8": {"k_sigma": 0.6, "rho_zk": 0.8},
    # v0.7, added after development check diag_v07_rho: developer fixed effects absorb rho_zk
    "compute error 2× + yearly adoption–compute correlation 0.5": {"k_sigma": 0.4, "rho_zk_year": 0.5},
    "compute error 3× + yearly adoption–compute correlation 0.5": {"k_sigma": 0.6, "rho_zk_year": 0.5},
    "compute error 2× + yearly adoption–compute correlation 0.8": {"k_sigma": 0.4, "rho_zk_year": 0.8},
    "compute error 3× + yearly adoption–compute correlation 0.8": {"k_sigma": 0.6, "rho_zk_year": 0.8},
    # v0.7 held-out scenarios, written by a separate Claude agent without development results
    # (brief verbatim in 02-model/LOCK_GRID_v0.7.md); options exactly as proposed
    "v0.7 held-out HO-1": {"variant": "industry shocks", "idio": 0.2, "selective": True},
    "v0.7 held-out HO-2": {"variant": "heterogeneous", "idio": 0.15, "rho_zk_year": 0.4, "k_sigma": 0.4},
    "v0.7 held-out HO-3": {"turnover": "scale", "scale": (0.7, 1.3), "gap": (0.5, 1.0), "rho_zk_year": 0.6, "k_sigma": 0.3},
    "v0.7 held-out HO-4": {"variant": "smooth", "turnover": "scale", "scale": (0.7, 1.3), "gap": (0.5, 1.0)},
    "v0.7 held-out HO-5": {"variant": "heterogeneous", "idio": 0.25, "rho_zk": 0.6},
    "v0.7 held-out HO-6": {"variant": "industry shocks", "idio": 0.2, "rho_zk_year": 0.7, "turnover": "offset", "gap": (0.5, 1.0)},
    # v0.8 author rows (GPT-6.2 re-review of v0.7, findings 3 and 7; fixed before the held-out brief was sent)
    "S figures missing, at random 0.2 and after slow years 0.4": {"s_missing": 0.2, "s_missing_slow": 0.4},
    "S figures missing after slow years 0.4 + developer shocks": {"s_missing_slow": 0.4, "idio": 0.15},
    "persistent S error 0.7": {"s_ar": 0.7},
    "persistent S error 0.7 + S error 2×": {"s_ar": 0.7, "s_mult": 2.0},
    "release timing 1.0": {"release_timing": 1.0},
    "release timing 1.0 + industry shocks + developer shocks": {"release_timing": 1.0, "variant": "industry shocks", "idio": 0.15},
    "designations missed 0.2": {"designation_miss": 0.2},
    "designations missed when low 0.3 + suite turnover, scale 0.85–1.15": {"designation_low": 0.3, "turnover": "scale"},
    "suite turnover, scale 0.85–1.15, every 0.5–1 years (20 developers)": {"turnover": "scale", "gap": (0.5, 1)},
    "suite turnover, scale 0.7–1.3, every 0.75–1.5 years": {"turnover": "scale", "scale": (0.7, 1.3), "gap": (0.75, 1.5)},
    "release timing 1.0 + suite turnover, scale 0.7–1.3, every 0.75–1.5 years":
        {"release_timing": 1.0, "turnover": "scale", "scale": (0.7, 1.3), "gap": (0.75, 1.5)},
    # v0.8 reported rows: selective attribution is outside H1's registered assumption (observer, 2026-12-21)
    "selective attribution ×0.02 + developer shocks 0.2": {"selective": 0.02, "idio": 0.2},
    "selective attribution ×0.05 + developer shocks 0.2": {"selective": 0.05, "idio": 0.2},
    "selective attribution ×0.25 + industry shocks + developer shocks 0.2":
        {"selective": 0.25, "variant": "industry shocks", "idio": 0.2},
    # v0.8 held-out scenarios, written by GPT-6.2 from 02-model/HELDOUT_BRIEF_v0.8.md
    # (answer verbatim in 02-model/HELDOUT_ROWS_v0.8.md); options exactly as proposed
    "HO-1": {"rho_zk": 0.8, "rho_zk_year": 0.85, "k_sigma": 0.7, "idio": 0.1},
    "HO-2": {"variant": "industry shocks", "idio": 0.15, "rho_zk_year": 0.6, "s_ar": 0.7},
    "HO-3": {"release_timing": 1.5, "s_missing_slow": 0.45, "s_missing": 0.05, "idio": 0.3},
    "HO-4": {"release_timing": 1.5, "designation_low": 0.35, "idio": 0.25},
    "HO-5": {"turnover": "scale", "gap": (1.0, 1.6), "scale": (0.5, 1.7), "idio": 0.1},
    "HO-6": {"variant": "industry shocks", "idio": 0.1, "release_timing": 1.0},
}

LOCK_ROWS = [                          # 02-model/LOCK_GRID_v0.8.md; row i uses seed + i
    ("H1-1", "H1", "main", "precise", 3),
    ("H1-2", "H1", "main", "precise", 10),
    ("H1-3", "H1", "main", "very precise", 20),
    ("H1-4", "H1", "industry shocks", "precise", 10),
    ("H1-5", "H1", "industry shocks", "very precise", 20),
    ("H1-6", "H1", "developer shocks", "very precise", 20),
    ("H1-7", "H1", "S error 2×", "very precise", 20),
    ("H1-8", "H1", "S error 3×", "very precise", 20),
    ("H1-9", "H1", "compute error 2×", "very precise", 20),
    ("H1-10", "H1", "suite turnover", "precise", 10),
    ("H1-11", "H1", "suite turnover, scale 0.85–1.15", "very precise", 20),
    ("H1-12", "H1", "selective attribution + developer shocks, λ = 0", "very precise", 20),
    ("H1-13", "H1", "industry shocks + developer shocks", "very precise", 20),
    ("H1-14", "H1", "industry shocks", "very precise", 6),
    ("H1-15", "H1", "S error 2× + industry shocks", "very precise", 20),
    ("H1-16", "H1", "suite turnover, scale 0.7–1.3", "very precise", 20),
    ("Q1-1", "Q1", "main", "today", 3),
    ("Q1-2", "Q1", "main", "today", 10),
    ("Q1-3", "Q1", "main", "today", 20),
    ("Q1-4", "Q1", "main", "precise", 20),
    ("Q1-5", "Q1", "industry shocks", "today", 3),
    ("Q1-6", "Q1", "industry shocks", "today", 10),
    ("Q1-7", "Q1", "industry shocks", "today", 20),
    ("Q1-8", "Q1", "developer shocks", "today", 10),
    ("Q1-9", "Q1", "suite turnover", "today", 10),
    ("Q1-10", "Q1", "suite turnover, scale 0.85–1.15", "today", 10),
    ("Q1-11", "Q1", "suite turnover", "today", 20),
    ("Q1-12", "Q1", "suite turnover, scale 0.85–1.15", "today", 20),
    ("Q1-13", "Q1", "suite turnover, scale 0.85–1.15", "precise", 20),
    ("Q1-14", "Q1", "suite turnover, scale 0.7–1.3", "today", 10),
    ("Q1-15", "Q1", "suite turnover, scale 0.85–1.15, every 0.5–1 years", "today", 10),
    ("Q1-16", "Q1", "suite turnover, scale 0.85–1.15, every 2–3 years", "today", 10),
    ("Q1-17", "Q1", "industry shocks + suite turnover, scale 0.85–1.15", "today", 10),
    ("Q1-18", "Q1", "industry shocks + suite turnover, scale 0.85–1.15", "today", 20),
    ("Q1-19", "Q1", "suite turnover, scale 0.85–1.15", "today", 3),
    ("Q1-20", "Q1", "developer shocks + suite turnover, scale 0.7–1.3, every 0.75–1.5 years", "precise", 20),
    ("Q1-21", "Q1", "suite turnover, scale 0.5–1.5", "precise", 10),
    # v0.7 author rows
    ("H1-17", "H1", "compute error 2× + adoption–compute correlation 0.5", "very precise", 20),
    ("H1-18", "H1", "compute error 3× + adoption–compute correlation 0.5", "very precise", 20),
    ("H1-19", "H1", "compute error 2× + adoption–compute correlation 0.8", "very precise", 20),
    ("H1-20", "H1", "compute error 3× + adoption–compute correlation 0.8", "very precise", 20),
    ("H1-21", "H1", "compute error 2× + yearly adoption–compute correlation 0.5", "very precise", 20),
    ("H1-22", "H1", "compute error 3× + yearly adoption–compute correlation 0.5", "very precise", 20),
    ("H1-23", "H1", "compute error 2× + yearly adoption–compute correlation 0.8", "very precise", 20),
    ("H1-24", "H1", "compute error 3× + yearly adoption–compute correlation 0.8", "very precise", 20),
    ("Q1-22", "Q1", "industry shocks + suite turnover, scale 0.85–1.15", "precise", 10),
    ("Q1-23", "Q1", "industry shocks + suite turnover, scale 0.85–1.15", "precise", 20),
    # v0.7 held-out rows
    ("HO7-1", "H1", "v0.7 held-out HO-1", "very precise", 20),
    ("HO7-2", "H1", "v0.7 held-out HO-2", "very precise", 5),
    ("HO7-3", "H1", "v0.7 held-out HO-3", "precise", 8),
    ("HO7-4", "Q1", "v0.7 held-out HO-4", "today", 20),
    ("HO7-5", "Q1", "v0.7 held-out HO-5", "today", 4),
    ("HO7-6", "Q1", "v0.7 held-out HO-6", "precise", 20),
    # v0.8 author rows
    ("H1-25", "H1", "S figures missing, at random 0.2 and after slow years 0.4", "very precise", 20),
    ("H1-26", "H1", "S figures missing after slow years 0.4 + developer shocks", "very precise", 20),
    ("H1-27", "H1", "persistent S error 0.7", "very precise", 20),
    ("H1-28", "H1", "persistent S error 0.7 + S error 2×", "very precise", 20),
    ("H1-29", "H1", "release timing 1.0", "very precise", 20),
    ("H1-30", "H1", "release timing 1.0 + industry shocks + developer shocks", "very precise", 20),
    ("H1-31", "H1", "designations missed 0.2", "very precise", 20),
    ("H1-32", "H1", "designations missed when low 0.3 + suite turnover, scale 0.85–1.15", "very precise", 20),
    ("Q1-24", "Q1", "suite turnover, scale 0.85–1.15, every 0.5–1 years (20 developers)", "today", 20),
    ("Q1-25", "Q1", "suite turnover, scale 0.7–1.3, every 0.75–1.5 years", "today", 10),
    ("Q1-26", "Q1", "suite turnover, scale 0.7–1.3, every 0.75–1.5 years", "today", 20),
    ("Q1-27", "Q1", "release timing 1.0", "today", 10),
    ("Q1-28", "Q1", "release timing 1.0 + suite turnover, scale 0.7–1.3, every 0.75–1.5 years", "today", 20),
    ("Q1-29", "Q1", "designations missed 0.2", "today", 10),
    ("Q1-30", "Q1", "designations missed when low 0.3 + suite turnover, scale 0.85–1.15", "today", 10),
    ("Q1-31", "Q1", "designations missed when low 0.3 + suite turnover, scale 0.85–1.15", "today", 20),
    # v0.8 reported rows (not tested)
    ("H1-R1", "H1", "selective attribution ×0.02 + developer shocks 0.2", "very precise", 20),
    ("H1-R2", "H1", "selective attribution ×0.05 + developer shocks 0.2", "very precise", 20),
    ("H1-R3", "H1", "selective attribution ×0.25 + industry shocks + developer shocks 0.2", "very precise", 20),
    # v0.8 held-out rows, written by the critic (GPT-6.2)
    ("HO-1", "H1", "HO-1", "precise", 18),
    ("HO-2", "H1", "HO-2", "precise S", 20),
    ("HO-3", "H1", "HO-3", "very precise", 20),
    ("HO-4", "Q1", "HO-4", "today", 18),
    ("HO-5", "Q1", "HO-5", "precise", 20),
    ("HO-6", "Q1", "HO-6", "precise", 20),
]

# v0.8 (observer's decision, 2026-12-21): rows with selective attribution are outside
# H1's registered assumption; they are run and reported, not tested
REPORTED_ROWS = {"H1-12", "HO7-1", "H1-R1", "H1-R2", "H1-R3"}


def lock_lambda(test, scen, cache):
    """lam for a lock row: true beta = 0.5 (H1) or population g = 0.105 (Q1)
    under the row's data-generating process; lam = 0 for row H1-12."""
    if "λ = 0" in scen:                    # row H1-12 only
        return 0.0
    dgp = {k: v for k, v in SC[scen].items() if k in ("variant", "idio", "rho_zk", "rho_zk_year")}
    key = (test, tuple(sorted(dgp.items())))
    if key not in cache:
        cache[key] = solve_lam(SESOI_BETA if test == "H1" else SESOI_Q1,
                               "beta" if test == "H1" else "q1", dgp)
    return cache[key]


def row_counts(test, res, reps):
    """(tested, reported): lists of (name, count, denominator) for one lock row."""
    if test == "H1":
        k = res["h1"]["supported"]
        ident = reps - res["h1"]["not identifiable"]
        return [("false supported, all runs", k, reps),
                ("false supported, identifiable runs", k, ident)], []
    n_est = res["q1_n_est"]
    tested = [("false supported, all runs", res["q1_false_sup"], reps),
              ("false contradicted, all runs", res["q1_false_con"], reps),
              ("lower bound above realised g, gate-passing runs", res["q1_miss_lo"], n_est),
              ("upper bound below realised g, gate-passing runs", res["q1_miss_hi"], n_est)]
    reported = [("lower bound above v0.6 path target", res["q1_path_lo"], n_est),
                ("upper bound below v0.6 path target", res["q1_path_hi"], n_est),
                ("lower bound above whole-period g", res["q1_whole_lo"], n_est),
                ("upper bound below whole-period g", res["q1_whole_hi"], n_est)]
    return tested, reported


def denominators(test, res):
    """Denominators of a row's tested rates (used only to decide when to stop)."""
    reps = res["reps"]
    if test == "H1":
        return [reps, reps - res["h1"]["not identifiable"]]
    return [reps, reps, res["q1_n_est"], res["q1_n_est"]]


def merge(a, b):
    """Sum two run() results (counts) and join their raw lists."""
    if a is None:
        return b
    out = {}
    for k, v in a.items():
        if k == "raw":
            out[k] = {r: a[k][r] + b[k][r] for r in v}
        elif isinstance(v, dict):
            out[k] = {c: v[c] + b[k][c] for c in v}
        elif k in ("est_h1", "est_q1", "realised", "realised_whole", "capped"):
            continue
        else:
            out[k] = v + b[k]
    raw = out["raw"]
    med = lambda v: float(np.median(v)) if v else float("nan")
    out.update(est_h1=med(raw["est_h1"]), est_q1=med(raw["est_q1"]), realised=med(raw["realised"]),
               realised_whole=med(raw["whole"]),
               capped=raw["capped"] / raw["with_models"] if raw["with_models"] else float("nan"))
    return out


def run_lock_row(args):
    """One lock row: chunks of CHUNK_LOCK replications from one random stream
    (seed), until every tested denominator reaches MIN_DENOM or MAX_REPS_LOCK
    replications are done. The stopping rule uses only run and gate counts,
    never error counts."""
    i, row, test, scen, noise, devs, lam, seed, chunk, min_denom, max_reps = args
    rng = np.random.default_rng(seed)
    res = None
    while True:
        res = merge(res, run(devs, lam, noise, chunk, SC[scen], tests=(test,), rng=rng))
        if min(denominators(test, res)) >= min_denom or res["reps"] >= max_reps:
            return i, res


def verdict_of(tested, min_n=MIN_DENOM):
    """A row passes if every tested rate passes (v0.8: no rate is exempt)."""
    checks = []
    for name, k, n in tested:
        p, lim, v = check_rate(k, n, min_n)
        checks.append((name, p, lim, v))
    ok = all(c[3].startswith("pass") for c in checks)
    return ("pass" if ok else "FAIL"), checks


def fmt_checks(checks, tested):
    return "; ".join("%s %d / %d = %.3f%% (pass if ≤ %d) %s" % (
        name, k, n, 100 * p, pass_count(n) if n else 0, v)
        for (name, p, lim, v), (_, k, n) in zip(checks, tested))


def run_lock_grid(seed, cache, smoke=False):
    """Run every lock row once (seed + i), rows in parallel processes."""
    from concurrent.futures import ProcessPoolExecutor
    chunk, min_denom, max_reps = (20, 40, 200) if smoke else (CHUNK_LOCK, MIN_DENOM, MAX_REPS_LOCK)
    jobs, meta = [], []
    for i, (row, test, scen, noise, devs) in enumerate(LOCK_ROWS):
        lam = lock_lambda(test, scen, cache)
        jobs.append((i, row, test, scen, noise, devs, lam, seed + i, chunk, min_denom, max_reps))
        meta.append((row, test, scen, noise, devs, lam))
    results = {}
    with ProcessPoolExecutor(max_workers=min(14, len(jobs))) as ex:
        for i, res in ex.map(run_lock_row, jobs):
            results[i] = res
            print("done", LOCK_ROWS[i][0], res["reps"], flush=True)
    L = []
    all_pass = True
    for i, (row, test, scen, noise, devs, lam) in enumerate(meta):
        res = results[i]
        reps = res["reps"]
        dgp = {k: v for k, v in SC[scen].items() if k in ("variant", "idio", "rho_zk", "rho_zk_year")}
        b_true, g_pop, _ = true_estimands(lam, dgp)
        tested, reported = row_counts(test, res, reps)
        verdict, checks = verdict_of(tested, min_denom)
        if row in REPORTED_ROWS:
            verdict = "reported, not tested"
        else:
            all_pass &= verdict == "pass"
        rep_txt = "; ".join("%s %.2f%%" % (name, 100 * k / n if n else float("nan"))
                            for name, k, n in reported) or "—"
        if test == "H1":
            truth = "β = %.3f" % b_true
            outc = pct(res["h1"], H1_CATS, reps)
        else:
            truth = "population g = %.3f; median realised %.3f" % (g_pop, res["realised"])
            outc = pct(res["q1"], Q1_CATS, reps)
        L.append("| %s | %s | %s | %d | %.3f | %d | %s | %s | %s | %s | **%s** |" % (
            row, scen, noise, devs, lam, reps, truth, outc, fmt_checks(checks, tested), rep_txt, verdict))
    return L, all_pass


# ---------------------------------------------------------------- report

def pct(d, cats, reps):
    return " / ".join("%.1f" % (100 * d[c] / reps) for c in cats)


def main(path, smoke=False):
    reps = 20 if smoke else REPS
    seed_dev = 1 if smoke else SEED
    seed_lock = 1 if smoke else SEED_LOCK
    cache = {}
    lam_b = solve_lam(SESOI_BETA, "beta")
    lam_q = solve_lam(SESOI_Q1, "q1")
    cache[("H1", ())] = lam_b
    cache[("Q1", ())] = lam_q
    lams = [0.0, 0.3, 0.6, 0.9]
    truth = {l: true_estimands(l) for l in sorted(set(lams + [lam_b, lam_q]))}
    print("lam_b %.4f lam_q %.4f" % (lam_b, lam_q), truth, flush=True)

    L = [
        "# Power simulation results (v0.8)",
        "",
        "Generated by [`power_simulation.py`](power_simulation.py). Do not edit by hand.%s" % (
            " **SMOKE RUN: tiny sample, seed 1; not a result.**" if smoke else ""),
        "",
        "**Setup.** Doubling time 5 months at lock. Diminishing returns φ = %.3f, calibrated so that with no "
        "effect of S the growth rate stays roughly steady while compute grows 3–5x a year (μ = %.1f). Releases every "
        "2–6 months. S starts at 10–40%%; its logit rises 0.3–0.9 a year on average, varying from year to year "
        "(sd 0.3). S and compute are measured at yearly boundaries 1–5 after lock, giving four windows. The "
        "registered primary procedure of v0.8 is applied: frontier models designated without their figure (every simulated release unless a row says otherwise), window slopes "
        "with an intercept per suite version, S cap %.2f, gates (at least %d developers), fixed-effects regression "
        "with the wider of the classical and the developer-clustered interval, the Q1 fit with an intercept and a "
        "scale per suite version (only versions with at least 3 frontier models of the developer spanning at least 0.75 years), and the decision rules (H1: supported if lower bound > 0.5, otherwise "
        "inconclusive; Q1: supported / contradicted / inconclusive)." % (PHI, MU, S_CAP, MIN_DEVS),
        "",
        "**Noise scenarios.** Standard deviation of measurement error on ln C per model / on S in percentage points: "
        + "; ".join("*%s*: %.1f / %.1f" % (k, v[0], 100 * v[1]) for k, v in NOISE.items())
        + ". Error on ln K: %.1f. None of these levels is calibrated against an existing S series, because none "
        "exists; *today* is a judgement." % SIGMA_K,
        "",
        "**True estimands** (noise-free population of %d developers, one suite version). Q1's estimand since v0.7 is "
        "the realised within-version g of the developers studied at their frontier release dates (pre-registration "
        "§2); the population mean of the whole-period g is shown here, and is used to set λ." % POP,
        "",
        "| λ | θ = λ/(1−φ) | true β (H1) | true β without window fixed effects | population g (Q1) | windows above S cap |",
        "|---|---|---|---|---|---|",
    ]
    for l, (b, a, cp) in truth.items():
        tag = " (β at SESOI)" if l == lam_b else (" (g at SESOI)" if l == lam_q else "")
        b_nofe = true_estimands(l, window_fe=False)[0]
        L.append("| %.3f%s | %.2f | %.3f | %.3f | %.3f | %.1f%% |" % (l, tag, l / (1 - PHI), b, b_nofe, a, 100 * cp))
    b_seeds = [true_estimands(lam_b, seed=sd)[0] for sd in range(1, 6)]
    L += ["", "Sampling error of the noise-free population itself (v0.8): the true β at λ = %.4f, recomputed on five "
          "populations of %d developers (seeds 1–5): %s; standard deviation %.4f." % (
              lam_b, POP, ", ".join("%.4f" % b for b in b_seeds), float(np.std(b_seeds, ddof=1)))]
    b_sm, _, cp_sm = true_estimands(0.3, {"variant": "smooth"})
    b_sh, _, _ = true_estimands(0.0, {"variant": "industry shocks"})
    b_sh_nofe = true_estimands(0.0, {"variant": "industry shocks"}, window_fe=False)[0]
    L += ["",
          "Other true values: smooth adoption paths at λ = 0.3: β = %.3f, windows above the S cap %.1f%%. "
          "Industry shocks at λ = 0: β = %.3f with window fixed effects, %.3f without." % (b_sm, 100 * cp_sm, b_sh, b_sh_nofe),
          ""]

    L += [
        "## Lock grid",
        "",
        "Rows, seed (%d; row i uses seed + i), error definitions and pass rule fixed in "
        "[`LOCK_GRID_v0.8.md`](LOCK_GRID_v0.8.md) before this code was run. Each row ran in chunks of %d "
        "replications until every tested rate had a denominator of at least %d (at most %d replications). "
        "Pass rule (v0.8, the whole rule): every tested rate, whatever its denominator n, passes if its count is "
        "at most the 99.9%% quantile of Binomial(n, 0.025); a rate with n below %d is marked \"tested at reduced "
        "power\" with its power against a true 3%%; a rate with n = 0 passes (no run reached the analysis). Rows "
        "with selective attribution are outside H1's registered assumption and are run and reported, not tested "
        "(observer's decision): %s. "
        "H1: false \"supported\" over all runs and over identifiable runs. Q1: false "
        "\"supported\" and false \"contradicted\" over all runs; lower bound above, and upper bound below, the "
        "realised g (at the frontier release dates) over runs that pass the gate; \"supported\" is false if the "
        "realised g is at most 0.105 and \"contradicted\" if it is at least 0.105. Reported, not tested: the same "
        "misses against the v0.6 path target and against the whole-period g. Outcome columns: H1 %% supported / "
        "inconclusive / not identifiable; Q1 %% supported / contradicted / inconclusive / not identifiable."
        % (seed_lock, CHUNK_LOCK, MIN_DENOM, MAX_REPS_LOCK, MIN_DENOM, ", ".join(sorted(REPORTED_ROWS))),
        "",
        "| Row | Scenario | Noise | Developers | λ | Runs | Truth | Outcomes | Tested rates | Reported only | Verdict |",
        "|---|---|---|---|---|---|---|---|---|---|---|",
    ]
    rows, ok = run_lock_grid(seed_lock, cache, smoke)
    L += rows
    L += ["", "**Lock condition: %s.**" % ("met (every row passes)" if ok else "NOT MET (at least one row fails)"), ""]

    L += [
        "## Main results",
        "",
        "%d replications per row (development seed %d). H1: %% supported / inconclusive / not identifiable, and "
        "what made runs not identifiable (%% of runs: gate / rank or degrees of freedom). Q1: %% supported / "
        "contradicted / inconclusive / not identifiable. \"Median estimate\": median over replications where an "
        "estimate exists." % (reps, seed_dev),
        "",
        "| Noise | Developers | λ | true β | H1 outcome | H1 not identifiable: gate / df | H1 median estimate | population g | Q1 outcome | Q1 median estimate |",
        "|---|---|---|---|---|---|---|---|---|---|",
    ]
    grid_lams = sorted([0.0, lam_b, 0.3, 0.6, 0.9])
    i = 0
    for noise in NOISE:
        for devs in (3, 6, 10, 20):
            for l in grid_lams:
                res = run(devs, l, noise, reps, seed=seed_dev + 100 + i)
                i += 1
                b, a, _ = truth[l]
                L.append("| %s | %d | %.3f | %.2f | %s | %.1f / %.1f | %.2f | %.3f | %s | %.3f |" % (
                    noise, devs, l, b, pct(res["h1"], H1_CATS, reps),
                    100 * res["cause"]["gate"] / reps, 100 * res["cause"]["rank"] / reps,
                    res["est_h1"], a, pct(res["q1"], Q1_CATS, reps), res["est_q1"]))
                print(L[-1], flush=True)

    L += [
        "",
        "## Robustness scenarios",
        "",
        "10 developers, *precise* noise, %d replications (development seed). In the reverse-causation and "
        "selective-attribution scenarios S has no effect on capability (λ = 0); a \"supported\" result there is an "
        "association produced without the ISH mechanism. Q1 false results are judged against the realised "
        "within-version g." % reps,
        "",
        "| Scenario | λ | true β | H1 outcome | H1 not identifiable: gate / df | H1 median estimate | Q1 outcome | Q1 false supported / contradicted |",
        "|---|---|---|---|---|---|---|---|",
    ]
    robust = [("smooth", {"variant": "smooth"}, 0.3), ("smooth", {"variant": "smooth"}, 0.6),
              ("industry shocks", {"variant": "industry shocks"}, 0.0),
              ("industry shocks", {"variant": "industry shocks"}, 0.3),
              ("heterogeneous", {"variant": "heterogeneous"}, 0.3),
              ("reverse", {"variant": "reverse"}, 0.0),
              ("selective attribution", {"selective": True}, 0.0),
              ("selective attribution + developer shocks", {"selective": True, "idio": 0.15}, 0.0),
              ("developer shocks", {"idio": 0.15}, 0.0),
              ("developer shocks", {"idio": 0.15}, lam_b),
              ("S error 2×", {"s_mult": 2.0}, lam_b),
              ("suite turnover", {"turnover": "offset"}, lam_b),
              ("suite turnover, scale 0.85–1.15", {"turnover": "scale"}, lam_b)]
    for j, (name, sc, l) in enumerate(robust):
        b = true_estimands(l, sc)[0]
        res = run(10, l, "precise", reps, sc, seed=seed_dev + 500 + j)
        L.append("| %s | %.3f | %.2f | %s | %.1f / %.1f | %.2f | %s | %.1f / %.1f |" % (
            name, l, b, pct(res["h1"], H1_CATS, reps), 100 * res["cause"]["gate"] / reps,
            100 * res["cause"]["rank"] / reps, res["est_h1"], pct(res["q1"], Q1_CATS, reps),
            100 * res["q1_false_sup"] / reps, 100 * res["q1_false_con"] / reps))
        print(L[-1], flush=True)

    L += [
        "",
        "## Q1 when the suite changes",
        "",
        "What the scale-free Q1 fit costs: Q1 outcomes (%% supported / contradicted / inconclusive / not identifiable) "
        "with and without suite turnover, %d replications (development seed), main data-generating process. "
        "\"Median realised g\" is the estimand (within-version, at the release dates); \"median whole-period g\" is reported for comparison." % reps,
        "",
        "| Suite | Noise | Developers | λ | Q1 outcome | median realised g | median whole-period g | Q1 false supported / contradicted |",
        "|---|---|---|---|---|---|---|---|",
    ]
    suites = [("one version", {}), ("turnover", {"turnover": "offset"}),
              ("turnover, scale 0.85–1.15", {"turnover": "scale"})]
    j = 0
    for noise in ("today", "precise"):
        for devs in (10, 20):
            for l in (0.0, lam_q, 0.9):
                for name, sc in suites:
                    res = run(devs, l, noise, reps, sc, seed=seed_dev + 700 + j, tests=("Q1",))
                    j += 1
                    L.append("| %s | %s | %d | %.3f | %s | %.3f | %.3f | %.1f / %.1f |" % (
                        name, noise, devs, l, pct(res["q1"], Q1_CATS, reps), res["realised"], res["realised_whole"],
                        100 * res["q1_false_sup"] / reps, 100 * res["q1_false_con"] / reps))
                    print(L[-1], flush=True)
    Path(path).write_text("\n".join(L) + "\n", encoding="utf-8")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    main(args[0] if args else str(Path(__file__).with_name("power_results_v0.8.md")), smoke="--smoke" in sys.argv)
