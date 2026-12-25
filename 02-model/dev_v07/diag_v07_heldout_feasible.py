"""v0.7 feasibility check of the held-out rows (development seed 20251721 + i).
Prints ONLY whether each row runs, its lambda, and the share of runs that give
the smallest tested rate its denominator. No outcome or error count is
computed into the output, so the held-out rows' error rates stay unseen until
the lock run.

Usage: python diag_v07_heldout_feasible.py
"""
import sys
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import power_simulation as ps

REPS = 1000


def one(i):
    row, test, scen, noise, devs = ps.LOCK_ROWS[i]
    lam = ps.lock_lambda(test, scen, {})
    res = ps.run(devs, lam, noise, REPS, ps.SC[scen], seed=20251721 + i, tests=(test,))
    return row, lam, min(ps.denominators(test, res)) / REPS


if __name__ == "__main__":
    idx = [i for i, r in enumerate(ps.LOCK_ROWS) if r[0].startswith("HO-")]
    with ProcessPoolExecutor(max_workers=len(idx)) as ex:
        for row, lam, share in ex.map(one, idx):
            print("%s runs; lambda %.3f; smallest denominator share %.3f -> about %.0f replications for %d"
                  % (row, lam, share, ps.MIN_DENOM / share if share else float("inf"), ps.MIN_DENOM), flush=True)
