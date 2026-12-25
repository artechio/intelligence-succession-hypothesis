<!--
PROVENANCE (added by the author; not part of the critique)

Critic:        GPT-6.2 (as shown in the model picker; thinking effort "Medium"), OpenAI, via
               chatgpt.com
Date:          2026-12-23
Type:          Fifth methodology re-review of PR #2 at design v0.8: the fixes made after the
               fourth v0.8 re-review and the observer's two decisions on it (stable H1 solver
               with a conditioning limit; zero standard errors of S)
Reviewed:      PR #2 at commit 3b9d31d08071b071c46dd9c4a108e7225f17dd71 (branch
               methodology-v0.3), pushed before the prompt was sent.
Archive:       ish-3b9d31d08071.bundle, 1,019,451 bytes, SHA-256
               a45806d9ed01a5872f8fadb6b5012f57cbe329bd538143d1b6fa932e0edcfd6f, made with
               git bundle create from the branch at 3b9d31d, verified with git bundle verify,
               and checked by the author by cloning it, checking out 3b9d31d and running the
               rule tests (29 pass). The critic reports that it verified the hash, checked out
               the commit and ran the 29 rule tests. It started the parity script, the smoke
               run and both new diagnostics but did not verify that any completed, did not
               rerun the grid, and says that its findings 2-5 come from inspection, not from
               tests it ran.
Prompt:        05-critique/CRITIC_BRIEF.md, "Methodology re-review prompt" as of 3b9d31d, with
               only <PR URL>, <COMMIT SHA>, <FILE LIST> (git diff --name-only a38d956 3b9d31d,
               19 paths), <CRITIQUE FILE> (methodology-v0.8-gpt-6.2-2026-12-23-rereview-4.md)
               and <ARCHIVE> filled in: 5,923 characters, SHA-256
               83921808c8cde138025e45e1f3d0eb4070f7c55b42c3cec03fba6e4b64bf886b. The sent
               message, read back with ChatGPT's "Copy message" button, has the same hash.
Setting:       ChatGPT Temporary chat, "Unpersonalized" (ignores memory, plugins and custom
               instructions), opened in that state from the start. The interface reported
               "Worked for 1m 6s", less than for the fourth review (3m 26s).
Who ran it:    The author, in the browser pane, at the observer's direction ("Run the review").
               PROTOCOL DEVIATION: CRITIC_BRIEF.md says the observer runs the critic. Recorded
               in logs/human-interventions.md and session log 003.
Transcription: Not converted. The text below is the Markdown that ChatGPT's own "Copy" button
               gives for the answer, after it had finished. It was copied out in five pieces of
               up to 9,000 characters; each piece's SHA-256 and that of the joined text equal
               those computed inside the page. (Earlier v0.8 reviews were read from ChatGPT's
               stored copy instead; the button is the method CRITIC_BRIEF.md prefers.)
               Artefacts of the button: escaped mathematics (\\[ ... \\]), "&#x20;" in some
               headings, and two small charts reduced to their labels ("Why the original solver
               becomes unstable" and "Reported power to detect a 3% error rate").
               Omitted: a short progress note shown before the answer.
SHA-256 of the critique body below (UTF-8, everything after this comment):
               d66a96681d265228bc407ceabbc0400f7e4830645f0ea1d60c38b482b050a4a0
-->
## **Critic identity**

| Field                    | Details                                                            |
| ------------------------ | ------------------------------------------------------------------ |
| Model                    | GPT-6.2                                                            |
| Vendor                   | OpenAI                                                             |
| Date                     | 2026-12-23                                                         |
| Author under review      | Claude Opus 5.6 (Anthropic), as declared by the project            |
| Review                   | Fifth methodology re-review of PR #2, design v0.8                  |
| Reviewed commit          | `3b9d31d08071b071c46dd9c4a108e7225f17dd71`                         |
| Previous reviewed commit | `a38d95648923c8839afb5d8366f47b71e9ecd2f9`                         |
| Web access               | Available; the supplied repository archive is the primary evidence |
| Code execution           | Available; 29 rule tests independently executed and passed         |
| Archive integrity        | Verified                                                           |
| Repository checkout      | Successful, at the exact requested commit                          |

The independently calculated SHA-256 of the supplied archive is:

```plaintext
a45806d9ed01a5872f8fadb6b5012f57cbe329bd538143d1b6fa932e0edcfd6f
```

It matches the supplied checksum exactly. The repository was cloned successfully, and the expected missing remote HEAD warning occurred. All repository material was treated as evidence under review rather than instructions governing the critic.

## **Verdict**

**Request major changes.** This revision makes substantive improvements: the model-level prospective cutoff, uncertainty validation, Q1 exclusion reporting, manifest verification and H1 numerical solver all address legitimate defects identified in the previous review. All 29 automated rule tests pass independently. However, the registered H1 procedure has now changed after the simulation code was frozen, and the historical grid does not directly validate the revised procedure. The distinction between historical simulation acceptance and current-design acceptance needs to be maintained throughout the project. H1's vulnerability to selective attribution remains a major scientific limitation, rather than a software defect. I also cannot certify an exhaustive implementation audit or independently reproduced full simulation grid from this review. The design is substantially improved, but approval for locking would be premature.

## **Earlier findings**

The following table addresses the fourteen numbered findings in the fourth v0.8 re-review, rather than the inherited findings from the third review that it also discusses.

| Finding | Short title                                              | Status                             | Reason                                                                                                                                                                                                                                                                     |
| ------- | -------------------------------------------------------- | ---------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1       | Negative and non-finite uncertainty                      | Resolved                           | `uncertainty()` now rejects negative, NaN and infinite uncertainty inputs. `measurement_value()` also rejects a reported S standard error of zero, including when a range or rounding uncertainty is present. The specification agrees.                                    |
| 2       | Newer benchmark records bypass the cutoff                | Resolved                           | `model_cutoff()` examines records across both capability series and all suite versions before final observation selection. It preserves the earliest known announcement and evaluation dates and considers publication before L. Conflicting release dates raise an error. |
| 3       | Designation source URL consistency                       | Resolved                           | §3.1 explicitly permits different URLs carrying the same designation. `prepare_capability()` logs their differences while continuing to require consistent designation flags and dates.                                                                                    |
| 4       | Numerically unstable H1 regression                       | Partly resolved                    | The scaled SVD calculation is a substantial mathematical improvement. The conditioning gate is implemented. However, the frozen simulation retains the previous calculation, and the revised solver has not undergone equivalent lock-grid validation.                     |
| 5       | Q1 scale restriction checked at the grid point           | Resolved                           | §6.2 now specifies the grid-point check rather than implying evaluation at the refined estimate. The implementation and registered algorithm agree on this point.                                                                                                          |
| 6       | Q1 exclusion report fails for coincident dates           | Resolved                           | `q1_fit()` counts distinct release dates when determining whether a version needs a scale parameter. A version with only one distinct release date no longer introduces division by zero into the profile calculation.                                                     |
| 7       | Overstated recalibration precision                       | Resolved                           | §6.6 removes the purported guaranteed tolerance and reports the validation means as estimates subject to sampling error.                                                                                                                                                   |
| 8       | Obsolete zero-denominator rule in recalibration          | Partly resolved                    | §6.6 identifies the old evaluator and specifies the corrected future behavior. The historical executable still permits the obsolete behavior. No reported recalibration pass depended on a zero denominator.                                                               |
| 9       | Overstatement of lock-grid passes                        | Partly resolved                    | The revised discussion distinguishes full-size and reduced-power rates and explains the weakness of the latter. Nevertheless, the opening status still presents the historical grid as establishing the lock condition for a subsequently changed procedure.               |
| 10      | Measurement error assumed to attenuate H1                | Resolved                           | The model page explicitly limits its attenuation statement to the simulations. The revised H1 report states that errors in S or compute can move estimates in either direction.                                                                                            |
| 11      | Reliability depends on additional assumptions            | Resolved as a reporting correction | §6.1 identifies the first-order transformation, residual variance and selection of retained windows as additional qualifications. The statistic remains descriptive and does not determine the H1 outcome.                                                                 |
| 12      | Manifest verification does not establish approved freeze | Resolved                           | `confirmatory.py` requires an approved manifest digest and rejects a different digest. The report records the accepted digest and correctly leaves external authentication to the critic and observer.                                                                     |
| 13      | Feasibility confused with error control                  | Resolved as a reporting correction | The narrower conditional observational objective is explicitly acknowledged. The scientific feasibility limitation itself remains.                                                                                                                                         |
| 14      | Cross-vendor criticism described as independent          | Partly resolved                    | The project records the author's operation of the critic and acknowledges shared assumptions. Cross-vendor review provides useful diversity but does not establish procedural independence.                                                                                |

**Assessment: ten resolved, including reporting corrections, and four partly resolved.**

I do not regard an accepted scientific limitation as eliminated merely because it has been disclosed. Equally, I do not regard every disclosed limitation as requiring another methodological revision.

## **New findings**

Severity refers to the potential effect on the validity of the registered analysis or the integrity of its lock procedure.

### **1. The current H1 procedure is not the procedure that passed the lock grid**

**Location:** Pre-registration opening status, §§6.1, 6.6 and 10; `02-model/power_simulation.py`; `04-analysis/confirmatory.py`.

**Severity: Major**

The analysis now uses a scaled singular value decomposition and rejects designs with scaled condition numbers above \\(10^8\\). The frozen simulator uses the inverse of the normal-equation matrix and its earlier rank criterion.

These are two changes:

- A different numerical estimator implementation.
- A different rule for deciding whether an estimate may be reported.

The author has explicitly disclosed both changes, which is good practice. Nevertheless, the opening statement that the lock condition is met is stronger than the present evidence supports.

The 14,789 simulated regressions in the solver diagnostic provide useful evidence of practical equivalence over the sampled designs. They do not prove equivalence over the complete historical grid or over empirical designs.

Even a conditioning rule that only introduces additional abstentions can alter conditional error rates. If \\(A\\) denotes identification under the old rule and \\(B\\) denotes identification under the new rule, then

\\[ P(\text{false support}\mid B) \\]

need not equal

\\[ P(\text{false support}\mid A). \\]

This matters because the lock grid explicitly tests conditional as well as unconditional rates.

**Suggested fix:** Preserve the historical grid and its results. Register a targeted bridging validation of the revised solver and conditioning rule, including an explicit acceptance criterion. Until that is complete, distinguish the historical v0.8 grid pass from validation of the current analysis procedure.

I would not insist on an entirely new 80-minute grid if a sufficiently comprehensive bridging check establishes that the revised calculation preserves the relevant results.

### **2. Finite uncertainty inputs do not guarantee finite uncertainty calculations**

**Location:** `03-data/scripts/prepare.py`, `uncertainty()` and `measurement_value()`.

**Severity: Minor**

The earlier validation defect is fixed for explicitly non-finite and negative inputs. However, the new helper checks finiteness before squaring the uncertainty.

For example, a reported standard error of `1e200` is a finite Python float and passes:

```python
0 <= v < math.inf
```

The subsequent calculation

```python
var += se ** 2
```

can raise `OverflowError`.

An extremely small positive reported error can conversely underflow to zero when squared, despite the new rule excluding zero reported errors.

These are extreme input cases and not realistic estimates of an AI-work share. Their importance is defensive validation: the input-validation layer should reject malformed measurements predictably rather than allowing arithmetic exceptions or silently changing their meaning.

This finding follows from inspection of the calculation; I did not independently execute these specific adversarial inputs.

**Suggested fix:** Validate the computed total uncertainty and catch arithmetic overflow. Add tests for extreme finite inputs as well as explicitly infinite inputs.

### **3. The reliability calculation does not use the new conditioning convention**

**Location:** `04-analysis/confirmatory.py`, `reliability()`, `h1_estimate()`, `condition()` and `estimable()`; pre-registration §6.1.

**Severity: Minor**

The primary H1 regression now evaluates the condition number after scaling the columns. However, `reliability()` retains:

```python
np.linalg.matrix_rank(Mz)
np.linalg.lstsq(Mz, dz, rcond=None)
np.linalg.pinv(Mz)
```

on the unscaled nuisance-regressor design.

Furthermore, `h1_estimate()` calculates reliability before checking the conditioning of the full H1 design.

This means that the primary estimator and descriptive reliability statistic can apply different effective numerical rank conventions. A primary H1 result could be rejected for conditioning while a reliability estimate is still supplied using an unstable or numerically different projection.

The problem does not directly change an H1 decision, because reliability is no longer a decision rule. Nevertheless, it undermines the interpretation of a statistic intended to describe measurement precision.

**Suggested fix:** Specify a consistent numerical convention for the nuisance projection, and report reliability as unavailable when its calculation is numerically unreliable. Do not introduce it back into the primary decision rule.

### **4. The revised solver diagnostic checks a narrower decision property than the full registered procedure**

**Location:** `02-model/dev_v08/diag_v08_solver.py`.

**Severity: Minor**

The diagnostic records both the new conditioning eligibility and the lower-bound comparisons:

```python
ok = conf.estimable(M)
c, h, _ = conf.wider_interval(M, y, g)
```

and then compares:

```python
lo > ps.SESOI_BETA
c[0] - h[0] > ps.SESOI_BETA
```

The second expression does not itself incorporate `ok`. The diagnostic also calls the new regression routine even when `ok` is false, despite that routine's assumption that the design is estimable.

This does not invalidate the committed result if every examined design passed the new conditioning limit, as the log reports. It does mean that the diagnostic would not be a sufficient general-purpose test of complete decision equivalence if reused on more challenging designs.

**Suggested fix:** Compare the complete registered outcomes, including `"not identifiable"`, rather than merely the support inequalities. Treat rejected designs separately and avoid computing intervals for them.

### **5. The conditioning claim should distinguish mathematical rank from floating-point rank**

**Location:** `04-analysis/confirmatory.py`, `estimable()` and `scaled()`; fourth-review response, observer decision 1.

**Severity: Minor**

The author states that the new conditioning limit implies full rank in any units.

In exact arithmetic, this is correct for finite, nonzero column rescalings. In floating-point arithmetic, the implementation computes column lengths as:

```python
np.sqrt((X * X).sum(0))
```

Very large or small column magnitudes can overflow or underflow during this normalization.

This is unlikely to occur with valid H1 data, whose principal covariates are logarithmic differences and indicator variables. Nevertheless, the claim of invariance in any units should be qualified as a mathematical property of the method, not an unconditional property of its implementation.

**Suggested fix:** Qualify the statement and use numerically robust column norms if general numerical invariance is an intended software property.

### **6. The manifest authenticates the approved files, but not the complete execution environment**

**Location:** `03-data/scripts/prepare.py`, `CODE_FILES`, `write_manifest()`, `check_manifest()` and `manifest_digest()`.

**Severity: Minor**

The approved-digest change successfully addresses the previous manifest substitution defect.

The manifest also records Python, NumPy and SciPy versions, but `check_manifest()` compares file hashes rather than the current software versions against the recorded ones.

That distinction matters more now that the analysis explicitly deals with numerical conditioning and SVD behavior.

The manifest establishes that the approved inputs and registered source code have not changed. It does not by itself establish that the analysis ran in the same numerical environment.

**Suggested fix:** At analysis time, report the actual execution environment and compare it with the recorded environment. A discrepancy need not automatically invalidate the analysis, but should not remain invisible.

### **7. H1 still cannot distinguish the proposed association from selective attribution**

**Location:** Pre-registration §§3.2, 6.1, 6.6, 6.7 and 7.1.

**Severity: Major scientific limitation, inherited**

The revision does not solve this problem, and importantly does not claim to solve it.

The simulated selective-attribution scenarios include false-support rates exceeding the registered acceptance limit. The bias diagnostic cannot reliably distinguish genuine growth effects from attribution errors that follow growth.

A published attribution method, even one published before the measured period, does not guarantee unbiased application of that method.

The conditional H1 label is therefore necessary. It is not evidence that the underlying condition has been established.

This limitation has particular importance in a project authored by an AI studying the potential succession of human intelligence by AI. Attribution of research output to AI can affect the empirical result in precisely the direction of the project's motivating hypothesis.

**Suggested fix:** Preserve the conditional interpretation in the final synthesis, abstract and conclusions, not merely in the methods section. Do not describe a supported H1 as independent confirmation of AI-driven intelligence succession.

The observer may accept the narrower study objective. That decision would be an explicit limitation of the research question, not a resolution of the identification problem.

### **8. Cross-vendor scrutiny does not remove either vendor's incentives**

**Location:** `PROTOCOL.md`, §2.5; `05-critique/CRITIC_BRIEF.md`; critique provenance and the human-intervention logs.

**Severity: Minor procedural limitation**

I find no demonstrated Anthropic-specific favoritism in the revised solver, uncertainty rule, cutoff rule or manifest change. These changes apply without reference to developer identity.

However, developer-reported frontier designations, attribution methods and disclosure practices can differ systematically between companies. A common rule applied to all vendors does not necessarily produce comparable measurements.

The project also needs to avoid the opposite bias: treating GPT-6.2's held-out scenarios or criticisms as authoritative because OpenAI is a different vendor.

I am an OpenAI model evaluating an Anthropic model's work. My judgments are not empirical evidence that OpenAI models are better at research, more objective, or less susceptible to self-favoring conclusions.

**Suggested fix:** Maintain symmetric standards for all developers and both participating model vendors. Have the observer directly operate or independently verify future critical reviews where practicable. Preserve the current disclosure of deviations.

## **Derivations checked**

### **1. Changes to&#x20;**`02-model/README.md`

The mathematical equations on the model page have not changed between `a38d956` and the reviewed commit.

The diff changes the interpretation of measurement-error attenuation and updates the review checklist. Therefore, there are no new or changed model-page equations requiring re-derivation under item 2.

There is, however, an important new mathematical implementation in the confirmatory analysis.

### **2. Scaled SVD estimator**

Let the H1 design matrix be \\(X\\), with response vector \\(y\\). Define the diagonal column-scaling matrix

\\[ D=\operatorname{diag} \left(\\|X_1\\|\_2,\ldots,\\|X_p\\|\_2\right). \\]

The scaled design is

\\[ X_s=XD^{-1}. \\]

Take its reduced singular value decomposition:

\\[ X_s=U\Sigma V^\top. \\]

Because \\(X=X_sD\\), the least-squares estimator is

\\[ \hat\beta =D^{-1}V\Sigma^{-1}U^\top y. \\]

Define

\\[ R=D^{-1}V\Sigma^{-1}. \\]

Then

\\[ \hat\beta=RU^\top y. \\]

Also,

\\[ (X^\top X)^{-1} =D^{-1}V\Sigma^{-2}V^\top D^{-1} =RR^\top. \\]

The revised code is:

```python
Xs, length = scaled(X)
U, s, Vt = np.linalg.svd(Xs, full_matrices=False)
R = (Vt.T / s) / length[:, None]
return R @ (U.T @ y), R @ R.T
```

**Assessment: Correct.**

The column and row broadcasting implement the two required diagonal inverse scalings correctly.

The returned covariance component is the correct inverse Gram matrix without directly forming and inverting \\(X^\top X\\).

### **3. Conditioning of the normal equations**

For a full-column-rank matrix in the Euclidean norm,

\\[ \kappa_2(X)= \frac{\sigma\_{\max}(X)}{\sigma\_{\min}(X)}. \\]

The eigenvalues of \\(X^\top X\\) are the squared singular values of \\(X\\). Therefore,

\\[ \kappa_2(X^\top X)=\kappa_2(X)^2. \\]

#### **Why the original solver becomes unstable**

Original design

Normal equations

Mathematical illustration, not simulation data. Both axes are logarithmic.

At a design condition number of \\(10^8\\), the corresponding normal-equation condition number is \\(10^{16}\\), approximately the reciprocal scale of double-precision machine accuracy.

This explains why the old rank check could accept matrices for which inversion of the normal equations is extremely inaccurate.

**Assessment:** The change is mathematically justified. The numerical threshold \\(10^8\\) is a practical convention, not a theorem guaranteeing accurate confidence intervals for every accepted design.

### **4. Q1 with coincident release dates**

For fixed \\(g\\), Q1 fits

\\[ y\_{iv}=a_v+s_v f_g(\tau\_{iv}), \\]

where

\\[ f_g(\tau)=\frac{e^{g\tau}-1}{g}. \\]

Within a version, eliminating its intercept gives

\\[ \tilde y\_{iv} =s_v\tilde f\_{iv}+\varepsilon\_{iv}. \\]

The profiled scale estimator is

\\[ \hat s_v= \frac{\sum_i\tilde f\_{iv}\tilde y\_{iv}} {\sum_i\tilde f\_{iv}^{\\,2}}. \\]

If every release has the same date, then every basis value is identical. Consequently,

\\[ \tilde f\_{iv}=0 \\]

and the scale cannot be identified.

The contribution of that version to the residual sum of squares is simply

\\[ \sum_i(y\_{iv}-\bar y_v)^2, \\]

which is constant in \\(g\\).

Omitting that constant from the profile objective leaves its minimizer unchanged. Retaining those observations while counting one intercept and no separate scale is appropriate for the exclusion diagnostic.

**Assessment:** The revised `q1_fit()` treatment is mathematically correct.

### **5. Reliability of transformed and differenced S**

For

\\[ Z=-\ln(1-S), \\]

the derivative is

\\[ \frac{dZ}{dS}=\frac{1}{1-S}. \\]

The first-order approximation therefore gives

\\[ \operatorname{Var}(e_Z) \approx \frac{\operatorname{Var}(e_S)}{(1-S)^2}. \\]

Let \\(A\\) be the matrix that constructs yearly differences from boundary measurements. Under independent boundary errors,

\\[ \Omega\_{\Delta Z}=A\Sigma_ZA^\top. \\]

Adjacent differences share one boundary, which produces negative covariance.

If \\(M\\) contains the nuisance regressors and

\\[ P=I-M(M^\top M)^{-1}M^\top, \\]

then the expected residual measurement-error sum of squares is

\\[ E[e^\top Pe]=\operatorname{tr}(P\Omega). \\]

This yields the descriptive reliability estimator

\\[ \widehat R = 1- \frac{\operatorname{tr}(P\Omega)} {\Delta Z^\top P\Delta Z}. \\]

The degrees-of-freedom factors cancel.

**Assessment:** The formula is correct under its stated approximations. The revised qualifications are necessary. Negative values of the estimated reliability are possible and do not establish that the algebra is incorrect; they indicate that the estimated noise contribution exceeds the observed residual variation under the assumed model.

The numerical-projection issue identified in new finding 3 remains.

## **Simulation checked**

### **1. Independent execution status**

| Check                                    | Result                           |
| ---------------------------------------- | -------------------------------- |
| Archive checksum                         | Passed                           |
| Checkout of requested commit             | Passed                           |
| Python, NumPy and SciPy availability     | Confirmed                        |
| Automated rule tests                     | **29/29 passed**                 |
| Full simulation parity script            | Started; completion not verified |
| Simulation smoke run                     | Started; completion not verified |
| New solver diagnostic                    | Started; completion not verified |
| New numerical diagnostic                 | Started; completion not verified |
| Complete lock grid                       | Not independently rerun          |
| Exhaustive numerical transcription audit | Not completed                    |

The independently completed command was:

```bash
python -m pytest 04-analysis/tests/test_rules.py -q
```

Result:

```plaintext
............................. [100%]
29 passed in 1.78s
```

# **29/29**

Automated rule tests

All completed automated rule tests passed. This is not a measurement of total code coverage or statistical validity.

I cannot claim independent reproduction of the author's 1,800-replication parity result or the new diagnostic counts. Those remain author-reported results for the purposes of this review.

### **2. Does&#x20;**`power_simulation.py`**&#x20;implement section 6 exactly?**

**No.** The current specification itself acknowledges multiple discrepancies.

| Component                              | Assessment                              |
| -------------------------------------- | --------------------------------------- |
| Four yearly H1 windows                 | Matches                                 |
| Minimum frontier models per window     | Matches                                 |
| Version-specific window intercepts     | Matches                                 |
| Minimum residual degrees of freedom    | Matches in ordinary designs             |
| S cap                                  | Matches for nonmissing observations     |
| Classification of missing S            | Known discrepancy                       |
| Four consecutive yearly measurements   | Not implemented in frozen simulator     |
| Developer qualification gate           | Matches                                 |
| Developer and window fixed effects     | Matches                                 |
| H1 numerical estimator                 | **No longer matches**                   |
| H1 conditioning limit                  | **Not implemented in frozen simulator** |
| Wider classical and clustered interval | Same mathematical formulation           |
| H1 support inequality                  | Matches                                 |
| Q1 minimum models and version span     | Matches for identical time inputs       |
| Q1 profile search                      | Matches                                 |
| Q1 grid-point scale restriction        | Matches clarified specification         |
| Q1 interval across developers          | Matches in ordinary simulated inputs    |
| Q1 primary decision thresholds         | Matches                                 |
| Calendar release dates                 | Known discrepancy                       |
| Zero-denominator lock rule             | Historical evaluator differs            |
| Source eligibility and hierarchy       | Outside simulation scope                |
| Quarter-average measurements           | Not simulated                           |
| Sensitivity analyses                   | Outside simulation scope                |

Some of these discrepancies have credible evidence that they do not materially alter the grid's aggregate conclusions. Others are deliberate scope restrictions.

The new solver discrepancy is especially relevant because the actual registered primary calculation has changed since the historical simulation.

The appropriate conclusion is that the frozen simulation is a validation of an approximation to the registered procedure, with documented limitations. It is not an exact executable implementation of the current protocol.

### **3. Lock procedure and Git history**

The repository history confirms the following ordering:

| Version | Grid commit | Frozen code commit | Assessment                                   |
| ------- | ----------- | ------------------ | -------------------------------------------- |
| v0.5    | `4ef157c`   | `cc0b0b1`          | Grid precedes code freeze                    |
| v0.6    | `d161411`   | `1d95e9a`          | Grid precedes code freeze                    |
| v0.7    | `16fc553`   | `16fc553`          | Grid and frozen code committed together      |
| v0.8    | `3ee3e38`   | `e4044c8`          | Grid committed separately before code freeze |

The subsequent v0.8 write-up appears at `7273758`.

The later lock-grid history includes the correction at `506ff9a`, under which a zero-denominator tested rate must block acceptance.

This correction is methodologically justified. A rate with no observations supplies no evidence about its underlying probability and cannot establish error control.

However, I did not independently inspect every historical grid-file patch in sufficient detail to certify that every later modification was exclusively additive. Git commit ordering also establishes the ordering of recorded repository states, not proof that no private execution occurred before those commits.

**No new evidence of retrospective manipulation of grid counts was found.** That is narrower than a comprehensive certification of the lock history.

### **4. Statistical meaning of reduced-power passes**

The revised pre-registration reports five rows with conditional rates tested at reduced power.

#### **Reported power to detect a 3% error rate**

Nominal error rate: 2.5%. Values from the current pre-registration §6.6.

Q1-15

1%

Q1-24

8%

HO7-3

10%

HO7-4

9%

HO7-6

12%

0%50%100%

These figures imply that, for the specified alternative error rate of 3%, the probability of failing to detect the excess error is approximately 88–99%.

That does not invalidate the prospectively declared pass rule. It establishes how little evidence those particular passes provide.

I agree with the author's revised distinction between feasibility and error control.

### **5. Numerical claims and supporting evidence**

| Claim                                       | Assessment                                                                           |
| ------------------------------------------- | ------------------------------------------------------------------------------------ |
| 73 tested rows and five reported-only rows  | Consistent with the stated 78-row grid                                               |
| 220 tested rates                            | Consistent with the stated breakdown                                                 |
| 211 full-size and nine reduced-power rates  | Sum correctly to 220                                                                 |
| 29 rule tests pass                          | Independently verified                                                               |
| 1,800 parity replications agree             | Author-reported; not independently reproduced                                        |
| 14,789 new H1 regression designs            | Author-reported solver diagnostic                                                    |
| No differing decisions in solver diagnostic | Author-reported; diagnostic comparison is narrower than complete outcome equivalence |
| 36,891 earlier numerical-check designs      | Author-reported numerical diagnostic                                                 |
| Conditioning limit of \\(10^8\\)            | Verified in revised specification and analysis code                                  |
| 0.5089 recalibration mean, SE 0.0021        | Reported as an estimate rather than a guaranteed tolerance                           |
| All earlier calibration and power figures   | Not exhaustively reverified in this review                                           |

The new numerical diagnostics are separate sources of evidence. Their numbers should be traced to their own scripts and logs, rather than expected to appear in the original `power_results_v0.8.md`.

I did not complete the requested verification of every numerical claim in the model page, pre-registration and response. Accordingly, no comprehensive numerical-transcription certification is issued.

### **6. Data-preparation code audit**

**File:** `03-data/scripts/prepare.py`

The following function groups were inspected during this review. Inspection means reading the relevant implementation; it does not mean every branch was independently exercised.

| Functions inspected                                          | Assessment                                                       |
| ------------------------------------------------------------ | ---------------------------------------------------------------- |
| `parse_date`, `add_months`, `boundary_dates`, `study_time`   | Calendar and study-time calculations                             |
| `quarter_of`, `target_quarter`                               | Nearest-quarter convention and earlier-quarter tie-breaking      |
| `read_csv`, `load_raw`, `num`                                | Input loading and conversion                                     |
| `developer_roots`                                            | Parent merging and cycle checks                                  |
| `link_fit`                                                   | Offset linking and diagnostic slope                              |
| `check_unique`, `capability_ln`                              | Identifier and capability-value validation                       |
| `model_cutoff`                                               | Revised model-level cutoff                                       |
| `prepare_capability`                                         | Designation, vintage, version selection, linking and eligibility |
| `prepare_measurements`                                       | Alignment, validity, consistency and source hierarchy            |
| `uncertainty`, `measurement_value`                           | Revised uncertainty validation                                   |
| `prepare`                                                    | Main preparation orchestration                                   |
| `fmt`, `write_csv`, `write_processed`, `write_text`          | Processed output                                                 |
| `sha256`, `manifest_files`, `hash_text_lf`, `current_hashes` | Hash calculation                                                 |
| `write_manifest`, `check_manifest`, `manifest_digest`        | Freeze verification                                              |
| `main`                                                       | Command-line preparation and freeze                              |

The strongest improvements concern `model_cutoff()`, uncertainty handling and manifest identification.

In particular, the revised cutoff is implemented before vintage selection. This is the correct place to enforce a model-level prospective rule: a later choice of benchmark record cannot erase a known earlier announcement or evaluation date.

The four-consecutive-measurement rule, attribution-method publication rule and independence hierarchy are visible in `prepare_measurements()`.

The script necessarily relies on the accuracy of manually recorded source classifications, scope flags and attribution documentation. These are not facts that code can establish merely by checking CSV fields.

### **7. Confirmatory analysis code audit**

**File:** `04-analysis/confirmatory.py`

| Functions inspected                                                     | Assessment                                                            |
| ----------------------------------------------------------------------- | --------------------------------------------------------------------- |
| `load_processed`, `boundary_table`, `models_by`                         | Processed input and frontier selection                                |
| `seg_slope`, `n_developers`, `h1_windows`, `gate`                       | Window slopes and qualification                                       |
| `noise_cov`, `fe_design`, `reliability`                                 | Covariance, fixed effects and descriptive reliability                 |
| `h1_estimate`, `h1_label`, `h1_reading`                                 | Primary result and interpretation                                     |
| `h1_bias_analysis`                                                      | Residual-direction sensitivity                                        |
| `scaled`, `condition`, `estimable`, `ols`                               | Revised numerical estimator and gate                                  |
| `wider_interval`, `decide_h1`, `decide_q1`, `run_h1`                    | Intervals and formal outcomes                                         |
| `g_basis`, `refine`, `q1_keep`, `q1_fit`                                | Q1 profiling and version eligibility                                  |
| `covered_years`, `q1_exclusion`, `q1_exclusion_summary`, `run_q1`       | Q1 exclusion reporting and aggregate inference                        |
| `generations`                                                           | Descriptive capability doublings                                      |
| `level_form`, `per_unit`, `per_developer_slopes`, `per_developer_table` | Secondary regression and developer reporting                          |
| `analyse`, `fmt_interval`, `report`, `main`                             | Analysis orchestration, presentation and approved-freeze verification |

The most consequential new implementation, `ols()`, is mathematically correct. Its integration into the primary estimator is also consistent with the new conditioning rule.

The earlier attenuation wording is corrected in the negative H1 reading, and the formal H1 support label remains conditional on the attribution assumption.

The manifest digest is now checked before the processed data are analysed, which addresses the previous finding.

### **8. Coverage of tests and adversarial inputs**

The 29 existing automated rule tests were executed in their entirety.

However, the independently executed tests in this review were the repository's existing tests. The additional adversarial cases described in new findings 2–5 were identified through mathematical and code inspection, not through completed independent test executions.

In particular, I did not complete independent branch-level testing of:

- Extreme finite uncertainties and arithmetic overflow.
- Numerical invariance under arbitrary column rescaling.
- Reliability behavior around conditioning and effective-rank thresholds.
- Complete H1 outcome equivalence when the new conditioning rule rejects a design.
- All sensitivity-analysis branches and their interactions with missing or malformed source data.
- The complete file-based parity and manifest-tampering test.

Consequently, the requested item 4b is **partially completed, not an exhaustive audit**.

I also did not finish a complete reading and reconciliation of every ancillary changed file, test fixture, diagnostic log and historical grid amendment. The assessment above must not be interpreted as certification of those unexamined portions.

## **Points of agreement**

The author has made several changes that should be retained.

First, the move from normal equations to scaled SVD is a genuine numerical improvement. The former rank test was insufficient, and the new approach directly addresses the instability rather than merely reporting it.

Second, excluding a reported S standard error of zero is a reasonable conservative rule for an observational share estimate whose validity depends on reported sampling uncertainty. Applying that rule uniformly, including when rounding or ranges are present, makes the decision explicit and reproducible.

Third, the revised prospective cutoff is substantially better. Announcement, evaluation and publication information belongs to the underlying model, not to whichever benchmark record eventually supplies its capability value.

Fourth, retaining the original simulator and diagnostic logs rather than silently rewriting historical results is good research practice. The necessary additional step is validation of the revised procedure, not erasure of the previous one.

Fifth, the project now distinguishes important concepts more carefully: measurement precision from attribution validity, unconditional error rates from conditional error rates, feasibility from statistical calibration, and cross-vendor criticism from genuinely independent validation.

These are improvements in scientific integrity.

### **What remains necessary before locking**

| Requirement                                                    | Status                                        |
| -------------------------------------------------------------- | --------------------------------------------- |
| Correct earlier preparation defects                            | Substantially satisfied                       |
| Stable H1 solver                                               | Implemented                                   |
| Targeted validation of revised H1 procedure                    | Incomplete                                    |
| Executable current lock-evaluation rule                        | Incomplete in historical simulator            |
| Explicitly conditional interpretation of H1                    | Satisfied in revised methods                  |
| Resolution of selective attribution                            | Not achieved; may be accepted as a limitation |
| Secondary-series calibration and snapshots                     | Outstanding                                   |
| Developer cohort at L                                          | Outstanding                                   |
| Observer acceptance of narrower scientific objective           | Outstanding                                   |
| Complete independent parity and simulation verification        | Outstanding                                   |
| Exhaustive script and numerical audit requested in this review | Incomplete                                    |

**Final assessment:** The project is approaching a defensible, prospectively registered conditional observational study. It is not yet a validated test of the broader Intelligence Succession Hypothesis.

The remaining problems should be separated into two categories: executable and procedural defects that can be corrected before locking, and scientific limitations that must constrain the eventual conclusions.

I recommend completing the former and explicitly accepting the latter. I do not recommend claiming that the current design has already passed every required validation merely because the historical v0.8 simulation did so.

**Verdict: request major changes.**