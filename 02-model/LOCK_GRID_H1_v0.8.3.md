# Lock grid v0.8.3, H1 only

**Status:** fixed before any run with its seed. It is committed before the separate commit that freezes the code. The run is done once, from that freeze commit.

**Why there is a new grid.** H1 passed the v0.8.1 grid ([`LOCK_GRID_H1_v0.8.1.md`](LOCK_GRID_H1_v0.8.1.md)). A later test against 60-digit arithmetic ([log](dev_v08/diag_v08_near_collinear.log); sixth GPT-6.2 re-review of v0.8, finding 2) found that H1's interval is inaccurate for designs close to the conditioning limit. The observer decided to correct the calculation and run a new grid ("Fix and rerun H1", 2026-12-24). Under the rule approved with the v0.8.1 grid, any change to how H1 reaches its outcome needs a new grid file and new seeds.

**Scope.** H1 only. Q1 does not use the changed function and keeps its v0.8.2 grid ([`LOCK_GRID_Q1_v0.8.2.md`](LOCK_GRID_Q1_v0.8.2.md)).

## What changed in H1

Only the arithmetic of `wider_interval` in `04-analysis/confirmatory.py`. The formula, the design, the gate, the limit of 10⁸ and the decision rule are the same.
- The clustered variance is summed from one score per developer. Before, its middle matrix was formed first, which lost accuracy with the square of the condition number.
- The calculation is done for the scaled columns, and their lengths are divided out last.

**Effect near the limit** ([log](dev_v08/diag_v08_near_collinear_fixed.log)), same designs before and after: at a condition number of 0.99 × 10⁸, the largest error of the lower bound falls from 12% of the interval's half-width to less than 0.00001%, and wrong decisions from 2 to 0 in 660 designs. The author's criterion (at most 1%, no wrong decision) is now met at every condition number tested below the limit.

## What the author already knew

**A pass is expected.** This is a check on new random draws, not a blind test.
- All 36 tested rows passed the v0.8.1 grid, with a highest rate of 1.90%. Its largest condition number was 2,070, where the old error was negligible.
- With the new calculation, the first block of 5,000 replications of each of the 41 rows of the v0.8.1 grid gives exactly the committed counts.
- A smoke run of 60 replications a row, on other seeds, was made to check that the program runs.
- The reported selective-attribution rows HO7-1, H1-R2 and H1-R3 are expected to be above the limit again.

**There are no new held-out rows.** All 41 rows have been seen.

## Choices

The observer decided on the fix and the new run. The other choices were not put to the observer again. They are those the observer approved for the v0.8.1 grid (2026-12-23) and the v0.8.2 grid (2026-12-24): numbers of runs fixed in advance, calibration on 60 populations, no new held-out rows, no second run after a failure, and the rule for changes after a pass. The composite lock condition is updated in the same way: this grid takes the place of v0.8.1.

## Procedure, rows and calibration

[`lock_h1_v083.py`](lock_h1_v083.py) runs the v0.8.1 program, [`lock_h1_v081.py`](lock_h1_v081.py), which is unchanged. Everything in the v0.8.1 grid file under "Procedure tested", "Rows", "Calibration" and "Pass rule" applies here, with two differences: the registered `run_h1` is the corrected one, and the seeds are new.
- **Rows:** the same 41, with the same scenarios, options, noise and numbers of developers: 36 tested, 5 reported (H1-12, HO7-1, H1-R1, H1-R2, H1-R3).
- **Seeds:** each block of 5,000 replications uses NumPy's generator seeded with [20351224, i, block], where i is the row's position in the v0.8 list, counted from 0.
- **Numbers of replications:** the same as in v0.8.1, 4,870,000 in all.
- **λ:** the same values. They come from noise-free populations and do not involve the solver.
- **Check against the full pipeline:** `04-analysis/tests/test_lock_h1.py`, which passes with the corrected calculation (668 replications).

## Pass rule

The same as in v0.8.1:
- **Tested rates:** false "supported" over all runs, and over identifiable runs: 72 rates in 36 rows.
- **A rate passes** if its count is at most the 99.9% quantile of Binomial(n, 0.025). Below n = 25,000 it is labelled "reduced power".
- **A rate with n = 0 is "not assessable"** and blocks the lock condition.
- **The lock condition for H1 is met** only if every tested rate passes.
- **Chance of a false failure:** at most 7.2% if every true rate were exactly 2.5%.

## What follows

- **Met:** the lock condition on the simulation is this grid for H1 together with the v0.8.2 grid for Q1.
- **Not met:** it is recorded as not met, and the condition is open for H1. There is no second run with other seeds, and the v0.8.1 pass does not replace it, because it was for the earlier calculation.
- **After a pass:** a later change to how H1 reaches its outcome needs a new grid file and new seeds, as defined in the v0.8.1 file.
- **If the run stops for a technical reason** before the results file is written, it is run again unchanged, from the freeze commit, and that is stated.

**What a pass does not show:** anything about data these models do not describe, about every possible true process, about selective attribution, or about the conditioning limit, which no design here is expected to reach. The limit is covered by the high-precision test only.

## Not changed after this commit

No row, seed, number of runs, λ or rule changes after this commit. Corrections are added below as dated errata.

**Note (2026-12-27): the hashes of `confirmatory.py` and `prepare.py` in the results file are those of the freeze commit `21e3650`.** Both files changed since (code audits, Q1's redesign, the report). [`check_outcome_path.py`](../04-analysis/tests/check_outcome_path.py) compares them: all 30 functions and constants of `confirmatory.py` that decide H1, and the calendar functions the grid uses, are identical. The fix that changes which records H1 sees was [tested separately](bridge_h1_periods_results.md).
