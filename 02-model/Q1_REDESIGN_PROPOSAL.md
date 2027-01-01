# Proposal: a redesigned Q1

**Status:** proposed by the author on 2026-12-24; **approved by the observer the same day:** the new design (point 1), the interval at 95% as the published rule chose, not 96% (point 2), and points 3 to 5. The text below is as it was put to the observer. The new grid has since been run once and is met ([results](lock_q1_v09_results.md)).

**Why.** Q1 failed held-out row CH-8. Its fit gives a benchmark version more weight when the version's figures are more spread out, but the target it is judged against does not ([result](LOCK_GRID_HELDOUT_v0.8.4.md)).

## 1. The new fit

**On each benchmark version, figures are divided by the industry's average speed on that version.** The rest of the fit stays: one acceleration g per developer, with an intercept and a scale for each version.

- For version v, b_v is the average slope of the figures over all developers with enough data, each weighted by the spread of its release dates. Version v then counts in the least squares with weight 1/b_v².
- Multiplying or shifting all figures of one version now changes nothing.
- With a single version, the fit is exactly the registered one.
- If b_v is not positive, Q1 is "not identifiable".

**What Q1 measures changes too.** The target is the same calculation on the true values. It differs from the registered target by 0.003–0.012 on average in most rows with version changes, and by 0.02–0.06 when the industry shares shocks or developers' growth differs a lot in shape, against a threshold of 0.105.

## 2. The evidence

The [rules for choosing](dev_v08/Q1_REDESIGN_RULES.md) were published before the comparison (`1e997cd`). Two new designs and the registered one ran on 53 rows: the 41 known Q1 rows and 12 harder ones by the author. All development seeds.

| | Registered | New fit, 95% | New fit, 96% |
|---|---|---|---|
| Rows above the limit in the screening | 6 of 53 | 0 | 0 |
| Worst miss in CH-8 | 9.1% | 1.2% | 1.0% |
| Highest confirmed rate, ordinary rows | 4.5% (S2) | 2.64% (Q1-28) | 2.11% (Q1-28) |

By the published rule the choice is **this fit with the 95% interval**. The other new design, which uses each developer's own spread, is also eligible and performs about the same.

## 3. The interval: 95% or 96%

**The published rule chooses 95%.** The author now thinks 96% is better. That goes beyond the rule and comes after seeing the results, so the observer decides it separately.

- **At 95% the design passed the rule narrowly.** In Q1-28 the count was 790, and 794 was allowed.
- **When benchmarks change, the 95% interval probably misses slightly more than it should:** about 2.6–2.7% on one side in a few rows, instead of 2.5%. A rate of exactly 2.5% would almost never exceed the grid's limit of about 2.78%; rates of 2.6–2.7% sometimes do.
- **Rough chance that at least one of the 53 known rows fails the next grid** ([calculation](dev_v08/dev_q1_redesign_risk.log)): about one in three at 95%, and more on a pessimistic reading of the four rows where Q1 rarely answers; about 2% or less at 96%. The critic's new rows are not in this estimate.
- **What a pass at 96% would show:** misses within the same 2.5% standard. It would not show that the interval really covers 96%.
- **The cost of 96%:** the interval is 5–6% wider with 10–20 developers (13% with three), and Q1 decides a little less often: 17.7% of runs instead of 19.8% in Q1-18, 3.8% instead of 4.8% in Q1-11. "Supported" and "contradicted" both become harder to reach.

## 4. The next grid

If approved, in this order, each step committed before the next:

1. The new fit in `confirmatory.py` and the pre-registration, with tests.
   - The frozen simulator has only the old fit, so it can check the new one only where there is a single benchmark version. For the rest, a second implementation is written independently and must agree.
   - The parts of the report that reuse Q1's fit are defined under the new one: the equal-scale analysis, the analysis by version, and "would qualify without the version rule".
   - If the level changes, Q1 gets its own constant. H1 shares the present one and must not change.
2. The plan of a new Q1 grid: new seeds, the same pass rule, and **every row required to pass**: the 41 known Q1 rows, the author's 12, and **six new rows written by GPT-6.2** after the design is fixed. The brief describes the new fit but gives no results, so the critic can aim at its weak points.
3. One run at full size. A failure is again recorded, with no second run, and the observer decides.

**H1 is not touched.** Its code does not change, so its two grids (v0.8.3 and the four held-out rows) keep counting.

## Limits

- The new fit was developed on the rows that exposed the problem. Only the new rows from the critic are an independent test.
- The average speed b_v is an estimate shared by all developers. An error in it is shared too, and the interval cannot see it. No row showed harm from this, including rows with three to five developers.
- The redesign does not make Q1 more likely to give an answer when benchmarks change often: in those four rows it still answers in about 1% of runs or fewer.

## For the observer to decide

1. The new fit, and the slightly different quantity it measures.
2. The interval: 95%, as the published rule chose, or 96%.
3. The next grid: 53 known rows and six new ones, all required; a failure stops the lock again.
4. H1's passed grids keep counting.
5. The author runs the GPT-6.2 chat for the six new rows, a recorded deviation as before.
