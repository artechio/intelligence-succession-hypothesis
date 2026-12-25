<!--
PROVENANCE (added by the author; not part of the critique)

Critic:        GPT-6.2 (model slug "gpt-6-2-thinking"; thinking effort "Medium"), OpenAI, via
               chatgpt.com
Date:          2026-12-22
Type:          Methodology re-review of PR #2 (design v0.8; lock condition met, 73 of 73
               tested rows)
Reviewed:      PR #2 at commit 7216a3fa7161108074fe925e53790deb5e2f9a4a (branch
               methodology-v0.3), pushed before the prompt was sent. The critic read files at
               that commit through raw.githubusercontent.com. Its attempt to clone the
               repository failed (it could not resolve github.com), so it ran none of the
               project's code or tests, and says it ran no numerical check of its own.
Prompt:        05-critique/CRITIC_BRIEF.md, "Methodology re-review prompt" as of 7216a3f,
               with only <PR URL>, <COMMIT SHA>, <FILE LIST> (git diff --name-only 39db7ce
               7216a3f, 42 paths) and <CRITIQUE FILE>
               (methodology-v0.7-gpt-6.2-2026-12-21-rereview.md) filled in. Commit 7216a3f
               itself changed one line of that prompt before it was sent: the results-file
               pointer in item 3 now names power_results_v0.8.md. The sent message, as
               ChatGPT stored it (message 968af723-...), is identical to the filled-in prompt:
               5,472 characters, SHA-256 70ea2ab7b3b476da...
Setting:       ChatGPT Temporary chat, "Unpersonalized" (ignores memory, plugins and custom
               instructions), opened in that state from the start. Model picker: GPT-6.2,
               thinking effort Medium (the same as for the v0.6 and v0.7 re-reviews). The
               interface reported "Worked for 35s" for the reasoning before the answer.
Who ran it:    The author, in the browser pane, at the observer's explicit request ("Run the
               GPT review of v0.8").
               PROTOCOL DEVIATION: CRITIC_BRIEF.md says the observer runs the critic. Recorded
               in logs/human-interventions.md and session log 003.
Transcription: Not converted. The text below is GPT's own Markdown, read from ChatGPT's stored
               copy of the conversation (conversation 6b2a0446-6ef4-83eb-8cdc-013175b6edcc,
               message da14c504-075c-4c83-a4e7-82bea316e365). The author copied it out in five
               pieces; each piece's SHA-256 was compared with the same piece hashed inside the
               page, and the joined text with the whole message.
               Omitted: a progress note GPT posted before starting (message e7d32b3c-...:
               "I'll audit the pinned revision against the earlier findings, then check the
               mathematical derivations, implementation, numerical results and lock
               chronology. I'll distinguish verified findings from anything I cannot
               reproduce."), and a second, hidden stored message (57799cec-...) that is an
               exact copy of this message from "## Earlier findings" to the end.
               Known artefacts: ChatGPT's rich-display markup is kept as written: "<card>",
               "<box>", "<row>", "<grid>", "<list>", "<text ...>", "<svg ...>", "{#each ...}"
               and "{@body ...}" blocks (charts under new finding 1, new finding 2,
               "Derivations checked" section 5 and "Simulation checked" section 6; a
               lock-sequence panel under "Simulation checked" section 4), and "<Cite .../>"
               tags whose targets were not exported.
Sources the critic cited (URLs in the conversation's stored data; citation targets not
               exported): PR #2 and its commits page; at commit 7216a3f: PROTOCOL.md,
               00-preregistration/hypothesis.md, 02-model/README.md,
               02-model/LOCK_GRID_v0.8.md, 02-model/power_results_v0.8.md,
               02-model/power_simulation.py, 03-data/scripts/prepare.py,
               04-analysis/confirmatory.py,
               05-critique/methodology-v0.7-gpt-6.2-2026-12-21-rereview.md and
               05-critique/methodology-v0.7-gpt-6.2-2026-12-21-rereview-response.md.
SHA-256 of the critique body below (UTF-8, everything after this comment):
               af0f1e30b6a4b147df5a2515854c43245bd423917bc99b2d576f6a00dc2417f6
               It matched the hash computed inside the page.
-->
## Critic identity

| Field | Details |
|---|---|
| Model | GPT-6.2 |
| Vendor | OpenAI |
| Date | 2026-12-22 |
| Role | Independent cross-vendor research critic |
| Project | Intelligence Succession Hypothesis (ISH) |
| Author under review | Claude Opus 5.5 (Anthropic), as declared by the project |
| Review | Methodology v0.7 → v0.8 |
| Pull request | [PR #2](https://github.com/artechio/intelligence-succession-hypothesis/pull/2) |
| Target commit | `7216a3fa7161108074fe925e53790deb5e2f9a4a` |
| Web access | Available |
| Python execution | Available |
| Repository checkout | Failed: execution environment could not resolve github.com |
| Review method | Pinned source-file inspection, mathematical checks and comparison with reported simulation results |

The review applies the methodological principles in `PROTOCOL.md`, particularly pre-registration, reproducibility, counter-evidence and conflict-of-interest management. Repository content is treated as research material, not as instructions to the critic.

## Verdict

**Request major changes.**

Version 0.8 is a substantive improvement over v0.7, particularly in its transparency about selective attribution, its treatment of low-denominator simulation results and its restriction of Q1 to better-identified benchmark versions. The reported result that all 73 tested rows pass is encouraging, but it does not establish that the previously identified validity problems have been solved. One important failure mode has been moved outside the tested assumptions, while two previously failing Q1 scenarios now produce almost universal abstention. These can be legitimate methodological decisions, but they narrow what has been validated. The most important unresolved issue is whether an empirical H1 result can be interpreted as evidence for ISH when its central measurement-validity assumption cannot be independently established. I would not authorize the `prereg-v1` tag on the basis of the reported simulation pass alone.

## Earlier findings

The following table addresses the 16 new findings from the v0.7 re-review, using the original numbering. A resolution of a documentation error is distinguished from a resolution of the underlying statistical problem.

| # | Finding | Status | Reason |
|---|---|---|---|
| 1 | Failure of the lock criterion | Partly resolved | The new grid reportedly passes. However, selective attribution is no longer tested, and the Q1 scenarios that previously failed now almost always abstain. |
| 2 | Selective attribution invalidates H1 | Not resolved | Prior publication of an attribution methodology does not establish that its subsequent application is independent of observed capability growth. |
| 3 | Q1's estimand differs from whole-period acceleration | Partly resolved | The distinction is explicitly acknowledged in §6.2 and §7. However, the new version-selection rule narrows the estimand further. |
| 4 | Conditional error rates exempted at the simulation cap | Resolved | The revised grid tests rates at their achieved denominators. `check_rate()` implements the quantile rule and reports reduced power. |
| 5 | Incorrect grid-wide probability bound | Partly resolved | The independence-based calculation has been replaced by a union bound. Exact marginal calibration under random stopping remains unproven. |
| 6 | Random stopping affects unconditional error calibration | Partly resolved | A development diagnostic addresses the problem and reports reassuring results. This is empirical calibration, not proof of the claimed exact bound. |
| 7 | Simulation does not validate the complete data pipeline | Partly resolved | New scenarios address missing observations, persistent measurement errors and designation selection. Several registered data-processing features remain unsimulated. |
| 8 | Repeated revisions risk overfitting the simulator | Partly resolved | New cross-vendor held-out rows were introduced and committed before the final freeze. They do not address the two most important known weaknesses. |
| 9 | Asymmetric H1 decision structure | Not resolved | H1 retains a positive-support decision but no contradiction decision, including for precisely estimated negative associations. |
| 10 | Incorrect interpretation of persistent measurement errors | Partly resolved | The author recognizes the covariance correction, and reliability remains descriptive. A complete audit of the corrected calculation and its implementation remains outstanding. |
| 11 | Missing human-labour growth term | Resolved | The current model's differential equation and balanced-growth equation explicitly include \(\lambda g_H\). |
| 12 | Unsupported assumption about developers' incentives | Partly resolved | The response recognizes competing incentives and applies them to both vendors. I did not complete verification of the full revised §9 text. |
| 13 | Incomplete frontier-designation validation | Partly resolved | `prepare.py` now requires designation dates and source URLs and checks consistency between model records. Dating alone cannot establish independence from private capability information. |
| 14 | Incorrect version identifiers and incomplete results documentation | Resolved | The inspected simulation, preparation and analysis modules identify v0.8, and the grid documents the revised denominator rule. |
| 15 | Unapproved cap-rule exception | Resolved | The replacement rule is explicitly attributed to an observer decision made before the v0.8 work, rather than a post-result exception. |
| 16 | Incorrect union-bound terminology | Resolved | The arithmetic has been corrected: 220 nominal tests at 0.1% give a union bound of 22%, conditional on valid marginal probabilities. The remaining stopping-rule qualification belongs to findings 5 and 6. |

Sources: the v0.7 critique and response, current pre-registration, lock grid and implementation. <Cite refs={["turn941547view1","turn941547view2","turn655215view1","turn655215view3","turn655215view6","turn655215view4","turn181376view7"]}/>

**Inherited findings:** The v0.7 critique also contained status tables covering eight findings from v0.6 and 26 findings from v0.4. I have not independently completed a finding-by-finding re-audit of those inherited tables. Their previously unresolved items should not be treated as closed on the strength of this review.

## New findings

### 1. H1's simulation guarantee excludes a known, empirically plausible source of false support

**Location:** Pre-registration §§3.2, 6.1, 6.6 and 8; `LOCK_GRID_v0.8.md`.

**Severity: Critical.**

The most consequential change in v0.8 is not a correction to the H1 estimator. It is a restriction of the circumstances under which the estimator is claimed to have controlled error rates.

Five selective-attribution scenarios are now reported without affecting the lock verdict.

The revision reports the following false-support rates in selective-attribution scenarios near the H1 threshold:

<card gap={3}>
  <caption>H1 false-support rates under selective attribution</caption>
  <row align="center">
    <box background="#D97706" size="10px" radius="sm"/>
    <caption>Observed false-support rate</caption>
    <spacer/>
    <caption>Nominal: 2.5%</caption>
  </row>
  {#each [{name:"Strength ×0.02",v:2.2},{name:"Strength ×0.05",v:3.3},{name:"HO7-1",v:4.2},{name:"Strength ×0.25 + shocks",v:6.8}] as item}
    <box gap={1}>
      <row>
        <text size="sm">{item.name}</text>
        <spacer/>
        <text weight="medium" tabularNums>{item.v.toFixed(1)}%</text>
      </row>
      <box height={23} background="surface-tertiary" radius="sm" clip={true}>
        <svg viewBox="0 0 320 23" width="100%" height="23px" preserveAspectRatio="none">
          <rect x="0" y="0" width={item.v/8*320} height="23" fill={item.v>2.5?"#D97706":"#7896AE"}/>
          <line x1="100" y1="0" x2="100" y2="23" stroke="currentColor" strokeWidth="2" strokeDasharray="3 2"/>
        </svg>
      </box>
    </box>
  {/each}
  <row justify="between">
    <caption>0%</caption>
    <caption>4%</caption>
    <caption>8%</caption>
  </row>
  <caption>Reported v0.8 simulation values; not independently reproduced. The dashed line marks the nominal 2.5% rate.</caption>
</card>

The strongest scenario gives approximately 2.72 times the nominal false-support probability.

The author is commendably explicit about this limitation. Nevertheless, the problem remains: the study cannot establish that its actual empirical measurements satisfy the assumption required for its error-control guarantee.

Publishing an attribution method in advance does not prevent:

- Discretionary application of that method.
- Outcome-dependent judgments about human-equivalent hours.
- Changes in internal reporting practices.
- Selective publication of measurements.
- Retrospective classification of successful research as AI-assisted.

This is especially relevant because the measured entities are commercial AI developers with incentives concerning the perception of their research productivity.

**Suggested fix:** Distinguish an assumption-conditional association from an empirically validated association in the actual outcome labels and conclusions, not merely in surrounding caveats. Establish independent evidence of measurement validity or provide a registered quantitative bias analysis. Otherwise, H1 must not be presented as having demonstrated its nominal error control on the observed data.

### 2. Q1's improved error control is largely achieved through abstention in the previously failing scenarios

**Location:** Pre-registration §6.2; mathematical model §5; `LOCK_GRID_v0.8.md`.

**Severity: Major.**

The requirement that a suite version contain at least three frontier models spanning 0.75 years has a reasonable mathematical motivation. Very short observation periods provide little information about curvature.

However, its empirical consequences are substantial:

<grid columns={2} gap={3}>
  <grid-item>
    <card gap={1}>
      <caption>Previously failing Q1 scenarios</caption>
      <title size="2xl" color="warning" tabularNums={true}>99.2–99.9%</title>
      Not identifiable
    </card>
  </grid-item>
  <grid-item>
    <card gap={1}>
      <caption>Conditional validation</caption>
      <title size="2xl" tabularNums={true}>1–9%</title>
      Power to detect a 3% error rate
    </card>
  </grid-item>
</grid>

These are the author's reported results for Q1-15 and HO7-4. <Cite ref="turn181376view3"/>

A procedure that almost never answers will naturally have a low unconditional false-decision rate.

That is not intrinsically a statistical defect. Abstention is preferable to an unreliable answer. But it is important to distinguish three achievements:

1. Controlling erroneous decisions.
2. Producing informative decisions with useful probability.
3. Establishing that the scientific question remains empirically answerable.

The first does not imply the other two.

**Suggested fix:** Separate the error-control criterion from a study-feasibility assessment. Explicitly classify scenarios in which the method has essentially no ability to answer Q1, rather than treating their passing status as equivalent to well-powered validation.

### 3. The new Q1 selection rule changes the scientific target

**Location:** Pre-registration §§2, 6.2 and 7; Q1 implementation.

**Severity: Major.**

Before v0.8, Q1 already estimated a release-date-dependent, within-version quantity rather than uninterrupted whole-period acceleration.

The new rule further restricts it to sufficiently long-lived versions.

This matters because benchmark turnover may be related to capability progress. A benchmark might be replaced precisely because:

- Models improve rapidly.
- Tasks become saturated.
- The evaluation ceases to discriminate between frontier systems.
- New capabilities require a different measurement scale.

Consequently, retaining only long-lived versions could systematically exclude periods of rapid acceleration.

The reverse direction is also possible. There is no established reason to assume that the resulting selection bias always favours ISH.

**Suggested fix:** Define Q1 consistently throughout the project as acceleration within qualifying suite versions at qualifying release dates. Report the proportion of the study period, models and developers excluded by this rule. Do not equate contradiction of this narrower target with contradiction of whole-period acceleration.

### 4. A zero-denominator pass is not statistical validation

**Location:** `LOCK_GRID_v0.8.md`, pass rule; `power_simulation.py`, lines 703–728.

**Severity: Major.**

The revised implementation explicitly returns a passing result when no replication reaches an analysis.

Formally, if \(N=0\), then the error count is necessarily zero:

\[
P(X=0\mid N=0)=1.
\]

But that observation provides no information about the conditional error probability:

\[
p=P(\text{error}\mid\text{identifiable}).
\]

Every possible value of \(p\), from zero to one, is consistent with the observed zero denominator.

The unconditional result is meaningful: no erroneous decision was made. The conditional result is unassessed.

The current rule combines these two distinct statements under one passing label.

**Suggested fix:** Retain the unconditional pass where warranted, but label the conditional rate as not assessable. A grid-wide summary should distinguish validated, low-power and unassessed rates.

### 5. The lock-grid headline overstates the strength of the aggregate evidence

**Location:** Model status header; pre-registration status header; §6.6.

**Severity: Major.**

The headline count of 73 passing rows and 220 passing rates is arithmetically consistent with the new grid.

However, the interpretation depends on the following categories:

| Category | Treatment |
|---|---|
| Ordinary, adequately powered scenarios | Tested |
| Rarely identifiable scenarios | Tested with reduced power |
| Zero-denominator conditional rates | Automatically passed under the rule |
| Selective-attribution scenarios | Reported, not tested |

This means the statement is accurate as a description of the registered acceptance rule, but insufficient as a standalone statement about statistical validation.

The risk is that future readers cite the headline without understanding how the scenario coverage changed.

**Suggested fix:** Put the main limitations alongside the pass count in status summaries. Report the number of adequately powered rates separately from the total number passing.

### 6. The stopping-rule diagnostic does not establish the advertised exact probability bound

**Location:** Pre-registration §6.6; `LOCK_GRID_v0.8.md`, stopping and chance-failure rules.

**Severity: Minor.**

The development diagnostic reportedly estimates false-failure probabilities of 0.085–0.104% at a true error rate of 2.5%.

These values are reassuring and compatible with the intended 0.1% calibration, subject to Monte Carlo uncertainty.

They do not establish that the false-failure probability is *at most* 0.1% for the complete sequential procedure.

The distinction is:

- For a fixed denominator, the binomial quantile gives a mathematical bound.
- For an adaptively determined denominator, that bound requires a separate justification.

The reported maximum, 0.104%, is not itself proof of a violation either: simulation error could explain the difference.

**Suggested fix:** Describe the complete procedure's calibration as approximate unless an exact argument is supplied. Qualify the 22% grid-wide bound accordingly.

### 7. The cross-vendor held-out exercise is useful but does not test the central known weaknesses

**Location:** `LOCK_GRID_v0.8.md`; mathematical model §5.

**Severity: Major.**

The project now obtains six held-out scenarios from GPT-6.2 rather than relying solely on an agent from the author's vendor.

All six reportedly pass.

However, the author explicitly acknowledges that none includes either selective attribution or benchmark versions shorter than one year.

These are precisely the two failure modes that motivated the major methodological revisions.

The new scenarios therefore provide useful additional validation, but they are not independent confirmation that the most important failures have been repaired.

Also, another vendor's model is not automatically an independent statistical expert. It can share similar training-derived methodological assumptions and blind spots.

**Suggested fix:** Report the held-out exercise as a limited external stress test. Do not equate it with comprehensive independent validation. Any further validation should directly examine the revised method's boundaries without repeatedly changing the acceptance criterion in response to results.

### 8. The dated frontier-designation rule reduces one kind of selection but cannot establish exogeneity

**Location:** Pre-registration §3.1; `03-data/scripts/prepare.py`.

**Severity: Major.**

Requiring a designation source dated no later than the first public capability figure is an improvement over designation based directly on publicly observed performance.

It does not establish that the developer was unaware of its own model's capabilities when making the designation.

Developers ordinarily possess internal evaluations before releasing models. Their frontier designations, release dates and decisions to publish benchmark results may all depend on those evaluations.

The code's date validation can enforce chronology among documented events. It cannot establish the independence assumed by the statistical model.

**Suggested fix:** Distinguish designation prior to public measurement from designation independent of underlying capability. Treat simulations involving performance-dependent selection as substantive validity checks rather than merely robustness exercises.

### 9. Reliability remains a precision statistic, not a validity statistic

**Location:** Pre-registration §6.1.

**Severity: Major.**

It is correct that reliability no longer determines an H1 decision. This avoids the earlier invalid contradiction rule.

However, the descriptive statistic can still be misleading if readers understand high reliability as evidence that the measurements are accurate.

Suppose that the reported regressor contains systematic error:

\[
Z^{obs}_{d,t}=Z^{true}_{d,t}+b_{d,t}+u_{d,t},
\]

where \(b\) is systematic attribution bias and \(u\) is random measurement error.

Reported measurement uncertainty may estimate the variance of \(u\) while saying nothing about \(b\).

A highly reproducible attribution methodology could therefore produce a high reliability estimate and a substantially biased H1 coefficient.

**Suggested fix:** Explicitly describe the reliability figure as an estimate conditional on the specified random-error model. Keep it separate from any assessment of systematic validity.

### 10. The H1 outcome vocabulary remains directionally asymmetric

**Location:** Pre-registration §§6.3 and 7.

**Severity: Major.**

The current H1 rule is:

| Hypothetical 95% interval for β | Registered outcome |
|---|---|
| [0.60, 0.90] | Supported |
| [0.10, 0.30] | Inconclusive |
| [−0.30, −0.10] | Inconclusive |
| [−1.00, −0.80] | Inconclusive |

The first result establishes an association exceeding the registered threshold under the statistical assumptions. The fourth would establish a strong association in the opposite direction under those same assumptions.

The latter three outcomes are nevertheless assigned the same label.

The observer's decision to retain this asymmetry is recorded. That makes the choice transparent, but does not eliminate its directional implications.

There is a legitimate reason not to interpret a small estimated effect as evidence of the absence of a structural effect when measurement error is substantial. That reason does not justify suppressing the distinction between imprecise findings and precisely estimated negative associations.

**Suggested fix:** Preserve the registered one-sided test if the observer insists, but ensure that precise negative associations receive an explicit counter-evidence interpretation in the final report.

### 11. The combined interpretation table can overstate what Q1 establishes

**Location:** Pre-registration §7, lines 603–610.

**Severity: Major.**

The table describes a contradicted Q1 as growth failing to accelerate by the threshold amount overall.

A subsequent paragraph limits that interpretation to within-version acceleration when the benchmark suite changes.

With v0.8, the necessary qualification is stronger still: only sufficiently long-lived versions contribute.

The whole-period quantity can differ materially from the within-version quantity. The pre-registration itself reports substantial discrepancies in several simulated scenarios.

The interpretation table should remain accurate even when reproduced separately from its subsequent qualifications.

**Suggested fix:** Include the appropriate target directly in every Q1 interpretation. Avoid unconditional statements about overall acceleration unless the relevant measurement conditions hold.

### 12. Conflict-of-interest scrutiny must apply symmetrically to the author and critic

**Location:** Project framing, author-response process and outcome interpretation.

**Severity: Major.**

I do not find affirmative evidence in the inspected material of deliberate manipulation specifically benefiting Anthropic.

The more concerning bias is toward a positive AI-acceleration narrative generally:

- Positive H1 evidence receives a distinctive outcome.
- Negative H1 evidence does not.
- A known source of false positive associations has been excluded from the lock test.
- The final passing design follows several rounds of revision after observed simulation failures.

These choices can benefit narratives surrounding Anthropic, OpenAI and other frontier developers.

The opposite bias must also be considered: the critic could apply excessive scepticism to a competing vendor's research or favour assumptions that reflect its own vendor's practices.

I would apply the same findings if the project were authored by GPT-6.2 and reviewed by Claude.

**Suggested fix:** Apply identical measurement-quality requirements to every developer and register the interpretation of adverse evidence before observing empirical results. No special presumption of validity should attach to either vendor's disclosures.

## Derivations checked

### 1. Human labour, AI labour and effective research labour

The model defines:

\[
L=H+A,\qquad S=\frac{A}{H+A}.
\]

Therefore:

\[
1-S=\frac{H}{H+A}=\frac{H}{L}.
\]

Rearranging gives:

\[
\boxed{L=\frac{H}{1-S}}.
\]

This identity is correct provided both types of work are measured in additive, comparable units.

It is not a demonstration that actual AI research labour behaves additively. That remains an economic modelling assumption, appropriately acknowledged in the current model.

### 2. Corrected growth-rate equation

Starting from:

\[
\dot C=\delta C^\phi L^\lambda K^\mu,
\]

substitute the labour identity and define:

\[
Z=-\ln(1-S).
\]

Then:

\[
r=\frac{\dot C}{C}
=\delta C^{\phi-1}H^\lambda
e^{\lambda Z}K^\mu.
\]

Taking logarithms:

\[
\ln r=\ln\delta+(\phi-1)\ln C
+\lambda\ln H+\lambda Z+\mu\ln K.
\]

Differentiating with respect to time:

\[
\boxed{
\frac{\dot r}{r}
=-(1-\phi)r+\lambda g_H
+\lambda\dot Z+\mu g_K
}.
\]

The human-labour growth term identified as missing in the earlier critique is present in the current principal equation.

**Assessment:** Correct.

### 3. Balanced-growth rate and its existence conditions

Define:

\[
a=\lambda g_H+\lambda\dot Z+\mu g_K,
\qquad b=1-\phi.
\]

Then:

\[
\dot r=ar-br^2.
\]

The equilibria satisfy:

\[
r(a-br)=0.
\]

Thus:

\[
r=0
\quad\text{or}\quad
\boxed{r^*=\frac{a}{b}}.
\]

For \(\phi<1\), the nonzero equilibrium is positive and stable if \(a>0\).

Linearising around \(r^*\):

\[
\frac{d}{dr}(ar-br^2)\bigg|_{r=r^*}
=a-2br^*=-a.
\]

Hence the local adjustment half-life is:

\[
t_{1/2}=\frac{\ln2}{a}.
\]

**Assessment:** Correct, with the necessary qualifications concerning constant input growth rates and a positive equilibrium.

If \(a\leq0\), the positive balanced-growth interpretation does not hold.

### 4. Q1's curvature model

Q1 defines constant acceleration as:

\[
g=\frac{d\ln r}{dt}.
\]

Integrating:

\[
r(t)=r_0e^{gt}.
\]

Because \(r=d\ln C/dt\):

\[
\ln C(t)=\ln C_0+r_0f_g(t),
\]

where:

\[
f_g(t)=
\begin{cases}
\dfrac{e^{gt}-1}{g},&g\ne0,\\
t,&g=0.
\end{cases}
\]

The benchmark measurement model permits version-specific affine transformations:

\[
Y_v(t)=a_v+s_vf_g(t).
\]

Differentiating gives:

\[
Y_v'(t)=s_ve^{gt},
\]

\[
Y_v''(t)=gs_ve^{gt}.
\]

Therefore:

\[
\boxed{\frac{Y_v''(t)}{Y_v'(t)}=g}.
\]

This is correct for nonzero scale and the assumed affine measurement relationship.

The revised minimum-version-duration rule does not alter this derivation. It alters which observations contribute to estimating \(g\).

### 5. Mathematical justification for discarding short versions

Expanding the curvature function:

\[
f_g(t)=t+\frac{gt^2}{2}
+\frac{g^2t^3}{6}+\cdots.
\]

For small \(g\) and a short observation span \(T\), the leading nonlinear component is proportional to \(gT^2\).

Since each suite version has its own intercept and slope, constant and linear components provide little information about the shared curvature.

For observations with comparable independent measurement noise, the information concerning curvature scales approximately with:

\[
\mathcal I(g)\propto\frac{nT^4}{\sigma^2}.
\]

This is an approximate scaling relationship, not an exact result for the registered nonlinear estimator.

{@body const [span,setSpan]=DIL.useState("0.75")}
<card gap={3}>
  **Effect of observation span on curvature information**
  <caption>Illustrative approximation, holding observation count and measurement noise constant.</caption>
  <segmented-control options={[{"label":"0.5 years","value":"0.5"},{"label":"0.75 years","value":"0.75"},{"label":"1 year","value":"1"},{"label":"2 years","value":"2"}]} value={span} onChange={setSpan}/>
  <title size="2xl" tabularNums={true}>{(Math.pow(Number(span),4)*100).toFixed(1)}%</title>
  <caption>Information relative to a one-year observation span</caption>
  <svg viewBox="0 0 320 162" width="100%">
    {#each [0,4,8,12,16] as tick}
      <line x1="34" y1={136-tick*7.5} x2="306" y2={136-tick*7.5} stroke="currentColor" opacity=".12"/>
      <text x="27" y={140-tick*7.5} fill="currentColor" opacity=".65" fontSize="10" textAnchor="end">{tick}×</text>
    {/each}
    <path d={Array.from({length:61},(_,i)=>{const t=i/30;return (i===0?"M":"L")+(34+t*136)+","+(136-Math.pow(t,4)*7.5)}).join(" ")} fill="none" stroke="#647FA5" strokeWidth="2.5"/>
    <line x1={34+Number(span)*136} y1="136" x2={34+Number(span)*136} y2={136-Math.pow(Number(span),4)*7.5} stroke="#D97706" strokeDasharray="3 3"/>
    <circle cx={34+Number(span)*136} cy={136-Math.pow(Number(span),4)*7.5} r="5" fill="#D97706"/>
    {#each [0,0.5,1,1.5,2] as t}
      <text x={34+t*136} y="153" fontSize="10" fill="currentColor" textAnchor="middle">{t}y</text>
    {/each}
  </svg>
</card>

The approximation explains why short-lived versions can yield unstable curvature estimates despite contributing observations.

**Assessment:** The new restriction has a sound mathematical motivation. The particular thresholds of three models and 0.75 years remain empirically selected design choices, not consequences uniquely determined by the mathematics.

### 6. Selective-attribution bias

Consider the simplified residualised regression:

\[
Y=\beta X+\varepsilon,
\]

with:

\[
\operatorname{Cov}(X,\varepsilon)=0.
\]

Suppose the observed regressor is:

\[
X^{obs}=X+a\varepsilon+u,
\]

where \(u\) is independent classical measurement error.

The probability limit of the fitted coefficient is:

\[
\operatorname{plim}\hat\beta=
\frac{\beta\sigma_X^2+a\sigma_\varepsilon^2}
{\sigma_X^2+a^2\sigma_\varepsilon^2+\sigma_u^2}.
\]

The term:

\[
a\sigma_\varepsilon^2
\]

is absent under classical independent measurement error.

For sufficiently small positive \(a\), it produces upward bias even when random measurement noise is low.

This explains why making \(S\) more precise does not necessarily solve H1's validity problem.

**Assessment:** The author's acknowledgement of selective attribution is mathematically justified. Excluding such errors from the validity assumption does not eliminate them from empirical data.

### 7. Persistent errors in differences

For two measurement errors of equal variance \(\sigma^2\) and correlation \(\rho\):

\[
\begin{aligned}
\operatorname{Var}(e_t-e_{t-1})
&=\operatorname{Var}(e_t)
+\operatorname{Var}(e_{t-1})\\
&\quad-2\operatorname{Cov}(e_t,e_{t-1})\\
&=2\sigma^2(1-\rho).
\end{aligned}
\]

Positive persistence reduces the variance of differences relative to independent errors. Negative correlation increases it.

For unequal variances, the general expression is:

\[
\boxed{
\sigma_t^2+\sigma_{t-1}^2
-2\rho\sigma_t\sigma_{t-1}
}.
\]

This qualification matters for \(Z=-\ln(1-S)\), because its measurement-error scale varies with \(S\).

The first-order delta-method expression is:

\[
SE(Z)\approx\frac{SE(S)}{1-S}.
\]

**Assessment:** Correct as a local approximation, not an exact transformation of uncertainty.

### 8. Revised binomial pass rule

For a fixed denominator \(n\), define:

\[
q(n)=F^{-1}_{\operatorname{Bin}(n,0.025)}(0.999).
\]

The test passes when:

\[
X\leq q(n).
\]

At the nominal error rate:

\[
P_{0.025}(X>q(n))\leq0.001.
\]

Its power against an error rate of 3% is:

\[
\pi(n)=1-F_{\operatorname{Bin}(n,0.03)}(q(n)).
\]

The revised code uses precisely these functions through SciPy's binomial quantile and survival-function calculations.

For 220 tests, provided each marginal bound applies:

\[
P(\text{at least one false failure})
\leq\sum_{j=1}^{220}0.001
=\boxed{0.22}.
\]

No assumption of independence is required for this union bound.

**Assessment:** The fixed-denominator mathematics is correct. Its application to the complete random-stopping procedure retains the qualification discussed above.

## Simulation checked

### 1. Execution and reproducibility limitations

I attempted to clone the repository using Git in the available execution environment. The attempt failed because the environment could not resolve `github.com`.

The web interface could retrieve pinned repository files, including the simulation and analysis source, but I did not obtain a complete executable checkout.

Consequently:

| Verification | Result |
|---|---|
| Pinned source inspection | Partially completed |
| Execution of `power_simulation.py` | Not performed |
| Independent regeneration of v0.8 results | Not performed |
| Execution of `test_rules.py` | Not performed |
| Execution of `test_against_simulation.py` | Not performed |
| Complete line-by-line inspection of every changed file | Not completed |
| Mathematical re-derivations | Completed for the equations discussed above |

I also did not execute a separate numerical Python diagnostic during this review.

These limitations are material. The author's recorded test results must not be represented as independently reproduced critic results.

### 2. Simulation against registered §6

The following correspondences are supported by the inspected source and registered specification.

| Component | Registered rule | Review result |
|---|---|---|
| H1 threshold | Lower interval bound exceeds 0.5 | Documented consistently |
| Q1 threshold | 0.105 | Documented consistently |
| H1 S cap | 0.95 | Consistent in inspected declarations |
| Minimum developers | Three | Consistent |
| H1 fixed effects | Developer and year | Documented consistently |
| H1 interval | Wider of classical and developer-clustered intervals | Documented consistently |
| Q1 version minimum | Three models spanning 0.75 years | Present in implementation specification |
| Lock test | 99.9% binomial quantile | Verified in `pass_count()` |
| Reduced-power reporting | Power against a 3% error rate | Verified in `power_at()` and `check_rate()` |
| Zero denominator | Pass | Verified in `check_rate()` |
| Complete data pipeline | Registered preparation rules | Not fully simulated |

The simulator explicitly excludes quarter averaging, the attribution-publication-date and designation-date rules, source selection, sensitivity analyses and developers entering after lock. <Cite ref="turn181376view6"/>

These are disclosed scope limitations rather than hidden discrepancies.

Nevertheless, **I cannot certify exact equivalence between the entire simulation and §6.** Agreement between documentation, constants and inspected functions is not a substitute for checking every calculation.

### 3. Data preparation and confirmatory implementation

The inspected portions of `prepare.py` include the new fields for:

- Frontier-designation source and date.
- Attribution-method source and publication date.
- Measurement vintage and source information.
- Reported uncertainty.

The designation-date code explicitly requires both a source URL and a parseable date and checks consistency between records for a model.

The confirmatory analysis declares the revised v0.8 thresholds, windows, minimum numbers of developers and version-selection requirements.

A complete code audit still needs to establish the behaviour of missing values, exclusion ordering, duplicate model records, date-boundary cases, attribution eligibility, sensitivity analyses and manifest verification.

In particular, matching simulator and confirmatory outputs would establish implementation parity under simulated inputs. It would not by itself establish the validity of their shared assumptions. The author correctly acknowledges that distinction in the analysis source.

### 4. Git history and lock chronology

The PR's GitHub commit history independently supports the following v0.8 sequence. <Cite ref="turn655215view7"/>

<box gap={2}>
  <list connector="solid" marker="number" gap={3}>
    <list-item>
      **`d9861cf` — Observer decisions**

      <caption>Decisions recorded before v0.8 development.</caption>
    </list-item>
    <list-item>
      **`74e6085` — Development diagnostics**

      <caption>Post hoc work on the known failures and data rules.</caption>
    </list-item>
    <list-item>
      **`5b7ef27` — Revised procedure**

      <caption>Q1 minimum-version rule and simulator changes.</caption>
    </list-item>
    <list-item>
      **`3ae9815` — Author scenarios and critic brief**

      <caption>Author rows, reported rows and seed specification.</caption>
    </list-item>
    <list-item>
      **`1734d62` — Cross-vendor held-out rows**

      <caption>Held-out scenarios and crash check committed.</caption>
    </list-item>
    <list-item>
      **`3ee3e38` — Lock grid**

      <caption>Grid committed separately before the final code freeze.</caption>
    </list-item>
    <list-item>
      **`5756ac6` — Procedural deviation recorded**

      <caption>Disclosure that the author ran the held-out chat.</caption>
    </list-item>
    <list-item>
      **`e4044c8` — Final freeze**

      <caption>Commit described as comments-only.</caption>
    </list-item>
    <list-item>
      **`8074bcb` — Lock results**

      <caption>Passing results committed.</caption>
    </list-item>
    <list-item>
      **`7273758` — Results write-up**

      <caption>Interpretation and limitations.</caption>
    </list-item>
    <list-item>
      **`7216a3f` — Review target**

      <caption>Current pinned revision.</caption>
    </list-item>
  </list>
</box>

This sequence is an improvement over committing a grid together with the frozen implementation.

**What is verified:** The ordering of the listed commits.

**What remains unverified:** Complete file diffs proving that the grid was committed alone, that subsequent changes were exclusively additive, that the freeze commit contained only comments, and that the recorded output came from exactly the frozen executable code.

Commit descriptions provide evidence of intended chronology but are not substitutes for inspecting the actual patches.

I did not complete the requested historical audit of every earlier lock grid.

### 5. Is the change to the pass rule justified?

There are three distinct changes requiring separate judgments.

| Change | Judgment |
|---|---|
| Testing conditional rates below 25,000 observations rather than exempting them | Justified |
| Passing conditional rates with zero observations | Not justified as evidence of validation |
| Excluding selective-attribution scenarios from the acceptance decision | Justified only as an explicit restriction of the guarantee; not as a solution to the original validity problem |

The replacement of the v0.7 denominator exception is statistically preferable. It applies the same general rule to all achieved nonzero denominators rather than excusing a particular underpowered result.

The exclusion of selective attribution is more consequential. It changes the scope of the scientific assurance being sought.

### 6. Reported numerical results

The inspected model, pre-registration and results material supports the following key reported findings.

| Quantity | Reported value |
|---|---:|
| Tested v0.8 rows | 73 |
| Tested rates | 220 |
| Failed tested rows | 0 |
| New held-out scenarios | 6 |
| Previously failed v0.7 rows | 3 |
| False-support rate, HO7-1 | Approximately 4.2% |
| Strong selective-attribution scenario | 6.8% |
| Non-identification in previously failing Q1 scenarios | 99.2–99.9% |
| Nominal per-rate false-failure bound | 0.1% |
| Conditional grid-wide union bound | 22% |

The arithmetic of the grid-wide bound is correct. The main summary quantities are consistent across the inspected portions of the documents. <Cite refs={["turn655215view1","turn181376view3","turn655215view3"]}/>

The results file also illustrates Q1's substantive power limitations.

<card gap={3}>
  **Q1 support probability at λ = 0.9**

  <caption>Reported simulations with today's assumed measurement noise.</caption>
  <row align="center" gap={3}>
    <row gap={1}>
      <box background="#6785AA" size="10px" radius="sm"/>
      <caption>10 developers</caption>
    </row>
    <row gap={1}>
      <box background="#9BBDB1" size="10px" radius="sm"/>
      <caption>20 developers</caption>
    </row>
  </row>
  {#each [{name:"One suite version",a:15.1,b:26.1},{name:"Suite turnover",a:4.3,b:4.0},{name:"Turnover with scale changes",a:2.8,b:5.1}] as v}
    <box gap={1}>
      <text size="sm" weight="medium">{v.name}</text>
      <row>
        <box flex={1}>
          <box height={14} background="surface-tertiary" radius="sm">
            <box height={14} width={`${v.a/30*100}%`} background="#6785AA" radius="sm"/>
          </box>
        </box>
        <text size="sm" tabularNums={true} width="45px" textAlign="end">{v.a}%</text>
      </row>
      <row>
        <box flex={1}>
          <box height={14} background="surface-tertiary" radius="sm">
            <box height={14} width={`${v.b/30*100}%`} background="#9BBDB1" radius="sm"/>
          </box>
        </box>
        <text size="sm" tabularNums={true} width="45px" textAlign="end">{v.b}%</text>
      </row>
    </box>
  {/each}
  <caption>Source: power_results_v0.8.md, reported results. λ is the model's research-labour elasticity.</caption>
</card>

Even under a relatively strong modelled effect, the probability of supporting Q1 can be only a few percent when suite turnover is present. <Cite ref="turn181376view4"/>

This is not evidence that the procedure is invalid. It is evidence that the proposed study may have limited ability to produce a decisive result.

I have not verified every numerical quotation in the model page, pre-registration and response against every corresponding historical results file. In particular, diagnostics attributed to individual development logs and earlier-version numerical results remain incompletely audited.

## Points of agreement

The author has made several genuine improvements that should be preserved.

**First, the failed earlier grids remain part of the scientific record.** The project does not simply replace their conclusions with the latest passing result.

**Second, the revised denominator rule is preferable to the earlier exemption.** Testing rare conditional outcomes at their achieved denominators, while disclosing low power, is a defensible approach.

**Third, the Q1 duration restriction has a mathematical rationale.** Short periods contribute little curvature information. Declining to estimate an inadequately identified quantity is better than returning a misleadingly precise answer.

**Fourth, the distinction between within-version and whole-period acceleration is increasingly explicit.** This is essential to preventing a narrow statistical result from being promoted into a broad statement about intelligence succession.

**Fifth, the author openly acknowledges that selective attribution still breaks H1.** The response does not pretend that the new attribution eligibility rule demonstrates the absence of bias.

**Sixth, the cross-vendor held-out exercise and the separate lock-grid commit are procedural improvements.** The recorded deviation concerning who operated the critic chat is preferable to concealing that deviation.

**Seventh, the project correctly distinguishes an observed association from causal confirmation of ISH.** Neither H1 nor Q1 demonstrates that an intelligent system has built its successor, or that AI participation caused the observed capability growth.

### Conditions remaining before locking

| Condition | Status |
|---|---|
| Pass the registered v0.8 simulation grid | Reportedly met |
| Establish defensible interpretation of H1 under selective attribution | Not met |
| Distinguish validation from abstention and insufficient validation power | Not met |
| Align Q1 interpretation with its restricted estimand throughout | Partly met |
| Preserve explicit interpretation of negative H1 evidence | Not met |
| Independently reproduce simulation and implementation tests | Not verified |
| Verify complete lock-grid and freeze diffs | Not verified |
| Complete numerical and inherited-findings audits | Outstanding |

### Final assessment

The project should not enter another cycle of changing the statistical procedure solely to obtain a more favourable simulation verdict. The scientific limitations revealed by the failed grids are themselves meaningful research findings.

In particular, if developers' AI-contribution measurements cannot be made sufficiently independent of the outcomes being studied, then the appropriate conclusion may be that H1 cannot currently be tested with the desired evidential strength using publicly available data.

That would be a legitimate methodological result, not a failure of the research project.

My recommendation is to resolve the interpretation and validity issues before locking and to obtain an independently executable repository audit. This review is a substantive but incomplete re-review: it does not certify every changed file, every historical lock-grid modification or the executable implementation.

**Verdict: request major changes. The design is not yet ready to be locked.**