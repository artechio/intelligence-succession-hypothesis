# Could Epoch's index (ECI) replace METR's time horizon? Results

By the author, 2026-12-27. **Exploratory.** [Plan](ECI_CHECK_PLAN.md), committed before the run (`5052c74`); [program](eci_check.py); [output](eci_check.log). Nothing in the design is changed.

**In short.** The ECI covers far more developers than METR and is precise enough. It misses two of the six marks: its method changes too often for the present rules, and four organisations, not five, had enough frontier models within one year (narrowly). There is also a problem that the marks do not catch: **the data cannot show that the ECI is a straight enough scale for Q1.** METR's own file covers only three developers, the minimum for H1 and Q1.

> **Correction, 2026-12-27, after the decision on the main measure.** Mark C was missed as defined, but its reason was wrong. A method change does not split the ECI's data under the present rules: Epoch scores all models again, and the script then uses each model's figure on the newest method. So point 1 of "What would have to change" is mostly how the script already works. The scale problem and the other marks are not affected.

| | Question | Mark | Result | |
|---|---|---|---|---|
| A1 | Organisations with a model in 12 months | ≥ 10 | 19 (METR's file: 3) | met |
| A2 | Organisations with 3 frontier models over 0.75 years | ≥ 5 | 4: Alibaba, Anthropic, OpenAI, Z.ai (METR's file: 0) | **missed** |
| B | Median standard error as ln C | ≤ 0.3 | 0.20 (0.18 with k = 5) | met |
| C | Method changes in 12 months | ≤ 1 | 2, seven weeks apart (known before the run; [changelog](https://epoch.ai/data/eci-documentation/changelog)) | **missed** |
| D1 | Fit against METR's horizon | n ≥ 10, R² ≥ 0.8 | n = 20, R² = 0.98, k = 4.54 ± 0.34 points per doubling | met |
| D2 | Squared term | interval includes 0 | 0.088 (−0.094 to 0.270) | met, but see below |

**A2 is a near miss.** *After the run:* Google DeepMind and Moonshot had 5 and 4 frontier models over 0.74 years; the mark is 0.75. The result stays "missed".

## The scale problem

D2 is met only because its interval is wide. *Calculated after the first run, not planned:* suppose true capability, in METR's units, doubles steadily every five months (the simulations' starting speed), so there is no speed-up. If the fitted bend were real, the ECI would show g = 0.09 a year. The 95% interval is −0.10 to 0.28. Q1's threshold is 0.105.

- The data fit a straight scale just as well: the interval includes 0.
- The figure grows with the assumed speed. At the doubling time of 3.6 months that METR reports, 0.09 would be about 0.13.
- The bend is fitted on horizons of up to 16 hours. The study would use the ECI beyond that, where nothing here applies.

So, as far as these data can tell, a "speed-up" of the size Q1 looks for could come from the scale alone, or be hidden by it. The bend may equally be in METR's scale; the data cannot tell. The plan's sentence that Q1 "needs no conversion" is true for stretching or shifting the scale, not for bending it. The same doubt was always there for METR's horizon, but its unit, human working time, has a meaning of its own.

## The list of developers

- METR's file holds 26 models of three organisations. Five were released in the last 12 months: two by Anthropic, two by OpenAI, one by Google DeepMind.
- The registered list (section 5.2) holds every developer with a model released in the 12 months before the lock and measured on METR's suite. Google DeepMind's model is from 2026-02-19, OpenAI's last from 2026-03-05, Anthropic's last from 2026-04-07. H1 and Q1 need three developers.

| Lock date | By this file alone | If the runs in METR's November report count too |
|---|---|---|
| up to 2027-02-19 | 3 developers | 3 |
| after 2027-02-19 | 2, then 1 after 2027-03-05, none after 2027-04-07 | 2 (OpenAI, Anthropic) |

- Whether the November runs count is not settled: they combine the old and the new suite (sections 3.1 and 5.2).
- Three developers in the list is not enough by itself: METR must also publish horizons for new models of at least three developers *after* the lock. Whether it will is not known.

## What would have to change to use the ECI

1. **One final fit for all models**, instead of first-published values with a new version at each method change. That removes C and most version changes. In the [feasibility calculation](../../02-model/dev_v08/FEASIBILITY_RESULTS.md), a benchmark that stays the same for five years was the strongest help towards an answer. The price: all values are calculated at the end, by a method chosen by Epoch after the lock.
2. **What Q1 claims:** a speed-up *on the ECI's scale*, with the bend stated like the drift assumption.
3. **New test runs** with errors like the ECI's, including a bent scale, and a new critic review.
4. **A rule for the case that Epoch stops** or changes the index completely.

## Limits

- "Frontier" was replaced by "above every earlier model of the organisation". The study's rule needs release documents.
- METR's time horizons are one of the ECI's 60 inputs ([list](https://epoch.ai/data/eci-documentation/data)), so D1 is partly built in. Some benchmark scores come from the developers themselves.
- B is the error Epoch reports; shared errors, such as worn-out benchmarks, are not in it.
- In three of the 20 matched models the two files give different release dates (by 4, 12 and 80 days). D1 and D2 do not use dates; without the 80-day case they are nearly the same (R² = 0.98; squared term 0.087, −0.107 to 0.281). "16 hours or less" gives the same as all matches, because the one METR model above 16 hours has no match.
- 16 of the 292 ECI rows lack a date, value or organisation and were left out.
- *Correction:* the first run of B also counted other models released by the same organisation on the same day (69 instead of 62). The median was 0.21 instead of 0.20.
- *Seen before the plan, but not listed there:* the first lines of METR's file, which give METR's own doubling times.
- No trend and no growth rate was calculated from either file. The figure g above comes from the bend and an assumed steady speed.

Sources: Epoch AI, "Epoch Capabilities Index" (epoch.ai, CC BY 4.0); METR, "Task-Completion Time Horizons of Frontier AI Models" (metr.org, CC BY 4.0); both retrieved 2026-12-27, hashes in the plan.
