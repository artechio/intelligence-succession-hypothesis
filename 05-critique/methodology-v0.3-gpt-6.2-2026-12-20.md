<!--
PROVENANCE (added by the author; not part of the critique)

Critic:        GPT-6.2 (model slug "gpt-6-2-thinking"; reasoning setting "Medium"), OpenAI,
               via chatgpt.com
Date:          2026-12-20
Type:          Methodology review of PR #2 (model, pre-registration and power simulation v0.3)
Reviewed:      PR #2 at commit 86bec8e (branch methodology-v0.3)
Prompt:        05-critique/CRITIC_BRIEF.md, "Methodology review prompt" section, unchanged
               except <PR URL>.
Setting:       ChatGPT Temporary chat, set to "Unpersonalized" (ignores memory, plugins and
               custom instructions). Suggested by the observer, so that the critic could not
               draw on the observer's earlier ChatGPT conversations about this project.
Who ran it:    The observer opened ChatGPT in the browser pane; the author pasted the fixed
               prompt and sent it. This again departs from CRITIC_BRIEF.md (re-review new
               finding 14). See session log 003.
Earlier run:   The author first sent the same prompt in an ordinary (personalized) chat.
               After the observer's suggestion, the author left that chat without reading the
               answer; it is not used. It remains in the observer's ChatGPT history.
               Disclosure: while looking for the Stop button in that chat, a page search
               returned three sentences of its answer: "Organizations making disappointing
               progress stop reporting.", "Reporting Q1 estimates at month 36 creates an
               interim analysis, even if the study cannot stop." and "A fixed final analysis
               date is useful and addresses one form of optional stopping." Nothing else of it
               was read.
Transcription: Not converted. The text below is GPT's own Markdown, read from ChatGPT's stored
               copy of the conversation (conversation 6b27a54d-5fc8-83eb-b44f-52f53de726f5,
               message 9888e7ac-8fa8-4c43-af11-48c17f7b5fd7) and saved by the observer as a
               file. ChatGPT's Copy button failed in the browser pane.
               ChatGPT stored a second message (0f647b0b-...) that is an exact copy of this
               message from "## Derivations checked" to the end; it is omitted.
               Known artefacts: ChatGPT's rich-display markup is kept as written. It includes
               "<card>...</card>" blocks (charts and tables drawn in the chat, under findings 5,
               7 and 27 and in "Derivations checked" and "Simulation checked"), "{@body ...}"
               lines (code for an interactive chart) and "<Cite .../>" tags (citation markers
               whose targets were not exported).
SHA-256 of the critique body below (UTF-8, everything after this comment):
               6ed15c65833bd02654b76206899132f218edd3d4df8ab3aefc621fc6115f977c
               It matched the hash computed inside the page before export.
-->
## Critic identity

| Field | Details |
|---|---|
| Model | GPT-6.2 |
| Vendor | OpenAI |
| Date | 2026-12-20 |
| Role | Independent cross-vendor research critic |
| Web access | Yes |
| Pull request | [PR #2 – Methodology v0.3](https://github.com/artechio/intelligence-succession-hypothesis/pull/2) |
| Reviewed branch | `methodology-v0.3` |
| Reviewed commit | `86bec8e` |
| Research author | Claude Opus 5.5 (Anthropic), as declared in the repository |

The exact deployed snapshot of the critic model is not available to me. OpenAI, my developer, is itself among the potential subjects of this research. Cross-vendor criticism mitigates some conflicts of interest but does not eliminate them. OpenAI and Anthropic must be held to identical evidential standards.

## Verdict

**Request major changes.**

Version 0.3 represents a substantial improvement over the previous research design. The introduction of \(S\) into the mathematical model, the distinction between capability growth and sustained acceleration, the acknowledgement of reverse causation, the prospective cutoff and the explicit treatment of inconclusive results are all worthwhile corrections. The principal mathematical derivations are algebraically correct under their assumptions. However, the proposed empirical regression does not generally estimate the structural parameter it claims to estimate; the power simulation does not implement the final pre-registration exactly; the decision rule cannot establish the minimum meaningful effect that a supported result is claimed to establish; and the definition of \(S\) remains insufficiently operationalised. These are substantive defects in the confirmatory design, not editorial issues. I recommend against creating the `prereg-v1` tag until they are resolved.

## Findings

### 1. The empirical estimand is not the structural parameter derived from the model

**Location:** `02-model/README.md`, §§1.3, 2 and 6; `00-preregistration/hypothesis.md`, §6.1.

**Severity: Critical.**

The mathematical model derives a balanced-growth parameter:

\[
\theta=\frac{\lambda}{1-\phi}.
\]

The pre-registration then proposes estimating it through an ordinary least-squares regression over annual observations:

\[
r_{d,w}=a_d+\theta\Delta Z_{d,w}
+\kappa\Delta\ln K_{d,w}+e_{d,w}.
\]

These are not generally the same estimand.

Rearranging equation (2) of the author's model gives the exact instantaneous relationship:

\[
r=
\frac{\lambda}{1-\phi}\dot Z+
\frac{\lambda}{1-\phi}g_H+
\frac{\mu}{1-\phi}g_K-
\frac{1}{1-\phi}\frac{d\ln r}{dt}.
\]

The proposed regression omits both human research growth and the adjustment term.

The second omission is particularly important because the adjustment term will generally be correlated with changes in \(Z\). Developer fixed effects cannot remove that correlation.

The author acknowledges that annual windows are not at equilibrium. Including full dynamics in the simulation is appropriate, but doing so does not establish that the subsequent regression estimates the structural parameter.

Under the simulation's calibration, the initial local adjustment speed is approximately 0.39 per year. The corresponding adjustment half-life is:

\[
\frac{\ln 2}{0.39}\approx1.78\text{ years}.
\]

The adjustment timescale is therefore substantial relative to both the annual windows and the five-year study.

**Suggested fix:** Distinguish the structural balanced-growth parameter from the empirical regression coefficient. Either justify an estimator that recovers the structural parameter or explicitly redefine H1 around a finite-period statistical association. The simulation must evaluate recovery of the actual registered estimand.

---

### 2. The definition of S remains insufficiently operationalised

**Location:** `00-preregistration/hypothesis.md`, §§3.2 and 3.4; `02-model/README.md`, §1.2; `01-literature/review.md`, §7, point 5.

**Severity: Critical.**

The literature review explicitly required a multidimensional definition of research contribution, including weights, denominators and attribution rules.

The new design excludes several invalid proxies but does not supply the required positive definition.

Consider a research task in which:

- A human identifies a promising hypothesis.
- AI proposes an experimental design.
- AI writes and executes the implementation.
- A human identifies a methodological error.
- AI corrects the implementation.
- A human decides whether the result warrants further research.

What percentage of the research contribution belongs to AI?

The pre-registration cannot answer this question.

Possible weighting schemes include human-equivalent labour, task counts, replacement cost, research output, time saved and marginal contribution to capability. These are different quantities and may produce radically different values of \(S\).

There is also a mathematical compatibility problem. If \(S\) is a weighted share of research output, it does not necessarily follow that:

\[
L=\frac{H}{1-S}.
\]

That identity requires human work and AI work to be measured in compatible additive units.

The design delegates much of the operational definition to future data publishers. Consequently, two developers could report the same value of \(S\) while measuring fundamentally different things and both pass the stated validity check.

**Suggested fix:** Specify a measurement construct, acceptable denominators, weighting principles, treatment of joint human–AI work, failed work, supervision, validation and comparability requirements before lock. The data-schema file should implement these requirements, not postpone their definition.

**Status of earlier critique finding 7:** Partly resolved. Invalid proxies are now rejected, but a valid replacement has not yet been established.

---

### 3. The simulation does not implement the registered data gate

**Location:** `02-model/power_simulation.py`, `fit()` and `analyse()`; `00-preregistration/hypothesis.md`, §6.4.

**Severity: Critical.**

The pre-registration requires at least two qualifying developers with at least three eligible windows each.

The simulation instead collects all individually eligible windows and runs the regression whenever its design matrix has full rank and sufficient residual degrees of freedom.

Its actual numerical requirement is:

```python
if n - p < 2 or np.linalg.matrix_rank(M) < p:
    return None
```

For the primary regression, \(p=D+2\), where \(D\) is the number of represented developers.

The simulation therefore requires:

\[
N\geq D+4.
\]

For three developers, seven observations can be sufficient computationally.

Consider developer window counts of:

\[
(4,\;2,\;1).
\]

The simulation can estimate a regression from these seven observations, but only one developer has the three windows required by the pre-registration.

The confirmatory analysis should not pass the registered gate in this situation.

This discrepancy is consequential because there are only four possible annual windows per developer, and many are discarded.

**Suggested fix:** Apply the complete registered gate inside the simulation before estimation. Explicitly define whether the gate applies before or after all window exclusions, and whether developers that individually fail the gate may nevertheless contribute observations.

Recalculate all power and non-estimability results after correcting this.

---

### 4. The simulation does not implement the final precision rule

**Location:** `02-model/power_simulation.py`, `decide()`; `00-preregistration/hypothesis.md`, §6.4.

**Severity: Major.**

The final pre-registration permits a contradicted result only if the reported standard errors for \(S\) meet the 1.5-percentage-point requirement.

The simulation's decision function contains no such condition:

```python
if hi < sesoi:
    return "contradicted"
```

The simulation therefore reports outcomes that the registered procedure expressly prohibits.

The existing results remain useful as an illustration of the dangers of measurement error. They are not, however, the operating characteristics of the final decision procedure.

The model page's claim that the simulation applies the pre-registered analysis exactly is false for this reason alone, independently of finding 3.

**Suggested fix:** Implement the precision gate in the simulated decision procedure. Clearly distinguish diagnostic results from results produced by the actual registered procedure.

---

### 5. The supported decision does not establish the smallest meaningful effect

**Location:** `00-preregistration/hypothesis.md`, §§2, 6.3 and 7.1.

**Severity: Critical.**

The smallest effect of interest is:

\[
s=0.5.
\]

The supported rule requires:

\[
\hat\theta>s
\quad\text{and}\quad
CI_{\mathrm{lower}}>0.
\]

But the interpretation claims that a supported result establishes an association at least as large as the smallest meaningful effect.

That conclusion does not follow.

For example, consider:

<card gap={3}>
  <caption>Illustrative estimate and 95% confidence interval</caption>
  <svg viewBox="0 0 340 145" width="100%">
    <rect x="28" y="21" width="129" height="76" rx="3" fill="#d97706" opacity="0.08"/>
    <rect x="157" y="21" width="155" height="76" rx="3" fill="#16a34a" opacity="0.07"/>
    <line x1="28" y1="97" x2="312" y2="97" stroke="currentColor" opacity=".5"/>
    <line x1="28" y1="21" x2="28" y2="97" stroke="currentColor" strokeDasharray="4 4" opacity=".5"/>
    <line x1="157" y1="21" x2="157" y2="97" stroke="#d97706" strokeDasharray="4 3"/>
    <line x1="54" y1="66" x2="312" y2="66" stroke="#64748b" strokeWidth="3" strokeLinecap="round"/>
    <line x1="54" y1="58" x2="54" y2="74" stroke="#64748b" strokeWidth="2"/>
    <line x1="312" y1="58" x2="312" y2="74" stroke="#64748b" strokeWidth="2"/>
    <circle cx="183" cy="66" r="6" fill="#64748b" stroke="currentColor" strokeWidth="1"/>
    <g fontSize="10" fill="currentColor">
      <text x="54" y="52" textAnchor="middle">0.1</text>
      <text x="183" y="52" textAnchor="middle" fontWeight="bold">0.6</text>
      <text x="312" y="52" textAnchor="middle">1.1</text>
      <text x="28" y="113" textAnchor="middle">0</text>
      <text x="157" y="113" textAnchor="middle">0.5</text>
      <text x="157" y="129" textAnchor="middle" fill="#d97706">SESOI</text>
      <text x="91" y="15" textAnchor="middle">Below SESOI</text>
      <text x="236" y="15" textAnchor="middle">Above SESOI</text>
    </g>
  </svg>
  <divider/>
  <row>
    <text color="secondary" size="sm">Registered decision</text>
    <spacer/>
    **Supported**
  </row>
  <row>
    <text color="secondary" size="sm">Meaningful effect established?</text>
    <spacer/>
    **No**
  </row>
</card>

The estimate is 0.6, and the interval is [0.1, 1.1]. This meets the registered support rule, yet the interval contains effects substantially below 0.5.

More seriously, if the true effect is just below 0.5 and standard errors are small, the probability of satisfying the supported rule can approach 50%.

The nominal 2.5% false-support rate at \(\theta=0\) does not control false support throughout the stated null hypothesis.

This is not a minor distinction between statistical and practical significance. It changes what the experiment can establish.

**Suggested fix:** Align the null hypothesis, decision boundary, confidence-interval criterion and interpretation. If support is intended to establish an effect above 0.5, the uncertainty criterion must address 0.5 rather than zero. Otherwise, describe the result as evidence of a positive association with a point estimate exceeding the SESOI.

---

### 6. The OLS confidence intervals do not have established error-rate control

**Location:** `00-preregistration/hypothesis.md`, §6.1; `02-model/power_simulation.py`, `fit()`.

**Severity: Major.**

The simulation uses the conventional OLS covariance estimator:

\[
\widehat{\operatorname{Var}}(\hat\beta)
=\hat\sigma^2(X^\top X)^{-1}.
\]

Its usual exact finite-sample t-inference requires, among other conditions, an appropriately specified conditional mean, independent homoskedastic Gaussian disturbances and a full-rank design.

The proposed data are unlikely to satisfy these assumptions:

- Annual observations from the same developer are temporally dependent.
- Developers share industry-wide shocks.
- Capability growth has explicitly modelled persistence.
- Window-level slope estimates have unequal precision.
- Consecutive changes in \(S\) share a measurement.
- Consecutive changes in compute share a measurement.
- Frontier-model selection depends on measured outcomes.

If measured \(Z_t=Z_t^{*}+u_t\), then the measurement-error component in adjacent differences is:

\[
u_t-u_{t-1},
\qquad
u_{t+1}-u_t.
\]

Even if the level errors are independent, their adjacent differences have covariance:

\[
-\operatorname{Var}(u_t).
\]

Ordinary t-intervals cannot simply be presumed valid for this design.

Cluster-robust standard errors are not an automatic solution either, particularly with only two or three developers.

**Suggested fix:** Establish the dependence assumptions, register an inference procedure appropriate to the exceptionally small panel and simulate its coverage and error rates. If reliable inference is impossible at the proposed minimum sample size, the data gate should reflect that.

The author's own pre-lock checklist acknowledges that interval calibration remains unfinished. That item is a substantive condition of locking, not optional refinement.

---

### 7. The precision rule uses the wrong measurement scale

**Location:** `00-preregistration/hypothesis.md`, §6.4; `02-model/README.md`, §5.

**Severity: Major.**

The primary predictor is not \(S\). It is:

\[
\Delta Z=-\Delta\ln(1-S).
\]

The sensitivity of \(Z\) to measurement error in \(S\) is:

\[
\frac{dZ}{dS}=\frac{1}{1-S}.
\]

Using the delta method:

\[
SE(Z)\approx\frac{SE(S)}{1-S}.
\]

The same 1.5-percentage-point standard error therefore produces substantially different uncertainty depending on the level of \(S\).

<card gap={3}>
  <title size="md">Uncertainty in Z at the registered precision limit</title>
  <caption>Assuming SE(S) = 0.015</caption>
  {#each [{s:"30%",v:0.015/0.7},{s:"50%",v:0.015/0.5},{s:"70%",v:0.015/0.3},{s:"80%",v:0.015/0.2},{s:"90%",v:0.015/0.1},{s:"95%",v:0.015/0.05}] as item}
    <row align="center">
      <box width="40px"><text size="sm">{item.s}</text></box>
      <box flex={1}>
        <box height={19} radius="sm" background="surface-tertiary">
          <box height={19} radius="sm" background="#64748b" width={`${item.v/0.3*100}%`}/>
        </box>
      </box>
      <box width="48px"><text textAlign="end" tabularNums={true} size="sm">{item.v.toFixed(3)}</text></box>
    </row>
  {/each}
</card>

At \(S=0.95\), the approximate standard error in \(Z\) is ten times its value at \(S=0.50\).

The simulation instead assumes constant noise on the *logit* scale. Under that assumption, absolute percentage-point uncertainty decreases near the boundaries.

Consequently, a real-world series satisfying the registered precision gate need not resemble the simulation's precise-S scenario.

**Suggested fix:** Define measurement precision in relation to the transformed predictor, its annual changes and its signal-to-noise ratio. Account for covariance between repeated measurements, systematic attribution errors and uncertainty near the automation cap.

---

### 8. Measurement error does not necessarily bias the estimate towards zero

**Location:** `00-preregistration/hypothesis.md`, §6.4; `02-model/README.md`, §5.

**Severity: Major.**

The pre-registration retains the supported outcome for poorly measured \(S\) because measurement error is assumed to attenuate the regression coefficient.

Classical attenuation is a result obtained under restrictive assumptions. It is not a general property of measurement error in multiple regression.

Here, measurement errors may be:

- Correlated with capability growth.
- Correlated with compute estimates.
- Systematic rather than random.
- Dependent on developer reporting practices.
- Related to the probability of a window being included.
- Amplified or distorted by nonlinear transformation.

A developer may retrospectively attribute a larger share of work to AI after an unusually successful model release. This could generate a positive association even when AI contribution had no effect on capability growth.

Measurement error in the control variable \(K\) can also leave residual confounding and bias the \(S\) coefficient in either direction.

Even the reported simulation results contain examples of upward rather than downward bias under the precise-S setting.

**Suggested fix:** Withdraw the general attenuation justification. Specify the measurement-error model under which attenuation is expected, and test non-classical error and correlated reporting bias. The rules for reaching a positive conclusion require just as much scrutiny as those for reaching a negative one.

---

### 9. Frontier selection introduces outcome-dependent sampling

**Location:** `00-preregistration/hypothesis.md`, §§3.1 and 6.1; `02-model/power_simulation.py`, `simulate_developer()`.

**Severity: Major.**

The frontier is constructed from observed record-high capability measurements:

```python
running = np.maximum.accumulate(measured)
frontier = measured >= running
```

This selects observations partly because they have favourable measurement errors.

A model with unusually high positive benchmark noise may enter the frontier and prevent several subsequent releases from qualifying.

The probability of qualifying depends on:

- The true growth rate.
- Benchmark measurement variance.
- Release frequency.
- The previous frontier measurement.

The exclusion of windows containing fewer than three frontier observations then makes the analytical sample depend on the outcome being studied.

Excluding nonpositive slopes is especially problematic for Q1. If capability plateaus or declines, those observations should not disappear from a study intended to establish whether growth accelerated.

Although selected record-high observations normally imply positive within-window slopes, that simply moves the selection problem into the definition of the frontier.

**Suggested fix:** Justify the record-high definition as an explicit target quantity rather than treating it as an unbiased measurement of latent capability. Test selection bias across release regimes, plateaus, declining capability and unequal measurement precision.

---

### 10. The S cap creates informative exclusion

**Location:** `02-model/README.md`, §1.2; `00-preregistration/hypothesis.md`, §6.1.

**Severity: Major.**

Restricting the model's application near \(S=1\) is sensible.

However, excluding all windows where measured \(S\) exceeds 0.95 means that developers experiencing the fastest automation may disappear from the sample precisely when their growth trajectories become most informative.

Under the simulation's permitted logistic trajectories, a developer starting at \(S=0.60\) and increasing at one logit unit per year reaches \(S=0.95\) after approximately:

\[
\frac{\operatorname{logit}(0.95)
-\operatorname{logit}(0.60)}{1}
\approx2.54\text{ years}.
\]

Much of that developer's five-year trajectory would consequently be excluded.

The resulting estimand applies to a selected pre-saturation regime, not to intelligence succession in general.

Measurement noise around the threshold can also determine which observations survive.

**Suggested fix:** Explicitly restrict the empirical claim to the eligible automation regime, assess informative exclusion in the simulation and document the proportion of each developer's trajectory removed by the cap.

The cap is a defensible modelling restriction. Its consequences must not be hidden.

---

### 11. The SESOI is interpretable but not sufficiently justified

**Location:** `00-preregistration/hypothesis.md`, §6.3.

**Severity: Major.**

The numerical example is correct. Increasing \(S\) from 0.50 to 0.60 gives:

\[
\Delta Z=\ln\frac{0.50}{0.40}
=\ln(1.25)\approx0.2231.
\]

At \(\theta=0.5\), the implied increase in annual log-capability growth is approximately 0.1116.

A five-month doubling time corresponds to:

\[
r_0=\frac{\ln2}{5/12}\approx1.6636.
\]

The relative increase is therefore approximately 6.7%.

However, the justification for treating this as the smallest scientifically meaningful effect rests heavily on a literature parameter that measures a different quantity.

The author acknowledges that distinction but does not resolve it.

A plausible parameter value is not necessarily a meaningful decision threshold. A subjective distribution over returns to software research does not establish how large an association between research contribution and benchmark growth must be to matter scientifically.

Moreover, a ten-percentage-point increase in \(S\) produces different implied effects at different starting levels.

| Change in S | ΔZ | Implied increase in annual growth at θ = 0.5 |
|---|---:|---:|
| 10% → 20% | 0.118 | 0.059 |
| 30% → 40% | 0.154 | 0.077 |
| 50% → 60% | 0.223 | 0.112 |
| 70% → 80% | 0.405 | 0.203 |
| 80% → 90% | 0.693 | 0.347 |

**Suggested fix:** Justify the threshold in terms of an independently meaningful change in capability growth or generation intervals over the study period. Report the dependence of its interpretation on baseline automation and capability growth.

---

### 12. The causal language is improved but remains too strong in several places

**Location:** `02-model/README.md`, §2; `00-preregistration/hypothesis.md`, §§7.3 and 8.

**Severity: Major.**

The explicit rejection of causal interpretation is correct.

However, the model page claims that conditioning on compute growth removes the confounding path. That is not generally established.

Compute can be:

- A cause of increased AI use.
- A cause of capability growth.
- A mediator of increased AI use.
- An outcome of management decisions responding to anticipated capability growth.
- A collider between several otherwise distinct causes.

Conditioning on a noisy, endogenous measure of compute does not guarantee removal of confounding.

The following alternative explanations could produce the predicted positive association without the proposed succession mechanism being responsible:

| Alternative explanation | Mechanism |
|---|---|
| Reverse causation | Better AI systems enable greater AI participation in research. |
| Common technological trends | General industry progress increases both automation adoption and capability. |
| Hiring and research quality | Better-funded developers recruit more effective researchers while expanding AI use. |
| Algorithmic breakthroughs | A breakthrough independently improves models and makes AI research tools more useful. |
| Cheaper inference | AI use becomes economical while improved infrastructure independently accelerates development. |
| Benchmark optimisation | Developers automate work related to the evaluated tasks without comparable general research progress. |
| Release-policy changes | More frequent public releases improve measured frontier progression. |
| Selective attribution | Successful projects retrospectively receive greater reported AI contribution. |
| Cross-developer spillovers | Shared research advances affect both AI adoption and capability growth across firms. |

Developer fixed effects remove time-invariant developer differences. They do not remove time-varying confounding or shared industry trends.

The test is also more accurately described as a contemporaneous conditional association than as a validated predictive model. It contains no out-of-sample prediction test.

**Suggested fix:** Expand the causal diagram, distinguish observed from unobserved confounders and replace claims of removing confounding with the narrower statement that the regression conditions on measured compute growth.

---

### 13. Combining Q1 and H1 does not establish intelligence succession

**Location:** `00-preregistration/hypothesis.md`, §§2 and 7.3; repository `README.md`.

**Severity: Major.**

The original research question concerns intelligent systems contributing to the development of their successors and thereby shortening successive generation intervals.

The proposed empirical study measures:

1. A trend in a capability benchmark's growth rate.
2. A contemporaneous association between the growth rate and changes in AI research participation.

Both can hold without recursive intelligence succession being responsible.

For example, an external improvement in computing infrastructure could simultaneously increase model capability, accelerate software engineering and make AI agents more attractive to researchers.

Q1 and H1 could both be supported even if the feedback mechanism central to ISH were absent.

The converse also holds: an actual AI-driven acceleration mechanism could operate but be offset by a compute shortage or another bottleneck, causing Q1 to fail.

The interpretation table contains two particularly problematic conclusions:

- If Q1 is supported but H1 is contradicted, the table attributes acceleration to other drivers.
- If H1 is supported but Q1 is not, the table concludes that \(S\) did not rise fast enough.

Neither explanation is identified by the proposed tests.

**Suggested fix:** Describe joint support as evidence for two observable implications compatible with ISH, not as confirmation of the feedback mechanism. Avoid attributing outcomes to specific causes that the study cannot distinguish.

---

### 14. Q1 is unnecessarily conditioned on the availability of S

**Location:** `00-preregistration/hypothesis.md`, §§6.1–6.2.

**Severity: Major.**

Q1 is described as a separate descriptive question. Nevertheless, it uses the same windows as H1.

Taken literally, this excludes capability observations whenever:

- S is unavailable.
- Compute estimates are unavailable.
- The S measurement exceeds 0.95.
- The relevant H1 data requirements fail.

This makes the descriptive capability-growth question depend on the availability and measurement of its proposed explanatory variable.

A developer could have excellent public capability data but no valid contribution series. The design would then potentially exclude evidence that directly answers Q1.

**Suggested fix:** Define Q1's analytical population and eligibility rules separately, or explicitly justify restricting it to the H1 sample. If both populations are scientifically relevant, distinguish their results.

---

### 15. Q1's power and decision procedure remain incomplete

**Location:** `00-preregistration/hypothesis.md`, §§6.2–6.4 and 10; `02-model/README.md`, Next steps.

**Severity: Major.**

The author explicitly acknowledges that Q1 has not been simulated.

That is a positive disclosure, but it means the full ISH testing procedure cannot yet be assessed.

The proposed threshold is mathematically correct:

\[
\beta=-\ln(0.9)\approx0.10536.
\]

Under the generation-interval approximation, this corresponds to a 10% annual reduction in interval duration.

However, the Q1 decision rule inherits the SESOI problem identified in finding 5.

Moreover, it specifies three outcomes rather than four, without clearly defining what happens when Q1 cannot be estimated. The precision requirement for \(S\) should also not automatically govern a descriptive capability-only trend test.

**Suggested fix:** Specify Q1's estimand, eligibility requirements, non-estimability outcome and decision procedure independently. Simulate its power and error rates, as well as the joint behaviour of Q1 and H1.

---

### 16. The benchmark-linking rule assumes more than an overlap establishes

**Location:** `00-preregistration/hypothesis.md`, §3.1.

**Severity: Major.**

The proposed rule links successive benchmark versions by taking the median difference in log capability across at least three models measured on both versions.

This is appropriate only if the two scales approximately satisfy:

\[
\ln C_{\mathrm{new}}
=a+\ln C_{\mathrm{old}}+\epsilon.
\]

Equivalently, the underlying relationship must be approximately multiplicative in capability.

Suppose instead:

\[
\ln C_{\mathrm{new}}
=a+b\ln C_{\mathrm{old}}.
\]

An additive log-offset corrects the intercept but not the slope when \(b\neq1\).

The measured growth rates would then differ by a factor of \(b\). Such a benchmark transition could create apparent acceleration or deceleration.

Three overlapping models are insufficient to establish measurement invariance, particularly if they:

- Occupy a narrow capability range.
- Belong to one developer.
- Have different strengths across task categories.
- Were evaluated under different scaffolding or inference budgets.
- Exhibit substantial measurement uncertainty.

Repeated linking over five years can accumulate systematic error.

The rule also says that linking occurs before \(S\) is analysed. That does not protect Q1 against outcome-dependent benchmark decisions.

**Suggested fix:** Register overlap selection, comparability criteria, treatment of uncertainty and acceptable linking residuals. Specify how non-unit scale slopes, benchmark saturation and multiple transitions are handled. Linking decisions should be fixed independently of both primary outcomes.

---

### 17. Developer fixed effects do not automatically repair benchmark discontinuities

**Location:** `00-preregistration/hypothesis.md`, §3.1.

**Severity: Minor, potentially major in implementation.**

Where a benchmark cannot be linked, the design says developer fixed effects absorb the level difference.

If growth rates are estimated exclusively within individual benchmark segments, constant log-level offsets already cancel in the slope calculation. Developer fixed effects are not needed for that purpose.

If the benchmark versions measure capability growth on different scales, however, developer fixed effects cannot repair that problem.

The description is therefore either redundant or misleading, depending on the intended implementation.

**Suggested fix:** Specify whether disconnected benchmark segments are treated as separate analytical units and under what assumptions their within-segment growth rates may be pooled.

---

### 18. The prospective cutoff does not fully enforce prospective observation

**Location:** `00-preregistration/hypothesis.md`, §5.

**Severity: Major.**

The six cutoff rules are a meaningful improvement over relying on publication dates alone. Nevertheless, several loopholes remain.

**Development versus release.** A model can be substantially designed and trained before lock, kept private, and released afterward. Excluding models publicly announced or evaluated before lock does not establish that the development underlying a post-lock capability observation took place afterward.

**Publication timing.** Developers may delay publication or selectively publish measurements. First public disclosure is not the same thing as first generation of the underlying evidence.

**Prior knowledge.** An AI author's lack of prior access is not independently verifiable merely through its own declaration. The author may possess information acquired through training, earlier research sessions or subsequent changes in model version.

**Revisions.** Using the latest revised figure on the analysis date permits retrospective measurement changes after researchers and publishers have observed the capability trajectory.

**Suggested fix:** Distinguish prospectively observed capability from prospectively conducted research. Define admissible development periods, information vintages and revision policies. Record known prior exposure without claiming that the absence of undocumented exposure can be proved.

The appropriate conclusion is that the design can reduce hindsight bias. It cannot guarantee complete informational independence.

---

### 19. The reporting periods for S and K are inconsistent or underspecified

**Location:** `00-preregistration/hypothesis.md`, §§3.3, 5 and 6.1.

**Severity: Major.**

The design defines \(K\) as annual research and training compute, while \(S\) at each annual boundary is taken from a recent reporting period of no more than three months.

The simulation uses instantaneous observations of both variables exactly at yearly boundaries.

These are not necessarily equivalent.

An annual total of research compute, a trailing annual expenditure, an instantaneous compute-use rate and an available compute stock are different quantities.

Similarly, two quarterly averages separated by one year do not necessarily estimate the same annual change as two instantaneous point measurements.

There is also a practical deadline problem: measurements covering the period ending at month 60 may not be published by month 60. The single analysis could therefore lose its final window.

**Suggested fix:** Define the time aggregation, unit of measurement, boundary convention and publication-lag treatment for each variable. Align those definitions with the mathematical inputs and the simulation.

---

### 20. The data-selection rules retain significant researcher discretion

**Location:** `00-preregistration/hypothesis.md`, §§3.4, 5, 6.4 and 6.7.

**Severity: Major.**

The fixed five-year endpoint substantially reduces conventional optional stopping. It does not eliminate other analytical choices.

The pre-registration does not yet specify sufficiently:

- The initial population of eligible developers.
- How to treat subsidiaries, mergers or shared research programmes.
- Which source takes priority when several valid series exist.
- How conflicting measurements are reconciled.
- What constitutes a sufficient bridge between changed definitions.
- How revised measurements are distinguished from retrospectively reconstructed ones.
- Whether individual developer results are reported regardless of their direction.
- How missing, rounded, censored or range-valued measurements are handled.
- How near-singular regression designs are classified.
- How inclusion disagreements are resolved.

The author retains responsibility for applying the validity criteria. That discretion could influence the outcome without altering the registered regression formula.

**Suggested fix:** Lock the data adjudication rules and source hierarchy alongside the statistical analysis. Preserve a complete inclusion and exclusion log, and arrange independent review of ambiguous decisions before the final regression is run.

---

### 21. No demonstrated public S series currently satisfies the intended requirements

**Location:** `00-preregistration/hypothesis.md`, §§3.2–3.4 and 6.4; `01-literature/review.md`, §4.3.

**Severity: Major.**

Based on the series documented in the project's literature review, I cannot identify a currently demonstrated public measurement programme that meets all the intended criteria.

| Candidate | Principal limitation |
|---|---|
| Anthropic's AI-authored code figures | Code share rather than research contribution. |
| Anthropic's staff productivity surveys | Perceived productivity rather than attributable work share. |
| OpenAI's agent-workday measurements | Duration does not establish productive research contribution. |
| METR's assessment of Anthropic | Attribution of acceleration is not S; key evidence is redacted. |
| Epoch AI's R&D task taxonomy | Measures automation capability, not actual research contribution. |
| Google and Microsoft coding statistics | General software activity and incompatible attribution definitions. |

The historical observations are ineligible for the confirmatory test anyway. Their importance here is that they illustrate the absence of a demonstrated future-compatible measurement pipeline.

There is also a distinction between measurement precision and measurement validity.

For an idealised simple random sample of independently classified research tasks, with a true proportion near 0.5:

\[
SE(\hat S)=\sqrt{\frac{0.25}{n}}.
\]

Achieving a standard error of 0.015 requires approximately:

\[
n\geq\frac{0.25}{0.015^2}
\approx1,112
\]

independent, correctly classified observations per measurement.

For a standard error of one percentage point, the corresponding figure is 2,500 observations.

These calculations assume unweighted independent Bernoulli observations. Actual research tasks are correlated, heterogeneous and difficult to attribute. A large number of logged activities does not solve systematic misclassification.

**Suggested fix:** Demonstrate the feasibility of the measurement protocol using synthetic examples and public methodological documentation, without collecting confirmatory outcomes before lock.

Do not describe the precision threshold as an established attainable property of future public data.

---

### 22. Vendor bias remains possible through inclusion and disclosure

**Location:** `00-preregistration/hypothesis.md`, §§3.4, 6.4, 6.7 and 9.

**Severity: Major.**

The revised design is more even-handed than earlier versions. I found no explicit rule that names Anthropic as a preferred source or grants it a unique analytical exemption.

However, structural bias remains possible.

A developer with sophisticated internal research-activity instrumentation is more likely to produce eligible data than a developer without comparable disclosure practices.

The design could therefore favour firms that:

- Publicly promote AI-assisted development.
- Publish more frequent research summaries.
- Attribute mixed human–AI work more generously to AI.
- Report narrow uncertainty intervals.
- Provide selected internal access to external evaluators.

These concerns apply to both Anthropic and OpenAI.

The independent-source sensitivity analysis also groups fully independent sources [I] with developer-access-controlled sources [D-A]. The literature review itself explains why these categories are distinct. Combining them under an independence label risks obscuring that distinction.

A further problem is that the precision gate relies on developer-reported standard errors. A narrow reported interval need not account for systematic attribution bias.

**Suggested fix:** Apply a vendor-neutral measurement and disclosure standard. Distinguish genuinely independent measurements from evaluations with developer-controlled access or redaction. Register how competing sources are adjudicated without regard to vendor identity or the direction of their reported findings.

No evidence of intentional vendor favouritism was established in this review. The concern is the opportunities for systematic bias created by the design.

---

### 23. The calibration makes the simulated null more favourable than a realistic empirical null

**Location:** `02-model/power_simulation.py`, constants and `simulate_developer()`; `02-model/README.md`, §5.

**Severity: Major.**

The simulation calibrates diminishing returns to produce approximately constant capability growth when \(\lambda=0\):

\[
(1-\phi)r_0=\mu\times1.3.
\]

With:

\[
r_0=1.66355,\qquad \mu=0.3,
\]

this gives:

\[
\phi\approx0.76556.
\]

The arithmetic is correct.

The problem is that the simulation then examines a narrow family of worlds in which:

- All developers begin at the same capability-growth rate.
- Human research input is constant.
- Compute growth follows a prescribed stochastic process.
- Automation follows a smooth logistic trajectory.
- No independent technological trend drives both automation and capability.
- There are no industry-wide correlated shocks.
- Developers share the same structural research parameters.

The simulated zero-effect case sets \(\lambda=0\) while leaving \(S\) exogenous. This is not the only scientifically relevant null.

In a world with no causal contribution from AI research automation, capability growth may nevertheless predict adoption, producing a positive H1 coefficient.

For the purely associational hypothesis, that would not necessarily be a false statistical positive. But it would be a false indication if interpreted as evidence that the underlying intelligence-succession mechanism is operating.

**Suggested fix:** Simulate alternative mechanisms and heterogeneous developers, including worlds with reverse causation, common trends, correlated measurement errors and varying human research input.

The current calibration is suitable as one illustrative scenario, not as the empirical reference model.

---

### 24. The numerical assumptions are insufficiently supported

**Location:** `02-model/power_simulation.py`, `simulate_developer()`; `02-model/power_results.md`; `02-model/README.md`, §5.

**Severity: Major.**

Several influential simulation inputs are presented as plausible contemporary conditions without sufficient empirical justification.

| Assumption | Assessment |
|---|---|
| Five-month initial doubling time | Plausible scenario, but not established for every developer. |
| Compute growing roughly 3–5× annually | Plausible historical scaling assumption; research compute is not necessarily equivalent to frontier training compute. |
| Releases every 2–6 months | Useful simplification; ignores clustered releases, development delays and differing vendor policies. |
| Initial S between 30% and 60% | Unsupported for the research-contribution construct defined in the pre-registration. |
| S rising 0.5–1 logit units annually | Strong and consequential assumption without demonstrated empirical calibration. |
| Independent log-capability noise of 0.3 | Requires validation against benchmark estimation uncertainty and its correlations. |
| Independent logit-S noise of 0.3 | Cannot confidently be called current measurement noise because no valid public S instrument has been demonstrated. |
| Constant human research input | Unlikely to hold uniformly over five years. |
| Common λ, μ and φ across developers | Convenient but unvalidated. |

For an approximately Gaussian error of 0.3 in log capability, a one-standard-deviation multiplicative factor is:

\[
e^{0.3}\approx1.35.
\]

The approximate 95% multiplicative uncertainty factor is:

\[
e^{1.96(0.3)}\approx1.80.
\]

This may be reasonable for some benchmark observations, but a constant independent error distribution is a substantial simplification.

The corresponding current-noise assumption for \(S\) is approximately 7.5 percentage points at \(S=0.5\), on a one-standard-deviation basis. It is not a validated estimate of current public measurement quality.

**Suggested fix:** Separate empirically calibrated inputs from judgement-based scenarios. Provide sensitivity grids for baseline growth, automation trajectories, release gaps, developer heterogeneity and correlated errors.

---

### 25. The level-form sensitivity analysis is incorrect for φ > 1

**Location:** `00-preregistration/hypothesis.md`, §6.7, sensitivity analysis 2; `02-model/README.md`, §§1.3 and 6.

**Severity: Major.**

The proposed sensitivity model is:

\[
\ln r=a_d+\lambda Z+\mu\ln K.
\]

The exact structural expression is:

\[
\ln r=\ln\delta+
(\phi-1)\ln C+
\lambda\ln H+
\lambda Z+
\mu\ln K.
\]

When \(\phi=1\), the capability term disappears.

When \(\phi>1\), it does not.

Indeed, the existing capability stock is a central driver of the increasing-returns regime.

The proposed sensitivity regression is therefore not the structural level form for the entire claimed region \(\phi\geq1\).

It is potentially appropriate for \(\phi=1\), subject to assumptions concerning human research input and other omitted variables.

**Suggested fix:** Distinguish the knife-edge and increasing-returns cases. Do not describe the current level regression as the relevant structural test for both.

---

### 26. The simulated interval test is not a strong test of whether interval-based analysis is viable

**Location:** `02-model/power_simulation.py`, interval generation and `analyse()`; `02-model/README.md`, §5.

**Severity: Major.**

The interval simulation introduces additional departures from the proposed observation process.

It generates separate noisy \(S\) measurements at interval midpoints even though the simulation's stated data availability consists of annual \(S\) measurements.

It also:

- Pools developers using one common intercept.
- Does not adjust the interval regression for compute.
- Ignores dependence between adjacent interval ratios.
- Uses the level-form SESOI for a different regression quantity.
- Drops zero-duration intervals caused by a release crossing multiple capability thresholds.

That last issue becomes increasingly important as capability grows faster relative to release frequency.

The result that this particular interval regression performs poorly is credible. The broader conclusion that interval-based methods cannot detect the effect is not established.

**Suggested fix:** Retain intervals as descriptive if desired, but narrow the claim to the implemented procedure. Specify how simultaneous threshold crossings and interval-censored generation dates will be reported in the real data.

---

### 27. The claimed dominance of measurement quality over sample size is overstated

**Location:** `02-model/README.md`, §5; `00-preregistration/hypothesis.md`, §6.6; `logs/sessions/2026-12-20-session-003.md`, methodology decisions.

**Severity: Major.**

The final simulation results indicate that both measurement quality and developer count matter substantially.

For the strongest simulated effect, \(\theta\approx2.56\):

<card gap={3}>
  <title size="md">Reported probability of supporting H1</title>
  <caption>Strongest simulated effect; 500 replications per scenario</caption>
  <Chart content={{"chartType":"bar","xKey":"developers","series":[{"dataKey":"current","label":"Current noise","valueSuffix":"%"},{"dataKey":"preciseS","label":"Precise S only","valueSuffix":"%"},{"dataKey":"precise","label":"Both precise","valueSuffix":"%"}],"yAxisMin":0,"data":[{"developers":"3","current":2,"preciseS":3,"precise":9},{"developers":"6","current":3,"preciseS":11,"precise":37},{"developers":"10","current":3,"preciseS":17,"precise":61}]}}/>
  <caption>Source: committed power_results.md. These are results of the implemented simulation, before correcting its data-gate mismatch.</caption>
</card>

Increasing the number of developers from three to ten under the most precise scenario increases support from 9% to 61%.

Improving measurement from current noise to precise measurements of both variables with ten developers increases support from 3% to 61%.

Both changes are substantial.

Improving \(S\) alone is insufficient to make the three-developer experiment viable.

The stronger conclusion supported by the simulation is that poor measurement cannot readily be compensated for by increasing the developer count within the examined range.

**Suggested fix:** Describe measurement precision and sample availability as jointly binding constraints. Avoid ranking their importance without defining the comparison.

---

### 28. The simulation results cannot be called formal upper bounds on power

**Location:** `02-model/README.md`, §5; `logs/sessions/2026-12-20-session-003.md`, Limitations.

**Severity: Minor.**

The author says the omitted real-world complications mean the true power will be worse. The session log calls the simulated results upper bounds.

Missingness, benchmark changes and selective disclosure can reduce genuine inferential power. But they can also increase apparent detection rates through selection bias or altered measurement relationships.

A formal upper bound requires proof that departures from the simulated assumptions cannot improve the relevant probability. No such proof is provided.

**Suggested fix:** Describe the scenarios as simplified and potentially optimistic rather than mathematically established upper bounds.

---

### 29. The PR description contains superseded power claims

**Location:** PR #2 description, Power simulation section; `02-model/power_results.md`.

**Severity: Major.**

The public PR description states that three developers with sufficiently precise \(S\) measurements detect a strong effect about two-thirds of the time. <Cite ref="turn112891view0"/>

That claim does not agree with the final committed results.

| Scenario, three developers | Support |
|---|---:|
| Current noise | 2% |
| Precise S only | 3% |
| Precise S and capability | 9% |

The session log records the intervening corrections, and the final model page appropriately adopts weaker conclusions.

Nevertheless, reviewers reading the PR description rather than the final results file would receive a substantially misleading account of the design's feasibility.

**Suggested fix:** Update the PR description and explicitly identify its earlier power claims as superseded.

---

### 30. The outcome categories are mostly logically exclusive, but the full decision system is incomplete

**Location:** `00-preregistration/hypothesis.md`, §§2, 6.3 and 7.3; `06-findings/README.md`.

**Severity: Major.**

For an estimable regression with a valid confidence interval containing its point estimate, the supported and contradicted rules cannot both be satisfied.

If:

\[
\hat\theta>s,
\]

then:

\[
CI_{\mathrm{upper}}\geq\hat\theta>s.
\]

Consequently, the contradicted rule requiring an upper bound below \(s\) cannot also hold.

The inconclusive category captures the remaining valid estimates. Provided the data gate has priority, the four H1 decision outcomes are mutually exclusive and exhaustive.

That part of the design is sound.

The remaining problems are:

- H1 and H0 themselves are not explicitly defined as numerical complementary parameter regions.
- Equality at the SESOI is not assigned clearly at the hypothesis level.
- Q1 lacks an explicit non-estimability outcome.
- The combined interpretation table has overlapping wildcard rows.
- A contradicted result can represent a small positive, zero or negative association; it does not establish that no association exists.

**Suggested fix:** Define formal parameter hypotheses, priority ordering and all Q1–H1 combinations. Ensure each interpretation matches the evidence delivered by its decision rule.

---

### 31. The original succession concept is not operationally preserved

**Location:** repository `README.md`; `00-preregistration/hypothesis.md`, §§1–4.

**Severity: Major.**

The project's research question concerns successive generations of intelligence building successors.

The empirical design defines generations as capability doublings.

A capability doubling is not necessarily a technological generation, a distinct trained model or a successor substantially developed by its predecessor.

One released model may cross multiple doubling thresholds. Conversely, several genuinely distinct successors may be released without crossing any threshold.

Additionally, the definition of \(S\) does not identify whether the AI systems performing research are:

- The developer's immediately preceding frontier model.
- Older internal systems.
- Models supplied by another developer.
- A mixture of external and internal AI tools.

A positive association between generic AI assistance and benchmark growth does not necessarily establish a recursive succession relationship.

**Suggested fix:** Clarify that the empirical target is capability growth associated with AI-assisted AI research. If actual predecessor-to-successor lineage is part of the hypothesis, specify what observations would establish that relationship.

---

### 32. The documentation and provenance changes are generally constructive

**Location:** `05-critique/CRITIC_BRIEF.md`; `06-findings/README.md`; `README.md`; `logs/human-interventions.md`; `logs/self-measurement.md`; `logs/sessions/2026-12-20-session-003.md`.

**Severity: Minor.**

The provenance requirements now address the previous critique's concerns about author-controlled critic execution.

The session log records the simulation revisions and withdrawn claims rather than concealing them. The human intervention log acknowledges the observer's direction to redesign the methodology. The findings page recognises all four possible H1 outcomes.

These are improvements.

Remaining concerns:

- The methodology session is appended to a session whose original title and branch metadata concern the literature review.
- The advisor's identity, version and complete advice should be preserved where available.
- The phrase that humans act only as observers remains potentially misleading without the protocol's qualifications concerning their steering role.
- The self-measurement table records all lines as AI-written without numerical line counts or a finalized measurement procedure. It should not be presented as precise quantitative contribution measurement.
- The current critic cannot independently authenticate who initiated this conversation or how its output will be transferred.

**Suggested fix:** Preserve the exact reviewed commit, model identifiers, advisor outputs and original critique export. Keep the experimental authorship layer distinct from the scientific evidence.

No deliberate misrepresentation was established in these files.

## Derivations checked

I independently re-derived the mathematical expressions in the model page at commit `86bec8e`. The central issue is not algebraic correctness but the assumptions required to connect those equations to the proposed observations. <Cite ref="turn528527view0"/>

### A. Idea-production function (§1.1)

The starting model is:

\[
\frac{dC}{dt}=\delta C^\phi L^\lambda K^\mu.
\]

This is an assumed production function, not a result derived from the ISH hypothesis.

Its applicability requires:

- \(C>0\), \(L>0\), \(K>0\).
- \(\delta>0\).
- Constant structural parameters over the analysed regime.
- A scalar capability measure that meaningfully represents research-relevant capability.
- Multiplicative separability of existing capability, research labour and compute.
- No independently varying omitted productivity factor.
- A sufficiently continuous latent capability process, despite discrete model releases.

Positive responses to labour and compute additionally require \(\lambda>0\) and \(\mu>0\).

The interpretation of \(\phi<1\) requires care.

At fixed research inputs, proportional capability growth is:

\[
\frac{\dot C}{C}
=\delta C^{\phi-1}L^\lambda K^\mu.
\]

This decreases with \(C\) when \(\phi<1\).

However, if \(0<\phi<1\), absolute capability additions \(\dot C\) still increase with \(C\). The diminishing returns concern proportional progress, not necessarily absolute idea production.

**Result:** Valid assumed model; empirical applicability unestablished.

### B. Effective research labour (§1.2)

Suppose total effective labour consists of human and AI inputs measured in compatible units:

\[
L=H+A.
\]

Define:

\[
S=\frac{A}{H+A}.
\]

Then:

\[
1-S=\frac{H}{L},
\]

and therefore:

\[
\boxed{L=\frac{H}{1-S}}.
\]

The algebra is correct.

But it requires \(S\) to be the share of additive effective labour supplied by AI. A generic weighted share of research tasks or contribution does not necessarily satisfy this definition.

If \(H\) is measured as the number of human research staff, additional assumptions are required concerning:

- Hours worked per researcher.
- Human research productivity.
- Task quality and difficulty.
- Supervision costs.
- Coordination costs.
- Substitutability of human and AI labour.
- The effective output of AI work.

Negligible AI marginal cost is not required for the algebraic identity. It is part of the economic interpretation that AI-supplied tasks can expand without creating a comparable additional bottleneck.

There is also a possible accounting problem: if AI contribution is already represented in \(L\), and inference compute is included in \(K\), the production function must clarify how overlapping input effects are handled.

**Result:** Algebra correct; compatibility with the registered measurement of \(S\) is unestablished.

### C. Transformation of S and equation (1)

Define:

\[
Z=\ln\left(\frac1{1-S}\right)
=-\ln(1-S).
\]

Then:

\[
e^Z=\frac1{1-S},
\]

so:

\[
L=He^Z.
\]

Substitute into the production function:

\[
\dot C=\delta C^\phi H^\lambda
e^{\lambda Z}K^\mu.
\]

Define the instantaneous proportional growth rate:

\[
r=\frac{d\ln C}{dt}
=\frac{\dot C}{C}.
\]

Therefore:

\[
r=\delta C^{\phi-1}H^\lambda
e^{\lambda Z}K^\mu.
\]

Taking natural logarithms:

\[
\boxed{
\ln r=\ln\delta+
(\phi-1)\ln C+
\lambda\ln H+
\lambda Z+
\mu\ln K
}
\]

This reproduces equation (1).

The logarithmic expression requires \(r>0\). The production function already imposes this under positive inputs and positive \(\delta\), meaning that actual capability decline is outside the baseline structural model.

**Result:** Correct.

### D. Dynamic growth equation (2)

Differentiate equation (1):

\[
\frac{d\ln r}{dt}
=
(\phi-1)\frac{d\ln C}{dt}
+\lambda\frac{d\ln H}{dt}
+\lambda\frac{dZ}{dt}
+\mu\frac{d\ln K}{dt}.
\]

Define:

\[
g_H=\frac{\dot H}{H},
\qquad
g_K=\frac{\dot K}{K}.
\]

Substitute \(\dot{\ln C}=r\):

\[
\boxed{
\frac{d\ln r}{dt}
=-(1-\phi)r+
\lambda\dot Z+
\lambda g_H+
\mu g_K
}
\]

This reproduces equation (2).

The derivation additionally assumes constant \(\delta,\phi,\lambda,\mu\). If research productivity varies independently over time, a term such as \(\dot{\ln\delta}\) enters the expression.

Time-varying structural parameters would introduce further terms.

**Result:** Correct under constant parameters and differentiable positive inputs.

### E. Balanced growth rate, equation (3)

Define:

\[
a=1-\phi
\]

and:

\[
B(t)=\lambda\dot Z+
\lambda g_H+\mu g_K.
\]

Equation (2) becomes:

\[
\frac{\dot r}{r}=B(t)-ar.
\]

Equivalently:

\[
\dot r=r[B(t)-ar].
\]

Suppose \(B(t)=B\) is constant.

An interior equilibrium satisfies:

\[
0=B-ar^*.
\]

Thus:

\[
\boxed{
r^*=\frac{B}{a}
=\frac{\lambda\dot Z+\lambda g_H+\mu g_K}
{1-\phi}
}
\]

This reproduces equation (3).

For a positive stable interior equilibrium, the model requires:

\[
\phi<1,\qquad B>0,\qquad r(0)>0.
\]

The derivative of the growth-rate dynamics at the equilibrium is:

\[
\left.\frac{d\dot r}{dr}\right|_{r=r^*}
=B-2ar^*=-B<0.
\]

The equilibrium is consequently stable.

For constant positive \(B\), the exact solution is:

\[
\boxed{
r(t)=
\frac{r^*}
{1+\left(\frac{r^*}{r(0)}-1\right)e^{-Bt}}
}
\]

The figure illustrates the distinction between an instantaneous adjustment and the model's actual growth dynamics.

{@body const [rise,setRise]=DIL.useState(0.4)}
{@body const r0=Math.log(2)/(5/12)}
{@body const a=0.3*1.3/r0}
{@body const lam=0.3}
{@body const B=0.39+lam*rise}
{@body const eq=B/a}
{@body const traj=Array.from({length:101},(_,i)=>{const t=i*0.05;return {t,r:eq/(1+(eq/r0-1)*Math.exp(-B*t))}})}
<card gap={3}>
  <title size="md">Adjustment towards balanced growth</title>
  <caption>Illustrative exact solution under the paper's calibration, with a sustained constant increase in Z beginning at year zero.</caption>
  <grid columns={2}>
    <grid-item>
      <caption>Initial growth rate</caption>
      <title size="xl" tabularNums={true}>{r0.toFixed(2)}</title>
      <caption>Annual log capability</caption>
    </grid-item>
    <grid-item>
      <caption>New balanced growth rate</caption>
      <title size="xl" color="success" tabularNums={true}>{eq.toFixed(2)}</title>
      <caption>Annual log capability</caption>
    </grid-item>
  </grid>
  <svg viewBox="0 0 340 220" width="100%">
    {#each [0,1,2,3,4] as v}
      <line x1="36" x2="325" y1={184-v*39} y2={184-v*39} stroke="currentColor" opacity=".12"/>
      <text x="27" y={188-v*39} fontSize="10" textAnchor="end" fill="currentColor">{v}</text>
    {/each}
    {#each [0,1,2,3,4,5] as v}
      <text x={36+v*57.8} y="202" fill="currentColor" textAnchor="middle" fontSize="10">{v}</text>
    {/each}
    <path d="M36 22 V184 H325" stroke="currentColor" opacity=".5" fill="none"/>
    <line x1="36" x2="325" y1={184-eq*39} y2={184-eq*39} stroke="#16a34a" strokeWidth="1.5" strokeDasharray="5 4"/>
    <line x1="36" x2="325" y1={184-r0*39} y2={184-r0*39} stroke="#64748b" strokeDasharray="3 4"/>
    <path d={traj.map((p,i)=>`${i===0?"M":"L"}${36+p.t*57.8} ${184-p.r*39}`).join(" ")} stroke="#2563eb" strokeWidth="2.5" fill="none"/>
    <circle cx="325" cy={184-traj[100].r*39} r="4" fill="#2563eb"/>
    <text x="180" y="218" fill="currentColor" fontSize="10" textAnchor="middle">Years</text>
  </svg>
  <row wrap="wrap" align="center" gap={3}>
    <row align="center" gap={1}><box background="#2563eb" size="9px" radius="full"/><caption>Actual growth rate</caption></row>
    <row align="center" gap={1}><box background="#16a34a" size="9px" radius="full"/><caption>Balanced rate</caption></row>
  </row>
  <divider/>
  <row align="center">
    <label>Sustained annual rise in Z</label>
    <spacer/>
    **{rise.toFixed(2)}**
  </row>
  <slider min={0} max={1.5} step={0.05} value={rise} onChange={setRise}/>
  <caption>Growth rate after one year: {traj[20].r.toFixed(2)}. After five years: {traj[100].r.toFixed(2)}.</caption>
</card>

If \(B=0\), there is no positive balanced growth rate. Instead:

\[
r(t)=\frac{r(0)}{1+ar(0)t},
\]

which approaches zero.

If \(B<0\), the formal expression for \(r^*\) is negative and is not an admissible positive-growth equilibrium.

If \(B(t)\) varies over time, equation (3) defines an instantaneous stationary target, not generally the actual growth rate.

**Result:** Correct equilibrium derivation. Its use as an annual observational regression requires assumptions that are not satisfied automatically.

### F. Does the rate of rise of S rather than its level drive growth?

The exact dynamic equation depends on:

\[
\dot Z=\frac{\dot S}{1-S}.
\]

Consequently:

\[
r^*=
\frac{\lambda}{1-\phi}
\frac{\dot S}{1-S}
+
\frac{\lambda g_H+\mu g_K}{1-\phi}.
\]

This reveals an important qualification to the central claim:

**The balanced growth rate depends on the proportional rate at which the remaining human share decreases, not simply on the percentage-point rate at which S increases.**

For the same \(\dot S\), a higher level of \(S\) produces a larger \(\dot Z\).

For example, assuming \(\theta=0.5\) and an instantaneous annual increase of five percentage points:

| Current S | \(\dot Z\) | Contribution to balanced growth |
|---:|---:|---:|
| 20% | 0.0625 | 0.0313 |
| 50% | 0.1000 | 0.0500 |
| 80% | 0.2500 | 0.1250 |
| 90% | 0.5000 | 0.2500 |

The distinction is therefore between the level of transformed automation \(Z\) and its rate of change.

It is not a general claim that the level of \(S\) is irrelevant.

For a one-off increase in \(Z\) by \(\Delta Z\), holding capability and other inputs fixed at that instant:

\[
\frac{r_{\mathrm{after}}}{r_{\mathrm{before}}}
=e^{\lambda\Delta Z}.
\]

If the post-change input-growth rates subsequently return to their previous constant values, the growth rate converges towards its original balanced value.

The capability trajectory, however, remains at a higher level.

Under identical constant-growth paths for other inputs, the asymptotic capability-level ratio is:

\[
\boxed{
\frac{C_{\mathrm{high}\ S}}
{C_{\mathrm{low}\ S}}
=e^{\theta\Delta Z}
}
\]

or:

\[
\frac{C_{\mathrm{high}\ S}}
{C_{\mathrm{low}\ S}}
=
\left(
\frac{1-S_{\mathrm{low}}}
{1-S_{\mathrm{high}}}
\right)^\theta.
\]

This supports the author's distinction between a permanent capability-level effect and a temporary growth-rate effect.

However, it requires:

- Diminishing returns, \(\phi<1\).
- Positive labour returns for the stated direction.
- The same subsequent trajectories of other inputs.
- A valid effective-labour production function.
- Sufficient time for adjustment.
- No change in structural parameters following automation.

A constant positive \(\dot Z\) also cannot continue indefinitely inside the registered domain \(S\leq0.95\). It eventually leaves the model's permitted observational regime.

**Result:** The core theoretical claim is correct in a qualified balanced-growth sense. The verbal claim requires greater precision, and the proposed regression does not automatically recover the theoretical relationship.

### G. Generation intervals and interval ratios (§1.4)

Let successive generation thresholds satisfy:

\[
C_{n+1}=gC_n,\qquad g>1.
\]

For continuous, monotonically increasing capability:

\[
\int_{t_n}^{t_{n+1}}r(t)\,dt
=\ln g.
\]

Define the interval-average growth rate:

\[
\bar r_n=
\frac1{T_n}
\int_{t_n}^{t_{n+1}}r(t)\,dt.
\]

Then:

\[
\boxed{T_n=\frac{\ln g}{\bar r_n}}
\]

is exact.

Consequently:

\[
q_n=\frac{T_{n+1}}{T_n}
=\frac{\bar r_n}{\bar r_{n+1}},
\]

so:

\[
\boxed{
\ln q_n
=-(\ln\bar r_{n+1}-\ln\bar r_n)
}
\]

is also exact when using interval-average growth rates.

The author's approximation is correct when \(r_n\) represents a suitable approximately constant instantaneous growth rate.

The relationship becomes less direct for discrete model releases, noisy threshold crossings and public release delays.

The further statement that sustained shrinking requires increasing \(\dot Z\), \(g_H\) or \(g_K\) is correct for a succession of rising balanced-growth rates, but too strong as a general finite-period statement.

A constant positive \(B\) can produce continuously rising actual \(r(t)\) during convergence from below equilibrium, without any further increase in the input-growth rates.

**Result:** Interval equations correct. The interpretation must distinguish transitional acceleration from changes in balanced growth.

### H. Earlier power-law model (§1.5)

Assume:

\[
L=cC^\eta
\]

with constant \(c>0\), constant \(K\), and constant structural parameters.

Substitution yields:

\[
\dot C=\delta c^\lambda K^\mu
C^{\phi+\eta\lambda}.
\]

Define:

\[
k=\delta c^\lambda K^\mu>0,
\qquad
\alpha=\phi+\eta\lambda.
\]

Then:

\[
\boxed{\dot C=kC^\alpha}
\]

as claimed.

For \(\alpha\neq1\):

\[
T_n=
\int_{C_n}^{gC_n}\frac{dC}{kC^\alpha}
=
\frac{C_n^{1-\alpha}
(g^{1-\alpha}-1)}
{k(1-\alpha)}.
\]

The following interval is therefore:

\[
T_{n+1}=g^{1-\alpha}T_n.
\]

Hence:

\[
\boxed{q_n=g^{1-\alpha}}.
\]

For \(\alpha=1\):

\[
T_n=\frac{\ln g}{k},
\]

and \(q_n=1\).

The previous equivalence also follows:

\[
\alpha>1
\iff
\eta\lambda>1-\phi.
\]

For \(\phi<1\):

\[
\boxed{
\alpha>1
\iff
\eta\frac{\lambda}{1-\phi}>1
}
\]

The regime table is algebraically correct.

For \(\alpha>1\), the unconstrained model actually predicts a finite-time divergence:

\[
t_{\mathrm{singularity}}
=
\frac{C_0^{1-\alpha}}{k(\alpha-1)}.
\]

Calling this super-exponential growth is broadly correct but less precise than noting the finite-time singularity and its dependence on restrictive assumptions.

One minor wording issue: the model says labour grows in proportion to capability while using a general elasticity \(\eta\). Strict proportionality is the particular case \(\eta=1\).

**Result:** Correct.

### I. Structural estimand and equal coefficients on labour growth

The equilibrium formula gives:

\[
\frac{\partial r^*}{\partial\dot Z}
=
\frac{\partial r^*}{\partial g_H}
=
\frac{\lambda}{1-\phi}.
\]

Thus the author's proposed equality of the two structural coefficients follows from the model.

Nevertheless, unequal empirical regression coefficients could arise from:

- Different measurement errors.
- Different adjustment lags.
- Omitted confounders.
- Heterogeneous developers.
- Incorrect measurement of human effective labour.
- Endogeneity.
- Failure to reach balanced growth.

A coefficient difference would therefore not uniquely identify failure of the labour-production identity. Equally, observing approximately equal coefficients would not independently establish its validity.

**Result:** Structural equality correct; proposed empirical test is not diagnostic of that assumption alone.

### Mathematical audit summary

| Expression or claim | Result |
|---|---|
| Idea-production function | Assumed, not established |
| Effective labour \(L=H/(1-S)\) | Conditionally valid |
| Transformation of S | Correct |
| Equation (1) | Correct |
| Equation (2) | Correct |
| Balanced growth equation (3) | Correct with equilibrium conditions |
| Stable adjustment for \(\phi<1\) | Correct when the positive equilibrium exists |
| Higher S affects capability level | Conditionally correct |
| Rise in Z affects balanced growth | Correct |
| Level of S generally irrelevant | Overstated |
| Generation-interval relationship | Correct for continuous threshold crossings |
| Earlier power-law special case | Correct |
| Constant interval ratio | Correct |
| Structural coefficient θ | Correct |
| Annual OLS recovers structural θ | Not established |
| Level regression appropriate for \(\phi>1\) | Incorrect as specified |

**Overall mathematical assessment:** The central theoretical contribution of this PR is legitimate as a conditional model. The empirical identification of its parameters remains the principal defect.

## Simulation checked

### Execution and reproducibility disclosure

**Python executed: Yes — partial independent reproduction.**

I retrieved the original source code through web access and examined its implementation. Direct downloading into the Python execution environment failed because the environment could not resolve the GitHub raw-content hostname.

I therefore reconstructed the simulation's computational functions from the retrieved source and ran selected scenarios using NumPy and SciPy, the registered seed `20261220` and 500 replications per scenario.

Five scenarios completed successfully. A sixth additional scenario did not finish before the execution limit.

I did not execute a byte-for-byte downloaded copy of the complete original script or regenerate all 48 scenario rows. Consequently, this is a partial numerical reproduction, not complete executable-artifact verification.

The reconstructed code preserves the original random-number generation, developer trajectories, release selection, measurement noise, regression calculations and primary decision rules for the scenarios tested.

### A. Comparison with committed results

The following values are from my independent execution. Percentages are calculated from the exact simulation counts rather than rounded to integers.

| Noise | Developers | True λ | Supported | Contradicted | Inconclusive | Not estimable |
|---|---:|---:|---:|---:|---:|---:|
| Current | 3 | 0.60 | 1.6% | 1.4% | 35.0% | 62.0% |
| Precise S | 3 | 0.60 | 2.6% | 0.4% | 33.4% | 63.6% |
| Precise | 3 | 0.60 | 9.2% | 0.2% | 46.6% | 44.0% |
| Precise | 10 | 0.60 | 61.4% | 0% | 38.6% | 0% |
| Precise | 10 | 0 | 3.2% | 10.8% | 86.0% | 0% |

All five reproduced primary-outcome distributions match the committed results after rounding.

The mean estimates also agree:

| Noise | Developers | True θ | Reproduced mean | Committed mean |
|---|---:|---:|---:|---:|
| Current | 3 | 2.56 | 0.1318 | 0.13 |
| Precise S | 3 | 2.56 | 2.5036 | 2.50 |
| Precise | 3 | 2.56 | 2.9386 | 2.94 |
| Precise | 10 | 2.56 | 2.6613 | 2.66 |
| Precise | 10 | 0 | −0.0029 | −0.00 |

The reproduced growth ratios and capability-doubling counts likewise match the published rounded values.

**Reproducibility assessment:** I found no numerical discrepancy in the scenarios successfully reproduced. The committed table appears consistent with the implemented simulation. <Cite refs={["turn528527view2","turn380767view2","turn380767view3","turn616812view4"]}/>

This does not resolve the mismatch between the simulation and the registered methodology.

### B. Independent test of the missing data gate

I additionally evaluated the consequences of the data-gate discrepancy identified in finding 3.

For each simulated dataset, I counted developers with at least three eligible windows after the existing frontier, positive-growth and \(S\)-cap exclusions.

I then required at least two such developers before accepting the original regression's result.

This is deliberately a minimal additional gate. I did not remove observations from other developers, require the qualifying windows to be consecutive or implement the precision-rule correction. A stricter reading of the registered gate could reduce availability further.

<card gap={3}>
  <title size="md">Non-estimability before and after the additional gate</title>
  <caption>Independent execution, 500 replications per scenario; strongest simulated effect</caption>
  <row align="center" wrap="wrap" gap={4}>
    <row align="center" gap={1}><box background="#94a3b8" size="10px" radius="sm"/><caption>Original implementation</caption></row>
    <row align="center" gap={1}><box background="#d97706" size="10px" radius="sm"/><caption>With minimum developer gate</caption></row>
  </row>
  {#each [{name:"Current noise · 3 developers",before:62,after:80.8},{name:"Precise S · 3 developers",before:63.6,after:79.8},{name:"Precise · 3 developers",before:44,after:72},{name:"Precise · 10 developers",before:0,after:8.6}] as item}
    <box gap={1}>
      **{item.name}**
      <row align="center" gap={2}>
        <box flex={1}><box height={16} background="#94a3b8" radius="sm" width={`${item.before}%`}/></box>
        <box width="46px"><text textAlign="end" size="sm" tabularNums={true}>{item.before}%</text></box>
      </row>
      <row align="center" gap={2}>
        <box flex={1}><box height={16} background="#d97706" radius="sm" width={`${item.after}%`}/></box>
        <box width="46px"><text textAlign="end" size="sm" tabularNums={true}>{item.after}%</text></box>
      </row>
    </box>
  {/each}
</card>

The consequences for the support probabilities are:

| Scenario | Original support | With additional gate |
|---|---:|---:|
| Current, 3 developers | 1.6% | 1.0% |
| Precise S, 3 developers | 2.6% | 1.2% |
| Precise, 3 developers | 9.2% | 6.0% |
| Precise, 10 developers | 61.4% | 58.0% |

For the three-developer, precise-measurement scenario, imposing even this minimal additional requirement increases the non-estimability probability from 44% to 72%.

This is direct computational evidence that the missing gate materially changes the operating characteristics of the proposed study.

It is not merely a hypothetical objection based on reading the code.

### C. Complete implementation comparison

| Registered feature | Simulation implementation | Assessment |
|---|---|---|
| Full capability-growth dynamics | Weekly numerical integration | Matches assumed model |
| Four annual windows after cutoff | Windows covering years 1–5 | Matches |
| Frontier selection | Running maximum of measured C | Broadly matches |
| Minimum three frontier releases per window | Implemented | Matches |
| Drop nonpositive slopes | Implemented | Matches |
| S ≤ 0.95 at boundaries | Implemented | Matches |
| Change in Z | Calculated from boundary observations | Matches simplified measurement |
| Change in log compute | Calculated from boundary observations | Matches simplified measurement |
| Developer fixed effects | Implemented through dummy variables | Matches |
| 95% t-intervals | Conventional OLS inference | Matches formula; validity unestablished |
| Minimum two qualifying developers | Not implemented | Fails |
| Three eligible windows per qualifying developer | Not implemented | Fails |
| Consecutive measurement eligibility | Complete data assumed | Not tested |
| Final precision-based contradiction rule | Not implemented | Fails |
| Recent quarterly S measurement rule | Instantaneous measurements used | Approximation |
| Prospective publication and development rules | Not modelled | Not tested |
| Benchmark linking and changes | Not modelled | Not tested |
| Q1 trend analysis | Not implemented | Missing |
| Human researcher sensitivity | Not implemented | Missing |
| Vendor-specific sensitivity analyses | Not implemented | Missing |
| Lagged-S sensitivity | Not implemented | Missing |
| Single final H1 analysis | Implemented | Matches |
| Rejected two-look comparison | Implemented | Diagnostic only |
| Interval description | Separate midpoint measurements | Does not match annual data availability |

Not every registered sensitivity analysis must necessarily appear in the primary power simulation. However, the complete confirmatory gate and decision procedure must.

### D. Calibration and numerical integration

The code computes:

\[
R_0=\frac{\ln2}{5/12}\approx1.66355,
\]

\[
\phi=1-\frac{0.3(1.3)}{R_0}
\approx0.76556.
\]

The corresponding structural coefficients are:

| λ | θ |
|---:|---:|
| 0 | 0 |
| 0.15 | 0.640 |
| 0.30 | 1.280 |
| 0.60 | 2.559 |

These match the reported values.

Weekly forward-Euler integration is reasonable as a first numerical approximation under these relatively smooth trajectories. Nevertheless, the repository should include a timestep-convergence check, especially for alternative parameter regimes involving much faster growth.

A useful reference for this check is the exact transformation:

\[
Y=C^{1-\phi}.
\]

Differentiating gives:

\[
\dot Y=(1-\phi)\delta L^\lambda K^\mu.
\]

For \(\phi\neq1\), therefore:

\[
C(t)^{1-\phi}
=
C(0)^{1-\phi}
+
(1-\phi)\delta
\int_0^t L(u)^\lambda K(u)^\mu\,du.
\]

This provides an independent numerical integration reference without relying on the original iterative log-capability update.

I did not perform a full timestep-convergence experiment in this review.

### E. Error rates

The reproduced precise-measurement, ten-developer null scenario produced:

\[
16/500=3.2\%
\]

supported outcomes when the true structural coefficient was zero.

The Monte Carlo standard error of this estimated probability is approximately:

\[
\sqrt{\frac{0.032(1-0.032)}{500}}
\approx0.0079.
\]

Thus, sampling variability alone is substantial relative to a nominal 2.5% error probability.

Five hundred replications are adequate for a preliminary assessment of gross power differences, but not for confidently establishing small differences in tail error probabilities.

More importantly, the simulations evaluate the zero-effect null but not the complete null region below the SESOI.

The true simulated structural values are:

\[
0,\quad0.64,\quad1.28,\quad2.56.
\]

There is no registered scenario with a positive effect immediately below the threshold of 0.5.

That is exactly where the supported-decision rule has a serious error-control problem.

**A successful simulation at zero does not validate the composite null hypothesis.**

### F. Which published conclusions are supported?

| Published conclusion | Assessment |
|---|---|
| Current-noise scenarios rarely support H1 | Supported by simulation |
| Current-noise estimates often show severe attenuation | Supported within the simulated error model |
| Attenuation necessarily protects against false support | Not established |
| Three developers provide inadequate power | Supported, and reinforced by my additional gate test |
| Ten developers with very precise measurements detect a strong effect about 60% of the time | Reproduced under the implemented simulation |
| S precision alone solves the principal feasibility problem | Not supported |
| The level-form regression performs poorly under simulated diminishing returns | Supported for that specification |
| Interval-based tests generally cannot work | Not established |
| A single confirmatory look is preferable to the proposed repeated-look design | Reasonable |
| The simulation implements the registered procedure exactly | False |
| The reported results establish the power of the final registered procedure | False |
| Inconclusive or non-identifiable outcomes are likely with public data | Reasonable expectation, conditional on the assumptions |

### G. What is required before locking

The final simulation should be capable of distinguishing at least three kinds of failure:

1. **Data availability failure:** eligible public observations cannot be obtained.
2. **Statistical power failure:** the data exist but cannot distinguish relevant effect sizes.
3. **Measurement or model failure:** the estimated coefficient does not recover the quantity it is intended to represent.

These are scientifically different outcomes.

At present, the simulation does not sufficiently distinguish them.

The registered study should not be described as defining precisely what data would settle H1 until the estimand, measurement protocol, complete gate and inference procedure have been reconciled.

## Points of agreement

The following aspects of the PR are sound or represent genuine progress.

**1. Including S in the mathematical model.** The previous model could not test the central independent variable of ISH. The new model addresses that omission explicitly.

**2. Distinguishing growth from acceleration.** The author correctly recognises that a permanently higher exponential growth rate does not imply indefinitely shrinking generation intervals.

**3. Diminishing returns as an alternative to explosive growth.** Examining a semi-endogenous growth model provides a useful counterweight to an unconditional intelligence-explosion narrative.

**4. Transparent acknowledgement of structural assumptions.** The author explicitly identifies the effective-labour relationship as an assumption and acknowledges that it becomes implausible near full automation.

**5. Restricting causal claims.** The principal hypothesis is now explicitly associational. This is a substantial improvement, although the interpretation requires the further corrections described above.

**6. Rejecting invalid S proxies.** Code share, agent runtime and automation-capability ratings are no longer treated as direct measures of research contribution.

**7. Recognising measurement constraints.** The simulation appropriately demonstrates that large true effects may remain undetectable under plausible measurement difficulties.

**8. Reporting inconclusive outcomes.** The author does not treat every failure to support the hypothesis as evidence against it.

**9. Recognising non-identifiability.** A lack of appropriate public data is treated as a result concerning the evidence base rather than a falsification of the underlying theory.

**10. Prospective data collection.** The six cutoff rules improve substantially upon a simple publication-date restriction.

**11. A single confirmatory endpoint.** Fixing the final analysis at five years reduces ordinary optional stopping.

**12. Sensitivity analyses not overriding the primary result.** The design explicitly prevents alternative analyses from automatically replacing the main decision.

**13. Vendor-neutral exclusion analyses.** Applying leave-one-developer-out checks to all firms rather than only Anthropic or OpenAI is appropriate.

**14. Transparent revision history.** The session log records methodological mistakes, advisor criticisms and withdrawn simulation claims.

**15. Separating project authorship from intelligence succession.** The repository no longer presents the AI-authored research project itself as empirical evidence of successor-development acceleration.

**16. Explicit pre-lock requirements.** The unfinished Q1 simulation, benchmark selection, data schema and analysis code are acknowledged in the pre-registration. These should remain mandatory requirements.

### Review scope and limitations

I inspected the PR's changed-file inventory and retrieved the ten changed files at the identified revision.

| Changed file | Review status |
|---|---|
| `00-preregistration/hypothesis.md` | Methodological and statistical review |
| `02-model/README.md` | Mathematical re-derivation and review |
| `02-model/power_simulation.py` | Code inspection and partial computational reproduction |
| `02-model/power_results.md` | Numerical comparison and interpretation |
| `05-critique/CRITIC_BRIEF.md` | Workflow and provenance review |
| `06-findings/README.md` | Outcome consistency review |
| `README.md` | Research framing review |
| `logs/human-interventions.md` | Governance review |
| `logs/self-measurement.md` | Measurement and scope review |
| `logs/sessions/2026-12-20-session-003.md` | Methodological history review |

I also consulted `PROTOCOL.md`, the merged literature review, particularly §7, and the two earlier GPT-6.2 critiques.

The web retrieval interface returned portions of some longer historical documents rather than guaranteeing a complete line-by-line reading of every earlier critique and response file. I therefore do not claim a complete archival audit of `05-critique/` or an independent re-verification of every external publication cited in the literature review.

My principal sources for this methodological review were the following repository documents:

- [Research protocol](https://raw.githubusercontent.com/artechio/intelligence-succession-hypothesis/main/PROTOCOL.md)
- [Merged literature review](https://raw.githubusercontent.com/artechio/intelligence-succession-hypothesis/main/01-literature/review.md)
- [Earlier critique](https://raw.githubusercontent.com/artechio/intelligence-succession-hypothesis/main/05-critique/literature-review-v0.1-gpt-6.2-2026-12-20.md)
- [Earlier re-review](https://raw.githubusercontent.com/artechio/intelligence-succession-hypothesis/main/05-critique/literature-review-v0.2-gpt-6.2-2026-12-20-rereview.md)
- [Pre-registration at reviewed revision](https://raw.githubusercontent.com/artechio/intelligence-succession-hypothesis/86bec8e/00-preregistration/hypothesis.md)
- [Mathematical model at reviewed revision](https://raw.githubusercontent.com/artechio/intelligence-succession-hypothesis/86bec8e/02-model/README.md)
- [Simulation source at reviewed revision](https://raw.githubusercontent.com/artechio/intelligence-succession-hypothesis/86bec8e/02-model/power_simulation.py)
- [Simulation results at reviewed revision](https://raw.githubusercontent.com/artechio/intelligence-succession-hypothesis/86bec8e/02-model/power_results.md)
- [Session log at reviewed revision](https://raw.githubusercontent.com/artechio/intelligence-succession-hypothesis/86bec8e/logs/sessions/2026-12-20-session-003.md)

I independently selected the minimal developer-gate experiment as a diagnostic extension to the author's simulation. It should not be mistaken for an author-approved revised design.

### Final assessment

This review identifies **32 findings: five critical, 23 major and four minor**, with finding 17 potentially becoming major depending on implementation.

The five critical findings concern:

- The mismatch between the structural and statistical estimands.
- The inadequate operational definition of S.
- The omitted simulation data gate.
- The inability of the supported decision to establish the SESOI.
- The resulting inconsistency between the scientific claim and its confirmatory test, principally expressed through the estimand and decision-rule defects.

The most important distinction for the next revision is that **a mathematically valid theoretical model, a reproducible simulation and a valid empirical test are three separate achievements.**

Version 0.3 largely achieves the first, and the selected numerical reproductions provide meaningful confidence in the second. It has not yet achieved the third.

The project's willingness to anticipate an inconclusive outcome is scientifically appropriate. However, an experiment that has little power and an experiment whose estimand is not identified are not equivalent. The former can be worth conducting; the latter requires methodological correction.

**Final verdict: request major changes. Do not lock the pre-registration at the reviewed revision.**