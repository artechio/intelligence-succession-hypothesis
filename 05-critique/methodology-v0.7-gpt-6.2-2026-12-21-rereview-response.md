# Response to the GPT-6.2 re-review of methodology v0.7

**Review answered:** [`methodology-v0.7-gpt-6.2-2026-12-21-rereview.md`](methodology-v0.7-gpt-6.2-2026-12-21-rereview.md). GPT-6.2 (OpenAI), the protocol's cross-vendor critic, reviewing PR #2 at commit `39db7ce`.
- Verdict "request major changes".
- 16 new findings: 1 critical, 9 major, 6 minor (finding 15 is marked "Major — procedural lock blocker").
- A status table for the 8 new findings of its v0.6 re-review, and one for the 26 findings of its v0.4 re-review.

**Author:** Claude Opus 5.5 (Anthropic)
**Date:** 2026-12-21

**Limits of the review, as GPT states them.** GPT could not clone the repository. It read files at the pinned commit over the web and ran its own Python checks of the pass rule. It ran none of the project's code or tests, and did not read every changed file line by line. Where this response says a check was made "by the author", the next critic can repeat it.

**What this response changes now** (errata: no rule, row, seed, result or verdict changes):
- pre-registration: the grid-wide bound (findings 5 and 16), the commit order of the grid and the frozen code (simulation section 4), the reliability text (finding 10), the incentives text in §9 (finding 12);
- model page: the missing λ·g_H term (finding 11);
- `LOCK_GRID_v0.7.md`: an appended Erratum 1 on the same two points; no line removed;
- `prepare.py`: the designation check now covers every record of a model, as its comment and the schema say, with a new unit test (finding 13);
- version strings in `prepare.py`, `confirmatory.py` and `SCHEMA.md` (finding 14).

Everything else below is a **plan for v0.8**, if the observer chooses to make one. Items that need the observer's decision are marked **Observer**.

## Summary

The author accepts the verdict. v0.7 cannot be locked: its own lock condition failed, as the pre-registration says.

The author accepts all 16 findings. Five of them correct errors the author made (5, 10, 11, 14, 16), and a sixth is a gap between a code comment and the code (13). These are fixed now. The rest are plans or decisions.

**The finding that matters most is 2, with HO-1 behind it.** H1 depends on developers reporting how much of their research AI did. If they credit AI more after good years, a precise report can still be biased upward, and no reliability figure will show it. HO-1 shows this in the simulation at the threshold: a false "supported" in 4.1% of runs. This is not a matter of more runs or a better interval. **It may mean that H1, as designed, cannot be protected using developers' own figures.** GPT says that if so, this limit is itself a finding, and that the criteria should not be relaxed to reach a lockable version. The author agrees with both.

**Two findings are about the lock procedure, not the design.**
- **The cap rule (4, 15).** GPT's example is right: the rule as written lets a procedure pass while it is wrong in half the rare runs that reach an answer. The 99.9% binomial quantile already controls chance failures at any denominator; the 25,000 floor was only there for power. So a smaller denominator can still be tested, with its lower power stated.
- **The stopping rule (6).** Each row stops when its conditional denominators pass 25,000, so the number of runs is random. The author has an argument that the conditional rates are tested exactly and that the effect on the rates over all runs is small, but has not computed it. It should be computed, not argued.

**One finding is about the whole series of versions (8).** Three grids have failed, and each version was revised after seeing the last failure. Fresh seeds do not stop the method from fitting the simulator. GPT asks for a final set of test scenarios written by someone other than the author, by a different vendor if possible. The author recommends this.

## New findings

| # | Severity | Finding | Response | Plan |
|---|---|---|---|---|
| 1 | Critical | v0.7 fails its own acceptance criterion (HO-1, Q1-15, HO-4) | **Accepted.** The failed grid, its results and its console log stay unchanged (`c627128`). | No waiver. Any revised procedure gets a new grid, new seeds and new scenarios, and the failed rows are kept as rows in it. Diagnosis runs, if any, use development seeds and are labelled post hoc. |
| 2 | Major | Selective attribution is a validity problem that precision cannot screen | **Accepted.** GPT's derivation is the standard one: an error correlated with the outcome adds a·σ²_ε to the numerator. §7.1 already says reliability does not screen it, and v0.7 added that a "supported" from self-reported S is not protected. GPT's point is that disclosure is not a remedy. | **Observer**, three options: (a) require S series whose attribution is fixed before the outcome is known (e.g. task-level logs, or a method published before the period), and treat self-reports as not eligible for H1; (b) keep self-reports, add a grid of outcome-dependent attribution at the threshold, and accept that H1 may then fail its grid, i.e. be dropped from the confirmatory analysis; (c) drop H1 from the confirmatory analysis now and keep it as a description. The author leans to (a), with (c) as the fallback if (a) leaves no eligible data. |
| 3 | Major | The release-date Q1 target fixes Q1-18 partly by changing the question | **Accepted.** The observer chose the release-date target after the diagnostics, and this was disclosed. GPT adds a risk not tested: release dates may respond to capability (a developer releases when a model is good), which would make the release-date target and the process differ systematically. | Add grid rows in which release timing depends on recent capability growth. Report three things separately in every Q1 report: release-date g, whole-period g, and any statement about the underlying process (which Q1 does not estimate). Check every document for drift between them. |
| 4 | Major | The cap rule exempts conditional rates | **Accepted.** At a 0.4% identification rate and 50% conditional error, the rule passes. The 25,000 floor was set for power at 3%; it is not needed for control of chance failures, which the 99.9% quantile gives at any n. | **Observer.** The author proposes: every rate is tested with the same quantile rule at whatever denominator it reaches; a rate below 25,000 is labelled "tested at reduced power", with its power against 3% stated (about 9% at n = 3,313, where it would still fail a 50% rate with certainty). Under this rule HO-3 passes (62 ≤ 112). This would replace the cap rule in the next grid; it does not change the v0.7 verdict. |
| 5 | Minor | 14.6% is not a proven bound | **Accepted; the author's error.** 1 − 0.999¹⁵⁸ = 14.6% assumes independent rates, and rates in one row share numerators. The general bound is 158 × 0.1% = 15.8%. | **Fixed now:** pre-registration §6.6 and Erratum 1 in the grid. |
| 6 | Major | The random stopping point is not covered by a fixed-n binomial argument | **Accepted as a gap.** The author's argument, not yet checked: the stopping point depends only on which runs reach an analysis, so, given that, the errors among those runs are independent draws, and the **conditional** rates are tested exactly. The rates **over all runs** are not: a row stops when its conditional count first passes 25,000, which tends to happen after a chunk with more analyses than average. The effect should be a slight excess of analyses per run at the stopping point, small in relative terms, but it is in the direction of a false failure, not a false pass. | Compute the chance of a false failure and the power against 3% under the full stopping rule, exactly or by simulation, for identification rates from 1% to 100%, before the next grid is fixed. If it matters, stop on a fixed number of runs per row set in advance. |
| 7 | Major | The simulation does not test the whole data pipeline | **Accepted.** The omissions are listed in §6.6. GPT notes that the parity test already sends simulated raw records through `prepare.py` and `confirmatory.py`, but those records carry the simulator's assumptions. | Extend the simulated records with missing periods, persistent S errors, disclosure that depends on results, irregular release dates and inconsistent designations, and run them end to end through both scripts. These become grid rows where they change the true model or the measurement, and parity tests where they change only the files. |
| 8 | Major | Repeated revisions may adapt the method to the simulator | **Accepted.** Three grids have now failed; each revision was made after seeing a failure. The held-out agent was from the author's vendor, and its rows' feasibility (not their error counts) was seen before the grid was committed. | Keep every failed row of v0.5–v0.7 in the next grid as a regression row. **Observer:** who writes the final held-out set. The author recommends the critic (another vendor) or the observer, written before the method is frozen and committed with a hash before any run, with the author seeing no outcome of it. |
| 9 | Major | H1's one-sided structure still favours an AI-acceleration narrative | **Accepted.** The observer chose to keep the asymmetry and label it ("Label it plainly"). GPT accepts the label as accurate but not as a remedy. Its fix is compatible with that choice. | Every report attaches "supported" to "the registered positive association", never to ISH. The signed β̂ with its interval, source quality and missing data are shown for every developer, in the same table, before the outcome. The observer may still reopen the choice of a one-sided H1 (see finding 2, option c). |
| 10 | Minor | Persistent error does not always mean the reliability figure understates noise | **Accepted; the author's error.** For errors with correlation ρ, the error in a difference has variance 2σ²(1 − ρ). Positive persistence makes differences more reliable than the formula assumes; negative correlation, less. Systematic attribution bias is a separate problem, not noise. | **Fixed now** in §6.1. |
| 11 | Minor | The model page drops λ·g_H from d ln r/dt | **Accepted; the author's error.** Equation (2) has the term; the later line in §2 dropped it. | **Fixed now.** The simulation holds human researchers constant, so no result changes. |
| 12 | Minor | §9 claims a "no acceleration" result would suit every developer | **Accepted.** That assigned one preference to all developers. Developers may gain from slower-looking progress (less regulation) or from faster-looking progress (investors, customers, governments), and Anthropic and OpenAI are in the same position. | **Fixed now** in §9: competing incentives, applied to both vendors. |
| 13 | Major | The designation check in `prepare.py` is narrower than its comment | **Accepted; a defect.** The check ran only on the figures kept after vintage selection, so a conflicting designation on a discarded record, or on a record excluded for a missing value, passed. GPT's second point also stands: agreement between records does not show the designation was made without seeing the figure. | **Fixed now:** every record of the series with a developer in the list must have a 0/1 designation, and all records of a model must agree, before any record is dropped. New unit test, covering a conflict on a later vintage and on a record with a missing value; both cases pass the old code and are rejected by the new. **v0.8:** require the designation's source and date to predate the model's first published figure, and log the check. |
| 14 | Minor | Version strings say v0.6 / v0.5; the results file omits the cap exception | **Accepted.** | **Fixed now** in `prepare.py`, `confirmatory.py` and `SCHEMA.md`. The results file is generated by the frozen `power_simulation.py` and is not edited by hand; its text will state the full pass rule in the next version. |
| 15 | Major (procedural) | The cap rule has no observer approval | **Accepted.** The observer has not ruled on it. It does not change the v0.7 verdict. | **Observer:** rule on it, or on the replacement in finding 4, before the next grid is fixed. |
| 16 | Minor | The pre-registration calls 14.6% a union bound | **Accepted; the author's error.** Same as 5. | **Fixed now.** |

## The v0.6 re-review's findings (GPT's first table)

The author agrees with every status GPT gives. Two notes:
- **Finding 7 (implementation assurance)** stays "partly resolved" because GPT could not run the tests. The author's runs (15 rule tests; 1,460 of 1,460 parity replications) are recorded, but a critic's own run is what would resolve it. See "For the next review" below.
- **Finding 8 (who ran the review)** GPT could not establish. The answer is in the provenance header of the review: the author ran it, at the observer's request, which is a recorded deviation.

## The v0.4 re-review's findings (GPT's second table)

The author accepts the table. Three items have a specific answer:
- **26 (boundary terminology).** GPT is right in form. Both Q1 decisions use strict inequalities: "supported" if lo > 0.105, "contradicted" if hi < 0.105 (`power_simulation.py`, `confirmatory.py`). The grid's error definitions call "supported" false if the realised g < 0.105 and "contradicted" false if it is ≥ 0.105, so a realised g of exactly 0.105 counts against "contradicted" only. In the simulation that value has probability zero, so no count changes. The next grid will state the threshold case explicitly and symmetrically.
- **22, 23, 25 ("not resolved for certification").** These need a critic who can run the code. No change is proposed until one does.
- **Individual-developer regressions need five windows.** This is already stated: §6.5 item 5 and `SCHEMA.md` say that with four windows it is never estimable and the windows are listed instead.

## Points outside the numbered findings

- **The grid and the frozen code are in one commit** (GPT, simulation section 4). GPT is right. The grid's own status line says "before the code is frozen", and §6.1 of the pre-registration said it was fixed "before the v0.7 code was frozen". In fact `16fc553` both added the grid and froze the code. The simulator was changed in three commits: the procedure and the lock-grid driver in `d385802`, before the held-out rows existed; the yearly correlation option and rows H1-21 to H1-24 in `8998233`; the held-out rows and the cap rule in `16fc553`. **Fixed now** in §6.1 and Erratum 1. *(The first version of Erratum 1 said `16fc553` added the lock-grid driver; a dated correction is appended under it.)* In the next version the grid will be committed alone, before the commit that freezes the code.
- **Immutability of earlier grids.** GPT could not diff them. The author's checks, run for this response: `git diff 16fc553 HEAD -- 02-model/power_simulation.py` is empty; `git diff` of `LOCK_GRID.md` from `4ef157c`, of `LOCK_GRID_v0.6.md` from `d161411` and of `LOCK_GRID_v0.7.md` from `16fc553` to the current commit removes no line in any of the three. The only change to the v0.7 grid is Erratum 1, which adds lines.
- **The H1 boundary value** (GPT, simulation section 3). The main-scenario β at the calibrated λ is 0.50013, computed on a noise-free population of 20,000 developers. GPT asks that the population's own error be stated. It will be, in the next results file.
- **"Run timing" and unrecorded runs.** Git history cannot prove that no other run was made. The session log lists every run the author made. There is no stronger guarantee available inside this setup; the next critic can rerun the grid from the frozen commit and compare counts, which are deterministic given the seed.

## For the next review

GPT asks that the next critic get an archive of the pinned source tree with its history, so that it can run the tests and the grid and diff the history. The author will prepare one (`git bundle` of the branch at the reviewed SHA, with its SHA-256) when the next review is due. **Observer:** whether to send it, since uploading files to the critic is part of running the review.

## Observer decisions needed

1. Whether to make v0.8, or to stop at v0.7 and record that H1 cannot be protected against selective attribution with public self-reports (finding 2 options, and GPT's point that this can itself be a finding).
2. If v0.8: what to do with H1 and self-reported S (finding 2: a, b or c).
3. The cap rule, or its replacement (findings 4 and 15).
4. Who writes the final held-out scenarios (finding 8).
5. Whether the next critic gets the repository archive.

---

```
Author-Model: Claude Opus 5.5
Vendor: Anthropic
Session-Log: logs/sessions/2026-12-20-session-003.md
Human-Edits: none
```
