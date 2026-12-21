"""v0.7 development check (development seed 20251621 + i; not a lock run):
share of replications that give each tested rate its denominator, for every
working lock row, to check that 25,000 is reachable within the cap.

Usage: python diag_v07_denoms.py
"""
import sys
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import power_simulation as ps

REPS = 2000


def one(i):
    row, test, scen, noise, devs = ps.LOCK_ROWS[i]
    lam = ps.lock_lambda(test, scen, {})
    res = ps.run(devs, lam, noise, REPS, ps.SC[scen], seed=20251621 + i, tests=(test,))
    share = min(ps.denominators(test, res)) / REPS
    return row, share


if __name__ == "__main__":
    with ProcessPoolExecutor(max_workers=14) as ex:
        for row, share in ex.map(one, range(len(ps.LOCK_ROWS))):
            need = ps.MIN_DENOM / share if share else float("inf")
            print("%s smallest denominator share %.3f -> about %.0f replications for %d" % (
                row, share, need, ps.MIN_DENOM), flush=True)
