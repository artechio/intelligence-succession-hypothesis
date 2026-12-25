"""v0.8 check after the lock (POST HOC; found by the author while extending the
parity test after the second GPT-6.2 re-review of v0.8). The registered
validity check 5 of section 3.4 ("consistent": at least four consecutive yearly
measurements) drops a developer's whole S series when its figures have no run of
four consecutive boundaries. prepare.py applies it; the frozen simulator does
not, so in the lock rows with unpublished S figures (H1-25, H1-26, HO-3) a
developer whose only gap is at boundary 2, 3 or 4 kept the windows the
analysis script would drop.

This re-runs those three rows exactly as the lock grid did (same seeds,
SEED_LOCK + row index, same stopping rule), once as frozen (to reproduce the
published counts) and once with the check applied to the simulated S figures
before analysis (the whole series set to missing). The random streams are
identical: the check only post-processes the measured figures.

It changes no rule, row, result file or verdict; it reports what the three rows
give under the registered procedure. Run from the repository root:
    python 02-model/dev_v08/diag_v08_consecutive.py
"""
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.dont_write_bytecode = True
import numpy as np  # noqa: E402
import power_simulation as ps  # noqa: E402

ROWS = ("H1-25", "H1-26", "HO-3")
CONSECUTIVE_MIN = 4                     # prepare.py, validity check 5 (section 3.4)
_measure = ps.measure


def measure_with_check(rng, sim, sigma_c, sigma_s, sc):
    obs = _measure(rng, sim, sigma_c, sigma_s, sc)
    s = obs["s_obs"]
    ok = np.isfinite(s[:, 1:ps.YEARS + 1])
    best = np.zeros(len(s), int)
    run = np.zeros(len(s), int)
    for b in range(ok.shape[1]):
        run = np.where(ok[:, b], run + 1, 0)
        best = np.maximum(best, run)
    s[best < CONSECUTIVE_MIN, 1:] = np.nan
    obs["s_obs"] = s
    return obs


def one(args):
    checked, job = args
    ps.measure = measure_with_check if checked else _measure
    i, res = ps.run_lock_row(job)
    return checked, i, res


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    cache, jobs = {}, []
    for i, (row, test, scen, noise, devs) in enumerate(ps.LOCK_ROWS):
        if row in ROWS:
            lam = ps.lock_lambda(test, scen, cache)
            job = (i, row, test, scen, noise, devs, lam, ps.SEED_LOCK + i, ps.CHUNK_LOCK, ps.MIN_DENOM,
                   ps.MAX_REPS_LOCK)
            jobs += [(False, job), (True, job)]
    with ProcessPoolExecutor(max_workers=6) as ex:
        out = sorted(ex.map(one, jobs), key=lambda x: (x[1], x[0]))
    print("Lock rows with unpublished S figures, lock seeds, as frozen and with validity check 5 applied")
    print("row | procedure | replications | not identifiable | tested rates | verdict")
    for checked, i, res in out:
        row = ps.LOCK_ROWS[i][0]
        reps = res["reps"]
        tested, _ = ps.row_counts("H1", res, reps)
        verdict, checks = ps.verdict_of(tested, ps.MIN_DENOM)
        print("%s | %s | %d | %d | %s | %s" % (row, "check 5 applied" if checked else "as frozen", reps,
                                               res["h1"]["not identifiable"], ps.fmt_checks(checks, tested),
                                               verdict))
