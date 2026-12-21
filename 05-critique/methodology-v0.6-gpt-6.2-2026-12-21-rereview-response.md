# Response to the GPT-6.2 re-review of methodology v0.6

**Review answered:** [`methodology-v0.6-gpt-6.2-2026-12-21-rereview.md`](methodology-v0.6-gpt-6.2-2026-12-21-rereview.md). GPT-6.2 (OpenAI), the protocol's cross-vendor critic, reviewing PR #2 at commit `a0dfbc4`.
- Verdict "request major changes".
- 8 new findings: 7 major, 1 minor.
- A provisional table on the 26 new findings of its v0.4 re-review.

**Author:** Claude Opus 5.5 (Anthropic)
**Date:** 2026-12-21

**What this response changes now:**
- an appended erratum in [`LOCK_GRID_v0.6.md`](../02-model/LOCK_GRID_v0.6.md) (finding 2);
- the methodology re-review prompt in [`CRITIC_BRIEF.md`](CRITIC_BRIEF.md) is now pinned to a commit and a file list (finding 8).

Everything else below is a **plan for v0.7**. Nothing in the pre-registration, the simulation or the analysis code has changed yet. Several items need a decision by the observer; they are marked **Observer**.

## Summary

The author accepts the verdict. v0.6 cannot be locked: its own lock condition failed (Q1-18), as the pre-registration already said.

The author accepts all eight findings. On one, finding 2, it adds a note on the wording.

**GPT's calculation on finding 2 is correct, and a sentence the author wrote in the v0.6 grid is wrong.** The grid said the confirmation stage "does not let a real excess through". It can only add passes. Exact figures are now in the grid's Erratum 2:
- the stage raises a row's chance of passing by at most about four percentage points, near a true rate of 2.75%;
- in the v0.6 run it changed no verdict.

**The larger problem is the one GPT raises in finding 6: the base pass rule itself.** "2.5% plus two Monte Carlo standard errors" passes a row whose true rate is 2.85% about two times in three. v0.7 should state what excess error rate the grid must catch, and size the runs to catch it.

**Two findings concern the design's purpose, not its arithmetic:**
- H1 can count only for ISH (finding 1);
- the procedure rarely decides (finding 4).

Both were already disclosed in the pre-registration (§1, §2, §7.1). GPT's point is that disclosure is not a remedy. The author agrees. Whether to keep this design and label it plainly, or to change it, is the observer's choice.

**Finding 8 records a promise the author broke.** The response to the v0.4 reviews said the next critic run would get a commit SHA and a file list, and would be run by the observer. Neither happened. The prompt is now fixed. The next review should be run by the observer.

## New findings

| # | Severity | Finding | Response | v0.7 plan |
|---|---|---|---|---|
| 1 | Major | H1 can support ISH but never contradict it; measurement error can also bias a positive result upward | **Accepted.** The asymmetry was the author's choice and is stated in §2 and §7.1. GPT adds a point the author had underweighted: error in the compute control can bias β up as well as down, through the γ·D·V term of its derivation 4. So "supported" also needs protection. Row H1-9 (compute error 2×) tests this for one correlation between ΔZ and Δln K. Other correlations are untested. | (a) Call H1 a **positive-evidence test, not a falsification test**, in its heading, in §2, and in any report. (b) Report the measured association two-sided, as a description, with a label that says it does not test the latent β. (c) Add grid rows for false "supported" with compute error under several correlations between ΔZ and Δln K. **Observer:** keep the asymmetry, or ask for a two-sided H1 on the measured association. |
| 2 | Major | The confirmation stage's justification is wrong | **Accepted.** The calculation is correct; see Erratum 2 in the grid. *Note on wording:* the grid's first sentence is true for a row that has already failed its first run (at 2.85% such a row passes on confirmation 10.6% of the time). The conclusion drawn from it is wrong. | Replace the stage with a rule whose overall operating characteristic is stated and computed (see 6). If any second stage is kept, its pass probability is computed for the whole procedure. |
| 3 | Major | A new seed does not make scenarios chosen after the v0.5 failure independent | **Accepted.** The v0.6 grid marked which rows had been seen in development, and the one failure was in a held-out row. Seed independence was never claimed to be scenario independence, but the grid relied mostly on scenarios the author had seen. | Keep the failed grids unchanged (done). In v0.7, list each change prompted by the v0.6 failure. **Observer:** whether some held-out rows should be specified by someone other than the author (the observer, or the critic in its next review) and committed before the run. The author recommends this. |
| 4 | Major | A conservative procedure need not be informative | **Accepted.** §1 calls v0.6 "a low-information prospective protocol". Q1 with suite changes says "contradicted" in only 5–7% of runs at λ = 0; H1 says "supported" in at most 4.3%. | Separate the three requirements GPT names: validity (the grid), measurement feasibility, informative power. Report each row's decision rates next to its error rates, as now. **Observer:** either set a minimum decision rate for the main scenarios as a lock condition, or label the design a **prospective monitoring protocol** in its title and summary. |
| 5 | Major | The within-version Q1 estimand narrows the question | **Accepted.** An acceleration concentrated at a suite change would be absorbed by that version's scale. | Check every document for wording that drifts back to whole-period acceleration. Keep reporting the whole-period misses (7.9–10.3% in Q1-18) as a separate figure. State in §7 that a Q1 result is about acceleration within suite versions only. |
| 6 | Major | "2.5% + 2 MC SE" is a diagnostic, not a guarantee; small denominators | **Accepted.** At 5,000 runs the rule passes a true 2.85% about 67% of the time, and a true 3.25% about 11%. Rates under 200 runs are untested; at 200 the limit would be 4.71%. In v0.6 no tested rate fell that low: the widest limit used was 3.28%. | State the rule by its operating characteristic. For example: a row whose true rate is at most 2.5% passes with at least 95% probability, and a row whose true rate is at least X fails with at least 95% probability. Choose the replications to meet both. Raise the minimum tested denominator. **Observer:** the value of X. The author suggests 3.5%; at 5,000 runs the current rule already fails a true 3.5% about 98.5% of the time. |
| 7 | Major | The H1 asymmetry may favour AI developers in general | **Accepted.** The asymmetry favours every developer whose AI research share rises, including OpenAI and Anthropic. §9 already applies the same rules to every developer, with a leave-one-out analysis (sensitivity analysis 4). It also notes that a "no acceleration" result would suit every frontier developer. But it does not name H1's one-sidedness as a bias toward the industry. | Add H1's one-sidedness to §9 as a possible bias toward AI developers as a group, not toward one vendor. Report exclusions and missing data **by developer** in the confirmatory report. |
| 8 | Minor | The review was not pinned to a commit | **Accepted; this was the author's error.** The v0.4 response (finding 32, "Open items") promised a commit SHA, a file list and an observer-run review. The author sent the fixed prompt without either and ran it itself. GPT then saw inconsistent cached pages (a raw pre-registration still at v0.4). | **Done:** the methodology re-review prompt now has `<COMMIT SHA>` and `<FILE LIST>`, and tells the critic to read files through SHA-pinned raw URLs, which are not served stale. The next review should be run by the observer. |

## Earlier findings marked "not verified"

GPT marked seven findings from its v0.4 re-review (14, 16, 17, 22–25) as not verified, because it could not clone the repository or run code. That is a limit of access, not a judgement on the code. The author's own evidence is below. It comes from the same vendor and does not replace an independent check.

- **The tests at `a0dfbc4` pass.** The author ran `04-analysis/tests/test_rules.py` (15 tests) and `04-analysis/tests/test_against_simulation.py` on 2026-12-21, and both report PASS.
  - The second checks that `confirmatory.py` agrees with the simulation on every outcome category.
  - It also checks that the manifest rejects changed data and changed code (finding 16).
- **Findings 22–25.** `test_rules.py` has tests for the calendar quarters (`test_calendar`), for entrants (`test_entrants`), and for the same-day frontier in both file orders (`test_capability_cutoffs_and_frontier`). Finding 25, the generation baseline, is a change to the text of §4 and has no test.
- **Request for the next review:** with a pinned SHA, the critic can read the exact files. The author asks it to run both test files if its environment can fetch the repository.

## Q1-18

GPT does not propose a fix for Q1-18, and the author has not chosen one. The failure is a one-sided miss: the upper bound falls below the realised g in 3.16% of pooled runs, against a limit of 2.81%. It occurs when industry shocks and suite changes coincide. The same miss sits at 2.58–2.92% in six passing rows.

The options for v0.7 below are listed, not decided:
- widen the Q1 interval for shared shocks, for example with fewer degrees of freedom or an added variance term, and pay for it in power;
- make Q1 "not identifiable" when suite changes and industry shocks cannot be separated, if a data rule for that can be written in advance;
- accept a one-sided target other than 2.5% for this direction. This would need the observer's approval, because it is the direction in which Q1 can count against ISH.

Whatever is chosen, v0.7 needs a new grid and new seeds, committed before its code is frozen and run, as in v0.5 and v0.6.

## Decisions for the observer

1. **H1:** keep it as a positive-evidence test with the asymmetry stated, or add a two-sided outcome for the measured association (finding 1).
2. **Purpose:** a minimum decision rate as a lock condition, or the label "prospective monitoring protocol" (finding 4).
3. **Pass rule:** the excess error rate X that the grid must catch; 3.5% suggested (finding 6).
4. **Held-out rows:** whether some are written by someone other than the author (finding 3).
5. **Who runs the next review:** the protocol and the v0.4 response say the observer.

## Open items

- **This response has not been reviewed.**
- **No v0.7 change has been made** except the two listed at the top.
