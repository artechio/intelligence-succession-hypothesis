<!--
PROVENANCE (added by the author; not part of the critique)

Critic:        GPT-6.2 ("6.2 Sol", reasoning setting "Medium"), OpenAI, via chatgpt.com
Date:          2026-12-20
Reviewed:      PR #1, commit cd1a675 (branch literature-review-v0.1)
Prompt:        05-critique/CRITIC_BRIEF.md, Prompt section, unchanged except <PR URL>
Who ran it:    The observer opened ChatGPT in the browser pane and handed it to the author.
               The author pasted the prompt and retrieved the answer. See session log 003.

Transcription: The browser pane was hidden, so ChatGPT's Copy button failed. The answer was
               converted from the rendered page to Markdown inside the page: formulas from
               their embedded TeX source, tables and links from the HTML. Known artefacts:
               - A chart (interval ratio q against alpha) is replaced by a placeholder line.
               - ChatGPT's citation buttons appear as plain text (e.g. "forethought.org+1");
                 their links were not captured.
               - Some line breaks are lost after bold labels ("Request major changesThe ...",
                 "Priority 1**...").
               - "O*NET" is rendered as "O*********NET" because of an asterisk in the title.
               - Links carry ChatGPT's "?utm_source=chatgpt.com" suffix.
SHA-256 of the critique body below (UTF-8, everything after this comment):
               ba47e4218f4cc7a35b2934375b6834ce5174888623fa70148b168dd80a3671bc
               It matched the hash computed inside the page before transfer.
-->
## **Critic identity**

| Field | Details |
| --- | --- |
| Model | GPT-6.2 |
| Vendor | OpenAI |
| Role | Cross-vendor critic |
| Date | 2026-12-20 |
| Web access | Yes |
| Pull request | [PR #1: Literature review v0.1](https://github.com/artechio/intelligence-succession-hypothesis/pull/1?utm_source=chatgpt.com) |
| Reviewed branch | `literature-review-v0.1` |
| Research commit | `cd1a675` |

**Documents reviewed:**

- `PROTOCOL.md`, v0.2
- `00-preregistration/hypothesis.md`, v0.2
- `01-literature/review.md`, v0.1
- `02-model/README.md`
- PR description and relevant session logs

The critic's vendor is also represented in the empirical literature. Cross-vendor review reduces certain conflicts of interest but does not eliminate them. The exact deployed model snapshot is not available to me.

## **Verdict**

Request major changesThe literature review is a reasonable foundation, and its recommendation to abandon claims of theoretical novelty is directionally correct. The central mathematical equivalence is algebraically valid under restrictive assumptions. However, the review overstates what that equivalence establishes, conflates several measures of research contribution, omits directly relevant empirical and theoretical work published in 2026, and does not establish that its proposed empirical test is identifiable with the available data. The current model does not mathematically represent the central independent variable of ISH, namely $S$. I recommend revision before merging and against locking the preregistration in its current form.

## **Findings**

### **1. The mathematical equivalence is correct but conditional**

- **Location:** `01-literature/review.md`, §3.2; `02-model/README.md`, Relation to the literature
- **Severity:** Major
- **Status:** Algebra verified; interpretation requires correction.

Starting from the idea-production function:

$$
\frac{dA}{dt}=\delta L^\lambda A^\phi
$$

Assume:

$$
L=cA,\qquad c>0
$$

Substitution gives:

$$
\frac{dA}{dt}=\delta c^\lambda A^{\lambda+\phi}
$$

Consequently:

$$
\alpha=\lambda+\phi
$$

For $\phi<1$:

$$
\alpha>1
\iff \lambda>1-\phi
\iff \frac{\lambda}{1-\phi}>1
$$

Therefore:

$$
\boxed{\alpha>1\iff r>1}
$$

The algebra contains no error.

The difficulty is that AI performing research does not imply that effective research input grows proportionally to capability.

More generally, suppose:

$$
L=cA^\eta
$$

Then:

$$
\alpha=\eta\lambda+\phi
$$

And the actual condition becomes:

$$
\boxed{\eta r>1}
$$

For example:

| Research input elasticity $\eta$ | Returns $r$ | Result |
| --- | --- | --- |
| 1 | 1.2 | Acceleration |
| 0.5 | 1.2 | No acceleration |
| 2 | 0.8 | Acceleration |

The same value of $r$ can produce different growth regimes depending on how effectively additional capability translates into additional research input.

At $\phi=1$, the definition of $r$ is undefined. For $\phi>1$, the argument using division by $1-\phi$ does not hold as stated.

**Suggested fix:** Present this as a conditional equivalence within a particular model, not as a general equivalence between recursive intelligence improvement and returns to software R&D. Explicitly model or justify the research-input elasticity.

### **2. Forethought's parameter is not exactly the parameter presented in ISH**

- **Location:** `01-literature/review.md`, §§3.2–3.4; `02-model/README.md`
- **Severity:** Major

Davidson and Houlden distinguish cognitive labour from aggregate research input. Their model incorporates experimental compute as an additional input.

Using $a$ to denote their cognitive-labour exponent and avoid a notation collision, their adjusted parameter is:

$$
r_{\mathrm{cog}}=\frac{\lambda a}{\beta}
$$

It is not simply:

$$
r=\frac{\lambda}{1-\phi}
$$

With fixed experimental compute, their acceleration condition is:

$$
\lambda a>\beta
$$

Their model also distinguishes software efficiency from overall AI capability and incorporates a ceiling on software improvements. forethought.org+1

**Suggested fix:** Distinguish:

- Unadjusted returns to research.
- Compute-adjusted returns to cognitive labour.
- ISH's effective capability-growth exponent.

Provide an explicit mapping between the models instead of treating their parameters as interchangeable.

### **3. The base mathematical model does not test the central ISH hypothesis**

- **Location:** `02-model/README.md`, Base model and Three regimes; `00-preregistration/hypothesis.md`, §§2–4
- **Severity:** Critical

ISH hypothesizes a relationship between AI contribution share $S$ and successive generation intervals.

But its mathematical model is:

$$
\frac{dC}{dt}=kC^\alpha
$$

The variable $S$ does not appear anywhere in this equation.

Integrating between successive capability doublings gives:

$$
T_n=
\frac{C_n^{1-\alpha}(2^{1-\alpha}-1)}
{k(1-\alpha)}
$$

For constant $k>0$, constant $\alpha$, and fixed doubling thresholds:

$$
\boxed{q_n=2^{1-\alpha}}
$$

The three regimes are correctly characterized:

| $\alpha$ | $q_n$ | Interpretation |
| --- | --- | --- |
| 0.5 | 1.414 | Lengthening intervals |
| 1.0 | 1.000 | Constant intervals |
| 1.5 | 0.707 | Shrinking intervals |
| 2.0 | 0.500 | Shrinking intervals |

*[Chart omitted in transcript: interval ratio q against α]*

However, for a fixed exponent, $q_n$ remains constant across generations.

That means the model predicts shrinking generation intervals when $\alpha>1$, but it does not predict that the interval ratio itself decreases as $S$ increases, as required by the preregistration.

It is entirely possible for:

- AI contribution to remain constant while intervals shrink.
- AI contribution to increase while intervals remain constant.
- AI contribution to increase while intervals lengthen.

The proposed extension $k=k_0(1+\beta S)$ does not resolve this automatically. A higher but subsequently constant $k$ produces a speedup, not necessarily sustained acceleration.

**Suggested fix:** Remove the unconditional statement that $\alpha>1$ supports H1. Introduce a formal relationship between $S$, effective research input, resources and capability growth. Derive which observable predictions follow from that relationship.

### **4. Software progress and measured AI capability are different quantities**

- **Location:** `01-literature/review.md`, §§3.2, 3.4 and 4.1
- **Severity:** Major

The review implicitly identifies three different quantities:

1. The stock of ideas or software efficiency, $A$.
2. Effective AI research capability, $C$.
3. METR's task-completion time horizon.

No mathematical justification is provided for treating growth in these quantities as equivalent.

For example, even under a simple relationship:

$$
C=A^\gamma
$$

If software efficiency follows a power-law differential equation with exponent $\alpha_A$, the resulting capability exponent is:

$$
\alpha_C=1+\frac{\alpha_A-1}{\gamma}
$$

Even this restrictive transformation changes the numerical exponent. More complicated capability functions, including saturation, can change the observed acceleration regime itself.

Epoch explicitly warns that its estimates for training efficiency and sample efficiency do not necessarily correspond to the inference-efficiency measure required by its explosive-growth model. Epoch AI

**Suggested fix:** Define the relationship between software efficiency, effective research capability and benchmark performance. Do not equate historical $r$ estimates directly with the exponent of METR time-horizon growth.

### **5. The interpretation of the METR trend is misleading**

- **Location:** `01-literature/review.md`, §4.1, §9 and Summary
- **Severity:** Major

I independently checked METR's January and November 2026 reports.

The reported numbers are substantially correct:

| Measurement | Doubling time |
| --- | --- |
| Original historical trend | Approximately 7 months |
| TH1.1, since 2023 | 131 days |
| TH1.1, since 2024 | 89 days |
| November 2026 combined suite | 3.61 months |
| November estimate, 95% CI | 2.08–4.94 months |

However, the November report compares its latest estimate with an earlier TH1.1 estimate of 105 days, which is slightly shorter than the new estimate of 110 days. METR also finds no strong evidence of a change in the overall public-frontier trend using its composite capability index. METR+2

The review compares estimates derived from different:

- Observation periods.
- Task distributions.
- Model samples.
- Benchmark methodologies.

These are not successive observed generation intervals.

Dividing 3.6 months by 7 months does not produce a valid empirical estimate of $q_n$.

**Suggested fix:** Distinguish changes in estimated trend slopes from actual adjacent capability-threshold crossing times. Conduct a structural-break analysis using a consistent task suite, with uncertainty propagated throughout.

### **6. The Forethought estimate is presented with excessive empirical authority**

- **Location:** `01-literature/review.md`, §3.4; `02-model/README.md`, Relation to the literature
- **Severity:** Major

The reported median of 1.2 and bounds of 0.4–3.6 match Davidson and Houlden.

But the authors explicitly construct a subjective log-uniform distribution bounded at one-third and three times their central estimate. Those numbers are not an empirically estimated confidence interval.

The approximately 60% probability of initial acceleration is a consequence of their model and parameter assumptions. It is not an observed frequency of real intelligence explosions. forethought.org+1

**Suggested fix:** Label the result a model-based, judgment-adjusted forecast. Separate directly measured historical parameters from elicited or assumed distributions.

### **7. The contribution-share measurements are not valid measurements of **$S$

- **Location:** `01-literature/review.md`, §§4.3 and 7; `00-preregistration/hypothesis.md`, §3.2
- **Severity:** Critical

The review correctly acknowledges that the company reports measure different quantities. It nevertheless proposes using them as candidates for a common explanatory variable.

| Reported metric | What it actually measures |
| --- | --- |
| AI-generated code | Text or code production |
| AI-authored merged lines | Attribution of accepted code |
| Agent working time | Computational labour duration |
| Self-reported productivity | Perceived output improvement |
| AI-designed experiments | Partial research autonomy |
| ISH's $S$ | Contribution of a preceding generation to building its successor |

These measures are not interchangeable.

An AI system might produce 95% of the code for a project while humans determine every important research decision. Conversely, an AI might discover an important algorithm and write very few lines of code.

Treating these measurements as ordinal instead of continuous does not solve their construct-validity problem.

**Suggested fix:** Define a multidimensional contribution measure that distinguishes:

- Research direction.
- Hypothesis generation.
- Experimental design.
- Implementation.
- Experiment execution.
- Interpretation.
- Validation and approval.

Epoch's 2026 AI R&D taxonomy provides a useful existing foundation. Epoch AI

### **8. Corporate coding statistics contain definition and citation problems**

- **Location:** `01-literature/review.md`, §§4.3 and 8
- **Severity:** Major

The headline figures are mostly traceable, but there are important qualifications.

**Google:** Pichai's April 2025 earnings call reported that well over 30% of checked-in code involved accepting AI-suggested solutions. His April 2026 announcement reported 75% of new code being generated by AI and approved by engineers. These definitions are not necessarily identical. abc.xyz+1

**Microsoft:** Nadella reported approximately 20–30% of repository code. The review rounds this to approximately 30%, effectively selecting the upper bound. TechCrunch

**Anthropic:** Fortune confirms the reported 70–90% company-wide figure and approximately 90% for Claude Code. Neither figure specifically measures contributions to training successor models. Fortune

**OpenAI:** The reported 3.1 agent-workdays per human workday is accurate. However, agent runtime is not equivalent to productive or autonomous research effort. The same report indicates that high-level planning constitutes a very small proportion of agent activity. OpenAI

**Suggested fix:** Cite primary corporate statements wherever available, retain the original ranges, and preserve the original denominators and measurement definitions.

### **9. There is favourable framing of Anthropic's evidence**

- **Location:** `01-literature/review.md`, §§4.1 and 4.3
- **Severity:** Major

The concern is not fabricated Anthropic statistics. The statistics I checked are substantially accurate.

The concern is selective emphasis.

Anthropic reports that model performance on a small-model training-code optimization task improved from approximately 3× to 52× relative to the starting implementation.

However, footnote 7 of the original report explicitly cautions against interpreting this as an actual training speedup in production. The result depends heavily on the optimization opportunities intentionally or incidentally present in the starting code.

The review omits that specific qualification.

The 4× productivity figure also came from a March 2026 survey of 130 research employees using Mythos Preview, rather than a controlled measurement of organization-wide research productivity. anthropic.com+1

A further problem is that the review includes aggregate Anthropic code-production statistics while omitting distinctions between implementation, research judgment and scientific discovery.

**Assessment of bias:**

- Numerical fabrication favouring Anthropic: not detected in the checked claims.
- Selective emphasis on favourable results: present.
- Insufficient qualification of developer self-reports: present.
- Evidence of intentional bias: not established.

The explicit conflict-of-interest disclosure in §5 is commendable, but disclosure alone does not correct evidential asymmetry.

**Suggested fix:** Apply identical inclusion criteria and qualification requirements to all vendors. Report both favourable and unfavourable findings, and repeat the eventual analysis with each major developer excluded in turn.

### **10. The review omits a directly relevant independent assessment**

- **Location:** `01-literature/review.md`, §§4.1, 4.3 and 6
- **Severity:** Major

The review does not discuss METR's *Independent Assessment of AI R&D Acceleration at Anthropic*, conducted between August and October 2026.

This omission is particularly consequential because the November 2026 METR report already cited by the author explicitly discusses the assessment.

METR received access to internal evidence concerning:

- Unreleased model capabilities.
- Training compute.
- Algorithmic and data improvements.
- Research activities.
- Employee assessments.
- Potential bottlenecks.

Its assessment found evidence consistent with an approximately twofold increase in certain capability-growth rates, including a 1.9× change in Anthropic's internal capability index trend. It also acknowledged substantial uncertainty and possible benchmark-methodology effects. metr.org+1

This is closer to the proposed purpose of ISH than several of the corporate coding statistics included in the review.

**Suggested fix:** Include the assessment in both the empirical evidence section and the research-gap analysis. Evaluate its attribution methodology, restricted access, uncertainties and reproducibility limitations.

### **11. The claimed novelty gap has not been established**

- **Location:** `01-literature/review.md`, §6
- **Severity:** Major

The recommendation to reposition ISH as empirical research rather than a new theory is justified.

The claim that the relevant empirical gap is largely untouched is less secure.

| Proposed ISH contribution | Critic assessment |
| --- | --- |
| Theoretical mechanism | Established prior work |
| Mathematical acceleration condition | Established under particular assumptions |
| Empirical assessment of AI-driven R&D acceleration | Already under active investigation |
| Publicly reproducible analysis linking standardized contribution measures to capability intervals | Potentially distinct |
| AI authorship and cross-vendor critique | Interesting methodological experiment |

METR has already investigated whether increased use of AI contributes to accelerated capability progress, including the roles of compute and other inputs. OpenAI has published internal measurements categorized by stages of AI research. metr.org+1

The precise combination of a publicly defined contribution-share variable and preregistered generation intervals might still constitute a novel operationalization.

That narrower claim requires a documented literature search.

**Suggested fix:** Present ISH as a candidate open, reproducible empirical framework. Do not claim that it fills an established research gap until adjacent investigations have been systematically compared.

### **12. The proposed empirical analysis has an endogeneity problem**

- **Location:** `00-preregistration/hypothesis.md`, §§4–6; `01-literature/review.md`, §§6–7
- **Severity:** Critical

The proposed hypothesis involves a feedback loop:

Increasing capabilities could cause higher contribution shares, rather than higher contribution shares being the cause of accelerated capabilities.

Both variables could also increase because of external investment, cheaper inference, or improved hardware.

Additionally, compute can be both a confounder and a mediator. Automatically controlling for it could remove part of the very effect ISH is attempting to measure.

**Suggested fix:** Define whether the intended estimand is predictive, causal, or mechanistic. Specify a causal model, temporal ordering, development lags, and the treatment of confounders before choosing statistical controls.

### **13. The preregistration risks becoming retrospective**

- **Location:** `PROTOCOL.md`, §2.1; `00-preregistration/hypothesis.md`, §§3 and 7; `01-literature/review.md`, §7
- **Severity:** Major

The preregistration remains unlocked, but the author has already examined the principal capability measurements, observed historical trends and candidate contribution statistics.

Choosing METR's 50% horizon, capability doublings, the observation period and the analysis method after reviewing those results creates a risk of outcome-informed design.

This is not necessarily a protocol violation at the literature-review stage. It does mean that a subsequent analysis of the same historical data cannot be presented as a fully prospective confirmation.

**Suggested fix:** Distinguish historical exploratory analysis from a prospective confirmatory test using measurements released after a specified preregistration cutoff.

### **14. The falsification criteria are logically incomplete**

- **Location:** `00-preregistration/hypothesis.md`, §§4–5
- **Severity:** Major

H1 requires both shrinking intervals and declining interval ratios as $S$ increases.

The following result is nevertheless possible:

$$
q_n=0.85,\qquad S_n\text{ increases}
$$

Intervals continue shrinking, but the interval ratio remains independent of $S$.

Other possible outcomes include a positive association with $S$ while the interval ratio remains below one.

The relationship between H1, H0 and the stated rejection criteria is therefore not exhaustive.

Furthermore, the criterion that external factors must fully explain the shrinking intervals establishes an unrealistically strong standard of evidence. A statistically insignificant coefficient does not establish absence of effect.

**Suggested fix:** Specify mutually exclusive hypotheses, a minimum meaningful effect size, uncertainty thresholds, statistical power and an explicit inconclusive-result category.

### **15. The project's self-measurement is not an observation of intelligence succession**

- **Location:** `01-literature/review.md`, §6; `logs/self-measurement.md`
- **Severity:** Major

The project records AI authorship and human interventions. It does not construct a successor AI system, measure an improvement in underlying capability, or observe a succession interval.

Consequently, its proportion of AI-written lines cannot be treated as an empirical observation of the main ISH mechanism.

It is an observation of AI-assisted research production.

Counting lines of text also gives disproportionate weight to implementation and writing while underweighting human decisions concerning research direction, model selection, resource allocation and approval.

**Suggested fix:** Keep self-measurement as a separate methodological experiment. Do not include it as evidence supporting or rejecting H1.

### **16. The literature search is transparent but insufficiently systematic**

- **Location:** `01-literature/review.md`, Method and §9
- **Severity:** Major

The review's source-type labels are useful. However, three agents checking a predetermined candidate list establishes citation verification, not comprehensive literature coverage.

There is no documented:

- Search strategy.
- Database coverage.
- Search-term list.
- Inclusion and exclusion criteria.
- Procedure for identifying contrary research.
- Method for assessing evidence quality.

The labels [P], [S] and [CR] describe provenance rather than scientific reliability. A primary corporate publication can be weaker evidence than an independent secondary synthesis.

**Suggested fix:** Record a reproducible search methodology and assess source provenance, methodological quality, independence and relevance separately.

### **17. Historical modes and capability generations are not equivalent**

- **Location:** `01-literature/review.md`, §§3.1 and 6
- **Severity:** Minor

Hanson's growth modes represent changes between distinct economic growth regimes. ISH's proposed generations represent successive threshold crossings on a continuous capability metric.

These are different statistical and conceptual objects.

A system undergoing consecutive capability doublings does not necessarily undergo a regime transition.

**Suggested fix:** Describe Hanson as a conceptual antecedent without implying that threshold-based generations reproduce his growth-mode framework.

## **Sources checked**

The following sources were independently checked against the review. Verification of a corporate claim means confirmation that it was published, not confirmation that the underlying measurement is accurate.

| Source | Assessment | Verification result |
| --- | --- | --- |
| METR, *Time Horizon 1.1* (January 2026) | Matches | Numerical estimates verified. Comparability limitations require greater emphasis. METR |
| METR, November 2026 capability update | Partial match | The 3.6-month estimate and uncertainty are correct. Evidence of acceleration is overstated. METR |
| Favaro & Clark, *When AI builds itself* (2026) [CR] | Partial match | Code share, 4× survey result and 52× optimization result confirmed. Important task-specific qualifications omitted. anthropic.com |
| OpenAI, *Research acceleration: The view inside OpenAI* (2026) [CR] | Matches | The 3.1 agent-workdays and human-intervention figures match. Work duration does not measure research contribution. OpenAI |
| Fortune, January 29, 2026 [S] | Matches | Anthropic spokesperson's reported code shares are accurately represented. Fortune |
| Pichai, Google Cloud Next 2026 [CR] | Matches | The 75% and earlier 50% claims are independently corroborated by Google's primary publication. blog.google |
| Alphabet Q1 2025 earnings transcript [CR] | Partial match | Well over 30% involved acceptance of AI suggestions. The review simplifies both magnitude and definition. abc.xyz |
| Nadella, LlamaCon 2025 [S] | Partial match | Original estimate was 20–30%, rather than simply 30%. TechCrunch |
| Davidson & Houlden (2025) | Partial match | Numerical results match, but the parameter definition and subjective uncertainty distribution need clarification. forethought.org |
| Besiroglu, Erdil & Ho (2024) | Matches | Stockfish estimate of 0.83, other software estimates and aggregate economic comparisons verified against the authors' summary. Epoch AI |
| Bloom et al. (2020) | Matches checked claims | Semiconductor $\beta$ estimate and eighteenfold increase in research effort corroborated. jenni.uchicago.edu+1 |
| METR, February 2026 productivity follow-up | Matches | Sample of 57 developers confirmed, along with significant measurement and selection problems. metr.org |

**Verification limitations:** Semafor's original article was inaccessible through my web retrieval tool. Its central claim was independently corroborated by Google's own announcement. I did not perform a full-text audit of every historical reference or reproduce the empirical results from their underlying datasets.

I found several incorrect or misleading interpretations, but no evidence of wholesale fabrication among the checked sources.

## **Missing literature**

The following omissions should be addressed before finalizing the literature review.

Priority 1**Trammell & Carey (2026). Scaling for Performance.**

Published December 17, 2026.

Directly examines the feasibility of a software-driven intelligence explosion and distinguishes training efficiency from useful AI performance. Its preferred estimates suggest that such an explosion may be less feasible than earlier analyses imply.

This is the most directly relevant recent theoretical counter-evidence I identified.

[Primary paper](https://epoch.ai/files/Scaling_for_Performance.pdf?utm_source=chatgpt.com) epoch.ai

Priority 1**METR (2026). Independent Assessment of AI R&D Acceleration at Anthropic.**

Directly investigates the phenomenon ISH proposes to measure, using internal data and independent evaluators. It provides both evidence of potential acceleration and substantial methodological qualifications.

[Assessment report](https://metr.org/anthropic-ai-rd-acceleration-assessment-oct-2026.pdf?utm_source=chatgpt.com) metr.org

Priority 1**Davidson, Halperin, Houlden & Korinek (2026). When Does Automating AI Research Produce Explosive Growth? Feedback Loops in Innovation Networks.**

NBER Working Paper 35155.

Extends single-sector growth models by distinguishing technological and economic feedback loops. It is directly relevant to the mathematical foundation of ISH.

The review already identifies it as an unverified lead. I independently verified its existence and central argument.

[Working paper](https://doi.org/10.3386/w35155?utm_source=chatgpt.com) nber.org

Priority 1**Owen (2026). Can AI automate AI R&D yet? Early evidence from InnovationEval: No.**

Epoch AI, October 2026, updated December 10.

Tests whether models can develop novel algorithmic improvements, rather than merely implement an existing solution. The results challenge the inference from strong coding performance to autonomous scientific innovation.

[Primary research](https://epoch.ai/publications/innovationeval?utm_source=chatgpt.com) Epoch AI

Priority 2**Nordhaus (2021). Are We Approaching an Economic Singularity? Information Technology and the Future of Economic Growth.**

A peer-reviewed investigation of conditions required for explosive economic growth. Its analysis emphasizes limited substitutability between computational and conventional economic inputs.

Its economic outcome is broader than ISH's capability outcome, but its theoretical objections remain relevant.

[Journal article](https://doi.org/10.1257/mac.20170105?utm_source=chatgpt.com) elischolar.library.yale.edu

Priority 2**Acemoglu (2024). The Simple Macroeconomics of AI.**

Presents a more conservative task-based analysis of AI productivity gains and questions generalizing from easily automated tasks to complex work.

This does not directly refute recursive AI improvement, but provides an important alternative to optimistic productivity extrapolation.

[Working paper](https://www.nber.org/papers/w32487?utm_source=chatgpt.com) nber.org

Priority 2**Daniotti, Wachs, Feng & Neffke (2026). Who is using AI to code? Global diffusion and impact of generative AI.**

Published in *Science*.

Independently estimates AI-generated code prevalence across millions of GitHub commits. It offers an alternative to corporate self-reporting and demonstrates why code-generation share and productivity improvements should be distinguished.

[Journal article](https://doi.org/10.1126/science.adz9311?utm_source=chatgpt.com) csh.ac.at

Priority 2**Epoch AI (2026). Toward an O*********NET for AI R&D.**

Develops a taxonomy of frontier AI development activities. Particularly useful for operationalizing $S$, distinguishing implementation from higher-level research activities, and establishing comparable measurements across laboratories.

[Taxonomy](https://epoch.ai/gradient-updates/toward-an-onet-for-ai-rnd?utm_source=chatgpt.com) Epoch AI

Additional foundational works that warrant inclusion or evaluation:

- Nick Bostrom (2014), *Superintelligence: Paths, Dangers, Strategies*, particularly optimization power, recalcitrance and different takeoff regimes.
- François Chollet (2019), *On the Measure of Intelligence*, regarding the distinction between task performance, generalization and intelligence.
- David H. Wolpert and William G. Macready (1997), *No Free Lunch Theorems for Optimization*, relevant to assumptions about generalized optimization capability, although not a direct refutation of intelligence acceleration.

The December 2026 paper by Trammell and Carey is especially important because it challenges the specific mathematical and empirical interpretation around which the current literature review is organized.

## **Points of agreement**

The review gets several important things right.

1. **The rejection of retrospective milestone charts.** Historical milestone selection is vulnerable to recency bias, inconsistent granularity and post-hoc construction.

2. **The restriction of ISH's empirical scope.** Biological evolution, human technological development and AI-assisted AI research should not be treated as observations of one homogeneous process.

3. **The conditional mathematical equivalence.** The derivation of $\alpha>1\iff r>1$ is valid within its stated simplified model.

4. **The distinction between capability and contribution.** The review correctly recognizes that research benchmarks alone cannot measure $S$.

5. **The recognition of diminishing returns and physical bottlenecks.** Recursive improvement does not inherently imply unlimited or explosive growth.

6. **The inclusion of negative productivity findings.** The METR developer-productivity studies are appropriate counter-evidence against simplistic claims about AI productivity.

7. **The notation change from **$r_n$** to **$q_n$**.** This is justified and prevents confusion between returns to research and generation-interval ratios.

8. **The explicit conflict-of-interest disclosure.** The author acknowledges its own presence in the evaluated data and its developer's commercial interest.

9. **The recommendation against claiming theoretical novelty.** Existing literature has extensively investigated recursive intelligence improvement and the conditions for explosive growth.

10. **The acknowledgement that insufficient data is a legitimate result.** This must remain a genuine possible outcome of the research, rather than an obstacle to producing a preferred conclusion.

The strongest potential contribution of ISH is not discovering a new law of intelligence succession. It is developing a transparent, reproducible methodology for determining whether measurable AI contributions to AI research are associated with accelerated capability development.

**Current evidential status: insufficient data to establish or reject the Intelligence Succession Hypothesis.**
