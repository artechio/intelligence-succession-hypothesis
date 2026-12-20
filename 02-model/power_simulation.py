"""Power simulation for the ISH pre-registration (v0.3).

Question: if the model in 02-model/README.md is true, how often would the
pre-registered tests reach a decision with data that could realistically
become public after the pre-registration is locked?

Data-generating process, per developer d (time t in years since lock):
    S(t)    AI share of AI R&D work; logistic path starting at 30-60 %,
            rising 0.5-1 logit units per year
    K(t)    research compute; ln K grows 1.0-1.6 per year (about 3-5x per year)
    r(t)    growth rate of ln C per year:
                r = r0 * ((1 - S0) / (1 - S))**lam * (K / K0)**mu
            i.e.  ln r = const + lam * Z + mu * ln K,   Z = ln(1 / (1 - S))
            (H and the direct effect of C are held fixed: phi = 1. See the
             model page for why they are sensitivity analyses, not primary.)
    releases  at random gaps of 2-6 months; C is measured only at releases,
            with normal noise sigma_c on ln C
    S, K    measured once per 12-month window, with noise (logit noise
            sigma_s for S; noise 0.2 on ln K)

Tests:
    interval  ln q_n = c - lam * dZ_n on doubling-threshold crossings
              (descriptive in v0.3; reported here to show why it was demoted)
    growth    ln r_w = a_d + lam * Z_w + mu * ln K_w over 12-month windows,
              developer fixed effects, OLS, 95 % t-intervals   (primary)

Decision rule (pre-registered), SESOI = 0.2 on lam:
    supported     estimate > SESOI and lower bound > 0
    contradicted  upper bound < SESOI
    inconclusive  otherwise
    not estimable too few observations for the regression
One confirmatory look, 5 years after lock (95 % intervals). A two-look design
(3 years, then 5) was tried first and dropped: with 6-10 developers its false
"supported" rate rose to about 7 %. The 3-year column is shown for information
only; in the pre-registration the 3-year report is descriptive and cannot end
the study.

Run:  python 02-model/power_simulation.py      (writes 02-model/power_results.md)
Fixed seed: results are reproducible.
"""

import math
import sys
from pathlib import Path

import numpy as np
from scipy import stats

SEED = 20261220
REPS = 2000
SESOI = 0.2
MU = 0.3
LEVEL = 0.95
DT = 1 / 120  # years
LOOKS = (3, 5)


def simulate_developer(rng, lam, sigma_c, sigma_s, r0, years=max(LOOKS)):
    t = np.arange(0, years + DT, DT)
    s0 = rng.uniform(0.3, 0.6)
    s_slope = rng.uniform(0.5, 1.0)
    logit0 = math.log(s0 / (1 - s0))
    s = 1 / (1 + np.exp(-(logit0 + s_slope * t)))
    ln_k = rng.uniform(1.0, 1.6) * t
    r = r0 * ((1 - s0) / (1 - s)) ** lam * np.exp(MU * ln_k)
    ln_c = np.concatenate([[0.0], np.cumsum(r[:-1] * DT)])

    rel = [0.0]
    while True:
        nxt = rel[-1] + rng.uniform(2, 6) / 12
        if nxt > years:
            break
        rel.append(nxt)
    rel = np.array(rel)
    idx = np.minimum((rel / DT).round().astype(int), len(t) - 1)
    measured = ln_c[idx] + rng.normal(0, sigma_c, len(rel))

    def at(arr, time):
        return arr[min(int(round(time / DT)), len(t) - 1)]

    # one noisy S and K measurement per window (and per interval midpoint)
    def s_meas(time):
        true = at(s, time)
        lg = math.log(true / (1 - true)) + rng.normal(0, sigma_s)
        return 1 / (1 + math.exp(-lg))

    windows = []
    for w0 in range(years):
        m = (rel >= w0) & (rel < w0 + 1)
        slope = np.polyfit(rel[m], measured[m], 1)[0] if m.sum() >= 3 else None
        windows.append((w0 + 1, slope, s_meas(w0 + 0.5), at(ln_k, w0 + 0.5) + rng.normal(0, 0.2)))

    frontier = np.maximum.accumulate(measured)
    crossings, k = [0.0], 1
    for time, val in zip(rel, frontier):
        while val >= frontier[0] + k * math.log(2):
            crossings.append(time)
            k += 1
    intervals = [(b - a, (a + b) / 2, s_meas((a + b) / 2), b)
                 for a, b in zip(crossings[:-1], crossings[1:]) if b > a]
    return windows, intervals


def fit(y, cols, groups, sign_col=0):
    """OLS with group fixed effects; returns (estimate, lo, hi) for cols[sign_col]."""
    y = np.asarray(y, float)
    X = [np.asarray(c, float) for c in cols]
    gs = sorted(set(groups))
    dummies = [np.array([1.0 if g == gg else 0.0 for g in groups]) for gg in gs]
    M = np.column_stack(X + dummies)
    n, p = M.shape
    if n - p < 2 or np.linalg.matrix_rank(M) < p:
        return None
    beta, *_ = np.linalg.lstsq(M, y, rcond=None)
    resid = y - M @ beta
    s2 = resid @ resid / (n - p)
    cov = s2 * np.linalg.inv(M.T @ M)
    est, se = beta[sign_col], math.sqrt(cov[sign_col, sign_col])
    tq = stats.t.ppf(0.5 + LEVEL / 2, n - p)
    return est, est - tq * se, est + tq * se


def decide(res):
    if res is None:
        return "not estimable"
    est, lo, hi = res
    if est > SESOI and lo > 0:
        return "supported"
    if hi < SESOI:
        return "contradicted"
    return "inconclusive"


def analyse(devs_data, look):
    gy, gz, gk, gg = [], [], [], []
    iy, ix, ig = [], [], []
    for d, (windows, intervals) in enumerate(devs_data):
        for end, slope, s_m, lnk_m in windows:
            if end <= look and slope is not None and slope > 0:
                gy.append(math.log(slope)); gz.append(math.log(1 / (1 - s_m))); gk.append(lnk_m); gg.append(d)
        iv = [x for x in intervals if x[3] <= look]
        for (t1, _, s1, _), (t2, _, s2, _) in zip(iv[:-1], iv[1:]):
            iy.append(-math.log(t2 / t1))  # sign flipped so that +lam means shrinking
            ix.append(math.log(1 / (1 - s2)) - math.log(1 / (1 - s1)))
            ig.append(0)
    growth = decide(fit(gy, [gz, gk], gg))
    interval = decide(fit(iy, [ix], ig))
    return growth, interval


def run(devs, lam, sigma_c, sigma_s=0.3, r0=math.log(2) / (5 / 12)):
    rng = np.random.default_rng(SEED)
    keys = ["interval_5", "growth_3", "growth_5"]
    out = {k: {} for k in keys}
    for _ in range(REPS):
        data = [simulate_developer(rng, lam, sigma_c, sigma_s, r0) for _ in range(devs)]
        g3, _ = analyse(data, 3)
        g5, i5 = analyse(data, 5)
        for k, v in zip(keys, (i5, g3, g5)):
            out[k][v] = out[k].get(v, 0) + 1
    return out


def main(path):
    cats = ["supported", "contradicted", "inconclusive", "not estimable"]
    lines = [
        "# Power simulation results",
        "",
        "Generated by [`power_simulation.py`](power_simulation.py) (seed %d, %d replications per row). "
        "Do not edit by hand." % (SEED, REPS),
        "",
        "Baseline: capability doubling time 5 months at lock; releases every 2–6 months; "
        "S starts at 30–60%% and rises 0.5–1 logit units a year, measured once a year with logit noise 0.3; "
        "compute grows 3–5x a year with true elasticity μ = %.1f, measured with noise 0.2 on ln K. "
        "Primary test: growth-rate regression with developer fixed effects and ln K, SESOI λ = %.1f, 95%% t-intervals, "
        "one confirmatory look at 5 years. The 3-year column is for information only." % (MU, SESOI),
        "",
        "Each cell: % supported / contradicted / inconclusive / not estimable.",
        "",
        "| Developers | σ_C | true λ | Interval test (descriptive), 5 y | Growth test, 3 y (information only) | **Growth test, 5 y (confirmatory)** |",
        "|---|---|---|---|---|---|",
    ]
    for sigma_c in (0.3, 0.6):
        for devs in (1, 2, 3, 6, 10):
            for lam in (0.0, 0.2, 0.6):
                out = run(devs, lam, sigma_c)
                cells = [" / ".join("%d" % round(100 * out[k].get(c, 0) / REPS) for c in cats)
                         for k in ("interval_5", "growth_3", "growth_5")]
                lines.append("| %d | %.1f | %.1f | %s |" % (devs, sigma_c, lam, " | ".join(cells)))
                print(lines[-1], flush=True)
    Path(path).write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else str(Path(__file__).with_name("power_results.md")))
