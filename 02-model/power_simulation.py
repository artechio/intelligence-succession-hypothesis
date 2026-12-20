"""Power simulation for the ISH pre-registration (v0.3).

Question: if the model in 02-model/README.md is true, how often would the
pre-registered tests reach a decision with data that could realistically
become public after the pre-registration is locked?

Data-generating process, per developer d (t in years since lock), from
equation (1) of the model page:

    d ln C/dt = r = r0 * exp((phi - 1) * ln C + lam * (Z - Z0) + mu * ln K)

    S       AI share of AI R&D work: logistic path starting at 30-60 %,
            rising 0.5-1 logit units a year; Z = ln(1 / (1 - S))
    K       research compute: ln K grows 1.0-1.6 a year on average for each
            developer, varying from year to year (sd 0.3)
    phi     diminishing returns, calibrated so that with lam = 0 the growth
            rate stays roughly steady while compute grows:
            (1 - phi) * r0 = mu * 1.3
    releases  random gaps of 2-6 months; ln C measured with noise sigma_c
    S, K    measured once a year, at each window boundary, with noise
            (logit noise sigma_s on S; noise 0.2 on ln K)

With phi < 1 the *level* of S affects the level of C but not, in the long run,
its growth rate. The growth rate depends on how fast S *rises* (model page,
section 1.3). The pre-registered primary test therefore uses the change in Z:

    primary (rate form)   r_w = a_d + theta * dZ_w + kappa * dlnK_w + e
                          theta = lam / (1 - phi): the long-run effect of a
                          sustained rise in Z on the growth rate
    level form            ln r_w = a_d + lam * Z_w + mu * ln K_w + e
                          (the form in the first v0.3 draft; shown for
                          comparison: it is misspecified when phi < 1)
    interval              descriptive test of S on ln q_n
    two looks             rejected design for the primary test (3 years, then
                          5 if inconclusive)

Windows: 12 months; only frontier models count (a release whose measured C is
the developer's highest so far); a window needs >= 3 of them and a slope > 0;
windows with measured S above 0.95 are dropped.

Decision rule: supported if estimate > SESOI and lower bound > 0; contradicted
if upper bound < SESOI; otherwise inconclusive; "not estimable" if the
regression cannot be run. 95 % t-intervals. SESOI: theta = 0.5 for the rate
form; lam = 0.15 for the level form.

Run:  python 02-model/power_simulation.py      (writes 02-model/power_results.md)
Fixed seed: results are reproducible.
"""

import math
import sys
from pathlib import Path

import numpy as np
from scipy import stats

SEED = 20261220
REPS = 500
SESOI_THETA = 0.5
SESOI_LAM = 0.15
MU = 0.3
R0 = math.log(2) / (5 / 12)          # doubling every 5 months at lock
PHI = 1 - MU * 1.3 / R0
S_CAP = 0.95
LEVEL = 0.95
DT = 1 / 52                           # weekly steps
YEARS = 5
NOISE = {"current": (0.3, 0.3), "precise S": (0.3, 0.05), "precise": (0.1, 0.05)}  # (sigma_c, sigma_s)


def simulate_developer(rng, lam, sigma_c, sigma_s):
    steps = int(round(YEARS / DT))
    t = np.arange(steps + 1) * DT
    s0 = rng.uniform(0.3, 0.6)
    logit0 = math.log(s0 / (1 - s0))
    s = 1 / (1 + np.exp(-(logit0 + rng.uniform(0.5, 1.0) * t)))
    z = np.log(1 / (1 - s))
    gk_year = rng.uniform(1.0, 1.6) + rng.normal(0, 0.3, YEARS)
    gk = gk_year[np.minimum((t[:-1]).astype(int), YEARS - 1)]
    ln_k = np.concatenate([[0.0], np.cumsum(gk * DT)])
    ln_c = np.zeros(steps + 1)
    r = np.zeros(steps + 1)
    for i in range(steps + 1):
        r[i] = R0 * math.exp((PHI - 1) * ln_c[i] + lam * (z[i] - z[0]) + MU * ln_k[i])
        if i < steps:
            ln_c[i + 1] = ln_c[i] + r[i] * DT

    rel = [0.0]
    while True:
        nxt = rel[-1] + rng.uniform(2, 6) / 12
        if nxt > YEARS:
            break
        rel.append(nxt)
    rel = np.array(rel)
    idx = np.minimum(np.round(rel / DT).astype(int), steps)
    measured = ln_c[idx] + rng.normal(0, sigma_c, len(rel))
    running = np.maximum.accumulate(measured)
    frontier = measured >= running

    def at(arr, time):
        return arr[min(int(round(time / DT)), steps)]

    s_obs, k_obs = [], []
    for b in range(YEARS + 1):  # yearly measurements at window boundaries
        true = at(s, b)
        lg = math.log(true / (1 - true)) + rng.normal(0, sigma_s)
        s_obs.append(1 / (1 + math.exp(-lg)))
        k_obs.append(at(ln_k, b) + rng.normal(0, 0.2))

    windows = []
    # Cutoff rule 1: only measurements of periods after lock count, so the
    # first admissible S and K point is at year 1; windows run from year 1.
    for w in range(1, YEARS):
        m = (rel >= w) & (rel < w + 1) & frontier
        slope = np.polyfit(rel[m], measured[m], 1)[0] if m.sum() >= 3 else None
        z0, z1 = math.log(1 / (1 - s_obs[w])), math.log(1 / (1 - s_obs[w + 1]))
        windows.append(dict(end=w + 1, r=slope, s_max=max(s_obs[w], s_obs[w + 1]),
                            dz=z1 - z0, zm=(z0 + z1) / 2,
                            dk=k_obs[w + 1] - k_obs[w], km=(k_obs[w] + k_obs[w + 1]) / 2))

    crossings, k = [0.0], 1
    for time, val in zip(rel, running):
        while val >= running[0] + k * math.log(2):
            crossings.append(time)
            k += 1
    intervals = []
    for a, b in zip(crossings[:-1], crossings[1:]):
        if b > a:
            true = at(s, (a + b) / 2)
            lg = math.log(true / (1 - true)) + rng.normal(0, sigma_s)
            intervals.append((b - a, 1 / (1 + math.exp(-lg)), b))
    return windows, intervals, r[-1] / r[0], ln_c[-1] / math.log(2)


def fit(y, cols, groups):
    """OLS with group fixed effects; returns (estimate, lo, hi) for cols[0]."""
    if not y:
        return None
    y = np.asarray(y, float)
    gs = sorted(set(groups))
    dummies = [np.array([1.0 if g == gg else 0.0 for g in groups]) for gg in gs]
    M = np.column_stack([np.asarray(c, float) for c in cols] + dummies)
    n, p = M.shape
    if n - p < 2 or np.linalg.matrix_rank(M) < p:
        return None
    beta, *_ = np.linalg.lstsq(M, y, rcond=None)
    resid = y - M @ beta
    cov = (resid @ resid / (n - p)) * np.linalg.inv(M.T @ M)
    est, se = beta[0], math.sqrt(cov[0, 0])
    tq = stats.t.ppf(0.5 + LEVEL / 2, n - p)
    return est, est - tq * se, est + tq * se


EST = []  # collects primary-test estimates for the bias column


def decide(res, sesoi):
    if res is None:
        return "not estimable"
    est, lo, hi = res
    if est > sesoi and lo > 0:
        return "supported"
    if hi < sesoi:
        return "contradicted"
    return "inconclusive"


def analyse(data, look):
    rate = ([], [], [], [])
    level = ([], [], [], [])
    iy, ix = [], []
    for d, (windows, intervals, _, _) in enumerate(data):
        for w in windows:
            if w["end"] <= look and w["r"] is not None and w["r"] > 0 and w["s_max"] <= S_CAP:
                for acc, v in zip(rate, (w["r"], w["dz"], w["dk"], d)):
                    acc.append(v)
                for acc, v in zip(level, (math.log(w["r"]), w["zm"], w["km"], d)):
                    acc.append(v)
        iv = [x for x in intervals if x[2] <= look]
        for (t1, s1, _), (t2, s2, _) in zip(iv[:-1], iv[1:]):
            iy.append(-math.log(t2 / t1))
            ix.append(math.log(1 / (1 - s2)) - math.log(1 / (1 - s1)))
    primary = fit(rate[0], [rate[1], rate[2]], rate[3])
    if look == YEARS and primary is not None:
        EST.append(primary[0])
    return (decide(primary, SESOI_THETA),
            decide(fit(level[0], [level[1], level[2]], level[3]), SESOI_LAM),
            decide(fit(iy, [ix], [0] * len(iy)), SESOI_LAM))


def run(devs, lam, noise, reps=REPS):
    sigma_c, sigma_s = NOISE[noise]
    rng = np.random.default_rng(SEED)
    EST.clear()
    keys = ["rate_5", "two_looks", "level_5", "interval_5"]
    out = {k: {} for k in keys}
    ratio, doublings = [], []
    for _ in range(reps):
        data = [simulate_developer(rng, lam, sigma_c, sigma_s) for _ in range(devs)]
        ratio += [x[2] for x in data]
        doublings += [x[3] for x in data]
        r3, _, _ = analyse(data, 3)
        r5, l5, i5 = analyse(data, 5)
        seq = r3 if r3 in ("supported", "contradicted") else r5
        for k, v in zip(keys, (r5, seq, l5, i5)):
            out[k][v] = out[k].get(v, 0) + 1
    mean_est = float(np.mean(EST)) if EST else float("nan")
    return out, float(np.median(ratio)), float(np.median(doublings)), mean_est


def main(path):
    cats = ["supported", "contradicted", "inconclusive", "not estimable"]
    lines = [
        "# Power simulation results",
        "",
        "Generated by [`power_simulation.py`](power_simulation.py) (seed %d, %d replications per row). "
        "Do not edit by hand." % (SEED, REPS),
        "",
        "**Setup.** Doubling time 5 months at lock. Diminishing returns φ = %.2f, calibrated so that with no effect of S "
        "the growth rate stays roughly steady while compute grows 3–5x a year (μ = %.1f). Releases every 2–6 months; only "
        "frontier models count, at least 3 per 12-month window. S starts at 30–60%% and rises 0.5–1 logit units a year. "
        "S and compute are measured once a year. Windows with measured S above %.2f are dropped. 95%% t-intervals; one "
        "confirmatory look at 5 years." % (PHI, MU, S_CAP),
        "",
        "**Noise levels.** *current*: noise 0.3 on ln C per model and 0.3 on logit S (about ±7 percentage points at S = 50%%). "
        "*precise S*: 0.3 on ln C, 0.05 on logit S (about ±1 point). "
        "*precise*: 0.1 on ln C and 0.05 on logit S. The precise levels are better than any public series available today. "
        "S and compute are first measured one year after lock (cutoff rule 1), so five years give four windows.",
        "",
        "**Tests.**",
        "- *Primary (rate form)*: growth rate against the change in Z, SESOI θ = %.1f." % SESOI_THETA,
        "- *Level form*: the first draft's form, SESOI λ = %.2f, shown because it is misspecified when φ < 1." % SESOI_LAM,
        "- *Two looks*: the rejected design for the primary test.",
        "- *Interval*: descriptive only.",
        "",
        "λ values: 0 (no effect), 0.15, 0.3 and 0.6. These are the low end, median and high end of Davidson & Houlden's "
        "(2025) range for the exponent linking research labour to the rate of software progress. The corresponding "
        "θ = λ / (1 − φ) values are 0, %.2f, %.2f and %.2f." % tuple(l / (1 - PHI) for l in (0.15, 0.3, 0.6)),
        "",
        "Each test cell: % supported / contradicted / inconclusive / not estimable. \"Growth ratio\": median ratio of the "
        "true growth rate at 5 years to that at lock. \"Doublings\": median capability doublings in 5 years.",
        "",
        "| Noise | Developers | true λ | true θ | mean estimate of θ | Growth ratio | Doublings | **Primary (rate form), 5 y** | Two looks (rejected) | Level form | Interval (descriptive) |",
        "|---|---|---|---|---|---|---|---|---|---|---|",
    ]
    for noise in ("current", "precise S", "precise"):
        for devs in (2, 3, 6, 10):
            for lam in (0.0, 0.15, 0.3, 0.6):
                out, ratio, dbl, mest = run(devs, lam, noise)
                cells = [" / ".join("%d" % round(100 * out[k].get(c, 0) / REPS) for c in cats)
                         for k in ("rate_5", "two_looks", "level_5", "interval_5")]
                lines.append("| %s | %d | %.2f | %.2f | %.2f | %.1f | %.0f | %s |" % (
                    noise, devs, lam, lam / (1 - PHI), mest, ratio, dbl, " | ".join(cells)))
                print(lines[-1], flush=True)
    Path(path).write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else str(Path(__file__).with_name("power_results.md")))
