# Response to the GPT-6.2 review of 2026-12-29

*Note, 2026-12-30: the critic [checked these fixes](review-v0.9-fixes-gpt-6.2-2026-12-29.md) and found gaps, answered [here](review-v0.9-fixes-response.md). Two rules below have changed: an unclear change of METR's or Epoch's measure is now decided by the critic (R1, R6), and index models without a complete record stop the freeze.*

By the author (Claude Opus 5.6), 2026-12-29. Answers: [the review](review-v0.9-eci-gpt-6.2-2026-12-29.md) of pre-registration §4.2, its code and the rule changes since 2026-12-27. The observer directed: "Approve and fix".

**In short.** The review is right on almost every point, and the rules were not ready to lock. All ten findings on rules led to changes. Three code defects and two suspicions were confirmed and fixed. The wording of the rejected redesign's tests is corrected. **H1's and Q1's own calculation is unchanged.** New rules are the author's proposal until the observer approves them.

**Limits of this round.** The critic calls its review partial: it did not read §9 and the schema in full, did not run the redesign's simulation, and tested H1's isolation only in a case without an estimate. The fixes below were tested by the author and have not been reviewed.

## Rules

| Finding | Answer | What changed |
|---|---|---|
| R1. When does the ECI end? (major) | **Accepted, with other wording.** "Same measured construct" would again be a judgement made later | §4.2: it ends when Epoch stops it, or when Epoch's own text says it was replaced or must not be compared. Epoch's words are committed before the new values are entered. If the text is open, it continues, and the report says so |
| R2. The 80% and the dates (major) | **Accepted in part.** The code already counted coverage as the critic asks. Its example (95 new models make the newest copy unusable) cannot happen in one step: that copy would itself have 95 of 100. It can happen if models disappear from the index | Coverage is reported twice, also against all models known later. Dates, boundary days, one copy a day and missing months are defined |
| R3. Names, joint models, owners (major) | **Accepted** | Names and owners are fixed at L; first order counts; a renamed model keeps its identifier |
| R4. Agreement at both ends is not robustness (major) | **Accepted** | "Survives" is gone. The report asks whether the answer is "the same at both tested ends" and says what that does not show. The author looked for a counterexample inside the range: none in 122 constructed cases where both ends agreed, five bends each (a quick check whose program was not kept). That is no proof |
| R5. The bend may not hold after L (major) | **Accepted** | The calibration stores the range of index values. The report gives the range, how many models lie outside it, and the index's methods |
| R6. What is a combined suite? (major) | **Accepted, with a rule based on METR's words** instead of "substantive change" | §3.1: new version if METR says that suites, tasks, weights or method changed; recorded with the source before any figure; order and ties defined |
| R7. The errors of these figures can make an outcome wrong (major) | **Accepted. The most important finding** | A plain warning in §3.1, §7.3 and next to the primary results; sensitivity analysis 13 without these figures; [a test](../02-model/dev_metr/LARGE_ERROR_RESULTS.md); proposed known limit 19 |
| R8. "keep going pls" is not approval (major) | **Accepted** | The observer has now approved it explicitly, on the terms in §3.1 |
| R9. Can be mistaken for Q1 (minor) | **Accepted** | Own words ("above the threshold on the index's scale"), "not confirmatory" in the heading, bend check in the same row |
| R10. "Closest to today" (minor) | **Accepted** | Corrected in §§4.1 and 6.7. In known limit 5 the sentence stays, because the observer accepted it, followed by the correction |

**R7, the test.** The rules for reading it were published before the run. By them the figures stay in H1 and Q1, but narrowly: two cells with constant errors are slightly over the limit, and three would have reversed the recommendation. What those rules did not use is worse: with changing versions and errors this large, about 34 to 44% of the answers Q1 gives are wrong if every figure is this uncertain, and 8 to 20% if only those on the newest version are (5 to 19% with the grids' errors). The author reports both.

**Does counting these figures need a new grid?** By the approved rule, no: how H1 and Q1 reach their outcome is unchanged, and §3.1 always said "on whichever version". But the critic's point stands: the grids say nothing about errors of this size. That is why the limit is proposed instead of claiming that the grids cover it.

## Code

| Finding | Reproduced? | Fix, with test |
|---|---|---|
| C1. Straightening can return infinity | Yes | Such an end is now "not possible" |
| C2. A calculation although the edition is too early | Yes | Nothing is computed |
| C3. Answer and bend check in different places | By reading | Same row, also when the bend is unknown |

## "Not reproduced"

| Suspicion | Answer |
|---|---|
| A malformed index file could block H1 and Q1 | **Confirmed by the author, and serious:** it would have stopped the analysis after the freeze. `prepare.py` now reads the index files and both series before it writes anything, so it stops before the freeze. It is not skipped silently: the observer ruled that malformed records stop the work |
| The comparison with first values may use other models | **Confirmed.** It now uses the same models |
| Models without a record can make coverage look better | True. They are listed, and the report and the schema now say that they are not counted |
| Two first values on one day | An existing rule: the record identifier decides, in every series. Kept. It is arbitrary but fixed |
| Joint identifier not mapped | Preparation of the data; now a rule (R3) |
| Bend with nearly equal horizons or a slope near zero | The bend is only measured if k passes its own rule (at least 10 models, R² at least 0.8), which excludes a slope near zero. Uncertainty of the horizons is not in the interval; §4.2 says so. No further test was made |
| Are all comparisons limited to the last date? | Copies after L + 66 months are ignored; tested before |
| A bend between the ends gives another answer | See R4 |
| The redesign's simulations were not run again by the critic | Still open. The redesign is not used |

## Wording (W1 to W8)

The two pages keep their text, because the observer decided on it, and got dated corrections at the top.
- **W1, W3, W4, W6, W7:** accepted.
- **W2:** accepted, and worked out: among the answers that were the same at both ends, 14 of 72,298 were wrong in the 29 cells with at least 50 such answers; 111 cells have too few ([output](../02-model/dev_eci/share_wrong.log)).
- **W5:** accepted. This sentence came from an earlier internal check by the author's advisor model (Fable, same vendor), which has withdrawn it.
- **W8:** agrees with the results. Added: the tests do not show that no design with the index could work.

## For the observer

1. The new rules: everything marked † in §4.2, what makes a combined version (§3.1), and the warning rule (§7.3).
2. Known limit 19.

**Decided the same day:** "Approve all three". Both are approved, and METR's combined horizons stay in H1 and Q1.
