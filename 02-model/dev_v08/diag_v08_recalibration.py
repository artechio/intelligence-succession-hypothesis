"""v0.8 check after the lock (POST HOC; after the third GPT-6.2 re-review of
v0.8, findings 3 and 4). The H1 threshold rows at a lambda calibrated on many
populations instead of one.

The lock grid sets lambda where the noise-free beta of ONE population of 20,000
developers (seed 1) is 0.5. diag_v08_calibration estimated the error of that for
two data-generating processes, and its part B stayed on the seed-1 calibration.
Here, for every distinct data-generating process of the H1 threshold rows:
  A. the mean beta of 20 populations (seeds 1-20) at the grid's lambda;
  B. lambda is solved so that the mean beta of those 20 populations is 0.5, and
     checked on 20 populations not used for it (seeds 21-40);
  C. every H1 threshold row is run at that lambda with the grid's stopping rule
     and pass limits, at most 100,000 replications (this stops only HO7-3
     early), on development seeds 20300801 + row index.
The recalibrated lambda is an estimate; the out-of-sample mean in B and its
standard error show how good. Q1 needs no such check: each run is judged against
its own realised g, not against the calibrated value.

It changes no rule, row, result file or verdict. Run from the repository root:
    python 02-model/dev_v08/diag_v08_recalibration.py
"""
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.dont_write_bytecode = True
import numpy as np  # noqa: E402
import power_simulation as ps  # noqa: E402

SEED0, MAX_REPS = 20300801, 100000
KEYS = ("variant", "idio", "rho_zk", "rho_zk_year")


def betas(lam, dgp, seeds):
    return np.array([ps.true_estimands(lam, dgp, seed=s)[0] for s in seeds])


def calibrate(args):
    key, lam0 = args
    dgp = dict(key)
    b0 = betas(lam0, dgp, range(1, 21))
    x0, f0, x1 = lam0, b0.mean(), lam0 - 0.01                     # secant: beta is near-linear in lambda here
    f1 = betas(x1, dgp, range(1, 21)).mean()
    for _ in range(4):
        if abs(f1 - 0.5) < 5e-5:
            break
        x0, f0, x1 = x1, f1, x1 + (0.5 - f1) * (x1 - x0) / (f1 - f0)
        f1 = betas(x1, dgp, range(1, 21)).mean()
    assert abs(f1 - 0.5) < 5e-4, (key, x1, f1)
    return key, lam0, b0, x1, f1, betas(x1, dgp, range(21, 41))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    cache, rows = {}, []
    for i, (row, test, scen, noise, devs) in enumerate(ps.LOCK_ROWS):
        if test == "H1" and "λ = 0" not in scen:
            ps.lock_lambda(test, scen, cache)
            key = tuple(sorted((k, v) for k, v in ps.SC[scen].items() if k in KEYS))
            rows.append((i, row, scen, noise, devs, key))
    used = {}
    for i, row, scen, noise, devs, key in rows:
        used.setdefault(key, []).append(row)
    with ProcessPoolExecutor(max_workers=12) as ex:
        cal = {c[0]: c for c in ex.map(calibrate, [(k, cache[("H1", k)]) for k in used])}
        jobs = [(i, row, "H1", scen, noise, devs, cal[key][3], SEED0 + i, ps.CHUNK_LOCK, ps.MIN_DENOM,
                 MAX_REPS) for i, row, scen, noise, devs, key in rows]
        res = dict(ex.map(ps.run_lock_row, jobs))
    print("A and B: calibration on 20 populations of %d (seeds 1-20), checked on seeds 21-40" % ps.POP)
    print("process | rows | grid lambda | mean beta there (SE) | recalibrated lambda | mean beta, seeds 1-20 | "
          "mean beta, seeds 21-40 (SE)")
    se = lambda b: b.std(ddof=1) / np.sqrt(len(b))
    for key, names in used.items():
        _, lam0, b0, lam, b1, b2 = cal[key]
        print("%s | %s | %.4f | %.4f (%.4f) | %.4f | %.4f | %.4f (%.4f)" % (
            ", ".join("%s=%s" % kv for kv in key) or "main", ", ".join(names), lam0, b0.mean(), se(b0), lam, b1,
            b2.mean(), se(b2)))
    m = [cal[k][2].mean() for k in used]
    print("Range of the estimated mean beta at the grid's lambda: %.4f to %.4f" % (min(m), max(m)))
    print()
    print("C: 'supported' at the recalibrated lambda (estimated true beta = 0.5), the same rows, new seeds")
    print("row | lambda | replications | tested rates | verdict under the grid's rule")
    top, bad = (0, ""), []
    for i, row, scen, noise, devs, key in rows:
        r = res[i]
        tested, _ = ps.row_counts("H1", r, r["reps"])
        verdict, checks = ps.verdict_of(tested, ps.MIN_DENOM)
        rep = row in ps.REPORTED_ROWS
        print("%s%s | %.4f | %d | %s | %s" % (row, " (reported, not tested)" if rep else "", cal[key][3], r["reps"],
                                              ps.fmt_checks(checks, tested), verdict))
        if not rep:
            top = max([top] + [(k / n, row) for _, k, n in tested if n >= ps.MIN_DENOM])
            bad += [row] if any(k > ps.pass_count(n) for _, k, n in tested) else []
    print("Highest tested rate at full size: %.3f%% (%s); tested rows above a limit: %s" % (
        100 * top[0], top[1], ", ".join(bad) or "none"))
