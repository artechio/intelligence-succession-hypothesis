# Tests of a draft design with Epoch's index: results

**Status:** development, run once on 2026-12-27 with the program and rules of [`ECI_TEST_PLAN.md`](ECI_TEST_PLAN.md) (`1942abe`, pushed before the run). Not a lock grid. Full output: [`dev_eci_q1.log`](dev_eci_q1.log). The registered design is unchanged.

> **Corrections, 2026-12-29,** after the critic's [review](../../05-critique/review-v0.9-eci-gpt-6.2-2026-12-29.md) (W1 to W7). The text below stays as it was put to the observer. Read it with these changes; no number changes.
> - *"Q1's calculation works":* it kept its error rates below the limits in all 58 tested scenarios, all with errors that are independent between models. That is not shown for the real index.
> - *"Bend-proof", "right", "safe":* the answer was the same at both tested ends of one kind of bend. In the tested scenarios such answers were rarely wrong, counted over all runs, but they were also rare. As a share of the answers given (worked out afterwards from the stored counts, [program](share_wrong.py), [output](share_wrong.log)): 14 of 72,298 were wrong in the 29 cells with at least 50 such answers, at most 0.7% in one cell. 111 of 140 cells have fewer than 50, so nothing can be said there. Rows at the threshold are left out.
> - *"More data make it worse":* only with a bend that is not corrected. There, more published models raised the share of wrong answers about capability.
> - *"Marks 2 and 4 needed no simulation":* the direction could be foreseen; how often it happens could not. The runs measure that.
> - *"0.0%"* is rounded: about 0.04%, the average of 0.15% at g = 0 and 0% at three other values.
> - *"14 times":* a rough figure that assumes independent errors and the usual gain in precision from more models.
> - The tests show that this draft does not work. They do not show that no design with the index could.

**In short.** Q1's calculation works on the index's own scale. But with the bend as uncertain as it is today, **a plain answer says nothing reliable about capability itself, and the bend-proof answer almost never comes.** The draft does not solve the problem it was written for.

| | Mark | Result | |
|---|---|---|---|
| 1 | The procedure works on the ECI's scale | No rate over the limit in 58 rows; the highest is 1.8% | met, for errors independent between models (see part S) |
| 2 | Plain answers are also right about true capability | Wrong in up to 100% of runs | **missed** |
| 3 | Bend-proof answers are right about true capability | Wrong in at most 0.14% of runs | met, mostly because it hardly ever decides |
| 4 | Bend-proof answers come often enough (main case, straight scale; mark 25%) | **0.0%** | **missed** |

**Marks 2 and 4 needed no simulation** (*seen after the run, pointed out by Fable*). The bend's range is 0.38 wide in g, and no tested g is further than 0.145 from the threshold. So a plain answer can be reversed, and a bend-proof one can hardly occur, whatever the data. The runs confirm this; they did not discover it. What they add is mark 1, how often a plain answer comes and is right on a straight scale, part S and H1.

## Plain answers, main case ("cautious")

True capability without shared shocks. % of runs; "wrong" is against true capability.

| True speed-up g | Scale | "Supported" | "Contradicted" | Right answer |
|---|---|---|---|---|
| 0 (none) | straight | 0.0 | 69.9 | contradicted |
| 0 | bend 0.09 (the fitted value) | 0.7 | 4.8 | contradicted |
| 0 | **bend 0.28 (upper end)** | **91.6** | 0.0 | contradicted |
| 0.05 | straight | 0.0 | 33.1 | contradicted |
| 0.05 | bend 0.09 | 27.7 | 0.0 | contradicted |
| 0.2 | straight | 42.9 | 0.0 | supported |
| 0.2 | **bend −0.10 (lower end)** | 0.0 | **30.6** | supported |

- If the scale were known to be straight, the plain answer would be right in 52.3% of runs, averaged over g = 0, 0.05, 0.2 and 0.25. That is far more than any design with changing benchmarks reached.
- More data make it worse, not better: with the numbers "as counted" and the upper bend, Q1 says "supported" in 100% of runs without any speed-up.
- The two errors go different ways. When the scale bends upwards or is straight, "contradicted" is almost never wrong (at most 0.3% of runs). When it bends downwards or is straight, the same holds for "supported". The data cannot say which way it bends.
- At g = 0.105 the realised value falls on either side of the threshold, so about half of all decisions are wrong there by construction once the scale is bent. The figures above avoid that row.

## Bend-proof answers

- Straight scale, main case: 0.15% of runs decide at g = 0, none at the other values. With shared shocks at most 4.7%.
- It says "contradicted" often only where the scale really bends down: 62% at g = 0 and bend −0.10. It says "supported" in at most 3.3% of runs in any row.
- *A rough reading of the plain columns, not planned and not a separate test:* removing a bend that is not there acts like adding the opposite one. If the bend were known to within ±0.05, "contradicted" could survive in roughly a third (main case) to most runs at g = 0, but "supported" in only a few percent at g = 0.2. That is about a quarter of today's range (−0.10 to 0.28). If precision grows with the square root of the number of models, it would take roughly 14 times the 20 models measured on both scales, and METR's page is no longer updated.

## Part A in detail

- The interval is conservative on the ECI's scale: it misses its target on one side in at most 1.0% of runs over five years, also with only four developers or twice as noisy recent figures.
- If the index ends after four or three years, the misses rise to at most 1.0% and 1.8%, still within the limit.
- With the bend at −0.10 no simulated feedback reaches the threshold on the ECI's scale at all, so that bend could not be tested in this part.

## An error shared by all developers (part S)

| Spread of the shared error (ln C) | False "supported", highest | Interval misses on one side, highest |
|---|---|---|
| 0.05 | 0.1% | 0.4% |
| 0.1 | 0.3% | 2.0% |
| 0.2 (as large as one model's own error) | 3.6% | 12.3% |

How large it is in the ECI is unknown. It is probably not zero: Epoch reports the gap between two neighbouring models as much more certain than either value, which means that part of the error is shared.

## H1

False "supported" at the threshold, 20 developers, very precise S data. The limit for 10,000 runs is 3.0%.

- Straight scale: at most 1.9%, also when the conversion constant is 7.5% too high.
- Upper bend with shared shocks: 3.7–3.8% (S error 0.005), above the limit. At the fitted bend it is 3.0%, and 3.3% with the constant too high.

So H1 on the ECI is not safe against the bend either.

## What this does not show

- How likely any bend is. The marks ask for every bend in the measured interval. If the scale is in fact straight, plain answers are fine; the data cannot tell.
- METR's horizon may be bent as well, against whatever "true capability" is. There the unit, human working time, defines the scale; the ECI has no such unit. The bend here is measured against METR's horizon.
- The limits listed in the plan.
