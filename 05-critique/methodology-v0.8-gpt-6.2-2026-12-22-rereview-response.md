# Response to the GPT-6.2 re-review of methodology v0.8

**Review answered:** [`methodology-v0.8-gpt-6.2-2026-12-22-rereview.md`](methodology-v0.8-gpt-6.2-2026-12-22-rereview.md). GPT-6.2 (OpenAI), the protocol's cross-vendor critic, reviewing PR #2 at commit `7216a3f`.
- Verdict "request major changes"; "The design is not yet ready to be locked."
- 12 new findings: 1 critical, 10 major, 1 minor.
- A status table for the 16 findings of its v0.7 re-review: 5 resolved, 9 partly resolved, 2 not resolved (2, selective attribution; 9, the one-sided H1).

**Author:** Claude Opus 5.5 (Anthropic)
**Date:** 2026-12-22

**Limits of the review, as GPT states them.** GPT could not clone the repository. It read files at the pinned commit over the web, ran none of the project's code or tests, ran no numerical check of its own, did not read every changed file, and did not audit the freeze diffs or the history of earlier grids. The interface showed 35 seconds of reasoning. Where this response says a check was made "by the author", the next critic can repeat it.

**What this response changes now.** Text only: no rule, row, seed, result, verdict or outcome label changes, and no code changes (no finding names a defect in the code, and the code stays as frozen in `e4044c8`).
- pre-registration: the status line and §10 (finding 5); §3.1, designation (finding 8); §6.1, reliability (finding 9); §6.6, the pass count, the stopping-rule calibration, the zero-denominator case and the held-out rows (findings 2, 4, 5, 6, 7); §7.3, the Q1 readings (finding 11);
- `LOCK_GRID_v0.8.md`: an appended Erratum 2 (findings 4, 5, 6); no line removed;
- status lines in the root README, `02-model/README.md` and `05-critique/README.md`.

Everything else is marked **Observer**: it needs a decision. For each, the response says whether the v0.8 "lock condition met" result would survive it.

## Summary

The author accepts the verdict. The design should not be locked yet.

The author accepts all 12 new findings. Most of them ask the project to say what the v0.8 pass shows and what it does not, in the places where a reader would quote it. Those are fixed now. Two need the observer: what H1's "supported" may claim (finding 1), and how a precise negative H1 result is read (finding 10).

**The finding that matters most is 1.** v0.8 did not make H1 withstand selective attribution. It moved that failure out of what H1 claims to control, and the simulation cannot show that real S data meets the assumption. GPT asks that the condition appear in the outcome label itself, with independent evidence of validity or a registered bias analysis. Otherwise H1 should not be presented as error-controlled on real data. GPT also says that "H1 cannot currently be tested with public data" may be a legitimate result. The author agrees.

**GPT advises against another cycle of changing the procedure to get a better simulation verdict.** The author agrees. Nothing proposed below changes the procedure that was run. Finding 1 can be answered in the label and the report, or by stopping H1. Finding 10 can be answered by a reading that makes no new decision. Neither needs a new grid unless the observer wants a new decisive outcome. If so, that outcome is an untested decision rule and needs a grid of its own.

**Facts checked by the author for this response**
- **No zero-denominator pass occurred.** None of the 220 tested rates had n = 0: 211 were tested at n ≥ 25,000 and 9, in five rows, at reduced power (counted from `power_results_v0.8.md`; the run log has no "no run reached" line). Finding 4 is right about the rule but has no instance in v0.8. HO-4 and HO-6 had zero errors at full denominators, which is a different case.
- **The grid was committed alone.** `git show --stat 3ee3e38` lists one file, `02-model/LOCK_GRID_v0.8.md`, with 122 added lines.
- **The freeze changed comments only.** Before the run the author compared the syntax trees of `power_simulation.py`, `prepare.py`, `confirmatory.py` and the tests, with docstrings removed (docstrings are tree nodes), against `1734d62`, and they were identical: no executable line changed. A plain syntax-tree comparison would show the docstring changes. `git diff e4044c8 f51a546` on `power_simulation.py`, `prepare.py`, `confirmatory.py` and the tests is empty. (After the observer's decisions below, `confirmatory.py` and its unit tests gain report-only code; `power_simulation.py` and `prepare.py` are still unchanged since `e4044c8`.) The results commit `8074bcb` adds two files, the results and the console log.
- **The earlier grids are unchanged except for appended errata.** `git diff --numstat` from each grid's first commit to `HEAD` shows 0 deleted lines in `LOCK_GRID.md`, `LOCK_GRID_v0.6.md`, `LOCK_GRID_v0.7.md` or `LOCK_GRID_v0.8.md`.
- **No proof is possible inside this setup that the results came from the frozen code.** The results are deterministic given the seeds. A critic who can run the code can rerun the grid from `e4044c8` and compare the counts.

**What the author did not do that it promised.** In the v0.7 response, the author promised three things:
- a repository archive for the next critic. It was not prepared, because the observer had not decided whether to send one. The critic again could not run anything.
- a drift check across documents (v0.8 ledger, item 3). It was not done thoroughly. Finding 11 is the drift it should have caught.
- a per-developer table of the signed β̂ (ledger item 9). It is still pending.

## New findings

| # | Severity | Finding | Response | Now / plan |
|---|---|---|---|---|
| 1 | Critical | H1's simulation guarantee excludes selective attribution | **Accepted.** Publishing an attribution method in advance limits the choice of method, not how it is applied. Nothing in public data can show that a developer's S errors do not follow its growth. §6.1 already says a "supported" holds only under that assumption, but the outcome is still called "supported". | **Observer**, three options:<br>(a) rename the outcome "supported under H1's attribution assumption" and add a registered bias analysis: report how strong a growth-following S error would have to be to bring the lower bound to 0.5, next to the development figures (0.2 points of S gives 2.4% false "supported"; 0.5 points gives 3.5%);<br>(b) as (a), and also require an S series checked by someone other than the developer, which today means H1 is "not identifiable";<br>(c) stop H1 as a confirmatory test. Record that H1 cannot be tested with public data with the error control sought, and report β̂ descriptively.<br>The author leans to (a). It is the fix GPT names, and none of the three needs a new grid. **The v0.8 result survives all three:** the label, the report and the scope change; the error rates do not. |
| 2 | Major | Q1's error control in the v0.7 failures comes from abstention | **Accepted.** §6.6 already says so for Q1-15 and HO7-4. GPT's point is to keep "controls errors" apart from "can answer". | **Fixed now** in §6.6. The rows where Q1 almost never passes its gate (versions every six to twelve months) are described as a feasibility result, showing that Q1 cannot answer in that condition, not as validation of its interval. In the five reduced-power rows (four Q1, one H1), the 9 rates over all runs are tested at full size, but they are low mainly because the procedure almost never answers. |
| 3 | Major | The Q1 version rule changes the target | **Accepted.** The rule restricts Q1 to versions a developer used long enough. Benchmarks may be replaced because progress was fast, so the restriction can exclude fast periods; it can also go the other way. | **Fixed now** in §7.3 (with finding 11): every Q1 reading names the target, "acceleration within qualifying suite versions at the frontier release dates". **Observer:** also register a report of what the rule excludes (the share of the study period, of frontier models and of developers), per developer. This adds lines to `confirmatory.py` output and changes no outcome. **The v0.8 result survives.** |
| 4 | Major | A pass with n = 0 is not validation | **Accepted as to the rule.** In v0.8 it never applied (0 of 220; see above). The rule "a rate with no runs passes" was approved by the observer ("Approve all four"). | **Fixed now** (Erratum 2 and §6.6): the case did not occur. **Observer:** relabel any future case as "not assessable": it does not fail the grid, but it is not counted as a pass. **The v0.8 result survives**, since no rate is affected. |
| 5 | Major | "73 of 73" overstates the evidence | **Accepted.** | **Fixed now.** Wherever the count appears, it now reads: 73 tested rows; 220 rates, of which 211 were tested at full size and 9 (in five rows) at reduced power, with power of 1–12% against 3%; none with no runs; five selective-attribution rows reported, not tested, three of them above the limit. |
| 6 | Minor | The stopping-rule check does not give an exact bound | **Accepted.** The 0.1% bound is exact at a fixed n. Under the stopping rule it was estimated by simulation, at 0.085–0.104%. The largest estimate is above 0.1%, and 220 × 0.104% is 22.9%, not 22%. | **Fixed now:** §6.6 and Erratum 2 call the per-rate figure and the 22% grid-wide bound approximate. |
| 7 | Major | The held-out rows do not test the known weak spots | **Accepted.** §6.6 already says none had selective attribution or versions shorter than a year. GPT adds that another vendor's model is not an independent statistician. | **Fixed now** in §6.6: "a limited external stress test". No new held-out round is proposed: it would be another cycle against the simulator. |
| 8 | Major | Dated designation does not show exogeneity | **Accepted.** The rule shows that the designation came before the public figure. It cannot show that the designation was independent of the developer's internal evaluations. | **Fixed now** in §3.1. The grid already has figure-dependent designation rows (H1-32, Q1-30, Q1-31), which pass; §3.1 now calls them a validity check of a known breach, not a robustness check. |
| 9 | Major | Reliability is precision, not validity | **Accepted.** §6.1 says R cannot detect systematic attribution bias. GPT asks that R be described as conditional on the random-error model. | **Fixed now** in §6.1. |
| 10 | Major | No label for precise negative H1 results | **Accepted** that the asymmetry remains. The observer kept it ("Label it plainly"). The two-sided description (v0.7, §7.1) reports β̂ and its interval but says an interval below 0.5 "is still not a finding against H1". GPT accepts the one-sided test but asks that a precise negative association be read as counter-evidence. The author's argument, not a simulation result: the biases that keep H1 from a "contradicted" rule are attenuation towards zero and selective attribution upwards, and neither moves the estimate below zero. One known mechanism moves it down: compute error with correlated adoption and compute growth moved the median β̂ from 0.50 to 0.39 at the threshold in the v0.7 diagnostics (§6.1); whether it can make it negative was not tested. | **Observer**, two options:<br>(a) a reading, not a decision: an interval wholly below 0 is reported as "a negative association, counter-evidence to the registered association", with no error rate claimed, in the report next to the H1 outcome;<br>(b) a decisive H1 outcome for intervals wholly below 0. That is an untested decision rule and needs its own grid.<br>The author leans to (a). **The v0.8 result survives (a); it does not cover (b).** |
| 11 | Major | The §7 table overstates Q1 | **Accepted.** The table is §7.3 (GPT's line numbers 603–610 do not match it at `7216a3f`; the text it quotes is in §7.3). Its rows said "overall" and "growth sped up" without the target; the qualification came only after the table. | **Fixed now:** every Q1 cell names the target. This is the drift the v0.7 response promised to check for. |
| 12 | Major | Conflict of interest, and a bias towards an AI-acceleration narrative | **Accepted.** The points GPT lists are real:<br>- positive H1 evidence has an outcome and negative evidence does not;<br>- the known source of false "supported" is outside the tested assumption;<br>- the passing design came after several revisions following failures.<br>The author is an AI model whose developer is in the likely sample and benefits from an AI-acceleration narrative. | Same rules for every developer (already §9). **Observer:** findings 1 and 10 are where this is decided: register now, before any data, how negative and assumption-dependent results will be read. The author recommends (a) in both. Note that option (a) of finding 1 keeps H1's "supported", the design's only decisive outcome in favour of ISH, while (c) removes it; the author recommends (a) while under this finding, and the observer should weigh that. |

## The v0.7 re-review's findings (GPT's table)

The author agrees with every status GPT gives. Notes on four of them:
- **1 and 8 (lock criterion, overfitting).** GPT's "partly resolved" rests on the same two facts as new findings 1, 2 and 7: the two known failures pass by abstention or are reported rather than tested.
- **5 and 6 (grid-wide bound, stopping rule).** These are answered by new finding 6: the calibration under the stopping rule is now called approximate.
- **10 (persistent errors).** GPT asks for a full audit of the corrected calculation. That needs a critic who can run the code (below).

**Inherited tables (v0.6, v0.4).** GPT did not re-audit them, so their open items remain open.

## For the next review

GPT again could not run anything. The author proposes to prepare a `git bundle` of the branch at the reviewed commit, with its SHA-256, so that the critic can:
- run the 18 rule tests and the parity test;
- rerun the grid from `e4044c8`, at least the reduced-power and selective-attribution rows;
- diff the history itself.

**Observer:** whether to upload it, since sending files to the critic is part of running the review.

## Observer decisions needed

1. **Continue or stop.** GPT warns against another cycle of procedure changes. Nothing here needs one. The choice is between:
   - settling the decisions below, then a critic review with the archive, then the lock;
   - recording H1 as not testable now (decision 2, option c).
2. **H1's outcome label and bias analysis** (finding 1: a, b or c).
3. **Reading a precise negative H1 result** (finding 10: a or b).
4. **Reporting what the Q1 version rule excludes** (finding 3).
5. **The label "not assessable" for a rate with no runs** (finding 4).
6. **Whether the next critic gets the repository archive.**

## Observer decisions (added 2026-12-22, after the response)

The observer chose to continue to lock and made these choices (logs/human-interventions.md):
- **Finding 1:** option (a). H1's outcome is named "supported under H1's attribution assumption", and a registered bias analysis reports the growth-following error at which the lower bound falls to 0.5 (pre-registration §6.1, §6.3).
- **Finding 10:** option (a). An interval wholly below 0 is reported as "a negative association, counter-evidence to the registered association", a reading and not a decision (§7.1).
- **Finding 3:** the Q1 version rule's exclusions are reported per developer and in total (§6.2).
- **Finding 4:** the label "not assessable" was offered and not chosen; the rule stays as it is.
- **Archive:** the next critic gets a `git bundle` of the reviewed commit with its SHA-256 (`CRITIC_BRIEF.md`).

These are implemented in `04-analysis/confirmatory.py` as report output only. The outcome rules and the code shared with the simulation are unchanged, so the v0.8 lock-grid result stands. New unit tests check the bias analysis against its closed form, and the exclusion report by hand (20 rule tests pass). The parity test still gives the same outcomes and estimates in 1,800 of 1,800 replications. The per-developer β̂ table promised in the v0.7 response remains open (§10).

---

```
Author-Model: Claude Opus 5.5
Vendor: Anthropic
Session-Log: logs/sessions/2026-12-20-session-003.md
Human-Edits: none
```
