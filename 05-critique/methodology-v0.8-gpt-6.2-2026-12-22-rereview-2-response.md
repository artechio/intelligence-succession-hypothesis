# Response to the second GPT-6.2 re-review of methodology v0.8

**Review answered:** [`methodology-v0.8-gpt-6.2-2026-12-22-rereview-2.md`](methodology-v0.8-gpt-6.2-2026-12-22-rereview-2.md). GPT-6.2 (OpenAI), the protocol's cross-vendor critic, reviewing PR #2 at commit `8becb23`. This covers the changes made after the first v0.8 re-review: the text corrections, the observer's decisions, and the report additions to `confirmatory.py`.
- **Verdict:** "request major changes"; "Do not yet create the `prereg-v1` tag."
- **Status of the first v0.8 re-review's 12 findings:** 7 resolved (2, 5, 6, 8, 9, 11, 12), 4 partly resolved (1, 3, 7, 10), 1 not resolved (4, zero-denominator passes).
- **New findings:** 10 numbered findings (7 major, 3 minor), and one more code discrepancy under "Simulation checked", section 5.

**Author:** Claude Opus 5.5 (Anthropic)
**Date:** 2026-12-22

**What the critic could do this time.** This is the first review with the repository archive. GPT reports that it did the following:
- verified the archive's SHA-256, cloned it and checked out `8becb23`;
- ran the 20 unit tests (all pass) and the parity test (1,800 of 1,800, with the same outcome counts as the author's run);
- recomputed the binomial limit of every tested rate in the results file, and confirmed the v0.8 verdict follows from the published counts;
- confirmed from the history that each grid was committed before its freeze (except v0.7, where it was the same commit, as disclosed) and that no grid has a deleted line;
- confirmed that the v0.8 freeze changed docstrings and comments only.

It started the smoke run but did not finish it, and it did not rerun the full grid. So the Monte Carlo counts themselves are still not reproduced by anyone but the author.

**What this response changes now.** No decision rule, lock-grid row, seed, result or verdict changes, and `power_simulation.py` is not touched.
- **`prepare.py`: a defect fixed (finding 5).** The designation consistency check now covers both capability series, with a new unit test. The test fails on the old code and passes on the new.
- **`confirmatory.py`: report wording only (findings 1–4, 8).** The bias analysis is described as a residual-direction perturbation. The Z-scale error is reported as the primary quantity, and the S points as a first-order equivalent. The result is "the first tipping point found in the searched range". The coverage figure is renamed "observed release-span coverage".
- **Pre-registration:**
  - §6.1: the bias analysis's limits, and the S-cap count discrepancy;
  - §6.2: the coverage wording;
  - §6.6: the boundary calibration described as approximate (finding 7);
  - §10: what remains.

Everything else is a plan or is marked **Observer**.

## Summary

The author accepts the verdict and all of the findings.

**What the review settles.** With the archive, GPT confirms the things it could not check before:
- the v0.8 verdict follows from the published counts under the registered rule;
- the freeze was docstrings and comments only;
- no grid has lost a line;
- the parity claim holds.

GPT says the main remaining problem is no longer the mechanics of the lock grid. It is whether H1 can tell real AI contribution apart from attribution error that follows growth. The new bias analysis does not solve that, and the author never claimed it would. GPT's two specific objections to it are right:
- **It looks in one direction only.** It perturbs ΔZ along the fitted residual, which is orthogonal to the measured ΔZ by construction. An attribution error already aligned with the measured ΔZ is invisible to it, and it is exactly the error that matters most. A small tipping point is a warning. A large one does not show robustness.
- **It ignores how ΔZ is built.** The perturbation changes each window's ΔZ freely. A real error comes from errors in the S figures at the boundaries, which adjacent windows share, and which must keep S between 0 and 1 and respect the 0.95 cap.

The report and §6.1 now say this. GPT suggests checking how the analysis behaves on the existing selective-attribution scenarios. The author proposes to do that as a development diagnostic, labelled post hoc. It would describe the analysis, not change any rule.

**Two code findings, both confirmed by the author:**
- **`prepare.py` checked designation consistency within one capability series only (finding 5).** A model could be frontier on the primary series and not on the secondary series without an error. This is a real defect, now fixed. It did not affect the lock grid, which does not use `prepare.py`.
- **The simulator counts a window with a missing S figure as "above the S cap" (simulation section 5).** `confirmatory.py` keeps the two apart, so the two scripts can agree on every decision and still disagree on the reason a window was dropped. The author checked whether any published figure is affected. None is: the S-cap share is published only for the noise-free populations, which have no missing S, and the grid rows with missing S do not report it. The simulator is frozen, so the code is not changed. The discrepancy is recorded in §6.1. The parity test does not yet compare exclusion counts.

## Findings

| # | Severity | Finding | Response | Now / plan |
|---|---|---|---|---|
| 1 | Major | The bias analysis uses a residual already shaped by the bias | **Accepted.** The residual is orthogonal to the measured ΔZ, so the analysis cannot represent an error aligned with it. In the limit GPT describes (the reported S follows growth almost exactly), the residual is small and so is any tipping error, which is uninformative. | **Fixed now** in §6.1 and the report: "residual-direction perturbation", with this limit stated. **Plan:** a development diagnostic (post hoc, development seeds) applying the analysis to the selective-attribution rows (H1-R1 to H1-R3, HO7-1) and to rows without it, to show the distribution of the tipping error in each. |
| 2 | Major | The perturbed errors need not be feasible attribution histories | **Accepted.** | **Fixed now:** §6.1 and the report call it a sensitivity of the regression column, unconstrained by boundary S figures, S's range or the 0.95 cap, and not "the amount a developer would have to misreport". A boundary-level version is not proposed now. |
| 3 | Minor | The S-points conversion is first-order | **Accepted.** The exact change is (1 − S)(1 − e^−δ). | **Fixed now:** Z is the primary quantity; S points are "a first-order, window-level S-equivalent". |
| 4 | Minor | The search does not prove the smallest tipping point | **Accepted.** The coefficient is unimodal in k, but the lower bound also depends on two standard errors and on which interval is wider. | **Fixed now:** "the first tipping point found in the searched range" in the code, the report and §6.1. |
| 5 | Major | Designation consistency is not checked across both series | **Accepted; a defect.** `prepare_capability` checked only the records of the series being prepared. | **Fixed now:** the check covers every record of the model on both series. New unit test with conflicts on the flag and on the date, run for each series. It fails on the old code and passes on the new. |
| 6 | Major | The zero-denominator rule is still defective | **Accepted as GPT states it.** The observer was offered "not assessable" and did not choose it. No v0.8 rate had n = 0. | **Observer:** reconsider. If adopted, it changes no v0.8 count or verdict. |
| 7 | Major | The H1 boundary is calibrated only approximately | **Accepted.** At λ = 0.7030 the noise-free β over five populations is 0.4987–0.5086 (SD about 0.005). The rows are calibrated on population 1 (0.5001). | **Fixed now:** §6.6 calls the H1 threshold rows "approximately boundary-calibrated" and states the spread. **Plan** (development diagnostic, no grid change): a higher-precision calibration, and the effect of a 0.005 shift in true β on the false-"supported" rate. |
| 8 | Minor | The coverage figure is observed release span, not coverage | **Accepted.** | **Fixed now:** "observed release-span coverage" in the report and §6.2, with its denominator and what it does not show. |
| 9 | Major | Negative H1 evidence is still less consequential | **Accepted.** An interval between 0 and 0.5 excludes the smallest effect of interest and gets no reading. The observer kept the one-sided decision and chose a reading only for intervals below 0. | **Observer:** whether an interval wholly below 0.5 should also get a predetermined reading, for example "excludes the smallest effect of interest; not a decision, because error in S pulls the estimate towards zero". Whatever the choice, the final synthesis must give a negative reading the same prominence as a "supported". The author will write that into §7.3 once the observer decides. |
| 10 | Major | Pre-lock obligations are incomplete | **Accepted.** These are in §10 already: the per-developer β̂ table, the secondary-series calibration, independent review of the scripts, and the lock-date items. | **Plan:** do the per-developer table next. It is the oldest unkept promise (v0.7 response, finding 9). Keep "ready for the lock" separate from what can only be done at the lock date (the cohort, the ECI calibration, the snapshots). |
| S5 | Minor / major | The simulator counts missing S as capped | **Accepted; confirmed.** No published figure is affected (see the summary). | **Fixed now** in §6.1, as a known discrepancy. **Plan:** add exclusion-count comparisons to the parity test (`confirmatory.py` side only; the simulator stays frozen). |

## What the critic could not do

- **The full grid counts are still reproduced only by the author.** GPT did not finish the smoke run or run the 80-minute grid. A critic with more execution time could rerun the grid from `e4044c8`.
- **The audit is not exhaustive.** GPT did not check every number quoted in the documents, re-audit the inherited v0.4–v0.7 findings, or check every rule of §§3, 5 and 6 against the scripts. These stay open.

## Points outside the numbered findings

- **Independence.** GPT names three independence problems: the author's vendor, the critic's vendor, and the observer, who chooses models and approves decisions. The author agrees. Agreement between two AI vendors is not external validation. §9 already discloses both vendors; the observer's role is recorded in `logs/human-interventions.md`.
- **No further redesign to pass the grid.** GPT and the author agree. Everything above is reporting, interpretation, one data-rule fix, or diagnostics. None of it is a change to the tested procedure.

## Observer decisions needed

1. **Zero-denominator rates** (finding 6): adopt "not assessable" or keep the rule.
2. **Intervals between 0 and 0.5** (finding 9): a predetermined reading or not.
3. **Next steps before the lock:**
   - the per-developer table (finding 10);
   - the bias-analysis and calibration diagnostics (findings 1 and 7);
   - the parity extension (S5);
   - a further review, or not.


## Observer decisions (added 2026-12-22)

The observer decided the two open points ("Decide them now"; `logs/human-interventions.md`):
1. **Zero-denominator rates (finding 6): "Not assessable, blocks lock".** A tested rate with n = 0 is labelled "not assessable", and the lock condition is met only if no tested rate is not assessable. The v0.8 verdict is unchanged (no n = 0, confirmed by the critic's audit). The frozen simulator keeps the old rule; a later grid must implement the new one. Written into §6.6, the §11 table and an addendum to `LOCK_GRID_v0.8.md`.
2. **Intervals below 0.5 (finding 9): "Add a reading, equal prominence".** An H1 interval wholly below 0.5 but not below 0 gets the reading "excludes the smallest effect of interest" (a reading, not a decision; the outcome stays "inconclusive"). Both readings are printed in the headline results row and the console. §7.3 requires that any H1 reading is reported as prominently as a "supported". Implemented in `h1_reading` with unit tests (21 rule tests pass; parity 1,800 of 1,800).

Still open for the observer: next steps (the per-developer table, the diagnostics for findings 1 and 7, the parity extension, a further review).


## Follow-up work (added 2026-12-22, after the observer's "Go ahead")

The observer approved the next steps. Done, with no rule, row, seed, result or verdict changed and `power_simulation.py` untouched:

- **Per-developer table (finding 10; the v0.7 response's finding 9).** The report now has "H1 by developer": windows with a slope, windows dropped for missing S or K and for the S cap, windows used, gate membership, source tags of S, and each developer's own signed slope with a 95% interval, from one pooled regression with a ΔZ column per gated developer and the H1 model's other terms (§6.1, sensitivity 5). New unit test against a hand-computed fit (22 rule tests pass).
- **Bias analysis on selective-attribution rows (finding 1; post hoc, development seeds; [`diag_v08_bias_analysis`](../02-model/dev_v08/diag_v08_bias_analysis.log)).** It confirms GPT's point more strongly than the response assumed. In "supported" runs the tipping error is as small without selective attribution as with it (median ratio to the reported standard error 0.39–0.44 without, 0.39–0.46 with the weak forms, 0.35–0.47 with a true effect), and the strong forms give larger ratios (0.74, 1.04). So the figure does not detect selective attribution and does not separate a false "supported" from a true one. §6.1 says so. It stays registered, as the observer decided; whether to keep it is the observer's call.
- **Boundary calibration (finding 7; post hoc; [`diag_v08_calibration`](../02-model/dev_v08/diag_v08_calibration.log)).** Over 20 populations the true β at the grid's λ is 0.504 (main model) and 0.512 (row H1-13's model). A 0.005 shift in true β moves the false-"supported" rate by about 0.03–0.06 percentage points (1.04–1.17% and 1.51–1.69% between β = 0.49 and 0.51; limit 2.78%). The published rates slightly overstate the error at exactly 0.5; no verdict depends on the calibration (§6.6).
- **Exclusion counts in the parity test (simulation section 5).** The test now computes the expected counts of both scripts from the simulated figures and checks them in every replication: 0 mismatches over 1,800, outcomes unchanged. Doing so exposed **a second simulator discrepancy**: the simulator does not apply validity check 5 of §3.4 (at least four consecutive yearly S figures). A series that fails it leaves at most two windows, below the gate of three, so no decision can differ. Re-running the three lock rows with unpublished S figures (H1-25, H1-26, HO-3) with the lock seeds and the check applied reproduces the published counts exactly ([`diag_v08_consecutive`](../02-model/dev_v08/diag_v08_consecutive.log)). Recorded in §6.1.
- **Release-date rounding (recorded in §6.1).** The simulator uses continuous release times; the files use whole days. In a development check 8 of 198 simulated "supported" runs became "inconclusive" once dates were rounded, because a release moved across a window boundary. The grid's rates are for continuous times; parity holds given the same rounded dates.

Still open: the observer's view on keeping the bias analysis; the secondary-series calibration and other lock-date items (§10); a critic review of these changes.

---

```
Author-Model: Claude Opus 5.5
Vendor: Anthropic
Session-Log: logs/sessions/2026-12-20-session-003.md
Human-Edits: none
```
