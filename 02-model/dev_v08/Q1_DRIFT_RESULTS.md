# How much shared benchmark drift can Q1 take? Results

**Status:** development, run once on 2026-12-25 with the program and rules of [`Q1_DRIFT_PLAN.md`](Q1_DRIFT_PLAN.md) (`92eaa60`, pushed before the run). Not a lock grid. Full output: [with drift](dev_q1_drift.log), [without drift](dev_q1_drift_plain.log).

**In short.** An error that grows at a steady pace does little harm. **An error that speeds up does a lot, even when it is small.** If by the end of each version's use the benchmark overstates the industry's gain by a tenth, and most of that came late, Q1 wrongly says "supported" in up to 33% of runs. Q1's interval does not show it. The old Q1 has the same weakness.

f is the error's total growth as a share of the industry's true gain on a version. The rows have a true g close to the threshold of 0.105.

## Shift of Q1's estimate

The same f on every version. The ranges are over the rows.

| Error | f | One version, about 4.8 years (4 rows) | Versions of 1.3–2.3 years (8 rows) |
|---|---|---|---|
| Steady | +10% | −0.009 | −0.006 to −0.009 |
| Steady | +50% | −0.034 | −0.031 to −0.035 |
| Growing | +5% | +0.016 to +0.017 | +0.041 to +0.066 |
| **Growing** | **+10%** | **+0.030 to +0.031** | **+0.074 to +0.122** |
| Growing | −10% | −0.037 | −0.083 to −0.142 |
| Step | +10% | −0.017 to −0.018 | −0.013 to −0.028 |
| Step | −20% | +0.073 to +0.075 | +0.049 to +0.119 |

- This is what the plan predicted. Its rough formula, 2f/L, is somewhat too large (+0.04 and +0.13 at f = 10%).
- **It is not new in v0.9.** In the same table, the v0.8 fit's shifts differ from these by at most 0.02.
- With the error on the earliest version only, the shifts are mostly a quarter to a third as large in the rows with version changes (up to about half in CN-3).

## Error rates at f = 10%, growing

| | No error | +10% | −10% |
|---|---|---|---|
| False "supported", highest row | 1.0% | 33.0% (Q1-13) | 0.4% |
| False "contradicted", highest row | 1.0% | 0.1% | 34.3% (S7) |
| Interval misses its target on the harmful side | 0–2.6% | 4.5–88% | 3.1–86% |

The rows with precise figures and many developers are hit hardest, because their intervals are narrowest. Better data do not protect Q1 from this error; they make it more confident.

## Largest f at which no harm was detected

The largest tested f for which it and every smaller one keeps all four rates within the lock grid's limit (about 3.1% at 6,000 runs). Eleven rows; the twelfth, S3, has three developers and intervals so wide that little shows.

| Shape | + | − |
|---|---|---|
| Steady | 5–20% | 5–20% |
| Growing | below 1% to 5% | below 1% to 10% |
| Step | 2–10% | 2–5% |

"Not detected" is not "harmless": some rows start close to 2.5%.

## How often Q1 gives no answer

Errors of up to 10% change this little: the share of runs with an estimate falls by at most 5 percentage points (S3, from 89% to 84%), and by at most 17 at 20%. At −50% it can fall a lot, most for a step: from 89% to 0.4% in S3 and from 100% to 51% in S7.

## Can the analysis be changed to remove it?

**Not from the same figures.** *This is an argument, not a simulation result.* True progress plus a shared error gives exactly the figures that different true progress would give without an error. So any calculation that detects a shared speed-up also responds to such an error. What can help is a second benchmark with different errors. The study already reports one, the Epoch Capabilities Index, but without a decision (sensitivity analysis 7), and errors could be shared by both.

**How large the error is in practice is unknown.** This study has no estimate of it.

## Without drift

- **Uncertainty from the average speed b_v (finding 1).** Replacing the estimated speeds by the true ones changes Q1's estimate, but that part is small: at most 10% of the variance of its error (S4), and under 8% in every other row. In all 59 rows the actual spread of the error is at most 1.06 times the standard error the interval uses (CH-6). So with independent errors the interval's width is about right. This says nothing about shared errors.
- **Old and new target (finding 3),** for the same developers. In the 40 rows with version changes the mean difference is 0.003–0.056. **The two lie on different sides of 0.105 in 5–13% of runs with an estimate** (highest: S7). The rows are set close to the threshold on purpose, so this is a hard case.
- **Speeds near zero (finding 4).** In 75,368 runs of those rows that pass the count conditions, 29 lose Q1 because a speed is not positive. In 28 of the 29, every such version was used by fewer than three developers. Speeds under half their true value occur mostly in rows with today's noise and few developers or short versions. **Counted only:** whether Q1 errs more often in those runs was not tested. Runs like them are part of the lock grid's rates, which pass.

## What this does not show

- Errors that are constant in time on a version, or that multiply all its figures, were not tried. Q1 removes them by design: they change neither its estimate nor who qualifies.
- Only three shapes were tried, and the error was the same for every developer. An error that differs between developers widens the interval and is less hidden.
- The rows are near the threshold. Far from it, the shifts above are the better guide.
