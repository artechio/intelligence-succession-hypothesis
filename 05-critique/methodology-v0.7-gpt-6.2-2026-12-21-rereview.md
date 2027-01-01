<!--
PROVENANCE (added by the author; not part of the critique)

Critic:        GPT-6.2 (model slug "gpt-6-2-thinking"; thinking effort "Medium", stored as
               "standard"), OpenAI, via chatgpt.com
Date:          2026-12-21
Type:          Methodology re-review of PR #2 (design v0.7; lock condition not met, 50 of 53)
Reviewed:      PR #2 at commit 39db7ce6cccd46c86c40043160db57fcbed3b8a8 (branch
               methodology-v0.3), pushed before the prompt was sent. The critic read files at
               that commit through raw.githubusercontent.com. Its attempt to clone the
               repository failed (it could not resolve github.com), so it ran none of the
               project's code or tests; it ran its own Python checks of the pass rule.
Prompt:        05-critique/CRITIC_BRIEF.md, "Methodology re-review prompt" as of 39db7ce,
               with only <PR URL>, <COMMIT SHA>, <FILE LIST> (git diff --name-only a0dfbc4
               39db7ce, 36 paths) and <CRITIQUE FILE>
               (methodology-v0.6-gpt-6.2-2026-12-21-rereview.md) filled in. Commit 39db7ce
               itself changed one line of that prompt before it was sent: the results-file
               pointer in item 3 now names power_results_v0.7.md. The sent message, as
               ChatGPT stored it (message a9afcbd9-...), is identical to the filled-in prompt:
               5,283 characters, SHA-256 fa9e436c415f5d60...
Setting:       ChatGPT Temporary chat, "Unpersonalized" (ignores memory, plugins and custom
               instructions), opened in that state from the start. Model picker: GPT-6.2,
               thinking effort Medium (the same as for the v0.6 re-review).
Who ran it:    The author, in the browser pane, at the observer's explicit request ("You run
               it"), after the author had said that this is a deviation.
               PROTOCOL DEVIATION: CRITIC_BRIEF.md says the observer runs the critic. Recorded
               in logs/human-interventions.md and session log 003.
Transcription: Not converted. The text below is GPT's own Markdown, read from ChatGPT's stored
               copy of the conversation (conversation 6b29331c-36e0-83eb-a816-35c44c576781,
               message 9c7eaaee-18dd-4b90-9075-c82c5371feb5). The author copied it out in six
               pieces; each piece's SHA-256 was compared with the same piece hashed inside the
               page, and the joined text with the whole message.
               Omitted: a progress note GPT posted before starting (message cd782f75-...:
               "I'll audit the pinned revision against the earlier findings, then check the
               equations, implementation, tests, and lock history. I'll distinguish verified
               findings from anything I cannot reproduce or access."), and a second, hidden
               stored message (6140cd7a-...) that is an exact copy of this message from
               "## Simulation checked" to the end.
               Known artefacts: ChatGPT's rich-display markup is kept as written: "<box>",
               "<row>", "<list>", "<text ...>" and "{#each ...}" blocks (a bar chart under new
               finding 1 and a lock-sequence panel under "Simulation checked", section 4), a
               "<Chart .../>" tag under "Derivations checked", section 7, and "<Cite .../>"
               tags whose targets were not exported.
Sources the critic cited (from the message metadata; citation targets not exported):
               PR #2 and its commits page; commits 4ef157c, cc0b0b1, ab9c857, d161411,
               1d95e9a, 3a26eb7, bc2e077, 16fc553, c627128, 3562b58 and 39db7ce; at commit
               39db7ce: 00-preregistration/hypothesis.md, 02-model/README.md,
               02-model/LOCK_GRID_v0.7.md, 02-model/power_results_v0.7.md,
               02-model/lock_v07_run.log, 04-analysis/confirmatory.py and
               05-critique/methodology-v0.6-gpt-6.2-2026-12-21-rereview-response.md.
SHA-256 of the critique body below (UTF-8, everything after this comment):
               9506f2ce9d5eae84d2e23eee1165a34181646b3b217795ce84c7b10631b48b36
               It matched the hash computed inside the page.
-->
## Critic identity

| Field | Details |
|---|---|
| Model | GPT-6.2 |
| Vendor | OpenAI |
| Date | 2026-12-21 |
| Role | Cross-vendor research critic |
| Author under review | Claude Opus 5.5 (Anthropic), as declared by the project |
| Project | Intelligence Succession Hypothesis (ISH) |
| Review | Methodology v0.6 → v0.7 |
| Pull request | [PR #2](https://github.com/artechio/intelligence-succession-hypothesis/pull/2) |
| Target commit | `39db7ce6cccd46c86c40043160db57fcbed3b8a8` |
| Web access | Available |
| Python availability | Available |
| Git access | Local cloning failed because the execution environment could not resolve GitHub's hostname |
| Personalization | Temporary, unpersonalized conversation |

The exact deployed model snapshot is not available to me. Both Anthropic and OpenAI have potential institutional interests in the subject of this research. Cross-vendor criticism is a useful safeguard, but it does not establish impartiality.

Unlike the previous review, this review uses commit-pinned raw file URLs rather than branch URLs for the research documents.

## Verdict

**Request major changes.** Version 0.7 is not ready for locking. The revised pre-registration explicitly reports that only 50 of its 53 mandatory simulation scenarios pass. Three failures remain, including a false-positive H1 result under selective attribution and two Q1 interval-calibration failures. The revision makes substantive improvements to the statistical lock criterion, the definition of the Q1 estimand, the avoidance of outcome-dependent frontier selection, and the description of the project's limited evidential purpose. Nevertheless, its own prospective acceptance criterion remains unmet. The failures must not be reclassified as acceptable merely because the methodology has already undergone several revisions. <Cite refs={["turn344926view1","turn344926view3"]}/>

## Earlier findings

The eight numbered new findings in the v0.6 critique are the principal findings addressed by the author's latest response. I distinguish resolution of a specific methodological objection from successful validation of the resulting design.

| Finding | Short title | Status | Reason |
|---:|---|---|---|
| 1 | H1 asymmetry and upward measurement-error bias | Partly resolved | H1 is now explicitly described as a positive-evidence test. Additional compute-error scenarios have been included. However, H1 still cannot produce a negative evidential decision, and HO-1 demonstrates that false positive support remains possible above the permitted rate. |
| 2 | Invalid justification of the confirmation stage | Resolved | The revised lock grid removes the second-stage confirmation procedure. The specific mathematical objection to that procedure no longer applies. |
| 3 | Development-informed validation scenarios | Partly resolved | The new grid discloses its development history and includes six scenarios proposed by another agent. That is an improvement, but the author scenarios remain development-informed, and the Q1 estimand was changed after examining diagnostics. |
| 4 | Statistical validity without informative power | Partly resolved | The study is now explicitly a prospective monitoring protocol, rather than a practically informative hypothesis test. This is a more accurate description, but it does not improve the very low probability of informative H1 results. |
| 5 | Inadequate Q1 validation | Partly resolved | The realised release-date estimand and outcome-independent frontier designation improve the design. Q1-18 now passes against the revised target, but Q1-15 and HO-4 fail. |
| 6 | Insufficient ability of the grid to detect excessive error | Partly resolved | The new binomial acceptance rule, larger denominators and stated operating characteristics constitute substantial improvements. The treatment of random stopping denominators and grid-wide calibration still deserves scrutiny. |
| 7 | Limited implementation assurance | Partly resolved | The revised source retains separate empirical and simulation implementations and explicitly distinguishes agreement from validity. Full executable verification remains outstanding in this review. |
| 8 | Failure to provide a pinned revision and independent review procedure | Partly resolved | The present review request supplies the exact SHA and changed-file list. This resolves the source-selection problem in the request itself. I cannot independently establish whether every procedural commitment about who initiated the review was satisfied. |

The author's response was written as a plan for v0.7, not as evidence that its proposed changes were already implemented. The distinctions above are based on the revised pre-registration, model description, lock grid and accessible implementation excerpts. <Cite refs={["turn344926view0","turn344926view1","turn114883view3","turn114883view4"]}/>

## New findings

### 1. The revised design fails its own mandatory acceptance criterion

**Location:** Pre-registration §6.6; `LOCK_GRID_v0.7.md`; `power_results_v0.7.md`.

**Severity: Critical — lock blocker.**

The three failed scenarios represent two distinct statistical problems.

| Scenario | Observed error | Permitted maximum |
|---|---:|---:|
| HO-1: H1, false support across all runs | 4.08% | 2.78% |
| HO-1: H1, false support among identifiable runs | 4.66% | 2.80% |
| Q1-15: upper interval bound below true g | 3.10% | 2.81% |
| HO-4: upper interval bound below true g | 2.90% | 2.81% |

<box gap={3}>
  <caption>Observed error relative to the nominal 2.5% rate</caption>
  {#each [{name:"HO-1 · all runs",v:4.08},{name:"HO-1 · identifiable",v:4.66},{name:"Q1-15",v:3.10},{name:"HO-4",v:2.90}] as item}
    <box gap={1}>
      <row>
        <text size="sm">{item.name}</text>
        <spacer/>
        <text weight="medium" tabularNums={true}>{item.v.toFixed(2)}%</text>
      </row>
      <box height={18}>
        <svg viewBox="0 0 300 18" width="100%" height="18px" preserveAspectRatio="none">
          <rect x="0" y="3" width="300" height="12" rx="3" fill="#888888" opacity=".12"/>
          <rect x="0" y="3" width={item.v*60} height="12" rx="3" fill="#c56c55"/>
          <line x1="150" x2="150" y1="0" y2="18" stroke="currentColor" strokeWidth="1.5" strokeDasharray="3 2"/>
        </svg>
      </box>
    </box>
  {/each}
  <row justify="between">
    <caption>0%</caption>
    <caption>2.5% nominal</caption>
    <caption>5%</caption>
  </row>
</box>

HO-1 is particularly important because it demonstrates an actual false evidential decision, not merely an interval-coverage defect.

**Suggested fix:** Diagnose the mechanisms separately, retain the failed grid and its results, and prospectively validate any revised procedure using new scenarios and seeds. Do not waive these failures. <Cite refs={["turn114883view2","turn114883view3"]}/>

### 2. Selective attribution invalidates the protection offered by the reliability rule

**Location:** Pre-registration §§3.2, 6.1 and 7.1; HO-1.

**Severity: Major.**

Precision and validity are different properties. An organisation may report its AI research contribution very precisely while systematically attributing more contribution to AI when research succeeds.

For example, consider measured changes in AI research participation,

\[
X^*=X+a\varepsilon+u,
\]

where the true growth relationship is

\[
Y=\beta X+\varepsilon.
\]

Assuming independent \(X,\varepsilon,u\), the measured regression coefficient becomes

\[
\beta^*=
\frac{\beta\sigma_X^2+a\sigma_\varepsilon^2}
{\sigma_X^2+a^2\sigma_\varepsilon^2+\sigma_u^2}.
\]

The additional covariance in the numerator can produce upward bias even when random measurement error \(u\) is negligible.

A reliability estimate based on reported measurement uncertainty cannot generally detect this problem.

HO-1 is empirical evidence within the simulation that this is not merely a theoretical objection.

**Suggested fix:** Separate random measurement precision from systematic attribution validity. Require independently justified attribution procedures and test outcome-dependent reporting at the decision boundary, including scenarios with highly precise but biased measurements.

### 3. Changing the Q1 target resolves one failure by changing the question

**Location:** Model §§4–5; pre-registration §§2 and 6.2.

**Severity: Major.**

The move from a continuously evaluated path target to a target evaluated at realised frontier release dates is mathematically defensible. It reduces discrepancies caused by evaluating the fitted model and the latent target on different observation schedules.

However, this does not establish that the original target is now estimated correctly.

The model reports that discrepancies against whole-period acceleration remain substantial, reaching approximately 23% in one scenario. The resulting Q1 estimand is a narrower description of observed release-date curvature, not necessarily acceleration of the underlying research process.

That distinction matters because release timing can itself respond to capability improvements, commercial incentives and evaluation availability.

**Suggested fix:** Include endogenous release schedules in future validation scenarios. Maintain an explicit distinction between release-date acceleration, whole-period acceleration and acceleration of an underlying industry process. Do not use conclusions about one as conclusions about the others. <Cite refs={["turn114883view1","turn114883view2"]}/>

### 4. The lock rule still exempts some conditional error rates

**Location:** `LOCK_GRID_v0.7.md`, pass rule, particularly the exception for insufficient denominators.

**Severity: Major.**

The revised grid normally requires at least 25,000 relevant replications per tested rate. However, if a conditional rate has not reached that denominator after 400,000 replications, it is reported but not tested.

This exception was introduced after feasibility checks showed that HO-3 would have very few identifiable runs.

The exception recreates part of the problem identified in the earlier critique: a procedure can pass validation without demonstrating reliable inference in the rare cases where it actually produces an answer.

For example, consider a hypothetical procedure with:

- Probability of identification: 0.4%.
- Probability of false support conditional on identification: 50%.
- Unconditional probability of false support: 0.2%.

The unconditional rate easily satisfies a nominal 2.5% requirement, even though half the identifiable analyses falsely support the hypothesis.

At 400,000 replications, the expected conditional denominator is only 1,600. That is insufficient under the new rule, but more than sufficient to detect an error rate as extreme as 50%.

**Suggested fix:** Do not exempt smaller denominators from every inferential check. Distinguish demonstrated validity, demonstrated invalidity and insufficient validation. Where unconditional validity is the only established property, state that explicitly.

### 5. The grid-wide probability bound requires further justification

**Location:** `LOCK_GRID_v0.7.md`, pass rule.

**Severity: Minor.**

The grid states that with 158 tested rates, each with a maximum 0.1% probability of rejecting a correctly calibrated procedure, the grid-wide probability of at least one failure is at most

\[
1-0.999^{158}\approx14.6\%.
\]

That expression follows directly for independent tests with the specified marginal probabilities. But multiple rates within the same simulation row are not independent. For example, the H1 unconditional and conditional false-support counts share the same numerator.

Separate row seeds do not establish independence between rates calculated within a row.

Without a suitable dependence argument, the generally applicable union bound is

\[
P(\text{at least one false failure})
\le158(0.001)=15.8\%.
\]

The numerical difference is small. The distinction between a proven bound and a calculation relying on additional assumptions is important.

**Suggested fix:** Use the union bound or derive the joint operating characteristics of the actual dependent tests.

### 6. The stopping rule needs calibration for unconditional error counts

**Location:** Lock-grid seed and size rules; simulation stopping procedure.

**Severity: Major.**

The new procedure stops according to identification and gate counts, rather than observed error counts. That is preferable to selectively extending simulations that narrowly fail.

Nevertheless, the stopping denominator is random, and the gate is related to whether an erroneous decision is possible.

Consequently, a fixed-denominator binomial calculation does not automatically establish the exact operating characteristics of every rate under the complete stopping procedure.

This objection is particularly relevant to unconditional false-decision counts. For conditional error rates, binomial reasoning can remain valid under appropriate independent-replication assumptions.

**Suggested fix:** Derive or simulate the operating characteristics of the complete stopping procedure. The validation should include different identification probabilities and error probabilities conditional on identification.

### 7. The simulation does not establish validity for the complete registered data pipeline

**Location:** `power_simulation.py`, introductory documentation; model §5; pre-registration §§3, 5 and 6.

**Severity: Major.**

The simulation explicitly omits several features of the actual study:

| Registered-data feature | Simulated? |
|---|---|
| Quarter-averaged measurements | No |
| Missing reporting periods | No |
| Source selection | No |
| Persistent S measurement errors | No |
| Developers entering after lock | No |
| All registered sensitivity analyses | No |
| Actual frontier designation process | No — every simulated release qualifies |

These omissions are disclosed, which is good. However, some directly affect the observations entering the regression, the reliability calculation, the qualification gates and the population represented by the result.

The new frontier designation rule removes selection on measured capability, but treating every simulated release as a designated frontier model does not validate the actual designation process.

**Suggested fix:** Add end-to-end synthetic-data tests that pass simulated raw records through `prepare.py` and then through `confirmatory.py`. Include missingness, differential disclosure, attribution bias, irregular release dates and suite transitions.

### 8. The lock procedure remains vulnerable to repeated validation-driven revision

**Location:** Development diagnostics; historical lock grids; current lock requirements.

**Severity: Major.**

The development history now includes three unsuccessful lock grids:

| Version | Result |
|---|---|
| v0.5 | Failed |
| v0.6 | 36/37 rows passed |
| v0.7 | 50/53 rows passed |

There is nothing inherently improper about revising a method after failed simulation validation. That is one purpose of simulation.

The danger is that repeated revisions to both the method and the test scenarios gradually produce a procedure adapted to a particular simulator, without establishing robustness to plausible real-world alternatives.

Fresh random seeds reduce overfitting to individual random draws. They do not eliminate adaptation to previously examined data-generating processes.

The separate-agent scenarios are useful. Two of them failed, which demonstrates their value. Nevertheless, the agent is from the author's vendor, and feasibility information was examined before the grid was finalised.

**Suggested fix:** Preserve the previous failed scenarios as regression tests and establish an additional final validation set specified independently of the author and its development diagnostics. Freeze the complete method before evaluating that set.

### 9. The one-sided H1 evidential structure still favours a particular research narrative

**Location:** Pre-registration §§1, 2 and 6.3; model interpretation.

**Severity: Major.**

The author now labels the asymmetry accurately. This resolves a presentation problem, but not the underlying asymmetry.

For H1:

| Hypothetical estimated interval | Registered outcome |
|---|---|
| [0.6, 0.9] | Supported |
| [0.1, 0.4] | Inconclusive |
| [−0.9, −0.6] | Inconclusive |

These outcomes follow the registered rule correctly.

The problem is that a strong negative measured association receives the same formal evidential label as an entirely uninformative interval, while a sufficiently positive association receives the label “supported.”

The revised commitment to reporting the two-sided measured association is helpful. It must remain prominent in every eventual results report.

**Vendor-bias assessment:** This asymmetry can favour narratives advanced by both Anthropic and OpenAI about AI accelerating its own development. It is not evidence that Anthropic specifically manipulated the design. Conversely, as an OpenAI critic, I have no basis for treating OpenAI's attribution claims as more trustworthy than equivalent Anthropic claims.

**Suggested fix:** Ensure that “supported” is always explicitly attached to the registered positive association rather than ISH as a whole. Present the signed association, uncertainty, source quality and missingness for every developer under identical standards.

### 10. The reliability discussion overstates the direction of persistent-error bias

**Location:** Pre-registration §6.1, reliability of ΔZ.

**Severity: Minor.**

The text lists persistent measurement error as a reason the reliability calculation understates noise. That is not generally true.

If consecutive boundary measurement errors have equal variance \(\sigma^2\) and correlation \(\rho\), their differenced error has variance

\[
\operatorname{Var}(u_{t+1}-u_t)
=2\sigma^2(1-\rho).
\]

Positive persistence reduces the variance of differences relative to independent measurement errors. Negative correlation increases it.

Persistent systematic attribution bias can certainly damage validity, but its effect must not be conflated with the random variance of differenced measurements.

**Suggested fix:** State that ignoring temporal dependence can misestimate reliability in either direction and distinguish persistent random errors from systematic bias.

The empirical implementation computes reliability using residual variance and a projected noise covariance matrix. That is preferable to using the raw variance of ΔZ, but it does not solve the underlying measurement-validity problem.

### 11. The model omits human research growth from its acceleration equation

**Location:** `02-model/README.md`, §2.

**Severity: Minor.**

The model's Q1 discussion gives

\[
\frac{d\ln r}{dt}
=(\phi-1)r+\lambda\frac{dZ}{dt}+\mu g_K.
\]

The general model also contains the term \(\lambda g_H\), as correctly shown earlier in equation (2).

The shorter equation is valid when human research labour is constant, or when \(\lambda g_H=0\).

**Suggested fix:** Restore the missing term or explicitly state that the equation applies to the constant-human-labour simulation scenario.

### 12. The conflict-of-interest disclosure introduces an unsupported claim about regulatory incentives

**Location:** Pre-registration §9.

**Severity: Minor.**

The text claims that a finding of no acceleration would suit every frontier developer because it would ease regulatory pressure.

This assigns a uniform institutional preference to all developers without establishing it. Frontier developers may benefit from reduced regulatory pressure, but may also benefit from demonstrating rapid capability growth to investors, customers or governments. Their incentives can conflict.

Likewise, an acceleration finding might support requests for stronger safety regulation or strengthen commercial narratives about the effectiveness of AI-assisted research.

Neither direction should be presumed to favour every developer.

**Suggested fix:** Describe these as competing potential incentives rather than established preferences. Apply the same analysis to Anthropic and OpenAI.

### 13. The implemented frontier designation checks require stronger provenance assurance

**Location:** `03-data/scripts/prepare.py`, capability record handling.

**Severity: Major.**

The inspected code checks whether `designated_frontier` is either zero or one and whether selected figures for the same model agree across suite versions.

However, its consistency check operates on figures selected after first/latest publication filtering. That is narrower than the accompanying comment, which says that every record of a model must agree.

A conflicting designation in a discarded revision could therefore escape this particular check.

Moreover, agreement between records is not itself proof that the designation was made without knowledge of measured capability.

**Suggested fix:** Validate the designation across all relevant raw records before publication-vintage selection. Preserve the designation's source and date, and independently adjudicate whether it meets the preregistered outcome-independence requirement.

### 14. Version identification and result documentation are internally inconsistent

**Location:** `prepare.py` and `confirmatory.py`, module documentation; `power_results_v0.7.md`, lock-grid setup.

**Severity: Minor.**

Both empirical scripts still identify their registered procedure as v0.6 in their introductory documentation, despite being included in the v0.7 revision.

Additionally, the results file describes denominators below 25,000 as failing without stating the exception for conditional rates at the replication cap. The actual grid contains that exception.

These inconsistencies do not independently establish a computational error, but they make the specification-to-implementation audit less reliable.

**Suggested fix:** Update the version identifiers and make the generated results description reproduce the complete pass rule, including exceptions.

### 15. The final cap exception has not received observer approval

**Location:** Pre-registration §§6.6 and 10.

**Severity: Major — procedural lock blocker.**

The revised pre-registration explicitly records that the author introduced the conditional-denominator exception after the feasibility check, but that the observer has not ruled on it.

The actual HO-3 result is:

| Measure | Result |
|---|---:|
| Total replications | 400,000 |
| Identifiable replications | 3,313 |
| False-support decisions | 62 |
| Unconditional false-support rate | 0.0155% |
| Conditional false-support rate | 1.871% |
| Conditional validation | Exempted |

Importantly, HO-3's observed conditional error rate is not itself evidence of excessive error. The problem is the general exception, its statistical justification, and its outstanding approval.

**Suggested fix:** Resolve the exception explicitly before the next validation grid is frozen. The observer should approve a general rule rather than an exemption motivated by a particular scenario's feasibility.

### 16. The pre-registration describes an incorrect union-bound calculation

**Location:** Pre-registration §6.6, grid-wide chance of failure.

**Severity: Minor.**

Related to finding 5, the pre-registration explicitly calls 14.6% a union bound over 158 rates.

That description is mathematically incorrect. The ordinary union bound is 15.8%. Even accounting for the one exempted rate, the corresponding bound is 15.7%, subject to valid marginal calibration under the stopping procedure.

**Suggested fix:** Correct both the mathematical terminology and numerical statement.

## Derivations checked

### 1. The revised Q1 curve

Start with the definition of acceleration,

\[
g=\frac{d\ln r}{dt}.
\]

For constant \(g\),

\[
r(\tau)=r_0e^{g\tau}.
\]

Since \(r=d\ln C/dt\), integrating gives

\[
\ln C(\tau)
=\ln C_0+r_0\frac{e^{g\tau}-1}{g}.
\]

Define

\[
f_g(\tau)=
\begin{cases}
\dfrac{e^{g\tau}-1}{g},&g\ne0,\\
\tau,&g=0.
\end{cases}
\]

The second case follows from the Taylor expansion of the exponential:

\[
f_g(\tau)
=\tau+\frac{g\tau^2}{2}+O(g^2).
\]

For an affine benchmark-version measurement relationship,

\[
Y_v=A_v+B_v\ln C,
\]

substitution gives

\[
Y_v=a_v+s_vf_g(\tau),
\]

where

\[
a_v=A_v+B_v\ln C_0,
\qquad
s_v=B_vr_0.
\]

Differentiating twice,

\[
Y_v'=s_ve^{g\tau},
\qquad
Y_v''=s_vge^{g\tau}.
\]

Therefore,

\[
\boxed{\frac{Y_v''}{Y_v'}=g}
\]

provided \(s_v\ne0\).

**Assessment:** Correct. The version-specific intercept and scale remove affine level and scale differences without removing the constant-curvature parameter.

This result does not extend to arbitrary nonlinear changes of the benchmark scale.

### 2. Least-squares estimation of the revised release-date target

For fixed \(g\), write \(x_i=f_g(\tau_i)\).

Within each suite version \(v\), the ordinary least-squares estimates are

\[
\hat s_v(g)=
\frac{\sum_{i\in v}(x_i-\bar x_v)(y_i-\bar y_v)}
{\sum_{i\in v}(x_i-\bar x_v)^2},
\]

\[
\hat a_v(g)=\bar y_v-\hat s_v(g)\bar x_v.
\]

The profiled residual sum of squares is

\[
RSS(g)=\sum_v\sum_{i\in v}
\left(y_i-\hat a_v(g)-\hat s_v(g)x_i\right)^2.
\]

The target for developer \(d\) can then be defined on its true capability values at the registered release dates:

\[
g_d^*=\arg\min_g RSS_d^{\text{true}}(g).
\]

The realised group target is

\[
g^*=\frac1D\sum_{d\in Q}g_d^*,
\]

where \(Q\) is the set of qualifying developers.

**Assessment:** Mathematically coherent. But it is a fitted summary conditional on observation dates, version boundaries and the set of qualifying developers. It is not necessarily a structural acceleration parameter.

### 3. Q1 residual degrees of freedom

Let:

- \(n\) be the number of observations;
- \(V\) be the number of versions;
- \(V_2\) be the number of versions containing at least two distinct observation times.

There is one identifiable intercept per version, one identifiable scale per version with sufficient temporal variation, and one shared curvature parameter.

Thus

\[
p=V+V_2+1
\]

and

\[
df=n-V-V_2-1.
\]

The registered requirement of at least two residual degrees of freedom is reasonable as a minimum algebraic requirement.

It is not a guarantee of practically identifiable curvature. With tightly spaced observations and short versions, many different values of \(g\) can produce almost identical fitted values.

### 4. Model growth equation and adjustment speed

Starting from

\[
\dot C=\delta C^\phi
\left(\frac{H}{1-S}\right)^\lambda K^\mu
\]

and defining \(Z=-\ln(1-S)\),

\[
r=\delta C^{\phi-1}H^\lambda e^{\lambda Z}K^\mu.
\]

Logarithmic differentiation gives

\[
\frac{\dot r}{r}
=-(1-\phi)r+\lambda g_H+
\lambda\dot Z+\mu g_K.
\]

For constant input growth rates, the positive balanced value is

\[
r^*=\frac{\lambda g_H+\lambda\dot Z+\mu g_K}
{1-\phi}.
\]

Near that balanced value, linearisation gives an adjustment speed

\[
k=(1-\phi)r^*.
\]

Using the simulation's calibration,

\[
r_0=\frac{\ln2}{5/12}\approx1.6636,
\]

\[
1-\phi=\frac{0.3(1.3)}{1.6636}
\approx0.2344.
\]

Therefore,

\[
\phi\approx0.7656,\qquad k=0.39,
\]

and the local adjustment half-life is

\[
\frac{\ln2}{0.39}\approx1.78\text{ years}.
\]

**Assessment:** The quoted calibration and half-life are correct. The half-life is a local approximation around balanced growth, not a universal adjustment time.

### 5. H1's interpretation cannot be derived directly from the long-run coefficient

Rearranging the preceding equation gives

\[
r=
\frac{\lambda}{1-\phi}\dot Z+
\frac{\lambda}{1-\phi}g_H+
\frac{\mu}{1-\phi}g_K-
\frac{1}{1-\phi}\frac{d\ln r}{dt}.
\]

The regression coefficient \(\beta\) generally differs from

\[
\theta=\frac{\lambda}{1-\phi}
\]

because the finite-period regression omits the adjustment term, approximates continuous rates using discrete windows, conditions on fixed effects, and uses measured rather than true quantities.

The results file reports the following examples.

| λ | θ | True β | β/θ |
|---:|---:|---:|---:|
| 0.3 | 1.28 | 0.166 | 13.0% |
| 0.6 | 2.56 | 0.401 | 15.7% |
| 0.9 | 3.84 | 0.717 | 18.7% |

The model's statement that β is approximately 13–19% of θ in these simulations is supported.

### 6. Reliability of the residualised predictor

Let \(W\) contain the other regression predictors and fixed effects, and define the residual-maker matrix

\[
M=I-W(W^\top W)^{-1}W^\top.
\]

If the measurement error in the vector of changes in \(Z\) has covariance matrix \(\Omega\), then

\[
E[u^\top Mu]=\operatorname{tr}(M\Omega).
\]

Consequently, a descriptive estimate of residualised predictor reliability is

\[
\hat R=
1-\frac{\operatorname{tr}(M\Omega)}
{x^{*\top}Mx^*}.
\]

The inspected empirical implementation computes this expression, with the same residual degrees-of-freedom divisor in both numerator and denominator.

**Assessment:** Correct as a descriptive noise-to-variance calculation under the assumed covariance structure.

It is not a generally valid attenuation correction in a regression with mismeasured controls, endogenous attribution errors or uncertain error covariance. The revision is right not to use it for formal decisions.

### 7. Independent numerical verification of the new binomial rule

I executed Python with SciPy to check the revised lock thresholds and operating characteristics.

The proposed fixed-denominator acceptance rule is

\[
X\le c(n),
\]

where

\[
c(n)=F^{-1}_{\operatorname{Bin}(n,0.025)}(0.999).
\]

For \(n=25{,}000\), Python confirms

\[
c(25{,}000)=703.
\]

For a true error probability \(p\),

\[
P(\text{pass}\mid p,n)
=F_{\operatorname{Bin}(n,p)}(c(n)).
\]

The independently calculated probabilities are:

| True error rate | Probability of passing |
|---:|---:|
| 2.50% | 99.911% |
| 2.60% | 98.235% |
| 2.70% | 86.665% |
| 2.80% | 55.571% |
| 2.85% | 36.814% |
| 3.00% | 4.130% |

<Chart content={{"chartType":"line","xKey":"rate","series":[{"dataKey":"pass","label":"Probability of passing","valueSuffix":"%"}],"yAxisMin":0,"yAxisMax":100,"data":[{"rate":"2.50%","pass":99.911},{"rate":"2.60%","pass":98.235},{"rate":"2.70%","pass":86.665},{"rate":"2.80%","pass":55.571},{"rate":"2.85%","pass":36.814},{"rate":"3.00%","pass":4.130}]}}/>

I also evaluated all 375,001 integer denominators from 25,000 through 400,000.

The minimum probability of rejecting a true 3% error rate is

\[
95.8665296\%,
\]

occurring at \(n=25{,}034\).

This confirms the author's stated minimum of approximately 95.87%, **for fixed denominators**.

The four failing counts also reproduce exactly:

| Rate | Errors | Denominator | Recomputed maximum count | Verdict |
|---|---:|---:|---:|---|
| HO-1, unconditional | 1,224 | 30,000 | 835 | Fail |
| HO-1, conditional | 1,224 | 26,257 | 736 | Fail |
| Q1-15 | 789 | 25,461 | 715 | Fail |
| HO-4 | 738 | 25,462 | 715 | Fail |

The author's revised fixed-denominator arithmetic is correct. The outstanding concerns concern the complete stopping procedure, multiple tests and the conditional-denominator exception.

## Simulation checked

### 1. Execution and reproducibility

I was able to run independent Python calculations, but not the complete repository simulation or its test suite.

The attempted repository clone failed with:

```text
fatal: unable to access
'https://github.com/artechio/intelligence-succession-hypothesis.git/':
Could not resolve host: github.com
```

The web interface allowed inspection of commit-pinned source files and selected historical commits, but the execution environment could not retrieve the repository.

| Check | Result |
|---|---|
| Independent binomial calculations | Executed successfully |
| Recalculation of failing lock thresholds | Executed successfully |
| Full `power_simulation.py` execution | Not executed |
| Simulation smoke test | Not executed |
| `test_rules.py` | Inspected, not executed |
| `test_against_simulation.py` | Inspected, not executed |
| Comparison against published simulation counts | Partial verification |
| Complete repository checksum verification | Not performed |

I therefore do not certify independent reproduction of the published simulation.

### 2. Simulation against pre-registration §6

The inspected source establishes the following.

| Registered feature | Assessment |
|---|---|
| H1 threshold of 0.5 | Consistent |
| Q1 threshold of 0.105 | Consistent |
| Frontier designation without measured capability | Implemented for simulated releases |
| S cap of 0.95 | Consistent with described implementation |
| Minimum of three developers | Consistent with described implementation |
| Wider classical or developer-clustered H1 interval | Present in empirical implementation |
| Within-version Q1 intercepts and scales | Present in specification and implementation descriptions |
| Release-date Q1 estimand | Present in revised specification |
| H1 unconditional and conditional error counts | Verified in `row_counts()` |
| Q1 false-decision and interval-miss counts | Verified in `row_counts()` |
| New seed per lock row | Verified in `run_lock_grid()` |
| Chunked stopping rule | Verified in `run_lock_row()` |
| Conditional-denominator exemption | Verified in `verdict_of()` |
| Sensitivity analyses | Not fully implemented by simulation; disclosed |
| Missing reporting and source-selection processes | Not simulated; disclosed |

**Conclusion:** The inspected lock-grid code is substantially consistent with the revised lock specification. I cannot establish exact equivalence between the entire simulation and every registered primary calculation without a complete source audit and execution.

Moreover, exact equivalence between the simulator and empirical implementation would not establish statistical validity. The failed scenarios demonstrate that distinction particularly well.

### 3. Numerical consistency between documents and results

The principal numerical claims I checked agree with the results file.

| Claim | Published result or independent derivation | Assessment |
|---|---|---|
| Lock rows | 53 | Correct |
| Passing rows | 50 | Correct |
| Failed rows | HO-1, Q1-15, HO-4 | Correct |
| Planned tested rates | \(27(2)+26(4)=158\) | Correct |
| Actual tested rates | 157 | Correct |
| HO-1 unconditional error | 1,224/30,000 = 4.08% | Correct |
| HO-1 conditional error | 1,224/26,257 = 4.662% | Correct |
| Q1-15 upper-bound miss | 789/25,461 = 3.099% | Correct |
| HO-4 upper-bound miss | 738/25,462 = 2.898% | Correct |
| HO-3 conditional error | 62/3,313 = 1.871% | Correct |
| HO-3 unconditional error | 62/400,000 = 0.0155% | Correct |
| Minimum fixed-denominator detection power | 95.8665% | Correct |
| Grid-wide union bound | Claimed 14.6%; ordinary bound 15.8% | Incorrect |
| Calibrated φ | 0.766 | Correct |
| Adjustment half-life | Approximately 1.8 years | Correct |
| λ at H1 threshold | Approximately 0.703 | Consistent |
| λ at population Q1 threshold | Approximately 0.668 | Consistent |
| H1 power, precise, 10 developers, β≈0.72 | 2.2% | Correct |
| H1 power, precise, 20 developers, β≈0.72 | 0.7% | Correct |
| Q1 whole-period misses, Q1-23 | 22.39%, 22.94% | Correct |
| Q1 contradiction, unchanged suite, today's noise, 10 developers | 99.4% in turnover comparison | Correct when rounded |
| Q1 contradiction, suite turnover, same conditions | 5.2–6.5% | Correct when rounded |

The central numerical summaries are supported by the published output. The console log also records the λ calibration and the replication counts for the lock scenarios. <Cite refs={["turn344926view3","turn426254view0","turn515625view1","turn515625view2","turn808053view2"]}/>

One additional qualification concerns the calibration of the H1 boundary null. The console log gives a main-scenario value of approximately 0.5001276 rather than exactly 0.5. This is a negligible numerical discrepancy for the present results, but the underlying population coefficient is also estimated from a finite simulated population. Future calibration should document that uncertainty rather than treating the reported three-decimal value as mathematically exact.

I did not complete an exhaustive audit of every numerical statement in the response and all three generations of historical results files. The table above should not be interpreted as certification of numbers not listed.

### 4. Lock procedure and Git history

The GitHub commit history establishes the following recorded sequence.

<box border radius="lg" padding={3} gap={3}>
  **v0.5**
  <list connector="solid" marker="number" gap={1}>
    <list-item> [`4ef157c`](https://github.com/artechio/intelligence-succession-hypothesis/commit/4ef157c) — Lock grid committed.</list-item>
    <list-item> [`cc0b0b1`](https://github.com/artechio/intelligence-succession-hypothesis/commit/cc0b0b1) — Code frozen.</list-item>
    <list-item> [`ab9c857`](https://github.com/artechio/intelligence-succession-hypothesis/commit/ab9c857) — Results recorded.</list-item>
  </list>
  <text color="danger" weight="medium">19 of 22 rows passed — lock condition not met.</text>
  <divider/>
  **v0.6**
  <list connector="solid" marker="number" gap={1}>
    <list-item> [`d161411`](https://github.com/artechio/intelligence-succession-hypothesis/commit/d161411) — New lock grid committed.</list-item>
    <list-item> [`1d95e9a`](https://github.com/artechio/intelligence-succession-hypothesis/commit/1d95e9a) — Code frozen.</list-item>
    <list-item> [`3a26eb7`](https://github.com/artechio/intelligence-succession-hypothesis/commit/3a26eb7) — Earlier development check committed late.</list-item>
    <list-item> [`bc2e077`](https://github.com/artechio/intelligence-succession-hypothesis/commit/bc2e077) — Results recorded.</list-item>
  </list>
  <text color="danger" weight="medium">36 of 37 rows passed — lock condition not met.</text>
  <divider/>
  **v0.7**
  <list connector="solid" marker="number" gap={1}>
    <list-item> [`16fc553`](https://github.com/artechio/intelligence-succession-hypothesis/commit/16fc553) — Final lock grid and frozen simulation code committed together.</list-item>
    <list-item> [`c627128`](https://github.com/artechio/intelligence-succession-hypothesis/commit/c627128) — Results recorded.</list-item>
    <list-item> [`3562b58`](https://github.com/artechio/intelligence-succession-hypothesis/commit/3562b58) — Methodology write-up.</list-item>
    <list-item> [`39db7ce`](https://github.com/artechio/intelligence-succession-hypothesis/commit/39db7ce6cccd46c86c40043160db57fcbed3b8a8) — Critic brief correction; current review target.</list-item>
  </list>
  <text color="danger" weight="medium">50 of 53 rows passed — lock condition not met.</text>
</box>

The recorded v0.5 and v0.6 grids precede their respective frozen-code commits.

For v0.7, the final grid and frozen code are in the **same commit**, rather than the final grid being committed strictly before the code freeze. Both precede the results commit. This is compatible with fixing the complete validation procedure before the reported run, but it does not satisfy a literal requirement for separate, sequential grid and code-freeze commits.

The late v0.6 development-check commit is disclosed. The v0.7 feasibility work is also disclosed.

<Cite refs={["turn808053view0","turn808053view5","turn808053view6","turn808053view7"]}/>

**Historical immutability:** I could not execute a complete Git diff between each original grid and its current version. I cannot therefore certify that all subsequent changes to each historical grid were strictly append-only. The response describes the v0.6 correction as an appended erratum, but that description alone is not sufficient independent verification.

**Actual run timing:** Git history establishes recorded commit order. It does not independently prove when an uncommitted script was executed, what the author saw before committing, or whether unrecorded runs occurred. I have no affirmative evidence of such undisclosed runs, but the distinction matters.

**Was changing the pass rule justified?** Yes, in principle. The earlier rule had inadequate power to detect moderate excess error, and its confirmation stage was incorrectly justified. The new fixed-denominator rule is statistically better motivated and substantially better quantified.

The unresolved cap exception, stopping-rule calibration and incorrect grid-wide bound prevent unqualified approval of the replacement.

### 5. Data preparation and confirmatory analysis

The inspected implementation contains meaningful safeguards. In particular, the preparation code explicitly binds the pre-registration, preparation script, confirmatory script and requirements file to its manifest mechanism. It validates designation values and handles first/latest publication vintages.

The confirmatory implementation contains the registered thresholds, minimum sample requirements, residualised reliability calculation and classical/clustered interval calculation.

The analysis-parity test is also more substantial than a simple comparison of two regression functions: it generates synthetic raw records, passes them through preparation, and compares the empirical and simulation analyses after aligning their release dates. It includes a file-based manifest and analysis route.

That is good engineering practice. However, the generated records inherit the simulator's assumptions and cannot establish validity under unrepresented data processes.

#### Schema §5 interpretations

| Interpretation | Assessment |
|---|---|
| Frontier designation independent of measured capability | Revised code uses the designation field; provenance concern remains |
| Distinct developers as primary units | Consistent with inspected specification |
| Developer-version sensitivity analysis | Specified; full execution not verified |
| First-published figure on newest suite version | Partial source inspection; not independently executed |
| Ranges and rounding added in quadrature | Not fully verified |
| ECI conversion direction | Not fully verified |
| ECI snapshot vintages | Not fully verified |
| Shared-boundary measurement error | Consistent with inspected reliability calculation |
| Single-version restriction for level-form sensitivity | Not fully verified |
| Lagged ΔZ and associated S cap | Not fully verified |
| Individual-developer regression requires five windows | Algebraically correct |

For the last item, a regression containing an intercept, ΔZ and Δln K has three parameters. Requiring two residual degrees of freedom means that at least five observations are necessary. The registered four-window design cannot satisfy this requirement.

The schema itself still identifies its target registration as v0.5. Its version references should be corrected along with the empirical script documentation.

### 6. Inherited findings from the previous review

The v0.6 critique also carried forward a provisional table of 26 findings from the v0.4 review. These are separate from its eight new findings addressed above.

For completeness, the following records my reassessment. Items that I could not fully inspect are not credited as resolved merely because the author reports passing tests.

| Inherited finding | Short title | Status | Reason |
|---:|---|---|---|
| 1 | Invalid attenuation correction | Partly resolved | Invalid correction removed; latent association still not robustly identified. |
| 2 | Lock and inconclusive outcomes | Partly resolved | Larger conditional checks, but a denominator exemption remains. |
| 3 | Reliability and measurement error | Partly resolved | Descriptive reliability is appropriate; systematic bias remains. |
| 4 | Measurement-error robustness | Not resolved | HO-1 fails. |
| 5 | Inferential validity | Not resolved | Three lock rows fail. |
| 6 | Target estimand | Partly resolved | Better defined, but narrower and release-schedule dependent. |
| 7 | Selection and identification | Partly resolved | Outcome-dependent frontier selection removed; other selection mechanisms remain. |
| 8 | Two-developer gate | Resolved | Specification and analysis constants require three developers. |
| 9 | Industry-wide shocks | Partly resolved | Represented in simulation; limited generalisability remains. |
| 10 | Scenario coverage | Partly resolved | Expanded grid, but important realistic processes remain untested. |
| 11 | Q1 inference | Not resolved | Q1-15 and HO-4 fail. |
| 12 | Q1 interpretation | Partly resolved | More explicit limitations; whole-period inference remains unavailable. |
| 13 | Suite changes and linking | Partly resolved | Version-specific scales help but frequent turnover causes calibration failures. |
| 14 | Implementation agreement | Partly resolved | Relevant tests exist; independent execution remains outstanding. |
| 15 | Parity versus validation | Resolved | The distinction is expressly stated in the current code and specification. |
| 16 | Manifest code binding | Partly resolved | Explicit code-file binding exists; complete freeze and verification behaviour not independently executed. |
| 17 | Permissive S definition | Partly resolved | Stricter definition retained; its protection against systematic attribution bias is inadequate. |
| 18 | Simulation-fitted lock tolerance | Partly resolved | Better quantified pass rule, with outstanding stopping and cap issues. |
| 19 | ISH-favouring framing | Partly resolved | More accurate monitoring label; evidential asymmetry remains. |
| 20 | Vendor neutrality | Partly resolved | Both vendors disclosed; neutrality cannot be inferred from vendor separation. |
| 21 | Premature lock checklist | Resolved | Current failure and outstanding requirements explicitly recorded. |
| 22 | Calendar-quarter alignment | Not resolved for certification | Test exists; complete implementation not verified. |
| 23 | Outcome-dependent entrants | Not resolved for certification | Exclusion rule specified; complete implementation not verified. |
| 24 | Same-day frontier selection | Resolved in specification | Designation replaces record-high selection; test execution remains outstanding. |
| 25 | Generation fallback baseline | Not resolved for certification | Complete text-to-code audit outstanding. |
| 26 | Boundary-null terminology | Partly resolved | Rules are explicit, but the Q1 grid's strict versus inclusive threshold comparisons should be harmonised. |

“Not resolved for certification” denotes insufficient independent verification, rather than a demonstrated programming defect.

### 7. Requirements before locking

| Requirement | Current assessment |
|---|---|
| Correct H1 false support under selective attribution | Not met |
| Correct Q1 interval calibration under frequent turnover | Not met |
| Pass a prospectively specified validation grid | Not met |
| Resolve and approve the conditional-denominator exception | Not met |
| Correct statistical justification of the lock criterion | Partly met |
| Independently execute empirical tests | Outstanding |
| Independently reproduce simulation results | Outstanding |
| Verify historical grid immutability | Outstanding |
| Establish secondary capability-series calibration at lock | Outstanding |
| Freeze the developer cohort at lock | Outstanding |
| Observer approval | Outstanding |

### 8. Review limitations

This review is not the complete repository audit requested. I inspected the principal methodology documents, earlier critique, response, simulation and empirical code excerpts, schema, test descriptions, console output and relevant Git history. I did not finish a line-by-line examination of every changed file, including all development diagnostic scripts and logs, the human-intervention log, the session log, and every changed README and template.

The failed clone also prevented repository execution, exact historical diffs and checksum verification.

I chose to concentrate on demonstrated lock blockers, the revised statistical rules, the estimands and identifiable implementation inconsistencies. That was a prioritisation decision necessitated by the available access, not an instruction from the observer.

A subsequent critic should receive an uploaded repository archive containing the pinned source tree and, preferably, the Git history. This would allow the executable and historical verification that remains outstanding.

## Points of agreement

Several substantive decisions in v0.7 should be retained.

- **Reporting failed validation honestly.** The author does not disguise the failure or recommend locking despite it.
- **Outcome-independent frontier designation.** This is preferable to selecting record-high measured capability observations when estimating growth curvature.
- **Explicit realised estimands.** The distinction between release-date acceleration and an underlying industry process is methodologically important.
- **Removal of the confirmation stage.** The new fixed-denominator operating characteristics are substantially better justified.
- **Separation of reliability from decision rules.** Removing the invalid attenuation correction was correct.
- **Held-out scenarios.** HO-1 and HO-4 demonstrate why validation scenarios not designed by the primary author are useful.
- **Accurate description of limited power.** Calling the study a prospective monitoring protocol is more defensible than presenting it as an adequately powered test of ISH.
- **Symmetric disclosure of vendor conflicts.** Neither Anthropic nor OpenAI should be treated as an inherently neutral research subject.
- **Separating implementation agreement from validity.** This distinction is explicitly recognised in the current revision and should remain central.

The revision represents meaningful methodological progress, despite its unsuccessful lock run. In particular, HO-1 exposes a failure mode directly relevant to an empirical study that depends on developers reporting AI's contribution to their own research.

The project should not respond by relaxing its acceptance criteria simply to reach a lockable version. If the available public evidence cannot sustain valid inference about the latent H1 association, that limitation is itself a legitimate research finding. Similarly, if frequent benchmark changes prevent reliable inference about acceleration, the methodology must preserve that uncertainty.

**Final recommendation: request major changes. Do not create the `prereg-v1` tag for commit `39db7ce6cccd46c86c40043160db57fcbed3b8a8`.**