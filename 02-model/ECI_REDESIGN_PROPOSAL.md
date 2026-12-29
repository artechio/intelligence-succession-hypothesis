# Draft redesign: Epoch's index (ECI) as the main measure

**Status:** draft by the author, 2026-12-27, at the observer's direction ("Draft the redesign"). **The observer decided the same day: "Keep METR as main"** (option A below). So the redesign is not adopted. The improved secondary analysis of option A is written as [pre-registration §4.2](../00-preregistration/hypothesis.md); the observer approved its rules the same day. The text below is as it was put to the observer. Not reviewed by the critic.

**Why.** METR's time-horizon page has not been updated since 2026-09-08, and its file covers three developers, the minimum for H1 and Q1. The ECI covers more, but [misses two of six marks](../04-analysis/exploratory/ECI_CHECK_RESULTS.md) under the present rules, and its scale may be bent.

**In short.** The rules below would work, and Q1's calculation suits the index. But the [tests](dev_eci/ECI_TEST_RESULTS.md) show that, as long as the bend is this uncertain, the answers would be about the index, not about capability. **The author does not recommend adopting this draft as the main design,** and proposes a smaller step instead (section 5).

> **Correction, 2026-12-27, after the decision.** Three statements below are wrong: that the present rules start a new version for the ECI at each method change and so would drop most of its data (section 2), and that the secondary analysis therefore rarely gives an answer (section 5). Epoch scores all models again when it changes the method, and the present script then uses each model's figure on the newest method. A test shows it (`test_index_first_values_survive_a_method_change`). What remains true of today's secondary analysis: it covers only METR's list of developers, and it says nothing about the bend. The simulations do not depend on this.

> **Correction, 2026-12-29,** after the critic's review. "Bend-proof", "safe", "holds for any bend within the measured range" and "the calculation works" (sections 3 to 5) claim more than the tests show. See the corrections at the top of the [results](dev_eci/ECI_TEST_RESULTS.md).

## 1. What would change

| | Now | Draft |
|---|---|---|
| Main measure of C | METR's 50% time horizon | The ECI, general index |
| Which value of a model | The first one published | **The one in a single final edition of the index,** for all models |
| Benchmark versions | One for each change of METR's suite | One |
| Developers | A model on METR's suite in the 12 months before the lock (L) | A model with an ECI value in the 12 months before L |
| Q1's calculation | — | **Unchanged.** With one version it needs no weighting of versions |
| Q1's claim | "Supported, assuming no shared benchmark drift" | Depends on the bend: section 3 |
| H1 | In METR's units | In ECI points, converted with a constant fixed at L |
| METR's time horizon | Main measure | Reported next to it where it exists; decides nothing |

## 2. The rules

**The final edition.** The last edition of the ECI that Epoch publishes on or before L + 66 months, the date of the data freeze. Every value comes from it.
- *Why:* a method change then no longer starts a new version, because Epoch fits all models again. The present rule would drop most of the data: there were two changes in seven weeks.
- *Price:* the values are calculated at the end, by a method Epoch may choose after L. That gives up rule 5.1.5 (first-published values) for C. Epoch does not know the outcome this study hopes for or fears, but its choices are not blind to how AI progress looks.
- A model without a value in the final edition is left out and listed.

**Monthly copies stay necessary.** From L on, a dated copy with its hash is saved every month. The copies
- show when a model's value was first published: the rules that a model must be new after L, and be designated as frontier before its value is public, both need that date;
- give a sensitivity analysis with first-published values, one version per method change;
- show how much earlier values moved, which the report states;
- are the fallback if the index ends.

**If the index ends, or is rebuilt.**

| What happens | Rule |
|---|---|
| Epoch changes the method and fits all models again | Nothing: the final edition counts |
| The final edition leaves out many models (under 80% of the frontier models that had a value in earlier copies) | The last monthly copy that has at least 80% of those published until then |
| Epoch stops | The last copy, if it is from L + 36 months or later; the study period ends at its date. The analysis still runs at L + 66 |
| Epoch stops before L + 36 months | Q1 and H1 on the ECI are "not identifiable" |
| A new index under the same name, without old models | Counts as stopped |

The 80% and the 36 months are the author's judgement. Neither may depend on what the values show.

**Developers.** Every organisation with a model released in the 12 months before L that has a value in the last copy before L.
- A subsidiary counts with its parent, as now: "Google" with Google DeepMind.
- A model by two organisations counts for the one named first ("Mistral AI, Nvidia": Mistral AI).
- By the present file that is 17 developers. Most will not have enough models for Q1.

**Frontier models.** As now: the developer's own words at release, never the value. The check used a stand-in (models that beat all earlier ones), so the real numbers are not known yet.

**H1.** The threshold of 0.5 is in units of ln C, so the ECI needs a conversion: k = 4.54 points per doubling in the check (4.20 to 4.88). It would be fixed at L by the registered rule and not changed. In simulation, H1 stays within its error limit on a straight scale, but not at the upper end of the measured bend (3.8% false "supported" with shared shocks). H1 still has no usable S data, so its most likely result stays "not identifiable".

**Generations (descriptive).** One "generation" is k points. There is no linking of versions any more.

## 3. The bend, and what Q1 may say

The ECI was compared with METR's horizon in 20 models. They fit a straight scale, and also one bent enough that steady growth would look like a speed-up of 0.28 a year. Q1's threshold is 0.105. No calculation on the ECI alone can tell a bent scale from a real change of speed.

Two answers are therefore proposed, both always reported:

- **Plain:** the registered rule. Its name says what it is: "supported **on the ECI's scale**, assuming no shared benchmark drift".
- **Bend-proof:** the scale is straightened at each end of the measured bend and Q1 is run again. Only if all three runs agree does the report say that the result **holds for any bend within the measured range**. The range is measured again at L, with the registered set of models, and then fixed.
- *Meaning of 0.105:* on the ECI's scale, the points gained per year grow by about 11% a year. Only on a straight scale does that mean doubling times about 10% shorter each year.

## 4. What the tests show

[Plan](dev_eci/ECI_TEST_PLAN.md), published before the run; [results](dev_eci/ECI_TEST_RESULTS.md).

- **The calculation works** on the index's own scale, also with few developers, noisy recent figures, or an index that ends after three years. This holds for errors that are independent between models. An error shared by all developers and as large as one model's own breaks it: 3.6% false "supported", and the interval misses on one side in 12%. The ECI's errors are probably partly shared, because Epoch reports the gap between neighbouring models as much more certain than either value; how much is unknown.
- **Plain answers can be wrong about capability in nearly every run.** With no real speed-up and the scale bent as much as the data allow, the main case says "supported" in 92% of runs. With a real speed-up and the opposite bend it says "contradicted" in 31%.
- **Bend-proof answers are safe but almost never come:** 0.0% of runs in the main case on a straight scale. That could have been worked out before the run: the bend's range is wider than any simulated distance from the threshold.
- **If the scale were known to be straight,** the plain answer would be right in 52% of runs in the main case. The gain is real; what is missing is knowledge of the scale. By a rough reading it would take many times more models measured on both scales, and METR's page is no longer updated.

## 5. Options for the observer

**What the study already does with the ECI.** It is the registered secondary series: H1 (if converted) and Q1 are run on it and reported without deciding. But only for the developers on METR's list (three at present), with first-published values and a new version at each method change; the analysis of the final snapshot keeps those versions. In that form it will rarely give an answer either.

| | Option | Gives | Price |
|---|---|---|---|
| **A** | **METR stays the main measure. The secondary analysis on the ECI is improved:** its own list of developers, the final edition as its main reading, the bend-proof reading beside the plain one, the descriptive report (pre-registration §4.1) also on the ECI, and the rule for an index that ends | A useful five-year record for up to 17 developers. H1's and Q1's calculations and tests stay valid | The formal answer still depends on METR and will probably be "not identifiable" |
| B | Adopt this draft; Q1 decides "on the ECI's scale". The bend is stated with every result, with the size of bend that would change it. That is how the observer decided to treat shared drift (known limit 14) | A formal answer in many cases | It is about the index, and today's bend range is wide enough to turn most answers around. Needs a new lock grid and critic review |
| C | Adopt this draft with the bend-proof answer as the decision | Safe answers | Almost never one; the same work as B |

**The author recommends A.** This is a judgement made after seeing the results; the marks in the plan only fixed what the draft may claim, not whether to adopt it. The reason: B would put a formal label on an answer that the measured range of the bend can reverse. A changes only what is reported, so by the approved rule it needs no new grid. It would need new report code with tests, and a critic's look at the text.

**If A is chosen,** these are the author's choices to approve: the final edition instead of first-published values for the ECI, the rule for an index that ends (80%, 36 months), the ECI's own list of developers, and the straightening at both ends of the bend.

**With option A the lock date matters.** The list of developers at L has three names only for a lock up to 2027-02-19, unless METR measures more. After that H1 and Q1 on METR's horizon cannot be answered at all.

## Limits

- The bend is known from 20 models and only for horizons up to 16 hours. Its form in the tests is an assumption.
- Rates of publication in the main case are the author's judgement.
- METR's horizon is an input of the ECI, and the bend is measured against that horizon, which has uncertainties of its own.
- The author leaned towards the ECI before the check and wrote this draft; the critic has not seen it.
