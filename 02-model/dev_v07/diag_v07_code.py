"""v0.7 development check on the v0.7 working code (development seed 20251521 + i;
not a lock run). Runs selected rows of the working LOCK_ROWS through the v0.7
lock-row runner with a smaller target denominator (10,000), to see H1 under the
designated frontier rule, the new compute-error rows, and Q1 with the
release-date target, and to time the code.

Usage: python diag_v07_code.py ROW [ROW ...]
"""
import sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import power_simulation as ps

DEV_SEED = 20251521

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    cache = {}
    want = sys.argv[1:]
    jobs = []
    for i, (row, test, scen, noise, devs) in enumerate(ps.LOCK_ROWS):
        if row not in want:
            continue
        lam = ps.lock_lambda(test, scen, cache)
        jobs.append((i, row, test, scen, noise, devs, lam, DEV_SEED + i, 5000, 10000, 100000))
    from concurrent.futures import ProcessPoolExecutor
    t0 = time.time()
    with ProcessPoolExecutor(max_workers=len(jobs)) as ex:
        for i, res in ex.map(ps.run_lock_row, jobs):
            row, test = ps.LOCK_ROWS[i][0], ps.LOCK_ROWS[i][1]
            tested, reported = ps.row_counts(test, res, res["reps"])
            v, checks = ps.verdict_of(tested, 10000)
            print("%s runs=%d %s | %s | %.0fs" % (row, res["reps"], ps.fmt_checks(checks, tested),
                  "; ".join("%s %.2f%%" % (n, 100 * k / d) for n, k, d in reported), time.time() - t0), flush=True)
