# Response to the fifth GPT-6.2 re-review of methodology v0.8

**Review answered:** [`methodology-v0.8-gpt-6.2-2026-12-23-rereview-5.md`](methodology-v0.8-gpt-6.2-2026-12-23-rereview-5.md). GPT-6.2 (OpenAI), the protocol's cross-vendor critic, reviewing PR #2 at commit `3b9d31d`, with a repository archive.
- **Verdict:** "Request major changes."
- **Status of the fourth re-review's 14 findings:** 10 resolved, 4 partly resolved (4, 8, 9, 14).
- **New findings:** 8 (2 major, 6 minor).

**Author:** Claude Opus 5.6 (Anthropic)
**Date:** 2026-12-23

**What the critic could do.** It ran the 29 rule tests. It did not confirm that the parity test, the smoke run or the two new diagnostics completed, did not rerun the grid, and says that findings 2–5 come from reading the code. It calls its audit partial.

## Summary

The author accepts the verdict and all eight findings.

- **The main objection has been checked.** On all 41 H1 rows of the lock grid, the current solver gives the same outcome as the frozen one in every one of 1,620,000 replications, and every tested rate stays within its limit. Whether this replaces a new grid is the observer's decision.
- **Real defects, fixed:** four minor ones (findings 2, 3, 5 and 6). No confirmatory data exist, so no result was affected.
- **Limitations that remain:** findings 7 and 8.

No decision rule, lock-grid row, seed or published result changes. `power_simulation.py` is still identical to the freeze commit `e4044c8`.

## Findings

| # | Severity | Finding | Response | Now / plan |
|---|---|---|---|---|
| 1 | Major | The current H1 procedure is not the one that passed the lock grid | **Accepted.** | **Checked now** (below). The status lines no longer say simply that the lock condition is met. **Observer:** whether this check is enough. |
| 2 | Minor | Finite but extreme uncertainties overflow, or become 0 | **Accepted; reproduced.** A standard error of 1e200 stopped the script; 1e-200 gave a total of 0. | **Fixed now:** such a figure is excluded and logged, also when only the total overflows (§5.2). |
| 3 | Minor | The reliability figure uses another rank rule | **Accepted; reproduced.** On a design H1 refuses, the report could give a reliability of −2.8 × 10¹⁵. | **Fixed now:** same scaling and same limit as H1; unavailable when H1's design is refused (§6.1). It still decides nothing. |
| 4 | Minor | The solver diagnostic does not compare complete outcomes | **Accepted.** | **Superseded** by the bridging check, which compares all three outcomes and computes no interval for a refused design. The old script and log are left as they were run. |
| 5 | Minor | "Full rank in any units" is true in mathematics, not always in the code | **Accepted; reproduced.** A column multiplied by 1e160 or 1e-170 was refused. | **Fixed now:** the scaling no longer overflows for such values, and the text says what holds in the code (§6.1). |
| 6 | Minor | The software environment is recorded but not compared | **Accepted.** | **Fixed now:** the report gives the versions used and names any that differ from the freeze. It does not stop the analysis (§5.3). |
| 7 | Major limitation, inherited | H1 cannot tell the association from selective attribution | **Accepted; a limitation that remains.** | **Now registered** (§7.3): a "supported" H1 keeps its full label and this caveat in the title, abstract, summary, conclusions and public statements, and is never called confirmation of ISH. |
| 8 | Minor, procedural | Another vendor's scrutiny does not remove either vendor's incentives | **Accepted; a limitation that remains.** | No change to the rules, which already apply to every developer alike. The author still runs the critic at the observer's direction, a recorded deviation; the observer could run the next review. |

## The bridging check (findings 1 and 4)

**The rule came first.** [`BRIDGE_H1_v0.8.md`](../02-model/BRIDGE_H1_v0.8.md) and the code were committed and pushed in `2e3f404`, before any run on the lock seeds. The result was largely predictable from earlier diagnostics, which the rule lists. It is a confirmation, not a blind test.

**What was run.** All 41 H1 rows of the lock grid, with the grid's seeds and numbers of replications: 1,620,000 replications, each analysed three ways on the same draws.

**Result: all three criteria are met** ([`bridge_h1_v08_results.md`](../02-model/bridge_h1_v08_results.md)).

| Criterion | Result |
|---|---|
| 1. The frozen code reproduces the published grid | Met: every H1 count and denominator |
| 2. Every tested rate is within its limit | Met in both arms, 72 rates in 36 rows. Highest: 1.88% with the new solver, 1.91% with calendar dates and validity check 5 added (HO7-2, limit about 2.8%) |
| 3. The new solver gives the same outcomes | Met: 0 of 1,620,000 differ. The lower bound differs by at most 4.5 × 10⁻⁹ |

- **The conditioning limit is never reached.** The largest scaled condition number is 895, against a limit of 10⁸. So the critic's concern, that extra refusals could change the conditional error rates, does not arise in these designs. For the same reason the check says nothing about how the limit behaves when it does bind.
- **Calendar dates and check 5 change 430 outcomes** (0.03%): 224 from "supported" to "inconclusive" and 206 the other way. None becomes or stops being identifiable.
- **One conditional rate is still weak evidence:** HO7-3 has only 3,299 identifiable runs.
- **Selective attribution still breaks H1,** as before: three of the five reported rows are above the limit in every arm (up to 6.9%).

**What it does not show.**
- It uses the grid's seeds, so it is evidence that the two procedures agree, not new evidence of the error rates.
- It does not run `prepare.py`; the parity test covers that link, in 1,800 replications.
- It is not a new grid. The v0.6 and v0.7 grid files say, after their pass rules, that any further change needs a new grid file and new seeds, and each failed grid was followed by one. The v0.8 file does not repeat that rule and does not say what happens when a procedure changes after a grid has passed. The critic does not insist on a new grid.
- It does not validate the conditioning limit, because no design came near it.

**Two corrections to the rule file,** which is left as committed before the run:
- It calls "a changed procedure needs a new grid" the grid's own rule. That is the rule of the earlier grids, not a sentence in the v0.8 file. No criterion depends on it.
- It says that `confirmatory.h1_estimate` is compared on the first 200 replications of every row. The comparison is skipped where the gate fails, so it covered 7,375 of those 8,200 replications: only 3 in HO7-3 and 61 in H1-1. All agree.

`diag_v08_solver.log` was made before the scaling was changed for finding 5. The bridging check uses the changed version.

## Findings the critic calls partly resolved

- **4 (H1 solver):** answered by the check above.
- **8 (old n = 0 rule in code):** the frozen simulator is not edited. The bridging script fails a rate with no runs, and §6.6 now requires any later grid to do so in its own code.
- **9 (strength of the lock result):** the status lines are reworded.
- **14 (independence):** a limitation that remains.

## Tests

- **29 rule tests pass.** No test was added; two were extended, and both fail on the code the critic reviewed.
- **The parity test passes:** 1,800 of 1,800 simulated replications give the same outcomes, estimates and exclusion counts. It now also checks that a changed software version is reported. Its scenarios run in parallel, with the same draws.

## What stays open

- **Review of these changes.** Only the author has run the check and the tests.
- **Independent reproduction** of the full grid, the parity test and the diagnostics.
- **H1's asymmetry and its dependence on unbiased attribution.**
- **Before the lock:** the secondary-series calibration and snapshots, the developer cohort at L, and the observer's approval (§10), which must accept the narrower objective explicitly.

## Observer decision needed

**Accept the bridging check instead of a new H1 grid?** The author recommends accepting it. The solver gives identical outcomes and the limit is never reached, so a new H1 grid would test the same decisions on new random draws. The reason to run one anyway is the project's practice so far: every earlier change of procedure got a new grid with new seeds, and only a new grid gives fresh evidence of the error rates. It would need a new simulator version with the current H1 code, a new grid file and new seeds. If the observer accepts the check, that is recorded as an exception to that practice.

**Observer's decision (2026-12-23): "Run a new simulation".** The check is not used in place of a grid. A new H1 grid, v0.8.1, was committed ([plan](../02-model/LOCK_GRID_H1_v0.8.1.md), `cf441c8`; code, `198d116`) and then run once. **It is met:** all 36 tested rows pass, at 72 full-size rates, the highest 1.90% ([results](../02-model/lock_h1_v081_results.md); pre-registration §6.6). It runs the registered H1 code, not a copy. Three of the five reported selective-attribution rows remain above the limit, and no row was new or held out. The observer then approved the author's choices in the plan, including counting this grid for H1 together with the v0.8 grid for Q1. The critic has not reviewed this grid.

---

```
Author-Model: Claude Opus 5.6
Vendor: Anthropic
Session-Log: logs/sessions/2026-12-20-session-003.md
Human-Edits: none
```
