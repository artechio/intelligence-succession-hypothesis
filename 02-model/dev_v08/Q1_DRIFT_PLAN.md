# How much shared benchmark drift can Q1 take? Plan

**Status:** development, written before any rate below was computed. It is not a lock grid, has no pass or fail, and changes nothing in the registered analysis. Asked for by findings 1–4 and 13 of the [review of v0.9](../../05-critique/methodology-v0.9-gpt-6.2-2026-12-25-rereview.md).

**Already seen by the author:** the critic's examples, repeated with the committed code; the same examples with small differences between developers, with one version only, and with the v0.8 fit; and all counts of the v0.9 grid. All of these examples use the steady shape below, at half or more of the true speed.

## The question

A benchmark error that grows with time and is the same for every developer looks like progress. Examples are tasks that leak into training data, or test software that improves. Q1's interval is built from the differences between developers, so it cannot see such an error. The simulator has no such error, so no grid tested it.

## The error

For each benchmark version, u runs from 0 at the first release used on it (any developer) to 1 at the last. The error added to every figure is

f × (true average speed on the version) × (length of the version) × h(u).

So **f is the error's total growth as a share of the industry's true gain on that version.** f = +10% means that by the end the benchmark overstates the gain by a tenth. Three shapes, all from 0 to 1:

| Shape | h(u) | Example |
|---|---|---|
| Steady | u | Slow, constant leakage |
| Growing | u² | Leakage that speeds up |
| Step | 0 before the middle, 1 after | Test software replaced once |

- **Sizes:** f = ±1%, ±2%, ±5%, ±10%, ±20%, ±30%, ±50%.
- **Pattern:** the same f on every version; the same size with a random sign for each version ("mixed"); or +f on the earliest version only ("first"), as in the critic's example.

## What theory predicts

If true speed is b·e^{gτ}, a steady error adds a constant speed fb. The measured acceleration falls to about g/(1 + f): at g = 0.105 and f = 10%, a shift of about −0.01. A growing error adds a speed that itself rises from 0 to 2fb within the version, so it shifts g by about 2f/L for a version of L years: about +0.04 at f = 10% and L = 5, and about +0.13 at L = 1.5. **The growing shape should be far more harmful, and more so with short versions.** No analysis of the same figures can tell it from real acceleration.

## Rows

Twelve rows of the v0.9 grid, with their λ: Q1-1, Q1-3, Q1-4, Q1-7 (one version); Q1-12, Q1-13, CN-3, S1, S2, S3, S7, CH-8 (version changes). They cover both noise levels, 3 and 20 developers, and industry shocks. 6,000 replications each; every size and shape is applied to the same draws. Seeds `[20861225, row, block]`.

## What is reported

1. The mean shift of Q1's estimate against its target, and the root mean square of the difference (random signs cancel in the mean), for the registered fit of v0.9 and, on the same draws, for the old v0.8 fit against its own target.
2. The four rates of the lock grid, and Q1's share "not identifiable".
3. **Tolerance:** for each row, shape and sign, the largest f for which this size and every smaller one has all four rates within the lock grid's limit for 6,000 runs. The limit is used as a yardstick only: with 6,000 runs it is about 3.1%, so "within" means that no harm was detected, not that there is none.

## Without drift, on all 59 rows

2,000 replications a row; 200,000 in the four rows that rarely pass the gate (Q1-15, Q1-24, HO7-4, HO7-6) and 20,000 in CN-5. Seeds `[20871225, row, block]`. Reported:

- **Old and new target** (finding 3), over the same developers, those that qualify under v0.9: the mean absolute difference, and how often the two lie on different sides of 0.105.
- **Uncertainty from b_v** (finding 1): the spread of the change in Q1's estimate when the estimated speeds are replaced by the true ones, next to the actual spread of the estimate's error and the interval's own standard error.
- **Speeds near zero** (finding 4): how often a speed is not positive, how often the version concerned is used by fewer than three developers, and the smallest ratio of an estimated speed to the true one.

## What follows from it

Nothing automatically. The numbers go into the list of known limits and to the observer, who decides whether the limit is accepted or the design changes.
