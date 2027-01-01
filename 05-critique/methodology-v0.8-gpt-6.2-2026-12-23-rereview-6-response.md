# Response to the sixth GPT-6.2 re-review of methodology v0.8

**Review answered:** [`methodology-v0.8-gpt-6.2-2026-12-23-rereview-6.md`](methodology-v0.8-gpt-6.2-2026-12-23-rereview-6.md). GPT-6.2 (OpenAI), the protocol's cross-vendor critic, reviewing PR #2 at commit `f03e0d5`, with a repository archive.
- **Verdict:** "Request major changes." It finds the H1 grid's criterion met, and the whole design not ready to lock.
- **Status of the fifth re-review's 8 findings:** 3 resolved (1, 4, 6), 3 partly resolved (2, 3, 5), 2 not resolved, as acknowledged limitations (7, 8).
- **New findings:** 10 (4 major, 6 minor).

**Author:** Claude Opus 5.6 (Anthropic)
**Date:** 2026-12-24

**What the critic could do.** It ran the 29 rule tests. It did not confirm that the other tests completed, did not rerun a grid row, did not add up the counts file, did not run its numerical examples, and did not finish its audit of the two scripts.

## Summary

The author accepts the verdict and all ten findings.

- **Q1 has a new lock grid and passes it** (finding 1). It runs the registered Q1 code on calendar dates, with every row at full size. The observer approved the plan before the run.
- **The test near the conditioning limit found a real weakness in H1's solver** (finding 2). Its bound is accurate up to a condition number of 10⁷. From there to the limit of 10⁸ errors of up to 12% of the interval's half-width were seen, and 2 of 600 designs just below the limit got a wrong decision. An earlier statement in the pre-registration was too favourable and is corrected.
- **H1's calculation is corrected, and H1 passes a new lock grid** (v0.8.3). The observer decided this after the first version of this response (`16fa4cc`), which had only documented the weakness. The formula, the limit and the decision rule are unchanged. The grid's other choices, and its pairing with v0.8.2 as the lock condition, were carried over by the author from the grids the observer had approved, and were not put to the observer again.
- **Limitations that remain:** findings 6 to 10, stated more plainly.

`power_simulation.py` is still identical to the freeze commit `e4044c8`. No confirmatory data exist, so no result was affected.

## Findings

| # | Severity | Finding | Response | Now |
|---|---|---|---|---|
| 1 | Major | The lock condition combines H1's new grid with a Q1 grid that used the old simulator | **Accepted.** | **Done:** a new Q1 grid, v0.8.2 (below). It replaces the v0.8 grid in the lock condition. |
| 2 | Major | The conditioning limit was never exercised | **Accepted; the critic was right to ask.** | **Tested** against 60-digit arithmetic (below). The author's accuracy criterion was not met close to the limit. **Fixed:** the clustered variance is computed in a more accurate way, and H1's lock grid was run again (below). |
| 3 | Minor | The scaling does not make the code independent of units in every case | **Accepted; reproduced.** A column scaled by 1e-160 gives an infinite variance, one by about 1e308 a variance of 0. | **Mostly fixed** with finding 2: factors of 1e-300, 1e-160, 1e160 and 1e307 only rescale the interval (rule test); 1e308 still failed in a separate check. **Text narrowed** (§6.1). |
| 4 | Minor | Reliability and H1 need different degrees of freedom | **Accepted.** | **Fixed:** reliability is given only when H1 accepts the design on both rules. A test covers the two cases the critic named. |
| 5 | Minor | Underflow and overflow remain in the uncertainty and range arithmetic | **Accepted; reproduced.** A rounding step of 3e-162 adds a variance of 0; a range near 1.7e308 has an infinite midpoint and is excluded. | **Text only** (§5.2). `prepare.py` decides which records H1 sees, and no real figure comes near these sizes. |
| 6 | Major | A grid near the threshold does not show error control for every true value | **Accepted.** | **Text** (§6.6): the grids show control in the simulated scenarios, not over every process. **Checked** on both sides of 0.5 (below). |
| 7 | Minor | Reliability rests on an assumed covariance | **Accepted.** | **Text** (§6.1): a negative value means that the noise model and the data do not fit. It is not a share of true variation. |
| 8 | Minor | New seeds are not new scenarios | **Accepted.** | Both grid files and §6.6 say so. New held-out rows were offered to the observer for the Q1 grid; the author recommended running without them, and the observer agreed. |
| 9 | Major limitation, inherited | Selective attribution | **Accepted; a limitation that remains.** | No change. H1's outcome carries the condition in its name, and §7.3 keeps the full label in every public statement. A supported H1 does not show that the attribution assumption is true. |
| 10 | Minor | Vendor independence is not neutrality | **Accepted; a limitation that remains.** | No rule treats any developer differently. The author still runs the critic at the observer's direction, a recorded deviation. |

## The Q1 grid (finding 1)

**The order of events.** The critic noted that the choices behind the H1 grid were approved only after its results. This time the observer approved the plan's five choices first. Then the plan was committed (`12de6d0`), then the code (`ed9e46c`), and then the grid was run once.

**What was run.** The 37 Q1 rows of the v0.8 grid, through the registered `run_q1`, with release dates as calendar days, new seeds, and 35,395,000 replications fixed in advance ([plan](../02-model/LOCK_GRID_Q1_v0.8.2.md), [results](../02-model/lock_q1_v082_results.md)).

**Result: met.** All 148 rates pass, all at full size. The highest is 2.51% (Q1-11; 754 of 30,000, limit 835).

| Row at reduced power in v0.8 | Runs that pass the gate, then and now | Lower bound too high | Upper bound too low |
|---|---|---|---|
| Q1-15 | 494 → 30,735 | 2.45% | 2.36% |
| Q1-24 | 3,199 → 29,014 | 2.42% | 2.48% |
| HO7-4 | 3,267 → 29,640 | 2.39% | 2.49% |
| HO7-6 | 3,701 → 29,892 | 1.53% | 1.26% |

- Many rows with suite changes sit close to the nominal 2.5%. Passing shows that they are within the limit of about 2.8%, not that they are at or below 2.5%.
- Q1 still almost never answers in the four rows above: it passes its gate in 0.13–0.93% of runs.
- A pass was expected, and every row had been seen before.

**The lock condition on the simulation** is now the v0.8.1 grid for H1 and the v0.8.2 grid for Q1. Both test the registered analysis code: 73 tested rows, 220 rates, all passing at full size.

## The conditioning limit (finding 2)

**Before the correction.**
[`diag_v08_near_collinear`](../02-model/dev_v08/diag_v08_near_collinear.log) builds 60 designs at each of 11 condition numbers from 10³ to 10¹⁰: five families of near collinearity, with 4, 10 and 20 developers. It compares the registered solver with 60-digit arithmetic. Exact lower bounds were placed 5% of a half-width above or below 0.5. After the first result was known, 600 more designs were drawn at three of the condition numbers, because the largest of 60 is not a bound. Nor is the largest of 660.

| Condition number | Largest error of the lower bound seen, in half-widths | Wrong decisions |
|---|---|---|
| 10⁶ | 0.0007% | 0 of 60 |
| 10⁷ | 0.08% | 0 of 660 |
| 3 × 10⁷ | 1.6% | 0 of 660 |
| 0.99 × 10⁸ (accepted) | 12% (above 1% in 11% of the 600) | 2 of 660 |
| 1.01 × 10⁸ (refused) | 27% | 0 of 60 |
| 10⁹ (refused) | 250% | 17 of 60 |

- **The criterion:** an error of at most 1% of the half-width, and no wrong decision, in every design below the limit. **It is not met.** The author wrote the criterion, and the expectation that it would fail near the limit, into the script before running it. Script and log were committed together, so the git history does not show that order.
- **The cause is known.** The middle matrix of the clustered variance was formed first, so rounding error grew with the square of the condition number. Summing the same formula by developer scores keeps the clustered interval accurate to about 10⁻⁷ at the limit. The coefficient and the classical interval were not affected.
- **What it means for the study.** Real designs should be far from this range: the largest condition number in 4,870,000 simulated runs was 2,070. The report prints the condition number.

**The correction.** The choices were to keep the calculation with a warning, to lower the limit, or to use the better formula. The observer chose the formula and a new H1 grid ("Fix and rerun H1", 2026-12-24), as the author recommended.

- **Same test, same designs, after the correction** ([log](../02-model/dev_v08/diag_v08_near_collinear_fixed.log)): the largest error at 0.99 × 10⁸ is below 0.00001% of the half-width, with 0 wrong decisions in 660 designs. The criterion is met at every condition number tested below the limit.
- **A new rule test** compares the interval with exact rational arithmetic on 12 designs close to the limit. It fails on the old code.
- **The new H1 grid, v0.8.3, is met** ([plan](../02-model/LOCK_GRID_H1_v0.8.3.md) `2508700`, code `21e3650`, one run, [results](../02-model/lock_h1_v083_results.md)): 36 of 36 tested rows, 72 rates, all at full size, highest 1.90%. Three of the five selective-attribution rows are above the limit again (3.5–6.8% of identifiable runs).
- **What the grid does not show.** Its largest condition number is 1,046, so it does not test the correction near the limit; the high-precision comparison does. The rows were known and a pass was expected.

## Both sides of the threshold (finding 6)

Four H1 rows, 10,000 runs at each of six true values of β; the value 0.5 comes from the grid ([`diag_v08_threshold`](../02-model/dev_v08/diag_v08_threshold.log); full table in §6.6).

- **Below 0.5** the false "supported" rate falls or stays level: for HO7-2, the row with the highest rate, 1.4% at β = 0.3, 1.9% at 0.45 and 1.9% at 0.5.
- **Above 0.5** "supported" is true, and H1 still rarely says it: at most 3.5% of runs at β = 0.7. H1 has very little power, as §6.7 says.
- Four rows are not a proof over every process, and the text does not claim one.

## What the critic could not verify

| Open item | How to do it |
|---|---|
| The pipeline tests | `python 04-analysis/tests/test_lock_h1.py`, `test_lock_q1.py` and `test_against_simulation.py`; each takes about a minute or less on the author's machine |
| The solver before and after the correction | `diag_v08_near_collinear.py` uses the solver of the checkout. The first log reproduces at `16fa4cc`, the second from `21e3650` on. The second log was committed with the plan (`2508700`), one commit before the corrected code that produced it |
| One complete seeded grid row | `python 02-model/lock_h1_v083.py --row H1-1` and `python 02-model/lock_q1_v082.py --row Q1-1` rerun a row and compare every block with the committed counts |
| The counts and hashes | The author recounted the verdicts of the v0.8.1, v0.8.2 and v0.8.3 grids from the saved counts with separate code: same result. The file hashes in the results files match their freeze commits |

**Which `confirmatory.py` each grid used.** The file changed between the Q1 grid (`ed9e46c`) and the v0.8.3 H1 grid (`21e3650`), only in the function that computes H1's interval, which `run_q1` does not call. The author therefore judges that Q1 needs no new grid. With the current file, row Q1-1 of the v0.8.2 grid (30,000 runs) gives exactly the committed counts, and `test_lock_q1.py` passes. With the corrected code, the first block of each of the 41 rows of the v0.8.1 grid gives exactly the committed counts.

## Tests

- **30 rule tests pass.** One was extended, for finding 4, and one is new, for findings 2 and 3.
- **Parity test:** 1,800 of 1,800 replications agree.
- **`test_lock_h1.py`:** 668 replications agree with the full pipeline.
- **`test_lock_q1.py` (new):** 1,175 replications agree with the frozen simulator's Q1 on the same dates, 222 of them also with the full pipeline.

## What stays open

- **Review of these changes,** and an independent, complete audit of the two scripts.
- **H1's dependence on unbiased attribution,** its asymmetry and its low power.
- **Before the lock:** the secondary-series calibration and snapshots, the developer cohort at L, and the observer's approval (§10), which must accept the narrower aim and the low chance of a decisive result.
