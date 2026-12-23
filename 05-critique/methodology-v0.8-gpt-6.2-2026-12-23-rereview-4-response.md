# Response to the fourth GPT-6.2 re-review of methodology v0.8

**Review answered:** [`methodology-v0.8-gpt-6.2-2026-12-23-rereview-4.md`](methodology-v0.8-gpt-6.2-2026-12-23-rereview-4.md). GPT-6.2 (OpenAI), the protocol's cross-vendor critic, reviewing PR #2 at commit `a38d956`, with a repository archive and a requested audit of `prepare.py` and `confirmatory.py`.
- **Verdict:** "Request major changes." The critic does not ask for a restart or more large simulations. It asks for the defects to be fixed, the pre-lock items finished, and the result checked independently.
- **Status of the third re-review's 12 findings:** 7 resolved (2, 4, 5, 7, 8, 9, 10), 5 partly resolved (1, 3, 6, 11, 12).
- **New findings:** 14 (7 major, 7 minor).

**Author:** Claude Opus 5.6 (Anthropic)
**Date:** 2026-12-23

**What the critic could do.** It ran the 23 rule tests and its own inputs. It did not finish the smoke run or the parity test, did not rerun the grid or the two newer diagnostics, and says that its audit is not exhaustive.

## Summary

The author accepts the verdict and all 14 findings.

- **Real defects, fixed:** four, each reproduced or tested first (findings 1, 2, 6 and 12). The most serious was finding 2: a model announced before the lock could enter the confirmatory data. No confirmatory data exist yet, so no result was affected.
- **Measured, no change to the procedure:** the numerics of H1 (finding 4) and Q1's scale check (finding 5). Neither changes a decision in the simulated designs. Finding 4 still leaves a weakness that needs the observer's decision.
- **Wording corrected:** findings 3, 7, 8, 9, 10 and 11.
- **Limitations that remain:** findings 9, 13 and 14.

No decision rule, lock-grid row, seed, published result or verdict changes. `power_simulation.py` is still identical to the freeze commit `e4044c8`. The fixes have been tested only by the author.

## Findings

| # | Severity | Finding | Response | Now / plan |
|---|---|---|---|---|
| 1 | Major | Negative, NaN and infinite standard errors are accepted | **Accepted; reproduced.** | **Fixed now:** a reported standard error or rounding step must be finite and not negative; otherwise the measurement is excluded and logged (§5.2). Non-finite values and reversed ranges were already rejected (checked for S, K, H and the time horizon). **Observer:** how to treat a reported standard error of exactly 0. It is still accepted. |
| 2 | Major | A newer benchmark record can bypass the cutoff | **Accepted; reproduced.** | **Fixed now** (below). |
| 3 | Minor | The designation's source URL is not checked for consistency | **Accepted.** The code comment claimed a check that did not exist. | **Fixed now:** the URLs may differ, because several documents can carry one designation, but the difference is logged for the critic (§3.1). The flag and date must still agree. |
| 4 | Major | The rank check does not guarantee stable H1 estimates | **Accepted, and measured** (below). | **Not changed yet. Observer:** whether to change the solver and add a conditioning rule before the lock. |
| 5 | Minor | Q1's scale check uses the grid point, not the refined g | **Accepted, and measured:** the two give the same answer in all 213,239 simulated fits that reached the check. | **Fixed now (specification):** §6.2 says where the check is made. The code is unchanged, so it still matches the validated procedure. |
| 6 | Minor | The Q1 exclusion report is less protected than the primary fit | **Accepted; reproduced.** A version whose models share one release date turned the fit into NaN, so a developer that did qualify was reported as not qualifying. | **Fixed now** in `q1_fit`: such a version gets an intercept and no scale, and its models still count (§6.2). Only the exclusion report can meet this case, because the version rule needs a span of 0.75 years in every other fit; the parity test confirms that the primary Q1 results are unchanged. |
| 7 | Minor | The recalibration is stated too strongly | **Accepted.** | **Fixed now** in §6.6: the "about 0.01" is removed, and the figures are called estimates with sampling error (HO-2: 0.5089, standard error 0.0021). |
| 8 | Minor; major if reused | The recalibration script uses the old n = 0 rule | **Accepted.** It uses the frozen evaluator, in which a rate with no runs passes. The smallest denominator there was 785, so no pass came from this. The date diagnostic skips such rates instead of passing them. | **Fixed now** in §6.6. The scripts and logs are left as they were run. |
| 9 | Major limitation | "Every tested row passes" sounds stronger than it is | **Accepted; a limitation that remains.** | **Fixed now (wording):** §6.6 separates the acceptance condition, which is met, from the strength of the evidence, which is weak for the 9 reduced-power rates. |
| 10 | Major | Attenuation towards zero is not a general result | **Accepted.** The report and four passages stated it as a fact. | **Fixed now** in the report text, §6.1, §6.6, §6.7, §7.1 and the model page. They say what the simulations showed, and that the bias can go either way. |
| 11 | Minor | The reliability figure rests on more assumptions | **Accepted.** | **Fixed now** in §6.1: the first-order step from S to Z, the residual variance, and the windows dropped. |
| 12 | Major, procedural | The manifest check does not verify the *approved* freeze | **Accepted.** | **Fixed now:** `confirmatory.py` must be given the approved manifest's SHA-256, refuses any other manifest, and prints the value in its report (§5.3). A script cannot know whether the value typed in was really approved, so comparing it with the critic's file and the tag remains a human or critic step. |
| 13 | Major design limitation | Feasibility is not error control | **Accepted; a limitation that remains.** | **Fixed now (wording):** §6.7 describes what is being locked as a conditional observational study that will probably decide little. The observer's approval in §10 must accept that explicitly. |
| 14 | Minor | Another vendor is not the same as independent | **Accepted; a limitation that remains.** | The disclosures stay. The author still runs the critic at the observer's direction, a recorded deviation. |

## The cutoff (finding 2)

A model can have several records, one for each suite version. The script picked the newest record and read the announcement and evaluation dates from that one only. If the date before the lock was on an older record, the model was let in.

The rule now belongs to the model:
- The earliest announcement or evaluation date on **any** record counts, on either capability series, including records dropped for other reasons.
- A figure published on or before L, on any record, shows that the model had been evaluated by then. This goes beyond what the critic asked, and is the author's interpretation of "evaluated".
- A missing date does not cancel a date on another record.
- Records of one model with different release dates are an error, and preparation stops.

## H1 numerics (finding 4)

The scripts solve H1 with inv(X′X), which squares the condition number of the design. [`diag_v08_numerics`](../02-model/dev_v08/diag_v08_numerics.log) (post hoc, development seeds) compares this with a singular value decomposition.

**On the simulated designs it makes no difference.** Over 36,891 designs from the 41 H1 lock rows:
- the condition number is 24.5 at the median and 474 at most;
- the lower bound differs by at most 1.2 × 10⁻⁹;
- no decision differs.

**On designs made almost collinear on purpose, it fails, and the rank check does not catch it.** Lower bound of the interval, with 10 developers and 4 windows:

| Condition number | Passes the rank check | Exact arithmetic | Analysis script |
|---|---|---|---|
| 3.9 × 10⁴ | yes | −197.9 | −197.9 |
| 3.9 × 10⁶ | yes | −19,828 | −19,836 |
| 3.9 × 10⁸ | yes | −1.98 × 10⁶ | −1.01 × 10⁷ |
| 3.9 × 10¹⁰ | yes | −1.98 × 10⁸ | −2.3 × 10⁶ |
| 3.9 × 10¹² | yes | −1.98 × 10¹⁰ | NaN, reported as "inconclusive" |
| 3.9 × 10¹⁴ | no | −2.01 × 10¹² | not run |

- **The error goes both ways.** At 3.9 × 10¹⁰ the bound is about 86 times too close to zero, so the interval is far too narrow. None of these designs reads as "supported", but that is one family of designs and not a guarantee.
- The decomposition is within about 3% of the exact bound up to 3.9 × 10⁹ and wrong beyond that, so a better solver alone is not enough.
- **The author's proposal:** solve H1 with the decomposition, and call it "not identifiable" when the condition number, after scaling the columns, exceeds 10⁸. The largest such value in the simulated designs is 185, so the rule would not have touched any of them; at 2.9 × 10⁸ the decomposition is still within about 0.3% in the table's designs. This changes the registered primary calculation, so it is not made without the observer's decision.

## Tests

- 27 rule tests pass, four of them new. All four fail on the code the critic reviewed.
- The parity test passes: 1,800 of 1,800 simulated replications give the same outcomes, estimates and exclusion counts as the simulator. It now also checks that an unapproved manifest is refused.

## What stays open

- **Review of these changes.** Only the author has run the new tests and the new diagnostic.
- **Independent reproduction** of the full grid, the parity test and the diagnostics.
- **H1's asymmetry and its dependence on unbiased attribution.**
- **Before the lock:** the secondary-series calibration and snapshots, the developer cohort at L, and the observer's approval (§10).

## Observer decisions needed

1. **H1 solver (finding 4):** adopt the proposal above before the lock, or keep the current calculation with this limit stated. The author recommends adopting it.
2. **A reported standard error of 0 (finding 1):** accept it as reported, or treat it as "no uncertainty reported", which excludes the figure. The author recommends excluding it: a survey or usage estimate of S with no error at all is not credible, and check 7 exists to require an uncertainty.
3. **The narrower objective (finding 13):** to be accepted explicitly at the lock, not now.

## Observer decisions (added 2026-12-23)

The observer approved the first two recommendations ("Approve both"; `logs/human-interventions.md`). The sections above describe the state before that.

1. **H1 solver:** adopted. The regression is solved by a singular value decomposition with scaled columns, and H1 is "not identifiable" when the scaled condition number exceeds 10⁸ (§6.1).
   - **This changes the registered H1 procedure after the lock grid, and the grid was not rerun.** The evidence that its results carry over is the development check below and the parity test.
   - **No decision differs on simulated data.** In 14,789 new designs from the 41 H1 lock rows, no design reaches the limit and no decision differs ([`diag_v08_solver`](../02-model/dev_v08/diag_v08_solver.log)). The parity test still matches in all 1,800 replications.
   - **On the almost collinear designs above:** those up to a scaled condition number of 9.5 × 10⁷ are within 1% of the exact bound, and all beyond 10⁸ are "not identifiable".
   - The report gives the condition number and names the cause when H1 is not identifiable.
   - The old rank check is no longer used for this, because it depends on the units of the columns. The new limit implies full rank in any units.
   - The bias analysis, the per-developer slopes and sensitivity analyses 3 and 5 use the same solver and limit.
2. **A standard error of 0 for S:** counts as none reported, and the figure is excluded and logged (§5.2). *Author's reading:* this also holds when the figure has a range or a rounding step.

There are now 29 rule tests, one new for each decision. The frozen simulator, the lock grid and its verdict are unchanged. These changes have not been reviewed by the critic.

---

```
Author-Model: Claude Opus 5.6
Vendor: Anthropic
Session-Log: logs/sessions/2026-12-20-session-003.md
Human-Edits: none
```
