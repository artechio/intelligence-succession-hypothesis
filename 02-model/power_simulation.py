"""Power simulation for the ISH pre-registration (v0.4).

Question: if the model in 02-model/README.md is true, how often would the
registered confirmatory procedure (00-preregistration/hypothesis.md, section 6)
reach each outcome, with data that could become public after the lock?

This script implements the registered procedure in full: the cutoff, the
frontier rule, the S cap, the data gate, the reliability rule and the decision
rules for H1 and Q1. Any difference between this script and section 6 of the
pre-registration is an error in one of them.

Data-generating process, per developer (t in years since lock), from
equation (1) of the model page:

    d ln C/dt = r = r0 * exp((phi - 1) * ln C + lam * (Z - Z0) + mu * ln K)

    S        AI share of AI R&D work: starts at 10-40 %; its logit rises by
             0.3-0.9 a year on average for each developer, varying from year
             to year (sd 0.3); Z = ln(1 / (1 - S)). A robustness scenario
             ("smooth") uses the v0.3 paths: start 30-60 %, smooth rise
             0.5-1 logit units a year.
    K        research compute: ln K grows 1.0-1.6 a year on average for each
             developer, varying from year to year (sd 0.3)
    phi      diminishing returns, calibrated so that with lam = 0 the growth
             rate stays roughly steady while compute grows:
             (1 - phi) * r0 = mu * 1.3
    releases random gaps of 2-6 months; ln C measured with noise sigma_c
    S, K     measured at yearly boundaries 1..5 (cutoff rule 1), S with noise
             sigma_s in percentage points (reported as its standard error),
             ln K with noise 0.2

Estimands (defined on TRUE quantities, so that estimator bias can be reported):

    beta     H1. Population coefficient on dZ in the regression of the true
             window growth rate (ln C at the window's end minus at its start)
             on the true dZ and dlnK with developer fixed effects and
             industry-by-window fixed effects, over windows with true
             S <= 0.95 at both ends. (Each replication is one industry, so in
             the sample this is window fixed effects.)
    A        Q1. Mean over developers of the relative acceleration 2c_d / b_d
             from the fit ln C = a_d + b_d * tau + c_d * tau^2 to true ln C over
             the five years (tau = t - 2.5).

Both are computed for each scenario from a large noise-free population.

Registered procedure (pre-registration section 6):

    H1  windows w = 1..4 (boundaries w and w+1). Window eligible if it has >= 3
        frontier models and measured S <= 0.95 at both ends. A developer
        qualifies with >= 3 eligible windows; only qualifying developers are
        used; >= 2 must qualify (gate). OLS of r on dZ and dlnK with developer
        and window fixed effects, 95 % t-interval. Reliability of dZ (from reported
        standard errors, within developers, net of dlnK) must be >= 0.8.
    Q1  all frontier models released in (0, 5]; developer qualifies with >= 6
        and a positive fitted slope; >= 2 must qualify. Quadratic fit for each
        developer; A = mean of 2c_d / b_d; 95 % t-interval across developers
        (D - 1 degrees of freedom).
    The window fixed effects absorb industry-wide shocks common to all
    developers in a year (added after v0.4's first run showed 4.1 % false
    "supported" at the threshold under such shocks).
    Decision (both): not identifiable (gate, reliability, or not estimable);
        supported if lower bound > SESOI; contradicted if upper bound < SESOI
        (for H1: upper bound < R * SESOI, allowing for the attenuation that
        reliability R permits); otherwise inconclusive. SESOI: beta = 0.5;
        A = 0.105 per year. Reliability R = 1 - expected residual noise
        variance of dZ / residual variance of dZ, within developers and net of
        dlnK; the noise covariance is tridiagonal because consecutive windows
        share a boundary measurement.

Robustness scenarios (10 developers, precise measurement): industry-wide
shocks, developers with different lam, reverse causation (S rises faster
after fast capability growth, lam = 0) and selective attribution (reported S
inflated after fast growth, lam = 0).

Run:  python 02-model/power_simulation.py      (writes 02-model/power_results.md)
Fixed seed: results are reproducible. Runtime: several minutes.
"""

import math
import sys
from pathlib import Path

import numpy as np
from scipy import stats

SEED = 20261220
REPS = 1000
REPS_BOUNDARY = 5000
SESOI_BETA = 0.5
SESOI_Q1 = 0.105                       # ln(1/0.9): intervals 10 % shorter a year
MU = 0.3
R0 = math.log(2) / (5 / 12)            # doubling every 5 months at lock
PHI = 1 - MU * 1.3 / R0
S_CAP = 0.95
REL_MIN = 0.8                          # reliability of dZ
LEVEL = 0.95
DT = 1 / 52
YEARS = 5
STEPS = int(round(YEARS / DT))
MAX_REL = 31
SIGMA_K = 0.2
# noise scenarios: (sigma on ln C per model, sigma on S in percentage points / 100)
NOISE = {
    "today": (0.3, 0.07),
    "precise S": (0.3, 0.015),
    "precise": (0.1, 0.015),
    "very precise": (0.1, 0.005),
}
POP = 20000                            # developers in the noise-free population


# ---------------------------------------------------------------- simulation

def simulate(rng, n, lam, variant=None, groups=1):
    """Simulate n developers (n = groups * devs; groups share industry shocks).

    Returns true paths and measured data as arrays.
    """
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
    shock_r = np.zeros((n, YEARS))
    if variant == "industry shocks":
        common = rng.normal(0, 1, (groups, YEARS))
        common = np.repeat(common, devs, axis=0)
        gk_year = gk_year + 0.3 * common              # common compute shocks
        shock_r = 0.15 * common                        # common shocks to progress
        slope = slope + 0.3 * common                   # and to adoption of AI

    ln_c = np.zeros((n, STEPS + 1))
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
        ln_k[:, i + 1] = ln_k[:, i] + gk_year[:, y] * DT
        rise = slope[:, y]
        if variant == "reverse":
            rise = rise + 1.0 * (r / R0 - 1)           # faster growth -> faster adoption
        lg = lg + rise * DT

    gaps = rng.uniform(2, 6, (n, MAX_REL)) / 12
    rel = np.concatenate([np.zeros((n, 1)), np.cumsum(gaps, axis=1)], axis=1)[:, :MAX_REL]
    valid = rel <= YEARS
    idx = np.minimum(np.round(rel / DT).astype(int), STEPS)
    true_c_rel = np.take_along_axis(ln_c, idx, axis=1)
    return dict(n=n, t=t, ln_c=ln_c, ln_k=ln_k, z=z, s=s_path, rel=rel, valid=valid,
                true_c_rel=true_c_rel)


def boundary(arr, b):
    return arr[:, int(round(b / DT))]


def measure(rng, sim, sigma_c, sigma_s, variant=None):
    """Add measurement noise and apply the frontier rule."""
    n = sim["n"]
    measured = sim["true_c_rel"] + rng.normal(0, sigma_c, sim["true_c_rel"].shape)
    m_masked = np.where(sim["valid"], measured, -np.inf)
    running = np.maximum.accumulate(m_masked, axis=1)
    frontier = sim["valid"] & (m_masked >= running)
    s_obs = np.zeros((n, YEARS + 1))
    k_obs = np.zeros((n, YEARS + 1))
    for b in range(1, YEARS + 1):
        s_true = boundary(sim["s"], b)
        noise = rng.normal(0, sigma_s, n)
        if variant == "selective" and b >= 2:
            growth = boundary(sim["ln_c"], b) - boundary(sim["ln_c"], b - 1)
            noise = noise + 0.05 * (growth - R0) / 0.3      # more credit to AI after good years
        s_obs[:, b] = np.clip(s_true + noise, 0.001, 0.999)
        k_obs[:, b] = boundary(sim["ln_k"], b) + rng.normal(0, SIGMA_K, n)
    return dict(measured=measured, frontier=frontier, s_obs=s_obs, k_obs=k_obs, sigma_s=sigma_s)


def window_slopes(rel, y, mask):
    """Per-row OLS slope of y on rel over masked entries; nan if < 3 points."""
    w = mask.astype(float)
    cnt = w.sum(1)
    with np.errstate(invalid="ignore", divide="ignore"):
        mx = (w * rel).sum(1) / cnt
        my = (w * np.where(mask, y, 0)).sum(1) / cnt
        sxy = (w * (rel - mx[:, None]) * (np.where(mask, y, 0) - my[:, None])).sum(1)
        sxx = (w * (rel - mx[:, None]) ** 2).sum(1)
        slope = sxy / sxx
    return np.where(cnt >= 3, slope, np.nan)


# ---------------------------------------------------------------- estimands

def fe_coef(y, X, g):
    """OLS coefficients of y on X with group fixed effects (within transform)."""
    yd = y.copy()
    Xd = X.copy()
    for gg in np.unique(g):
        m = g == gg
        yd[m] -= yd[m].mean()
        Xd[m] -= Xd[m].mean(0)
    return np.linalg.lstsq(Xd, yd, rcond=None)[0]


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


def true_estimands(lam, variant=None, seed=1, pop=POP):
    rng = np.random.default_rng(seed)
    groups = pop // 10 if variant == "industry shocks" else 1
    sim = simulate(rng, pop, lam, variant, groups=groups)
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
    # beta: developer and industry-by-window fixed effects (the registered
    # regression has developer and window fixed effects; each replication is
    # one industry)
    beta = fe2_coef(y[keep], np.column_stack([dz[keep], dk[keep]]), g[keep], tcell[keep])[0]
    # Q1: mean over developers of the relative acceleration of true ln C, weekly
    tau = sim["t"][1:] - 2.5
    lc = sim["ln_c"][:, 1:]
    X = np.column_stack([np.ones_like(tau), tau, tau ** 2])
    coefs = np.linalg.lstsq(X, lc.T, rcond=None)[0]       # 3 x pop
    a_q1 = float(np.mean(2 * coefs[2] / coefs[1]))
    capped = 1 - keep.mean()
    return float(beta), float(a_q1), float(capped)


def solve_lam(target, which, lo=0.2, hi=1.6, iters=12, variant=None):
    """Find lam whose true estimand equals target (bisection; monotone in lam)."""
    for _ in range(iters):
        mid = (lo + hi) / 2
        b, a, _ = true_estimands(mid, variant)
        val = b if which == "beta" else a
        lo, hi = (mid, hi) if val < target else (lo, mid)
    return (lo + hi) / 2


# ---------------------------------------------------------------- analysis

def decide(est, lo, hi, sesoi):
    if lo > sesoi:
        return "supported"
    if hi < sesoi:
        return "contradicted"
    return "inconclusive"


def analyse_h1(sim, obs, rows):
    """Registered H1 procedure for one replication (developer rows `rows`)."""
    rel, meas, fr = sim["rel"][rows], obs["measured"][rows], obs["frontier"][rows]
    s_obs, k_obs = obs["s_obs"][rows], obs["k_obs"][rows]
    sig = obs["sigma_s"]
    recs = []
    capped = 0
    for w in range(1, YEARS):
        m = fr & (rel >= w) & (rel < w + 1)
        r = window_slopes(rel, meas, m)
        s0, s1 = s_obs[:, w], s_obs[:, w + 1]
        cap_ok = (s0 <= S_CAP) & (s1 <= S_CAP)
        capped += int((~cap_ok).sum())
        dz = np.log(1 / (1 - s1)) - np.log(1 / (1 - s0))
        v0, v1 = (sig / (1 - s0)) ** 2, (sig / (1 - s1)) ** 2   # SE(Z)^2 at each boundary
        for d in range(len(rows)):
            if not np.isnan(r[d]) and cap_ok[d]:
                recs.append((d, r[d], dz[d], k_obs[d, w + 1] - k_obs[d, w], v0[d], v1[d], w))
    if not recs:
        return "not identifiable", None, capped
    arr = np.array(recs)
    devs, counts = np.unique(arr[:, 0], return_counts=True)
    qual = devs[counts >= 3]
    if len(qual) < 2:
        return "not identifiable", None, capped
    arr = arr[np.isin(arr[:, 0], qual)]
    g, y, dz, dk, v0, v1, wi = (arr[:, i] for i in range(7))
    D = len(qual)
    n = len(y)
    dummies = (g[:, None] == qual[None, :]).astype(float)
    wins = np.unique(wi)
    ydum = (wi[:, None] == wins[None, 1:]).astype(float)   # window fixed effects
    dummies = np.column_stack([dummies, ydum])
    # reliability of dZ, within developers and net of dlnK. The error covariance
    # of dZ is tridiagonal: consecutive windows of a developer share a boundary
    # measurement, so their errors are negatively correlated.
    Mz = np.column_stack([dk, dummies])
    pz = Mz.shape[1]
    if n - pz < 1 or np.linalg.matrix_rank(Mz) < pz:
        return "not identifiable", None, capped
    res_z = dz - Mz @ np.linalg.lstsq(Mz, dz, rcond=None)[0]
    var_z = res_z @ res_z / (n - pz)
    omega = np.diag(v0 + v1)
    for i in range(n):
        for j in range(n):
            if g[i] == g[j] and wi[j] == wi[i] + 1:
                omega[i, j] = omega[j, i] = -v1[i]
    annih = np.eye(n) - Mz @ np.linalg.pinv(Mz)
    noise_var = np.trace(annih @ omega) / (n - pz)
    reliability = 1 - noise_var / var_z if var_z > 0 else -np.inf
    M = np.column_stack([dz, dk, dummies])
    p = M.shape[1]
    if n - p < 2 or np.linalg.matrix_rank(M) < p:
        return "not identifiable", None, capped
    beta, *_ = np.linalg.lstsq(M, y, rcond=None)
    resid = y - M @ beta
    cov = (resid @ resid / (n - p)) * np.linalg.inv(M.T @ M)
    est, se = beta[0], math.sqrt(cov[0, 0])
    if reliability < REL_MIN:
        return "not identifiable", est, capped
    tq = stats.t.ppf(0.5 + LEVEL / 2, n - p)
    lo, hi = est - tq * se, est + tq * se
    if lo > SESOI_BETA:
        return "supported", est, capped
    if hi < reliability * SESOI_BETA:          # allow for attenuation the rule permits
        return "contradicted", est, capped
    return "inconclusive", est, capped


def accel(tau, y):
    """Relative acceleration 2c/b of a quadratic fit y = a + b*tau + c*tau^2."""
    X = np.column_stack([np.ones_like(tau), tau, tau * tau])
    a, b, c = np.linalg.lstsq(X, y, rcond=None)[0]
    return 2 * c / b if b > 0 else np.nan


def analyse_q1(sim, obs, rows):
    """Registered Q1 procedure: per-developer acceleration, interval across developers."""
    rel, meas, fr = sim["rel"][rows], obs["measured"][rows], obs["frontier"][rows]
    use = fr & (rel > 0)
    acc = []
    for d in range(len(rows)):
        if use[d].sum() >= 6:
            a_d = accel(rel[d][use[d]] - 2.5, meas[d][use[d]])
            if not np.isnan(a_d):
                acc.append(a_d)
    D = len(acc)
    if D < 2:
        return "not identifiable", None
    a = float(np.mean(acc))
    se = float(np.std(acc, ddof=1) / math.sqrt(D))
    tq = stats.t.ppf(0.5 + LEVEL / 2, D - 1)
    return decide(a, a - tq * se, a + tq * se, SESOI_Q1), a


CATS = ["supported", "contradicted", "inconclusive", "not identifiable"]


def run(devs, lam, noise, reps, variant=None, seed_offset=0):
    """Outcome counts for H1 and Q1 under the registered procedure."""
    sigma_c, sigma_s = NOISE[noise]
    rng = np.random.default_rng(SEED + seed_offset)
    h1 = dict.fromkeys(CATS, 0)
    q1 = dict.fromkeys(CATS, 0)
    est_h1, est_q1, capped = [], [], 0
    chunk = max(1, 4000 // devs)                       # replications simulated at once
    for start in range(0, reps, chunk):
        m = min(chunk, reps - start)
        sim = simulate(rng, m * devs, lam, variant, groups=m)
        obs = measure(rng, sim, sigma_c, sigma_s, variant)
        for k in range(m):
            rows = np.arange(k * devs, (k + 1) * devs)
            o, e, c = analyse_h1(sim, obs, rows)
            h1[o] += 1
            capped += c
            if e is not None:
                est_h1.append(e)
            o, e = analyse_q1(sim, obs, rows)
            q1[o] += 1
            if e is not None:
                est_q1.append(e)
    return dict(h1=h1, q1=q1, est_h1=float(np.median(est_h1)) if est_h1 else float("nan"),
                est_q1=float(np.median(est_q1)) if est_q1 else float("nan"),
                capped=capped / (reps * devs * (YEARS - 1)))


def pct(d, reps):
    return " / ".join("%.1f" % (100 * d[c] / reps) for c in CATS)


def main(path):
    lam_b = solve_lam(SESOI_BETA, "beta")
    lam_q = solve_lam(SESOI_Q1, "q1")
    lams = [0.0, 0.3, 0.6, 0.9]
    truth = {l: true_estimands(l) for l in sorted(set(lams + [lam_b, lam_q]))}
    print("lam_b %.4f lam_q %.4f" % (lam_b, lam_q), truth, flush=True)

    L = [
        "# Power simulation results (v0.4)",
        "",
        "Generated by [`power_simulation.py`](power_simulation.py) (seed %d). Do not edit by hand." % SEED,
        "",
        "**Setup.** Doubling time 5 months at lock. Diminishing returns φ = %.3f, calibrated so that with no "
        "effect of S the growth rate stays roughly steady while compute grows 3–5x a year (μ = %.1f). Releases every "
        "2–6 months. S starts at 10–40%%; its logit rises 0.3–0.9 a year on average, varying from year to year (sd 0.3). S and compute are measured at yearly "
        "boundaries 1–5 after lock, giving four windows. The registered procedure is applied exactly: frontier rule, "
        "S cap %.2f, data gate, reliability of ΔZ ≥ %.1f, decision rules (supported: lower bound > SESOI; "
        "contradicted: upper bound < reliability × SESOI)." % (PHI, MU, S_CAP, REL_MIN),
        "",
        "**Noise scenarios.** Standard deviation of measurement error on ln C per model / on S in percentage points: "
        + "; ".join("*%s*: %.1f / %.1f" % (k, v[0], 100 * v[1]) for k, v in NOISE.items())
        + ". The S figures are also used as the reported standard errors. Error on ln K: %.1f. None of these levels is "
        "calibrated against an existing S series, because none exists; *today* is a judgement." % SIGMA_K,
        "",
        "**True estimands** (noise-free population of %d developers):" % POP,
        "",
        "| λ | θ = λ/(1−φ) | true β (H1) | true A (Q1) | windows above S cap |",
        "|---|---|---|---|---|",
    ]
    for l, (b, a, cp) in truth.items():
        tag = " (β at SESOI)" if l == lam_b else (" (A at SESOI)" if l == lam_q else "")
        L.append("| %.3f%s | %.2f | %.3f | %.3f | %.0f%% |" % (l, tag, l / (1 - PHI), b, a, 100 * cp))
    L += [
        "",
        "## Main results",
        "",
        "%d replications per row. Each cell: %% supported / contradicted / inconclusive / not identifiable. "
        "\"Median estimate\": median over replications where an estimate exists." % REPS,
        "",
        "| Noise | Developers | λ | true β | H1 outcome | H1 median estimate | true A | Q1 outcome | Q1 median estimate |",
        "|---|---|---|---|---|---|---|---|---|",
    ]
    grid_lams = sorted([0.0, lam_b, 0.3, 0.6, 0.9])
    for noise in NOISE:
        for devs in (2, 3, 6, 10, 20):
            for l in grid_lams:
                res = run(devs, l, noise, REPS)
                b, a, _ = truth[l]
                L.append("| %s | %d | %.3f | %.2f | %s | %.2f | %.3f | %s | %.3f |" % (
                    noise, devs, l, b, pct(res["h1"], REPS), res["est_h1"], a,
                    pct(res["q1"], REPS), res["est_q1"]))
                print(L[-1], flush=True)

    L += [
        "",
        "## Error rates at the threshold",
        "",
        "%d replications per row. The true estimand equals the SESOI, so both \"supported\" and \"contradicted\" are "
        "false results. For a valid one-sided 2.5%% test each should be at most 2.5%% (simulation standard error about "
        "0.2 points). The lock condition tolerates at most 3.5%% for each (pre-registration, section 6.1)." % REPS_BOUNDARY,
        "",
        "| Test | Scenario | Noise | Developers | λ | true value | % supported (false) | % contradicted (false) | % inconclusive | % not identifiable |",
        "|---|---|---|---|---|---|---|---|---|---|",
    ]
    lam_bs = solve_lam(SESOI_BETA, "beta", variant="industry shocks")
    beta_bs = true_estimands(lam_bs, "industry shocks")[0]
    for variant, lam, bt, noise, devs in ((None, lam_b, truth[lam_b][0], "precise", 3),
                                          (None, lam_b, truth[lam_b][0], "precise", 10),
                                          (None, lam_b, truth[lam_b][0], "precise", 20),
                                          (None, lam_b, truth[lam_b][0], "very precise", 20),
                                          ("industry shocks", lam_bs, beta_bs, "precise", 10)):
        res = run(devs, lam, noise, REPS_BOUNDARY, variant=variant, seed_offset=7)
        h = res["h1"]
        L.append("| H1 | %s | %s | %d | %.3f | β = %.3f | %s |" % (variant or "main", noise, devs, lam, bt,
                 " | ".join("%.1f" % (100 * h[c] / REPS_BOUNDARY) for c in CATS)))
        print(L[-1], flush=True)
    for noise, devs in (("today", 3), ("today", 10), ("precise", 10)):
        res = run(devs, lam_q, noise, REPS_BOUNDARY, seed_offset=11)
        q = res["q1"]
        L.append("| Q1 | main | %s | %d | %.3f | A = %.3f | %s |" % (noise, devs, lam_q, truth[lam_q][1],
                 " | ".join("%.1f" % (100 * q[c] / REPS_BOUNDARY) for c in CATS)))
        print(L[-1], flush=True)

    L += [
        "",
        "## Robustness scenarios",
        "",
        "10 developers, *precise* noise, %d replications. In the reverse-causation and selective-attribution "
        "scenarios S has no effect on capability (λ = 0). A \"supported\" result there is an association produced "
        "without the ISH mechanism." % REPS,
        "",
        "| Scenario | λ | true β | H1 outcome | H1 median estimate | true A | Q1 outcome |",
        "|---|---|---|---|---|---|---|",
    ]
    for variant, l in (("smooth", 0.3), ("smooth", 0.6), ("industry shocks", 0.0), ("industry shocks", 0.3), ("heterogeneous", 0.3),
                       ("reverse", 0.0), ("selective", 0.0)):
        b, a, _ = true_estimands(l, variant if variant != "selective" else None)
        res = run(10, l, "precise", REPS, variant=variant, seed_offset=13)
        L.append("| %s | %.2f | %.2f | %s | %.2f | %.3f | %s |" % (
            variant, l, b, pct(res["h1"], REPS), res["est_h1"], a, pct(res["q1"], REPS)))
        print(L[-1], flush=True)
    Path(path).write_text("\n".join(L) + "\n", encoding="utf-8")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main(sys.argv[1] if len(sys.argv) > 1 else str(Path(__file__).with_name("power_results.md")))
