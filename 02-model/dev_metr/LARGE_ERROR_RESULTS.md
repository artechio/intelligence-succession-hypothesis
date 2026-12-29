# H1 and Q1 with figures as uncertain as METR's combined horizons: results

**Status:** development, run once on 2026-12-29 with the [plan](LARGE_ERROR_PLAN.md) and program of commit `802008f`, pushed before the run. Not a lock grid. Full table: [`dev_large_error.log`](dev_large_error.log). Nothing in the registered procedure changed.

> **Additions of 2026-12-30, after the critic's [check](../../05-critique/review-v0.9-fixes-gpt-6.2-2026-12-29.md) (T3 to T6). Nothing was run again; the text below is unchanged.**
> - **H1's rate among runs with an estimate was missing,** although H1's lock grid tests it. Recounted from the stored numbers: at most 2.525% (33 of 1,307; limit 3.902%), none of 32 cells over. With these, 6 of **484** rates are over their limit, not 6 of 452 ([program](recount_rates.py), [output](recount_rates.log)).
> - **H1's interval misses were not measured.** The zeros stored for them are placeholders, not results.
> - **The skewed errors are an assumption.** They use one assumed, asymmetric error distribution, inspired by METR's interval, in which figures lie below the truth on average (by 1.25 in ln C, a factor of 3.5; in "growing, skewed" only after five years). The interval does not show that METR's estimates follow it.
> - **What the plan's rules show.** The simulated outcomes did not trigger the rejection rule written before the run. This does not establish satisfactory error control, or reliable decisions, under METR's real uncertainty. The plan's phrase "narrow single excesses" did not say how many are allowed; the author read it together with rule 2 (three or more).
> - **The shares of wrong answers hold for these scenarios only.** They pool two chosen values of true growth, about 0 and 0.2; another mix gives other shares. This test does not replace a lock grid, and does not extend the grids' error rates to such figures.

**In short.** With errors this large Q1 seldom answers: with three developers and changing versions, in 0.3 to 0.9% of runs. That is the main reason why wrong decisions stay rare when counted over all runs: at most 2.35% in one direction, 2.6% in both together. **When benchmark versions change and the errors are this large, about 34 to 44% of the answers Q1 does give are wrong.** If only the newest version has such errors, it is 8 to 20%; with the errors the grids assume, 5 to 19%. With one benchmark version throughout the problem is much smaller. H1's rate of false "supported" stays within its limit everywhere (at most 1.75%).

## By the rules fixed before the run

| Rule | Result |
|---|---|
| Errors "0.6" to "newest skew": a clear failure is a rate more than one point over the limit, or three or more cells over it | **Not reached, but close.** Two cells are over, both for the interval's misses, by 0.29 and 0.09 points: 10 developers, changing versions, error 1.4 (3.76%, limit 3.47%) and error 2.1 (3.66%, limit 3.57%) |
| "Growing" and "growing skew" | Four of 34 cells over, by at most 0.68 points, all with 10 developers |
| Control (errors as in the grids) | No rate over; five published grid blocks repeated exactly |

The plan's rule 1 allows "narrow single excesses"; rule 2 needs "more than one percentage point in any cell" or "three or more cells". Two narrow cells fall under rule 1, one short of rule 2. So rule 1 applies, with the addition of rule 3: **the author recommends that the figures stay in H1 and Q1, with a new known limit.** 6 of 452 rates are over the limit, and they are not spread at random: five of the six are in cells with changing versions, all six are the interval lying above its target. With 4,000 runs a cell the size of such small excesses is not well known.

**The rules did not use the share of wrong answers,** although the plan reports it. That share is the worst result here. It does not change what the rules say; it is the reason for the warning next to the primary results.

## Q1: of the answers given, how many are wrong?

True speed-up 0 and 0.2 together; the rows at the threshold are left out, because about half of all answers are wrong there by construction.

| Error of the figures | 3 developers, one version | 3 developers, changing versions | 10 developers, one version | 10 developers, changing versions |
|---|---|---|---|---|
| as in the grids | 0% wrong; answers in 24% of runs | 19%; 5% | 0%; 82% | 5%; 10% |
| 0.6 | 1%; 14% | 35%; 3% | 0%; 63% | 19%; 6% |
| 1.4 | 4%; 8% | 40%; 0.9% | 0.2%; 26% | 40%; 5% |
| 2.1 | 9%; 6% | 41% (9 of 22); 0.3% | 1%; 16% | 44%; 3% |
| skewed like METR's interval | 5%; 8% | 40%; 0.7% | 0.4%; 25% | 34%; 4% |
| large only on the newest version | — | 20%; 4% | — | 8%; 8% |
| growing | 5%; 9% | 32%; 2% | 0.1%; 28% | 29%; 5% |
| growing, skewed | 3%; 10% | 29%; 2% | 0%; 37% | 20%; 6% |

- With three developers, changing versions and errors of 1.4 or more on every figure, Q1 gives no estimate at all in 72 to 98.5% of runs.
- With the grids' own errors, changing versions and three developers, 19% of the answers are already wrong. That was known in kind (known limit 5).

## What this does not show

- How large the errors of METR's combined horizons are. One interval is known.
- What happens if errors are shared between the models of one developer, or if a benchmark version drifts for everybody more than here (known limit 14).
- That the figures are good enough. The rules only say when the author would advise against them, and they were the author's choice.
