"""v0.8 development diagnostic (POST HOC; development seeds 20300701 + j for the
replications, j the data-generating process, the same at every target (common
random numbers, so differences between targets are precise); population seeds 1-20; after the second GPT-6.2 re-review of
v0.8, finding 7). How precisely the H1 threshold rows sit at true beta = 0.5,
and how much a small error in that calibration moves the false-"supported" rate.

Part A. The lock grid sets lambda where the noise-free beta of one population of
20,000 developers (seed 1) is 0.5. Here beta at that lambda is recomputed on 20
populations (seeds 1-20); their mean estimates the true beta of the row, and the
local slope d beta / d lambda converts the difference into lambda.

Part B. The false-"supported" rate (very precise noise, 20 developers) at
lambda calibrated (seed 1) to true beta 0.49, 0.495, 0.5, 0.505 and 0.51, for
two data-generating processes: the main model (rows H1-3, H1-7, H1-8 ...) and
industry shocks + developer shocks 0.15 (row H1-13, the highest tested H1 rate
in the v0.8 grid, 1.607% against a limit of about 2.8%).

Descriptive; it changes no rule, row or verdict. Run from the repository root:
    python 02-model/dev_v08/diag_v08_calibration.py
"""
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.dont_write_bytecode = True
import numpy as np  # noqa: E402
import power_simulation as ps  # noqa: E402

SEED0, REPS, DEVS, NOISE = 20300701, 30000, 20, "very precise"
DGPS = [("main (H1-3)", "main"), ("industry + developer shocks 0.15 (H1-13)", "industry shocks + developer shocks")]
TARGETS = (0.49, 0.495, 0.5, 0.505, 0.51)


def dgp_of(key):
    return {k: v for k, v in ps.SC[key].items() if k in ("variant", "idio", "rho_zk", "rho_zk_year")}


def part_a(key):
    dgp = dgp_of(key)
    lam = ps.solve_lam(ps.SESOI_BETA, "beta", dgp)
    betas = [ps.true_estimands(lam, dgp, seed=s)[0] for s in range(1, 21)]
    d = 0.01
    slope = (ps.true_estimands(lam + d, dgp, seed=1)[0] - ps.true_estimands(lam - d, dgp, seed=1)[0]) / (2 * d)
    return key, lam, betas, slope


def part_b(args):
    i, key, target = args
    dgp = dgp_of(key)
    lam = ps.solve_lam(target, "beta", dgp)
    j = [k for _, k in DGPS].index(key)
    r = ps.run(DEVS, lam, NOISE, REPS, ps.SC[key], seed=SEED0 + j, tests=("H1",))
    return i, key, target, lam, r["h1"]["supported"], REPS - r["h1"]["not identifiable"]


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    jobs = [(i, key, tg) for i, (key, tg) in enumerate((k, t) for _, k in DGPS for t in TARGETS)]
    with ProcessPoolExecutor(max_workers=6) as ex:
        fa = [ex.submit(part_a, key) for _, key in DGPS]
        fb = list(ex.map(part_b, jobs))
        ra = [f.result() for f in fa]
    names = dict((k, n) for n, k in DGPS)
    print("Part A: true beta at the lock grid's lambda (calibrated on population seed 1), on 20 populations of %d"
          % ps.POP)
    print("dgp | lambda | beta, seed 1 | mean of 20 | sd | SE of mean | min-max | d beta/d lambda | "
          "lambda shift to make the mean 0.5")
    for key, lam, betas, slope in ra:
        b = np.array(betas)
        print("%s | %.4f | %.4f | %.4f | %.4f | %.4f | %.4f-%.4f | %.3f | %+.4f" % (
            names[key], lam, b[0], b.mean(), b.std(ddof=1), b.std(ddof=1) / np.sqrt(len(b)), b.min(), b.max(),
            slope, (0.5 - b.mean()) / slope))
    print()
    print("Part B: false 'supported' (all runs) at lambda calibrated to each true beta; %s noise, %d developers, "
          "%d replications, seed %d + j for every target of dgp j" % (NOISE, DEVS, REPS, SEED0))
    print("dgp | target beta | lambda | supported / runs | rate | pass limit at this n")
    from scipy import stats
    lim = int(stats.binom.ppf(0.999, REPS, 0.025))
    for i, key, target, lam, k, ident in fb:
        print("%s | %.3f | %.4f | %d / %d | %.3f%% | %d (%.2f%%)" % (names[key], target, lam, k, REPS,
                                                                  100 * k / REPS, lim, 100 * lim / REPS))
