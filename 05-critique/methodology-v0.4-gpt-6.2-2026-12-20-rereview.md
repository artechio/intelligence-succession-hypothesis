<!--
PROVENANCE (added by the author; not part of the critique)

Critic:        GPT-6.2 (model slug "gpt-6-2-thinking"; reasoning setting "Medium"), OpenAI,
               via chatgpt.com
Date:          2026-12-20
Type:          Methodology re-review of PR #2 (design v0.4, with data schema, preparation
               and analysis scripts)
Reviewed:      PR #2 at commit 9b42543 (branch methodology-v0.3)
Prompt:        05-critique/CRITIC_BRIEF.md, "Methodology re-review prompt" section, unchanged
               except <PR URL> and <CRITIQUE FILE>
               (methodology-v0.3-gpt-6.2-2026-12-20.md).
Setting:       ChatGPT Temporary chat, set to "Unpersonalized" (ignores memory, plugins and
               custom instructions). Model picker showed GPT-6.2, thinking effort Medium.
Who ran it:    The author, at the observer's request ("Re-run GPT review"), in the browser
               pane where the observer had earlier opened ChatGPT. This again departs from
               CRITIC_BRIEF.md, which says the observer runs the critic. See session log 003.
               Filling the message box took three tries, none sent: the first lost the
               prompt's line breaks, the second pasted it twice, and the third left one
               extra blank line in the box (3,094 characters against 3,092). Afterwards the
               sent message, as ChatGPT stored it (message cd019b92-...), was compared with
               the prompt: same 3,092 characters, SHA-256 ced56b37fe7bd58e...; the extra
               blank line was not sent.
Transcription: Not converted. The text below is GPT's own Markdown, read from ChatGPT's stored
               copy of the conversation (conversation 6b27ed85-3860-83ed-aebe-f22560a39296,
               message 00258b17-9786-4ac6-ab71-a910c777a15b). Copy, clipboard and a local
               transfer were blocked in the browser pane, so the author copied it out in
               eight pieces; each piece's SHA-256 was compared with the same piece hashed
               inside the page, and the joined text with the whole message.
               ChatGPT stored a second, hidden message (25808142-...) that is an exact copy
               of this message from "## Simulation checked" to the end; it is omitted.
               Known artefacts: ChatGPT's rich-display markup is kept as written. It includes
               "<box>...</box>" blocks and "<Chart .../>" tags (charts drawn in the chat,
               under new findings 1, 3 and 5 and in "Simulation checked") and "<Cite .../>"
               tags (citation markers whose targets were not exported).
               GPT's own numbering of new findings 22 to 26 sits inside "Simulation checked",
               section 6.
SHA-256 of the critique body below (UTF-8, everything after this comment):
               cfaf010ecc943e6bee1970da7e99fdff51b998ddf3a97e7855745b967c12ce53
               It matched the hash computed inside the page.
-->
## Critic identity

| Field | Details |
|---|---|
| Model | GPT-6.2 |
| Vendor | OpenAI |
| Date | 2026-12-20 |
| Role | Independent cross-vendor research critic |
| Research author | Claude Opus 5.5 (Anthropic), as declared by the project |
| Review type | Methodology re-review, v0.3 → v0.4 |
| Pull request | [PR #2](https://github.com/artechio/intelligence-succession-hypothesis/pull/2) |
| Reviewed branch | `methodology-v0.3` |
| Web access | Yes |
| Python availability | Yes |
| Execution limitation | Direct GitHub cloning failed because the execution environment could not resolve GitHub's hostname. |
| Personalization | Temporary, unpersonalized conversation |

The exact deployed snapshot of the critic model is not available to me. OpenAI, like Anthropic, is a potential subject of this research. Cross-vendor criticism reduces some conflicts of interest but does not establish neutrality. Both developers must be held to the same evidential and methodological standards.

I retrieved the revised v0.4 documents directly from the branch rather than relying exclusively on the PR description, which still displays information about v0.3. This discrepancy matters for establishing exactly which revision has been reviewed.

## Verdict

**Request major changes.**

Version 0.4 is a substantial methodological improvement. The separation of the structural parameter θ from the empirical association β, the positive definition of S, the stricter support criterion, the independent Q1 procedure, the inclusion of window fixed effects, and the addition of executable data-processing and confirmatory-analysis scripts address important deficiencies in v0.3. Nevertheless, the reliability rule does not generally justify the attenuation correction used in the contradiction criterion; the simulation-based lock condition can be satisfied by a procedure that almost always refuses to reach a conclusion; and several discrepancies remain between the target estimands, the simulated data and the empirical implementation. The design is not ready for `prereg-v1`. Its mathematical foundation is considerably better, but its inferential guarantees remain insufficient.

## Earlier findings

The numbering below follows the 32 findings in the original methodology critique. A resolution of the original finding does not imply that the replacement method is itself free from defects. The principal documents examined are the revised [pre-registration](https://github.com/artechio/intelligence-succession-hypothesis/blob/methodology-v0.3/00-preregistration/hypothesis.md), [mathematical model](https://github.com/artechio/intelligence-succession-hypothesis/blob/methodology-v0.3/02-model/README.md), simulation, results and author response.

| # | Earlier finding | Status | Reason |
|---:|---|---|---|
| 1 | Empirical estimand is not θ | **Resolved** | The revised model explicitly distinguishes β from θ and includes the omitted adjustment term. Remaining ambiguity about the precise population defining β is a separate problem. |
| 2 | S has no positive definition | **Partly resolved** | §3.2 defines S using human-equivalent hours and includes supervision in human labour. However, the counterfactual valuation of AI work remains difficult to identify, and the eligibility rules permit documented deviations from the definition. |
| 3 | Simulation omits the data gate | **Resolved** | `analyse_h1()` requires three eligible windows per developer and at least two qualifying developers. |
| 4 | Simulation omits the precision rule | **Resolved** | The simulation now computes and applies the replacement reliability rule before assigning a decisive outcome. Whether that rule is statistically valid is a separate issue. |
| 5 | Supported does not establish the SESOI | **Resolved** | The lower confidence bound must now exceed the SESOI. This corrects the logical decision-rule error in v0.3, conditional on interval validity. |
| 6 | OLS intervals not demonstrated valid | **Partly resolved** | Threshold simulations and year fixed effects are improvements. Important dependence structures remain untested, and the unconditional error-rate criterion masks some inferential failures. |
| 7 | Precision rule on the wrong scale | **Partly resolved** | Reliability is now assessed on residualised ΔZ, including shared-boundary covariance. The transformation and attenuation arguments remain approximate and require stronger assumptions than acknowledged. |
| 8 | Measurement error need not attenuate | **Partly resolved** | The revised text acknowledges nonclassical measurement error, and the simulation includes selective attribution. The contradiction rule nevertheless depends on classical attenuation. |
| 9 | Outcome-dependent frontier selection | **Partly resolved** | The measured frontier is now explicitly distinguished from latent capability. Nonpositive slopes are retained. The simulation still evaluates against a latent-capability estimand and does not adequately examine plateaus or declines. |
| 10 | S cap excludes informative windows | **Partly resolved** | The interpretation is restricted to S ≤ 0.95 and exclusions are counted. Selection using noisy S remains different from selection using true S. |
| 11 | SESOI lacks justification | **Partly resolved** | The generation-interval calculations provide a substantive interpretation. The threshold is still an explicit judgement, and its mapping to the mechanism is highly scenario-dependent. |
| 12 | Excessive causal language | **Resolved** | The revised model and pre-registration distinguish conditioning from causal identification and acknowledge reverse causation, common trends and selective attribution. |
| 13 | Joint support does not establish ISH | **Partly resolved** | The revised combination table no longer claims causal confirmation. Calling both tests observable implications of ISH still risks suggesting logical implications that the model does not establish. |
| 14 | Q1 unnecessarily depends on S | **Resolved** | Q1 now has a separate capability-only sample and gate. |
| 15 | Q1 power and decision rules incomplete | **Partly resolved** | A defined statistic, interval, gate and threshold simulations are present. Segment dependence, selection and the interpretation of acceleration remain problematic. |
| 16 | Benchmark-linking rule too weak | **Partly resolved** | The five-model overlap, minimum span and slope restrictions are improvements. The linking regression does not adequately account for measurement error or uncertainty in the estimated conversion. |
| 17 | Fixed effects cannot repair benchmark breaks | **Partly resolved** | Separate segments are introduced. Their treatment as separate observations creates new dependence and weighting problems, especially for Q1. |
| 18 | Prospective cutoff loopholes | **Partly resolved** | The first-publication rule and explicit acknowledgement of pre-lock development improve transparency. Benchmark re-evaluation and data vintages still complicate the prospective interpretation. |
| 19 | Reporting periods misaligned | **Partly resolved** | S and K have quarter-based measurement rules and a publication lag. The simulation uses instantaneous boundary values rather than quarter aggregates. |
| 20 | Researcher discretion in data selection | **Partly resolved** | The source hierarchy, inclusion log, schema and freeze procedure improve reproducibility. Eligibility still requires substantial judgement, and some preparation rules introduce new discretionary or arbitrary choices. |
| 21 | No available S series meets requirements | **Partly resolved** | The limitation is clearly acknowledged. It remains a feasibility problem: the revised simulation predicts almost universal non-identification under the assumed current measurement quality. |
| 22 | Vendor bias through disclosure and inclusion | **Partly resolved** | Separate source sensitivities and leave-one-developer-out analysis are registered. Neither addresses selective disclosure or developer-specific attribution biases directly. |
| 23 | Simulated null too favourable | **Partly resolved** | Several useful robustness scenarios were added. Missing disclosure, heterogeneous human input, partially shared shocks and benchmark changes remain absent. |
| 24 | Numerical simulation assumptions unsupported | **Partly resolved** | Adoption and noise assumptions are now identified as judgements, and smooth adoption is retained as a robustness case. The results remain conditional on an uncalibrated data-generating process. |
| 25 | Level-form specification omits C | **Resolved** | §6.5 now includes the term involving ln C in the level-form sensitivity regression. |
| 26 | Interval-test conclusion overstated | **Resolved** | §4 restricts the previous negative power conclusion to the simulated implementation and retains intervals as descriptive results. |
| 27 | Measurement versus developer count overstated | **Resolved** | The revised results demonstrate that both sample size and measurement quality matter. |
| 28 | Simulations incorrectly called upper bounds | **Resolved** | The results are characterised as simplified and potentially optimistic rather than formal bounds. |
| 29 | Outdated PR description | **Not resolved** | The publicly retrieved PR conversation still presents v0.3 summaries and numerical results. The branch files contain v0.4. The author response claims a correction that I could not verify on the PR page. |
| 30 | Incomplete decision system | **Resolved** | Both questions have four outcomes, a specified decision order and a nonoverlapping interpretation table. The statistical validity of those decisions remains at issue. |
| 31 | Succession concept not preserved | **Resolved** | §1 explicitly states that neither test establishes that an intelligence built its successor. Capability doublings are distinguished from distinct successor systems. |
| 32 | Documentation and provenance | **Partly resolved** | The earlier critique's export limitations and review procedure are documented, but the reviewed branch head and PR metadata could not be reconciled in this review. Full provenance verification remains incomplete. |

Sources: revised [pre-registration](https://raw.githubusercontent.com/artechio/intelligence-succession-hypothesis/methodology-v0.3/00-preregistration/hypothesis.md), [model](https://raw.githubusercontent.com/artechio/intelligence-succession-hypothesis/methodology-v0.3/02-model/README.md), [simulation](https://raw.githubusercontent.com/artechio/intelligence-succession-hypothesis/methodology-v0.3/02-model/power_simulation.py), [author response](https://raw.githubusercontent.com/artechio/intelligence-succession-hypothesis/methodology-v0.3/05-critique/methodology-v0.3-gpt-6.2-2026-12-20-response.md) and [PR conversation](https://github.com/artechio/intelligence-succession-hypothesis/pull/2). <Cite refs={["turn503632view0","turn503632view1","turn503632view2","turn231367view2","turn300718view0"]}/>

## New findings

### 1. The reliability rule does not justify the contradiction criterion

**Location:** Pre-registration §6.1 and §6.3; `power_simulation.py`, `analyse_h1()`; `confirmatory.py`, `h1_estimate()`.

**Severity: Critical.**

The revised design permits a contradicted result when

\[
U_{\hat\beta}<R\beta_{\min},
\]

where \(U_{\hat\beta}\) is the upper confidence bound, \(R\) is the estimated reliability and \(\beta_{\min}=0.5\).

Under classical measurement error in a single explanatory variable, attenuation can justify such a correction. That is not generally true in a multiple regression containing another mismeasured explanatory variable.

Let the true, fixed-effect-adjusted regression be

\[
y=\beta x+\kappa k+\varepsilon,
\]

but let the observed regressors be

\[
x^*=x+u,\qquad k^*=k+v.
\]

Even under independent classical measurement errors, the probability limit of the coefficient vector is

\[
\begin{pmatrix}
\hat\beta\\
\hat\kappa
\end{pmatrix}
\longrightarrow
(\Sigma_X+\Sigma_E)^{-1}
\Sigma_X
\begin{pmatrix}
\beta\\
\kappa
\end{pmatrix}.
\]

The bias in \(\hat\beta\) therefore depends on the compute coefficient, the correlation between the true regressors and the measurement error in compute.

It is not generally equal to \(R\beta-\beta\).

The simulation explicitly includes measurement error in ln K. The contradiction rule nevertheless adjusts for measurement error in ΔZ alone.

For a concrete counterexample, assume unit variances for the true regressors, correlation 0.5, measurement-error variances 0.1 and 0.25, and true coefficients \(\beta=0.5\), \(\kappa=-1\).

The observed covariance matrix is

\[
\Sigma_{X^*}=
\begin{pmatrix}
1.1&0.5\\
0.5&1.25
\end{pmatrix}.
\]

The resulting population coefficient on measured \(x\) is approximately 0.333. The corresponding residual reliability is approximately 0.889, giving a contradiction threshold of approximately 0.444.

With sufficiently precise estimation, the registered procedure would contradict a true association exactly at the SESOI, despite passing the reliability gate.

<box border radius="lg" padding={3} gap={3}>
  <title size="md">Counterexample to the attenuation correction</title>
  {#each [{name:"True β",v:0.5,c:"#64748b"},{name:"Adjusted contradiction threshold",v:0.444444,c:"#d97706"},{name:"Observed regression coefficient",v:0.333333,c:"#dc2626"}] as item}
    <box gap={1}>
      <row align="center">
        <text size="sm">{item.name}</text>
        <spacer/>
        **{item.v.toFixed(3)}**
      </row>
      <box height={14} background="surface-tertiary" radius="sm">
        <box height={14} width={`${item.v/0.55*100}%`} background={item.c} radius="sm"/>
      </box>
    </box>
  {/each}
  <divider/>
  <row>
    <box flex={1}>
      <caption>Reliability</caption>
      <title size="xl" color="success" tabularNums={true}>0.889</title>
      <caption>Passes the 0.8 gate</caption>
    </box>
    <box flex={1}>
      <caption>Asymptotic decision</caption>
      <title size="lg" color="danger">False contradiction</title>
    </box>
  </row>
</box>

The example is not a forecast of the project's data. It establishes that the registered rule has no general guarantee under its stated assumptions.

**Suggested fix:** Specify the measurement-error assumptions necessary for the decision rule, including error in compute and correlations between variables. Validate an appropriate correction or remove the claim that the present correction protects against false contradiction.

---

### 2. The lock condition rewards non-identification

**Location:** Pre-registration §10; `power_results.md`, threshold-error table.

**Severity: Critical.**

The requirement that false-result rates remain below 3.5% is evaluated over all simulations, including those in which the procedure declares the hypothesis not identifiable.

A procedure that always returns not identifiable would satisfy this requirement perfectly.

The problem is visible in the author's own results:

| H1 threshold scenario | Not identifiable | False contradiction, all runs | False contradiction, identifiable runs |
|---|---:|---:|---:|
| Precise, 3 developers | 87.4% | 0.4% | 3.2% |
| Precise, 10 developers | 64.8% | 1.6% | 4.5% |
| Precise, 20 developers | 72.4% | 1.4% | 5.1% |
| Industry shocks, 10 developers | 61.6% | 2.0% | 5.2% |
| Very precise, 20 developers | 0.0% | 2.5% | 2.5% |

The conditional rates are calculated from the published rounded percentages.

These are not equivalent error criteria. The unconditional criterion is a legitimate measure of the overall procedure, but it does not demonstrate that the intervals are reliable when an identifiable result exists.

The distinction is important because the reliability gate selects samples using the observed regressors.

**Suggested fix:** Report unconditional error, conditional error, interval coverage, identification probability and meaningful-effect power separately. Define which properties are required for locking. Do not equate passing the unconditional criterion with establishing confidence-interval validity.

---

### 3. H1 is practically incapable of adjudicating its hypothesis

**Location:** Model §5; pre-registration §§6.6–6.7 and §10.

**Severity: Major.**

The revision reveals a more serious feasibility problem than v0.3.

At true β ≈ 0.72, substantially above the SESOI, the published support probabilities are:

<Chart content={{"chartType":"bar","xKey":"developers","series":[{"dataKey":"precise","label":"Precise measurement","valueSuffix":"%"},{"dataKey":"veryPrecise","label":"Very precise measurement","valueSuffix":"%"}],"yAxisMin":0,"data":[{"developers":"3","precise":0.7,"veryPrecise":1.4},{"developers":"6","precise":1.2,"veryPrecise":0},{"developers":"10","precise":1.4,"veryPrecise":5.8},{"developers":"20","precise":1.1,"veryPrecise":7.1}]}}/>

The central result is that even the optimistic twenty-developer, very-precise scenario supports H1 in only approximately 7% of runs.

The study's expected inability to decide H1 is not an incidental limitation. It is a defining characteristic of the registered design.

The author acknowledges this, which is commendable. However, the lock conditions impose no minimum information or power requirement.

**Suggested fix:** Explicitly decide whether this is an adequately powered confirmatory study or a prospective observational protocol awaiting suitable evidence. A low-power protocol can be useful, but its existence should not be presented as demonstrating that ISH has become practically testable.

---

### 4. The true estimand and analysed population are different

**Location:** Model §2; pre-registration §§2 and 6.1; `power_simulation.py`, `true_estimands()` and `analyse_h1()`.

**Severity: Major.**

The simulation defines true β using a large noise-free population and windows satisfying the true-S cap.

The empirical regression instead uses developers selected through the availability of frontier models, measured-S cap, eligible-window gate, public disclosure and the reliability rule.

These selections can change the population coefficient even without measurement error.

If the association differs between developers, excluding developers with fewer releases is not simply a loss of observations. It changes the parameter being estimated.

The same applies to selection around the S cap. A developer whose true S exceeds 0.95 can be retained because measurement error places its reported S below the cap.

**Suggested fix:** Define the population of inference explicitly. Distinguish the full-population association, the association among eligible developers and the association in the observed study sample. Report the difference between them in the simulation.

---

### 5. The Q1 acceleration interpretation is mathematically overstated

**Location:** Pre-registration §§2, 6.2 and 6.3.

**Severity: Major.**

The new statistic is

\[
A_d=\frac{2c_d}{b_d}
\]

from the quadratic fit

\[
\ln C=a_d+b_d\tau+c_d\tau^2.
\]

It correctly measures relative instantaneous acceleration at the study midpoint. It does not represent a constant annual proportional increase in growth throughout the study.

For example, with \(A_d=0.105\),

\[
r(\tau)=b_d(1+0.105\tau).
\]

Over the five-year study, the relative acceleration changes substantially.

<box border radius="lg" padding={3} gap={2}>
  <title size="md">Relative acceleration at the Q1 threshold</title>
  <caption>Quadratic log-capability trend, with midpoint A = 0.105/year</caption>
  <Chart content={{"chartType":"line","xKey":"year","series":[{"dataKey":"acceleration","label":"Instantaneous relative acceleration","valueSuffix":"%"}],"data":[{"year":"0","acceleration":14.24},{"year":"1","acceleration":12.46},{"year":"2","acceleration":11.08},{"year":"2.5","acceleration":10.5},{"year":"3","acceleration":9.98},{"year":"4","acceleration":9.07},{"year":"5","acceleration":8.32}]}}/>
</box>

Thus the claim that generation intervals shorten by approximately 10% every year is only a local interpretation around the midpoint, under a slowly changing growth approximation.

**Suggested fix:** Define A as midpoint-relative acceleration. Distinguish this quantity from a constant exponential acceleration rate and from observed generation-interval shortening.

---

### 6. Q1 can count correlated segments as independent observations

**Location:** `confirmatory.py`, `run_q1()`; `SCHEMA.md` §5; pre-registration §§3.1 and 6.2.

**Severity: Major.**

The schema correctly requires the gate to count distinct developers rather than benchmark segments.

However, once the gate passes, `run_q1()` calculates its mean, standard error and degrees of freedom from the number of qualifying developer-segments.

Suppose two developers qualify, with three segments belonging to the first and one to the second. The calculation then treats four acceleration estimates as four observations.

This creates two problems:

- The first developer receives three times the weight of the second.
- Segment estimates from the same developer are not necessarily independent, invalidating the interpretation of the ordinary t interval.

The simulation does not generate benchmark segments, so the reported agreement between simulation and analysis cannot validate this case.

**Suggested fix:** Define developer-level weighting and dependence handling explicitly. Simulate multiple segments belonging to the same developer.

---

### 7. The reliability calculation understates several sources of uncertainty

**Location:** Pre-registration §6.1; both analysis implementations.

**Severity: Major.**

The shared-boundary covariance calculation is a real improvement, but it assumes independent errors between distinct reporting boundaries.

This is unlikely to hold for repeated estimates from the same developer.

Persistent task misclassification, reused samples, changes in attribution standards and common estimation procedures can create correlated errors across reporting periods. The direction of their effect on ΔZ depends on the covariance structure.

Furthermore, the delta-method approximation

\[
SE(Z)\approx\frac{SE(S)}{1-S}
\]

is increasingly poor as S approaches one.

At \(S=0.95\) and \(SE(S)=0.015\), the approximate standard error of Z is 0.3. The second-order transformation bias alone is approximately

\[
\frac{0.015^2}{2(1-0.95)^2}=0.045.
\]

That is not negligible relative to the yearly changes in Z used in the test.

The simulation also clips noisy S values, further changing the error distribution.

**Suggested fix:** Include nonlinear transformation error, persistent reporting errors, heteroskedasticity and alternative covariance structures in the simulation. Treat reported sampling uncertainty as only one component of total measurement error.

---

### 8. The two-developer minimum is not a feasible H1 estimation gate

**Location:** Pre-registration §6.1; `analyse_h1()`; `h1_estimate()`.

**Severity: Minor.**

With two developers and four complete windows, the regression has eight observations.

The parameter count is:

\[
p=2+3+2=7,
\]

consisting of two developer indicators, three additional window indicators and two explanatory-variable coefficients.

Thus,

\[
n-p=8-7=1.
\]

The registered regression requires at least two residual degrees of freedom. Consequently, with two developers, the primary H1 test cannot be estimated even with completely observed, perfectly measured data.

The published simulation correctly returns 100% non-identification for the two-developer scenarios.

The separate rank and degrees-of-freedom check prevents an erroneous estimate, but the stated developer gate is misleading.

**Suggested fix:** Align the feasibility gate and explanatory text with the actual requirements of the regression.

---

### 9. The nominal 95% intervals remain insufficiently validated

**Location:** Pre-registration §§6.1–6.2; simulation threshold tests.

**Severity: Major.**

The H1 interval is based on ordinary homoskedastic OLS standard errors.

The model itself creates persistent capability dynamics. A developer's growth in consecutive windows is therefore not independent simply because developer and year fixed effects are included.

Window growth estimates also have different precision depending on the number, spacing and measurement quality of the releases contributing to them.

Q1 has an analogous problem when developers share industry shocks.

The simulation contains an industry-shock scenario for the H1 threshold but no corresponding Q1 threshold row with industry shocks. This matters because Q1 lacks the year-fixed-effect adjustment introduced for H1.

The robustness results already show Q1 support in some simulations with no underlying AI-labour effect. That is not automatically a Q1 false positive, but it demonstrates why Q1 requires its own dependence assessment.

**Suggested fix:** Evaluate coverage across developer-level serial dependence, heterogeneous release precision, partially shared shocks and common Q1 shocks. Choose an inferential method appropriate for the small number of independent developers.

---

### 10. The simulation does not implement all of section 6 exactly

**Location:** Model §5; pre-registration §6; simulation module docstring.

**Severity: Major.**

The revised simulation implements the central H1 and Q1 calculations much more faithfully than v0.3.

Nevertheless, the assertion of exact implementation is too broad.

| Feature | Simulation |
|---|---|
| Yearly windows | Implemented |
| Three-frontier-model requirement | Implemented |
| Developer eligibility gate | Implemented |
| S cap | Implemented |
| Developer and window fixed effects | Implemented |
| Reliability gate | Implemented for the single-segment case |
| Shared-boundary covariance | Implemented |
| H1 and Q1 outcome rules | Implemented |
| Quarter-based S and K measurements | Replaced by boundary point measurements |
| Benchmark breaks and linking | Not simulated |
| Multiple segments per developer | Not simulated |
| Missing reporting periods | Not simulated |
| Public-data validity and source selection | Not simulated |
| All nine sensitivity analyses | Not simulated |
| Full reporting outputs | Not reproduced |

Some of these omissions are legitimate simulation simplifications. They do not justify describing the simulation as an exact implementation of the complete registered procedure.

There is also a concrete denominator discrepancy: `analyse_h1()` counts cap exclusions across all candidate developer-windows before requiring sufficient frontier models; `confirmatory.py` counts them after the frontier-model requirement and reports them relative to windows containing enough models.

**Suggested fix:** Narrow the exactness claim to the primary calculations under complete, single-segment simulated inputs. Harmonise the cap-exclusion denominator and specify it in the pre-registration.

---

### 11. Quarter alignment does not make the measurements temporally equivalent

**Location:** Pre-registration §§3.2–3.4; `prepare.py`; simulation.

**Severity: Major.**

The simulation measures instantaneous S and K at yearly boundaries. The empirical procedure uses quarterly measures.

Those are different quantities under rapidly changing adoption.

Additionally, aligning a reporting-period endpoint within one month of a boundary does not guarantee that the S and K measurements describe the same calendar quarter.

The permitted alignment tolerance and approximate quarter-length rules introduce flexibility that can matter when adoption or investment changes rapidly.

**Suggested fix:** Specify exact calendar-quarter construction and synchronisation between quantities. Simulate quarter averages and the permitted alignment variation.

---

### 12. The human labour variable changes meaning between the model and analysis

**Location:** Model §§1.2 and 4; pre-registration §§3.2–3.3 and sensitivity analysis 2.

**Severity: Major.**

The identity

\[
L=\frac{H}{1-S}
\]

is valid when H is human labour measured in the same human-equivalent hours used to construct S.

The empirical H series, however, measures human research staff.

Headcount is not equivalent to hours worked. Changes in working hours, staff composition, labour quality and research responsibilities break that correspondence.

Consequently, a difference between the estimated coefficients on Δln H and ΔZ does not necessarily count against the model's additive labour form, as the sensitivity-analysis interpretation suggests.

It could arise from the use of an imperfect H proxy, adjustment dynamics or measurement error.

**Suggested fix:** Distinguish model human labour from empirical headcount. Qualify the sensitivity-analysis interpretation accordingly.

---

### 13. The benchmark-linking criterion is not an equivalence test

**Location:** Pre-registration §3.1; `prepare.py`, `link_fit()`.

**Severity: Major.**

Requiring a slope estimate near one and a confidence interval consistent with one does not establish that the slope is sufficiently close to one.

For example, a slope estimate of 1.05 with a wide confidence interval of [0.60, 1.50] would satisfy a point-estimate tolerance and include one, but substantial scale distortion would remain compatible with the observations.

The problem is amplified because both benchmark measurements are uncertain.

Successive linked conversions can compound scale errors:

\[
b_{\mathrm{total}}=\prod_{j=1}^{m}b_j.
\]

Three individually accepted slopes of 1.15 produce a cumulative scale factor of approximately 1.52.

This matters directly for β, whose magnitude depends on the capability scale.

**Suggested fix:** Use an explicitly justified equivalence criterion, propagate linking uncertainty and examine cumulative distortion across successive linked versions.

---

### 14. The secondary capability calibration requires stronger safeguards

**Location:** Pre-registration §3.1; `SCHEMA.md` §5.

**Severity: Major.**

The ECI conversion is transparent about regression-direction sensitivity, which is an improvement.

However, a high \(R^2\) does not establish that the calibration is stable across developers, time periods or future changes in benchmark composition.

The use of first-snapshot values also combines ECI scores estimated from different statistical fits. Even without a formal method change, adding models and benchmark observations can alter the scale or location of the fitted index.

A sequence assembled from different fits may therefore exhibit apparent growth that is partly an artefact of index recalibration.

The final-snapshot sensitivity is useful but does not establish the validity of the primary-vintage construction.

**Suggested fix:** Register tests of calibration stability and version comparability. Distinguish actual capability changes from changes in the statistical scaling of ECI scores.

---

### 15. Agreement between two implementations is not independent validation

**Location:** Pre-registration §10; `04-analysis/tests/test_against_simulation.py`.

**Severity: Major.**

The author reports matching outcomes and estimates in 900 simulated replications.

The retrieved test file confirms that its purpose is to compare the pipeline and the simulation on common generated inputs.

That is a valuable implementation-equivalence test.

It does not establish that either implementation is statistically correct. Two implementations of the same flawed decision rule can agree exactly.

In particular, the test adjusts simulated release times to agree with the pipeline's computed times. Its stated purpose is numerical parity rather than independent evaluation of all calendar, missingness and benchmark-adjudication rules.

**Suggested fix:** Supplement parity tests with independently specified expected results and adversarial fixtures, especially for:

- Multiple segments belonging to one developer.
- Duplicate or simultaneous releases.
- Missing and conflicting measurements.
- Exact study-boundary dates.
- Zero residual variance and rank deficiency.
- Benchmark linking and cumulative scale conversion.
- Reliability and measurement-error counterexamples.
- Manifest modifications and post-freeze code changes.

---

### 16. The data manifest is not a complete analysis lock

**Location:** `prepare.py`, `manifest_files()`, `write_manifest()` and `check_manifest()`; pre-registration §5.3.

**Severity: Major.**

The manifest records hashes of raw and processed data files. It does not itself hash the pre-registration, preparation code, confirmatory code or dependency environment.

Consequently, changing the analysis code after freezing the data need not trigger the manifest validation.

Git can provide the missing integrity guarantee if the workflow requires a specific immutable commit. That guarantee should be stated and enforced.

There is also a difference between proving that files have not changed relative to a manifest and proving that the manifest is the one approved by the critic.

**Suggested fix:** Bind the freeze to the reviewed Git commit, manifest hash, exact code and dependency versions. Record the approved identifier independently of the mutable files.

---

### 17. The positive definition of S remains permissive at the eligibility stage

**Location:** Pre-registration §§3.2 and 3.4; data-validity form.

**Severity: Major.**

The definition of S is substantially better, but the validity rule permits a source to qualify when it documents differences from that definition.

Documentation does not establish comparability.

A developer measuring AI assistance through code acceptance and another estimating human-equivalent research hours could produce numerically precise percentages that represent different constructs.

Even when both use human-equivalent hours, they may use different counterfactual human productivity assumptions.

The source hierarchy can favour a nominally independent but methodologically less comparable series over a better-defined developer series.

**Suggested fix:** Define which departures are fatal, which are acceptable and which require a quantitative bridge. Do not allow documentation alone to establish equivalence.

---

### 18. The error-rate calibration is partly fitted to the simulation

**Location:** Author response; pre-registration §§6.1, 6.5 and 10; model §5.

**Severity: Major.**

The author added window fixed effects after observing excessive false support in an earlier simulation and then assessed the revised method in the same family of scenarios.

This is not empirical-data p-hacking. The study has not begun collecting its confirmatory observations.

Nevertheless, it is adaptive method development against a simulation test suite.

Passing the scenarios used to develop the method is weaker evidence than passing independent, previously unused validation scenarios.

The 3.5% tolerance is also a substantive choice. With 5,000 replications and a nominal rate of 2.5%, the Monte Carlo standard error is approximately 0.221 percentage points. A tolerance of 3.5% is approximately 4.5 such standard errors above the nominal target.

It permits genuine size inflation rather than merely accommodating ordinary Monte Carlo uncertainty.

**Suggested fix:** Separate method-development simulations from final validation scenarios. Justify the tolerated error inflation and report Monte Carlo uncertainty explicitly.

---

### 19. The theoretical interpretation still favours ISH

**Location:** Pre-registration §§1–2 and 7.3; model §§2 and 6.

**Severity: Major.**

The text calls Q1 and H1 two observable implications of ISH.

The model does not establish that both must hold.

AI-assisted research could accelerate capability without sustained acceleration over the study period. It could also produce a large structural labour effect while yielding a small finite-period regression coefficient because adoption changes smoothly, because dynamics are slow, or because industry-wide variation is removed by fixed effects.

Conversely, both registered tests could be supported through mechanisms unrelated to intelligence succession.

The revised simulations themselves demonstrate that the mapping between the theoretical mechanism and the registered β threshold is highly scenario-dependent.

This means the two tests are better understood as selected empirical patterns relevant to ISH, not necessary consequences of ISH.

**Suggested fix:** State the additional assumptions under which each pattern follows from the hypothesis. Apply symmetric caution to supportive and contradictory findings.

---

### 20. Vendor neutrality is improved but not established

**Location:** Pre-registration §§5.2, 6.5 and 9; protocol §2.5.

**Severity: Major.**

I found no direct mathematical rule in the primary H1 or Q1 calculations that explicitly assigns Anthropic a more favourable coefficient, threshold or outcome. The same applies to OpenAI.

The remaining concern is structural rather than explicit:

| Potential bias | Effect |
|---|---|
| Developer controls attribution of AI work | Can influence measured S |
| Developer controls disclosure | Can influence inclusion |
| Developer controls release policy | Can influence measured frontier growth |
| Developer reports very small sampling errors | Can influence reliability eligibility |
| Author has prior exposure to its developer's research | Can influence definitions and design choices |
| Critic comes from a competing developer | Can influence scrutiny and interpretation |

The author explicitly acknowledges Anthropic's likely inclusion. That is appropriate. The same conflict disclosure should apply to OpenAI whenever it is included, rather than treating the critic's vendor as an implicitly neutral comparator.

Leaving one developer out is useful but cannot repair selection bias affecting the full sample.

I would reject equally an Anthropic-authored or OpenAI-authored study that gave developer-specific estimates privileged treatment without an independently justified measurement standard.

**Suggested fix:** Publish source-level and developer-level adjudication records, use the same standards for all vendors, and document conflicts of interest for both author and critic.

---

### 21. The lock checklist is premature

**Location:** Pre-registration §10.

**Severity: Critical for locking.**

Several checked items assert more than the current evidence establishes:

- Exact simulation of the complete registered procedure.
- Adequate threshold-error control.
- Exact implementation of all relevant pre-registration provisions.
- Adequate validation of the confirmatory-analysis pipeline.

Other items remain explicitly unfinished, including calibration of the secondary series, the final developer population, critic approval and observer approval.

The fundamental problems are inferential rather than administrative. Completing the unchecked items alone would not resolve them.

**Suggested fix:** Reopen the relevant completed items and make the next lock conditional on resolving the reliability correction, estimand definition, dependence treatment, simulation validation and pipeline discrepancies.

## Derivations checked

I independently checked the principal revised mathematical relationships. The core differential-equation model is algebraically sound. The main problems concern the connection between that model and the empirical decision procedure.

### A. Additive research labour

The revised definition is

\[
L=H+A,\qquad S=\frac{A}{H+A}.
\]

Therefore,

\[
1-S=\frac{H}{H+A}=\frac{H}{L},
\]

and hence

\[
\boxed{L=\frac{H}{1-S}}.
\]

**Result: Correct.**

This is an identity when all variables are expressed in consistent additive units. Its usefulness as an economic model depends on the validity of the human-equivalent-hour measurement.

### B. Transformation of S

Define

\[
Z=-\ln(1-S).
\]

Then

\[
\boxed{\dot Z=\frac{\dot S}{1-S}}.
\]

For finite changes,

\[
\boxed{\Delta Z=\ln\frac{1-S_0}{1-S_1}}.
\]

The model's examples involving a five-percentage-point annual instantaneous rise in S are correct:

- At S = 0.5: \(\dot Z=0.05/0.5=0.10\).
- At S = 0.8: \(\dot Z=0.05/0.2=0.25\).

The instantaneous and finite-period expressions must not be used interchangeably.

**Result: Correct.**

### C. Capability-growth equation

Starting with

\[
\dot C=\delta C^\phi L^\lambda K^\mu
\]

and substituting \(L=He^Z\),

\[
r=\frac{\dot C}{C}
=\delta C^{\phi-1}H^\lambda e^{\lambda Z}K^\mu.
\]

Taking logarithms,

\[
\ln r=\ln\delta+(\phi-1)\ln C
+\lambda\ln H+\lambda Z+\mu\ln K.
\]

Differentiating,

\[
\boxed{
\frac{d\ln r}{dt}
=-(1-\phi)r+\lambda\dot Z
+\lambda g_H+\mu g_K
}.
\]

**Result: Correct.**

The logarithmic derivation assumes positive capability growth and positive input quantities.

### D. Balanced growth and stability

Let

\[
B=\lambda\dot Z+\lambda g_H+\mu g_K,
\qquad a=1-\phi.
\]

Then

\[
\dot r=r(B-ar).
\]

For constant positive B and \(a>0\), the positive equilibrium is

\[
\boxed{r^*=\frac{B}{a}}.
\]

Linearising around \(r^*\),

\[
\frac{d}{dr}\big[r(B-ar)\big]_{r=r^*}
=B-2ar^*=-B=-ar^*.
\]

Thus the local adjustment half-life is

\[
t_{1/2}=\frac{\ln2}{(1-\phi)r^*}.
\]

Using the simulation's calibration,

\[
r_0=\frac{12\ln2}{5}\approx1.6636,
\]

and

\[
(1-\phi)r_0
=0.234(1.6636)\approx0.3893.
\]

Therefore,

\[
\boxed{t_{1/2}\approx1.78\text{ years}}.
\]

**Result: Correct.** The revised model's reported adjustment speed and half-life follow from its calibration.

A positive balanced-growth equilibrium additionally requires B to be positive.

### E. Structural θ versus empirical β

Rearranging the differential equation,

\[
\boxed{
r=
\frac{\lambda}{1-\phi}\dot Z
+\frac{\lambda}{1-\phi}g_H
+\frac{\mu}{1-\phi}g_K
-\frac{1}{1-\phi}\frac{d\ln r}{dt}
}.
\]

Defining

\[
\theta=\frac{\lambda}{1-\phi}
\]

is correct.

For an annual window of length T, integration gives

\[
\begin{aligned}
\bar r={}&
\theta\frac{\Delta Z}{T}
+\theta\frac{\Delta\ln H}{T}\\
&+\frac{\mu}{1-\phi}\frac{\Delta\ln K}{T}\\
&-\frac{1}{1-\phi}\frac{\Delta\ln r}{T}.
\end{aligned}
\]

The final term generally does not disappear in annual observations.

The revised author correctly acknowledges that the empirical regression coefficient need not equal θ.

There remains an additional distinction: an OLS slope fitted to irregular model-release observations is not exactly the integrated annual growth rate \(\bar r\).

**Result: Structural derivation correct; empirical distinction materially improved.**

### F. Generation intervals

For a fixed capability multiplication factor g, the exact crossing condition is

\[
\int_t^{t+T}r(u)\,du=\ln g.
\]

If r is constant during the interval,

\[
\boxed{T=\frac{\ln g}{r}}.
\]

When growth varies, that expression is an approximation using the local growth rate.

The revised distinction between transitional acceleration and continually increasing balanced growth is correct. A constant positive rate of increase in Z can produce faster growth without indefinitely shrinking generation intervals.

**Result: Correct under the stated approximation.**

### G. Earlier power-law model

If

\[
L=cC^\eta
\]

and K is constant, then

\[
\dot C=\delta c^\lambda K^\mu
C^{\phi+\eta\lambda}.
\]

Hence,

\[
\boxed{\alpha=\phi+\eta\lambda}.
\]

For \(\alpha\neq1\),

\[
T(C,gC)
=\frac{C^{1-\alpha}(g^{1-\alpha}-1)}
{k(1-\alpha)}.
\]

The ratio of successive generation intervals is therefore

\[
\boxed{q=g^{1-\alpha}}.
\]

For \(\alpha>1\), the finite-time singularity occurs at

\[
t^*=\frac{C_0^{1-\alpha}}{k(\alpha-1)}.
\]

**Result: Correct.** The revised discussion of elasticity and the finite-time singularity resolves the earlier derivation objections.

### H. Residual measurement-noise variance

Let the observed transformed regressor be

\[
x^*=x+u,
\]

with measurement-error covariance

\[
\operatorname{Cov}(u)=\Omega.
\]

For a fixed residual-maker matrix

\[
M=I-W(W^\top W)^{-1}W^\top,
\]

assuming zero-mean measurement errors,

\[
E[u^\top Mu]
=\operatorname{tr}(M\Omega).
\]

Therefore, the expected residual measurement-noise variance is

\[
\boxed{
\frac{\operatorname{tr}(M\Omega)}{n-p_z}
}.
\]

For consecutive boundary differences,

\[
u_w=e_{w+1}-e_w,
\]

and independent boundary errors give

\[
\operatorname{Var}(u_w)
=\sigma_w^2+\sigma_{w+1}^2,
\]

\[
\operatorname{Cov}(u_w,u_{w+1})
=-\sigma_{w+1}^2.
\]

**Result: Correct under the stipulated error model.**

The problem is not the trace identity. The problem is interpreting the resulting estimated reliability as a sufficient adjustment for the bias of a multiple-regression coefficient.

### I. Q1 acceleration statistic

For

\[
\ln C=a+b\tau+c\tau^2,
\]

we have

\[
r=b+2c\tau,\qquad \dot r=2c.
\]

Consequently,

\[
\frac{\dot r}{r}
=\frac{2c}{b+2c\tau}.
\]

At the midpoint, \(\tau=0\),

\[
\boxed{A=\frac{2c}{b}}.
\]

The statistic is invariant under a positive affine rescaling of log capability:

\[
y'=m+ky,
\]

because both b and c are multiplied by k.

**Result: Algebraically correct.** Its interpretation as approximately constant annual generation-interval shortening requires qualification.

### J. Secondary capability conversion

If

\[
ECI=a+k\log_2 C,
\]

then

\[
\ln C=\frac{\ln2}{k}(ECI-a).
\]

Omitting the intercept is harmless for growth slopes and the acceleration statistic, provided k is constant.

For ordinary least-squares regressions in opposite directions, the product of the two slopes equals \(R^2\). Thus the ratio between the direct conversion slope and the inverse of the reverse regression slope is \(1/R^2\).

At \(R^2=0.8\),

\[
\frac{1}{R^2}=1.25.
\]

**Result: Correct.** The stated 25% regression-direction difference follows mathematically. It does not establish that either direction provides an unbiased calibration.

## Simulation checked

### 1. Execution and reproducibility

I had access to Python and NumPy and executed independent numerical checks of the following:

| Calculation | Independent result |
|---|---:|
| Adjustment half-life | 1.7806 years |
| Measurement-error counterexample: observed β | 0.3333 |
| Measurement-error counterexample: reliability | 0.8889 |
| Conditional threshold-error rates | Reproduced |
| Generation-interval reductions in §6.3 | Reproduced |

I could retrieve the repository's Python source through web access, but the execution environment could not clone the repository because GitHub hostname resolution failed.

**I did not execute the complete power simulation or the repository's test suite.** The author's reported 900 successful implementation comparisons have not been independently reproduced in this review.

### 2. Numerical consistency audit

The following comparisons are between the revised documents and the published `power_results.md`, rather than independently regenerated Monte Carlo results.

| Numerical claim | Assessment |
|---|---|
| Initial doubling time: 5 months | Matches |
| φ ≈ 0.77 | Matches 0.766 |
| Compute growth: 3–5 times yearly | Matches approximately |
| Release intervals: 2–6 months | Matches |
| Initial S: 10–40% | Matches |
| Annual logit increase: 0.3–0.9 | Matches |
| Four measurement-noise scenarios | Match |
| Population simulation: 20,000 developers | Matches |
| β ≈ 0.17 at λ = 0.3 | Matches 0.166 |
| θ ≈ 1.28 at λ = 0.3 | Matches |
| β ≈ 0.40 at λ = 0.6 | Matches 0.401 |
| Q1 threshold at λ ≈ 0.67 | Matches 0.665 |
| H1 threshold at λ ≈ 0.70 | Matches 0.703 |
| β ≈ 0.72 at λ = 0.9 | Matches 0.717 |
| True-S cap excludes approximately 6% | Matches |
| Smooth scenario β = 1.17 at λ = 0.3 | Matches |
| H1 support with precise measurements: maximum 1.4% | Matches |
| H1 support with very precise measurements and 20 developers: 7% | Matches 7.1% |
| Smooth adoption: 99.9% non-identification | Matches |
| Q1 contradiction under no acceleration, 10 developers | Matches 98.1% |
| Q1 support at A = 0.134, 10 developers | Matches 15.8% |
| Q1 support at A = 0.134, 20 developers | Matches approximately 30% |
| Threshold simulations: 5,000 replications | Matches |
| H1 false support: 0.2–2.8% | Matches |
| H1 false contradiction: 0.4–2.5% | Matches |
| Q1 false support: 2.1–3.2% | Matches |
| Q1 false contradiction: 1.8–2.1% | Matches |
| Industry-shock false support: 0.6% | Matches |
| Industry-shock β ≈ 0 after window fixed effects | Matches |

The majority of headline results are consistent with the published results file. <Cite refs={["turn503632view3","turn886279view3","turn823110view5","turn319145view0"]}/>

### 3. Numerical discrepancies and unsupported historical comparisons

The following require correction or additional evidence.

| Location | Claim | Problem |
|---|---|---|
| Author response, finding 1 | β = 0.35 at λ = 0.3 | The final main scenario gives 0.166. The response apparently refers to an earlier specification. |
| Model §5 and pre-registration §6.6 | Non-identification in every run with today's measurement | One published row has 99.9% non-identification and 0.1% inconclusive. |
| Model §5 and pre-registration §6.6 | 65–87% fail the reliability rule | Published non-identification totals also include gate and estimability failures. They cannot all be attributed to reliability from the results table. |
| Model §5 | β is approximately one-eighth to one-sixth of θ | At λ = 0.9, the ratio is approximately 0.187, above one-sixth. |
| Model §5 | Median estimate 0.53 versus true β = 0.72 when reliability just passes | Published medians include estimates from replications that subsequently fail reliability. |
| Model §5 and pre-registration §6.3 | Earlier H1 threshold at λ ≈ 0.41 | Not reproduced in the final results file. |
| Author response and pre-registration §6.2 | Earlier Q1 false-support rate approximately 20% | Earlier simulation output is not included in the final results file. |
| Author response | Earlier reliability implementation yielded false contradiction of 4.7–6.3% | Not reproduced in the final results file. |
| Model §5 and author response | Earlier industry-shock false-support rate 4.1% | Final 0.6% is verified against the table; earlier 4.1% is not. |
| Model §5 | Earlier industry-shock β = 0.33 | Not reproduced in the final results file. |
| Author response | Agreement in 900 replications | Test source supports the intended comparison, but this is not a result in `power_results.md` and was not independently executed. |

The historical numbers are not necessarily incorrect. However, the current results file cannot substantiate them. Archived outputs and commit-specific reproduction instructions would resolve this.

I also correct one value in my own earlier chart: the six-developer, very-precise scenario at β ≈ 0.72 has **5.1% support**, not 0%. The final published value is 5.1%.

The corrected comparison is:

<Chart content={{"chartType":"bar","xKey":"developers","series":[{"dataKey":"precise","label":"Precise","valueSuffix":"%"},{"dataKey":"veryPrecise","label":"Very precise","valueSuffix":"%"}],"yAxisMin":0,"data":[{"developers":"3","precise":0.7,"veryPrecise":1.4},{"developers":"6","precise":1.2,"veryPrecise":5.1},{"developers":"10","precise":1.4,"veryPrecise":5.8},{"developers":"20","precise":1.1,"veryPrecise":7.1}]}}/>

### 4. Independent check of the SESOI table

Using

\[
\Delta r=0.5\ln\frac{1-S_0}{1-S_1}
\]

and the constant-growth interval approximation,

\[
\text{interval reduction}
=1-\frac{r}{r+\Delta r},
\]

with \(r=1.66\), gives:

| Change in S | ΔZ | Δr | Interval reduction |
|---|---:|---:|---:|
| 10% → 20% | 0.1178 | 0.0589 | 3.43% |
| 30% → 40% | 0.1542 | 0.0771 | 4.44% |
| 50% → 60% | 0.2231 | 0.1116 | 6.30% |
| 60% → 70% | 0.2877 | 0.1438 | 7.97% |
| 70% → 80% | 0.4055 | 0.2027 | 10.88% |
| 80% → 90% | 0.6931 | 0.3466 | 17.27% |

The published table is correct to rounding accuracy, except that the last value is approximately 17.3% using the stated baseline rather than 17.2%.

The arithmetic does not, by itself, justify choosing 0.5 as the minimum scientifically meaningful association.

### 5. Data preparation and confirmatory implementation

I inspected the retrieved source of `03-data/scripts/prepare.py`, `04-analysis/confirmatory.py`, `03-data/SCHEMA.md` and the simulation-equivalence test.

The following assesses the implementations statically. It is not a successful test-suite execution report.

| Requirement | Assessment |
|---|---|
| Frontier history includes pre-lock models | Implemented |
| Pre-lock models excluded as confirmatory observations | Implemented |
| Announcement and evaluation cutoff | Implemented for supplied dates |
| First-publication cutoff | Implemented |
| First versus latest measurement vintage | Implemented |
| Developer and segment identifiers | Implemented |
| Source independence hierarchy | Implemented |
| Four consecutive measurements requirement | Implemented |
| Reported S uncertainty requirement | Implemented |
| Shared-boundary covariance across segments | Implemented |
| H1 fixed-effects regression | Implemented |
| H1 reliability calculation | Implemented, subject to statistical objections |
| H1 decision order | Implemented |
| Independent Q1 calculation | Implemented |
| Q1 segment weighting and independence | Problematic |
| Lagged ΔZ sensitivity | Implemented |
| Leave-one-developer-out sensitivity | Implemented |
| Level-form sensitivity | Implemented |
| Secondary-series sensitivity | Implemented |
| Revised-vintage sensitivity | Implemented |
| Data-integrity manifest | Implemented, but incomplete as an analysis lock |

### 6. Additional concrete preparation and reporting discrepancies

These should be included in the author's next revision.

**22. Calendar-quarter validation is approximate — Major.**

`prepare_measurements()` accepts a period of 80–100 days as a calendar quarter. An arbitrary 90-day period does not necessarily constitute a calendar quarter.

It also uses the first accepted measurement when multiple periods map to the same yearly boundary, rather than a fully justified proximity or adjudication rule.

The pre-registration should specify the intended treatment and the code should implement it.

**23. The developer population is not completely predetermined — Major.**

Pre-registration §5.2 includes organisations entering the top ten after the lock.

This makes some population membership depend on observed capability outcomes during the study. It also makes the population of inference different from a fixed cohort of developers known at the lock.

The rule is prospective, but prospective specification does not eliminate outcome-dependent selection. The simulation should reproduce this rule or the claims should be restricted to the selected population.

**24. Same-day frontier selection can depend on model identifiers — Minor.**

`prepare_capability()` sorts observations by unit, release date and model ID before applying the running record rule.

Consequently, when multiple models are released on the same day, the order in which they are processed can determine whether a lower-capability model is counted as a frontier model.

Model identifiers are not a scientifically meaningful chronology.

Register an order-independent treatment of simultaneous releases.

**25. Generation counting uses a different fallback baseline — Minor.**

The pre-registration counts doublings from the developer's frontier value at lock.

`generations()` uses the first post-lock frontier model as the baseline if a pre-lock baseline is absent.

That is a reasonable possible descriptive convention, but it is a different definition and should be registered explicitly.

**26. The threshold error terminology is imprecise — Minor.**

The design defines H1 as \(\beta\geq0.5\), but describes both support and contradiction at exactly 0.5 as false results.

At equality, support is not literally a false statement of the registered non-strict hypothesis. Rather, it is an erroneous rejection of the boundary null for the stricter inferential claim \(\beta>0.5\).

The two one-sided tests are defensible, but their null hypotheses and interpretation should be stated consistently.

### 7. SCHEMA.md §5 interpretations

| Interpretation | Judgement |
|---|---|
| Frontier history across the cutoff | Reasonable and consistent with the record-frontier target. Introduces dependence on retrospective measurement vintages. |
| Developer-segment units | Appropriate for preventing direct comparison across incompatible scales; inappropriate to treat all units as independent developers. |
| Gates count distinct developers | Correct. |
| Newest linked version per model | Deterministic, but retrospective scale changes can affect selection and observed growth. |
| Range and rounding uncertainties added in quadrature | Correct under independent uniform-error assumptions; not a universal uncertainty model. |
| ECI regression direction | Algebraically consistent with the registered conversion. Calibration uncertainty remains important. |
| First and final ECI snapshots | Sensible sensitivity comparison; first-snapshot values may not share a stable statistical scale. |
| Covariance across segments | Correctly implemented through shared developer-boundary identifiers. |
| Lagged ΔZ | Consistent with the registered boundary interpretation. Leaves very few eligible windows. |
| Separate developer regressions need five windows | Correct given the two residual degrees-of-freedom requirement. They cannot be estimated within the four-window primary design. |

### 8. Review coverage limitation

The GitHub PR page available to me listed ten changed files at the earlier revision, while the raw branch URLs returned newer v0.4 documents, including additional analysis and data-preparation files.

I therefore could not establish a complete, immutable inventory of every file changed by the latest revision. Nor could I independently execute the entire repository or verify every historical simulation output.

**This review is a substantive but incomplete source-level audit.** It must not be recorded as confirmation that every changed file and every test has been independently checked.

For the next review, provide a commit-specific repository archive containing the full changed-file set, simulation outputs, tests and dependency specification.

## Points of agreement

The following improvements should be preserved.

- The structural balanced-growth parameter and the empirical finite-period association are now explicitly different quantities.
- The model correctly distinguishes faster capability growth from sustained acceleration.
- The definition of S is substantially more meaningful than the earlier definition by exclusion.
- The stricter supported criterion correctly requires evidence that an association exceeds the meaningful-effect threshold.
- Q1 no longer depends unnecessarily on the availability of S and K.
- The shared-boundary covariance calculation is a genuine mathematical improvement.
- The author reports the extremely low power of H1 instead of concealing it or lowering the SESOI to manufacture favourable simulation results.
- The revised documents acknowledge that even joint support would not establish intelligence succession or its proposed causal mechanism.
- The prospective cutoff, data freeze and sensitivity analyses are useful safeguards against flexible empirical analysis.
- Cross-vendor criticism, including criticism of both Anthropic and OpenAI, remains appropriate.

I also agree with retaining an explicitly justified effect threshold rather than automatically reducing it because the study is underpowered. Low power is a reason to reconsider the information available to the design, not necessarily a reason to redefine scientific significance.

### Conditions before locking

| Requirement | Current judgement |
|---|---|
| Structural mathematical derivations | Acceptable |
| Distinction between β and θ | Acceptable |
| Positive definition of S | Improved; operational refinement needed |
| Reliability-based contradiction rule | **Not acceptable** |
| Definition of population estimands | **Requires revision** |
| Q1 segment weighting and inference | **Requires revision** |
| Simulation-based error validation | **Insufficient** |
| Confirmatory feasibility | **Insufficient for a reliably decisive H1 study** |
| Preparation and analysis consistency | Partially verified |
| Independent simulation reproduction | Not completed |
| Independent test-suite execution | Not completed |
| Immutable revision and provenance verification | Not completed |
| Secondary calibration and developer list | Pending |

**Final recommendation: do not create `prereg-v1` yet.**

Version 0.4 is more rigorous and more transparent than v0.3. Its most valuable result so far may be demonstrating how difficult the proposed hypothesis is to test using public data. That is a legitimate methodological finding, even though it provides no empirical evidence for or against intelligence succession itself.

The next revision should concentrate on statistical validity and measurement feasibility, rather than adding mathematical complexity. A transparent protocol that acknowledges its inability to decide a hypothesis is preferable to a nominally confirmatory design whose decisive outcomes cannot be adequately trusted.

**Verdict: Request major changes.**