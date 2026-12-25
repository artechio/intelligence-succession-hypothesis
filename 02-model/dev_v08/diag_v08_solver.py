"""v0.8 check after the lock (POST HOC; observer's decision, 2026-12-23, on the
fourth GPT-6.2 re-review of v0.8, finding 4). Development seeds 20301001 + row.
No row, result file or verdict changes; the frozen simulator is only wrapped.

Compares the H1 solver now in 04-analysis/confirmatory.py (singular value
decomposition with scaled columns; "not identifiable" above condition number
COND_MAX) with the frozen simulator's inv(X'X), and with exact arithmetic on the
nearly collinear designs of diag_v08_numerics. That script's log describes the
analysis script BEFORE this change (commit eb02b1f).

    python 02-model/dev_v08/diag_v08_solver.py
"""
from concurrent.futures import ProcessPoolExecutor

import diag_v08_numerics as d  # noqa: E402
import numpy as np

ps, conf = d.ps, d.conf
SEED0, REPS = 20301001, 400
_interval = ps.h1_interval
REC = []


def rec(M, y, g):
    est, lo, hi = _interval(M, y, g)
    ok = conf.estimable(M)
    c, h, _ = conf.wider_interval(M, y, g)
    REC.append((ok, np.linalg.cond(conf.scaled(M)[0]), abs(c[0] - est), abs(c[0] - h[0] - lo),
                lo > ps.SESOI_BETA, c[0] - h[0] > ps.SESOI_BETA))
    return est, lo, hi


def job(a):
    i, scen, noise, devs, lam = a
    ps.h1_interval = rec
    REC.clear()
    ps.run(devs, lam, noise, REPS, ps.SC[scen], tests=("H1",), rng=np.random.default_rng(SEED0 + i))
    return np.array(REC, float)


if __name__ == "__main__":
    lam = {}
    for line in (d.Path(ps.__file__).parent / "power_results_v0.8.md").read_text(encoding="utf-8").splitlines():
        c = [x.strip() for x in line.split("|")]
        if len(c) > 10 and "pass if" in line:
            lam[c[1]] = float(c[5])
    jobs = [(i, sc, no, dv, lam[row]) for i, (row, t, sc, no, dv) in enumerate(ps.LOCK_ROWS) if t == "H1"]
    with ProcessPoolExecutor(max_workers=12) as ex:
        A = np.vstack([r for r in ex.map(job, jobs) if len(r)])
    print("A. H1 designs reaching the regression: %d (%d rows x %d replications)" % (len(A), len(jobs), REPS))
    print("refused by the conditioning rule: %d; largest scaled condition number %.3g" % ((A[:, 0] == 0).sum(), A[:, 1].max()))
    print("largest difference in the estimate %.2g, in the lower bound %.2g" % (A[:, 2].max(), A[:, 3].max()))
    print("supported by the simulator: %d; decisions that differ: %d" % (A[:, 4].sum(), (A[:, 4] != A[:, 5]).sum()))
    print()
    print("B. Nearly collinear designs (as in diag_v08_numerics): lower bound")
    print("eps | scaled condition number | exact | analysis script")
    rng = np.random.default_rng(d.SEED0 - 1)
    dz, noise_k, noise_y = rng.normal(0.3, 0.1, 40), rng.normal(0, 1, 40), rng.normal(0, 0.05, 40)
    g, w = np.repeat(np.arange(10), 4), np.tile(np.arange(4), 10)
    D = np.column_stack([(g[:, None] == np.arange(10)).astype(float), (w[:, None] == np.arange(1, 4)).astype(float)])
    for eps in (1e-2, 1e-4, 1e-6, 1e-7, 3e-8, 1e-8, 1e-9, 1e-10, 1e-12, 1e-14):
        M = np.column_stack([dz, 3 * dz + eps * noise_k, D])
        y = 1 + 0.5 * dz + noise_y
        s = "not identifiable"
        if conf.estimable(M):
            c, h, _ = conf.wider_interval(M, y, g)
            s = "%.6g" % (c[0] - h[0])
        print("%.0e | %.2g | %.6g | %s" % (eps, np.linalg.cond(conf.scaled(M)[0]), d.exact_lower(M, y, g), s))
