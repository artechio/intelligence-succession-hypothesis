# Test plan: H1 and Q1 with figures as uncertain as METR's combined horizons

**Status:** development. Plan and program are committed before the run. This is not a lock grid, and it changes nothing in the registered procedure.

> *Note of 2026-12-30, after the run and the critic's check (T4, T5); the plan is unchanged.* "Narrow single excesses" in rule 1 did not say how many are allowed. The skewed error is an assumption, with figures below the truth on average. See the additions in the [results](LARGE_ERROR_RESULTS.md).

**Why.** METR's horizons on combined suites count in H1 and Q1 (pre-registration §3.1). The critic points out that their intervals are very wide and unused, and that the lock grids do not cover such errors ([review](../../05-critique/review-v0.9-eci-gpt-6.2-2026-12-29.md), R7). The observer approved counting them on condition of a warning, a calculation without them, and this test ("Approve and fix", 2026-12-29).

**How large the error is.** One figure is known: GPT-6 Astra, 40 hours, 95% interval 13 to 2645. In ln C that is a standard error of about 0.57 downward and 2.14 upward. The grids tested 0.3 and 0.1. One model says little about the others, so sizes are varied. *(The session log first said "about 1.36"; that holds only if the interval were symmetric.)*

## What is run

The frozen grid programs `lock_q1_v09.py` and `lock_h1_v081.py`, unchanged. Only the error of the capability figures is made larger, by [`dev_large_error.py`](dev_large_error.py).

| Error | Meaning (standard errors in ln C) |
|---|---|
| none | as in the grids (control) |
| 0.6, 1.4, 2.1 | this size for every figure, symmetric |
| skew | every figure; the truth lies further above the figure than below it, as in METR's interval |
| newest 1.4, newest skew | only the figures on the last benchmark version |
| growing | symmetric, from the grid's size at the lock to 2.1 after five years: horizons outgrow the tasks |
| growing skew | the skewed error grows from nothing to METR's present size over five years. The figures then fall more and more below the truth, for all developers. This is a shared drift (known limit 14) |

- **Q1:** 3 and 10 developers; one version throughout, or versions replaced every 1–2 years; true speed-up about 0, 0.105 (the line) and 0.2. Also grid row S3 (3 developers, industry shocks, uneven versions) at the line.
- **H1:** grid rows H1-1, H1-2, H1-10 and H1-11, at the threshold.
- 4,000 runs a cell; the same simulated industries for every error. Seed 20901229.

**What is reported.** For every cell: how often each outcome comes, both wrong decisions, both misses of the interval, and wrong decisions as a share of all decisions. The limit for a rate is the grid's own (`pass_count`; 2.5% plus sampling error). There are several hundred rates, so a few just above the limit are expected by chance; single narrow excesses are named as such. At the line, about half of the few decisions are wrong by construction; the share is informative at 0 and 0.2.

**Checks before the run** (print pass or fail only): the first published block of five grid rows is repeated exactly through the changed program; the added errors have the stated size, place and direction.

## What the author will recommend

Written before any outcome was seen.

1. **All rates of the errors "0.6" to "newest skew" stay within the limit** (apart from narrow single excesses): the figures stay in H1 and Q1. A new known limit says that error rates were tested only this far, and states how often an answer still comes.
2. **A rate of these errors is clearly above the limit** (by more than one percentage point in any cell, or in three or more cells): the author recommends taking the combined figures out of H1 and Q1 and only reporting them, or a new grid with a changed procedure. The observer chooses.
3. **Only "growing" or "growing skew" fail:** as 1, and the new limit names this case with its size. The present design cannot detect it.
4. In every case: if decisions become rare, this is said first.

## What it cannot show

- Whether METR's errors have any of these shapes. Errors may also be shared between models of one developer.
- Anything about wrong sizes above those tested, or intervals METR has not published.
