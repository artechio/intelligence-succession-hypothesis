# Lock grid v0.8.2, Q1 only

**Status:** fixed before any run with its seed. It is committed before the separate commit that freezes the code. The run is done once, from that freeze commit.

**Why there is a new grid.** Q1's registered procedure has not changed since the v0.8 grid ([`LOCK_GRID_v0.8.md`](LOCK_GRID_v0.8.md)), and its 37 rows passed there. But that grid used the frozen simulator's own copy of the Q1 calculation, with continuous release times instead of calendar dates, and the check with calendar dates had only 5,000 runs a row. The sixth GPT-6.2 re-review of v0.8 (finding 1) asked for either a validation of the current Q1 procedure or a formal acceptance of the difference. The author recommended a new simulation; the observer agreed ("Go ahead", 2026-12-24).

**Scope.** Q1 only. H1 has its own grid ([`LOCK_GRID_H1_v0.8.1.md`](LOCK_GRID_H1_v0.8.1.md)).

## What the author already knew

This is a check on new random draws, not a blind test. **A pass is likely, but a failure is possible.**
- In the v0.8 grid all 148 Q1 rates pass. Several are close to 2.5%, the highest full-size one 2.55% (Q1-28). The limit is about 2.8% at 30,000 runs. In the calendar-date check, no rate is above its limit.
- **Four rows were tested at reduced power in v0.8** (Q1-15, Q1-24, HO7-4, HO7-6): Q1 passes its gate there in 0.1–0.9% of runs, so only 494 to 3,701 runs gave an interval. HO7-4's highest rate was 2.63%. These four now get a full-size test for the first time under the v0.8 version rule. Under the v0.7 rule, Q1-15 and HO7-4 failed. They are where a failure is most likely.
- Development runs of this program: its test (other seeds), timing runs of 200 to 8,000 replications a row whose error counts were not printed, and a smoke run of 60 replications a row to check that it runs.

**There are no new held-out rows.** All 37 rows have been seen. The grid tests the current procedure on known scenarios; it does not show that Q1 works in scenarios nobody has tried (sixth re-review, finding 8).

## Choices put to the observer before this commit

1. Q1 only, the name v0.8.2, and the lock condition on the simulation: the v0.8.1 grid for H1 together with this grid for Q1. The v0.8 grid then no longer counts towards it.
2. Numbers of runs fixed in advance, large enough for a full-size test in every row.
3. If it fails, it is recorded as failed: no second run, and the v0.8 results do not stand in for it.
4. No new held-out rows.
5. The rule for changes after a pass (below).

**The observer approved all five on 2026-12-24, before this commit and before the run** ("Approve all five"). The alternatives offered were new held-out rows from the critic first, and testing the four hard rows at reduced power again.

## Procedure tested

`02-model/lock_q1_v082.py`:
- **Data:** true growth and measurement are drawn by the generator of the frozen v0.8 simulator, unchanged.
- **Records:** release dates are calendar days (lock date 2027-03-01, as in the v0.8.1 grid).
- **Analysis:** the registered code itself, `run_q1` in `04-analysis/confirmatory.py`: version rule, fit, gate, interval and decision.
- **Shortcuts, for speed:** the exclusion report, which is descriptive, is switched off. Runs in which fewer than three developers can meet the model-count, version and degrees-of-freedom rules are counted as "not identifiable" without fitting, which is what `run_q1` returns for them.
- **Target:** the registered estimand, the realised g: the Q1 fit to the true ln C at the release dates used, averaged over the qualifying developers.
- **Check:** [`04-analysis/tests/test_lock_q1.py`](../04-analysis/tests/test_lock_q1.py) compares it with the frozen simulator's Q1 given the same calendar dates (1,175 replications, at least 15 in every row that pass the gate; same outcome, estimate, bounds and realised g), and with the full pipeline (raw records, `prepare.py`, `confirmatory.py`; 222 replications).

The list in pre-registration §6.6 of what a later lock grid must do:

| Requirement | Here |
|---|---|
| A rate with n = 0 is "not assessable" and blocks the lock, in code, with a test | Yes (`judge`, `lock_condition`, shared with the H1 grid) |
| Validity check 5; a missing S figure counted as missing | Not applicable: Q1 uses no S |
| Calendar release dates | Yes |
| H1's solver and conditioning limit | Not applicable |
| λ from many populations, with the uncertainty | Yes (below) |

## Rows

The 37 Q1 rows of the v0.8 grid, with the same scenarios, options, noise and numbers of developers. **All 37 are tested.** Options are listed in [`LOCK_GRID_v0.8.md`](LOCK_GRID_v0.8.md).

**Seeds.** Each block of 5,000 replications has its own random stream, from NumPy's generator seeded with [20321224, i, block], where i is the row's position in the v0.8 list, counted from 0.

**Numbers of replications, fixed in advance.** There is no stopping rule. Each row has 30,000, except:

| Row | Replications |
|---|---|
| Q1-15 | 24,000,000 |
| HO7-4 | 3,600,000 |
| HO7-6 | 3,200,000 |
| Q1-24 | 3,600,000 |
| Q1-25 | 35,000 |

Total: 35,395,000. They are set from the v0.8 gate-passing rates so that at least about 28,000 runs should pass the gate. If a row still ends below 25,000, its conditional rates are tested at reduced power, as in the v0.8 grid.

## Calibration

λ is set so that the population g is 0.105 on average over 60 noise-free populations of 20,000 developers (seeds 101–160), and checked on 60 others (seeds 161–220; [log](lock_q1_v082_calibration.log)). It is not adjusted in the light of the check. The v0.8 grid used one population.

This matters less than for H1. **Q1's errors are judged against the realised g of each run**, not against the population value, so an error in λ does not make a result wrongly count as true or false. It only moves how often the realised g lies near 0.105.

| True model | Rows | λ | Mean g, check populations | Standard error |
|---|---|---|---|---|
| main | Q1-1, Q1-2, Q1-3, Q1-4, Q1-9, Q1-10, Q1-11, Q1-12, Q1-13, Q1-14, Q1-15, Q1-16, Q1-19, Q1-21, Q1-24, Q1-25, Q1-26, Q1-27, Q1-28, Q1-29, Q1-30, Q1-31 | 0.6701 | 0.1050 | 0.0001 |
| variant=industry shocks | Q1-5, Q1-6, Q1-7, Q1-17, Q1-18, Q1-22, Q1-23 | 0.7044 | 0.1052 | 0.0002 |
| idio=0.15 | Q1-8, Q1-20 | 0.6811 | 0.1050 | 0.0001 |
| variant=smooth | HO7-4 | 0.4417 | 0.1051 | 0.0000 |
| idio=0.25, rho_zk=0.6, variant=heterogeneous | HO7-5 | 0.7741 | 0.1051 | 0.0001 |
| idio=0.2, rho_zk_year=0.7, variant=industry shocks | HO7-6 | 0.7363 | 0.1049 | 0.0002 |
| idio=0.25 | HO-4 | 0.7007 | 0.1051 | 0.0001 |
| idio=0.1 | HO-5 | 0.6750 | 0.1050 | 0.0001 |
| idio=0.1, variant=industry shocks | HO-6 | 0.7096 | 0.1052 | 0.0002 |

## Pass rule

- **Tested rates**, four a row, 148 in all:
  - false "supported" over all runs (realised g at most 0.105);
  - false "contradicted" over all runs (realised g at least 0.105);
  - lower bound above the realised g, over runs that pass the gate;
  - upper bound below the realised g, over runs that pass the gate.
- **A rate passes** if its count is at most the 99.9% quantile of Binomial(n, 0.025).
- **A rate with n = 0 is "not assessable"** and blocks the lock condition.
- **The lock condition for Q1 is met** only if every tested rate passes.
- **Chance of a false failure:** if every true rate were exactly 2.5%, at least one of 148 would fail with probability of at most 14.8% (148 × 0.1%).

Not repeated here: the misses against the v0.6 path target and the whole-period g, which v0.8 reported without testing.

## What follows

- **Met:** the lock condition on the simulation is the v0.8.1 grid for H1 together with this grid for Q1.
- **Not met:** it is recorded as not met, and the condition is open for Q1. There is no second run with other seeds, and the v0.8 pass does not replace it. The observer decides what to do. Any change to the procedure needs a new grid file and new seeds.
- **After a pass:** a later change to the Q1 procedure needs a new grid file and new seeds. The Q1 procedure is what `run_q1` uses to reach its outcome in `confirmatory.py` (which models it uses, the version rule, fit, gate, interval, decision and their constants), and the rules of `prepare.py` that decide which records it sees. Changes to report text, descriptive figures, sensitivity analyses or error messages do not count.
- **If the run stops for a technical reason** before the results file is written, it is run again unchanged, from the freeze commit, and that is stated.

**What a pass does not show:** anything about data these models do not describe, a guarantee over every possible true process, or that Q1 will often reach a decision.

## Reproducing one row

`python 02-model/lock_q1_v082.py --row Q1-1` reruns one row and compares every block with the committed counts. The H1 grid's blocks can be rerun with `chunk` in `lock_h1_v081.py`.

## Not changed after this commit

No row, seed, number of runs, λ or rule changes after this commit. Corrections are added below as dated errata.
