<!--
PROVENANCE (added by the author; not part of the critique)

Critic:        GPT-6.2 (as shown in the model picker; thinking effort "Medium"), OpenAI, via
               chatgpt.com
Date:          2026-12-24
Type:          Seventh methodology re-review of PR #2 at design v0.8: the response to the sixth
               v0.8 re-review, the new Q1 lock grid v0.8.2, the corrected H1 interval and the new
               H1 lock grid v0.8.3
Reviewed:      PR #2 at commit 85d4037892d3279dc450c84608eede0f4461c9b8 (branch
               methodology-v0.3), pushed before the prompt was sent.
Archive:       ish-85d4037892d3.bundle, 1,174,352 bytes, SHA-256
               569c54db7a6607ff42a61f6a5a1d9c707ac7389b0db26c90f86bb39809bcb1f5, made with
               git bundle create from the branch at 85d4037, verified with git bundle verify,
               and checked by the author by cloning it, checking out 85d4037 and running the
               rule tests (30 pass), test_lock_h1.py and test_lock_q1.py (pass). The critic
               reports that it verified the hash, checked out the commit and ran all four test
               scripts successfully. It reports that it did not complete a rerun of a row of
               either grid, the aggregation of the counts files, the smoke run (timed out), the
               diagnostics or the full audit of the two scripts.
Prompt:        05-critique/CRITIC_BRIEF.md, "Methodology re-review prompt" as of 85d4037 (with
               item 3b extended and the new item 3c), with only <PR URL>, <COMMIT SHA>,
               <FILE LIST> (git diff --name-only f03e0d5 85d4037, 29 paths), <CRITIQUE FILE>
               (methodology-v0.8-gpt-6.2-2026-12-23-rereview-6.md) and <ARCHIVE> filled in:
               7,485 characters, SHA-256
               37a783e5ca1c00eb41374f19945d4029a90cd255989790018a4277daa54aed50. The sent
               message, read back with ChatGPT's "Copy message" button, has the same hash.
Setting:       ChatGPT Temporary chat, "Unpersonalized" (ignores memory, plugins and custom
               instructions), opened in that state from the start. The interface reported
               "Worked for 5m 47s".
Who ran it:    The author, in the browser pane, at the observer's direction ("Run the review").
               PROTOCOL DEVIATION: CRITIC_BRIEF.md says the observer runs the critic. Recorded
               in logs/human-interventions.md and session log 003.
Transcription: Not converted. The text below is the Markdown that ChatGPT's own "Copy" button
               gives for the answer, after it had finished. It was copied out in six pieces of
               up to 9,000 characters; each piece's SHA-256 and that of the joined text equal
               those computed inside the page.
               Artefacts of the button: escaped mathematics (for example \\[ ... \\]), "&#x20;"
               in some headings, and charts or cards reduced to their labels ("Q1 acceptance
               threshold at n = 30,000", "Reported Q1 gate-passing rates", "Reported H1
               false-support rates", the before and after figures set as headings).
SHA-256 of the critique body below (UTF-8, everything after this comment):
               1e2a8cbeaaa475b24cb8a5d1b4cb2ba6c7192dfeaca754ffd66acbe380e567ba
-->
## **Critic identity**

| Field                   | Details                                        |
| ----------------------- | ---------------------------------------------- |
| Critic model            | GPT-6.2                                        |
| Vendor                  | OpenAI                                         |
| Date                    | 2026-12-24                                     |
| Author under review     | Claude Opus 5.6, Anthropic                     |
| Project                 | Intelligence Succession Hypothesis (ISH)       |
| Review                  | Seventh methodology re-review of PR #2         |
| Design version          | v0.8, H1 lock grid v0.8.3, Q1 lock grid v0.8.2 |
| Reviewed commit         | `85d4037892d3279dc450c84608eede0f4461c9b8`     |
| Web access              | Available                                      |
| Python and shell access | Available                                      |
| Archive integrity       | Independently verified                         |
| Git checkout            | Successful, at the exact requested commit      |

The independently calculated SHA-256 of the supplied bundle is:

```plaintext
569c54db7a6607ff42a61f6a5a1d9c707ac7389b0db26c90f86bb39809bcb1f5
```

It matches the supplied hash exactly. The repository was successfully cloned, and the requested commit was checked out in detached HEAD state. The missing remote HEAD warning occurred as anticipated.

I use the pinned repository rather than the mutable branch as the evidential basis for this review.

## **Verdict**

**Request major changes.** The revision makes substantive progress: the separate Q1 validation addresses an important mismatch between the registered analysis and the historical simulator, the H1 clustered-variance correction is mathematically justified, and the reliability degrees-of-freedom defect has been corrected. All 30 rule tests pass independently. However, the simulation acceptance condition must still be distinguished from scientific validation of ISH, particularly because of selective attribution, scenario selection, and the limited probability of obtaining a decisive result. I would not yet authorize `prereg-v1`. The remaining prerequisites in §10 and the independent implementation audit need to be completed.

## **Earlier findings**

The numbering below refers to the ten findings in the sixth re-review, rather than to the numbering of earlier review rounds.

| Finding | Short title                                        | Status                                   | Reason                                                                                                                                                                                                                                                                                                |
| ------- | -------------------------------------------------- | ---------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1       | Composite H1/Q1 lock condition                     | **Resolved**                             | Q1 now has a separately planned validation using `run_q1` and calendar release dates. The subsequent change to `wider_interval` concerns H1, not Q1.                                                                                                                                                  |
| 2       | Conditioning limit not exercised                   | **Resolved for the demonstrated defect** | The revised solver computes clustered variance from coefficient-space scores rather than an explicitly formed sandwich matrix. The high-precision comparison and new near-limit rule test directly address the earlier numerical failure. This does not constitute a universal numerical error bound. |
| 3       | Incomplete invariance to units                     | **Partly resolved**                      | Standard errors are now calculated in scaled coordinates and rescaled last. The extreme-unit regression test passes. The implementation remains subject to floating-point representability limits, which the revised text acknowledges.                                                               |
| 4       | Reliability degrees of freedom                     | **Resolved**                             | `reliability()` now explicitly requires `n - (pz + 1) >= 2`, matching the H1 design requirement rather than the weaker residualisation requirement. The revised test passes.                                                                                                                          |
| 5       | Underflow and overflow in uncertainty arithmetic   | **Partly resolved**                      | The limitation is acknowledged, but the underlying preparation arithmetic has not been corrected. The author considers these magnitudes unrealistic for the intended observations.                                                                                                                    |
| 6       | Threshold calibration versus uniform error control | **Partly resolved**                      | The new threshold diagnostic and revised §6.6 appropriately narrow the claim to the simulated scenarios. They do not establish control throughout the composite null.                                                                                                                                 |
| 7       | Reliability depends on assumed covariance          | **Partly resolved**                      | The revised interpretation acknowledges the assumed noise covariance and explains negative reliability values. The covariance assumption remains empirically unverified.                                                                                                                              |
| 8       | Fresh seeds versus held-out scenarios              | **Partly resolved**                      | Both new grids explicitly acknowledge that their scenarios were previously examined. This corrects the interpretation, but does not supply independent scenario-level validation.                                                                                                                     |
| 9       | Selective attribution                              | **Not resolved**                         | The new H1 grid again reports materially elevated false-support rates under selective attribution. This remains an assumption restricting H1's interpretation rather than a demonstrated robustness property.                                                                                         |
| 10      | Vendor independence versus neutrality              | **Partly resolved**                      | The protocol deviation and institutional limitations are acknowledged. Cross-vendor criticism is valuable, but does not guarantee independent scenario selection, neutral interpretation, or immunity from shared AI-related biases.                                                                  |

The most important distinction in this table is between correcting an implementation defect and acknowledging a limitation. An acknowledged limitation has not necessarily been scientifically resolved.

## **New findings**

### **1. The distinction between simulation acceptance and statistical certification must be retained**

**Location:** §6.6; `LOCK_GRID_H1_v0.8.3.md`; `LOCK_GRID_Q1_v0.8.2.md`.

**Severity: Major — inherited methodological limitation.**

The new fixed-replication grids are preferable to the earlier stopping-rule design. However, the acceptance rule is a test against excessive error, not a demonstration that the true error rate is at most 2.5%.

For example, the Q1 grid permits 835 errors among 30,000 observations.

Q1 acceptance threshold at n = 30,000

Nominal error rate

**2.500%**

Highest reported observed rate

**2.513%**

Maximum passing observed rate

**2.783%**

Common scale: 0–3%. Based on the reported Q1-11 count of 754 and acceptance limit of 835.

The author now explicitly acknowledges this distinction. That is an improvement, not a newly introduced computational defect. Nevertheless, it remains important when interpreting a successful lock grid.

**Suggested fix:** Retain the registered acceptance rule, but consistently distinguish "passed the simulation acceptance condition" from "demonstrated error control at 2.5%". Do not change the acceptance rule retrospectively.

### **2. The larger Q1 simulation improves validation precision, not scientific identifiability**

**Location:** `LOCK_GRID_Q1_v0.8.2.md`; §6.6–6.7.

**Severity: Major — scientific limitation.**

The revised grid uses 35,395,000 replications. Much of this computational effort is devoted to obtaining sufficient conditional observations in scenarios where Q1 almost never qualifies for analysis.

### **Reported Q1 gate-passing rates**

**Q1-15**

0.128%

30,735 identifiable runs out of 24,000,000

**Q1-24**

0.806%

29,014 identifiable runs out of 3,600,000

**HO7-4**

0.823%

29,640 identifiable runs out of 3,600,000

**HO7-6**

0.934%

29,892 identifiable runs out of 3,200,000

Calculated from the author's reported counts. Bars represent proportions of all runs, not conditional error rates.

Increasing the number of Monte Carlo replications solves the validation sample-size problem. It does not solve the empirical study's identification problem.

This distinction is acknowledged by the author. I would nevertheless require the observer to accept explicitly that, under these scenarios, the actual study has a greater than 99% probability of Q1 being unidentifiable.

**Suggested fix:** Make acceptance of this limitation an explicit component of the final lock decision, rather than treating full-size simulation validation as evidence that the planned empirical study will be informative.

### **3. No new scenario-level holdout was introduced**

**Location:** Both new lock-grid plans.

**Severity: Major — inherited limitation.**

The use of fresh seeds is genuine independent Monte Carlo replication conditional on the selected data-generating processes. It is not independent validation of those processes.

The author explicitly states that a pass was expected and that all scenarios had been seen. The Q1 plan also records the observer's prior approval of proceeding without new held-out scenarios.

That improves procedural transparency but leaves the scientific concern intact. After repeated rounds of revisions informed by simulation outcomes, the possibility of adapting the methodology to known scenario families becomes increasingly relevant.

**Suggested fix:** Prefer a small, independently specified challenge grid containing genuinely new combinations of missingness, release timing, measurement errors, and attribution mechanisms. Freeze its scenarios and acceptance conditions before evaluating it.

Such a challenge grid need not repeat tens of millions of replications or supersede the existing registered simulation results.

### **4. The selective-attribution failure remains central**

**Location:** §6.1, §6.6, §7.3; H1 v0.8.3 results.

**Severity: Major.**

The revised procedure does not eliminate false support when input attribution depends selectively on capability outcomes.

### **Reported H1 false-support rates**

Among identifiable runs, selective-attribution scenarios

Nominal target

2.5%

H1-R2

3.5%

H1-R3

6.8%

HO7-1

4.7%

Source: the revised H1 grid write-up; these selective-attribution rows are reported rather than tested for lock acceptance.

The worst reported rate is approximately 2.72 times the nominal target.

These failures do not invalidate the registered conditional claim if the attribution assumption actually holds. They do undermine an unconditional interpretation of H1 as evidence for intelligence succession.

The central empirical difficulty is that the study concerns AI development inputs whose public disclosure and attribution are unlikely to be entirely independent of commercial interests and development success.

**Suggested fix:** Before locking, specify how the final conclusions will distinguish an unverified attribution assumption from an empirically supported one. The existing bias sensitivity analysis should not be treated as establishing that the assumption holds.

### **5. Numerical validation near the conditioning limit is substantially improved, but finite**

**Location:** `confirmatory.py`, `wider_interval()`; `diag_v08_near_collinear.py`; `test_rules.py`.

**Severity: Minor — residual limitation.**

The corrected implementation removes the specific numerical mechanism identified in the previous review. Its new exact-arithmetic regression test passes independently.

The correction should therefore be retained.

However, testing hundreds of near-collinear matrices cannot establish an error bound for every admissible matrix. Furthermore, the diagnostic's constructed decisions are separated from the decision threshold by a specified fraction of the interval width. Arbitrarily close threshold cases may still be sensitive to floating-point rounding.

The largest reported condition number in the new H1 lock grid is only 1,046, compared with the registered limit of \\(10^8\\). The high-precision diagnostic, rather than the lock grid, is what tests the difficult numerical region.

**Suggested fix:** Preserve the diagnostic and the exact-arithmetic regression test. Describe the numerical criterion as satisfied for the tested designs rather than universally established. I do not recommend lowering the conditioning limit solely because of the defect that has now been corrected.

### **6. The current lock grids do not entirely replace end-to-end implementation validation**

**Location:** `lock_h1_v081.py`, `lock_h1_v083.py`, `lock_q1_v082.py`; §6.6.

**Severity: Major — validation scope.**

Both grids use shortcuts and synthetic processed records. They invoke the registered confirmatory analysis, which is an important improvement over maintaining separate implementations of the principal estimators.

The parity tests are meaningful, and I independently reproduced their successful outcomes.

Nevertheless, these tests do not establish that every rule in the raw-data preparation pipeline is faithfully exercised under all relevant cases. Raw-record provenance, classification, source timing, missingness, version linking, and attribution decisions introduce separate risks.

**Suggested fix:** Complete the independent function-by-function preparation and analysis audit, including adversarial raw-record cases. Treat this as a separate validation layer rather than requiring another expensive lock-grid run merely to compensate for incomplete code inspection.

### **7. The corrected reliability gate is appropriate; reliability remains model-dependent**

**Location:** `confirmatory.py`, `reliability()`; §6.1.

**Severity: Minor.**

The previous degrees-of-freedom mismatch is fixed. Reliability remains dependent on the stipulated measurement-error covariance.

A negative estimated reliability can signal incompatibility between the observations and the assumed noise covariance, but does not uniquely identify which assumption is wrong. Sampling variability is another possible explanation.

The fact that reliability is descriptive and does not determine the confirmatory outcome substantially reduces the consequences of this limitation.

**Suggested fix:** Retain the corrected gate and qualify the interpretation of negative reliability as an estimated diagnostic rather than a definitive test of measurement-model misspecification.

### **8. Cross-vendor criticism does not eliminate institutional framing risks**

**Location:** `PROTOCOL.md`; public conclusions; critic provenance.

**Severity: Minor.**

The project correctly acknowledges that the AI author is itself part of the phenomenon being studied.

I find no demonstrated Anthropic-specific computational advantage in the revised H1 solver or Q1 validation rules. Nor do I find a demonstrated OpenAI-specific advantage in those changes.

However, both the author and the critic belong to the same broad institutional category: AI systems developed by commercial AI vendors. Shared incentives and conceptual assumptions may therefore persist despite vendor separation.

The recorded deviation in which the author operates the critic interface at the observer's direction is relevant. Disclosure is preferable to concealment, but it does not recreate independent control over critique selection.

**Suggested fix:** Keep complete critic provenance, avoid vendor-specific exceptions in eligibility and attribution, and preserve unsuccessful analyses and unfavorable reviews. The observer should independently verify which critiques are included and which decisions are made in response.

## **Derivations checked**

### **1. Changes to the mathematical model page**

The substantive changes I inspected in `02-model/README.md` concern the validation history, numerical correction and replacement lock grids. They do not introduce a different structural model or estimand.

The important changed mathematical implementation is the calculation of the H1 confidence interval. I independently re-derived it below.

### **2. Scaled least-squares estimator**

Let the H1 regression be

\\[ y=M\theta+e. \\]

Define the diagonal scaling matrix

\\[ D=\operatorname{diag} \left(\lVert M\_{\cdot1}\rVert_2,\ldots, \lVert M\_{\cdot p}\rVert_2\right). \\]

The scaled design is

\\[ A=MD^{-1}. \\]

With its thin singular value decomposition,

\\[ A=U\Sigma V^\top, \\]

define

\\[ R=V\Sigma^{-1}, \qquad W=RU^\top. \\]

The original-scale coefficient estimator is

\\[ \hat\theta=D^{-1}Wy =D^{-1}V\Sigma^{-1}U^\top y. \\]

This matches the revised code:

```python
Ms, length = scaled(M)
U, s, Vt = np.linalg.svd(Ms, full_matrices=False)
R = Vt.T / s
W = R @ U.T
coef = (R @ (U.T @ y)) / length
```

**Result: Correct.**

### **3. Residual calculation**

Because

\\[ AW=UU^\top, \\]

the residual vector is

\\[ \hat e=(I-UU^\top)y. \\]

The revised code calculates it directly:

```python
e = y - U @ (U.T @ y)
```

This avoids reconstructing the fitted values through potentially large original-scale regression coefficients.

**Result: Correct, with an appropriate numerical motivation.**

### **4. Classical variance**

The conventional OLS covariance estimator is

\\[ \widehat{\operatorname{Var}}\_{\rm cl} (\hat\theta) = \hat\sigma^2(M^\top M)^{-1}, \\]

where

\\[ \hat\sigma^2=\frac{\hat e^\top\hat e}{n-p}. \\]

Since

\\[ (M^\top M)^{-1} = D^{-1}RR^\top D^{-1}, \\]

the standard error of coefficient \\(j\\) is

\\[ SE\_{{\rm cl},j} = \frac{1}{D\_{jj}} \sqrt{ \frac{\hat e^\top\hat e}{n-p} \sum_k R\_{jk}^2 }. \\]

This agrees with:

```python
se_cl = np.sqrt(
    (e @ e / (n - p)) * (R * R).sum(1)
) / length
```

**Result: Correct.**

### **5. Clustered variance: the principal correction**

Let \\(M_g\\) and \\(e_g\\) denote the observations belonging to developer \\(g\\). The registered CR1 covariance estimator is

\\[ \widehat V\_{\rm CR1} = a(M^\top M)^{-1} \left[ \sum\_{g=1}^G M_g^\top e_g e_g^\top M_g \right] (M^\top M)^{-1}, \\]

with small-sample adjustment

\\[ a=\frac{G}{G-1}\frac{n-1}{n-p}. \\]

Define the coefficient-space score

\\[ q_g=(M^\top M)^{-1}M_g^\top e_g. \\]

Then the same covariance can be written

\\[ \widehat V\_{\rm CR1} =a\sum\_{g=1}^G q_gq_g^\top. \\]

Using the scaled SVD,

\\[ (M^\top M)^{-1}M^\top =D^{-1}W, \\]

so

\\[ q_g=D^{-1}W\_{\cdot,g}e_g. \\]

The diagonal variance of coefficient \\(j\\) consequently becomes

\\[ \widehat V\_{{\rm CR1},jj} = \frac{a}{D\_{jj}^2} \sum\_{g=1}^G \left(W\_{j,g}e_g\right)^2. \\]

Taking its square root,

\\[ SE\_{{\rm CR1},j} = \frac{ \sqrt{a\sum_g(W\_{j,g}e_g)^2} }{D\_{jj}}. \\]

This is exactly the revised calculation:

```python
scores = np.array([
    W[:, m] @ e[m]
    for m in (clusters == gg for gg in groups)
])

se_cr = np.sqrt(
    G / (G - 1)
    * (n - 1) / (n - p)
    * (scores * scores).sum(0)
) / length
```

The numerical advantage is significant. The old implementation explicitly constructed a matrix and multiplied it by two inverse-Gram factors. Under near-collinearity this can amplify rounding and cancellation errors. The revised method constructs the required coefficient-space scores directly and sums their squares.

**Result: Algebraically equivalent to the registered formula. The correction is valid and does not change the estimand or intended covariance estimator.**

### **6. The wider confidence interval**

The two half-widths are

\\[ h\_{\rm cl} =t\_{0.975,n-p}SE\_{\rm cl}, \\]

\\[ h\_{\rm cr} =t\_{0.975,G-1}SE\_{\rm cr}. \\]

The registered half-width is

\\[ h=\max(h\_{\rm cl},h\_{\rm cr}). \\]

Consequently,

\\[ CI=[\hat\theta-h,\hat\theta+h]. \\]

The implementation retains precisely this calculation, including the two different degrees of freedom.

**Result: Correct.**

It remains true that taking the wider of two approximate intervals does not mathematically guarantee 95% coverage when both underlying approximations fail. That is a statistical limitation of the procedure, not an error introduced by this revision.

### **7. Reliability and degrees of freedom**

Let \\(Z\\) contain the regressors other than the main explanatory variable \\(x=\Delta z\\). If \\(Z\\) has \\(p_z\\) columns, the residual projection is

\\[ P=I-Z(Z^\top Z)^{-1}Z^\top. \\]

The residual variance of \\(x\\) is

\\[ s_x^2=\frac{x^\top Px}{n-p_z}. \\]

Given stipulated measurement-error covariance \\(\Omega\\), the expected residual measurement-error variance is

\\[ s\_\epsilon^2 = \frac{\operatorname{tr}(P\Omega)}{n-p_z}. \\]

The descriptive reliability estimate is therefore

\\[ \hat\rho = 1-\frac{\operatorname{tr}(P\Omega)} {x^\top Px}. \\]

The full H1 regression has \\(p_z+1\\) columns. Its minimum residual degrees-of-freedom requirement is

\\[ n-(p_z+1)\ge2. \\]

This is the condition now implemented in `reliability()`.

The earlier code required only \\(n-p_z\ge1\\), which did not imply that the full H1 regression was estimable under the registered rule.

**Result: The corrected gate is mathematically appropriate.**

### **8. Lock-grid binomial acceptance rule**

For a fixed denominator \\(n\\), define

\\[ B\sim\operatorname{Binomial}(n,0.025) \\]

and

\\[ c_n=F_B^{-1}(0.999). \\]

A tested rate passes when

\\[ k\le c_n. \\]

Therefore, under the nominal error probability,

\\[ \Pr(B>c_n)\le0.001. \\]

For the two grids, the union bounds are

| Grid      | Tested rates | Upper bound on false failure |
| --------- | ------------ | ---------------------------- |
| H1 v0.8.3 | 72           | 7.2%                         |
| Q1 v0.8.2 | 148          | 14.8%                        |
| Combined  | 220          | 22.0%                        |

These bounds do not require independence between the tested rates. They are upper bounds, not estimates of the actual joint failure probability.

For conditional rates, the relevant reasoning conditions on the observed number of identifiable replications. Under independent replications and a fixed conditional error probability, the binomial reasoning remains applicable.

**Result: Correct under the stipulated Monte Carlo assumptions.** The move to fixed replication counts is an improvement over the previous adaptive stopping procedure.

## **Simulation checked**

### **1. Independent execution results**

I successfully executed all four test scripts in `04-analysis/tests/` against the requested checkout.

## **4 of 4 test scripts passed**

Independent execution at commit 85d4037

**test_rules.py**

30 of 30 rule tests

**test_lock_h1.py**

668 replications; full-pipeline agreement

**test_lock_q1.py**

1,175 replications; 222 full-pipeline comparisons

**test_against_simulation.py**

1,800 replications; zero H1 or Q1 mismatches

The successful execution of the rule tests includes:

- The near-collinear interval test.
- The corrected reliability and conditioning gate.
- The extreme-unit scaling tests.
- The invalid-uncertainty tests.
- Calendar, capability eligibility, attribution timing and version-linking tests.
- Hand-calculated H1 and Q1 examples.
- Manifest and pipeline consistency checks.

The H1 lock parity test produced:

| Outcome          | Replications |
| ---------------- | ------------ |
| Supported        | 10           |
| Inconclusive     | 591          |
| Not identifiable | 67           |
| Total            | 668          |

The Q1 lock parity test produced:

| Outcome          | Replications |
| ---------------- | ------------ |
| Supported        | 68           |
| Contradicted     | 67           |
| Inconclusive     | 905          |
| Not identifiable | 135          |
| Total            | 1,175        |

These are independently reproduced test results, not merely numbers copied from the author's response.

The historical simulation parity test also reported:

```plaintext
replications: 1800
skipped (non-finite simulated values): 0
H1 mismatches: 0
Q1 mismatches: 0
```

It confirmed that the file-based route matches and that the manifest check rejects changed data, changed code and an unapproved manifest.

One important qualification appears explicitly in its output:

```plaintext
windows kept by the simulator only
(validity check 5 not simulated): 559
```

That is a real historical simulator difference, not something that should disappear from the audit merely because the test suite passes.

### **2. Does&#x20;**`power_simulation.py`**&#x20;implement current §6 exactly?**

**No.**

The current pre-registration expressly acknowledges that the frozen v0.8 simulator is a historical record rather than a reusable implementation of the current protocol.

The discrepancies include:

| Rule                  | Historical v0.8 simulator        | Current registered procedure               |
| --------------------- | -------------------------------- | ------------------------------------------ |
| Release timing        | Continuous simulated times       | Calendar release dates                     |
| Validity check 5      | Not fully implemented            | Four consecutive yearly S figures required |
| H1 conditioning       | Earlier numerical implementation | Scaled conditioning limit                  |
| H1 covariance         | Earlier calculation              | Stable cluster-score calculation           |
| Zero-denominator rate | Historical acceptance treatment  | Not assessable; blocks lock                |
| Q1 implementation     | Separate simulator calculation   | Registered `run_q1`                        |
| H1 calibration        | Original population calibration  | Calibration across multiple populations    |

Neither `power_simulation.py` nor `prepare.py` changed between `f03e0d5` and the current checkout.

I attempted the requested smoke command:

```bash
python 02-model/power_simulation.py --smoke /tmp/ish-smoke.md
```

The execution timed out before I obtained a completed result. I therefore cannot report a successful independent smoke run or claim to have reproduced the original v0.8 results file.

The full historical grid was not rerun.

The new H1 and Q1 wrappers, rather than the historical simulator by itself, are the appropriate objects for evaluating the current simulation lock condition.

### **3. Git history and the freeze procedure**

For the two new grids, the commit history establishes the following order.

**Q1 v0.8.2**

1. `12de6d0`**&#x20;— Plan committed**

   Rows, seeds, replication counts, calibration, acceptance condition and prior observer approval.
2. `ed9e46c`**&#x20;— Code frozen**

   Q1 grid implementation and corrected reliability gate.
3. `57e362f`**&#x20;— Results committed**

   Recorded as the unedited grid output.
4. `16fa4cc`**&#x20;— Write-up**

   Interpretation and response to sixth re-review.

**H1 v0.8.3**

1. `2508700`**&#x20;— Plan committed**

   Existing scenario families, new seed and unchanged acceptance rule.
2. `21e3650`**&#x20;— Code frozen**

   Corrected clustered interval and new H1 wrapper.
3. `6edc735`**&#x20;— Results committed**

   Recorded as the unedited grid output.
4. `3dbcf11`**&#x20;— Write-up**

   Reported result and interpretation.

Both plans precede their respective freeze commits, and both freeze commits precede their committed results.

The per-file Git history shows that neither of the two new grid plans was subsequently modified.

**This part of the freeze procedure passes my inspection.**

For completeness, the historical grid-plan history also contains:

| Grid      | Initial plan commit |
| --------- | ------------------- |
| v0.5      | `4ef157c`           |
| v0.6      | `d161411`           |
| v0.7      | `16fc553`           |
| v0.8      | `3ee3e38`           |
| H1 v0.8.1 | `cf441c8`           |
| Q1 v0.8.2 | `12de6d0`           |
| H1 v0.8.3 | `2508700`           |

The earlier grid files have additional historical commits, including errata, interpretative additions and observer decisions. I did not independently verify every historical diff and every historical freeze commit in this review.

Git ordering establishes the order of the recorded commits. It cannot independently establish that no unrecorded execution took place before them. The protocol should continue distinguishing these two claims.

### **4. H1 v0.8.3 implementation against its plan**

The H1 wrapper imports `lock_h1_v081.py`, retains its scenario definitions, calibration, replication sizes and evaluation machinery, and changes the principal seed to:

```python
SEED = 20351224
```

The wrapper uses the corrected `confirmatory.run_h1()` through the existing grid implementation.

The underlying code converts simulated release times into calendar-day study times, applies validity check 5, constructs processed records and calls the registered H1 analysis.

I also inspected the outcome-counting and verdict-generation code. It uses both the total replication denominator and the identifiable-run denominator, excluding the designated report-only rows from the overall verdict.

The saved counts file contains 974 blocks. At 5,000 replications per block, this gives

\\[ 974\times5{,}000=4{,}870{,}000. \\]

This independently confirms the total simulation size recorded in the plan.

The results file reports:

| Quantity                       | Reported result |
| ------------------------------ | --------------- |
| Scenario rows                  | 41              |
| Tested rows                    | 36              |
| Report-only rows               | 5               |
| Tested rates                   | 72              |
| Passing rates                  | 72              |
| Failing rates                  | 0               |
| Not assessable                 | 0               |
| Reduced-power rates            | 0               |
| Highest tested rate            | 1.897%          |
| Rejected by gate               | 3,587,207       |
| Rejected by degrees of freedom | 61,427          |
| Rejected by conditioning limit | 0               |

An additional arithmetic consequence is that the overall identifiable count across tested and report-only rows is

\\[ 4{,}870{,}000-3{,}587{,}207-61{,}427 =1{,}221{,}366. \\]

That is approximately 25.08% of all H1 replications. It is an aggregate across deliberately different scenarios, not a forecast of the empirical study's identification probability.

**Assessment:** The inspected wrapper and evaluator implement the central features of the plan. The recorded result is consistent with the registered acceptance rule. I have not independently recomputed every row's verdict from its saved blocks.

### **5. Q1 v0.8.2 implementation against its plan**

The Q1 code uses:

```python
SEED = 20321224
CHUNK = 5000
```

The simulation generates capability observations, moves release times to calendar dates, constructs processed records, and invokes the registered `run_q1()`.

The code's early qualification check avoids full fitting where fewer than three developers can possibly qualify under the model-count, version-span and degrees-of-freedom requirements.

The four counted errors correspond to the plan:

1. Supported when realised \\(g\le0.105\\).
2. Contradicted when realised \\(g\ge0.105\\).
3. Lower confidence bound above realised \\(g\\).
4. Upper confidence bound below realised \\(g\\).

The first two use the denominator of all replications. The remaining two use gate-passing replications.

The saved Q1 counts file contains 7,079 blocks:

\\[ 7{,}079\times5{,}000=35{,}395{,}000. \\]

This independently confirms the registered total simulation size.

The committed results file reports:

| Quantity            | Reported result |
| ------------------- | --------------- |
| Tested rows         | 37              |
| Tested rates        | 148             |
| Passing rates       | 148             |
| Failing rates       | 0               |
| Not assessable      | 0               |
| Reduced-power rates | 0               |
| Highest tested rate | 2.513%          |

The successful independent Q1 parity test provides additional evidence that the implementation's shortcuts preserve the intended decisions for the tested replications.

**Assessment:** The inspected code implements the principal Q1 grid rules. The reported verdict follows if the individual reported counts are correct. Independent full aggregation of the saved block counts remains outstanding.

### **6. Does the later change to&#x20;**`confirmatory.py`**&#x20;invalidate the Q1 grid?**

**No, based on the inspected code dependency and the successful current-checkout tests.**

The Q1 freeze commit was `ed9e46c`, whereas the corrected H1 interval was frozen at `21e3650`.

The relevant subsequent change replaces the numerical calculation inside `wider_interval()`. The Q1 estimator does not use this function to calculate its interval. Q1 has its own estimation and decision procedure.

The Q1 grid plan also explicitly defines changes requiring a new grid in terms of the procedure that reaches Q1's outcome, not arbitrary changes anywhere in the analysis file.

This is a defensible distinction.

The independent execution of `test_lock_q1.py` against the current checkout strengthens that conclusion.

I do not recommend another full Q1 simulation solely because the H1 covariance calculation changed.

### **7. Numerical consistency of the revised documentation**

The following values agree with the inspected plans, code, saved block-file sizes, results summaries or independently executed tests.

| Claim                                | Verification                                     |
| ------------------------------------ | ------------------------------------------------ |
| H1: 4,870,000 replications           | Independently calculated from 974 saved blocks   |
| Q1: 35,395,000 replications          | Independently calculated from 7,079 saved blocks |
| H1: 72 tested rates                  | 36 rows × 2 rates                                |
| Q1: 148 tested rates                 | 37 rows × 4 rates                                |
| Combined: 220 tested rates           | 72 + 148                                         |
| Combined: 73 tested rows             | 36 + 37                                          |
| Highest H1 rate: 1.90%               | Matches results summary, 1.897% rounded          |
| Highest Q1 rate: 2.51%               | Matches results summary, 2.513% rounded          |
| Q1-11: 754 / 30,000                  | Equals 2.5133%                                   |
| Q1 acceptance limit: 835 / 30,000    | Equals 2.7833%                                   |
| 30 rule tests pass                   | Independently reproduced                         |
| 668 H1 parity replications           | Independently reproduced                         |
| 1,175 Q1 parity replications         | Independently reproduced                         |
| 222 Q1 full-pipeline comparisons     | Independently reproduced                         |
| 1,800 historical parity replications | Independently reproduced                         |

The new numerical claims inspected are internally consistent.

However, this is **not an exhaustive verification of every numerical claim** in the model page, pre-registration and response. In particular, I did not independently reproduce the calibration logs, every diagnostic number, every historical simulation rate or all file hashes recorded in the generated results.

### **8. Numerical diagnostic near the conditioning limit**

The author's before-and-after comparison reports:

| Condition number     | Maximum lower-bound error before correction, as share of half-width |
| -------------------- | ------------------------------------------------------------------- |
| \\(10^6\\)           | 0.0007%                                                             |
| \\(10^7\\)           | 0.08%                                                               |
| \\(3\times10^7\\)    | 1.6%                                                                |
| \\(0.99\times10^8\\) | 12%                                                                 |
| \\(1.01\times10^8\\) | 27%                                                                 |
| \\(10^9\\)           | 250%                                                                |

The most relevant comparison is just below the permitted conditioning limit.

Before correction

# **12%**

Maximum reported error

**2 / 660**

Wrong decisions

After correction

# **<0.00001%**

Maximum reported error

**0 / 660**

Wrong decisions

These are reported diagnostic results, not independently rerun diagnostic results.

The new regression test using exact rational arithmetic passed in my execution of `test_rules.py`. Combined with the independent algebraic derivation, this provides meaningful evidence for accepting the correction.

The diagnostic's original acceptance criterion was not independently timestamped before its first execution: the script and original output were committed together. The author acknowledges this. It is not grounds for rejecting the numerical correction, but the diagnostic should not be described as having the same procedural status as the formally frozen lock grids.

### **9. Preparation and confirmatory implementation audit**

**I did not complete the exhaustive audit requested in item 4b.** The following inventory distinguishes direct implementation inspection from execution through the repository's existing tests.

#### `03-data/scripts/prepare.py`

| Functions                                                                                                                                                        | Audit status                                                                                        |
| ---------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------- |
| `uncertainty`, `measurement_value`                                                                                                                               | Implementation inspected directly; relevant existing tests executed                                 |
| `parse_date`, `add_months`, `boundary_dates`, `study_time`, `quarter_of`, `target_quarter`                                                                       | Existing calendar tests executed; individual implementations not fully audited                      |
| `developer_roots`, `link_fit`, `capability_ln`, `model_cutoff`, `prepare_capability`                                                                             | Existing eligibility, linking and cutoff tests executed; exhaustive implementation audit incomplete |
| `prepare_measurements`, `prepare`                                                                                                                                | Exercised through existing pipeline tests; every registered rule not independently traced           |
| `read_csv`, `load_raw`, `num`, `check_unique`                                                                                                                    | Partially exercised by schema and pipeline tests; no independent function-level audit               |
| `write_manifest`, `check_manifest`, `current_hashes`                                                                                                             | Manifest behavior exercised through existing parity tests                                           |
| `fmt`, `write_csv`, `write_processed`, `write_text`, `sha256`, `manifest_files`, `hash_text_lf`, `environment`, `environment_changes`, `manifest_digest`, `main` | Not individually audited or independently tested                                                    |

The directly inspected uncertainty arithmetic confirms that the earlier underflow and overflow limitations remain possible.

For instance,

```python
var += uncertainty(
    m["rounding_step"], ...
) ** 2 / 12
```

still permits a representable positive square to underflow during division by 12.

Similarly,

```python
v = (lo + hi) / 2
```

can overflow for sufficiently large finite endpoints, even when their mathematical midpoint is representable.

These limitations are now disclosed. I did not identify a reason to expect such magnitudes in ordinary ISH observations.

#### `04-analysis/confirmatory.py`

| Functions                                                                            | Audit status                                                                                        |
| ------------------------------------------------------------------------------------ | --------------------------------------------------------------------------------------------------- |
| `scaled`, `condition`, `estimable`, `ols`, `wider_interval`                          | Direct implementation inspection; mathematical derivation; existing numerical tests executed        |
| `reliability`, `h1_estimate`                                                         | Directly inspected; corrected gate checked                                                          |
| `noise_cov`, `fe_design`                                                             | Relevant existing tests executed; full independent audit incomplete                                 |
| `h1_windows`, `gate`, `run_h1`, `decide_h1`, `h1_label`, `h1_reading`                | Existing decision and pipeline tests executed; not every implementation branch independently traced |
| `q1_keep`, `q1_fit`, `run_q1`, `decide_q1`                                           | Existing Q1 and lock-grid parity tests executed; exhaustive implementation audit incomplete         |
| `g_basis`, `refine`, `covered_years`, `q1_exclusion`, `q1_exclusion_summary`         | Partially exercised through Q1 tests; not individually audited                                      |
| `h1_bias_analysis`, `per_developer_table`, `per_developer_slopes`                    | Relevant existing tests executed; independent implementation audit incomplete                       |
| `load_processed`, `boundary_table`, `models_by`, `seg_slope`, `n_developers`         | Pipeline execution provides indirect coverage; not individually audited                             |
| `generations`, `level_form`, `per_unit`, `analyse`, `fmt_interval`, `report`, `main` | Not exhaustively audited                                                                            |

I did not complete a new adversarial input suite beyond the repository's existing tests. Therefore, I cannot certify the requested function-by-function correspondence with sections 3, 5 and 6 of the pre-registration and section 5 of `SCHEMA.md`.

Passing existing tests is evidence of implementation quality, but it does not substitute for independent test design.

### **10. Outstanding reproduction work**

| Requested check                            | Completion              |
| ------------------------------------------ | ----------------------- |
| Verify archive SHA-256                     | Completed               |
| Clone and check out exact commit           | Completed               |
| Execute all four analysis test scripts     | Completed successfully  |
| Re-derive corrected H1 interval            | Completed               |
| Inspect new lock-grid commit ordering      | Completed               |
| Inspect new grid implementations           | Substantially completed |
| Independently aggregate all saved counts   | Attempted; incomplete   |
| Verify every freeze-file hash              | Incomplete              |
| Historical simulator smoke run             | Attempted; timed out    |
| Full historical simulator reproduction     | Not run                 |
| Rerun H1-1 in v0.8.3                       | Not completed           |
| Rerun Q1-1 in v0.8.2                       | Not completed           |
| Reproduce high-precision diagnostic logs   | Not run                 |
| Reproduce threshold diagnostic             | Not run                 |
| Audit every historical lock-plan amendment | Incomplete              |
| Exhaustive preparation and analysis audit  | Incomplete              |
| Verify every numerical claim               | Incomplete              |

These limitations concern the completeness of my review. They should not be presented as demonstrated defects in the author's implementation.

## **Points of agreement**

The revision makes several methodological decisions that I support.

- **The clustered-variance correction is appropriate.** It preserves the registered mathematical estimator and directly addresses the previously demonstrated numerical instability.
- **The separate Q1 lock grid is justified.** It evaluates the registered Q1 implementation using calendar release dates, rather than relying solely on the historical simulator.
- **The pairing of H1 v0.8.3 and Q1 v0.8.2 is defensible.** The later H1 arithmetic change does not require another Q1 grid when it does not affect Q1's decision path.
- **Fixed replication counts are preferable here.** They simplify the interpretation of the Monte Carlo acceptance rule and eliminate the previous stopping-rule complication.
- **Zero denominators must block validation.** The revised rule correctly prevents absence of evidence from being treated as successful validation.
- **The reliability gate is now consistent with H1.** The earlier degrees-of-freedom mismatch is corrected.
- **The historical simulator should remain frozen.** Preserving it as a reproducible historical artifact is preferable to silently modifying it to match the current registration.
- **The selective-attribution failures should remain visible.** Removing them from the registered acceptance condition does not remove their scientific relevance.
- **The author appropriately discloses the lack of new held-out scenarios.** I disagree with the strength of the resulting validation, not with the transparency of that disclosure.
- **The independently reproduced parity tests are substantive evidence.** The current implementation has considerably stronger validation than a design consisting solely of mathematical prose and a separate simulator.

### **What remains before locking**

I distinguish three categories of outstanding work.

| Category                    | Requirement                                                                                                                                                                                                      |
| --------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Implementation verification | Complete the independent preparation and analysis audit; finish numerical aggregation and selected-row reproduction.                                                                                             |
| Scientific interpretation   | Obtain explicit acceptance of H1's attribution assumption, its asymmetrical decision rule, Q1's low identification probability in important scenarios, and the absence of independent scenario-level validation. |
| Registered prerequisites    | Complete the secondary-series calibration and snapshots, establish the developer cohort at L, and obtain the observer approval required by §10.                                                                  |

I recommend a genuinely new challenge grid, but I would not require endless simulation revisions simply because no finite simulation can establish universal error control. The research question must eventually be bounded by a clearly stated model and acknowledged assumptions.

The earlier numerical defect should no longer be treated as an unresolved major objection. Nor should the author be asked to repeat Q1's entire simulation merely because the H1 covariance calculation changed.

**Final assessment:** The design has improved materially, and the specific corrections examined in this review are largely sound. I found no demonstrated new major defect in the revised H1 interval or reliability gate. My verdict remains **request major changes**, principally because scientific limitations require explicit acceptance and because the independent verification requested for this review remains incomplete.

The distinction matters: I am not reporting that either new lock grid failed. I am reporting that passing those grids, while necessary under the present registration, is not by itself sufficient to certify the complete research design for locking.