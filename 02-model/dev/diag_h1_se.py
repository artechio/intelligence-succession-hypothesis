"""v0.6 development diagnostic (development seed only; not a lock run).

H1 lock row H1-5 (industry shocks, very precise, 20 developers) gave 3.06 %
false "supported" (limit 2.94 %). Compare the v0.5 OLS interval with a
cluster-robust interval by developer (CR1, G - 1 df), over the same runs.
"""
import math
import sys
from pathlib import Path
import numpy as np
from scipy import stats
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import power_simulation as ps


def h1_design(sim, obs, rows):
    rel, meas, fr = sim["rel"][rows], obs["measured"][rows], obs["frontier"][rows]
    seg = sim["seg"][rows]
    s_obs, k_obs = obs["s_obs"][rows], obs["k_obs"][rows]
    recs = []
    for w in range(1, ps.YEARS):
        m = fr & (rel >= w) & (rel < w + 1)
        r = ps.seg_slopes(rel, meas, m, seg)
        s0, s1 = s_obs[:, w], s_obs[:, w + 1]
        ok = ~np.isnan(r) & (s0 <= ps.S_CAP) & (s1 <= ps.S_CAP)
        dz = np.log(1 / (1 - s1)) - np.log(1 / (1 - s0))
        for d in np.nonzero(ok)[0]:
            recs.append((d, r[d], dz[d], k_obs[d, w + 1] - k_obs[d, w], w))
    if not recs:
        return None
    arr = np.array(recs)
    devs, counts = np.unique(arr[:, 0], return_counts=True)
    qual = devs[counts >= ps.MIN_WINDOWS]
    if len(qual) < ps.MIN_DEVS:
        return None
    arr = arr[np.isin(arr[:, 0], qual)]
    g, y, dz, dk, wi = (arr[:, i] for i in range(5))
    dummies = (g[:, None] == qual[None, :]).astype(float)
    wins = np.unique(wi)
    wdum = (wi[:, None] == wins[None, 1:]).astype(float)
    M = np.column_stack([dz, dk, dummies, wdum])
    if len(y) - M.shape[1] < 2 or np.linalg.matrix_rank(M) < M.shape[1]:
        return None
    return M, y, g


def intervals(M, y, g):
    n, p = M.shape
    XtXi = np.linalg.inv(M.T @ M)
    beta = XtXi @ M.T @ y
    e = y - M @ beta
    se_ols = math.sqrt((e @ e / (n - p)) * XtXi[0, 0])
    lo_ols = beta[0] - stats.t.ppf(0.975, n - p) * se_ols
    G = np.unique(g)
    meat = np.zeros((p, p))
    for gg in G:
        m = g == gg
        u = M[m].T @ e[m]
        meat += np.outer(u, u)
    nG = len(G)
    adj = nG / (nG - 1) * (n - 1) / (n - p)
    V = adj * XtXi @ meat @ XtXi
    se_cr = math.sqrt(V[0, 0])
    lo_cr = beta[0] - stats.t.ppf(0.975, nG - 1) * se_cr
    return beta[0], lo_ols, lo_cr, se_ols, se_cr


def run(lam, devs, noise, reps, sc, seed):
    rng = np.random.default_rng(seed)
    sigma_c, sigma_s = ps.NOISE[noise]
    n = fo = fc = 0
    ratio = []
    chunk = max(1, 4000 // devs)
    for start in range(0, reps, chunk):
        m = min(chunk, reps - start)
        sim = ps.simulate(rng, m * devs, lam, sc, groups=m)
        obs = ps.measure(rng, sim, sigma_c, sigma_s, sc)
        for k in range(m):
            d = h1_design(sim, obs, np.arange(k * devs, (k + 1) * devs))
            if d is None:
                continue
            b, lo, lc, so, sc_ = intervals(*d)
            n += 1
            fo += lo > ps.SESOI_BETA
            fc += lc > ps.SESOI_BETA
            ratio.append(sc_ / so)
    return n, fo / n, fc / n, float(np.median(ratio))


if __name__ == "__main__":
    reps = int(sys.argv[1]) if len(sys.argv) > 1 else 1000
    cases = [("main very precise 20", 0.703, {}, "very precise", 20),
             ("industry very precise 20", 0.660, {"variant": "industry shocks"}, "very precise", 20),
             ("industry precise 10", 0.660, {"variant": "industry shocks"}, "precise", 10),
             ("main precise 3", 0.703, {}, "precise", 3),
             ("compute 2x very precise 20", 0.703, {"k_sigma": 0.4}, "very precise", 20)]
    for i, (name, lam, sc, noise, devs) in enumerate(cases):
        n, fo, fc, r = run(lam, devs, noise, reps, sc, 20261220 + 9100 + i)
        print("%-28s n=%5d false-sup OLS=%.4f CR1=%.4f median se ratio CR/OLS=%.2f" % (name, n, fo, fc, r), flush=True)
