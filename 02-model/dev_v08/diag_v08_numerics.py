"""v0.8 check after the lock (POST HOC; after the fourth GPT-6.2 re-review of
v0.8, findings 4 and 5). Development seeds 20300901 + row index. No rule, row,
result file or verdict changes; the frozen simulator is only wrapped.

A. H1 numerics (finding 4). The frozen code solves the normal equations with
   inv(X'X), whose condition number is that of X squared. In every simulated H1
   design that reaches the regression (all H1 lock rows, REPS_H1 replications
   each), the condition number of X is recorded, and the interval is computed
   again from a singular value decomposition of X with scaled columns.
B. The same comparison on designs made nearly collinear on purpose
   (dlnK = 3 dZ + noise of size eps): exact rational arithmetic, the simulator,
   the analysis script (skipped if its rank check stops the design) and the
   decomposition of A.
C. Q1 scale check (finding 5). The procedure requires every fitted version scale
   to be positive at the best grid point, not at the refined g it returns. Both
   are computed for every developer fit that reaches that check (all Q1 lock
   rows, REPS_Q1 replications each).

Lambda is the grid's, to the three decimals published in the results file.
The column "analysis script" of the log describes confirmatory.py at commit
eb02b1f, before the solver was changed (diag_v08_solver); a rerun gives other values.

    python 02-model/dev_v08/diag_v08_numerics.py
"""
import math
import sys
from concurrent.futures import ProcessPoolExecutor
from fractions import Fraction
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import numpy as np  # noqa: E402
from scipy import stats  # noqa: E402
import power_simulation as ps  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "04-analysis"))
import confirmatory as conf  # noqa: E402

SEED0, REPS_H1, REPS_Q1 = 20300901, 1000, 500
_interval, _fit = ps.h1_interval, ps.q1_fit
REC = []


def half_widths(M, y, g, coef, XtXi):
    """The wider-of interval of h1_interval, from given coefficients and (X'X)^-1."""
    n, p = M.shape
    e = y - M @ coef
    h1 = stats.t.ppf(0.5 + ps.LEVEL / 2, n - p) * math.sqrt(e @ e / (n - p) * XtXi[0, 0])
    G = len(np.unique(g))
    meat = sum(np.outer(u, u) for u in (M[g == k].T @ e[g == k] for k in np.unique(g)))
    V = G / (G - 1) * (n - 1) / (n - p) * (XtXi @ meat @ XtXi)
    return max(h1, stats.t.ppf(0.5 + ps.LEVEL / 2, G - 1) * math.sqrt(max(V[0, 0], 0.0)))


def scaled_cond(M):
    """Condition number after dividing every column by its length."""
    return np.linalg.cond(M / np.sqrt((M * M).sum(0)))


def svd_solve(M, y):
    sc = np.sqrt((M * M).sum(0))
    U, s, Vt = np.linalg.svd(M / sc, full_matrices=False)
    R = (Vt.T / s) / sc[:, None]
    return R @ (U.T @ y), R @ R.T


def exact_lower(M, y, g):
    """Lower bound of the same interval with every step up to the square roots
    and the t quantiles in rational arithmetic."""
    X = [[Fraction(float(v)) for v in r] for r in M]
    Y = [Fraction(float(v)) for v in y]
    n, p = M.shape
    A = [[sum(r[i] * r[j] for r in X) for j in range(p)] + [Fraction(int(i == j)) for j in range(p)] for i in range(p)]
    for i in range(p):
        q = max(range(i, p), key=lambda k: abs(A[k][i]))
        A[i], A[q] = A[q], A[i]
        d = A[i][i]
        A[i] = [v / d for v in A[i]]
        for k in range(p):
            if k != i and A[k][i]:
                f = A[k][i]
                A[k] = [u - f * v for u, v in zip(A[k], A[i])]
    inv = [r[p:] for r in A]
    Xy = [sum(r[i] * v for r, v in zip(X, Y)) for i in range(p)]
    coef = [sum(u * v for u, v in zip(r, Xy)) for r in inv]
    e = [v - sum(u * c for u, c in zip(r, coef)) for r, v in zip(X, Y)]
    s2 = sum(v * v for v in e) / (n - p) * inv[0][0]
    a = [sum(u * v for u, v in zip(inv[0], r)) for r in X]      # first row of (X'X)^-1 X'
    G = len(set(g.tolist()))
    v0 = sum(sum(a[i] * e[i] for i in range(n) if g[i] == k) ** 2 for k in set(g.tolist()))
    v0 = v0 * Fraction(G, G - 1) * Fraction(n - 1, n - p)
    return float(coef[0]) - max(stats.t.ppf(0.5 + ps.LEVEL / 2, n - p) * math.sqrt(s2),
                                stats.t.ppf(0.5 + ps.LEVEL / 2, G - 1) * math.sqrt(v0))


def interval_rec(M, y, g):
    est, lo, hi = _interval(M, y, g)
    c, X = svd_solve(M, y)
    h = half_widths(M, y, g, c, X)
    REC.append((np.linalg.cond(M), scaled_cond(M), abs(c[0] - est), abs(c[0] - h - lo), lo, c[0] - h))
    return est, lo, hi


def fit_rec(tau, y, sg):
    out = _fit(tau, y, sg)
    if out[0] is not None or "scale" in out[1]:
        tot, parts = np.zeros(len(ps.G_GRID)), []
        for k in np.unique(sg):
            m = sg == k
            if m.sum() < 2:
                continue
            U = ps.g_basis(tau[m])
            U = U - U.mean(0)
            yy = y[m] - y[m].mean()
            tot += yy @ yy - (yy @ U) ** 2 / (U * U).sum(0)
            parts.append((tau[m], yy))
        g, _ = ps.refine(tot)
        g = g if abs(g) > 1e-9 else 1e-9
        ok = all(yy @ (np.expm1(g * t) / g) > 0 for t, yy in parts)     # yy is centred
        REC.append((out[0] is not None, ok))
    return out


def job(a):
    i, test, scen, noise, devs, lam = a
    ps.h1_interval, ps.q1_fit = interval_rec, fit_rec
    REC.clear()
    ps.run(devs, lam, noise, REPS_H1 if test == "H1" else REPS_Q1, ps.SC[scen], tests=(test,),
           rng=np.random.default_rng(SEED0 + i))
    return test, np.array(REC, float)


if __name__ == "__main__":
    lam = {}                      # the grid's lambda, to the 3 decimals published
    for line in (Path(ps.__file__).parent / "power_results_v0.8.md").read_text(encoding="utf-8").splitlines():
        c = [x.strip() for x in line.split("|")]
        if len(c) > 10 and "pass if" in line:
            lam[c[1]] = float(c[5])
    assert set(lam) == {r[0] for r in ps.LOCK_ROWS}
    jobs = [(i, t, sc, no, d, lam[row]) for i, (row, t, sc, no, d) in enumerate(ps.LOCK_ROWS)]
    with ProcessPoolExecutor(max_workers=12) as ex:
        res = list(ex.map(job, jobs))
    A = np.vstack([r for t, r in res if t == "H1" and len(r)])
    C = np.vstack([r for t, r in res if t == "Q1" and len(r)])
    print("A. H1 designs: %d (%d rows x %d replications, those reaching the regression)"
          % (len(A), sum(t == "H1" for t, _ in res), REPS_H1))
    print("condition number of X: median %.3g, 99.9%% %.3g, max %.3g" % (np.median(A[:, 0]), np.quantile(A[:, 0], .999), A[:, 0].max()))
    print("normal equations against SVD: largest difference in the estimate %.2g, in the lower bound %.2g" % (A[:, 2].max(), A[:, 3].max()))
    print("condition number after scaling the columns: median %.3g, 99.9%% %.3g, max %.3g" % (np.median(A[:, 1]), np.quantile(A[:, 1], .999), A[:, 1].max()))
    print("decisions that differ: %d" % ((A[:, 4] > ps.SESOI_BETA) != (A[:, 5] > ps.SESOI_BETA)).sum())
    print()
    print("B. Nearly collinear designs (10 developers, 4 windows): lower bound")
    print("eps | condition number | with scaled columns | full rank by matrix_rank | exact | simulator | analysis script | SVD")
    rng = np.random.default_rng(SEED0 - 1)
    dz, noise_k, noise_y = rng.normal(0.3, 0.1, 40), rng.normal(0, 1, 40), rng.normal(0, 0.05, 40)
    g, w = np.repeat(np.arange(10), 4), np.tile(np.arange(4), 10)
    D = np.column_stack([(g[:, None] == np.arange(10)).astype(float), (w[:, None] == np.arange(1, 4)).astype(float)])
    for eps in (1e-2, 1e-4, 1e-6, 1e-7, 1e-8, 1e-9, 1e-10, 1e-12, 1e-14):
        M = np.column_stack([dz, 3 * dz + eps * noise_k, D])
        y = 1 + 0.5 * dz + noise_y
        full = np.linalg.matrix_rank(M) == M.shape[1]
        cs, Xs = svd_solve(M, y)
        try:
            a = "%.6g" % _interval(M, y, g)[1]
        except (np.linalg.LinAlgError, ValueError) as err:
            a = type(err).__name__
        try:
            with np.errstate(invalid="ignore"):
                c, h, _ = conf.wider_interval(M, y, g)
            s = "%.6g (%s)" % (c[0] - h[0], conf.decide_h1(c[0] - h[0])) if full else "not run"
        except np.linalg.LinAlgError as err:
            s = type(err).__name__
        print("%.0e | %.2g | %.2g | %s | %.6g | %s | %s | %.6g" % (eps, np.linalg.cond(M), scaled_cond(M), "yes" if full else "no",
              exact_lower(M, y, g), a, s, cs[0] - half_widths(M, y, g, cs, Xs)))
    print()
    print("C. Q1 developer fits reaching the scale check: %d (%d rows x %d replications)"
          % (len(C), sum(t == "Q1" for t, _ in res), REPS_Q1))
    print("accepted at the grid point, a scale not positive at the refined g: %d" % ((C[:, 0] == 1) & (C[:, 1] == 0)).sum())
    print("rejected at the grid point, every scale positive at the refined g: %d" % ((C[:, 0] == 0) & (C[:, 1] == 1)).sum())
    print("rejected at both: %d" % ((C[:, 0] == 0) & (C[:, 1] == 0)).sum())
