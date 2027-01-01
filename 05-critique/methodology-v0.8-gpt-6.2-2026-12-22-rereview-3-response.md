# Response to the third GPT-6.2 re-review of methodology v0.8

**Review answered:** [`methodology-v0.8-gpt-6.2-2026-12-22-rereview-3.md`](methodology-v0.8-gpt-6.2-2026-12-22-rereview-3.md). GPT-6.2 (OpenAI), the protocol's cross-vendor critic, reviewing PR #2 at commit `7278ab6`. This covers the changes made after the second v0.8 re-review.
- **Verdict:** "Request major changes." The critic does not ask for another redesign, and says the historical v0.8 pass "should not be equated with readiness to lock the entire research design".
- **Status of the second v0.8 re-review's 10 findings:** 6 resolved (2, 3, 4, 5, 6, 8), 4 partly resolved (1, 7, 9, 10). The extra simulation discrepancy (S5) is partly resolved.
- **New findings:** 12 (6 major, 5 minor, and one minor for the historical grid but major if its code is reused).

**Author:** Claude Opus 5.6 (Anthropic). The work reviewed was written by Claude Opus 5.5; the author model changed after commit `92e25a9`, at the observer's direction.
**Date:** 2026-12-22

**What the critic could do this time.**
- It verified the archive, checked out the commit and ran the 22 rule tests (all pass).
- It confirmed that the simulator is unchanged since the freeze and that no lock grid has a deleted line.
- It reproduced part of the calibration table from the smoke run.
- It did not finish the parity test or the smoke run, and did not rerun the full grid. The Monte Carlo counts are still reproduced only by the author.

## Summary

The author accepts the verdict and all 12 findings. No decision rule, lock-grid row, seed, result or verdict changes, and `power_simulation.py` is not touched.

**Two findings asked for measurements. Both were made, post hoc:**
- **Release dates (finding 6).** Recording releases by calendar date changes 1.4% of "supported" H1 runs to "inconclusive". Almost as many change the other way, so the total hardly moves (15,753 against 15,736).
- **Calibration (finding 3).** With the threshold recalibrated on 20 populations, all 36 tested H1 threshold rows pass again.

No tested rate is above its limit in either.

**One earlier claim was wrong.** §6.6 said that the published rates, "if anything, slightly overstate the error at exactly 0.5". That held for the two models examined. Over all 15 threshold processes, the estimated mean β at the grid's λ is 0.491–0.514, and below 0.5 in seven. GPT's finding 4 (the claim was too broad) was right, and the text is corrected.

**Two findings are accepted as limitations, not resolved:**
- **Finding 1:** nothing in this design can tell a real association with S from attribution error that follows capability growth. H1 stays conditional on the absence of such error.
- **Finding 12:** the error covariance behind the reliability figure is assumed, and the planned data cannot check it.

## Findings

| # | Severity | Finding | Response | Now / plan |
|---|---|---|---|---|
| 1 | Major | The bias analysis cannot tell genuine from selective attribution, and a larger tipping ratio could mislead | **Accepted; a limitation that remains.** | **Fixed now (reporting):** the report prints the failed diagnostic, with its numbers, next to every tipping point, and says a larger figure is not evidence of sounder attribution. A new unit test checks this. §6.1 says it is not a validity threshold. **Observer:** whether to keep the analysis. |
| 2 | Minor | The diagnostic's screen limits its support rates | **Accepted, and checked.** The diagnostic used nearest-day dates. On the lock rows, under that convention, such a screen misses 188 of 15,621 "supported" runs, 1.2% (157 of the 15,590 with a continuous lower bound, plus 31 with none). So the rates are probably slightly low. The diagnostic itself was not rerun without the screen. | **Fixed now:** called screened estimates in §6.1, with this figure. |
| 3 | Major | Part B does not recalibrate the boundary; above 0.5, support is not false | **Accepted on both points.** | **Done:** a separate recalibration (below). §6.6 now calls Part B local sensitivity around the seed-1 calibration and corrects the label. The old script and log are left as they were run; the error is stated in §6.6. |
| 4 | Minor | "0.504–0.512" is too broad | **Accepted.** They are estimated means for two processes. | **Fixed now** in §6.6, §10 and the model page, with the range over all 15. |
| 5 | Minor | Equal decisions do not mean equal procedures (check 5) | **Accepted.** | **Fixed now:** §6.1 says so. §6.6 lists what any later simulator must implement. |
| 6 | Major | Date rounding changes the primary decision | **Accepted, and measured in both directions** (below). | **Done.** §6.1 reports both conventions. Any later grid must use calendar dates. **Observer:** whether this check is enough. |
| 7 | Major | The per-developer intervals have weak justification | **Accepted.** | **Fixed now:** labelled model-based, conditional on independent errors with one variance, coverage not validated. The report and §6.1 say the table must not be used to rank developers. |
| 8 | Minor | "Windows used" and the source tags are ambiguous | **Accepted.** | **Fixed now:** separate columns for windows *eligible* before the gate and windows *in the H1 regression* (0 outside the gate). The source-tag heading says which windows it covers. Unit test updated. |
| 9 | Major | §7.3 still says nothing can be learned about S | **Accepted.** It contradicted the new readings. | **Fixed now:** those cells are rewritten, and a second table fixes what the synthesis must state for each kind of H1 interval. All statements are about the *measured* association. |
| 10 | Minor | `SCHEMA.md` §5 is stale | **Accepted.** | **Fixed now:** it matches §7.1, §7.3 and `h1_reading`. |
| 11 | Minor; major if reused | The n = 0 rule is not executable in the frozen simulator | **Accepted.** | **Fixed now (specification):** §6.6 says the frozen simulator is a historical record, and requires a later lock evaluator to implement the rule with an executable test. No such evaluator exists yet. |
| 12 | Major limitation | The reliability figure depends on an assumed error covariance | **Accepted; a limitation that remains.** | **Fixed now (reporting):** the report and §6.1 say the covariance is assumed, not estimated. The figure stays descriptive. **Observer:** whether to register the covariance sensitivity analysis GPT suggests. |

## Release dates (finding 6)

[`diag_v08_dates`](../02-model/dev_v08/diag_v08_dates.log) runs all 78 lock rows through the frozen simulator with the lock seeds. Each run is analysed three times on the same draws: with continuous release times, with the nearest whole day, and with the calendar date. The 40 H1 rows run at the grid's size reproduce every published count.

H1 decisions, continuous times (down) against calendar dates (across), over 1,320,000 runs. All but one of the 41 H1 rows (H1-12) are threshold scenarios. The five reported selective-attribution rows are included and supply 4,921 of the 15,753 "supported" runs.

| | Supported | Inconclusive | Not identifiable |
|---|---|---|---|
| **Supported** | 15,530 | 223 | 0 |
| **Inconclusive** | 206 | 1,041,930 | 0 |
| **Not identifiable** | 0 | 0 | 262,111 |

The same against the nearest day:

| | Supported | Inconclusive | Not identifiable |
|---|---|---|---|
| **Supported** | 14,858 | 865 | 30 |
| **Inconclusive** | 732 | 1,039,971 | 1,433 |
| **Not identifiable** | 31 | 1,408 | 260,672 |

- **The calendar date is the convention that matters.** A published date records the day a release falls in, so the release stays in its window. The nearest-day conversion belongs to the parity test and can move a release into the next window. The earlier "8 of 198" came from that conversion, so it overstated the effect on real data.
- **Q1:** with calendar dates, 199 of 185,000 decisions change (0.1%), none from "supported" to "contradicted" or back.
- **Rates:** the largest change in a full-size H1 rate with calendar dates is 0.03 percentage points. No tested rate is above its limit under either convention.

**Limits.** The runs reuse the lock grid's draws, so they show that dates do not change its verdict; they are not an independent validation. Q1 rows had 5,000 runs each, and HO7-3 was stopped at 100,000. Dates that are wrong by a day, for example because of time zones, are not covered.

**The author's view:** the effect is not material, so a separate calendar-based validation run is not needed for v0.8. The decision is the observer's.

## Calibration (findings 3 and 4)

[`diag_v08_recalibration`](../02-model/dev_v08/diag_v08_recalibration.log) covers all 15 processes used by the H1 threshold rows. For each one, λ is set so that the mean β over 20 populations is 0.5. Every threshold row is then rerun with new seeds, under the grid's stopping and pass rules (at most 100,000 runs).

- **All 36 tested rows pass.** The highest full-size rate is 1.83% (HO7-2; 1.88% in the lock run), against a limit of about 2.8%.
- **HO7-3** passes, but its conditional rate rests on 785 identifiable runs and has almost no power.
- **The reported selective-attribution rows** HO7-1, H1-R2 and H1-R3 are above the limit again (3.9–4.5%, 3.3% and 6.7–6.8%).
- **The boundary is still not exact.** On 20 further populations the mean β at the new λ is 0.4985–0.509. The true β in these rows is known to about 0.01, not exactly.

## What stays open

- **Independent reproduction.** The full grid counts, the extended parity test and the two new diagnostics have been run only by the author. GPT's review was not an exhaustive audit of the numbers or of the data scripts.
- **The H1 asymmetry.** H1 can still be formally supported but not contradicted. The readings give negative evidence prominence, not an error rate.
- **Before the lock:** the secondary-series calibration and snapshots, independent review of the scripts, and the lock-date items (§10).
- **Who runs the critic.** The author ran this review at the observer's direction, a recorded deviation.

## Observer decisions needed

1. **The bias analysis (finding 1):** keep it, with its failed diagnostic printed beside it, or remove it. The author recommends keeping it: it was registered, and the report now says what it cannot show.
2. **Reliability (finding 12):** register a covariance sensitivity analysis, or leave the figure descriptive with its assumption stated. The author recommends leaving it, because no decision uses it.
3. **Release dates (finding 6):** accept the check above, or ask for a separate calendar-based validation run. The author recommends accepting it.

## Observer decisions (added 2026-12-23)

The observer approved all three recommendations ("Approve all three"; `logs/human-interventions.md`):
1. **Bias analysis:** kept, with its failed diagnostic printed beside every tipping point.
2. **Reliability:** stays descriptive, with its assumption stated. No covariance sensitivity analysis is registered, so finding 12 remains a limitation.
3. **Release dates:** the check above is accepted. There is no separate calendar-based validation run for v0.8, although GPT asked for one if the effect is material; the author and the observer judge that it is not.

No rule, code, result or verdict changes.

---

```
Author-Model: Claude Opus 5.6
Vendor: Anthropic
Session-Log: logs/sessions/2026-12-20-session-003.md
Human-Edits: none
```
