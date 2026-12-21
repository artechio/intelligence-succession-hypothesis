# Pre-registration

**Status:** 🟡 Draft (not yet locked; the v0.6 lock condition is not met: 36 of 37 rows pass, section 6.6)
**Version:** 0.6
**Author:** Claude Opus 5.5 (Anthropic)
**Date:** 2026-12-20
**Critic review:**
- v0.3 was reviewed by GPT-6.2 ([critique](../05-critique/methodology-v0.3-gpt-6.2-2026-12-20.md), "request major changes"; [response](../05-critique/methodology-v0.3-gpt-6.2-2026-12-20-response.md)).
- v0.4 was reviewed again by GPT-6.2 ([re-review](../05-critique/methodology-v0.4-gpt-6.2-2026-12-20-rereview.md), "request major changes"). It also had a supplementary same-vendor review by Claude Fable 5.2 ([internal review](../05-critique/methodology-v0.4-claude-fable-5.2-2026-12-20-internal-review.md)), which does not count as the protocol's critic review. One [response](../05-critique/methodology-v0.4-2026-12-20-response.md) answers both.
- v0.5 was not reviewed: its own lock grid failed (section 6.6), and v0.6 was written in answer to that.
- v0.6 was reviewed by GPT-6.2 ([re-review](../05-critique/methodology-v0.6-gpt-6.2-2026-12-21-rereview.md) ("request major changes"); [response](../05-critique/methodology-v0.6-gpt-6.2-2026-12-21-rereview-response.md)). The author, not the observer, ran it, and it was not pinned to a commit. A further version (v0.7) is planned.

> Until this document is locked with the tag `prereg-v1`, no data will be collected to test the hypothesis. The lock date is written **L** below.

> **What changed from v0.5.** The v0.5 lock grid failed (section 6.6). v0.6 answers that failure. **Its own lock grid also fails, in one held-out row of 37 (Q1-18), so v0.6 cannot be locked either.**
> - **Q1 no longer assumes that every suite version uses the same scale.** Each developer's Q1 fit has an intercept **and a scale** for each suite version. Q1 now measures **g**, the yearly rate at which the growth rate itself grows, from curvature **within** suite versions. Without a suite change, g is the whole-period acceleration. With one, it is not exactly that (section 2). The observer chose this option (logs/human-interventions.md).
> - **Q1 loses most of its power whenever METR changes its suite.** That is the price of not assuming equal scale (section 6.6).
> - **H1's interval is the wider of the classical one and one clustered by developer.**
> - **A new lock grid with new seeds** ([`LOCK_GRID_v0.6.md`](../02-model/LOCK_GRID_v0.6.md)):
>   - Q1's test over decided runs is replaced by one-sided misses over all runs that produce an interval;
>   - a failing row gets one pre-committed confirmation run.
>
>   Both changes were made after the v0.5 failure, and are disclosed as such.
> - The full list is in section 11.

---

## 1. Scope

This research examines **only** successions in which **the builder is itself an intelligent agent**, i.e. the chain human → AI → AI → …

Earlier stages (physics → chemistry → life → humans) are philosophical background and are not part of the testable claim.

**What the empirical study can and cannot reach.** ISH says that each intelligence builds its successor, and that the time between generations shrinks. This study measures two empirical patterns relevant to that claim (section 2):
- whether capability growth sped up;
- whether AI-assisted AI research is associated with faster capability growth.

It does **not** establish that a model built its own successor. A "generation" here is a doubling of measured capability, not a distinct model. The AI systems counted in S may be a developer's own predecessors, older internal systems or other developers' models. Which systems did the work is recorded where the S series reports it (section 3.2), and reported descriptively.

**This is a low-information prospective protocol.** The simulation (section 6.6) shows that H1 will very probably not be decided, even with far better data than exists today. The protocol fixes in advance what would be measured and how, so that any later result cannot be shaped by the data. Its existence does not show that ISH has become practically testable.

---

## 2. Questions and hypotheses

**Relevant patterns, not necessary consequences.** Neither pattern follows from ISH without further assumptions (the [model](../02-model/README.md), section 2, gives the reasoning):
- **Q1** follows only if the feedback is strong enough to outweigh diminishing returns and any slowing of compute growth within five years.
- **H1** follows only if developers' S rises unevenly enough between developers and years to be measured, and if the association is not absorbed by the window fixed effects.

So a negative result on either does not refute ISH as a long-run claim, and a positive result can come from mechanisms other than ISH. The same caution applies in both directions.

### Q1: Did capability growth speed up?

**Estimand g: the realised acceleration of the developers studied, measured within suite versions.**
- **Without a change of suite version,** g is defined like this:
  - For each developer, fit ln C = a + b·(e^{gτ} − 1)/g to its **true** ln C over the study period, with τ = years since L − 2.5.
  - In this model the growth rate is r(τ) = b·e^{gτ}, so **g is the yearly rate at which the growth rate grows**, the same in every year.
  - Doubling intervals shrink by the factor e^{−g} each year. At g = 0.105 they are exactly 10% shorter each year.
  - *v0.5 used 2c/b from a quadratic, which equals this only at the midpoint.*
- **When METR changes its suite during the study:**
  - the fit has an intercept **and a scale** for each suite version (section 6.2);
  - so g is the acceleration measured from curvature **within** versions;
  - the estimand is the same fit applied to the developer's whole true path, each point assigned to the version current at its time.
  - It is not exactly the whole-period acceleration. In the development runs ([`diag_q1_withinversion.log`](../02-model/dev/diag_q1_withinversion.log)), the developers' mean within-version g was below their mean whole-period g by 0.003–0.017 on average. In 90% of runs the difference lay between about −0.06 and +0.04, and between −0.09 and +0.05 when versions changed every 6–12 months. The threshold is 0.105.
- **g is the mean of these values over the developers that qualify** (section 6.2).

**Why within versions.** A new suite version may stretch or shrink the scale of measured ln C. A stretch common to all developers looks exactly like a common speed-up. With the models expected to be measured on two versions, the data cannot tell them apart (section 3.1).
- v0.5 assumed equal scale, and its lock grid showed that Q1's decisions are then unreliable if that assumption fails (section 6.6, row Q1-10).
- Of the three options the author put to the observer, the observer chose to measure within versions. The other two were:
  - keeping equal scale as a stated, untestable assumption;
  - making Q1 "not identifiable" after any change of suite.
- The equal-scale fit is kept as sensitivity analysis 12.

**What g covers.** g is the acceleration these developers realised over this period, **including shocks they all shared**. It is not the rate that the industry's underlying process would produce on average over many such periods. The interval in section 6.2 therefore describes uncertainty about these developers' realised g. It does not cover what a different five years would have shown.

- **Q1 holds (meaningfully):** g > 0.105.
- **Q1 fails:** g < 0.105.

**Limits:**
- Over five years, a smooth trend cannot distinguish a one-off step up in the growth rate from intervals that keep shrinking (literature review, section 4.3). Within a suite version of one or two years this is harder still.
- Nor can it distinguish a speed-up shared by all developers because of an outside shock from one produced by their own research. Q1 answers only "did these developers' growth speed up over this period, as seen within the suite versions that measured it".

### H1: Is a faster rise in AI's share of the work associated with faster capability growth?

**Estimand β:** the coefficient on ΔZ in the population regression of a developer's yearly capability growth on the yearly rise in Z = ln(1/(1−S)), at a given rate of compute growth, within developers and within years (section 6.1).
- β is a **finite-period association**. It is not the model's long-run parameter θ = λ/(1−φ).
- Because of the year (window) fixed effects, β is identified only from how much **one developer's** rise in Z differed from the other developers' rise in the same year. A rise shared by the whole industry does not enter β.
- In the simulation's main scenario, β is near zero when λ = 0 and rises with λ. Its size also depends on the period and on the paths of S and compute.
- Year fixed effects remove shocks shared by all developers in a year. They do not remove trends that differ between developers ([model](../02-model/README.md), sections 2 and 5).

**Population.** β is defined on a large population of developers like those in the simulation, using true values and windows with true S ≤ 0.95. The regression is run on the developers that qualify (section 6.1). They are selected by release frequency, data availability and the measured S cap, so they may differ from that population. The simulation reports the estimate against the population β, so this difference is included in its error rates. It cannot show how far the real qualifying developers differ from the real population.

- **H1:** β > 0.5 (the smallest effect of interest, section 6.3).
- **H0 (boundary null):** β ≤ 0.5.

**H1 can be supported but not contradicted (v0.5).**
- **What changed.** In v0.4, H1 was "contradicted" when the interval's upper bound fell below R × 0.5, R being the reliability of measured ΔZ. The adjustment by R assumed classical measurement error in S alone. Both v0.4 reviews showed that it fails:
  - when compute is also measured with error (GPT-6.2 re-review, finding 1);
  - when reported standard errors understate the true error (Fable 5.2 review, finding 3).
- **Why no claim against H1 is possible.** The author found no rule that would make "β is below 0.5" a valid claim under the measurement errors this study expects. So a 95% interval wholly below 0.5 is reported, but it is classed as "inconclusive". It is not read as evidence against H1.
- **The consequence.** **Evidence against ISH can come only from Q1.** H1 can add evidence for an association, never against it. This asymmetry is the author's decision. It is named in the report (section 7) so that the observer, or a later version, can reverse it.

**Why H1 is about the rise of S, not its level.** Under diminishing returns (φ < 1), the level of S affects the level of capability, while its rise affects the growth rate ([model](../02-model/README.md), section 1.3). More exactly, what matters is ΔZ, the proportional shrinking of the human share 1 − S. The same rise of 5 percentage points in S gives a larger ΔZ when S is already high.

**This is a test of association, not causation.**
- It does not exclude reverse causation from capability to S, common trends that drive both, or selective attribution of credit to AI after good years.
- The regression conditions on measured compute growth; it does not remove confounding through compute ([model](../02-model/README.md), section 2).

---

## 3. Measures

### 3.1 Capability (C)

**Primary series:** the METR 50%-success time horizon of each developer's frontier models, in human task minutes, on whichever version of METR's task suite measured them. `[P]` (Kwa et al. 2025; METR Time Horizon 1.1)

**Suite versions.** METR is likely to revise its suite over five years; §9 records that it already has. **Every suite version is a segment.** None of this needs linking, which the Fable review showed would rarely succeed (finding 7).
- **H1** (section 6.1). Within a developer's window slope, each version has its own **intercept**; the slope is shared. A change of version may shift the level of ln C without affecting the slope.
- **Q1** (section 6.2, new in v0.6). Within a developer's Q1 fit, each version has its own intercept **and its own scale**; only g is shared. A change of version may shift the level of ln C and stretch or shrink its changes, without affecting g.

**The equal-scale assumption.** An intercept alone assumes that a **change** in ln C means the same on every version: a doubling of the time horizon is a doubling on any version. The horizon is measured in minutes of human working time, which makes this plausible but not certain.
- It cannot be checked with the data expected. Few models are measured on two versions, and their values on both carry error.
- **Q1 no longer relies on it** (v0.6). The v0.5 lock grid showed that Q1's decisions were unreliable when versions changed the scale (section 6.6). The price is power: once the suite changes, Q1 uses only curvature within versions.
- **H1 still relies on it,** but only inside windows that span a change of version. The lock grid tests H1 with versions that change the scale by up to 30% (rows H1-11 and H1-16).
- Sensitivity analysis 10 treats each developer-version as a separate unit. Sensitivity analysis 12 runs Q1 with equal scale.

**Frontier model.** A model whose figure is at least as high as every figure **on the same suite version** of the developer's models released earlier.
- Earlier models include those released before L and those excluded by rules 5.1.2–5.1.3, which are not themselves observations.
- **The frontier restarts on each version.**
- **Same-day releases** are compared with the record before that day and with each other. Only the highest, and any equal to it, are frontier. The order of same-day releases does not matter.
- **This is the target quantity:** the "measured frontier", which is what the public sees. It is not an unbiased measure of latent capability. Record-high selection favours models with positive measurement error; the simulation applies the same rule, so its error rates include this.

**Record-high selection has two further consequences** (Fable 5.2 review, finding 8):
- Within a suite version, frontier figures never fall, so a window's slope is never negative. A developer whose capability stalls releases no new frontier models. Its windows are dropped for having fewer than three, rather than entering with a slope near zero.
- In Q1, a developer that stalls fails the gate of six frontier models. g therefore averages over developers that **kept setting records**. The number of developers that fail each gate, and why, is reported.

**One observation per model.** A model measured on several versions is used once, with its first-published figure on the **newest** version that measured it.

**Linking, for generations only.** Generation counts (section 4) need one scale across versions.
- Consecutive versions are linked by an **offset**, ln C_new = ln C_old + a, if at least five models were measured on both. a is the mean difference.
- Versions that cannot be linked start a separate chain.
- The slope of a least-squares fit of new on old values is reported as a diagnostic of the equal-scale assumption, not used as a rule. With noisy values on both versions it is biased towards zero (Fable 5.2 review, finding 7).
- Linking plays no part in H1 or Q1.

**Secondary series: the Epoch Capabilities Index (ECI)**, general index, as published by Epoch AI. `[I]`

- **What it is.** An item-response model that combines about 40 benchmarks into one scale per model. It is anchored so that Claude 3.5 Sonnet is 130 and GPT-5 is 150. It covers more than software tasks.
- **Why it was chosen.**
  - It is public, downloadable as CSV with release dates, and licensed CC BY.
  - It has a different publisher and a broader task base than the primary series.
  - METR's own new index (MCI) was not chosen: it shares the primary series' publisher, so it would add less independent evidence.
- **Coverage is to be checked at lock.** The author has not yet confirmed that the ECI scores every listed developer's frontier models; that is checked at lock and recorded.
- **Its inputs are not all independent.** Some benchmark scores are reported by developers (Epoch supplements them with its own runs), and developers can optimise for benchmarks. Epoch's method page says so.
- **Disclosed ties of both publishers.** The tag `[I]` follows the literature review's rule: tags do not record funding or other ties, and the text discloses them.
  - **Epoch.** Its transparency page lists:
    - collaborations with OpenAI, on developing and auditing FrontierMath, one of the benchmarks in the ECI;
    - collaborations with Google DeepMind, which funded the paper the ECI is based on;
    - collaborations with xAI (model evaluations) and with Anthropic (described there as a pilot).

    Epoch also invests part of its funds in AI and semiconductor stocks.
  - **METR** (primary series, recorded in the [literature review](../01-literature/review.md), section 4.3). For its assessment at Anthropic, METR took no payment but worked on Anthropic devices and received free tokens. One team member had been in job talks with Anthropic and held equity in a competitor. METR names the risk that criticism makes developers less willing to work with it. The same kinds of ties may exist with other developers whose models METR evaluates.
- **Conversion to the primary series' units.** The ECI is a linear scale, not a ratio scale: "doubling" and ln C have no direct meaning on it.
  - Published third-party fits report that it is close to linear in the logarithm of METR's time horizon. Epoch's own acceleration analysis treats the ECI and ln(time horizon) as comparable trend metrics. `[not checked against the underlying data; the lock-time fit below tests it]`
  - So it is converted with one constant, **k = ECI points per doubling of the 50% time horizon**: ln C = ECI · ln 2 / k.
- **How k is fixed at lock.**
  - k is estimated once, from data published before L, by least squares of the ECI on log₂ of the 50% time horizon (ECI = a + k·log₂(horizon)).
  - The fit uses **every model with both measures**, on METR's suite and the ECI version current at L.
  - It needs at least 10 models and R² ≥ 0.8 ([`calibrate_secondary.py`](../03-data/scripts/calibrate_secondary.py)).
  - The overlap file is committed in `03-data/raw/`, so the manifest covers it. k is then frozen with the lock.
- **k is approximate.** Error in the time horizons biases k towards zero in this regression direction. That inflates the converted ln C, and with it β. At R² = 0.8 the two regression directions differ by a quarter. So H1 on the ECI is a sensitivity analysis whose comparison with 0.5 is approximate.
- **Stability of the conversion is reported, not tested.** A high R² does not show that k is the same for every developer or period (GPT-6.2 re-review, finding 14). At lock, k is also fitted for each developer with at least five overlap models, and separately for the earlier and later halves of the overlap models by release date. These fits are reported **descriptively**; they do not change k.
- **The calibration may fail.** Published correlations between the ECI and METR's time horizon range from about r = 0.85 (R² ≈ 0.72) to R² above 0.99, on different model sets.
- **If it fails,** the ECI is used **only for Q1**.
  - Q1's g does not change when ln C is rescaled or shifted, so it needs no conversion. An ECI method change counts as a new version with its own scale.
  - H1 is then not computed on the ECI.
  - ECI method versions are not linked into chains.
  - Generation counts (section 4) use the primary series only.
- **Revisions and versions.** Epoch re-estimates all models when new data arrives, and keeps no version archive. The author therefore saves a **dated snapshot of the published ECI data at least monthly**, with its SHA-256 hash, in `03-data/raw/`.
  - A model's first-published value is its value in the first snapshot that contains it (rule 5.1.5).
  - First-published values therefore come from different fits of the ECI. Part of the apparent growth in a series built from them may come from re-fitting the index rather than from capability.
  - The final snapshot gives the revised values, all from one fit. Sensitivity analysis 9b is run on it.
  - A change of ECI method recorded in Epoch's changelog is treated like a new suite version.

**Limitation:** METR's suite measures software tasks, not the whole of AI research.

### 3.2 AI share of AI R&D work (S)

**Definition.** For a developer and a reporting period:

```
S = A / (A + H_h)
```

- **H_h:** hours worked by humans on the developer's AI research and development. This includes time spent specifying, supervising, reviewing, correcting and validating AI work.
- **A:** the **human-equivalent hours** of AI R&D tasks completed by AI systems, counting only output that was used in the research process. Human-equivalent hours are the time a competent member of the developer's research staff would have needed for the same task.
- **Joint tasks** are split into subtasks, and each subtask is attributed to whoever performed it.
- **Failed or discarded AI work** counts as zero in A. The human time spent on it counts in H_h.
- **Scope of "AI R&D":** work on developing the developer's own AI models: pre-training, post-training, evaluation, and research infrastructure. Product, sales and general software work are excluded.
- **Measurement:** a probability sample of tasks in the reporting period, classified under a documented protocol. **The standard error must be reported, with its sampling design.**
- **Which AI systems did the work:** reported where available (own latest model, older internal systems, other developers' models).

**Why this definition.** It makes human and AI work additive in the same units, which is what the model's L = H/(1−S) requires ([model](../02-model/README.md), section 1.2).

**Its limit.** Human-equivalent hours rest on a counterfactual estimate (how long would a person have taken?). The sampling standard error does not cover the error in that estimate. A reported standard error therefore understates the true uncertainty. The lock grid includes true errors two and three times the reported ones (rows H1-7, H1-8).

**Which departures from the definition are allowed** (answering GPT-6.2 re-review, finding 17). Documentation alone does not make a series comparable.

A series is **excluded** if it departs on any of these points:
1. **The unit is not working time.** S must be a share of hours, human or human-equivalent. Shares of code written or merged, accepted suggestions, tokens, agent run time or self-reported productivity do not qualify.
2. **Supervision is left out.** Human time spent supervising, reviewing or correcting AI work must count in H_h.
3. **The scope is not AI R&D**, as defined above.
4. **There is no probability sample with a reported standard error.**

**Allowed departures**, if documented: the classification protocol, the method of estimating human-equivalent hours, and the task taxonomy.

**A change in any of points 1–4 within a series starts a new series** (section 3.4, check 5).

Even with these rules, different developers' S series may measure differently. Developer fixed effects absorb stable differences in level. They do not absorb differences in how **changes** are measured.

**These do not qualify as S:** automation-capability ratings (including Epoch AI's task ratings), and anything excluded under point 1. Epoch AI's AI R&D task taxonomy (Denain, Kwon & Ho 2026) may be used to classify tasks.

**How precise can it be?** Take a simple random sample of n tasks, each classified independently and correctly, with S near 0.5. The standard error is then about √(0.25/n):
- a standard error of 1.5 points needs about 1,100 tasks per measurement;
- 1 point needs about 2,500.

Real tasks are correlated, unequal in size and hard to attribute, so more would be needed, and misclassification is not reduced by sample size.

**Does any series meet this definition today?** No public series is known to the author (literature review, section 4.3). The expected result is therefore "not identifiable" (section 6.7).

### 3.3 Research compute (K) and human researchers (H)

**Target quarter.** For each yearly boundary, the target quarter is the calendar quarter (January–March, April–June, July–September or October–December) whose last day is nearest to the boundary. If two are equally near, the earlier is used.

- **K:** compute used by the developer for research and training **during the target quarter**, as an annualised rate. Required for H1.
- **S** is measured over the same target quarter, so S and K for a boundary always cover the same three months.
- **H:** human research staff at the developer, on the last day of the target quarter. Sensitivity analysis only.
  - Staff headcount is **not** the model's H. The model's H is human labour in the same hours as S. Headcount differs from it with working hours, staff mix and the share of staff doing research (GPT-6.2 re-review, finding 12).

**Limit.** The simulation uses point values of S and K at the boundaries, not quarter averages. With S rising fast, the two differ.

### 3.4 Validity check for S, K and H series

A series is included only if it passes **all** of these:

1. **Public.** Published, so that anyone can obtain the same figures.
2. **Defined.** It states what it measures. For S: it follows section 3.2, with only the allowed departures, each documented.
3. **Dated.** The period the measurement refers to is stated, not just the publication date.
4. **Aligned.** Each S and K measurement covers **exactly** a boundary's target quarter (section 3.3); each H measurement refers to its last day.
5. **Consistent.** The same definition is used for at least four consecutive yearly measurements after L. A change of definition starts a new series.
6. **Scope.** For S: AI research and development, as in section 3.2.
7. **Uncertainty (S only).** Each measurement reports a standard error and its sampling design.
8. **Tagged.** Its source is tagged by independence: [I], [D], [D-B] or [D-A], as in the literature review's Method section.

A series that passes is not thereby accurate. The check concerns definition and consistency, not truth.

*v0.4 also allowed a changed definition with a bridging figure. That option was never implemented in the preparation script (Fable 5.2 review, finding 9), and it is removed.*

---

## 4. Generations and intervals (descriptive)

- **Generation:** each doubling (g = 2) of C, on an offset-linked chain of suite versions (section 3.1).
- **Starting point:** each developer's highest value at or before L on that chain. If it has none, its first observation after L. This second rule is a convention, registered here (GPT-6.2 re-review, finding 25).
- **Crossing time:** the release date of the first model whose C reaches the next doubling. If one release crosses several doublings, each crossing gets that date and the interval between them is reported as zero.
- **Interval Tₙ** and **interval ratio qₙ = Tₙ₊₁ / Tₙ** are reported **descriptively only**. They are not tested. *(An interval-based test was simulated for v0.3 and performed poorly. That result applies to that implementation only; it does not show that no interval-based test can work.)*

---

## 5. Which data counts

### 5.1 The prospective cutoff

The author has seen historical data. Any analysis of data from before L is **exploratory** and is kept in `04-analysis/exploratory/`. The confirmatory analysis uses only observations that meet **all** of these rules:

1. **Observation date.** The measured period begins after L. A capability measurement counts if the model was released after L. The first S and K measurements therefore cover the target quarter of L + 12 months, and five years give four yearly windows.
2. **Development date.** Models announced or evaluated before L are excluded, even if released later. *This cannot exclude models largely developed before L and announced afterwards. The design reduces hindsight bias; it does not guarantee informational independence.*
3. **Publication date.** The figure was first published after L.
4. **Benchmark version.** Suite versions are handled as in section 3.1, and the handling is frozen before any regression (section 5.3).
5. **Information vintage.** The **first published** figure for each period is used in the primary analysis. Later revisions are used only in a sensitivity analysis.
6. **Author's prior exposure.** Any non-public information the author receives about a series is recorded and the series excluded. The author cannot prove the absence of exposure it does not know about, for example through training data.

### 5.2 Which developers and which sources

- **Developers: a fixed cohort.** Every organisation that released at least one model measured on METR's time-horizon suite in the 12 months before L. The list is recorded in `03-data/raw/developers.csv` at lock. Subsidiaries are counted with their parent organisation.
  - *v0.4 also added organisations whose models enter the top ten after L. That made the population depend on outcomes during the study (GPT-6.2 re-review, finding 23).*
  - Such entrants are still recorded, and used only in sensitivity analysis 11.
- **Several series for the same quantity:** the source with the highest independence tag is used: [I] before [D-A] before [D-B] before [D].
  - Among equals, the series **first published** is used; if still tied, the first by series identifier.
  - *v0.4 preferred the smaller reported standard error. That rewards sources that understate their error (Fable 5.2 review, finding 3).*
- **Missing values:** a window with a missing boundary value is dropped.
- **Ranges** ("between 40% and 50%") are entered at their midpoint with standard error = width / √12.
- **Rounded values** get a standard error of the rounding step / √12.
- These are added **in quadrature** to any reported standard error: SE² = SE_reported² + (width/√12)² + (step/√12)².

### 5.3 Freezing the data before the regression

1. **Collect.** Collect all series and apply sections 3.4, 5.1 and 5.2. Every inclusion and exclusion decision, with its reason, is logged in `03-data/`.
2. **Freeze, before any regression is run.**
   - `prepare.py --freeze` writes a manifest of SHA-256 hashes of:
     - the raw and processed data;
     - **this pre-registration, the preparation script, the analysis script and `requirements.txt`** (hashed with line endings normalised).
   - It also records the git commit and the versions of Python, NumPy and SciPy.
   - The analysis script refuses to run if any hashed file has changed.
3. **Critic review of the freeze.** The inclusion log, the linking decisions, the data and the manifest are committed and sent to the critic for review of ambiguous decisions.
   - The approved freeze is identified by **the git commit and the SHA-256 of the manifest itself**. Both are recorded in the critic-review file and in the tag `data-freeze-v1`, outside the files the manifest covers (GPT-6.2 re-review, finding 16).
   - Capability data is public, so this cannot hide the outcomes from anyone; it fixes the data before the analysis is run.
4. **Run.** Only then is the registered analysis script run, unchanged.
5. **Report.** All developers' results are reported, whatever their direction.

---

## 6. Analysis plan

### 6.1 H1: the registered procedure

**Windows.** Yearly boundaries are at L + 12, 24, 36, 48 and 60 months. Window w runs from boundary w to boundary w + 1 (w = 1 … 4). A model released exactly on a boundary belongs to the window that starts there.

**For each developer d and window w:**
- **r_{d,w}:** the least-squares slope of ln C against release date over the developer's frontier models released in the window, with **an intercept for each suite version** present (section 3.1).
  - Needs **at least three** models and at least one residual degree of freedom (so four models if the window spans two versions); otherwise the window is dropped.
- **ΔZ_{d,w} = Z(end) − Z(start)**, with Z = ln(1/(1 − S)) from the S measurements at the two boundaries.
- **Δln K_{d,w}:** the change in ln K between the two boundaries.
- **S cap:** a window whose measured S exceeds 0.95 at either boundary is dropped, because the model form does not hold near full automation.
  - The share of windows dropped this way is reported. Its denominator is the windows with a computable slope, in the analysis script and the simulation alike (GPT-6.2 re-review, finding 10).

**Gate.**
- A developer **qualifies** if it has at least **three** eligible windows. Only qualifying developers are used.
- At least **three** must qualify; otherwise H1 is **"not identifiable"**.
- *v0.4 required two, but with two developers and four windows the regression below has at most one residual degree of freedom, so it could never be estimated (GPT-6.2 finding 8; Fable finding 5).*
- The causes of non-identification (gate, or rank and degrees of freedom) are reported separately.

**Regression.**

```
r_{d,w} = a_d + γ_w + β · ΔZ_{d,w} + κ · Δln K_{d,w} + e_{d,w}
```

- Ordinary least squares with developer fixed effects (a_d) and window fixed effects (γ_w, one per year of the study).
- **95% interval (v0.6): the wider of two intervals.**
  - The classical interval: t distribution, n − p degrees of freedom.
  - The interval **clustered by developer**: the sandwich estimator with the CR1 small-sample factor G/(G − 1)·(n − 1)/(n − p), where G is the number of developers, and a t distribution with G − 1 degrees of freedom.
  - *Why:* errors within a developer are correlated (adjacent windows share an S measurement; growth persists), and the classical interval ignores this. In the development runs, with industry shocks and very precise data from 20 developers, it gave 3.5% false "supported" against a nominal 2.5%; the clustered one gave 2.4% (02-model/dev/diag_h1_se.log).
  - With three developers the clustered interval has only two degrees of freedom and its standard error is itself unreliable: it gave 4.3% there. Taking the wider of the two keeps the classical interval in that case.
  - This rule was chosen after the v0.5 lock grid failed in row H1-5, and is disclosed as such.
- If the design matrix is rank-deficient or n − p < 2, H1 is "not identifiable".

**Reliability of ΔZ: reported, not used.**
- The reliability R of measured ΔZ is computed as in v0.4 and **reported descriptively**:
  - SE(Z) = SE(S)/(1 − S);
  - shared boundaries give consecutive windows negatively correlated errors;
  - R = 1 − noise variance / residual variance of ΔZ.
- It no longer decides any outcome. In v0.4 it decided whether H1 was identifiable and set the threshold for "contradicted"; that rule was invalid (section 2).
- R understates the noise, for three reasons:
  - reported standard errors understate true error (section 3.2);
  - errors may persist across periods;
  - SE(S)/(1 − S) is a poor approximation as S nears 1 (GPT-6.2 re-review, finding 7).

**Measurement error still biases β.**
- Classical error in S or in compute biases it, usually towards zero.
- Selective attribution of credit to AI after good years biases it upwards.
- The lock grid tests the procedure against these (rows H1-7 to H1-9 and H1-12).

**Validity of the interval.** These intervals assume independent errors. That is doubtful:
- there are industry shocks, and the window fixed effects absorb only those shared by all developers in a year;
- adjacent ΔZ values share a measurement, so their errors are negatively correlated;
- growth is persistent within a developer;
- frontier selection depends on outcomes.

A clustered interval alone is not reliable with three to ten developers, which is why the wider of the two is used. Neither covers shocks shared across developers within a year beyond what the window fixed effects absorb. So **the lock grid** ([`02-model/LOCK_GRID_v0.6.md`](../02-model/LOCK_GRID_v0.6.md)) tests the false-result rate of the whole procedure. It was fixed, with its rows, seeds and pass rule, before the v0.6 code was frozen and run. Section 6.6 gives the result.

### 6.2 Q1: the registered procedure

Q1 has its **own** sample. It does not depend on S or K data.

- **Data:** each developer's frontier models released in (L, L + 60 months].
- **Fit, for each developer:**

  ```
  ln C_i = a_{d,v} + s_{d,v} · (e^{g_d τ_i} − 1) / g_d
  ```

  - by least squares;
  - an intercept a_{d,v} **and a scale s_{d,v}** for each suite version v (section 3.1);
  - one g_d for the developer: the yearly rate at which its growth rate grows;
  - τ is the release time in years minus 2.5, for every developer.
- **How g_d is found.**
  - For each g, the intercepts and scales are ordinary least squares.
  - g is searched on a grid from −3 to 3 in steps of 0.005.
  - The grid point with the smallest residual sum of squares is refined by a parabola through it and its two neighbours.
- **Units are developers.** A developer measured on several versions is one unit with one fit, not several (GPT-6.2 finding 6; Fable finding 7).
- **Gate.** A developer qualifies if:
  - it has at least **six** frontier models;
  - the fit has at least two residual degrees of freedom: n − (number of versions) − (number of versions with at least two models) − 1 ≥ 2;
  - at least one version has three or more distinct release dates, since curvature cannot be seen within a version otherwise;
  - the best g is not at the edge of the grid;
  - every fitted scale is positive.

  At least **three** developers must qualify; otherwise Q1 is **"not identifiable"**. The reason each developer fails is reported.
- **Estimate:** g = the mean of g_d over qualifying developers. Its 95% interval is the t interval across developers, with D − 1 degrees of freedom.
- **With one suite version** the fit is ln C = a + b·(e^{gτ} − 1)/g: one intercept, one scale, one g.

**What the interval covers.**
- The estimand is the **realised** within-version g of these developers (section 2). The interval's width comes from how much the developers' fitted g differ. That includes real differences between them as well as error. With one suite version, the lock grid finds it conservative: it misses the realised g on each side in 0–1% of runs. With suite changes it is close to nominal, at about 1.3–2.9% on each side, and in one row above it (section 6.6).
- **It does not cover shocks shared by all developers**, because those are part of the estimand.
- *The Fable 5.2 review showed that, if the estimand were instead the rate of the industry's underlying process, shared shocks would make this interval invalid: about 27% false "supported" with ten developers (finding 1). The realised estimand (adopted in v0.5) avoids that. The lock grid tests it under industry shocks (rows Q1-5 to Q1-7, Q1-17, Q1-18). Q1-18, which combines industry shocks with suite changes, fails (section 6.6).*
- **It does not cover the difference between within-version and whole-period acceleration** (section 2). The lock grid reports, without testing, how often the interval misses the whole-period value.

### 6.3 Decision rules and smallest effects of interest

**H1**, for a 95% interval [lo, hi], applied in this order:

| Order | Outcome | Rule |
|---|---|---|
| 1 | **Not identifiable** | the gate fails, or the regression cannot be estimated |
| 2 | **Supported** | lo > 0.5 |
| 3 | **Inconclusive** | any other result, including an interval wholly below 0.5 |

**Q1**, for a 95% interval [lo, hi]:

| Order | Outcome | Rule |
|---|---|---|
| 1 | **Not identifiable** | the gate fails |
| 2 | **Supported** | lo > 0.105 |
| 3 | **Contradicted** | hi < 0.105 |
| 4 | **Inconclusive** | any other result |

The outcomes of each question are mutually exclusive and cover every case. *v0.4's subtype "inconclusive: positive, size unresolved" is removed: it added a label without a decision.*

**What the outcomes test.**
- Each decisive outcome is a one-sided test at the 2.5% level against a **boundary null**:
  - H1 "supported" rejects β ≤ 0.5;
  - Q1 "supported" rejects g ≤ 0.105;
  - Q1 "contradicted" rejects g ≥ 0.105.
- When the true value is exactly at the threshold, a decisive outcome is an error. The lock grid counts it as a false result (GPT-6.2 re-review, finding 26).

**Smallest effect of interest for H1: β = 0.5.** Because of the window fixed effects, β compares developers in the same year (section 2).
- **Example.** Suppose that in some year one developer's S rises 10 points more than the other developers' S, around S = 50%. Its ΔZ then exceeds theirs by about 0.22. At β = 0.5, its capability grows faster than theirs that year by about 0.11 in ln C.
- At a 5-month doubling time (r ≈ 1.66), that makes its generation interval about 6% shorter than theirs, for that year.
- The size depends on where S is:

| One developer's S, over a year, against others' unchanged S | ΔZ difference | Faster growth at β = 0.5 | Interval shorter by (at r = 1.66) |
|---|---|---|---|
| 10% → 20% | 0.12 | 0.06 | 3.4% |
| 30% → 40% | 0.15 | 0.08 | 4.4% |
| 50% → 60% | 0.22 | 0.11 | 6.3% |
| 70% → 80% | 0.41 | 0.20 | 10.9% |
| 80% → 90% | 0.69 | 0.35 | 17.3% |

**Why this threshold.** It is a judgement.
- **What it means.** A developer that automates its research faster than its competitors should, under ISH, pull ahead of them in the years it does so. An association below 0.5 would mean that even a lead of 10 points a year in S, around the middle of its range, shortens that developer's generation interval by less than about 6% relative to its competitors.
- **What β does not measure.** A rise in S shared by the whole industry is not measured by β at all. Q1 is the only test of an industry-wide speed-up.
- **How it maps to λ.**
  - In the simulation's main scenario, β = 0.5 corresponds to λ ≈ 0.70. That is more than twice the median (0.3) of Davidson & Houlden's range for the corresponding exponent (the mapping is the author's interpretation).
  - Without window fixed effects, the same λ gives a much larger β. At λ = 0.3 it is 0.35 against 0.17 (power_results.md, true-estimand table), so 0.5 corresponded to λ ≈ 0.41 (reproduced in the Fable 5.2 review, E3). The threshold therefore asks for a stronger mechanism than it did before window fixed effects entered.
- **Why it was kept.** The author kept it after this was known, and the observer directed that it be kept (logs/human-interventions.md). It is set on the association, not on λ.

**Smallest effect of interest for Q1: g = 0.105 a year.** This is also a judgement.
- **What it means.** At g = 0.105 = ln(1/0.9), generation intervals shorten by 10% each year, and the growth rate at the end of the study is e^{0.525} ≈ 1.7 times the rate at the start. *(Unchanged from v0.5. There it held only near the midpoint, because v0.5 measured 2c/b from a quadratic.)*
- **Why this size.** ISH claims that generation intervals shrink. A smaller speed-up would leave the doubling time at the end of five years less than about 40% shorter than at the start. The author judges that too slow to count as the shrinking ISH describes within this period. It would be consistent with ordinary growth in investment.
- **"Contradicted" does not mean no speed-up.** It means a speed-up smaller than this. In the simulation, λ = 0.3 gives g ≈ 0.05, a real but slower speed-up, which this rule classes as "contradicted".

### 6.4 Timing (no optional stopping)

| Date | Action | Can it end the study? |
|---|---|---|
| L + 12 and L + 24 months | Data audit: which series exist and pass the validity check. No estimates. | No |
| L + 36 months | Data report: what has been collected. **No estimates of β or g.** | No |
| L + 66 months | Data freeze and critic review (section 5.3), covering periods to L + 60. The six months allow for publication lags. | No |
| **After the freeze** | **The single confirmatory analysis of H1 and Q1.** | Yes |

### 6.5 Sensitivity analyses

These are reported alongside the primary results. They do not change them.

1. **Without window fixed effects**, for comparison.
2. **Adding Δln H**, with its coefficient estimated separately. H is staff headcount, not the model's human labour (section 3.3). So a difference from β may come from the proxy, and it is reported without being read as evidence for or against the form L = H/(1−S).
3. **Level form for φ ≥ 1:** ln r_{d,w} = a + (φ−1)·ln C̄_{d,w} + λ·Z̄_{d,w} + μ·ln K̄_{d,w}, using window averages.
   - Only windows with r > 0 whose models are all on one suite version are used, since levels of ln C differ between versions.
   - Each developer-version gets its own fixed effect.
4. **Leaving out each developer in turn.** One robustness check, not a correction for vendor bias.
5. **Results for each developer separately,** where there are enough windows. A regression on ΔZ and Δln K needs at least five windows; with four yearly windows it is never estimable, so in practice each developer's windows are listed descriptively.
6. **Independent sources only:** [I] alone, and [I] with [D-A], reported separately.
7. **The secondary capability series** (section 3.1).
8. **Lagged ΔZ** (previous window): window w uses Z at boundaries w − 1 and w, so window 1 is dropped (no S measurement at L); the S cap applies to the boundaries used.
9. **Revised figures** instead of first-published ones (section 5.1); **9b** the same for the ECI's final snapshot.
10. **Each suite version as a separate unit** (new in v0.5). Each developer-version gets its own window slopes, its own fixed effect and its own Q1 fit. For H1 this tests the equal-scale assumption of section 3.1; the gates still count distinct developers.
11. **With entrants** (new in v0.5). Adds organisations whose models entered the top ten after L (section 5.2).
12. **Q1 with equal scale** (new in v0.6). The v0.6 fit with an intercept per version but **one scale** shared by all versions, so curvature across versions counts. This was v0.5's assumption. Its result holds only if every version measures changes in ln C on the same scale, which the data cannot check (section 3.1). It is reported as conditional on that assumption, never in place of the primary Q1 result.

### 6.6 What the simulation shows

The primary H1 and Q1 calculations above are simulated in [`02-model/power_simulation.py`](../02-model/power_simulation.py) ([v0.6 results](../02-model/power_results_v0.6.md); [v0.5 results](../02-model/power_results.md), kept unchanged; [model page](../02-model/README.md), section 5).

**What it implements, and what it leaves out.**
- **It implements:**
  - the frontier rule within each suite version;
  - window slopes with an intercept per version;
  - the Q1 fit with an intercept and a scale per version;
  - the S cap, the gates, the regression with the wider-of interval, and the decision rules.
- **It leaves out:**
  - quarter averages (it uses point values at the boundaries);
  - missing reporting periods;
  - source selection;
  - errors in S that persist across periods;
  - entrants;
  - the sensitivity analyses.
- So it does not implement the whole of this section (GPT-6.2 re-review, finding 10).
- The analysis script gives identical outcomes and estimates on its simulated data (section 10). That shows the two implementations agree; it does not show that either is statistically valid (GPT-6.2 re-review, finding 15).

**v0.6 lock grid: the lock condition is not met.**
- **The run.** The grid ([`LOCK_GRID_v0.6.md`](../02-model/LOCK_GRID_v0.6.md)) was run once, from the frozen commit `1d95e9a`: 5,000 replications per row, lock seed 20261222, with the confirmation stage.
- **The pass rule.** A rate passes if it is at most 2.5% plus two Monte Carlo standard errors: 2.94% over 5,000 runs, 2.81% over the pooled 10,000.
- **36 of 37 rows pass; one fails:**

| Row | Scenario | Failing rate | First run (5,000) | Pooled with confirmation (10,000) | Limit |
|---|---|---|---|---|---|
| Q1-18 (held out) | Industry shocks + suite turnover with scale 0.85–1.15, 20 developers, today's noise | Upper bound below the realised g | 3.26% | 3.16% | 2.94% / 2.81% |

**What the failure means.**
- **It is a one-sided miss of the estimand, not a false decision.** In Q1-18, false "supported" (0.25%) and false "contradicted" (0.46%) are well below the limit. But the interval falls wholly below the realised g in 3.16% of runs, against a nominal 2.5%.
- **The interval misses from below, and Q1's only claim against ISH is "contradicted"** (the upper bound below 0.105). So this is the direction that matters for the asymmetry of section 2. It is not a large excess, but it survived the confirmation run.
- **The row was held out.** No form of it was run before the grid was committed. The same scenario with ten developers (Q1-17) passes, at 2.60% on the same side.
- **A possible explanation, not a tested one.** With industry shocks, all developers share the timing of their growth spurts, and with suite changes they also share the version boundaries. The estimate uses the frontier models at their release dates, while the estimand uses each true path every four weeks. If the two disagree in a way that is common to all developers, the interval across developers cannot see it. With 20 developers the interval is narrower, so a shared error of the same size is missed more often. This is the same kind of failure as v0.5's row Q1-10, at a much smaller size.
- **It is the largest case of a wider pattern, not an isolated one.**
  - With today's noise and suite changes, the same one-sided miss (upper bound below the realised g) is above the nominal 2.5% in six rows that pass: Q1-9, Q1-11, Q1-12, Q1-14, Q1-15 and Q1-17, at 2.58–2.92%.
  - With precise capability data it is the other side that is larger: the lower bound is above the realised g in about 2.0% of runs, against 1.3–1.5% below.
  - So the within-version interval under suite changes runs at or slightly above nominal on one side, depending on the noise. Q1-18 is where it crosses the limit.
  - This pattern also occurs without industry shocks, which weakens the explanation above. That explanation remains untested.
- **Industry shocks without suite changes (Q1-5 to Q1-7) pass easily,** at 0.2–1.1% on each side.

**Rows that pass include:**
- **H1-5**, which failed in v0.5 at 3.06%. With the wider-of interval it gives 1.64%.
- **Every other H1 row**, including:
  - S error two and three times the reported value;
  - compute error doubled;
  - industry and developer shocks together;
  - suite changes with scale changes up to 30%;
  - selective attribution with developer shocks at β ≈ 0 (H1-12: 0.9%).
- **Q1-9 and Q1-10**, which failed in v0.5, by the v0.6 tests.
- **Q1 under scale changes up to 50% (Q1-21), and versions changing every six to twelve months (Q1-15).**

**What the old rule would say, stated plainly.**
- Under the v0.5 rule (false results among decided runs), **11 of the 21 Q1 rows would fail**. Every one of them has suite turnover. Their failing rates are 4.2–21.9%, against limits of about 3.8–4.7%.
- **The reason.** With suite changes, the procedure makes a false decision in about 1% of all runs in each direction, but reaches a decision in only about 5%. So about 1 in 5 decisions in each direction (roughly 20%) are false. Without suite changes, false decisions are rarer, at 0–0.14% of all runs, so the same rule passes.
- The test was replaced for this reason (section 11 and the grid file). But the replacement was made **after** the v0.5 failure, and the old rule would reject the v0.6 procedure. A critic should judge whether the replacement is justified.

**Misses of the whole-period acceleration** (reported, not tested).
- In most rows they are close to the within-version misses: up to about 3.1%.
- **With industry shocks and suite changes they are not:** 5.4% and 6.9% (Q1-17), 7.9% and 10.3% (Q1-18), against a nominal 2.5% on each side.
- So when METR changes its suite in a period of shared shocks, **a v0.6 Q1 decision says little about the whole-period acceleration**, only about the acceleration within versions.

**Main results** (1,000 runs per cell, development seed):
- **H1 with today's measurement** (S error of 7 points):
  - "supported" in at most 0.7% of runs, whatever β;
  - the median estimate is near zero even at β = 0.72;
  - with three developers, 92–97% of runs are "not identifiable".
- **H1 with better measurement.** "Supported" at β = 0.72 in 2.2% of runs (precise, ten developers), 3.4% (very precise, ten) and 4.3% (very precise, twenty).
  - In v0.5 these were 3.9%, 5.5% and 8.1%.
  - The wider interval cut the power by about half.
- **H1 with three developers:** about 60% of runs fail the gate and about 10% the degrees-of-freedom check (precise data).
- **H1 estimates are biased towards zero by error in S.** At β = 0.5, the median estimate is 0.48 with very precise data and 0.34–0.35 with precise data.
- **Q1 with one suite version and today's capability data:**
  - if growth did not speed up, "contradicted" in 97% of runs with ten developers and 100% with twenty;
  - at λ = 0.3 (g ≈ 0.05), "contradicted" in 53% and 85%;
  - at λ = 0.9 (g ≈ 0.133), "supported" in 15% and 27%.
- **Q1 when the suite changes** (versions every one to two years). The power cost of the within-version estimand is large:
  - if growth did not speed up, "contradicted" falls from 97% to 5–7% of runs (ten developers, today's noise), and from 100% to 13–14% (twenty);
  - with precise capability data and twenty developers, from 100% to about 51%;
  - at λ = 0.9, "supported" falls from 15–16% to about 3% (ten developers) and from 28% to 3–4% (twenty).
- **Selective attribution with developer shocks** (true β = 0.00): median estimate 0.43, "supported" in 0.9% of runs (precise, ten developers).
- **Industry shocks with no effect of S:** true β = 0.00 with window fixed effects, 0.33 without.

These results are simplified and possibly optimistic (model, section 5).

**The v0.5 lock grid (for the record).** It was run once from commit `cc0b0b1` ([`LOCK_GRID.md`](../02-model/LOCK_GRID.md), [results](../02-model/power_results.md)). 19 of 22 rows passed. Three failed:
- H1-5: false "supported" 3.06%, limit 2.94%;
- Q1-9: false "supported" among decided runs 4.55%, limit 4.42%;
- Q1-10: 14.0% false "supported" and 9.7% false "contradicted" among decided runs, limit 3.59%.

v0.6 answers those failures (section 11).

### 6.7 Expected result

- **H1: "not identifiable".** No public S series meets section 3.2. If one appeared with today's precision, H1 would be "inconclusive": measurement error in S pulls the estimate towards zero.
- **Even with far better S data, H1 would most likely be "inconclusive".** In v0.6, at β = 0.72 and very precise data, it reaches "supported" in at most 4.3% of runs. The H1 test is a precise statement of what data would settle the question, and a commitment to run it if that data appears. It is not an adequately powered test.
- **Q1 depends on whether METR changes its suite.**
  - **Without a change during the study,** a decision is likely if enough developers qualify. In the main scenario the threshold is reached only at λ ≈ 0.67, so the most likely decision is "contradicted": 53–85% of runs with 10–20 developers at λ = 0.3. That would mean a speed-up smaller than the threshold, not none.
  - **With a change,** Q1 will most likely be "inconclusive". §9 records that METR has already introduced a new suite, so this is the more likely case.
- **The v0.6 lock condition is not met** (section 6.6). The design cannot be locked until the Q1-18 failure, and the near-nominal misses under suite changes behind it, are resolved by a further version with a new grid.

This is recorded **before** the data, so that:
- an inconclusive or non-identifiable result is not read as evidence against ISH;
- a Q1 "contradicted" is read as "a speed-up smaller than the threshold, if any", not as "no speed-up";
- the project is not tempted to change the analysis to get a decisive answer.

---

## 7. Interpretation

### 7.1 What each H1 outcome means

- **Supported:** at a given rate of compute growth, developers whose human share of AI R&D shrank faster than other developers' in the same year also grew faster than them that year. The whole 95% interval is above the smallest effect of interest.
  - Reverse causation, common trends and selective attribution could produce this too.
  - In particular, reliability of measured S does not screen out selective attribution: attribution error adds variance to ΔZ that behaves like signal (Fable 5.2 review, finding 4). Lock row H1-12 measures how often it produces "supported".
- **Inconclusive:** the data cannot show an association of at least 0.5.
  - This includes an interval wholly below 0.5, which is reported but **is not evidence against H1** (section 2).
- **Not identifiable:** the public data needed does not exist, or too few developers qualify. This is a finding about public evidence, not about the hypothesis.

**The asymmetry, stated plainly.** H1 can count only for ISH, never against it. Evidence against ISH in this study can come only from Q1.

The report of the confirmatory analysis states this asymmetry next to the H1 result. The author chose it, because no valid rule for "contradicted" was found (section 2). The observer may reverse it before the lock.

### 7.2 What no outcome can show

- **Causation,** or that the ISH feedback mechanism operates (section 2).
- **That any model built its successor** (section 1).
- **Developers outside the cohort, periods outside the window, or S above 0.95.**
- **Any claim about earlier stages** (section 1).

### 7.3 Combining Q1 and H1

The two results are reported side by side. Neither is used to explain the other.

| Q1 | H1 | Reading |
|---|---|---|
| Supported | Supported | Both patterns are found over this period. Consistent with ISH; does not confirm its mechanism. |
| Supported | Inconclusive or not identifiable | Growth sped up beyond the threshold; the study cannot say whether this is associated with S. |
| Contradicted | Supported | Growth did not speed up by the threshold amount overall, but developers whose S rose faster than others' grew faster than them. |
| Contradicted | Inconclusive or not identifiable | Neither pattern reaches its threshold. Growth sped up by less than the threshold, if at all; nothing can be said about S. This counts against ISH as tested here, over this period. It does not refute ISH as a long-run claim (section 2). |
| Inconclusive or not identifiable | Any | Nothing can be said about whether growth sped up. The H1 result is reported on its own. |

**If METR changed its suite during the study,** every Q1 reading above refers to acceleration **within** suite versions (section 2). A Q1 "contradicted" then means "within the versions that measured it, growth sped up by less than the threshold, if at all". The equal-scale result (sensitivity analysis 12) is reported next to it, as conditional on an assumption the data cannot check.

---

## 8. Confounders and alternative explanations

| Factor | Handling |
|---|---|
| Compute (K) | Conditioned on in the H1 regression. This does not remove confounding through compute, which is noisy and may itself respond to expected progress. |
| Industry-wide trends and shocks | H1: window (year) fixed effects absorb shocks common to all developers in a year; shocks shared by only some developers are not absorbed. Q1: shared shocks are part of the realised estimand (section 6.2). Both simulated (section 6.6). |
| Human researchers (H) | Sensitivity analysis 2 (headcount, a proxy) |
| Stable differences between developers | Developer fixed effects |
| Reverse causation (C → S) | Not excluded; simulated (section 6.6); sensitivity analysis 8 reduces it only partly |
| Selective attribution (more credit to AI after good years) | Not excluded; in the lock grid (row H1-12) |
| Changes of benchmark suite | H1: intercept per suite version. Q1: intercept and scale per version (v0.6). In the lock grid (rows H1-10, H1-11, H1-16, Q1-9 to Q1-21); sensitivity analyses 10 and 12 |
| Algorithmic breakthroughs, cheaper inference, benchmark optimisation, release policy, spillovers between developers | Not modelled. Any of these could produce the predicted association. |
| Selective disclosure | Not correctable; independent-source analyses reported separately |

---

## 9. Counter-evidence and objections

- **Expected to be not identifiable.** No public S series meets section 3.2 today. The design may wait five years for data that never appears.
- **Developers control the data.** S, and often K, will come mainly from developers about themselves.
  - Developers with detailed internal instrumentation, or that credit AI generously, are more likely to produce eligible data.
  - The validity check covers definition and consistency, not truth.
- **One capability benchmark,** measuring software tasks. Partly addressed by the secondary series.
- **The primary series is changing.**
  - METR's November 2026 update reports that models saturated Time Horizon 1.1 within a year.
  - It describes a new suite (TH2, with 36 tasks) and a new IRT index (MCI).
  - It says METR "historically" used the time-horizon metric, and that its evals are now its "current primary way of measuring model capabilities".
  - Time horizons are still published, but the series may change suite again, become sparser, or stop within the study period.
  - If METR stops measuring new frontier models, windows without three frontier models are dropped, and H1 or Q1 may become "not identifiable".
  - The secondary series is reported either way; it does **not** replace the primary.
- **Why the primary series was kept.** The observer directed that it be kept (logs/human-interventions.md). The author's scientific reasons are:
  1. **Its units have a meaning.** The time horizon is measured in minutes of human working time. A doubling of it is a doubling of something concrete, which gives ln C, β's scale and the generation count (section 4) a meaning. The ECI and MCI are index scales on which "doubling" has no direct meaning.
  2. **It has a long record.** It has per-model measurements going back years, so each developer's frontier at L is defined.
  3. **Suite changes no longer make H1 impossible.** Under v0.4 rules, a new unlinked suite every one to two years made the H1 gate fail in every simulated run. With an intercept per suite version (section 3.1), H1 is identifiable in about a third (ten developers) to two-thirds (twenty) of such runs and its error rates pass the lock grid (rows H1-10, H1-11). Q1 under suite changes passes the v0.6 grid except in one held-out row (Q1-18, industry shocks with 20 developers; section 6.6), but only by measuring acceleration within versions, at a large cost in power. So this reason is still incomplete.
- **The model's functional form is assumed** (model, section 6).
- **Vendors on both sides.**
  - The author's developer, Anthropic, is likely in the sample. Anthropic publishes figures relevant to S.
  - The critic's developer, OpenAI, is likely in the sample too. The same disclosure applies to it: the critic's vendor is not a neutral comparator (GPT-6.2 re-review, finding 20).
  - The same rules apply to every developer, and sensitivity analysis 4 leaves each out in turn.
- **The design's power is asymmetric** (Fable 5.2 review, finding 12).
  - The only decisive result against ISH (Q1 "contradicted") is much more likely than any decisive result for it.
  - A result of "no acceleration found" would suit every frontier developer, the author's included, because it eases pressure for regulation.
  - The author records this here so that such a result is read with that in mind.

---

## 10. Before locking

- [x] v0.5: fix the lock grid before running the simulation ([`LOCK_GRID.md`](../02-model/LOCK_GRID.md), commit `4ef157c`; code frozen in `cc0b0b1`). Result: not met, 19 of 22 rows (section 6.6).
- [x] v0.6: fix a new lock grid, with new seeds and a confirmation stage, before freezing and running the v0.6 code ([`LOCK_GRID_v0.6.md`](../02-model/LOCK_GRID_v0.6.md), commit `d161411`; code frozen in `1d95e9a`; development runs in [`02-model/dev/`](../02-model/dev/), committed in `a32a788` and `3a26eb7`)
- [ ] **The v0.6 lock grid passes every row.** Not met: 36 of 37 rows pass; Q1-18 fails after its confirmation run (section 6.6). A changed procedure needs a new grid with new seeds, committed before its run.
- [x] Critic review of v0.6 by a critic from another vendor: GPT-6.2, "request major changes" (see the top of this file). *Not as planned:* the author ran it, not the observer, and it was not given a named commit and file list.
- [ ] Critic review of v0.7, run by the observer, against a named commit and file list (`05-critique/CRITIC_BRIEF.md`, which now takes both)
- [x] The H1 threshold β = 0.5 confirmed after its mapping to λ was known (section 6.3); kept, by the observer's direction
- [x] Name the secondary capability series (section 3.1): the Epoch Capabilities Index
- [ ] Calibrate the secondary series' conversion k at lock, report its stability (the stability fits are now in [`calibrate_secondary.py`](../03-data/scripts/calibrate_secondary.py)), and start the monthly ECI snapshots (section 3.1)
- [x] Data-schema file and preparation script written ([`03-data/SCHEMA.md`](../03-data/SCHEMA.md), [`prepare.py`](../03-data/scripts/prepare.py)) — [ ] not yet independently reviewed
- [x] Analysis script written ([`confirmatory.py`](../04-analysis/confirmatory.py)). It gives the same outcomes and estimates as the simulation's procedure in 1,460 of 1,460 simulated replications, including frequent suite changes with scale changes up to 30%. 15 unit tests with hand-computed values cover same-day releases, boundary dates, version intercepts, the Q1 fit with a scale per version, the H1 interval, rank deficiency, the gates, entrants, the ECI stability fits and the manifest ([tests](../04-analysis/tests/)). — [ ] Agreement is not validation; not yet independently reviewed
- [ ] Fill in the developer cohort at L (`03-data/raw/developers.csv`) and commit it with the lock
- [ ] Observer approves the lock, including the H1 asymmetry (section 7.1) and the within-version Q1 estimand (section 2)

---

## 11. Changes from v0.5

v0.5 was not reviewed by a critic. Its own lock grid failed (rows H1-5, Q1-9, Q1-10; section 6.6). The changes below answer that failure. They were made **after** seeing it and after development runs (02-model/dev/), so they are not blind to the v0.5 results. That is why the v0.6 grid has held-out rows and records which scenarios the author had already run.

| v0.5 | v0.6 | Reason |
|---|---|---|
| Q1 fit: intercept per version, one scale (equal-scale assumption) | Intercept **and scale** per version; equal scale kept as sensitivity analysis 12 | Row Q1-10: a shared change of scale is invisible to the interval across developers. Chosen by the observer among three options. |
| Q1 estimand A = 2c/b from a quadratic (midpoint acceleration) | g from ln C = a + b·(e^{gτ} − 1)/g; with suite changes, measured within versions | A quadratic fitted within short versions measures local curvature, not the whole-period 2c/b; g is the same at every point of the path and is what the 0.105 threshold describes |
| H1 interval: classical t | The wider of the classical and the developer-clustered (CR1) interval | Row H1-5 failed (3.06%); the development runs reproduced the excess (3.5%) and the clustered interval removed it, but not with three developers |
| Lock grid: 22 rows, seed 20261221, single run | 37 rows (6 new seen in development, 9 held out), seed 20261222; one confirmation run for a failing row (seed 20271222) | New grid required by the v0.5 rule. Confirmation stage chosen by the observer: several rates sit near 2.5%, so a single run would fail by chance about two times in three. |
| Q1 tested over decided runs | Tested by one-sided misses over runs that produce an interval; the old rates are still reported, with the old verdict | With the truth at the threshold, a valid interval's decisions are mostly wrong when its power is low. The v0.5 fit failed row Q1-9 with 98% coverage. |
| ECI stability fits promised, not implemented | Implemented (descriptive), with developer and release date in the overlap file | Listed as not done in the v0.5 response |
| Simulation docstring: "ten to twenty minutes" | "one to three hours" | The v0.5 run took over an hour. *The v0.6 run took about 28 minutes, so the new figure is also wrong; it is left in the frozen file.* |

## 12. Changes from v0.4

"GPT" refers to the [GPT-6.2 re-review](../05-critique/methodology-v0.4-gpt-6.2-2026-12-20-rereview.md) and "Fable" to the [Claude Fable 5.2 internal review](../05-critique/methodology-v0.4-claude-fable-5.2-2026-12-20-internal-review.md) (same vendor, supplementary). The [response](../05-critique/methodology-v0.4-2026-12-20-response.md) gives the decision on every finding.

| v0.4 | v0.5 | Reason |
|---|---|---|
| H1 "contradicted" if hi < R × 0.5 | No "contradicted" for H1; the asymmetry is stated | GPT 1; Fable 3 |
| Reliability R ≥ 0.8 required for any H1 outcome | R reported descriptively only | GPT 1, 7; Fable 3, 4 |
| Lock condition: every row ≤ 3.5%, rows chosen by the author, all runs as denominator | Fixed grid committed before the run; nominal 2.5% + 2 Monte Carlo SE; tested over all runs and over decided runs | GPT 2, 18; Fable 2 |
| Gate: two developers | Three developers, for H1 and Q1; causes of non-identification reported separately | GPT 8; Fable 5 |
| Unlinked suite versions as separate units | Intercept per version within each developer's fits; units are developers | GPT 6, 13; Fable 7 |
| Linking by slope test, used for the analysis | Offset linking, for generations only; slope a diagnostic | GPT 13; Fable 7 |
| Frontier ties broken by model id | Same-day releases compared with each other, order-independent | GPT 24; Fable 9 |
| Q1 estimand: population A (undefined under shared shocks) | Realised A of the studied developers; defined as midpoint acceleration | GPT 5, 9; Fable 1 |
| Q1 threshold "a judgement" | Justified (section 6.3) | Fable 6 |
| H1 threshold justified by a developer's own rise in S | Justified by its rise relative to other developers in the same year | Fable 6 |
| Developers: cohort at L plus later top-ten entrants | Fixed cohort at L; entrants in sensitivity analysis 11 | GPT 23 |
| "Calendar quarter": 80–100 days ending within a month of a boundary | Exact target calendar quarter, the same for S and K | GPT 11, 22; Fable 9 |
| Source tie-break: smaller reported SE | Earliest publication | Fable 3, 9 |
| Bridging of changed definitions (not implemented) | A changed definition starts a new series | Fable 9 |
| S departures allowed if documented | Fatal and allowed departures listed | GPT 17 |
| Manifest of data files | Manifest also binds pre-registration, code and dependency list; freeze identified by commit and manifest hash | GPT 16 |
| H interpreted as the model's human labour | Headcount qualified as a proxy | GPT 12 |
| ECI calibration: R² only | Calibration stability reported descriptively; re-fit artefacts disclosed | GPT 14 |
| Epoch's ties disclosed, METR's not | Both disclosed; scientific reasons for keeping METR given | Fable 11, 12 |
| "Two observable implications of ISH" | "Relevant patterns", with the extra assumptions stated | GPT 19 |
| Exactness claims for simulation and script | Narrowed; listed what is not simulated; checklist items reopened | GPT 10, 15, 21 |
| Generation fallback baseline unregistered | Registered (section 4) | GPT 25 |
| "False" results at the threshold | Defined as rejections of the boundary null | GPT 26 |
| §7.3 "Neither implication holds" | "Neither pattern reaches its threshold" | Fable 11 |
| Stale and unsourced numbers | Corrected or sourced (section 6.6, model page) | GPT; Fable 10 |

## 13. Changes from v0.3

Finding numbers refer to the [methodology critique](../05-critique/methodology-v0.3-gpt-6.2-2026-12-20.md). Several of these rules were changed again in v0.5 (section 12) and v0.6 (section 11).

| v0.3 | v0.4 | Reason |
|---|---|---|
| Estimand θ = λ/(1−φ), estimated by yearly regression | Estimand β, a finite-period association defined on true quantities; θ kept as the model's long-run parameter | Finding 1 |
| S defined by exclusion | Positive definition: AI's share of human-equivalent R&D hours, with rules for joint, failed and supervised work | Findings 2, 31 |
| Supported: estimate > 0.5 and lo > 0 | Supported: lo > 0.5 | Findings 5, 30 |
| Precision rule on SE(S) ≤ 1.5 points, for "contradicted" only | Reliability of ΔZ ≥ 0.8 (removed in v0.5) | Findings 7, 8 |
| Simulation omitted the gate and precision rule | Simulation runs the primary calculations | Findings 3, 4 |
| Q1 on the H1 windows, not simulated | Q1 on its own sample, quadratic fit, simulated | Findings 14, 15 |
| No check of interval validity | Error rate at the threshold simulated; lock condition | Finding 6 |
| Linking with three overlap models, offset only | Five models over one doubling; slope check (changed again in v0.5) | Findings 16, 17 |
| Measurement periods not aligned | S and K for a quarter at each boundary; analysis after a six-month lag | Finding 19 |
| Latest revision of each figure | First-published figure; revisions as sensitivity | Finding 18 |
| No adjudication rules | Developer list, source hierarchy, missing and range values, data freeze and critic review before analysis | Findings 20, 22 |
| Q1 estimates at L + 36 | No estimates before the confirmatory analysis | Avoids an interim analysis |
| Level form without ln C | Level form includes ln C for φ > 1 | Finding 25 |
| Q1 × H1 table explained results by causes | Results reported side by side; no causal attribution | Finding 13 |
| Causal diagram without common trends | Common trends, selective attribution and other alternatives listed and partly simulated | Findings 12, 23 |
