"""v0.8 check after the lock (POST HOC; after the sixth GPT-6.2 re-review of
v0.8, finding 2). H1's registered solver and conditioning limit, on designs made
almost collinear on purpose, against 60-digit arithmetic (mpmath).

Designs: developer and window fixed effects, four windows, 4, 10 or 20
developers, REPS random draws each, in five families of near collinearity:
  dk~dz    compute change almost proportional to dZ
  dz~dev   dZ almost constant within each developer
  dz~win   dZ almost the same for all developers in a window
  dz~all   dZ almost a combination of compute, developers and windows
  dk~dev   compute change almost constant within each developer (dZ is not involved)
Each is tuned to scaled condition numbers from 1e3 to 1e10, including 0.99e8 and
1.01e8, just below and just above the registered limit of 1e8. The outcome is then
shifted so that the exact lower bound lies 0.05 half-widths above, or below, the
threshold 0.5 (alternately), where a wrong bound can change the decision.

Compared: coefficient, classical and clustered half-width, lower bound, decision.
The floating-point design is taken as exact.

Fixed before the run:
- criterion: below the limit, the lower bound is within 1 % of the exact
  half-width of the exact bound, in every design; no decision differs; designs at
  0.99e8 are accepted and those at 1.01e8 refused, as with exact condition numbers;
- expected by the author: the criterion FAILS close to the limit. The earlier log
  (diag_v08_numerics, part B) has an error of 0.6 % at 2.9e7. wider_interval forms
  the middle matrix of the clustered variance first, so its relative error should
  grow with the square of the condition number times 1e-16, which is about 1 at the
  limit. The arm "by scores" (the same formula, summed so that it is not formed)
  tests that explanation;
- whatever the result, the registered solver and limit are not changed here: that
  needs the observer and a new H1 grid.
Extension, added after the first result was known (advisor's point: the largest of
60 designs is not a bound): --more draws MORE further designs per family and number
of developers at 1e7, 3e7 and 0.99e8 only, and prints the spread of the error.
Its output is appended to the log.

Seed 20331224. Run from the repository root:
    python 02-model/dev_v08/diag_v08_near_collinear.py
"""
import os
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

for _v in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[_v] = "1"
sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "04-analysis"))
import mpmath as mp  # noqa: E402
import numpy as np  # noqa: E402
from scipy import stats  # noqa: E402
import confirmatory as conf  # noqa: E402

mp.mp.dps = 60
SEED, REPS, MORE, WORKERS, TOL = 20331224, 4, 40, 4, 0.01
FAMILIES = ("dk~dz", "dz~dev", "dz~win", "dz~all", "dk~dev")
TARGETS = (1e3, 1e4, 1e5, 1e6, 3e6, 1e7, 3e7, 0.99e8, 1.01e8, 1e9, 1e10)


def design(fam, G, rng):
    """eps -> design matrix [dz, dk, developers, windows 2-4]."""
    dev, win = np.repeat(np.arange(G), 4), np.tile(np.arange(4), G)
    D = np.column_stack([(dev[:, None] == np.arange(G)).astype(float), (win[:, None] == np.arange(1, 4)).astype(float)])
    dz, dk, noise = rng.normal(0.3, 0.1, 4 * G), rng.normal(1.3, 0.3, 4 * G), rng.normal(0, 1, 4 * G)
    by_dev, by_win = rng.normal(0.3, 0.1, G)[dev], rng.normal(0.3, 0.1, 4)[win]

    def make(eps):
        z, k = dz, dk
        if fam == "dk~dz":
            k = 3 * dz + eps * noise
        elif fam == "dz~dev":
            z = by_dev + eps * noise
        elif fam == "dz~win":
            z = by_win + eps * noise
        elif fam == "dz~all":
            z = 0.2 * dk + by_dev + by_win + eps * noise
        else:
            k = 4 * by_dev + eps * noise
        return np.column_stack([z, k, D])
    return make, dev


def tune(make, target):
    eps = 1 / target
    for _ in range(12):
        eps *= conf.condition(make(eps)) / target
    return make(eps)


def exact(M, y, dev):
    """Coefficient, classical and clustered half-width of dZ, in 60 digits (t quantiles from SciPy)."""
    n, p = M.shape
    X, Y = mp.matrix(M.tolist()), mp.matrix(y.tolist())
    A = X.T * X
    b = mp.lu_solve(A, X.T * Y)
    unit = mp.matrix(p, 1)
    unit[0] = 1
    a = X * mp.lu_solve(A, unit)                     # weights of the coefficient of dZ
    e = Y - X * b
    cl = mp.sqrt(mp.fsum(v * v for v in e) / (n - p) * mp.fsum(v * v for v in a))
    G = len(set(dev.tolist()))
    cr = mp.sqrt(mp.mpf(G) / (G - 1) * mp.mpf(n - 1) / (n - p) * mp.fsum(
        mp.fsum(a[i] * e[i] for i in np.nonzero(dev == g)[0].tolist()) ** 2 for g in range(G)))
    return b[0], cl * stats.t.ppf(0.975, n - p), cr * stats.t.ppf(0.975, G - 1)


def exact_condition(M):
    X = mp.matrix(M.tolist())
    for j in range(X.cols):
        s = mp.sqrt(mp.fsum(X[i, j] ** 2 for i in range(X.rows)))
        for i in range(X.rows):
            X[i, j] /= s
    ev = mp.eigsy(X.T * X, eigvals_only=True)
    return float(mp.sqrt(max(ev) / min(ev)))


def by_scores(M, y, dev):
    """Clustered half-width from the same decomposition, without forming the middle matrix."""
    n, p = M.shape
    Xs, length = conf.scaled(M)
    U, s, Vt = np.linalg.svd(Xs, full_matrices=False)
    w = (Vt[:, 0] / s) @ U.T / length[0]
    e = y - U @ (U.T @ y)
    G = len(set(dev.tolist()))
    v = sum((w[dev == g] @ e[dev == g]) ** 2 for g in range(G))
    return stats.t.ppf(0.975, G - 1) * np.sqrt(G / (G - 1) * (n - 1) / (n - p) * v)


def one(job):
    f, G, r = job[:3]
    targets = job[3] if len(job) > 3 else TARGETS
    rng = np.random.default_rng([SEED, f, G, r])
    make, dev = design(FAMILIES[f], G, rng)
    y0 = 0.05 * rng.normal(size=4 * G)
    out = []
    for j, target in enumerate(targets):
        M = tune(make, target)
        y = 1 + 0.5 * M[:, 0] + y0
        b, cl, cr = exact(M, y, dev)
        h = max(cl, cr)
        sign = 1 if (j + r) % 2 else -1
        y = y + float(0.5 + sign * 0.05 * h - (b - h)) * M[:, 0]
        b, cl, cr = exact(M, y, dev)                 # again, for the outcome as rounded
        h = max(cl, cr)
        coef, half, info = conf.wider_interval(M, y, dev)
        t_cl, t_cr = stats.t.ppf(0.975, 4 * G - M.shape[1]), stats.t.ppf(0.975, G - 1)
        lo, ref = coef[0] - half[0], b - h
        out.append((target, conf.estimable(M), exact_condition(M) if len(job) == 3 and abs(target / 1e8 - 1) < 0.02 else float("nan"),
                    float(abs(coef[0] - b) / h), float(abs(info[1][0] * t_cl - cl) / cl), float(abs(info[2][0] * t_cr - cr) / cr),
                    float((lo - ref) / h), (lo > 0.5) != bool(ref > 0.5), float(abs(by_scores(M, y, dev) - cr) / cr),
                    bool(cr > cl), float(ref - mp.mpf("0.5")) > 0))
    return FAMILIES[f], out


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    if "--more" in sys.argv:
        some = (1e7, 3e7, 0.99e8)
        jobs = [(f, G, r, some) for f in range(len(FAMILIES)) for G in (4, 10, 20) for r in range(REPS, REPS + MORE)]
        with ProcessPoolExecutor(max_workers=12) as ex:
            res = list(ex.map(one, jobs))
        print("\nEXTENSION (after the first result was known): %d further designs per condition number" % len(jobs))
        print("condition | lower bound, error / half-width: median, 95%, 99%, largest | share off by > 1%, > 5% | clustered SE, largest error | wrong decisions")
        for j, t in enumerate(some):
            a = [o[j] for _, o in res]
            e = np.abs([x[6] for x in a])
            print("%.3g | %.1e, %.1e, %.1e, %.1e | %.1f%%, %.1f%% | %.1e | %d" % (
                t, *np.quantile(e, [.5, .95, .99, 1]), 100 * (e > TOL).mean(), 100 * (e > 0.05).mean(), max(x[5] for x in a), sum(x[7] for x in a)))
        sys.exit()
    jobs = [(f, G, r) for f in range(len(FAMILIES)) for G in (4, 10, 20) for r in range(REPS)]
    with ProcessPoolExecutor(max_workers=WORKERS) as ex:
        res = list(ex.map(one, jobs))
    print("Largest error over %d designs per condition number (%d families, 4/10/20 developers, %d draws)" % (len(jobs), len(FAMILIES), REPS))
    print("condition | accepted | coefficient / half-width | classical | clustered | clustered, by scores | lower bound / half-width | too high / too low by > 1% | wrong decisions")
    for j, t in enumerate(TARGETS):
        a = [o[j] for _, o in res]
        print("%.3g | %d of %d | %.1e | %.1e | %.1e | %.1e | %.1e | %d / %d | %d" % (
            t, sum(x[1] for x in a), len(a), *(max(x[k] for x in a) for k in (3, 4, 5, 8)), max(abs(x[6]) for x in a),
            sum(x[6] > TOL for x in a), sum(x[6] < -TOL for x in a), sum(x[7] for x in a)))
    print()
    print("Largest error of the lower bound / half-width, by family")
    print("condition | " + " | ".join(FAMILIES))
    for j, t in enumerate(TARGETS):
        print("%.3g | %s" % (t, " | ".join("%.1e" % max(abs(o[j][6]) for f, o in res if f == fam) for fam in FAMILIES)))
    print()
    near = [x for _, o in res for x in o if x[2] == x[2]]
    print("Exact condition number at the limit: %d designs, %.6g to %.6g; accepted or refused as it says: %d" % (
        len(near), min(x[2] for x in near), max(x[2] for x in near), sum(x[1] == (x[2] <= conf.COND_MAX) for x in near)))
    below = [x for _, o in res for x in o if x[1]]
    print("False \"supported\" by rounding below the limit: %d; missed: %d" % (
        sum(x[7] and not x[10] for x in below), sum(x[7] and x[10] for x in below)))
    ok = [t for j, t in enumerate(TARGETS) if t < conf.COND_MAX and all(abs(o[j][6]) <= TOL and not o[j][7] for _, o in res)]
    print("Criterion (error at most 1%% of the half-width, no wrong decision) met at: %s" % ", ".join("%.3g" % t for t in ok))
    print("CRITERION %s" % ("MET" if len(ok) == sum(t < conf.COND_MAX for t in TARGETS) else "NOT MET"))
