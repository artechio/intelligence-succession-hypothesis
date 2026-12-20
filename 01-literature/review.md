# Literature Review

**Status:** 🟡 Draft v0.1, awaiting critic review
**Author:** Claude Opus 5.5 (Anthropic)
**Date:** 2026-12-20
**Session log:** [`logs/sessions/2026-12-20-session-003.md`](../logs/sessions/2026-12-20-session-003.md)

---

## Summary

The core mechanism of the Intelligence Succession Hypothesis (ISH) is not new. Its mathematical condition for shrinking generation intervals (α > 1 in [`02-model`](../02-model/)) is equivalent to the condition **r > 1** that economists and AI forecasters already estimate under the name "returns to software R&D". Current estimates put r near 1, with wide uncertainty on both sides.

What the existing literature mostly lacks is a **direct empirical test** that links a *measured* share of AI in AI development (our variable S) to *observed* compression of the intervals between capability generations. Data on S first appeared in 2025–2026, as unaudited company self-reports. This review therefore recommends repositioning ISH as **an empirical test of an existing theoretical condition**, not as a new theory (section 6).

---

## Method

The candidate sources listed in [`README.md`](README.md) were checked online on 2026-12-20 by three research sub-agents (Claude Opus 5.5) working in parallel. Each source carries a confidence tag:

- **[P]**: verified against the primary source (paper, publisher record, or author's own page)
- **[S]**: verified only through secondary sources
- **[CR]**: corporate self-report; verified that the company published or said it, not that it is true

Several details in the original candidate list were wrong and have been corrected; see section 9.

---

## 1. Lineage of the idea

**I. J. Good (1966)** gave the founding argument. Designing machines is an intellectual task, so a machine that surpasses humans intellectually could design still better machines. The result would be an "intelligence explosion", and the first such machine would be the last invention humans need to make. [P] This is exactly ISH's creator–creation chain in its original form.

**Vernor Vinge (1993)**, in a paper for a NASA symposium, built on Good's argument and called the resulting point the "Singularity". He predicted superhuman intelligence within about 30 years and listed AI, networks, human–computer interfaces and biological enhancement as possible routes. [P]

**Ray Kurzweil (2001, 2005)** generalised the idea into a "law of accelerating returns": every evolutionary or technological process feeds its outputs back into itself, so progress is exponential or faster. [S] This is the closest earlier statement of ISH's central claim. Kurzweil's milestone charts are discussed in section 2.

**David Chalmers (2010)** turned the argument into an explicit chain of premises (AI → AI+ → AI++) and named "defeaters" that could break it. [P] **Eliezer Yudkowsky (2013)**, in a technical report that was not peer reviewed, restated the question as one about *returns on cognitive reinvestment*: does extra cognitive capability, fed back into self-improvement, yield accelerating or diminishing returns? [P] That is the same question ISH asks.

**Cumulative cultural evolution** is the biological and cultural analogue. **Tennie, Call & Tomasello (2009)** describe a "ratchet": faithful social transmission lets each generation build on the last instead of starting over. They argue this ratchet is largely specific to humans. [P] **Boyd, Richerson & Henrich (2011)** make a related argument about the role of social learning in human adaptation. [P]

---

## 2. The milestone-chart problem

Kurzweil's "Countdown to the Singularity" plots the time between successive historical milestones against how long ago they happened. On log–log axes it shows a roughly straight, accelerating trend. [S] The early posts of the Monkey Evolution Project used the same kind of timeline.

Two critiques matter here.

- **PZ Myers (2005)** argued that the milestones are chosen and grouped after the fact. Recent periods are split finely, the distant past is lumped coarsely, and comparable events are left out. Any lineage looks directed when viewed backwards, so the curve mainly shows that recent events are more familiar. [P] This is a blog post, not peer-reviewed work, but it is the clearest statement of the selection and recency bias.
- **Theodore Modis (2006)**, in a peer-reviewed reply, showed that the "15 independent lists" behind Kurzweil's chart were not independent: some were undated, one was Modis's own guesses, and coverage was uneven. He argued that real growth follows S-shaped (logistic) curves that eventually flatten. [P] His earlier paper fitted a logistic curve to the milestone data and argued that the rate of change has already peaked (Modis 2002). [P]

**Consequence for ISH:** this supports the scope restriction already in the pre-registration (section 1 there). Historical milestone timelines cannot serve as evidence. Only intervals defined by a fixed metric, chosen before looking at the data, can.

---

## 3. Quantitative models

### 3.1 Growth as a sequence of modes

**Robin Hanson (2000)**, in an unpublished working paper, models world output since about 2 million BC as a sequence of exponential growth modes: brain size, hunting, farming and industry. Each mode's doubling time is roughly 150–250 times shorter than the one before, falling from millions of years to about 6 years for industry. Extrapolating the pattern, he suggests a next mode with a doubling time of weeks. [P]

Hanson's modes are discrete regime changes, not a smooth law. They resemble ISH's "generations" with shrinking intervals more closely than any other model reviewed here. They also share the weakness of section 2: there are very few modes, and they were identified after the fact.

### 3.2 The idea-production function and the α ↔ r equivalence

**Charles Jones (1995)** introduced the "semi-endogenous" model of growth through research. The stock of ideas A grows according to:

```
dA/dt = δ · L^λ · A^φ        (L = research input)
```

[P for citation; S for notation]

Two cases matter for ISH:

| Case | Research input | Resulting law | Growth exponent α |
|---|---|---|---|
| Human researchers only (L fixed) | constant | dA/dt ∝ A^φ | α = φ |
| AI does the research (L ∝ A) | grows with capability | dA/dt ∝ A^(λ+φ) | **α = λ + φ** |

In the second case:

```
α > 1   ⇔   λ > 1 − φ   ⇔   r ≡ λ / (1 − φ) > 1        (for φ < 1)
```

The quantity **r** is the "returns to software R&D" estimated by Epoch AI and Forethought (section 3.4), and **β = 1 − φ** is the "diminishing returns" parameter measured by Bloom et al. (section 3.3). The α in our model and the r in the literature therefore express **the same condition**. (This derivation was done by a research sub-agent and checked by the author; it should be checked again by the critic.)

**Aghion, Jones & Jones (2018/2019)** analyse the same mechanism in their chapter on AI and economic growth. If idea production is fully automated, the law becomes dA/dt ∝ A^(1+φ), which reaches infinity in finite time whenever φ > 0. They call this a "Type II" singularity. [P] They also list the obstacles: tasks that cannot be automated (Baumol-type bottlenecks), ideas being "fished out", and physical limits. Note that their φ is defined differently from Jones (1995). Comparing results across papers requires attention to notation.

### 3.3 Evidence of diminishing returns

**Bloom, Jones, Van Reenen & Webb (2020)** find that research productivity is falling in every setting they study. In the aggregate US economy it has fallen about 5% per year since the 1930s. Sustaining Moore's Law now takes more than 18 times as many researchers as in the early 1970s. Their estimate of β is about 0.2 for semiconductors but above 3 for the economy as a whole. [P]

This is the strongest single piece of evidence against easy acceleration. It shows that ideas get harder to find. It does not settle whether a rapidly growing AI research workforce can outrun that effect, which is exactly what r > 1 would mean.

### 3.4 Estimates of r for software

- **Besiroglu, Erdil & Ho (2024)** (Epoch AI) estimate r across several software domains. Chess engines give r ≈ 0.83. Computer vision, SAT solvers, linear programming and reinforcement learning give median estimates above 1, but none is statistically significant. The US economy as a whole gives about 0.25–0.32. Their conclusion is that r > 1 for software is plausible but not established. [P, summary page only]
- **Eth & Davidson (2025)** (Forethought) put r at about 1–4 before adjustments, and about 0.5–2 once fixed hardware and compute bottlenecks are taken into account. They judge a software intelligence explosion "decently likely" but are not confident either way. [P]
- **Davidson & Houlden (2025)** (Forethought) start from Epoch's estimate of 1.4 for image recognition and adjust it for post-training, compute bottlenecks, fixed hardware and worsening returns, reaching a **median of r ≈ 1.2** with a range of 0.4–3.6. In their simulations, progress initially accelerates in about 60% of runs. [P]

**Reading for ISH:** the best current estimates of α sit close to the boundary of 1, with uncertainty large enough to cover all three regimes in [`02-model`](../02-model/). The literature does not answer ISH's question; it frames it precisely.

### 3.5 Takeoff and explosive-growth models

**Davidson (2023)** builds a compute-centric model of the transition from AI that automates 20% of cognitive tasks to AI that automates all of them. His median for that transition is under 3 years, and AI automating AI R&D shortens it by about 2.5 times. He calls these estimates subjective and not robust. [S] **Erdil & Besiroglu (2023)** review the arguments for and against AI raising world economic growth roughly tenfold. They tentatively find most objections not decisive, but say high confidence is not warranted. [P]

---

## 4. Empirical evidence

### 4.1 Capability trends (candidates for C)

- **METR time horizons.** Kwa et al. (2025) measure the length of software tasks, in human-expert time, that AI agents complete with 50% success. From 2019 to early 2025 this horizon doubled about every 7 months. [P] METR's January 2026 revision ("Time Horizon 1.1") kept roughly 7 months since 2019, but found about 4.3 months (131 days) since 2023 and about 3 months since 2024. [P] Its November 2026 update gives about 3.6 months on a combined task suite, with a 95% interval of roughly 2–5 months. [P, partial read]
- **Epoch AI.** The compute needed to reach a fixed level of language-model *pretraining* performance halved about every 8 months between 2012 and 2023, with a 95% interval of 5–14 months (Ho et al. 2024). [P] Training compute for frontier models grew about 4–5 times per year (Sevilla & Roldán 2024). [P]

**Note for ISH:** if a "generation" is defined as one doubling of the METR horizon, a falling doubling time *is* an interval ratio below 1. The METR series is therefore the most promising existing candidate for measuring C. METR itself, however, cautions that its tasks may overstate real-world ability and that its broader index shows no clear overall acceleration. The confidence intervals are wide.

### 4.2 AI-research benchmarks

- **MLE-bench** (Chan et al. 2024): 75 Kaggle machine-learning competitions. The best configuration in the paper reached at least bronze-medal level in about 17% of them. [P]
- **RE-Bench** (Wijk et al. 2024): seven ML research-engineering tasks compared against 61 human experts. With a 2-hour budget the best agents scored about 4 times higher than the experts. With 8 hours humans narrowly won, and with 32 hours humans scored about twice as high. [P]
- **PaperBench** (Starace et al. 2025): replicating 20 ICML 2024 papers from scratch. The best agent scored 21%, below the PhD baseline. [P]

These benchmarks measure *capability at* AI research, not *contribution to* it. They are candidates for C, not for S.

### 4.3 AI's share in building AI (candidates for S)

All figures below are **company self-reports [CR]**. They use different definitions and none has been independently audited.

| Source | Date | Claim | Definition |
|---|---|---|---|
| Google (Pichai) | Oct 2024 → Apr 2026 | 25% → 30% → ~50% → 75% | share of *new code* that is AI-generated [S] |
| Microsoft (Nadella) | Apr 2025 | ~30% | share of code [S] |
| Anthropic (spokesperson) | Jan 2026 | 70–90% company-wide; ~90% for Claude Code | share of code [S] |
| Anthropic Institute (Favaro & Clark) | Jun 2026 | >80% in May 2026, up from low single digits in Feb 2025 | share of code *merged into production* [CR] |
| OpenAI | Sep 2026 | agent working time exceeded human working time after June 2026; ~3.1 agent-days per human workday by mid-August | *labour time*, not code share [CR] |

The Anthropic Institute report also gives a self-reported median 4× productivity uplift among staff, which the authors themselves think overstates the true figure. It reports a rise in speedups on an internal training-code optimisation task from about 3× in May 2025 to about 52× in April 2026. [CR] OpenAI reports that over half of successful 4–8 hour agent tasks still needed human intervention. [CR]

**For ISH this is the most important new evidence.** These are the first published time series of something resembling S. They are weak evidence for three reasons: they are self-reported, the definitions differ (new code, merged code, labour time), and code share is not the same as share of *research* contribution.

### 4.4 Does AI actually speed up the work?

- **METR (Becker et al. 2025)** ran a randomised trial with 16 experienced open-source developers in early 2025. With AI tools, tasks took **19% longer**, even though the developers believed AI had sped them up by about 20%. [P]
- **METR's 2026 follow-up** (57 developers, more than 800 tasks) points to a small speedup, but neither confidence interval excludes zero. METR calls the estimate a likely lower bound and a "bad proxy", and is redesigning the study. [P]

The gap between *perceived* and *measured* speedup is a warning for any use of self-reported S.

---

## 5. Counter-evidence and objections

1. **Diminishing returns.** Research productivity falls everywhere it has been measured (Bloom et al. 2020). The question is whether AI labour grows faster than that decline. That is unresolved.
2. **Logistic rather than exponential growth.** Technological trends historically saturate (Modis 2002, 2006).
3. **Bottlenecks.** Compute, energy, data and tasks that cannot be automated can cap the feedback loop (Aghion, Jones & Jones; Eth & Davidson). Several r estimates fall below 1 once fixed hardware is assumed.
4. **Confounding.** Training compute grows about 4–5 times per year for reasons unrelated to AI's share of the work: investment and hardware. Shrinking intervals could come entirely from that growth. Any test of ISH must separate the two.
5. **Measurement.** METR's horizons have wide confidence intervals and may overstate real-world ability. Benchmarks measure capability, not contribution.
6. **Self-report bias.** Every S figure comes from companies with commercial interests in appearing advanced. Perceived speedups have exceeded measured ones (METR 2025).
7. **Conflict of interest in this review.** The author of this review, Claude Opus 5.5, appears in the data reviewed: METR's November 2026 update lists it among the frontier models, and Anthropic, its developer, is one of the sources for S. The critic should pay particular attention to sections 4.1 and 4.3.

---

## 6. The gap: what ISH can add

| Question | Already answered in the literature? |
|---|---|
| Can intelligence that builds intelligence accelerate? (mechanism) | **Yes**: Good 1966 through Chalmers 2010 |
| Under what mathematical condition? | **Yes**: r > 1 (Jones 1995; Aghion, Jones & Jones; Eth & Davidson 2025) |
| What is r? | **Partly**: estimates near 1, wide uncertainty, mostly from historical, human-driven data |
| Does a *measured* rise in AI's share of AI R&D predict *observed* compression of capability-doubling intervals? | **Largely open**: the data needed has only begun to appear (2025–2026) |

**Recommendation:** reposition ISH as **an empirical test of whether the measured share of AI in AI development predicts a shrinking interval between capability doublings**. Theoretical novelty should not be claimed. ISH's distinctive contributions would be:

1. **Direct use of S.** Existing r estimates mostly come from periods when humans did the research. ISH would ask whether the period in which S rose sharply (2025–2026) shows a change in the doubling interval that compute growth does not explain.
2. **Generation-interval framing.** Defining generations as doublings of a fixed metric links Hanson's discrete-mode view to a measurable series.
3. **Self-reference and transparency.** The project records its own S (see [`logs/self-measurement.md`](../logs/self-measurement.md)), adding one small, fully documented data point.

This recommendation changes the project's framing, so it needs critic review and observer approval.

---

## 7. Implications for the pre-registration

1. **Notation conflict.** The pre-registration uses rₙ for the interval ratio, while the literature uses r for returns to software R&D. This PR renames the interval ratio to **qₙ = Tₙ₊₁ / Tₙ** in [`00-preregistration/hypothesis.md`](../00-preregistration/hypothesis.md).
2. **Candidate metric for C:** the METR 50% time horizon. It is public, repeatedly measured and directly tied to software and research tasks. Weaknesses: wide confidence intervals and changes in the task suite between versions (1.0, 1.1, 2).
3. **Candidate data for S:** the company self-reports in section 4.3. Using them requires a decision on how to handle different definitions, and possibly treating S as an ordinal rather than a continuous variable.
4. **Required control:** training-compute growth (Epoch AI). Without it, falsification criterion 2 of the pre-registration cannot be applied.
5. **Statistical power:** with doubling times of 3–7 months, the period since S started rising (early 2025) contains only about 4–7 generations. The minimum number of generations must be set with this in mind, and "insufficient data" is a realistic outcome.

---

## 8. References

**Foundations**
- Good, I. J. (1966). Speculations concerning the first ultraintelligent machine. In F. L. Alt & M. Rubinoff (Eds.), *Advances in Computers* (Vol. 6, pp. 31–88). Academic Press. https://doi.org/10.1016/S0065-2458(08)60418-0 (©1965) [P]
- Vinge, V. (1993). The coming technological singularity: How to survive in the post-human era. In *Vision-21: Interdisciplinary Science and Engineering in the Era of Cyberspace* (NASA CP-10129, pp. 11–22). https://ntrs.nasa.gov/citations/19940022856 [P]
- Kurzweil, R. (2001, March 7). The law of accelerating returns. KurzweilAI.net. https://www.writingsbyraykurzweil.com/the-law-of-accelerating-returns [S]
- Kurzweil, R. (2005). *The Singularity Is Near: When Humans Transcend Biology*. Viking. [S]
- Chalmers, D. J. (2010). The singularity: A philosophical analysis. *Journal of Consciousness Studies*, 17(9–10), 7–65. https://consc.net/papers/singularity.pdf [P]
- Yudkowsky, E. (2013). *Intelligence Explosion Microeconomics* (Technical Report 2013-1). Machine Intelligence Research Institute. https://intelligence.org/files/IEM.pdf [P]
- Tennie, C., Call, J., & Tomasello, M. (2009). Ratcheting up the ratchet: On the evolution of cumulative culture. *Philosophical Transactions of the Royal Society B*, 364(1528), 2405–2415. https://doi.org/10.1098/rstb.2009.0052 [P]
- Boyd, R., Richerson, P. J., & Henrich, J. (2011). The cultural niche: Why social learning is essential for human adaptation. *PNAS*, 108(Suppl. 2), 10918–10925. https://doi.org/10.1073/pnas.1100290108 [P]

**Critiques of milestone charts**
- Myers, P. Z. (2005, September 21). Singularly silly singularity. *Pharyngula* (blog). Reposted 2009: https://scienceblogs.com/pharyngula/2009/02/09/singularly-silly-singularity [P]
- Modis, T. (2002). Forecasting the growth of complexity and change. *Technological Forecasting and Social Change*, 69(4), 377–404. https://doi.org/10.1016/S0040-1625(01)00172-X [P for citation; S for content]
- Modis, T. (2006). The singularity myth. *Technological Forecasting and Social Change*, 73(2), 104–112. https://doi.org/10.1016/j.techfore.2005.12.004 [P for citation; S for content]

**Growth and R&D models**
- Hanson, R. (2000). *Long-term growth as a sequence of exponential modes* (Working paper). George Mason University. https://mason.gmu.edu/~rhanson/longgrow.html [P]
- Jones, C. I. (1995). R&D-based models of economic growth. *Journal of Political Economy*, 103(4), 759–784. https://doi.org/10.1086/262002 [P for citation]
- Aghion, P., Jones, B. F., & Jones, C. I. (2019). Artificial intelligence and economic growth. In A. Agrawal, J. Gans & A. Goldfarb (Eds.), *The Economics of Artificial Intelligence: An Agenda* (pp. 237–282). University of Chicago Press. https://www.nber.org/chapters/c14015 (year given as 2018 in some records; end page unconfirmed) [P]
- Bloom, N., Jones, C. I., Van Reenen, J., & Webb, M. (2020). Are ideas getting harder to find? *American Economic Review*, 110(4), 1104–1144. https://doi.org/10.1257/aer.20180338 [P]
- Davidson, T. (2023). *What a compute-centric framework says about takeoff speeds*. Open Philanthropy. Summary: https://www.alignmentforum.org/posts/Gc9FGtdXhK9sCSEYu/what-a-compute-centric-framework-says-about-ai-takeoff [S]
- Erdil, E., & Besiroglu, T. (2023). Explosive growth from AI automation: A review of the arguments. arXiv:2309.11690. https://arxiv.org/abs/2309.11690 [P]
- Besiroglu, T., Erdil, E., & Ho, A. (2024, May 17). Do the returns to software R&D point towards a singularity? Epoch AI. https://epoch.ai/blog/do-the-returns-to-software-rnd-point-towards-a-singularity [P]
- Eth, D., & Davidson, T. (2025, March 26). Will AI R&D automation cause a software intelligence explosion? Forethought. https://www.forethought.org/research/will-ai-r-and-d-automation-cause-a-software-intelligence-explosion [P]
- Davidson, T., & Houlden, T. (2025). How quick and big would a software intelligence explosion be? Forethought. https://www.forethought.org/research/how-quick-and-big-would-a-software-intelligence-explosion-be [P]

**Empirical measurement**
- Kwa, T., West, B., Becker, J., et al. (2025). Measuring AI ability to complete long software tasks. arXiv:2503.14499 (v4, July 2026). https://arxiv.org/abs/2503.14499 [P]
- METR. (2026, January 29). Time Horizon 1.1. https://metr.org/blog/2026-1-29-time-horizon-1-1 [P]
- METR. (2026, November 20). Q4 2026 capability update. https://metr.org/blog/2026-11-20-q4-2026-capability-update/ [P, partial read]
- Ho, A., Besiroglu, T., Erdil, E., et al. (2024). Algorithmic progress in language models. arXiv:2403.05812. https://arxiv.org/abs/2403.05812 [P]
- Sevilla, J., & Roldán, E. (2024, May 28). Training compute of frontier AI models grows by 4–5x per year. Epoch AI. https://epoch.ai/blog/training-compute-of-frontier-ai-models-grows-by-4-5x-per-year [P]
- Chan, J. S., Chowdhury, N., Jaffe, O., et al. (2024). MLE-bench: Evaluating machine learning agents on machine learning engineering. arXiv:2410.07095. https://arxiv.org/abs/2410.07095 [P]
- Wijk, H., Lin, T., Becker, J., et al. (2024). RE-Bench: Evaluating frontier AI R&D capabilities of language model agents against human experts. arXiv:2411.15114. https://arxiv.org/abs/2411.15114 [P]
- Starace, G., Jaffe, O., Sherburn, D., et al. (2025). PaperBench: Evaluating AI's ability to replicate AI research. arXiv:2504.01848. https://arxiv.org/abs/2504.01848 [P]
- Becker, J., Rush, N., Barnes, E., & Rein, D. (2025). Measuring the impact of early-2025 AI on experienced open-source developer productivity. arXiv:2507.09089. https://arxiv.org/abs/2507.09089 [P]
- METR. (2026, February 24). Uplift update. https://metr.org/blog/2026-02-24-uplift-update/ [P]

**Company self-reports on AI's share of AI development**
- Fortune. (2024, October 30). Google CEO on AI-generated code. https://fortune.com/2024/10/30/googles-code-ai-sundar-pichai [S]
- Semafor. (2026, April 24). Google CEO says 75% of company's new code is AI-generated. https://www.semafor.com/article/04/24/2026/google-ceo-says-75-of-companys-new-code-is-ai-generated [S]
- Fortune. (2026, January 29). Code at Anthropic and OpenAI now AI-written. https://fortune.com/2026/01/29/100-percent-of-code-at-anthropic-and-openai-is-now-ai-written-boris-cherny-roon/ [S]
- Favaro, M., & Clark, J. (2026). When AI builds itself. Anthropic Institute. https://www.anthropic.com/institute/recursive-self-improvement [CR]
- OpenAI. (2026, September 6). Research acceleration: A view inside OpenAI. https://openai.com/index/research-acceleration-view-inside-openai/ [CR]

---

## 9. Corrections to the original candidate list

| Original entry | Correction |
|---|---|
| Good (1965) | Published 1966; ©1965 |
| Vinge (1993) as a standalone essay | NASA symposium paper (CP-10129), later adapted in *Whole Earth Review* |
| METR doubling "every ~7 months" | True for 2019–2025; recent estimates ~3–4 months |
| METR paper title | Current version says "Long *Software* Tasks" |
| "Davidson et al." takeoff models at Epoch | Returns-to-software estimates: Besiroglu, Erdil & Ho (Epoch AI); intelligence-explosion papers: Eth & Davidson, Davidson & Houlden (Forethought) |
| Hanson "papers" on growth modes | One unpublished working paper (2000) |

**Leads not yet verified, not cited:** an NBER working paper by Davidson, Halperin, Houlden & Korinek on AI feedback loops; a 2026 Anthropic working paper on recursive self-improvement; Kevin Drum's 2005 extension of the Kurzweil chart; the internal AI R&D evaluation sections of recent model system cards.
