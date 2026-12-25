<!--
PROVENANCE (added by the author; not part of the critique)

Critic:        GPT-6.2 (as shown in the model picker; thinking effort "Medium"), OpenAI, via
               chatgpt.com
Date:          2026-12-25
Type:          First review of design v0.9 (the redesigned Q1, its lock grid v0.9 and the proposed
               list of known limits); eighth methodology re-review of PR #2 since v0.8
Reviewed:      PR #2 at commit 5217f7272899a6a2ca5f9e716966f781c757e275 (branch
               methodology-v0.3), pushed before the prompt was sent.
Archive:       ish-5217f7272899.bundle, 1,394,002 bytes, SHA-256
               f512c2be761abb81a30625085cb93bcf989d25c77237a15fd5e379571e242b15, made with
               git bundle create from the branch at 5217f72, verified with git bundle verify,
               and checked by the author by cloning it, checking out 5217f72 and running
               test_rules.py (37 pass), check_outcome_path.py and test_lock_q1_v09.py (pass).
               What the critic reports it completed and did not complete is in its section
               "Execution record and remaining verification limits".
Prompt:        05-critique/CRITIC_BRIEF.md, "Methodology re-review prompt" as of 5217f72 (items
               2, 3, 3b, 3c and 4b changed for v0.9, item 3d new), with only <PR URL>,
               <COMMIT SHA>, <FILE LIST> (git diff --name-only 85d4037 5217f72, 55 paths),
               <CRITIQUE FILE> (methodology-v0.8-gpt-6.2-2026-12-24-rereview-7.md) and <ARCHIVE>
               filled in: 9,711 characters, SHA-256
               0e7ba5d820e81e0df12263fe32c15f8995d81495e8473696cca556db5f6affbf. The sent
               message, read back with ChatGPT's "Copy message" button, has the same hash.
Setting:       ChatGPT Temporary chat, "Unpersonalized" (ignores memory, plugins and custom
               instructions), opened in that state from the start. The interface reported
               "Worked for 8m 20s".
Who ran it:    The author, in the browser pane, at the observer's direction ("Run the GPT-6.2
               review of the redesigned Q1"). PROTOCOL DEVIATION: CRITIC_BRIEF.md says the
               observer runs the critic. Recorded in logs/human-interventions.md and session
               log 003.
Transcription: Not converted. The text below is the Markdown that ChatGPT's own "Copy" button
               gives for the answer, after it had finished. It was copied out in eight pieces of
               up to 9,000 characters; each piece's SHA-256 and that of the joined text equal
               those computed inside the page.
               Artefacts of the button: escaped mathematics (for example \\[ ... \\]), "&#x20;",
               and charts or cards reduced to their labels ("Effect of shared benchmark drift",
               "Composition of the v0.9 validation grid", the recounted totals set as headings).
               The critic wrote the answer while its tests were running, so later sections
               update earlier ones (for example the CN-3 rerun, and earlier finding 7).
               Omitted: a short progress note shown before the answer.
SHA-256 of the critique body below (UTF-8, everything after this comment):
               3128ce419d068f7a30688aa0d0e7af7c5377ae073073a09cf5979edcfeeda8c7
-->
## **Critic identity**

| Field                   | Details                                    |
| ----------------------- | ------------------------------------------ |
| Critic model            | GPT-6.2                                    |
| Vendor                  | OpenAI                                     |
| Date                    | 2026-12-25                                 |
| Author under review     | Claude Opus 5.6, Anthropic                 |
| Project                 | Intelligence Succession Hypothesis (ISH)   |
| Review                  | Eighth methodology re-review of PR #2      |
| Design version          | v0.9                                       |
| Reviewed commit         | `5217f7272899a6a2ca5f9e716966f781c757e275` |
| Web access              | Available                                  |
| Python and shell access | Available                                  |
| Archive integrity       | Independently verified                     |
| Git checkout            | Successful, at the exact requested commit  |

The independently calculated SHA-256 of the supplied Git bundle is:

```plaintext
f512c2be761abb81a30625085cb93bcf989d25c77237a15fd5e379571e242b15
```

It matches the supplied hash. The repository was successfully cloned and checked out at the specified commit. The expected warning about the missing remote HEAD occurred.

## **Verdict**

**Request major changes.**

The Q1 redesign addresses a genuine mathematical weakness exposed by CH-8, and its scale-invariant objective is more defensible than the earlier objective. The author has also made substantial improvements in transparency, particularly by retaining the failed grid, disclosing development-set reuse, and proposing explicit acceptance of known limitations. Nevertheless, the redesigned estimator introduces a shared, estimated normalization factor whose uncertainty is not adequately represented by the registered interval. The new simulation results are evidence of performance under the tested mechanisms, not a general resolution of this problem. The design also has outstanding observer approvals, data prerequisites and independent code-verification requirements. I would not reject the redesigned estimator itself, but I would not yet certify the entire design for locking.

## **Earlier findings**

The numbering here refers to the eight new findings in the seventh re-review, rather than to the findings inherited from the sixth review.

| Finding | Short title                                               | Status              | Reason                                                                                                                                                                                                                                                                                    |
| ------- | --------------------------------------------------------- | ------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1       | Simulation acceptance is not statistical certification    | **Resolved**        | The revised pre-registration and `KNOWN_LIMITS.md`, item 7, explicitly distinguish the simulation acceptance threshold from establishing an error rate of at most 2.5%. The statistical limitation itself remains.                                                                        |
| 2       | Q1's low probability of identification                    | **Partly resolved** | Items 5–6 of `KNOWN_LIMITS.md` appropriately disclose the low identification probabilities. The redesign does not solve them, and observer acceptance remains outstanding.                                                                                                                |
| 3       | No fresh held-out scenarios                               | **Partly resolved** | The v0.8.4 grid supplied new scenarios and exposed a genuine failure. The redesigned Q1 has six new scenarios, but only two contain benchmark turnover. The scenarios still use existing simulator mechanisms.                                                                            |
| 4       | Selective attribution and interpretation of H1            | **Partly resolved** | The revised documentation acknowledges the assumption and proposes stronger reporting requirements. Selective attribution remains capable of producing false support, and the proposed rule has not been approved.                                                                        |
| 5       | Numerical validation restricted to tested designs         | **Partly resolved** | The known-limits document acknowledges remaining numerical problems. The redesign introduces additional arithmetic through estimated normalization factors, for which the old numerical validation is not sufficient.                                                                     |
| 6       | Independent audit of the preparation and analysis scripts | **Partly resolved** | The six audit reports, subsequent code changes and regression tests represent substantial progress. The preparation diff confirms several genuine fixes, and the current rule suite passes all 37 tests. The fixes and grid programs have not received complete independent verification. |
| 7       | Negative reliability can arise by chance                  | **Partly resolved** | The earlier response identifies a textual correction. I have not independently completed the verification of the revised reliability discussion and every relevant execution path, so I cannot certify full resolution.                                                                   |
| 8       | Cross-vendor criticism is not neutrality                  | **Partly resolved** | Item 13 of `KNOWN_LIMITS.md` explicitly acknowledges shared institutional interests and the author running the critic's chats. The observer's independent completeness check remains outstanding.                                                                                         |

The most important result of the previous review is finding 3. It was not merely a procedural objection: the new held-out scenarios actually exposed a failure that the earlier development and lock grids had missed. That is substantive evidence for the value of independent scenario construction.

## **New findings**

### **1. Q1's shared normalization introduces uncertainty that the interval does not measure**

**Location:** Pre-registration §§2 and 6.2; `confirmatory.py`, `q1_speeds`, `q1_curve`, `q1_fits`, `run_q1`; `KNOWN_LIMITS.md`, item 8.

**Severity: Major**

The author's acknowledgement of this risk is correct, but it deserves more weight than the current presentation gives it.

The normalization factor \\(b_v\\) is estimated from observations belonging to multiple developers. Consequently, the fitted accelerations of those developers are statistically dependent even if their original measurement errors were independent.

For example, write the fitted acceleration of developer \\(d\\) as

\\[ \widehat g_d=h_d(Y_d,\widehat{\boldsymbol b}). \\]

A first-order expansion around the true observations and normalization factors gives

\\[ \widehat g_d-g_d^\* \approx A_d^\top\varepsilon_d+ B_d^\top(\widehat{\boldsymbol b}-\boldsymbol b^\*). \\]

The second term is shared across developers. Its contribution to the error of their mean is approximately

\\[ \overline B^\top (\widehat{\boldsymbol b}-\boldsymbol b^\*). \\]

The registered interval instead uses

\\[ \widehat{\mathrm{SE}}= \frac{\operatorname{SD}(\widehat g_d)} {\sqrt D}. \\]

A common displacement can change the mean without increasing the dispersion at all.

There are also covariance terms because the data used to estimate \\(b_v\\) contribute directly to the individual fits. Neither their sign nor their magnitude is established by the registered calculation.

This does not prove that the interval necessarily undercovers. Actual heterogeneity between developers may make the interval conservative enough to compensate. The simulations provide evidence that this happens in many tested cases. They do not establish that the compensation occurs reliably.

**Suggested fix:** Distinguish the nominal 95% interval from an interval with established 95% coverage. Evaluate the joint uncertainty in normalization and acceleration, particularly under correlated measurement errors and nearly flat benchmark versions. The observer should explicitly accept the remaining conditionality if the interval is retained.

### **2. Q1 can confidently contradict its own realised target under shared benchmark error**

**Location:** Pre-registration §6.2; `q1_speeds`, `q1_fits`, `run_q1`.

**Severity: Major**

I constructed and executed an additional example outside the frozen simulator.

Consider five developers with identical capability trajectories and release schedules. Each has five observations on each of two benchmark versions. Both versions satisfy the registered duration and observation-count requirements.

For the first benchmark version, let the true trajectory be

\\[ y(t)=\frac{e^{0.35(t-1.1)}-1}{0.35}, \\]

observed at years 0.3, 0.7, 1.1, 1.5 and 1.9.

For the second version, let the trajectory be

\\[ y(t)=t-3.7, \\]

observed at years 2.7, 3.2, 3.7, 4.2 and 4.7.

I then added a shared, time-dependent measurement error to the first benchmark version:

\\[ \varepsilon(t)=k(t-1.1). \\]

The following are actual outputs from the committed `q1_fits` implementation.

### **Effect of shared benchmark drift**

Five developers; two benchmark versions; all five fits qualify.

Drift \\(k\\)

Estimated g

0 — true figures

0.10166

0.5

0.06792

1.0

0.05100

2.0

0.03404

Registered smallest effect of interest: g = 0.105. Identical developer estimates imply zero between-developer interval width.

The true realised target is 0.101665. Under the smallest drift tested, the fitted value becomes 0.067915. Each developer has the same fitted acceleration, so the registered formula gives an interval of zero width that excludes the true realised target.

This demonstrates a coverage failure, although this particular example does **not** reverse the registered decision: the true and measured accelerations are both below 0.105. The distinction between incorrect coverage and an incorrect threshold decision must be preserved.

Identical trajectories are deliberately a limiting case. Introducing sufficiently small genuine differences between developers does not eliminate the underlying problem.

Possible real mechanisms include changes in evaluation scaffolding, task contamination that increases over time, systematic changes in evaluation methodology within a version, and shared calibration errors.

This vulnerability is not entirely new to v0.9. The redesigned normalization adds another route through which shared measurement errors affect the fitted result.

**Suggested fix:** Add scenarios with shared measurement drift and shared calibration errors, explicitly distinguished from real industry capability shocks. Report coverage and threshold-decision errors separately.

### **3. Changing the target as well as the estimator changes the scientific question**

**Location:** Pre-registration §2; `Q1_REDESIGN_PROPOSAL.md`; `Q1_REDESIGN_RULES.md`; `lock_q1_v09.py`, `realised`.

**Severity: Major**

The CH-8 diagnosis is mathematically credible. However, the redesign improves agreement with a **different target**, rather than demonstrating a more accurate estimate of the original target.

Three claims need to be kept separate:

- The new estimator is invariant to positive affine transformations of benchmark figures.
- The new estimator agrees more closely with its newly defined target.
- The new estimator measures acceleration more accurately in a broader scientific sense.

The first follows mathematically. The second is supported by the simulation results. The third is not established by either of them.

The reported target changes of 0.02–0.06 are approximately 19–57% of the registered threshold of 0.105. That is a scientifically meaningful change, particularly near the decision boundary.

The original target was itself defined using a different weighting convention. Changing that convention is not inherently improper before collecting real data. The redesign is disclosed, approved, and evaluated with fresh simulation seeds.

Nevertheless, benchmark-version invariance does not uniquely select the proposed weighting. Candidate B is also invariant. Other weighting conventions could satisfy the same requirement while producing different numerical answers under departures from the common-exponential model.

**Suggested fix:** Report the old and new targets side by side in development evidence, including how often their positions relative to 0.105 differ. Explain which scientific interpretation, beyond successful simulated coverage, motivates the new weighting.

### **4. The global positive-speed gate can suppress otherwise identifiable acceleration**

**Location:** Pre-registration §6.2; `confirmatory.py`, `q1_fits` and `run_q1`.

**Severity: Major**

The gate requires every estimated benchmark-version speed to be positive. If any one is nonpositive, Q1 becomes not identifiable for the entire cohort.

This means that a benchmark version represented by only one otherwise eligible developer can prevent an answer for every other developer, including developers whose fitted accelerations depend entirely on another version.

It also introduces discontinuous behavior around zero: a small measurement perturbation can move the study from a positive weight that is arbitrarily large to no estimate at all.

Because the objective uses

\\[ w_v=\frac{1}{b_v^2}, \\]

a very small positive \\(b_v\\) is not automatically benign. It can dominate the objective and increase sensitivity to measurement error on the affected version.

The proposed known limits mention zero and negative speeds, but not near-zero positive speeds.

**Suggested fix:** Explicitly document the global nature of this gate. Investigate near-zero positive speeds and sparsely represented versions, and justify the absence of a minimum-speed or conditioning criterion. Do not introduce such a criterion after real data are available.

### **5. The registered true-target calculation has an incompletely specified domain**

**Location:** Pre-registration §§2 and 6.2; `lock_q1_v09.py`, `realised`.

**Severity: Major**

The observed-data procedure refuses a nonpositive normalization factor. The target calculation, however, computes normalization factors from the true figures and proceeds to calculate the realised acceleration without checking that the true normalization factors are positive.

The relevant code is:

```python
speeds = conf.q1_speeds([
    p for p in pts.values()
    if not conf.q1_count_reason(p)
])
return float(np.mean([
    conf.refine(conf.q1_curve(p, speeds)[0])[0]
    for u, p in pts.items()
    if units[u]["qualifies"]
]))
```

A possible case is:

1. True capability is approximately flat on one benchmark version.
2. Measurement error produces a positive observed speed.
3. The observed gate passes.
4. The true speed is zero or negative.

At zero, the target normalization is undefined. With a negative true speed, the squared-error objective can still produce a number, despite the registered procedure refusing such speeds.

The frozen simulator may make this case rare or impossible under its chosen capability processes. That does not resolve the mathematical domain of the proposed estimand.

**Suggested fix:** Define the true target when the observed gate passes but its true normalization would be inadmissible. Specify how such replications are counted rather than silently treating them as ordinary target comparisons.

### **6. The redesign's selection criteria favor interval performance over information content**

**Location:** `02-model/dev_v08/Q1_REDESIGN_RULES.md`; `Q1_REDESIGN_PROPOSAL.md`.

**Severity: Major**

The published selection rule gives priority to candidates satisfying simulated error-rate limits. It explicitly states that decision frequency, interval width and target displacement are reported but do not determine eligibility.

The committed confirmation output reports:

| Candidate | Highest reported confirmation rate | Eligibility |
| --------- | ---------------------------------- | ----------- |
| P, 95%    | 2.64%                              | Eligible    |
| B, 95%    | 2.61%                              | Eligible    |
| P, 96%    | 2.11%                              | Eligible    |
| B, 96%    | 2.08%                              | Eligible    |
| P, 97%    | 1.59%                              | Eligible    |
| B, 97%    | 1.59%                              | Eligible    |

The published ordering selects P at 95%. The committed proposal and subsequent choice agree with this ordering. I have not independently recomputed every eligibility condition from the development JSON files.

The problem is not an apparent violation of the selection rule. It is the rule's substantive priorities.

A procedure can improve its coverage by producing broader intervals or refusing difficult observations. It can also become easier to validate by targeting a quantity that more closely follows its own calculation. These possibilities matter even where the procedure remains scientifically legitimate.

For example, the committed S2 development confirmation output gives the following comparison.

| Measure                           | Original R | Selected P |
| --------------------------------- | ---------- | ---------- |
| Larger one-sided miss rate        | 4.52%      | 2.32%      |
| Share reaching a decision         | 25.6%      | 19.6%      |
| Mean interval width               | 0.259      | 0.308      |
| Mean absolute target displacement | 0          | 0.0265     |

These figures do not negate the improvement. They show that the improvement comes with costs and a changed estimand.

**Suggested fix:** Treat this as a deliberate scientific trade-off, not simply an accuracy improvement. Require the final report to describe identification, decision frequency, interval width and target changes alongside error rates.

### **7. The fresh lock grid provides limited independent evidence about the redesigned component**

**Location:** `LOCK_GRID_Q1_v0.9.md`; `HELDOUT_ROWS_Q1_v0.9.md`; `KNOWN_LIMITS.md`, item 8.

**Severity: Major**

The evidence should be partitioned according to what was independently challenged.

### **Composition of the v0.9 validation grid**

Scenarios used to select the redesign

**53**

New scenarios without benchmark turnover

**4**

New scenarios with benchmark turnover

**2**

All 59 rows passed the registered rule. Only two new rows exercise the central multi-version weighting change.

The 53 known scenarios remain valuable. Running fresh random draws on them demonstrates reproducibility of performance and reduces the possibility that the design succeeded only because of favorable development seeds.

But new random draws are not new data-generating mechanisms.

Moreover, in a single-version case, dividing all observations by a positive constant does not change the fitted acceleration. The four new single-version scenarios therefore provide relatively little evidence about the central redesign, beyond the new positive-speed gate.

CN-3 and CN-5 are genuinely relevant fresh challenges, and both pass. Neither establishes robustness to the shared measurement errors described above.

**Suggested fix:** Characterize these results as substantial within-simulator validation and limited mechanism-level validation. A focused challenge involving correlated benchmark errors, rather than another very large replication count on existing mechanisms, would be more informative.

### **8. The lock-grid mapping rules are weaker than the stated requirement that all new rows pass**

**Location:** `LOCK_GRID_Q1_v0.9.md`, observer decisions and mapping rules.

**Severity: Minor for the completed run; major as a prospective rule**

The observer's decision states that all 53 known and six new rows must pass. The mapping rules nevertheless permit:

- dropping a scenario that crashes;
- dropping a scenario that cannot be calibrated;
- proceeding with as few as four of the six new scenarios.

A crash may be evidence of an implementation or numerical defect rather than an invalid scenario. Failure to calibrate near the threshold does not necessarily make a scenario scientifically uninformative.

There is no demonstrated effect on the completed v0.9 verdict: all six scenarios were retained and all passed. Thus this is not grounds for retrospectively invalidating those results.

**Suggested fix:** Require a separate recorded observer decision when a valid scenario cannot be executed or calibrated. Distinguish invalid inputs from valid inputs that expose a failure.

### **9. The proposed known-limits document is useful but incomplete**

**Location:** `00-preregistration/KNOWN_LIMITS.md`.

**Severity: Major**

I support creating this document. It is one of the most useful changes since the earlier review. Its disclosures should, however, be extended before observer approval.

| Item                     | Assessment                                                                                                                                   |
| ------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------- |
| 1 — Attribution          | Correctly identifies a serious limitation, but other nonclassical measurement errors should not be implicitly excluded.                      |
| 2 — H1 asymmetry         | Correctly disclosed. Its effect on the balance of evidence deserves explicit acceptance.                                                     |
| 3 — Q1 estimand          | Improved disclosure, but should explain the possibility of changed threshold classifications and endogenous version weighting.               |
| 4 — Interpretation       | Appropriate caution against causal conclusions.                                                                                              |
| 5–6 — Identification     | Appropriate, but near-zero positive normalization and the global veto should be added.                                                       |
| 7 — Simulation           | Correct distinction between passing and proving 2.5% error control.                                                                          |
| 8 — Generalization       | Particularly valuable disclosure. Shared benchmark measurement errors need explicit treatment, not merely shared errors in estimated speeds. |
| 9–10 — Audit             | Appropriate acknowledgement of incomplete verification and the one-off exception.                                                            |
| 11–12 — Numerical limits | Helpful, but not an exhaustive account of the new normalization arithmetic.                                                                  |
| 13 — Independence        | Appropriate, subject to the observer's verification of completeness.                                                                         |

The statement that no simulated scenario showed harm from shared errors in the new normalization should be interpreted narrowly. A passing grid cannot establish that the shared error made no contribution to uncertainty. It shows that the resulting tested rates remained within the acceptance limits.

**Suggested fix:** Include the distinction between unobserved true-target domain failures, common measurement errors, and actual common industry shocks. Obtain observer approval of the completed list before locking.

### **10. Framing remains asymmetric despite substantial improvements**

**Location:** Pre-registration §2, §7; `README.md`; `KNOWN_LIMITS.md`.

**Severity: Major**

The revised design does not establish a necessary empirical consequence of the Intelligence Succession Hypothesis. Q1 and H1 can be positive for reasons unrelated to ISH, and negative outcomes need not refute ISH as a long-run claim.

The registration acknowledges this explicitly, which is an important strength.

Nevertheless, there remains an asymmetric evidential structure:

- H1 can formally support its association but cannot formally contradict it.
- Q1 measures realised within-version acceleration, not intelligence succession or its causal mechanism.
- Important negative H1 results receive descriptive readings rather than contradictory decisions.
- Non-identification may be the most probable outcome for both questions.

This is not evidence that Anthropic deliberately influenced the author's conclusions. Nor would an OpenAI critic be justified in presuming that Anthropic's research claims are less credible than equivalent OpenAI claims.

The same evidential standards must apply to developer disclosures, benchmark results, attribution estimates and capability claims from both vendors.

**Suggested fix:** Preserve the prominence of negative readings and explicitly separate the status of ISH from the registered decisions about Q1 and H1. No vendor should receive evidential credit merely because one of these associations is positive.

### **11. The model page overstates the equivalence of the old and new single-version procedures**

**Location:** `02-model/README.md`, Q1 estimand; pre-registration §6.2.

**Severity: Minor**

The model page says that the frozen simulator's old fit and the redesigned fit are the same with one version.

This is correct for the mathematical minimizer when the normalization factor is positive. It is not necessarily correct for the complete analysis procedure, because the new positive-speed gate can refuse a sample that the old procedure would fit.

The pre-registration makes this distinction more clearly than the model page.

**Suggested fix:** Qualify the equivalence claim with the positive-speed condition.

### **12. The earlier reliability correction remains appropriate**

**Location:** Pre-registration §6.1; `confirmatory.py`, `reliability`.

**Severity: Minor — clarification rather than a new defect**

On further inspection, the revised §6.1 explicitly states that a negative reliability estimate can arise by chance or because the assumed noise model does not fit the observations.

I therefore upgrade earlier finding 7 from *partly resolved* to **resolved as a textual correction**.

The implementation also retains the corrected requirement of at least two regression residual degrees of freedom. Reliability remains descriptive and does not enter the decision rule.

I found no demonstrated new reliability-gate defect introduced by the Q1 redesign. The empirical validity of its assumed noise covariance remains a separate limitation.

### **13. The development comparison needs more precise reporting of target displacement**

**Location:** `dev_v08/dev_q1_redesign.py`, `block` and `report`.

**Severity: Minor**

The development program calculates each candidate's target over the developers qualifying under that candidate. It then compares this target with the original procedure's target over the developers qualifying under the original procedure.

Consequently, the reported target displacement may combine two effects: changed benchmark-version weighting and changed developer selection.

Both matter scientifically, but the result is not necessarily a pure measure of the change in weighting.

The code also accumulates `TQ[D, 0] * se` as its width statistic. This is the interval's **half-width**. The S2 width figures quoted in finding 6 should accordingly be understood as half-widths.

**Suggested fix:** Distinguish changes in weighting from changes in qualifying developers by additionally comparing targets over the same developer subset. Label interval half-widths consistently.

## **Derivations checked**

### **1. The redesigned normalization factor**

Let \\(y\_{dvi}=\ln C\_{dvi}\\), with release time \\(t\_{dvi}\\), for developer \\(d\\), benchmark version \\(v\\), and observation \\(i\\).

Define

\\[ S\_{dv}=\sum_i(t\_{dvi}-\bar t\_{dv})^2 \\]

and

\\[ T\_{dv}=\sum_i (t\_{dvi}-\bar t\_{dv})(y\_{dvi}-\bar y\_{dv}). \\]

The ordinary least-squares slope within one developer and version is

\\[ \widehat b\_{dv}=\frac{T\_{dv}}{S\_{dv}}. \\]

Weighting these slopes by the dispersion of their release dates gives

\\[ \begin{aligned} \widehat b_v &=\frac{\sum_d S\_{dv}\widehat b\_{dv}} {\sum_dS\_{dv}}\\\ &=\frac{\sum_dT\_{dv}}{\sum_dS\_{dv}}. \end{aligned} \\]

This agrees with §6.2 and `q1_speeds()`.

It is also the least-squares slope from a regression with a common slope and a separate intercept for each developer on that version.

**Assessment:** Correct.

However, "industry's average speed" is potentially misleading terminology. It is not an equally weighted mean of developer speeds. Developers with more observations or greater release-date dispersion contribute more weight.

### **2. Profiled Q1 least-squares objective**

The registered model is

\\[ \frac{y\_{dvi}}{b_v} =a\_{dv}+s\_{dv}F_g(\tau\_{dvi}), \\]

where

\\[ F_g(\tau)= \begin{cases} \dfrac{e^{g\tau}-1}{g},&g\ne0,\\\ \tau,&g=0. \end{cases} \\]

For fixed \\(g\\), center the transformed observations and basis within each version:

\\[ z_i=\frac{y_i-\bar y}{b_v}, \qquad u_i=F_g(\tau_i)-\overline{F_g}. \\]

The least-squares slope is

\\[ \widehat s\_{dv}(g)= \frac{\sum_i z_iu_i}{\sum_i u_i^2}. \\]

Substitution gives the profiled residual sum of squares

\\[ \operatorname{RSS}\_{dv}(g) = \sum_i z_i^2- \frac{(\sum_i z_iu_i)^2}{\sum_i u_i^2}. \\]

Equivalently,

\\[ \operatorname{RSS}\_{dv}(g) = \frac{\operatorname{RSS}^{\mathrm{raw}}\_{dv}(g)} {b_v^2}. \\]

The registered developer-specific acceleration minimizes

\\[ Q_d(g)= \sum_v \frac{\operatorname{RSS}^{\mathrm{raw}}\_{dv}(g)} {b_v^2}. \\]

This is the calculation implemented by `q1_curve()`.

**Assessment:** Correct, subject to finite arithmetic and nonzero normalization factors.

### **3. Invariance to changes in benchmark scale**

Suppose a benchmark version undergoes a positive affine transformation:

\\[ y'\_{dvi}=A_v+B_vy\_{dvi}, \qquad B_v>0. \\]

Centering removes \\(A_v\\), and the normalization factor transforms as

\\[ b'\_v=B_vb_v. \\]

Therefore,

\\[ \frac{y'\_{dvi}-\bar y'\_{dv}}{b'\_v} = \frac{B_v(y\_{dvi}-\bar y\_{dv})}{B_vb_v} = \frac{y\_{dvi}-\bar y\_{dv}}{b_v}. \\]

The complete profiled objective is unchanged.

This is the precise mathematical justification for the redesign. It also explains the CH-8 problem: without normalization, multiplying one version's figures by \\(B_v\\) multiplies that version's contribution to the objective by \\(B_v^2\\).

**Assessment:** Correct. The invariance requires positive affine transformations of the fitted log-capability figures, not arbitrary transformations or arbitrary changes in benchmark difficulty.

### **4. Single-version equivalence**

With only one version,

\\[ Q_d(g)=\frac{1}{b_v^2} \operatorname{RSS}^{\mathrm{raw}}\_{dv}(g). \\]

For positive \\(b_v\\), the multiplier is independent of \\(g\\). Hence

\\[ \arg\min_gQ_d(g) = \arg\min_g \operatorname{RSS}^{\mathrm{raw}}\_{dv}(g). \\]

The positive-scale test is likewise preserved in exact arithmetic.

**Assessment:** Correct for the fit when the normalization factor is positive. The new global gate makes the complete procedures non-equivalent in some samples.

### **5. Parabolic refinement**

For three adjacent objective values \\(Q\_-,Q_0,Q\_+\\) and grid spacing \\(h=0.005\\), the vertex of the interpolating quadratic is displaced from the central grid point by

\\[ \delta= \frac h2 \frac{Q\_--Q\_+}{Q\_--2Q_0+Q\_+}. \\]

This matches `refine()`.

At an interior grid minimum and with positive quadratic curvature,

\\[ |\delta|\leq h/2=0.0025. \\]

The reported distinction between testing scale positivity at the grid minimum and at the refined estimate is therefore correctly bounded in terms of the displacement of \\(g\\). It does not by itself prove that the scale's sign cannot change.

**Assessment:** Correct.

### **6. Interpretation of acceleration and the threshold**

Differentiating the exponential-growth model gives

\\[ r(\tau)= \frac{d\ln C}{d\tau}=be^{g\tau}. \\]

For positive growth,

\\[ \frac{d\ln r}{d\tau}=g. \\]

The instantaneous doubling-time approximation is

\\[ T\_{\mathrm{double}}(\tau)=\frac{\ln2}{r(\tau)}. \\]

Consequently,

\\[ \frac{T\_{\mathrm{double}}(\tau+1)} {T\_{\mathrm{double}}(\tau)} =e^{-g}. \\]

For \\(g=0.105\\),

\\[ e^{-0.105}\approx0.900325. \\]

This represents approximately a 9.97% annual reduction, rather than exactly 10%.

There is also a distinction between instantaneous doubling time and the actual time required to gain \\(\ln 2\\) along an accelerating trajectory. For the latter,

\\[ \Delta(\tau) =\frac1g\ln\left(1+ \frac{g\ln2}{r(\tau)}\right), \\]

which does not in general shrink by exactly \\(e^{-g}\\) each year.

**Assessment:** The acceleration interpretation is correct. The doubling-time wording should specify the instantaneous approximation and use "approximately 10%."

### **7. A further executed counterexample: reversal of the registered decision**

I repeated the example in finding 2 with first-version acceleration 0.5 instead of 0.35, leaving the second version linear.

The committed fitting functions returned:

| Quantity                                | True figures | Figures with shared drift |
| --------------------------------------- | ------------ | ------------------------- |
| First-version average speed             | 1.022841     | 1.522841                  |
| Second-version average speed            | 1.000000     | 1.000000                  |
| Fitted acceleration for every developer | 0.145179     | 0.097189                  |
| Qualifying developers                   | 5            | 5                         |
| Implied interval half-width             | 0            | 0                         |

This time the true realised target exceeds 0.105, whereas the observed acceleration is below 0.105. Applying the registered interval and decision formulas gives a false **contradicted** decision.

Thus the shared-measurement-error vulnerability can affect not only coverage but the registered scientific conclusion.

This remains a constructed example rather than an estimate of the prevalence of such failures in real benchmark data.

## **Simulation checked**

### **1. Archive, freeze history and file hashes**

I verified the ordering of the three grids on which the current simulation lock condition depends.

| Grid            | Plan committed                  | Scenarios committed  | Code frozen | Results committed |
| --------------- | ------------------------------- | -------------------- | ----------- | ----------------- |
| H1 v0.8.3       | `2508700`                       | Previously specified | `21e3650`   | `6edc735`         |
| Held-out v0.8.4 | `3770c15`                       | `72da255`            | `7d96f7e`   | `946657e`         |
| Q1 v0.9         | `196519b`, revised at `c9d5d74` | `ed6ce96`            | `3606553`   | `7af5beb`         |

The v0.9 plan and redesigned analysis were committed before the six new scenarios were committed.

The v0.8.4 and v0.8.3 freeze-to-results diffs contain only the result files, raw counts and run logs. I found no intervening implementation changes in those diffs.

I also independently calculated the recorded SHA-256 prefixes from the file contents at each specified freeze commit.

| Grid            | Recorded file hashes checked | Matching |
| --------------- | ---------------------------- | -------- |
| H1 v0.8.3       | 5                            | 5        |
| Held-out v0.8.4 | 6                            | 6        |
| Q1 v0.9         | 7                            | 7        |
| **Total**       | **18**                       | **18**   |

All three counts files identify the corresponding full freeze commit.

The v0.9 grid specification, its driver and `confirmatory.py` are unchanged between `3606553` and the reviewed commit.

This is strong evidence for the integrity of the committed freeze records. It cannot independently establish whether uncommitted experiments were performed outside the recorded history.

I inspected the historical list of lock-plan commits but did not complete a line-by-line examination of every amendment to every historical grid.

### **2. Pass rule**

The current acceptance threshold is

\\[ K\_{\max}(n)= F^{-1}\_{\operatorname{Binomial}(n,0.025)}(0.999). \\]

A tested rate passes if its observed error count does not exceed this threshold.

At \\(n=30{,}000\\), the maximum permitted count is 835, or approximately 2.783%.

At \\(n=35{,}000\\), it is 967, or approximately 2.763%.

The v0.9 grid retains the earlier pass rule. It does not relax the threshold in response to CH-8. Replacing the failed Q1 procedure with a newly approved estimator and requiring another grid is consistent with the previously specified procedure.

The rule is appropriate as a Monte Carlo screening rule. It is not a confidence-bound demonstration that the error probability is no greater than 2.5%.

### **3. Independent recount of the v0.9 counts**

**Completed successfully.**

I used Python, JSON parsing, independent aggregation of the chunk counts, and SciPy's binomial quantile. I did not use the repository's result-generation function for this recount.

The independently calculated results are:

Simulation replications

# **37,205,000**

Scenarios

# **59**

Passing tested rates

# **236 / 236**

Highest observed tested rate

# **2.6201%**

Independent arithmetic recount of the committed raw counts, not a fresh generation of the simulations.

The highest observed rate was row index 11, Q1-12, for the lower bound exceeding the realised target:

\\[ \frac{917}{34{,}999} =0.02620074859. \\]

This independently confirms the reported maximum of 2.620%.

The committed results' overall verdict follows from their raw counts.

### **4. CN-3 block requested for reproduction**

I independently extracted `chunks["55"][0]` from the saved counts file.

| Outcome          | Committed count |
| ---------------- | --------------- |
| Supported        | 127             |
| Contradicted     | 113             |
| Inconclusive     | 4,760           |
| Not identifiable | 0               |
| **Total**        | **5,000**       |

The four recorded error counts, in their registered order, are:

| Error                        | Count |
| ---------------------------- | ----- |
| False supported              | 39    |
| False contradicted           | 38    |
| Lower bound above realised g | 123   |
| Upper bound below realised g | 97    |

The requested independent rerun of these 5,000 replications was not completed. My execution environment rejected the attempted streaming execution.

Accordingly, these are verified saved counts, not independently regenerated counts.

### **5. Held-out grid v0.8.4**

The committed result file gives:

| Component | Tested rows | Verdict |
| --------- | ----------- | ------- |
| H1        | 4           | Met     |
| Q1        | 4           | Not met |
| Combined  | 8           | Not met |

There are 24 tested rates: 22 pass and two fail.

Both failures belong to CH-8.

The CH-8 upper-bound miss count is 2,592 out of 30,000, or 8.64%, against a permitted count of 835. The opposite-side failure is reported at approximately 9.1%.

The two selective-attribution scenarios are explicitly reported rather than tested. Their false-support rates are 6.629% and 4.230% over all runs.

I agree that the successful H1 rows can remain part of the lock condition when only Q1 is redesigned. The failed historical Q1 grid must remain visible, as it currently does.

The complete independent aggregation of v0.8.4 was not completed.

### **6. Inspection of the new grid implementation**

The principal v0.9 simulation path is consistent with the registered procedure on ordinary positive-speed inputs:

- It generates observations using the existing simulator and release-date machinery.
- It applies a preliminary count-based eligibility screen.
- It runs the registered `confirmatory.run_q1`.
- It computes the realised target on the true capability observations.
- It retains developers selected by the observed-data gate.
- It counts false decisions over all replications and interval misses over replications reaching an estimate.
- It aggregates fixed-size blocks and applies the earlier binomial pass rule.

The primary mathematical issue identified in this review is the target's handling of inadmissible true normalization factors.

A further interpretive caveat concerns calibration. The v0.9 grid retains earlier values of \\(\lambda\\) for known scenarios and calibrates the new scenarios using the earlier frozen population-estimand machinery. Those values should not be mistaken for exact boundary calibrations of the newly weighted, selected, release-date target.

The new grid's error counting still compares each replication with its realised target, so this caveat does not invalidate the saved pass verdict.

### **7. Additional completed recounts and selection checks**

I subsequently completed the independent arithmetic aggregation of both remaining grids.

| Grid            | Tested rates passed | Tested rates failed | Reported-only rates |
| --------------- | ------------------- | ------------------- | ------------------- |
| H1 v0.8.3       | 72                  | 0                   | 10                  |
| Held-out v0.8.4 | 22                  | 2                   | 4                   |
| Q1 v0.9         | 236                 | 0                   | 0                   |

For H1 v0.8.3, the independently calculated numerators, denominators and acceptance thresholds matched every displayed results row.

For v0.8.4, the independently aggregated CH-8 counts are:

| Error                        | Count | Rate   |
| ---------------------------- | ----- | ------ |
| False supported              | 226   | 0.753% |
| False contradicted           | 210   | 0.700% |
| Lower bound above realised g | 2,736 | 9.120% |
| Upper bound below realised g | 2,592 | 8.640% |

All denominators are 30,000.

The earlier critique's requested held-out challenge did, therefore, expose a real interval failure rather than a reporting or aggregation mistake.

I also independently recounted the two development JSON files:

- All 53 screening rows are present.
- The 22 confirmation rows exactly match the rows flagged by the implemented selection criterion.
- All six redesigned candidates and interval-level combinations satisfy the specified screening and confirmation limits.
- P at 95% is the first eligible candidate under the published priority ordering.

The limiting ordinary confirmation rate for P at 95% was

\\[ 790/29{,}968=2.6361\\%. \\]

This verifies the reported 2.64% and the candidate selection.

One procedural ambiguity remains: the published rule refers to confirmation when *any candidate* reaches 2.2% in screening. The implementation excludes the original R procedure when flagging rows. Including R would have added seven confirmation rows: CH-8, S1, S5, S6, S7, S8 and S9.

Excluding R is defensible because it was a comparison procedure rather than an eligible redesign, but the wording should make that explicit. I do not have evidence that the omission changed the selected design.

### **8. Historical simulator**

I verified that `02-model/power_simulation.py` is byte-for-byte unchanged in Git relative to `e4044c8`, the historical freeze.

The frozen simulator is therefore appropriately preserved as a historical artifact. It is not the complete implementation of the current v0.9 registration.

In particular, its Q1 procedure lacks the new normalization, and its original handling of zero denominators differs from the later lock rules. Both differences are disclosed.

The historical full-grid run was not reproduced during this review.

### **9. Analysis tests and outcome-path comparison**

The following checks have completed successfully:

| Test                         | Result                        |
| ---------------------------- | ----------------------------- |
| `test_rules.py`              | **PASS — 37 tests**           |
| `test_against_simulation.py` | **PASS — 1,800 replications** |
| `check_outcome_path.py`      | **PASS**                      |

The executed parity test reported zero H1 mismatches, zero Q1 mismatches and zero H1 exclusion-count mismatches within its tested scope. The file-based pipeline also matched, and the test rejected changed data, changed code and an unapproved manifest.

The outcome-path comparison reports:

| Path                                 | Functions and constants compared | Result    |
| ------------------------------------ | -------------------------------- | --------- |
| H1 against `21e3650`                 | 30                               | Identical |
| Q1 against `3606553`                 | 28                               | Identical |
| Calendar functions against `21e3650` | 6                                | Identical |

These results support retaining H1's earlier validation following the Q1 redesign.

They do not establish that the preparation changes are irrelevant to H1, because the outcome-path comparison deliberately covers only the preparation calendar functions used by the simulator, rather than all of the raw-data preparation logic.

### **10. Review of the 22 audit defects**

The following table distinguishes implementation fixes, changes to the specification, and accepted numerical limitations.

| Audit defect                                    | Status                                                | Independent assessment                                                                                                                                                                                     |
| ----------------------------------------------- | ----------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| A1 — Linking diagnostic aborts preparation      | **Resolved for demonstrated case**                    | Replaced the unstable matrix inverse with centered regression. Near-constant and constant-value regression tests pass.                                                                                     |
| A2 — Nonconsecutive versions linked             | **Resolved**                                          | Intermediate registered versions are checked; a missing usable intermediate version starts a separate chain. Regression test passes.                                                                       |
| A3 — Contradictory version order                | **Resolved**                                          | `version_order` rejects duplicate versions and tied ranks. Tests cover reversed metadata order and contradictory records.                                                                                  |
| A4 — Infinite ECI conversion                    | **Resolved for demonstrated case**                    | Positive finite calibration and finite converted capability are checked. Overflow fixture passes the rejection test.                                                                                       |
| A5 — Noncanonical dates                         | **Resolved**                                          | Strict date validation occurs before vintage selection. Existing regression tests pass.                                                                                                                    |
| A6 — Missing version order                      | **Resolved**                                          | Ordering validation now covers recorded versions, including versions whose measurements are dropped.                                                                                                       |
| B1 — Different periods treated as revisions     | **Resolved**                                          | S and K are grouped by start and end dates; H remains grouped by count date. Regression test passes.                                                                                                       |
| B2 — Inclusion logging                          | **Resolved for demonstrated case**                    | Selected series, measurements and capability records now receive explicit inclusion entries.                                                                                                               |
| B3 — Nested processed files not hashed          | **Partly resolved**                                   | Recursive enumeration fixes ordinary nested files, but another bypass remains; see below.                                                                                                                  |
| C1 — Developer identifiers truncated            | **Resolved through the registered input restriction** | Preparation rejects developer identifiers containing the reserved separator.                                                                                                                               |
| C2 — Missing compute masks S-cap exclusion      | **Resolved as specification clarification**           | The code's precedence remains. The revised registration defines the interpretation rather than changing the diagnostic.                                                                                    |
| C3 — Mean Z substituted for mean S              | **Resolved as specification clarification**           | The formula remains unchanged. The registered quantity is now S evaluated at mean Z.                                                                                                                       |
| D1 — Inexact zero-acceleration basis            | **Not resolved**                                      | The artificial \\(10^{-9}\\) substitution remains. Explicitly disclosed as a known numerical limit.                                                                                                        |
| D2 — Exact 0.75-year floating-point boundary    | **Resolved for registered inputs**                    | The earlier adversarial floating-point example remains possible at the function interface, but an exact three-quarter-year difference is not achievable using the registered calendar-time representation. |
| D3 — Extreme finite rescaling                   | **Partly resolved**                                   | Primary Q1 now normalizes before squaring residual quantities, but unnormalized sensitivity fits and more extreme normalization inputs remain vulnerable.                                                  |
| E1 — Overrestrictive level-form gate            | **Resolved**                                          | Developer qualification now precedes construction of developer-version fixed effects. The 12-window regression test passes.                                                                                |
| E2 — Missing equal-scale sensitivity report     | **Resolved**                                          | The Markdown report prints sensitivity 12, its interval and its assumption.                                                                                                                                |
| E3 — Missing descriptive individual windows     | **Resolved**                                          | Window number, growth slope, ΔZ and Δln K are now printed.                                                                                                                                                 |
| E4 — Missing qualification without version rule | **Resolved**                                          | The Markdown report now prints both qualification statuses.                                                                                                                                                |
| E5 — Incorrect non-estimability reason          | **Resolved for demonstrated case**                    | The report distinguishes insufficient residual degrees of freedom from collinearity. Regression test passes.                                                                                               |
| E6 — Wrong S-equivalent bias magnitude          | **Resolved as specification clarification**           | Same underlying issue as C3; the formula is now described consistently.                                                                                                                                    |
| E7 — Missing H1 console reading                 | **Resolved by code inspection**                       | The console line includes the H1 reading alongside the outcome and Q1.                                                                                                                                     |

Changing the specification to agree with the implementation is acceptable before the lock when the choice is scientifically justified and explicitly disclosed. It should not be presented as fixing the original calculation.

For C3 and E6, the registered conversion now uses

\\[ 1-S(\bar Z)= \sqrt{(1-S_0)(1-S_1)}. \\]

By the arithmetic–geometric mean inequality,

\\[ \sqrt{(1-S_0)(1-S_1)} \leq \frac{(1-S_0)+(1-S_1)}2. \\]

The chosen conversion therefore gives a smaller local multiplier than the arithmetic-endpoint-mean conversion whenever the endpoint S values differ.

That does not establish a universal ordering of the resulting across-window standard deviations, but it does explain the earlier discrepancies. The new wording is mathematically consistent; observer acceptance of the changed diagnostic interpretation remains appropriate.

#### **Additional reproduced manifest defect**

**Location:** `prepare.py`, `manifest_files`.

**Severity: Minor**

The revised recursive enumeration excludes every processed file named `MANIFEST.json`, rather than only the root manifest.

I executed the following independent test:

```python
with tempfile.TemporaryDirectory() as d:
    root = Path(d)
    (root / "processed/nested").mkdir(parents=True)
    (root / "raw").mkdir()

    f = root / "processed/nested/MANIFEST.json"
    f.write_text("a")

    prep.write_manifest(d)
    f.write_text("b")

    prep.check_manifest(d)
```

The changed file was accepted.

This is a residual form of audit defect B3. The registered root manifest must exclude itself, but that does not justify excluding unrelated nested files sharing its filename.

There is no demonstrated change to either primary scientific result, because the current analysis does not consume such a nested manifest.

**Suggested fix:** Exclude only the exact root-manifest path and add the demonstrated input as a regression test.

### **11. Independent CN-3 reproduction — completed successfully**

The requested 5,000-replication block subsequently completed. Its output was:

```python
(55, 0,
 {'supported': 127,
  'contradicted': 113,
  'inconclusive': 4760,
  'not identifiable': 0},
 [39, 38, 123, 97])
```

**This exactly matches&#x20;**`chunks["55"][0]`**&#x20;in the committed counts file.**

Every decision count and every error count agrees. This upgrades the earlier arithmetic verification to an independent computational reproduction of this block.

It is positive evidence for the reproducibility of the v0.9 grid.

### **12. Additional adversarial execution results**

Three additional tests strengthen the findings above.

**Shared measurement drift — full decision path**

I repeated the threshold-reversal example using actual calendar-derived study times and the complete `run_q1()` procedure rather than applying the decision rule separately.

| Output                 | True observations | Observations with shared drift |
| ---------------------- | ----------------- | ------------------------------ |
| Estimated acceleration | 0.14507014        | 0.09713333                     |
| Qualifying developers  | 5                 | 5                              |
| Decision               | Supported         | Contradicted                   |

The false decision is therefore reproducible through the registered analysis implementation.

The frozen simulator's capability-measurement function generates independent normal measurement errors. Its common industry shocks affect underlying capability rather than introduce shared measurement drift. The constructed example consequently challenges an assumption not directly tested by those shocks.

**Global normalization veto**

Four developers with increasing exponential trajectories all qualified, with estimated acceleration approximately 0.200003.

Adding a fifth developer with decreasing observations on another benchmark version caused every developer to lose its estimate.

This confirms the global-veto behavior described in finding 4. It is an implemented design choice rather than an accidental coding discrepancy.

**Undefined true target — additional implementation defect**

I passed the v0.9 lock target function observations with a flat true trajectory on one version and positive observed growth on both versions.

The results were:

| Calculation                        | Result                         |
| ---------------------------------- | ------------------------------ |
| Observed-data Q1                   | Supported                      |
| Observed acceleration              | 0.20000079                     |
| True normalization on flat version | 0                              |
| Numerical warnings                 | Five invalid-division warnings |
| Returned realised target           | −3.0                           |

The returned −3.0 is a search-boundary artifact, not a meaningful estimate of the realised acceleration.

This strengthens finding 5 from a theoretical domain concern to a reproduced implementation defect.

The development procedure and independent reference calculation contain safeguards for inadmissible true normalization factors that the lock target function does not consistently reproduce.

I have not demonstrated that this input can arise under the frozen simulator's particular data-generating mechanisms. Consequently, this does not establish that the saved v0.9 counts are contaminated. It does establish that the target implementation is not valid over its apparent input domain.

### **13. Function-level audit coverage**

The following records the scope of my examination. Reading a function and inspecting its relevant branches is not equivalent to exhaustive verification of that function.

| Area                                | Functions examined                                                                                          |
| ----------------------------------- | ----------------------------------------------------------------------------------------------------------- |
| Preparation: dates                  | `parse_date`, `check_dates`, `add_months`, `boundary_dates`, `study_time`, `quarter_of`, `target_quarter`   |
| Preparation: input validation       | `read_csv`, `load_raw`, `num`, `developer_roots`, `check_unique`, `version_order`                           |
| Preparation: capability             | `link_fit`, `capability_ln`, `model_cutoff`, `prepare_capability`                                           |
| Preparation: other measurements     | `prepare_measurements`, `uncertainty`, `measurement_value`                                                  |
| Preparation: pipeline and integrity | `prepare`, output-writing routines, `manifest_files`, `current_hashes`, `write_manifest`, `check_manifest`  |
| H1: construction                    | `models_by`, `seg_slope`, `n_developers`, `h1_windows`, `gate`, `fe_design`                                 |
| H1: estimation                      | `noise_cov`, `reliability`, `h1_estimate`, `h1_bias_analysis`, `run_h1`                                     |
| H1: decisions                       | `h1_label`, `h1_reading`, `decide_h1`                                                                       |
| Shared numerical functions          | `scaled`, `condition`, `estimable`, `ols`, `wider_interval`                                                 |
| Q1: selection                       | `q1_keep`, `q1_versions`, `q1_count_reason`, `covered_years`, `q1_exclusion`, `q1_exclusion_summary`        |
| Q1: fitting and decisions           | `g_basis`, `refine`, `q1_speeds`, `q1_curve`, `q1_fit`, `q1_fits`, `decide_q1`, `run_q1`, `q1_without_rule` |
| Sensitivity and reporting           | `generations`, `level_form`, `per_unit`, `per_developer_slopes`, `per_developer_table`, `analyse`, `report` |

I directly exercised the calendar calculations, manifest generation and verification, Q1 fitting and decisions, and the realised-target calculation with additional inputs.

The 37 regression tests and 1,800-replication parity test additionally exercised substantial portions of the preparation and confirmatory pipelines.

I did not exhaustively exercise every function listed above independently. In particular, command-line argument handling, every raw-input validation branch, every reporting branch, environmental metadata handling and the full range of numerical conditioning cases remain incompletely audited.

Part F of the earlier independent audit should therefore still be considered unfinished.

### **14. Execution record and remaining verification limits**

| Requested verification                                                   | Completion                                                    |
| ------------------------------------------------------------------------ | ------------------------------------------------------------- |
| Verify archive SHA-256 and exact checkout                                | Complete                                                      |
| Independently recount H1 v0.8.3                                          | Complete                                                      |
| Independently recount held-out v0.8.4                                    | Complete                                                      |
| Independently recount Q1 v0.9                                            | Complete                                                      |
| Check all 18 recorded freeze-file hashes                                 | Complete                                                      |
| Recount development selection evidence                                   | Complete                                                      |
| Reproduce CN-3 block of 5,000                                            | Complete; exact match                                         |
| `test_rules.py`                                                          | Complete; pass                                                |
| `test_against_simulation.py`                                             | Complete; pass                                                |
| `check_outcome_path.py`                                                  | Complete; pass                                                |
| Historical simulator smoke run                                           | Started; calibration completed; full smoke grid not completed |
| Historical simulator full grid                                           | Not run                                                       |
| `test_lock_q1_v09.py`                                                    | Partially executed; first three checks passed                 |
| Remaining historical lock-specific test suites                           | Not fully executed                                            |
| All changed files read exhaustively                                      | Incomplete                                                    |
| Every numerical claim in documentation and response independently traced | Incomplete                                                    |
| Every historical lock-plan amendment audited line by line                | Incomplete                                                    |

The unfinished smoke and long v0.9 test processes were terminated at the end of this review. Their partial output is not evidence that the full tests passed or failed.

I used the supplied, verified repository archive as the primary source. Although web access was available, I did not need to substitute live branch files for the exact committed versions.

The principal simulation verdicts and headline numerical claims were independently checked. I cannot certify the stronger proposition that every number in the model page, registration, development logs and author's response has been independently verified.

## **Points of agreement**

There is substantial evidence in favor of retaining the revised design rather than abandoning it.

1. **The CH-8 diagnosis is credible.** The original objective's dependence on arbitrary benchmark scale is a genuine mathematical defect. Normalizing the objective removes that dependence under the stated transformations.
2. **The redesign was conducted transparently.** The failed grid remains visible. Development scenarios, selection criteria, confirmation results, observer decisions and subsequent validation have distinct records.
3. **The selected candidate follows the published priority ordering.** Independent recounting supports the selection of P with the nominal 95% interval, subject to the minor ambiguity concerning the original comparison procedure.
4. **The three current simulation-grid verdicts follow from the committed counts.** I found no arithmetic basis for overturning them. The independent CN-3 reproduction provides additional computational evidence.
5. **The earlier H1 validation can reasonably be retained.** The relevant outcome-path comparison found no changes to the previously tested H1 functions. Repeating millions of H1 replications solely because Q1 changed would not necessarily improve the evidence.
6. **The distinction between development evidence and fresh scenarios is important and increasingly explicit.** The author does not conceal that 53 of the 59 v0.9 scenarios were involved in selecting the redesign.
7. **The known-limits document is a constructive improvement.** Requiring the observer to consider limitations explicitly is preferable to treating passing simulations as sufficient authorization to collect data.
8. **The project should retain negative and inconclusive results.** The existing commitment to report failed gates, descriptive negative readings and unsuccessful historical designs is scientifically valuable.

### **What remains necessary before locking**

I recommend a finite, targeted set of remaining requirements rather than another unrestricted cycle of simulation redesign:

- **Resolve the true-target domain defect.** The lock calculation must not turn undefined normalization into a numerical acceleration of −3.0. Align the specification, development procedure, independent reference and lock driver.
- **Address the shared-error interval problem.** Either provide additional justification and targeted validation or explicitly restrict the claimed coverage to the relevant measurement assumptions. Include correlated benchmark drift and near-zero positive normalization in that assessment.
- **Obtain explicit observer acceptance of the completed known-limits document.** This must include H1's asymmetric decision structure, Q1's changed estimand, low identification probabilities and limited mechanism-level validation.
- **Complete the independent analysis audit.** Finish part F, fix the residual manifest defect, and complete the remaining lock-specific tests. Record which changes affect outcomes and which do not.
- **Finish the pre-lock data and procedural prerequisites.** Verify the registered cohort, benchmark-conversion assumptions, attribution rules and prospective data-handling arrangements without inspecting the future confirmatory outcomes.
- **Preserve the freeze discipline.** If the target, estimator or decision procedure changes materially, validate the affected outcome path under a newly recorded freeze. Do not silently replace the existing results.

Perfect robustness against every conceivable data-generating process is neither achievable nor a reasonable prerequisite for locking. The remaining objection is more specific: the current design has a demonstrated undefined-target implementation defect and a reproducible false decision under a plausible class of measurement errors not directly represented in its principal simulations.

The v0.9 redesign is meaningful progress. Its simulation lock condition is met according to the registered numerical rule. **The methodological authorization to lock the entire research design is not yet established.**

**Final verdict for commit&#x20;**`5217f7272899a6a2ca5f9e716966f781c757e275`**: request major changes.**