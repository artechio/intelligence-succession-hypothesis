# Proposal: a redesigned Q1

**Status:** proposed by the author on 2026-12-24; **not yet approved by the observer.** The registered analysis is unchanged. The lock stays stopped.

**Why.** Q1 failed held-out row CH-8. Its fit gives a benchmark version more weight when the version's figures are more spread out, but the target it is judged against does not ([result](LOCK_GRID_HELDOUT_v0.8.4.md)).

## 1. The new fit

**On each benchmark version, figures are divided by the industry's average speed on that version.** The rest of the fit stays: one acceleration g per developer, with an intercept and a scale for each version.

- For version v, b_v is the average slope of the figures over all developers with enough data, each weighted by the spread of its release dates. Version v then counts in the least squares with weight 1/b_v².
- Multiplying or shifting all figures of one version now changes nothing.
- With a single version, the fit is exactly the registered one.
- If b_v is not positive, Q1 is "not identifiable".

**What Q1 measures changes too.** The target is the same calculation on the true values. It differs from the registered target by 0.003–0.012 on average with ordinary version changes, and by 0.02–0.06 when shocks are shared by the industry, against a threshold of 0.105.

## 2. The evidence

The [rules for choosing](dev_v08/Q1_REDESIGN_RULES.md) were published before the comparison (`1e997cd`). Two new designs and the registered one ran on 53 rows: the 41 known Q1 rows and 12 harder ones by the author. All development seeds.

| | Registered | New fit, 95% | New fit, 96% |
|---|---|---|---|
| Rows above the limit in the screening | 6 of 53 | 0 | 0 |
| Worst miss in CH-8 | 9.1% | 1.2% | below 1.2% |
| Highest confirmed rate, ordinary rows | 4.5% (S2) | 2.64% (Q1-28) | 2.11% (Q1-28) |

By the published rule the choice is **this fit with the 95% interval**. The other new design, which uses each developer's own spread, is also eligible and performs about the same.

## 3. The interval: 96% instead of 95%

**Here the author recommends going beyond the published rule.** The rule asked whether a design is within the limits, not how likely it is to stay there in a new grid.

- **At 95% the true miss rate is close to 2.5% on each side by construction,** and the limit is about 2.78%. A design that works as intended can still fail by chance. A rough estimate, for the 41 known rows only: about a one-in-three chance that at least one fails, and more on a pessimistic reading of the four rows where Q1 rarely answers ([calculation](dev_v08/dev_q1_redesign_risk.log)).
- **At 96% the estimated chance of such a failure is about 2% or less.** The highest rate seen is 2.25%.
- **The cost:** the interval is 5–6% wider with 10–20 developers (13% with three), and Q1 decides a little less often. Examples: 17.7% of runs instead of 19.8% in Q1-18; 3.8% instead of 4.8% in Q1-11.
- **It is the stricter choice.** It makes "supported" and "contradicted" harder to reach. It was chosen after seeing the development results, which is why it is put to the observer separately.

## 4. The next grid

If approved, in this order, each step committed before the next:

1. The new fit in `confirmatory.py` and the pre-registration, with tests and the parity check.
2. The plan of a new Q1 grid: new seeds, the same pass rule, and **every row required to pass**: the 41 known Q1 rows, the author's 12, and **six new rows written by GPT-6.2** from a results-free brief, after the design is fixed.
3. One run at full size. A failure is again recorded, with no second run, and the observer decides.

**H1 is not touched.** Its code does not change, so its two grids (v0.8.3 and the four held-out rows) keep counting.

## Limits

- The new fit was developed on the rows that exposed the problem. Only the new rows from the critic are an independent test.
- The average speed b_v is an estimate shared by all developers. An error in it is shared too, and the interval cannot see it. No row showed harm from this, including rows with three to five developers.
- The redesign does not make Q1 more likely to give an answer when benchmarks change often: in those four rows it still answers in about 1% of runs or fewer.

## For the observer to decide

1. The new fit, and the slightly different quantity it measures.
2. The 96% interval (the alternative is 95%).
3. The next grid: 53 known rows and six new ones, all required; a failure stops the lock again.
4. H1's passed grids keep counting.
5. The author runs the GPT-6.2 chat for the six new rows, a recorded deviation as before.
