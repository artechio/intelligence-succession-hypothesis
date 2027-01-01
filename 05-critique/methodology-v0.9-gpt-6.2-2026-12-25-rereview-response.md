# Response to the GPT-6.2 review of methodology v0.9 (the redesigned Q1)

**Answered here:** the [review](methodology-v0.9-gpt-6.2-2026-12-25-rereview.md) of PR #2 at commit `5217f72`: "Request major changes", 13 numbered findings (9 major, 4 minor) and one more minor defect in the manifest check.

**Author:** Claude Opus 5.6 (Anthropic)
**Date:** 2026-12-25

## Summary

The author accepts the verdict and all findings. Finding 12 asks for nothing.

- **The most important finding is right, and the problem is larger than the critic's example shows.** A benchmark error that grows over time and is shared by all developers can make Q1 decide wrongly. The critic used a steady error of half the true speed. The author's measurements show that a steady error does little, but **an error that speeds up does harm at 1–10% of the industry's gain** ([results](../02-model/dev_v08/Q1_DRIFT_RESULTS.md)).
- **No redesign of Q1's calculation can remove this.** This is an argument, not a simulation result: true progress plus a shared error gives exactly the figures that different true progress would give without one. The old Q1 has the same weakness.
- **The observer has decided how the study handles it** (below): a known limit, stated with every Q1 result. The calculation of Q1 is unchanged.
- **The undefined target is real and affected no published count.** The text now defines this case; no program was changed.
- **The manifest defect is fixed.**

`power_simulation.py` and the grid programs are unchanged. `confirmatory.py` was unchanged when this was first published; since the decision below its report has changed, not its calculation of H1 or Q1. No confirmatory data exist.

## Findings

| # | Severity | Finding | Response | Now |
|---|---|---|---|---|
| 1 | Major | The shared b_v adds uncertainty that the interval does not measure | **Accepted, and measured.** With independent errors the part from b_v is small: at most 10% of the variance of Q1's error in the 59 rows. The error's actual spread is at most 1.06 times the interval's standard error. | §6.2 says "95%" is a nominal level, shown to hold only for errors that are independent between models. |
| 2 | Major | Shared drift can reverse the decision | **Accepted.** Measured in 12 rows, with coverage and decision errors separate. A shared calibration error that only shifts or multiplies a version's figures does nothing: Q1 removes it by design. | §§2, 6.2, 6.6 and 8. **Decided:** a known limit, stated with every Q1 result (§§6.2, 6.3, 7.3). |
| 3 | Major | The redesign changed the target; show both and justify the weighting | **Accepted.** For the same developers they differ by 0.003–0.056 on average. In rows set close to the threshold they lie on different sides of it in 5–13% of runs. The redesign is not a more accurate estimate of the old target, and other weightings could be defended. | §2 gives the reason for this one. |
| 4 | Major | One version can remove everybody's estimate; speeds near zero | **Accepted as a limit; rule unchanged.** It cost 29 of 75,368 simulated runs, 28 of them through a version used by fewer than three developers. No minimum speed is set: the author has no reason for any particular value, and it would change the procedure the grid tested. Near-zero speeds were counted, not tested separately for harm. | §6.2, known limits |
| 5 | Major | The true target is undefined when a true speed is not positive | **Accepted. Fixed in the text only.** §2 now says that such a run counts as a miss on both sides, and as a false decision if Q1 decides. The programs still differ: the frozen lock program returns −3.0, the development program skips the run, the independent reference returns "not a number". A later grid must follow §2. **It cannot have occurred in the grid,** where true growth is always positive by its formula. So the frozen program is not edited. | §2; [erratum 1](../02-model/LOCK_GRID_Q1_v0.9.md) |
| 6 | Major | The selection rule put error rates before information | **Accepted.** It was a deliberate choice, and it cost something: in S2 the share of runs with a decision fell from 25.6% to 19.6%. | Known limits. The report already gives the interval and who qualifies. |
| 7 | Major | Little independent evidence for what changed | **Accepted.** The critic's division is right: 53 known rows, four new ones without version changes, two with. | Already in §6.6 and known limit 8. The drift test is the focused challenge the critic asks for, but the author designed it. |
| 8 | Minor for the run | The grid's plan allowed dropping rows | **Accepted.** None was dropped. In later grids the observer decides about such a row. | §6.6, erratum 2 |
| 9 | Major | The known-limits list is incomplete | **Accepted.** | [List](../00-preregistration/KNOWN_LIMITS.md) extended (items 3, 6, 8, 9, 14, 15); still a proposal. Not extended: items 1, 11 and 12, where the critic calls the text useful but not exhaustive |
| 10 | Major | The framing remains asymmetric | **Accepted; a limitation that remains.** H1 can still support but not contradict. The asymmetry and the equal prominence of negative readings are in §7. | Known limit 2, for the observer to accept or reject |
| 11 | Minor | The model page overstates that the old and new fit are equal | **Accepted.** | Corrected |
| 12 | Minor | The reliability text is appropriate | No change asked. | — |
| 13 | Minor | The development report mixes two effects; "width" is a half-width | **Accepted.** | [Notes](../02-model/dev_v08/Q1_REDESIGN_RULES.md) added to the rules; targets compared for the same developers |
| — | Minor | A changed nested `MANIFEST.json` is accepted | **Accepted.** | Fixed in `prepare.py`, with a test that fails on the old code. It does not touch what H1 or Q1 see. |

**Also corrected:** the doubling-time wording ("about 10%", instantaneous); the meaning of "average speed"; and the published confirmation rule, whose "any candidate" left out the old fit.

## The drift measurements

[Plan and program](../02-model/dev_v08/Q1_DRIFT_PLAN.md) were pushed before the run (`92eaa60`). f is the error's total growth as a share of the industry's true gain on a benchmark version.

| Error | Shift of Q1's estimate at f = +10% | Largest f without detected harm* |
|---|---|---|
| Grows steadily | about −0.01 | 5–20% |
| Speeds up | +0.03 (one version, about 5 years) to +0.12 (versions of about 1.4 years) | below 1% to 5% |
| One step | −0.01 to −0.03 | 2–10% |

*In 11 of the 12 rows; the twelfth has three developers and very wide intervals.*

The threshold is 0.105. At f = 10%, an error that speeds up gives a false "supported" in up to 33% of runs in the worst row, against 1.0% without it. An error of the opposite sign gives false "contradicted" about as often. More developers and more precise figures make this worse, because the interval gets narrower.

**What is not known:** how large such errors are in practice.

## What remains open

- The observer's decision on the other known limits.
- **Six additions by the author today, not yet approved by the observer:** how a run with an undefined target counts; the reason given for the weighting; no minimum average speed; the observer decides about rows that cannot be run in a later grid; the design of the drift figure (two shapes, the same share on every version, measured against the measured gain, steps of 0.5% up to 50%); and the duty to state Q1's result on the second capability series and any disagreement (§7.3).
- The §7.3 attribution rule, and two wording choices from the audit (C2, C3): not yet approved.
- **The independent audit.** The critic calls part F unfinished. The fixes made since the audit, including today's, were tested by the author only.
- The conversion factor and snapshots of the second capability series, and the developer list.

## Decision for the observer

*Decided after this response was first published, 2026-12-25: **option 1**, on the author's recommendation. Implemented the same day in the report part of `confirmatory.py`; the code that decides Q1 is identical to the one its grid tested. The other limits, and the author's six additions above, are still open.*

**How should the study handle a shared benchmark error that grows over time?**

1. **Accept it as a known limit, and make it visible (the author's recommendation).**
   - Every statement of a Q1 result says that it assumes no such error, as H1's label already states its assumption.
   - The report also prints how large the error would have to be to change Q1's decision, for a steady one and for one that speeds up. This decides nothing, so it needs no new grid.
2. **Let the second benchmark have a say.** Q1 decides only if the Epoch Capabilities Index agrees. This gives real protection if its errors differ, but Q1 would decide less often, that series is less tested, and a new design and grid would be needed.
3. **Drop Q1,** because its main assumption cannot be checked.
