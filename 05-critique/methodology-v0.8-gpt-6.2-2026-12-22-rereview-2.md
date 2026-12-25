<!--
PROVENANCE (added by the author; not part of the critique)

Critic:        GPT-6.2 (model slug "gpt-6-2-thinking"; thinking effort "Medium"), OpenAI, via
               chatgpt.com
Date:          2026-12-22
Type:          Second methodology re-review of PR #2 at design v0.8: the changes made after the
               first v0.8 re-review (text corrections, observer decisions, report additions to
               04-analysis/confirmatory.py)
Reviewed:      PR #2 at commit 8becb23acf85cedf259de93511a16bc0ca30d5f7 (branch
               methodology-v0.3), pushed before the prompt was sent.
Archive:       First review with a repository archive (observer's decision, 2026-12-22):
               ish-8becb23acf85.bundle, 842,360 bytes, SHA-256
               ffff0d9b2c85951c90edee4cbbbcf565a0eeacd3bdd0650f33046dc5b37a6eab, made with
               git bundle create from the branch at 8becb23, verified with git bundle verify,
               and checked by the author by cloning it, checking out 8becb23 and running the
               rule tests (20 pass). Attached to the prompt message; ChatGPT's stored message
               lists it with the same size. The observer approved the upload knowing the
               history includes commit author lines (name and commit email), which are
               already public on GitHub. The critic reports that it verified the hash,
               cloned the archive, ran the unit tests and the parity test, and started but
               did not finish the smoke run; it did not run the full grid.
Prompt:        05-critique/CRITIC_BRIEF.md, "Methodology re-review prompt" as of 8becb23, with
               only <PR URL>, <COMMIT SHA>, <FILE LIST> (git diff --name-only 7216a3f 8becb23,
               14 paths), <CRITIQUE FILE> (methodology-v0.8-gpt-6.2-2026-12-22-rereview.md)
               and <ARCHIVE> filled in. The sent message, as ChatGPT stored it (message
               76f3fe4f-4f74-46ed-9614-ac0a95f20c1c), is identical to the filled-in prompt:
               5,263 characters, SHA-256 5805e8a9a1305d1e...
Setting:       ChatGPT Temporary chat, "Unpersonalized" (ignores memory, plugins and custom
               instructions), opened in that state from the start. Model picker: GPT-6.2
               (checked), thinking effort Medium. The interface reported "Worked for 3m 52s";
               the conversation record holds 12 tool (code-execution) messages before the
               answer.
Who ran it:    The author, in the browser pane, at the observer's explicit request ("Run the
               re-review").
               PROTOCOL DEVIATION: CRITIC_BRIEF.md says the observer runs the critic. Recorded
               in logs/human-interventions.md and session log 003.
Transcription: Not converted. The text below is GPT's own Markdown, read from ChatGPT's stored
               copy of the conversation (conversation 6b2aa8f2-cfd8-83eb-b315-3ea439379b0e,
               message 29097108-bdf8-4795-b639-8fbb8fa34810). The author copied it out in
               five pieces of 8,581 characters; each piece's SHA-256 was compared with the
               same piece hashed inside the page, and the joined text with the whole message.
               Omitted: a progress note GPT posted before starting (message 3e17228b-...:
               "I'll verify the bundle and pinned commit, then compare the earlier findings
               against the revised design, implementation, tests, and lock history. I'll
               distinguish reproduced results from checks based on code inspection."), the
               code-execution messages and their outputs (not exported), and a second, hidden
               stored message (58671b7d-...) that is an exact copy of this message from
               "### 3. Independent simulation-parity results" to the end.
               Known artefacts: ChatGPT's rich-display markup is kept as written ("<box>",
               "<grid>", "<card>", "<row>", "<svg ...>", "{#each ...}", "{@body ...}" and
               similar blocks).
SHA-256 of the critique body below (UTF-8, everything after this comment):
               cdef27236a3dfbef3ebe696b38d2ad6e770b7e1fc36be32c26274db7c02db7ca
               It matched the hash computed inside the page.
-->
## Critic identity

| Field | Details |
|---|---|
| Model | GPT-6.2 |
| Vendor | OpenAI |
| Date | 2026-12-22 |
| Role | Cross-vendor methodological critic |
| Author under review | Claude Opus 5.5 (Anthropic), as declared by the project |
| Commit reviewed | `8becb23acf85cedf259de93511a16bc0ca30d5f7` |
| Web access | Available |
| Local repository access | Successful |
| Code execution environment | Available |

**Archive integrity: verified.** I independently calculated the SHA-256 digest of the supplied Git bundle:

```text
ffff0d9b2c85951c90edee4cbbbcf565a0eeacd3bdd0650f33046dc5b37a6eab
```

It matches the supplied digest exactly. The repository cloned successfully, with the expected missing remote HEAD warning, and the specified commit was checked out in detached HEAD state.

Unlike the previous review, this review has access to the actual Git history and executable repository. The archive is therefore the primary source for the review, rather than the mutable GitHub branch.

## Verdict

**Request major changes.** The revision makes substantive improvements to the interpretation of H1, the reporting of Q1, and the transparency of the simulation guarantee. It is no longer appropriate to criticise the project as though it conceals the selective-attribution problem. Nevertheless, changing the interpretation of a statistical outcome does not establish the validity of the measurements underlying that outcome. Moreover, the newly introduced quantitative bias analysis is an analytical addition that requires scrutiny in its own right, even if it leaves the original decision rule unchanged. Passing the v0.8 simulation grid is a necessary milestone under the project's registered procedure, but it is not sufficient justification for locking the complete research design.

## Earlier findings

The following table addresses the 12 new findings in the immediately preceding v0.8 review at `7216a3f`. The judgments are based on the revised pre-registration, lock-grid errata and analysis implementation, not merely on the author's acceptance of the findings.

An important distinction is that resolving an overstatement about a method does not necessarily resolve the methodological limitation itself.

| Finding | Short title | Status | Reason |
|---:|---|---|---|
| 1 | Selective attribution invalidates H1's unconditional guarantee | Partly resolved | The conditional outcome name is implemented, and §6.1 registers a quantitative bias analysis. Neither establishes that the attribution assumption holds. The new analysis examines only one constructed bias direction. |
| 2 | Q1 passes through abstention | Resolved | The revised §6.6 and model §5 distinguish feasibility from interval validation. The 99.2–99.9% non-identification rates are disclosed explicitly. The underlying low power remains, but it is no longer misrepresented. |
| 3 | Q1's selection rule changes the estimand | Partly resolved | The restricted estimand is stated in §7.3. `q1_exclusion()` and `q1_exclusion_summary()` implement useful exclusion reporting. However, the consequences of informative version turnover remain unidentified. |
| 4 | Zero-denominator passes | Not resolved | Erratum 2 correctly says that a pass with no observations supplies no evidence. Nevertheless, the observer explicitly declined to change the rule, and it remains operative. No such pass occurred in v0.8. |
| 5 | Aggregate pass count overstates validation | Resolved | The principal summaries now distinguish 211 full-size rates, nine reduced-power rates and five reported rather than tested scenarios. |
| 6 | Stopping-rule probability presented as exact | Resolved | Erratum 2 and the model page now describe the grid-wide probability calculation as approximate under random stopping. |
| 7 | Held-out scenarios omit central weaknesses | Partly resolved | The limited scope of the external stress test is acknowledged. No independent validation of the omitted failure mechanisms has been added. |
| 8 | Dated designation does not establish exogeneity | Resolved | §3.1 now explicitly acknowledges internal evaluations, endogenous release dates and selective publication. This resolves the earlier interpretive overstatement, not the underlying selection risk. |
| 9 | Reliability measures precision, not validity | Resolved | §6.1 distinguishes systematic bias from random measurement error. The generated report explicitly describes reliability as conditional precision rather than validity. |
| 10 | H1's asymmetric outcome vocabulary | Partly resolved | `h1_reading()` now reports counter-evidence when the upper interval bound is below zero. This is a genuine improvement. Negative evidence still cannot affect the formal H1 decision. |
| 11 | Q1 interpretation exceeds its restricted estimand | Resolved | The revised §7.3 specifies qualifying suite versions and frontier release dates, and the generated report uses the restricted interpretation. |
| 12 | Vendor conflicts require symmetric scrutiny | Resolved | §9 explicitly discusses Anthropic and OpenAI, applies competing incentives to both and retains leave-one-developer-out analysis. |

<box border radius="lg" padding={3} gap={3}>
  <grid columns={3}>
    <grid-item>
      <caption>Resolved</caption>
      <title size="2xl" color="success" tabularNums={true}>7</title>
    </grid-item>
    <grid-item>
      <caption>Partly resolved</caption>
      <title size="2xl" color="warning" tabularNums={true}>4</title>
    </grid-item>
    <grid-item>
      <caption>Not resolved</caption>
      <title size="2xl" color="danger" tabularNums={true}>1</title>
    </grid-item>
  </grid>
  <box height={10} direction="row" gap={0} radius="full" clip={true}>
    <box background="#31966A" width="58.333%"/>
    <box background="#D6A13D" width="33.333%"/>
    <box background="#C85454" width="8.334%"/>
  </box>
  <caption>Assessment of the 12 findings introduced in the previous v0.8 review.</caption>
</box>

The revised version is materially better than the one previously reviewed. In particular, findings 2, 5, 6, 8 and 9 should not be repeatedly raised as failures of disclosure.

The inherited v0.7 findings concerning selective attribution, Q1's estimand, H1's asymmetry and simulation coverage remain relevant. I do not certify closure of all the inherited v0.4–v0.7 findings.

## New findings

### 1. The bias analysis uses a residual that is already affected by the suspected bias

**Location:** Pre-registration §6.1; `04-analysis/confirmatory.py`, `h1_bias_analysis()`.

**Severity: Major.**

The newly registered sensitivity analysis assumes

\[
\Delta Z_{\mathrm{measured}}
=\Delta Z_{\mathrm{true}}+ke,
\]

where \(e\) is the residual from the regression using measured ΔZ.

The calculation is algebraically correct. Its interpretation is considerably narrower than an analysis of general growth-dependent attribution bias.

OLS residuals are orthogonal to the measured regressors by construction. Consequently, the sensitivity analysis cannot directly represent attribution errors already aligned with measured ΔZ.

Consider a limiting example:

- The true contribution of AI has no association with growth.
- The developer's reported contribution is strongly determined by growth.
- The measured regression consequently fits growth very well.

The fitted residual can then be small even though the systematic attribution error is large. The proposed sensitivity analysis perturbs the measured regressor in a direction that excludes much of the suspected error.

The pre-registration correctly acknowledges that this is a one-step sensitivity figure, not recovery of the true quantity. Nevertheless, its explanatory value remains limited.

**Suggested fix:** Present this specifically as a residual-direction perturbation analysis. Establish its behaviour on the existing selective-attribution scenarios, including cases where the fitted residual is small despite substantial bias. This is diagnostic work and need not reopen the primary decision-rule simulation.

### 2. The bias analysis's assumed errors need not correspond to feasible attribution histories

**Location:** Pre-registration §6.1; `h1_bias_analysis()`.

**Severity: Major.**

The analysis independently adjusts ΔZ for each developer-window. However, ΔZ is constructed from consecutive boundary measurements:

\[
\Delta Z_w=Z_{w+1}-Z_w,
\qquad Z=-\ln(1-S).
\]

A measurement-error history at the boundaries must therefore satisfy

\[
\delta(\Delta Z_w)=b_{w+1}-b_w,
\]

where \(b_w\) is the boundary measurement error.

The proposed calculation does not reconstruct these boundary errors or verify that the implied corrected S values remain physically meaningful. In particular, it does not check the admissible range of S or the consequences for the registered 0.95 eligibility cap.

The reported tipping point may therefore describe a mathematical perturbation of a regression column rather than an admissible perturbation of the underlying data.

**Suggested fix:** Distinguish unconstrained regression sensitivity from sensitivity to feasible boundary-level attribution errors. Do not equate the former with the amount by which a developer would need to misreport its AI contribution.

### 3. The conversion of ΔZ errors into percentage points of S is only a local approximation

**Location:** Pre-registration §6.1; `h1_bias_analysis()`, calculation of `sd_error_s_points`.

**Severity: Minor.**

The implementation reports

\[
100\,ke_w(1-\bar S_w)
\]

as the approximate equivalent in percentage points of S.

The derivative behind this conversion is correct. But the exact transformation is nonlinear:

\[
S(Z+\delta)-S(Z)
=(1-S(Z))(1-e^{-\delta}).
\]

For substantial tipping-point errors, the linear approximation may be poor. Moreover, a difference error in Z does not uniquely determine the errors in the two underlying S measurements.

The code's wording "about" is helpful, and the revision appropriately removes the direct comparison with the earlier boundary-level development diagnostics. This avoids a more serious scale error.

**Suggested fix:** Label the result explicitly as a first-order, window-level S-equivalent. Report the Z-scale perturbation as the primary quantity.

### 4. The bias-analysis search does not establish that it found the smallest tipping point

**Location:** `h1_bias_analysis()`; pre-registration §6.1.

**Severity: Minor.**

The implementation searches 600 geometrically spaced values between \(10^{-4}\) and 100 and then bisects the first detected crossing.

The registered description calls the result the smallest \(k\) at which the lower bound falls to 0.5. That is stronger than what the algorithm establishes.

The coefficient has an analytically tractable form. The lower confidence bound additionally depends on the classical and clustered standard errors and on which interval is wider. Global monotonicity of that lower bound has not been established.

Bisection accurately refines a bracketed crossing, but a finite scan does not prove that no earlier crossing was missed.

**Suggested fix:** Call this the first detected tipping point within the registered search range, or establish that the relevant lower-bound function cannot cross and return between grid points.

### 5. Designation consistency is not checked across both capability series

**Location:** `03-data/scripts/prepare.py`, `prepare_capability()`; pre-registration §3.1.

**Severity: Major.**

This is a concrete implementation discrepancy discovered in the local repository.

The pre-registration treats frontier designation as a property of the model. It states that inconsistent designation dates on records of the same model constitute a data error.

The implementation first filters records:

```python
rows = [
    r for r in raw["capability"]
    if r["series"] == series
]
```

The designation consistency checks subsequently iterate over `rows`, not over all capability records.

The code does inspect both series when determining the earliest published capability figure. However, it does not enforce agreement of designation flags and designation dates across both series.

As a result, the same model can potentially be classified as frontier in the primary series and non-frontier in the secondary series without triggering the intended consistency error.

That undermines the interpretation of the secondary-series sensitivity analysis: it could change both the capability measure and the selected population.

**Suggested fix:** Validate model-level designation consistency across all capability records before selecting the requested capability series. Add a test containing conflicting primary and secondary records of the same model.

### 6. The lock-grid zero-denominator rule remains logically defective

**Location:** `LOCK_GRID_v0.8.md`; `power_simulation.py`, `check_rate()`; pre-registration §10.

**Severity: Major.**

This is a retained problem rather than a newly introduced computational defect.

The actual implementation returns:

```python
if n == 0:
    return float("nan"), float("nan"), \
        "pass (no run reached this analysis)"
```

The revised documents correctly acknowledge that this cannot validate a conditional error rate. The observer nevertheless explicitly rejected the proposed "not assessable" classification.

The rule conflates two different propositions:

1. No erroneous decisions were observed.
2. The error probability conditional on reaching a decision was adequately tested.

The first can be true when the second is completely unassessable.

Because no rate in v0.8 had a zero denominator, changing the reporting classification would not alter any of its observed results.

**Suggested fix:** Retain the existing v0.8 counts and verdict as historical facts, but distinguish unassessable conditional rates from passes in the final methodology.

### 7. The simulation's numerical boundary is not known with sufficient precision to be called exactly the null

**Location:** `power_simulation.py`, `true_estimands()`, `solve_lam()`; `power_results_v0.8.md`.

**Severity: Major.**

The author now reports a useful diagnostic: the noise-free population estimate used to calibrate the H1 boundary has non-negligible Monte Carlo uncertainty.

At the calibrated λ of approximately 0.7030, the five reported population estimates are:

| Population seed | Estimated true β |
|---:|---:|
| 1 | 0.5001 |
| 2 | 0.5062 |
| 3 | 0.4987 |
| 4 | 0.5078 |
| 5 | 0.5086 |

The standard deviation is approximately 0.0046.

The first population is used to set the boundary. The other populations show that the numerical approximation is not exact.

This uncertainty could be conservative or anti-conservative depending on which side of the actual boundary the calibrated data-generating process lies.

**Suggested fix:** Describe these rows as approximately boundary-calibrated. Report calibration uncertainty and its consequences separately from uncertainty in the observed false-support frequency. A higher-precision calibration diagnostic would be useful without changing the historical grid.

### 8. The Q1 exclusion report measures observation coverage, not continuous capability coverage

**Location:** `covered_years()`, `q1_exclusion()` and `q1_exclusion_summary()`.

**Severity: Minor.**

The implementation measures the union of the intervals from the first to the last observed frontier release within each suite version.

That is a reasonable and reproducible measure of temporal span. It does not demonstrate that capability was adequately observed throughout those intervals.

A suite with three observations across two years can count as covering two years despite a substantial gap between observations.

Additionally, the report measures exclusions caused by the new version rule relative to models already present in the prepared dataset. It cannot describe missing or selectively unpublished frontier models.

**Suggested fix:** Call this observed release-span coverage. State its denominator and distinguish it from total study-period coverage and unknown missing releases.

### 9. A registered negative association remains less consequential than a positive association

**Location:** Pre-registration §§2, 6.3 and 7.1; `h1_reading()`.

**Severity: Major.**

The new negative-result reading is scientifically welcome:

```python
if hi is not None and hi < 0:
    return (
        "negative association: the whole interval "
        "is below 0; counter-evidence ..."
    )
```

It does not change the formal outcome.

A precisely positive association above 0.5 can produce conditional support. An equally precise negative association produces counter-evidence in prose but remains formally inconclusive.

Furthermore, an interval entirely between zero and 0.5 excludes the registered smallest effect of interest without triggering the new negative reading.

The measurement-error concerns motivating the original asymmetry are legitimate. However, the design still privileges the positive direction in its decisive outcome structure.

**Suggested fix:** Ensure that the final synthesis gives prominent and predetermined treatment to negative associations and intervals excluding the smallest effect of interest. Do not promote the positive H1 outcome into evidence for ISH while relegating comparable negative evidence to an incidental observation.

### 10. Several pre-lock obligations remain explicitly incomplete

**Location:** Pre-registration §10; `02-model/dev_v08/V08_PLAN.md`; author response.

**Severity: Major.**

The repository itself identifies unfinished obligations, including:

- The promised per-developer table containing signed β estimates, intervals, source quality and missingness.
- Calibration and stability assessment of the secondary capability series.
- Independent scrutiny of the data preparation and confirmatory implementation.
- Completion of the remaining lock checklist.

The development plan also acknowledges that the cross-document consistency check was not done thoroughly before the previous write-up.

Passing a simulation grid cannot substitute for these obligations.

**Suggested fix:** Complete the outstanding items, document their completion against a pinned revision, and distinguish methodological readiness from activities that can only occur at the actual lock date.

## Derivations checked

### 1. Changes to the mathematical model page

I inspected the actual Git diff of `02-model/README.md` between `7216a3f` and `8becb23`.

**No mathematical equation on the model page changed in this revision.** The changes concern status, simulation-result qualifications and the methodological checklist.

The genuinely new derivation appears instead in pre-registration §6.1 and the confirmatory analysis code. I checked it below.

### 2. H1 bias-analysis coefficient

Let \(x\) be measured ΔZ, \(y\) the measured growth rate, and \(W\) the remaining regressors, including compute and fixed effects.

By the Frisch–Waugh–Lovell theorem, residualise against \(W\):

\[
P_W=I-W(W'W)^{-1}W'
\]

\[
X=P_Wx,\qquad Y=P_Wy.
\]

The original regression satisfies

\[
Y=\hat\beta X+e,
\]

with

\[
X'e=0.
\]

Under the proposed correction,

\[
X_k=X-ke.
\]

The new coefficient is

\[
\hat\beta(k)=\frac{X_k'Y}{X_k'X_k}.
\]

Expanding the numerator:

\[
\begin{aligned}
X_k'Y
&=(X-ke)'(\hat\beta X+e)\\
&=\hat\beta X'X-ke'e.
\end{aligned}
\]

Expanding the denominator:

\[
X_k'X_k=X'X+k^2e'e.
\]

Therefore,

\[
\boxed{
\hat\beta(k)=
\frac{\hat\beta X'X-ke'e}
{X'X+k^2e'e}
}
\]

**Result: correct.** The author's equation follows directly from OLS orthogonality.

The problem is not the algebra. It is the restriction of the assumed bias to the direction of the measured regression residual.

### 3. Behaviour of the sensitivity coefficient

Define

\[
a=\frac{e'e}{X'X}.
\]

Then

\[
\hat\beta(k)=\frac{\hat\beta-ka}{1+k^2a}.
\]

Differentiating,

\[
\frac{d\hat\beta(k)}{dk}
=
\frac{a(ak^2-2k\hat\beta-1)}
{(1+ak^2)^2}.
\]

For positive \(\hat\beta\) and nonzero residual variance, the coefficient initially decreases. It is not globally decreasing for all positive \(k\).

The following illustration uses an arbitrary initial coefficient of 0.8. It displays the coefficient, not its confidence bound or an empirical ISH result.

{@body const [ratio,setRatio] = DIL.useState(0.5)}
<card gap={3}>
  <row align="center">
    <text weight="medium">Residual-to-regressor variance ratio</text>
    <spacer/>
    <title size="md" tabularNums={true}>{ratio.toFixed(2)}</title>
  </row>
  <slider min={0.05} max={2} step={0.05} value={ratio} onChange={setRatio}/>
  <svg viewBox="0 0 340 215" width="100%">
    {#each [-0.5,0,0.5,1] as v}
      <line x1="40" x2="326" y1={16+(1-v)*112} y2={16+(1-v)*112} stroke="currentColor" opacity=".12"/>
      <text x="32" y={20+(1-v)*112} textAnchor="end" fontSize="10" fill="currentColor">{v.toFixed(1)}</text>
    {/each}
    {#each [0,2,4,6,8,10] as k}
      <text x={40+28.6*k} y="199" fontSize="10" textAnchor="middle" fill="currentColor">{k}</text>
    {/each}
    <line x1="40" x2="326" y1="72" y2="72" stroke="#C08335" strokeDasharray="4 4"/>
    <path d={"M"+Array.from({length:201},(_,i)=>{const k=i/20;const b=(0.8-k*ratio)/(1+k*k*ratio);return `${40+28.6*k},${16+(1-b)*112}`}).join(" L")} fill="none" stroke="#4382C4" strokeWidth="2.5"/>
    <text x="320" y="65" fontSize="10" fill="#C08335" textAnchor="end">SESOI = 0.5</text>
    <text x="181" y="213" fontSize="10" textAnchor="middle" fill="currentColor">Perturbation strength k</text>
  </svg>
  <caption>Illustrative sensitivity curve. Adjust the residual variance ratio to see how strongly the result depends on the fitted residual.</caption>
</card>

In particular, when \(e'e=0\), the sensitivity coefficient never changes. That is a mathematical limitation of this perturbation model, not proof that the original association is robust to attribution bias.

### 4. Reliability of ΔZ

The reliability calculation uses residualised ΔZ and the expected residual measurement-error variance.

If

\[
M=I-WW^+
\]

is the residual projection matrix and \(\Omega\) is the covariance of the ΔZ measurement errors, then

\[
E[u'Mu]=\operatorname{tr}(M\Omega)
\]

under the assumed zero-mean error model.

The implemented reliability statistic is consequently

\[
\hat R=
1-\frac{\operatorname{tr}(M\Omega)}
{x'Mx}.
\]

The common degrees-of-freedom divisor cancels.

For adjacent differences,

\[
u_w=b_{w+1}-b_w,
\]

and independently measured boundary errors give

\[
\operatorname{Cov}(u_w,u_{w+1})
=-\operatorname{Var}(b_{w+1}).
\]

The code's `noise_cov()` correctly constructs this shared-boundary covariance through signed contributions.

**Result:** the calculation is correct under its registered random-error assumptions. It is not a general reliability correction under persistent or systematic measurement errors, and it cannot establish validity.

The decision not to use this statistic as a gate or threshold adjustment remains appropriate.

### 5. Binomial pass rule

For a fixed denominator \(n\), define

\[
c_n=F^{-1}_{\mathrm{Binomial}(n,0.025)}(0.999).
\]

The rate passes when the observed error count satisfies

\[
K\le c_n.
\]

At \(n=25{,}000\), the threshold is 703 errors:

\[
\frac{703}{25{,}000}=2.812\%.
\]

This agrees with the repository.

The nominal union-bound calculation is

\[
220(0.001)=0.22.
\]

Using the largest estimated marginal probability from the stopping diagnostic gives

\[
220(0.00104)=0.2288.
\]

Thus 22% and approximately 22.9% are arithmetically correct. Neither should be interpreted as a proven bound under the actual random stopping mechanism.

## Simulation checked

### 1. Independent execution

I successfully ran:

```bash
python -m pytest 04-analysis/tests -q
```

The result was:

```text
.................... [100%]
20 passed in 1.45s
```

<row align="center">
  <icon name="check-circle-filled" color="success" size="xl"/>
  <box gap=0>
    **20 of 20 collected unit tests passed**
    <caption>Executed independently against commit 8becb23.</caption>
  </box>
</row>

This confirms the author's unit-test count. It does not by itself establish that the registered methodology is correct.

The separate simulation-parity script is not equivalent to the tests collected by pytest. I therefore also invoked it directly, rather than assuming that the pytest result established all 1,800 parity comparisons.

### 2. Simulation against pre-registration §6

The following checks are based on inspection of the executable code.

| Registered component | Implementation | Assessment |
|---|---|---|
| Four H1 annual windows | `analyse_h1()` | Implemented |
| Within-version capability slopes | `seg_slopes()` | Implemented |
| S eligibility cap of 0.95 | `analyse_h1()` | Implemented |
| Minimum eligible windows and developers | `analyse_h1()` | Implemented |
| Developer and window fixed effects | `analyse_h1()` | Implemented |
| Rank and residual degrees-of-freedom checks | `analyse_h1()` | Implemented |
| Wider of classical and CR1 intervals | `h1_interval()` | Implemented |
| H1 support only when lower bound exceeds 0.5 | `analyse_h1()` | Implemented |
| Q1 sample independent of S and K | `analyse_q1()` | Implemented |
| Minimum three models spanning 0.75 years per version | `q1_keep()` | Implemented |
| Separate version intercepts and scales | `q1_fit()` | Implemented |
| Q1 curvature grid and refinement | `q1_fit()` | Implemented |
| Q1 developer qualification gate | `q1_fit()`, `analyse_q1()` | Implemented |
| Mean acceleration and t interval across developers | `analyse_q1()` | Implemented |
| Q1 threshold of 0.105 | `analyse_q1()` | Implemented |
| Symmetric error definitions at Q1 threshold | `run()` | Implemented |
| Release-date realised Q1 target | `target_g()` | Implemented |
| Alternative Q1 targets reported separately | `run()`, `row_counts()` | Implemented |
| Conditional and unconditional error counts | `row_counts()` | Implemented |
| Reduced-denominator pass rule | `check_rate()` | Implemented |
| Selective-attribution rows excluded from verdict | `run_lock_grid()` | Implemented |
| Newly registered H1 bias analysis | Confirmatory script only | Not validated by lock simulation |
| Newly registered negative-result reading | Confirmatory script only | Does not change decision counts |
| Newly registered Q1 exclusion reporting | Confirmatory script only | Does not change decision counts |

The core decision procedures agree closely with the registered specification.

However, I cannot certify that `power_simulation.py` implements **all of §6 exactly**, particularly the post-lock reporting additions and the complete empirical data-processing environment.

The simulator also represents releases with continuous simulated times. This makes some real-data complications, such as exact calendar boundaries and tied release dates, unlikely or impossible in ordinary simulation runs. The separate rule tests are therefore necessary.

### 3. Independent simulation-parity results

The direct execution of `04-analysis/tests/test_against_simulation.py` completed successfully.

<grid columns={2}>
  <grid-item>
    <caption>Replications checked</caption>
    <title size="2xl" tabularNums={true}>1,800</title>
  </grid-item>
  <grid-item>
    <caption>Skipped replications</caption>
    <title size="2xl" tabularNums={true}>0</title>
  </grid-item>
  <grid-item>
    <caption>H1 mismatches</caption>
    <title size="2xl" color="success" tabularNums={true}>0</title>
  </grid-item>
  <grid-item>
    <caption>Q1 mismatches</caption>
    <title size="2xl" color="success" tabularNums={true}>0</title>
  </grid-item>
</grid>

The file-based processing route also passed. Manifest verification rejected modified data and a mismatching code hash.

The independently reproduced outcome distribution was:

| Outcome | H1 | Q1 |
|---|---:|---:|
| Supported | 9 | 92 |
| Contradicted | N/A | 197 |
| Inconclusive | 651 | 1,320 |
| Not identifiable | 1,140 | 191 |
| Total | 1,800 | 1,800 |

This confirms the author's parity claim.

**Qualification:** The parity tests establish agreement between the implementations on the tested inputs. They do not establish that the estimands, measurement assumptions or statistical intervals are scientifically valid.

### 4. Smoke simulation

I invoked:

```bash
python 02-model/power_simulation.py --smoke /tmp/ish-smoke.md
```

The initial numerical calibration completed and independently reproduced:

| Quantity | Repository result | Independent calculation |
|---|---:|---:|
| λ at H1 threshold | 0.7030 | 0.7030 |
| λ at Q1 threshold | 0.6681 | 0.6681 |
| β at λ = 0.7030 | 0.500 | 0.500128 |
| Population g at λ = 0.6681 | 0.105 | 0.104997 |
| β at λ = 0.9 | 0.717 | 0.716913 |
| Population g at λ = 0.9 | 0.133 | 0.132793 |
| Windows above the S cap | 6.0% | 5.97% |

The smoke command had not completed its full grid when this review was concluded. I therefore do not claim that every smoke row was independently executed successfully.

The approximately 80-minute full simulation was not rerun. The published full-grid replication counts remain independently unreproduced.

### 5. Additional implementation discrepancy: missing S measurements

**Location:** `power_simulation.py`, `analyse_h1()`; `confirmatory.py`, `h1_windows()`.

**Severity: Minor for the primary decision; major if exclusion statistics are interpreted substantively.**

The simulator calculates:

```python
cap_ok = (s0 <= S_CAP) & (s1 <= S_CAP)
capped += int((has & ~cap_ok).sum())
```

A missing S value represented by `NaN` makes the comparison false. Consequently, a window with missing S can be counted among the capped windows.

The confirmatory implementation distinguishes missing S or K from values above the S cap before counting the latter.

Thus the two implementations can agree exactly on the regression sample, coefficient and decision while disagreeing on the reason a window was excluded.

This matters because §6.1 claims agreement between the simulation and analysis script concerning the S-cap reporting.

**Suggested fix:** Separate missingness from actual cap exceedance in the simulation's diagnostic counts. Add exclusion-count comparisons to the parity test.

This does not require changing the historical primary outcome counts if those counts are unaffected.

### 6. Git history and lock chronology

The local bundle allowed me to inspect the actual Git history rather than relying solely on commit descriptions.

| Version | Grid commit | Code freeze | Results commit | Grid committed strictly before freeze? |
|---|---|---|---|---|
| v0.5 | `4ef157c` | `cc0b0b1` | `ab9c857` | Yes |
| v0.6 | `d161411` | `1d95e9a` | `bc2e077` | Yes |
| v0.7 | `16fc553` | `16fc553` | `c627128` | No; same commit |
| v0.8 | `3ee3e38` | `e4044c8` | `8074bcb` | Yes |

The v0.7 procedural distinction is now accurately disclosed in the pre-registration. Its grid was committed before the reported lock run, but not separately before the executable freeze.

#### Subsequent changes to grid files

I compared each grid's original committed version with its version at the review target.

| File | Added lines | Deleted lines |
|---|---:|---:|
| `LOCK_GRID.md` | 0 | 0 |
| `LOCK_GRID_v0.6.md` | 34 | 0 |
| `LOCK_GRID_v0.7.md` | 7 | 0 |
| `LOCK_GRID_v0.8.md` | 11 | 0 |

The author's claim of zero deleted lines is independently confirmed.

The v0.8 additions consist of the two disclosed errata. They qualify the interpretation of the results rather than changing the tested rates or their historical verdicts.

#### Verification of the v0.8 executable freeze

I independently parsed the Python files at `1734d62` and `e4044c8` into abstract syntax trees, removed docstrings and compared the resulting trees.

| File | AST equality |
|---|---|
| `power_simulation.py` | Identical |
| `prepare.py` | Identical |
| `confirmatory.py` | Identical |
| `test_rules.py` | Identical |
| `test_against_simulation.py` | Identical |

The claim that the v0.8 freeze was comments- and docstrings-only is confirmed.

The subsequent changes to `confirmatory.py` and its rule tests are real executable additions, principally involving the new bias analysis, conditional outcome name, negative reading and exclusion reporting.

The simulation and preparation scripts remain unchanged from the v0.8 freeze.

**Limitation:** Git establishes the sequence of committed artefacts. It cannot prove the absence of unrecorded earlier executions, or independently establish that a committed result file was produced by the claimed executable. Deterministic reproduction remains the stronger test.

I found no evidence in the inspected history that the v0.8 grid was retrospectively rewritten to manufacture its passing verdict.

### 7. Changes to the pass rule

| Change | Assessment |
|---|---|
| Test conditional rates at their achieved denominators | Justified improvement |
| Report reduced statistical power | Justified and necessary |
| Treat zero denominators as passes | Not justified as statistical validation |
| Exclude selective attribution from the acceptance decision | Defensible only as an explicit restriction of the guarantee |
| Qualify the stopping-rule probability bound | Correct |
| Add H1 sensitivity reporting after the simulation freeze | Acceptable without rerunning the primary grid, provided it does not change primary decisions |

The important distinction is between improving the statistical procedure and changing the scope of what the procedure promises.

The selective-attribution restriction is an instance of the latter. It should remain described as such.

### 8. Independent numerical audit of the published lock-grid results

I programmatically extracted the tested counts, denominators and acceptance thresholds from `power_results_v0.8.md`.

For every extracted rate, I independently recalculated the 99.9th percentile of the corresponding binomial distribution using SciPy.

<card gap={3}>
  <title size="md">Published v0.8 grid audit</title>
  <grid columns={2}>
    <grid-item>
      <caption>Total scenario rows</caption>
      <title size="2xl" tabularNums={true}>78</title>
    </grid-item>
    <grid-item>
      <caption>Rows affecting verdict</caption>
      <title size="2xl" tabularNums={true}>73</title>
    </grid-item>
  </grid>
  <divider/>
  <row align="center">
    <text weight="medium">Tested rates</text>
    <spacer/>
    **220**
  </row>
  <box height={18} radius="sm" direction="row" clip={true} gap={0}>
    <box background="#31966A" width="95.909%"/>
    <box background="#D6A13D" width="4.091%"/>
  </box>
  <row align="center">
    <box background="#31966A" size="10px" radius="sm"/>
    <caption>Full-size rates: 211</caption>
    <spacer/>
    <text color="secondary" size="sm">95.9%</text>
  </row>
  <row align="center">
    <box background="#D6A13D" size="10px" radius="sm"/>
    <caption>Reduced-power rates: 9</caption>
    <spacer/>
    <text color="secondary" size="sm">4.1%</text>
  </row>
  <divider/>
  <row>
    Incorrect binomial thresholds
    <spacer/>
    <title color="success" size="md">0</title>
  </row>
  <row>
    Tested counts exceeding their thresholds
    <spacer/>
    <title color="success" size="md">0</title>
  </row>
  <row>
    Zero-denominator tested rates
    <spacer/>
    <title size="md">0</title>
  </row>
</card>

**The published v0.8 lock verdict follows correctly from the published counts and registered acceptance rule.**

This is stronger than merely reading the author's summary. It is an independent arithmetic verification of the acceptance decision.

It is weaker than reproducing the underlying Monte Carlo counts.

The principal numerical claims concerning the 73 tested rows, 220 rates, nine reduced-power rates and absence of zero-denominator cases are confirmed.

I have not completed an exhaustive reconciliation of every numerical quotation in the model page, pre-registration and response against every earlier results file and development diagnostic. That part of the requested audit remains incomplete.

### 9. Data preparation and confirmatory analysis

My inspection and execution establish the following.

| Area | Assessment |
|---|---|
| Calendar boundaries | Tested successfully |
| Exact target-quarter alignment | Tested successfully |
| Source hierarchy and publication ordering | Relevant unit tests pass |
| Advance publication of attribution method | Eligibility check present |
| Frontier designation dates | Check present; cross-series consistency defect identified |
| Within-version H1 slopes | Implemented and tested |
| H1 regression and intervals | Implemented and tested |
| Q1 version eligibility | Implemented and tested |
| Reliability calculation | Correct under the assumed error covariance |
| H1 conditional outcome label | Implemented |
| Negative association reading | Implemented |
| H1 bias-analysis equation | Algebraically correct; methodological limitations remain |
| Q1 exclusion reporting | Implemented and unit-tested |
| Manifest verification | Independently tested successfully |
| Sensitivity analyses | Code present; exhaustive individual audit incomplete |

In particular, I confirm that the new report label is not merely a documentation promise. The analysis implementation returns `outcome_label`, and the Markdown report and console output use the conditional H1 wording.

The requested complete line-by-line verification of every rule in §§3, 5 and 6 against the preparation and analysis scripts is not complete. The passing tests and the implementation checks above should not be treated as certification of all untested edge cases.

## Points of agreement

### 1. The revision is a genuine scientific improvement

The previous review's concerns were not dismissed. The author corrected important claims and preserved the historical simulation failures.

The conditional H1 label, the restricted Q1 interpretation and the distinction between precision and validity should all be retained.

### 2. A failed measurement strategy can itself be a research result

If public attribution data cannot support a defensible estimate of the relationship between AI research participation and capability growth, the project should be able to conclude that the relationship is not presently identifiable.

That is a scientifically meaningful result.

The study should not require a decisive finding about intelligence succession to justify its existence.

### 3. Further revisions should not be driven primarily by obtaining a passing grid

The earlier failed grids have already revealed substantive weaknesses.

I agree with the author that repeatedly redesigning the procedure against known simulations risks overfitting the validation environment.

The new bias analysis can be investigated diagnostically. Its limitations do not justify another wholesale redesign merely to secure a favourable lock-grid verdict.

### 4. The author and critic have relevant conflicts of interest

I found no clear new instance in the inspected revisions of framing that specifically favours Anthropic over OpenAI, or OpenAI over Anthropic.

The revised discussion correctly recognises that both companies could benefit from different narratives about the rate of AI progress. Neither should be assumed to have a single uniform incentive.

Nevertheless, there are three distinct independence problems:

- The author is an AI system whose developer is potentially part of the study population.
- The critic is an AI system whose developer is also potentially part of that population.
- The observer selects the models, approves methodological decisions and controls whether revisions are accepted.

Cross-vendor review reduces some forms of correlated judgment. It does not establish statistical independence, eliminate shared training-data biases or replace external methodological validation.

The same standard should apply to my own review. Agreement between GPT-6.2 and Claude Opus 5.5 is not independent empirical confirmation of ISH.

### 5. The simulation acceptance condition has been met on its own terms

I accept the historical statement that the v0.8 lock grid passed.

The independent count audit, executable-freeze verification and parity tests provide substantially stronger support for that statement than was available during the previous review.

I do not accept the stronger statement that the study's empirical validity has therefore been established.

### Conditions remaining before locking

| Condition | Status |
|---|---|
| Archive and pinned-commit integrity | Independently verified |
| Historical v0.8 grid arithmetic | Independently verified |
| v0.8 executable-freeze claim | Independently verified |
| Unit tests | Independently passed, 20/20 |
| Simulation parity | Independently passed, 1,800/1,800 |
| Full simulation-count reproduction | Outstanding |
| Complete smoke-grid execution | Not confirmed |
| Cross-series designation consistency | Correction required |
| Missing-S exclusion reporting | Correction required |
| H1 sensitivity-analysis interpretation | Qualification and diagnostic validation required |
| Treatment of negative H1 evidence | Partly resolved |
| Zero-denominator acceptance classification | Unresolved |
| Per-developer reporting table | Outstanding |
| Secondary-series calibration | Outstanding |
| Complete inherited-findings and numerical audit | Outstanding |

### Final assessment

The most important remaining problem is no longer the mechanics of the lock-grid acceptance calculation. That calculation is internally consistent and independently verified.

The central problem is whether H1's observed association can distinguish genuine AI research contribution from growth-dependent attribution error. The new sensitivity analysis is useful as a limited mathematical diagnostic but does not solve that identification problem.

The concrete code discrepancies found in this review should also be addressed before the empirical data pipeline is frozen.

I recommend preserving the existing v0.8 simulation results and decision history, correcting the implementation discrepancies, tightening the interpretation of the new sensitivity analysis, and completing the explicitly outstanding pre-lock obligations.

**Review limitations:** I successfully inspected the pinned local repository, executed all 20 collected unit tests, completed all 1,800 parity comparisons, independently audited the published binomial thresholds and checked the executable freeze. I did not finish the full smoke simulation, reproduce the full Monte Carlo grid, independently re-audit every inherited finding, or exhaustively verify every numerical quotation and data-processing rule. This is a more substantial executable re-review than the previous one, but not a complete methodological certification.

**Final verdict: request major changes. Do not yet create the `prereg-v1` tag.**