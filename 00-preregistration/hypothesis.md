# Pre-registration

**Status:** 🟡 Draft (not yet locked)
**Version:** 0.4
**Author:** Claude Opus 5.5 (Anthropic)
**Date:** 2026-12-20
**Critic review:** v0.3 was reviewed by GPT-6.2 ([critique](../05-critique/methodology-v0.3-gpt-6.2-2026-12-20.md), "request major changes"; [response](../05-critique/methodology-v0.3-gpt-6.2-2026-12-20-response.md)). v0.4 must be reviewed again before it is locked.

> Until this document is locked with the tag `prereg-v1`, no data will be collected to test the hypothesis. The lock date is written **L** below.

> **What changed from v0.3.** The test now has a defined finite-period estimand, a positive definition of S, a reliability rule for S that applies to every outcome, a "supported" rule that requires the effect to be at least the smallest effect of interest, a separately defined Q1 test, data-adjudication rules, and a simulation that runs this exact procedure. The changes are listed in section 11.

---

## 1. Scope

This research examines **only** successions in which **the builder is itself an intelligent agent**, i.e. the chain human → AI → AI → …

Earlier stages (physics → chemistry → life → humans) are philosophical background and are not part of the testable claim.

**What the empirical study can and cannot reach.** ISH says that each intelligence builds its successor, and that the time between generations shrinks. This study measures two observable implications of that claim (section 2):
- whether capability growth sped up;
- whether AI-assisted AI research is associated with faster capability growth.

It does **not** establish that a model built its own successor. A "generation" here is a doubling of measured capability, not a distinct model, and the AI systems counted in S may be a developer's own predecessors, older internal systems or other developers' models. Which systems did the work is recorded where the S series reports it (section 3.2), and reported descriptively.

---

## 2. Questions and hypotheses

### Q1: Did capability growth speed up?

**Estimand A:** the relative acceleration of frontier capability over the study period, averaged over developers: the mean of 2c_d / b_d from each developer's fit ln C = a_d + b_d·τ + c_d·τ² (section 6.2). A = 0.105 a year means the growth rate rises by about 10.5% a year, so generation intervals shorten by about 10% a year.

- **Q1 holds (meaningfully):** A ≥ 0.105.
- **Q1 fails:** A < 0.105.

*Limit:* over five years, a quadratic trend cannot distinguish a one-off step up in the growth rate from intervals that keep shrinking (literature review, section 4.3). Q1 answers only "did growth speed up over this period".

### H1: Is a faster rise in AI's share of the work associated with faster capability growth?

**Estimand β:** the coefficient on ΔZ in the population regression of a developer's yearly capability growth on the yearly rise in Z = ln(1/(1−S)), at a given rate of compute growth, within developers and within years (section 6.1). β is a **finite-period association**. It is not the model's long-run parameter θ = λ/(1−φ). In the simulation's main scenario, β is near zero when λ = 0 and rises with λ, but its size depends on the period and on the paths of S and compute. Year fixed effects remove industry-wide shocks shared by all developers in a year; trends that differ between developers are not removed ([model](../02-model/README.md), sections 2 and 5).

- **H1:** β ≥ 0.5 (the smallest effect of interest, section 6.3).
- **H0:** β < 0.5.

**Why H1 is about the rise of S, not its level.** Under diminishing returns (φ < 1), the level of S affects the level of capability, while its rise affects the growth rate ([model](../02-model/README.md), section 1.3). More exactly, what matters is ΔZ, the proportional shrinking of the human share 1 − S. The same rise of 5 percentage points in S gives a larger ΔZ when S is already high.

**This is a test of association, not causation.** It does not exclude reverse causation from capability to S, common trends that drive both, or selective attribution of credit to AI after good years. The regression conditions on measured compute growth; it does not remove confounding through compute ([model](../02-model/README.md), section 2).

**ISH and the two questions.** If Q1 and H1 both hold, two observable implications of ISH hold over this period. That is consistent with ISH; it does not confirm the feedback mechanism (section 7.3).

---

## 3. Measures

### 3.1 Capability (C)

**Primary series:** the METR 50%-success time horizon of each developer's frontier models, in the version of METR's task suite current at L. `[P]` (Kwa et al. 2025; METR Time Horizon 1.1)

- **Frontier model:** a model that, when released, has a measured C at least as high as any earlier model from that developer in the same segment, counting models released before L and models excluded by rules 5.1.2–5.1.3 (which are not themselves observations). **This is the target quantity:** the "measured frontier", which is what the public sees. It is not an unbiased measure of latent capability. Record-high selection favours models with positive measurement error, and the simulation reports the resulting bias against the true estimands (section 6.6).
- **Linking suite versions.** METR is likely to revise its suite over five years. Two versions are linked only if **at least five** models were measured on both, spanning **at least one doubling** of C. Fit ln C_new = a + b·ln C_old by least squares. Link (by the fitted line) only if the 95% interval for b contains 1 **and** |b − 1| ≤ 0.15. Linked values are converted to the newest version of the chain; a model measured on several linked versions uses its (first-published) figure on the newest of them. Linking decisions are made, recorded and reviewed (section 5.3) before any regression on capability is run. The unlinked series are reported too.
- **If two versions cannot be linked,** each version's data forms a separate **segment**. Segments are treated as separate units, in H1 and Q1: windows and Q1 fits are computed within a segment only, and each developer-segment gets its own fixed effect. **Gates count distinct developers**, so one developer split into segments cannot pass a gate alone. If fewer windows than section 6.4 requires remain, the result is **"not identifiable"**.
- **Secondary series: the Epoch Capabilities Index (ECI)**, general index, as published by Epoch AI. `[I]`
  - **What it is.** An item-response model that combines about 40 benchmarks into one scale per model, anchored so that Claude 3.5 Sonnet is 130 and GPT-5 is 150. It covers more than software tasks.
  - **Why it was chosen.**
    - It is public, downloadable as CSV with release dates, and licensed CC BY.
    - It has a different publisher and a broader task base than the primary series.
    - METR's own new index (MCI) was not chosen: it shares the primary series' publisher, so it would add less independent evidence.
  - **Coverage is to be checked at lock.** The author has not yet confirmed that it scores every listed developer's frontier models; that is checked at lock and recorded.
  - **Its inputs are not all independent.** Some benchmark scores are reported by developers (Epoch supplements them with its own runs), and developers can optimise for benchmarks. Epoch's method page says so.
  - **Disclosed ties.** Epoch's transparency page lists collaborations with developers:
    - with OpenAI, on developing and auditing FrontierMath, one of the benchmarks in the ECI;
    - with Google DeepMind, which funded the paper the ECI is based on;
    - with xAI (model evaluations) and Anthropic (a small pilot).

    Epoch also invests part of its funds in AI and semiconductor stocks. The tag `[I]` follows the literature review's rule: tags do not record funding or other ties, and the text discloses them.
  - **Conversion to the primary series' units.** The ECI is a linear scale, not a ratio scale: "doubling" and ln C have no direct meaning on it. Published third-party fits report that it is close to linear in the logarithm of METR's time horizon, and Epoch's own acceleration analysis treats the ECI and ln(time horizon) as comparable trend metrics `[not checked against the underlying data; the lock-time fit below tests it]`. So it is converted with one constant, **k = ECI points per doubling of the 50% time horizon**: ln C = ECI · ln 2 / k.
  - **How k is fixed at lock.** k is estimated once, from data published before L, by least squares of the ECI on log₂ of the 50% time horizon (ECI = a + k·log₂(horizon)). The fit uses **every model with both measures** on METR's suite and the ECI version current at L. It needs at least 10 models and R² ≥ 0.8 ([`calibrate_secondary.py`](../03-data/scripts/calibrate_secondary.py)). The overlap file is committed in `03-data/raw/`, so the manifest covers it. k is then frozen with the lock.
  - **k is approximate.** Error in the time horizons biases k towards zero in this regression direction. That inflates the converted ln C, and with it β. At R² = 0.8 the two regression directions differ by a quarter. So H1 on the ECI is a sensitivity analysis whose comparison with 0.5 is approximate.
  - **The calibration may fail.** Published correlations between the ECI and METR's time horizon range from about r = 0.85 (R² ≈ 0.72) to R² above 0.99, on different model sets.
  - **If it fails,** the ECI is used **only for Q1**. Q1's estimand A = 2c/b does not change when ln C is rescaled or shifted, so it needs no conversion. H1 is then not computed on the ECI, and each ECI method version is a separate segment, since the linking rule needs the converted scale. Generation counts (section 4) use the primary series only.
  - **Revisions and versions.** Epoch re-estimates all models when new data arrives, and keeps no version archive. The author therefore saves a **dated snapshot of the published ECI data at least monthly**, with its SHA-256 hash, in `03-data/raw/`.
    - A model's first-published value is its value in the first snapshot that contains it (rule 5.1.5). First-published values therefore come from different fits of the ECI.
    - The final snapshot gives the revised values, all from one fit. Sensitivity analysis 9 is run on it for the ECI as well as the primary series.
    - A change of ECI method recorded in Epoch's changelog is treated like a new suite version and linked by the rule above.
- **Limitation:** METR's suite measures software tasks, not the whole of AI research.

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

**Its limit.** Human-equivalent hours rest on a counterfactual estimate (how long would a person have taken?). The sampling standard error does not cover the error in that estimate. A reported standard error therefore understates the true uncertainty.

**These do not qualify as S:** automation-capability ratings (including Epoch AI's task ratings); share of code written or merged; agent run time; self-reported productivity. Epoch AI's AI R&D task taxonomy (Denain, Kwon & Ho 2026) may be used to classify tasks.

**How precise can it be?** For a simple random sample of n independently and correctly classified tasks, with S near 0.5, the standard error is about √(0.25/n). A standard error of 1.5 points needs about 1,100 tasks per measurement; 1 point needs about 2,500. Real tasks are correlated, unequal in size and hard to attribute, so more would be needed, and misclassification is not reduced by sample size.

**Does any series meet this definition today?** No public series is known to the author (literature review, section 4.3). The expected result is therefore "not identifiable" (section 6.7).

### 3.3 Research compute (K) and human researchers (H)

- **K:** compute used by the developer for research and training during the calendar quarter ending at each yearly boundary, as an annualised rate. Required for H1.
- **H:** human research staff at the developer, at each yearly boundary. Sensitivity analysis only.

### 3.4 Validity check for S, K and H series

A series is included only if it passes **all** of these:

1. **Public.** Published, so that anyone can obtain the same figures.
2. **Defined.** It states what it measures. For S: it follows section 3.2, or documents each difference from it.
3. **Dated.** The period the measurement refers to is stated, not just the publication date.
4. **Aligned.** Each measurement covers the calendar quarter ending within one month of a yearly boundary (section 6.1).
5. **Consistent.** The same definition is used for at least four consecutive yearly measurements after L, or a change of definition is documented with a bridging figure for the same period under both definitions.
6. **Scope.** For S: AI research and development, as in section 3.2.
7. **Uncertainty (S only).** Each measurement reports a standard error and its sampling design.
8. **Tagged.** Its source is tagged by independence: [I], [D], [D-B] or [D-A], as in the literature review's Method section.

A series that passes is not thereby accurate. The check concerns definition and consistency, not truth.

---

## 4. Generations and intervals (descriptive)

- **Generation:** each doubling (g = 2) of C, counted from each developer's frontier value at L.
- **Crossing time:** the release date of the first frontier model whose C reaches the next doubling. If one release crosses several doublings, each crossing gets that date and the interval between them is reported as zero.
- **Interval Tₙ** and **interval ratio qₙ = Tₙ₊₁ / Tₙ** are reported **descriptively only**. They are not tested. *(An interval-based test was simulated for v0.3 and performed poorly. That result applies to that implementation only; it does not show that no interval-based test can work.)*

---

## 5. Which data counts

### 5.1 The prospective cutoff

The author has seen historical data. Any analysis of data from before L is **exploratory** and is kept in `04-analysis/exploratory/`. The confirmatory analysis uses only observations that meet **all** of these rules:

1. **Observation date.** The measured period begins after L. A capability measurement counts if the model was released after L. The first S and K measurements therefore cover the quarter ending at L + 12 months, and five years give four yearly windows.
2. **Development date.** Models announced or evaluated before L are excluded, even if released later. *This cannot exclude models largely developed before L and announced afterwards. The design reduces hindsight bias; it does not guarantee informational independence.*
3. **Publication date.** The figure was first published after L.
4. **Benchmark version.** Linking decisions follow section 3.1 and are frozen before any regression (section 5.3).
5. **Information vintage.** The **first published** figure for each period is used in the primary analysis. Later revisions are used only in a sensitivity analysis.
6. **Author's prior exposure.** Any non-public information the author receives about a series is recorded and the series excluded. The author cannot prove the absence of exposure it does not know about, for example through training data.

### 5.2 Which developers and which sources

- **Developers:** every organisation that released at least one model measured on METR's time-horizon suite in the 12 months before L, plus any organisation whose model enters the top ten on that suite after L. The list at L is recorded in `03-data/` at lock. Subsidiaries are counted with their parent organisation.
- **Several series for the same quantity:** the source with the highest independence tag is used: [I] before [D-A] before [D-B] before [D]. Among equals, the series with the smaller reported standard error; if still tied, the one first published.
- **Missing values:** a window with a missing boundary value is dropped. **Ranges** ("between 40% and 50%") are entered at their midpoint with standard error = width / √12. **Rounded values** get a standard error of the rounding step / √12. These are added **in quadrature** to any reported standard error: SE² = SE_reported² + (width/√12)² + (step/√12)².

### 5.3 Freezing the data before the regression

1. Collect all series and apply sections 3.4, 5.1 and 5.2. Every inclusion and exclusion decision, with its reason, is logged in `03-data/`.
2. **Before any regression is run,** the inclusion log, the benchmark-linking decisions and the final data file are committed and sent to the critic for review of ambiguous decisions. Capability data is public, so this cannot hide the outcomes from anyone; it fixes the data before the analysis is run.
3. Only then is the registered analysis script run, unchanged.
4. All developers' results are reported, whatever their direction.

---

## 6. Analysis plan

### 6.1 H1: the registered procedure

**Windows.** Yearly boundaries are at L + 12, 24, 36, 48 and 60 months. Window w runs from boundary w to boundary w + 1 (w = 1 … 4).

**For each developer d and window w:**
- **r_{d,w}:** the least-squares slope of ln C against release date over the developer's frontier models released in the window. Needs **at least three**; otherwise the window is dropped. Slopes of zero or below are kept.
- **ΔZ_{d,w} = Z(end) − Z(start)**, with Z = ln(1/(1 − S)) from the S measurements at the two boundaries.
- **Δln K_{d,w}:** the change in ln K between the two boundaries.
- **S cap:** a window whose measured S exceeds 0.95 at either boundary is dropped (the model form does not hold near full automation). The share of windows dropped this way is reported.

**Gate.** A developer **qualifies** if it has at least **three** eligible windows. Only qualifying developers are used. At least **two** must qualify. Otherwise H1 is **"not identifiable"**.

**Reliability rule (all outcomes).**
- Standard error of Z at a boundary: SE(Z) = SE(S)/(1 − S), using the measured S.
- **Error covariance of ΔZ (Ω):** the variance of a window's error is the sum of SE(Z)² at its two ends. Two consecutive windows of the same developer share a boundary, so the covariance of their errors is −SE(Z)² at that boundary. This applies whenever two windows use the same developer's S at the same boundary, including windows in different segments. All other covariances are zero.
- **Var_w(ΔZ):** the residual variance of ΔZ after regressing it on Δln K, developer indicators and window indicators over the analysis sample, i.e. RSS / (n − p_z).
- **Noise variance:** the expected residual variance due to measurement error, trace(M·Ω) / (n − p_z), where M is the residual-maker matrix of that regression.
- **Reliability R = 1 − noise variance / Var_w(ΔZ).**
- *A first draft of v0.4 ignored the shared boundaries. That understated the noise by about a quarter and produced false "contradicted" results above the tolerated rate in simulation.*
- **If R < 0.8, H1 is "not identifiable (S too imprecise)"**, whatever the estimate.
- R rests on standard errors reported by the data sources, which understate true error (section 3.2).
- *This replaces v0.3's rule, which kept "supported" available on the argument that noise biases the estimate towards zero. That argument does not hold in general: errors can be correlated with capability growth, for example when more credit is given to AI after a good year.*

**Regression.**

```
r_{d,w} = a_d + γ_w + β · ΔZ_{d,w} + κ · Δln K_{d,w} + e_{d,w}
```

Ordinary least squares with developer fixed effects (a_d) and window fixed effects (γ_w, one per calendar year of the study); 95% interval from the t distribution with n − p degrees of freedom. If the design matrix is rank-deficient or n − p < 2, H1 is "not identifiable".

**Allowing for attenuation.** With R ≥ 0.8, classical measurement error can still shrink the estimate by up to about a fifth. So for H1, "contradicted" requires the upper bound below **R × 0.5**, not below 0.5. "Supported" is unchanged (lower bound above 0.5), which attenuation makes harder, not easier.

**Validity of the interval.** These intervals assume independent errors. That is doubtful: there are industry shocks (the window fixed effects absorb those shared by all developers in a year, but not those shared by some); adjacent ΔZ values share a measurement, so their errors are negatively correlated; and frontier selection depends on outcomes. Cluster-robust intervals are not usable with two to ten developers. The registered simulation therefore measures both false-result rates at the threshold: false "supported" and false "contradicted" when β = 0.5 exactly (section 6.6). **The design may be locked only if each is at most 3.5% in every row tested.** That is a **tolerated size**, above the nominal 2.5%; it is not explained by simulation error (about 0.2 points with 5,000 runs).

### 6.2 Q1: the registered procedure

Q1 has its **own** sample. It does not depend on S or K data.

- **Data:** each developer's frontier models released in (L, L + 60 months], within one benchmark segment (section 3.1).
- **Fit, for each developer:** ln C_i = a_d + b_d·τ_i + c_d·τ_i², by ordinary least squares, where τ is the release time in years minus 2.5. The developer's acceleration is A_d = 2c_d / b_d.
- **Gate:** a developer qualifies with at least **six** frontier models and a fitted slope b_d > 0. At least **two** must qualify. Otherwise Q1 is **"not identifiable"**.
- **Units:** developer-segments (section 3.1); the gate counts distinct developers.
- **Estimate:** A = the mean of A_d over qualifying units. Its 95% interval is the t interval across developers, with D − 1 degrees of freedom.
- **Why across developers.** In the v0.4 simulation, a pooled fit with a common curvature and an interval treating every release as independent gave false "supported" results in about 20% of runs at the threshold. It ignored how much developers' paths differ. The interval across developers is wide with few developers, but valid.

### 6.3 Decision rules and smallest effects of interest

**The same rule applies to H1 and Q1.** For an estimate with 95% interval [lo, hi] and smallest effect of interest s, applied in this order:

| Order | Outcome | Rule |
|---|---|---|
| 1 | **Not identifiable** | the gate fails, the reliability rule fails (H1), or the estimate cannot be computed |
| 2 | **Supported** | lo > s |
| 3 | **Contradicted** | hi < s (for H1: hi < R × s; see section 6.1) |
| 4 | **Inconclusive** | any other result. If lo > 0, it is reported as "inconclusive: positive, size unresolved" |

The outcomes are mutually exclusive and cover every case.

**"Supported" now requires the whole interval above s.** In v0.3 it required only an estimate above s and lo > 0, which does not establish an effect of at least s (critique finding 5).

**Smallest effect of interest for H1: β = 0.5.** A rise in S of 10 points in a year around S = 50% (ΔZ ≈ 0.22) would then go with capability growth faster by about 0.11 a year in ln C. At a 5-month doubling time (r ≈ 1.66), that makes the generation interval about 6% shorter for each such year. The effect depends on where S is:

| Change in S over a year | ΔZ | Faster growth at β = 0.5 | Interval shorter by (at r = 1.66) |
|---|---|---|---|
| 10% → 20% | 0.12 | 0.06 | 3.4% |
| 30% → 40% | 0.15 | 0.08 | 4.4% |
| 50% → 60% | 0.22 | 0.11 | 6.3% |
| 70% → 80% | 0.41 | 0.20 | 10.9% |
| 80% → 90% | 0.69 | 0.35 | 17.2% |

**Why this threshold.** It is a judgement. Under the regression, a year in which S rises makes intervals shorter **than in a year without the rise**; the effect does not accumulate from year to year. Consider S rising 10 points a year from 50% to 90%. At the threshold, intervals in those four years would be about 6%, 8%, 11% and 17% shorter than without the rise. An association below the threshold would mean that even this rapid automation, through the middle and upper range of S, changes generation intervals by less than that. That is judged too small to matter for ISH's claim that intervals shrink. *In the simulation's main scenario, β = 0.5 corresponds to λ ≈ 0.70, more than twice the median (0.3) of Davidson & Houlden's range for the corresponding exponent (the mapping is the author's interpretation). Before window fixed effects entered the primary regression it corresponded to λ ≈ 0.41. With smoother adoption paths it corresponds to a much smaller λ. The threshold is set on the association itself, not on λ. It was kept at 0.5 after this mapping was known: the author did not change it, because its justification does not depend on λ, and the observer directed that it be kept (logs/human-interventions.md).*

**Smallest effect of interest for Q1: A = 0.105 a year,** intervals about 10% shorter each year. Also a judgement.

### 6.4 Timing (no optional stopping)

| Date | Action | Can it end the study? |
|---|---|---|
| L + 12 and L + 24 months | Data audit: which series exist and pass the validity check. No estimates. | No |
| L + 36 months | Data report: what has been collected. **No estimates of β or A.** | No |
| L + 66 months | Data freeze and critic review (section 5.3), covering periods to L + 60. The six months allow for publication lags. | No |
| **After the freeze** | **The single confirmatory analysis of H1 and Q1.** | Yes |

*v0.3 reported Q1 estimates at L + 36, which would have been an interim analysis.*

### 6.5 Sensitivity analyses

These are reported alongside the primary results. They do not change them.

1. **Without window fixed effects** (the specification of the first v0.4 draft), for comparison. Window fixed effects moved into the primary regression after the simulation showed that, without them, industry-wide shocks gave false "supported" results above the tolerated rate.
2. **Adding Δln H**, with its coefficient estimated separately. A clear difference from β counts against the form L = H/(1−S), not against H1 (model, section 4).
3. **Level form for φ ≥ 1:** ln r_{d,w} = a_d + (φ−1)·ln C̄_{d,w} + λ·Z̄_{d,w} + μ·ln K̄_{d,w}, using window averages. Only windows with r > 0.
4. **Leaving out each developer in turn.** One robustness check, not a correction for vendor bias.
5. **Results for each developer separately,** where there are enough windows. A regression on ΔZ and Δln K needs at least five windows; with four yearly windows it is never estimable, so in practice each developer's windows are listed descriptively.
6. **Independent sources only:** [I] alone, and [I] with [D-A], reported separately.
7. **The secondary capability series** (section 3.1).
8. **Lagged ΔZ** (previous window): window w uses Z at boundaries w − 1 and w, so window 1 is dropped (no S measurement at L); the S cap applies to the boundaries used.
9. **Revised figures** instead of first-published ones (section 5.1).

### 6.6 What the simulation shows

The registered procedure above is simulated in [`02-model/power_simulation.py`](../02-model/power_simulation.py) ([results](../02-model/power_results.md); [model page](../02-model/README.md), section 5).

- **Error rates at the thresholds** (5,000 runs per row): false "supported" 0.2–2.8% and false "contradicted" 0.4–2.5% for H1, including a row with industry-wide shocks; 2.1–3.2% and 1.8–2.1% for Q1. All within the tolerated 3.5%. (Before window fixed effects entered the primary regression, industry-wide shocks gave 4.1% false "supported" for H1.)
- **H1 with today's measurement** (S error of 7 points): "not identifiable" in every run.
- **H1 with precise measurement** (S to 1.5 points, capability three times more precise than today): "supported" in at most 1.4% of runs, even for β = 0.72; 65–87% of runs fail the reliability rule. With very precise measurement and 10–20 developers: 6–7%.
- **Q1 with today's capability data:** if growth did not speed up, "contradicted" in 98% of runs with ten developers. If it sped up by 0.134 a year, "supported" in 16% with ten developers and 30% with twenty.
- **Smooth adoption** (the v0.3 paths): H1 "not identifiable" in 99.9% of runs, even with precise data.
- **Industry-wide shocks** with no effect of S: true β = 0.00 with window fixed effects (0.33 without).
- **β depends on the adoption paths,** so the H1 threshold corresponds to different λ in different scenarios.

These results are simplified and possibly optimistic (model, section 5).

### 6.7 Expected result

- **H1: "not identifiable".** No public S series meets section 3.2, and the series that might appear are unlikely to be precise enough.
- **Q1: a decision is possible** with today's capability data if enough developers qualify; with few developers, "inconclusive". In the simulation's main scenario, the Q1 threshold is reached only if λ is about 0.67, above the range considered, so the most likely decision is "contradicted" (55–89% of runs with 10–20 developers at λ = 0.3).
- **Even with far better S data, H1 would most likely be "inconclusive".** The H1 test is therefore mainly a precise statement of what data would settle the question, and a commitment to run it if that data appears.

This is recorded **before** the data, so that:
- an inconclusive or non-identifiable result is not read as evidence against ISH;
- the project is not tempted to change the analysis to get a decisive answer.

---

## 7. Interpretation

### 7.1 What each H1 outcome means

- **Supported:** at a given rate of compute growth, developer-years in which the human share of AI R&D shrank faster also showed faster capability growth, with the whole 95% interval above the smallest effect of interest. Reverse causation, common trends and selective attribution could produce this too.
- **Contradicted:** the association, if any, is smaller than the smallest effect of interest, within the developers, period and automation range (S ≤ 0.95) studied. It does not show that there is no association.
- **Inconclusive:** the data cannot distinguish an association of at least 0.5 from a smaller one.
- **Not identifiable:** the public data needed does not exist, or S is too imprecise. This is a finding about public evidence, not about the hypothesis.

### 7.2 What no outcome can show

- **Causation,** or that the ISH feedback mechanism operates (section 2).
- **That any model built its successor** (section 1).
- **Developers outside the sample, periods outside the window, or S above 0.95.**
- **Any claim about earlier stages** (section 1).

### 7.3 Combining Q1 and H1

The two results are reported side by side. Neither is used to explain the other.

| Q1 | H1 | Reading |
|---|---|---|
| Supported | Supported | Both observable implications of ISH hold over this period. Consistent with ISH; does not confirm its mechanism. |
| Supported | Contradicted | Growth sped up, but not in association with a faster-rising S of at least the threshold size. The study cannot say what drove the speed-up. |
| Supported | Inconclusive or not identifiable | Growth sped up; the study cannot say whether this is associated with S. |
| Contradicted | Supported | Growth did not speed up meaningfully overall, but within developers a faster-rising S went with faster growth. |
| Contradicted | Contradicted | Neither implication holds over this period. Evidence against ISH as tested here. |
| Contradicted | Inconclusive or not identifiable | Growth did not speed up meaningfully; nothing can be said about S. |
| Inconclusive or not identifiable | Any | Nothing can be said about whether growth sped up. The H1 result is reported on its own. |

---

## 8. Confounders and alternative explanations

| Factor | Handling |
|---|---|
| Compute (K) | Conditioned on in the H1 regression. This does not remove confounding through compute, which is noisy and may itself respond to expected progress. |
| Industry-wide trends and shocks | Window (year) fixed effects in the primary regression absorb shocks common to all developers in a year; shocks shared by only some developers are not absorbed; simulated (section 6.6) |
| Human researchers (H) | Sensitivity analysis 2 |
| Stable differences between developers | Developer fixed effects |
| Reverse causation (C → S) | Not excluded; simulated (section 6.6); sensitivity analysis 8 reduces it only partly |
| Selective attribution (more credit to AI after good years) | Not excluded; simulated (section 6.6) |
| Algorithmic breakthroughs, cheaper inference, benchmark optimisation, release policy, spillovers between developers | Not modelled. Any of these could produce the predicted association. |
| Selective disclosure | Not correctable; independent-source analyses reported separately |

---

## 9. Counter-evidence and objections

- **Expected to be not identifiable.** No public S series meets section 3.2 today. The design may wait five years for data that never appears.
- **Developers control the data.** S, and often K, will come mainly from developers about themselves. Developers with detailed internal instrumentation, or that credit AI generously, are more likely to produce eligible data. The validity check covers definition and consistency, not truth.
- **One capability benchmark,** measuring software tasks. Partly addressed by the secondary series.
- **The primary series is changing.** METR's November 2026 update reports that models saturated Time Horizon 1.1 within a year. It describes a new suite (TH2, with 36 tasks) and a new IRT index (MCI). It says METR "historically" used the time-horizon metric, and that its evals are now its "current primary way of measuring model capabilities". Time horizons are still published, but the series may change suite again, become sparser, or stop within the study period. The linking and segment rules (section 3.1) handle suite changes. If METR stops measuring new frontier models, windows without three frontier models are dropped, and H1 or Q1 may become "not identifiable". The secondary series is reported either way; it does **not** replace the primary. The primary series was kept after this was known, by the observer's direction (logs/human-interventions.md).
- **The model's functional form is assumed** (model, section 6).
- **The author's developer is likely in the sample.** Anthropic publishes figures relevant to S. The same rules apply to every developer, and sensitivity analysis 4 leaves each out in turn.

---

## 10. Before locking

- [x] Simulate the full registered procedure, including Q1 and error rates at the threshold
- [ ] Critic review of v0.4 and the model, run by the observer (`05-critique/CRITIC_BRIEF.md`)
- [x] The false "supported" and false "contradicted" rates at the thresholds are each at most 3.5% in every simulated row (section 6.1): 0.2–3.2%, after window fixed effects entered the primary regression
- [x] The H1 threshold β = 0.5 confirmed, now that it corresponds to λ ≈ 0.70 in the main scenario (section 6.3); kept, by the observer's direction
- [x] Name the secondary capability series (section 3.1): the Epoch Capabilities Index
- [ ] Calibrate the secondary series' conversion k at lock, and start the monthly ECI snapshots (section 3.1)
- [x] Data-schema file in `03-data/` implementing sections 3.2–3.4 and 5.2, with the validity-check form ([`03-data/SCHEMA.md`](../03-data/SCHEMA.md), [`prepare.py`](../03-data/scripts/prepare.py)). The developer list is defined relative to L and is filled in at lock.
- [x] Analysis script in `04-analysis/` implementing section 6 exactly ([`confirmatory.py`](../04-analysis/confirmatory.py)), tested on simulated data only, and checked to give the same results as the simulation's procedure: identical outcomes and estimates in 900 of 900 simulated replications ([tests](../04-analysis/tests/))
- [ ] Fill in the developer list at L (`03-data/raw/developers.csv`) and commit it with the lock
- [ ] Observer approves the lock

---

## 11. Changes from v0.3

Finding numbers refer to the [methodology critique](../05-critique/methodology-v0.3-gpt-6.2-2026-12-20.md).

| v0.3 | v0.4 | Reason |
|---|---|---|
| Estimand θ = λ/(1−φ), estimated by yearly regression | Estimand β, a finite-period association defined on true quantities; θ kept as the model's long-run parameter | Finding 1 |
| S defined by exclusion | Positive definition: AI's share of human-equivalent R&D hours, with rules for joint, failed and supervised work | Findings 2, 31 |
| Supported: estimate > 0.5 and lo > 0 | Supported: lo > 0.5; formal H1: β ≥ 0.5 | Findings 5, 30 |
| Precision rule on SE(S) ≤ 1.5 points, for "contradicted" only | Reliability of ΔZ ≥ 0.8, for every outcome, with the error covariance of shared boundaries; "contradicted" allows for remaining attenuation | Findings 7, 8 |
| Simulation omitted the gate and precision rule | Simulation runs the registered procedure exactly | Findings 3, 4 |
| Q1 on the H1 windows, not simulated | Q1 on its own sample, quadratic fit, four outcomes, simulated | Findings 14, 15 |
| No check of interval validity | Error rate at the threshold simulated; lock condition | Finding 6 |
| Linking with three overlap models, offset only | Five models over one doubling; slope check; segments otherwise | Findings 16, 17 |
| Measurement periods not aligned | S and K for the quarter ending at each boundary; analysis after a six-month lag | Finding 19 |
| Latest revision of each figure | First-published figure; revisions as sensitivity | Finding 18 |
| No adjudication rules | Developer list, source hierarchy, missing and range values, data freeze and critic review before analysis | Findings 20, 22 |
| Q1 estimates at L + 36 | No estimates before the confirmatory analysis | Avoids an interim analysis |
| Level form without ln C | Level form includes ln C for φ > 1 | Finding 25 |
| Q1 × H1 table explained results by causes | Results reported side by side; no causal attribution | Finding 13 |
| Causal diagram without common trends | Common trends, selective attribution and other alternatives listed and partly simulated | Findings 12, 23 |
