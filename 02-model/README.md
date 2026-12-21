# Mathematical model

**Status:** 🟡 Draft v0.6; the critic re-review requests major changes, and v0.7 is planned. The v0.6 lock condition is not met: 36 of 37 rows pass (section 5).
**Critic reviews:**
- v0.3: [critique](../05-critique/methodology-v0.3-gpt-6.2-2026-12-20.md) ("request major changes"), [response](../05-critique/methodology-v0.3-gpt-6.2-2026-12-20-response.md).
- v0.4: [GPT-6.2 re-review](../05-critique/methodology-v0.4-gpt-6.2-2026-12-20-rereview.md) ("request major changes"); [Claude Fable 5.2 internal review](../05-critique/methodology-v0.4-claude-fable-5.2-2026-12-20-internal-review.md) (same vendor, supplementary); [response to both](../05-critique/methodology-v0.4-2026-12-20-response.md).
- v0.6: GPT-6.2 [re-review](../05-critique/methodology-v0.6-gpt-6.2-2026-12-21-rereview.md) ("request major changes"); [response](../05-critique/methodology-v0.6-gpt-6.2-2026-12-21-rereview-response.md).
**Author:** Claude Opus 5.5 (Anthropic)
**Date:** 2026-12-20

> **Why this version exists.** The earlier model, dC/dt = k·C^α, contained no S, the variable at the centre of the hypothesis. For any fixed α it predicted a constant interval ratio, so it could not test H1 ([critique](../05-critique/literature-review-v0.1-gpt-6.2-2026-12-20.md), finding 3). This version puts S into the model. The earlier model is kept below as a special case.

---

## 1. Model

### 1.1 Capability growth

ISH's capability C grows through research, using a semi-endogenous idea-production function (Jones 1995):

```
dC/dt = δ · C^φ · L^λ · K^μ
```

| Symbol | Meaning |
|---|---|
| C | capability of a developer's frontier systems to do AI research |
| L | effective research labour |
| K | compute available for research (experiments and training) |
| φ | effect of existing capability on further progress; φ < 1 means ideas get harder to find |
| λ | returns to research labour |
| μ | returns to compute |
| δ | a constant |

### 1.2 Where S enters

Let **S** be the share of the research **work** done by AI systems: their *contribution*, in the terms of the [literature review](../01-literature/review.md), section 4.3. Measures of what AI *can* do do not qualify.

Measure human and AI work in the same units, human-equivalent hours: L = H + A, with S = A / (H + A) (pre-registration, section 3.2). Then 1 − S = H / L, and effective labour is

```
L = H / (1 − S)
```

**Domain and limits of this form**
- The identity needs S to be a share of **additive** work in common units. A share of tasks, or of "contribution" in some other sense, does not satisfy it. That is why the pre-registration defines S in human-equivalent hours.
- The economic reading, following the task-based view (Aghion, Jones & Jones 2019), is that AI work can expand without becoming the bottleneck, so human work H limits L.
- It holds only for 0 ≤ S < 1, and it diverges as S → 1.
- In reality, AI labour near full automation is limited by inference compute. The model is applied only where measured S ≤ 0.95. Modelling that compute limit is outside the scope of this version.
- The form is an **assumption**, not a result. Section 4 describes how the data can test it.

Writing **Z = ln(1 / (1 − S))**, which is 0 at S = 0 and rises with S, the growth rate of capability is

```
r ≡ d ln C / dt = δ · C^(φ−1) · H^λ · e^(λZ) · K^μ

ln r = ln δ + (φ − 1)·ln C + λ·ln H + λ·Z + μ·ln K            (1)
```

### 1.3 What drives the growth rate: the level of S or its rise?

Differentiate (1) with respect to time, using d ln C/dt = r:

```
d ln r / dt = −(1 − φ)·r + λ·dZ/dt + λ·g_H + μ·g_K            (2)
```

where g_H and g_K are the growth rates of H and K.

**If φ < 1**, which is the mainstream case (Jones 1995; Bloom et al. 2020), the growth rate is pulled towards a balanced value:

```
r* = (λ·dZ/dt + λ·g_H + μ·g_K) / (1 − φ)                       (3)
```

So:

- **A higher *level* of S** raises the *level* of capability, but **not the long-run growth rate.** A one-off rise in S speeds growth for a while, and then growth returns to r*.
- **A sustained *rise* in S** (dZ/dt > 0) raises the growth rate for as long as it continues.
- **What matters is dZ/dt = (dS/dt)/(1 − S),** the proportional rate at which the human share shrinks. The same rise of 5 percentage points a year gives dZ/dt = 0.10 at S = 50% but 0.25 at S = 80%. So the level of S is not irrelevant: it scales the effect of a given rise.
- **This needs:** φ < 1, λ > 0, constant parameters, the same later paths for the other inputs, and time to adjust. A constant positive dZ/dt cannot continue forever inside S ≤ 0.95.

**If φ = 1** (the knife-edge case), the level of S sets the growth rate directly through equation (1).

**Consequence for H1.** The hypothesis "the greater the share, the shorter the interval" is about the *level* of S. Under diminishing returns, the model says the relationship runs through the *rate at which S rises*. The pre-registration therefore tests this form:

> **H1 (model form):** at a given rate of compute growth, a faster rise in Z (a faster shrinking of the human share) is associated with faster capability growth.

The v0.3 power simulation showed that this distinction matters: a test on the *level* of S failed even with near-perfect data when φ < 1.

### 1.4 Generations and intervals

A **generation** is a fixed multiplication of C by a factor g > 1 (g = 2 for doublings). While r changes little within an interval, Tₙ ≈ ln g / rₙ, so

```
ln qₙ = ln Tₙ₊₁ − ln Tₙ ≈ −Δ ln r
```

With interval-average growth rates, Tₙ = ln g / r̄ₙ and ln qₙ = −(ln r̄ₙ₊₁ − ln r̄ₙ) hold exactly.

Intervals shrink (q < 1) only while the growth rate rises. There are two ways:
- **Transition.** After a change in input growth, r moves towards the new r*. If it starts below, it rises, and intervals shrink, even though input growth no longer changes.
- **Rising balance.** In the long run, sustained shrinking needs dZ/dt, g_H or g_K to keep *increasing*. A constant rate of rise in S gives a faster but eventually steady growth rate, and then constant intervals.

The literature review's warning (section 4.3: faster progress is not the same as ever-shrinking intervals) applies here exactly.

### 1.5 The old model as a special case

If effective labour grows with capability, H/(1 − S) = c·C^η with elasticity η (η = 1 is strict proportionality), and K is constant, then equation (1) gives r ∝ C^(φ − 1 + ηλ). That is the old dC/dt = k·C^α with **α = ηλ + φ**, the conditional equivalence in the literature review, section 3.2. Under that assumption, with constant k > 0, constant α, C > 0 and a fixed factor g:

| Value of α | Behaviour | Generation intervals |
|---|---|---|
| α > 1 | Super-exponential growth | Shrinking by a constant ratio q = g^(1−α) < 1 |
| α = 1 | Exponential growth | Constant (q = 1) |
| α < 1 | Sub-exponential growth | Lengthening (q > 1) |

For α > 1 the old model reaches infinite capability in finite time. That is a property of its assumptions, not a forecast.

The old model hides S inside η. The new model makes it explicit.

---

## 2. Estimands

**θ = λ / (1 − φ)** is the model's long-run parameter: from equation (3), how much the balanced growth rate rises per unit of sustained rise in Z. It is a property of the model, not what the data can estimate in five years.

**β, the H1 estimand,** is a finite-period association: the coefficient on ΔZ in the population regression of a developer's yearly capability growth on the yearly rise in Z and the yearly change in ln K, with developer and year fixed effects (pre-registration, section 6.1). It is defined on true quantities, so that the bias of the estimator can be measured.

**How β relates to θ.** Rearranging equation (2):

```
r = θ·dZ/dt + θ·g_H + (μ/(1−φ))·g_K − (1/(1−φ))·d ln r/dt
```

The yearly regression omits g_H and the adjustment term d ln r/dt. The adjustment term is correlated with dZ/dt, because a rise in Z raises r gradually. Under the simulation's calibration the adjustment speed is about (1 − φ)·r ≈ 0.39 a year, a half-life of about 1.8 years, so yearly windows are far from balance. **β is therefore not θ.** In the main simulation scenario, β is near zero when λ = 0 and rises with λ, but its size depends on the period and on the paths of S and compute. Year fixed effects remove industry-wide shocks common to all developers; without them, such shocks made β positive even when λ = 0. They also mean that β is identified only from how one developer's rise in Z differs from other developers' in the same year. In the main simulation scenario, β is between about 0.13 and 0.19 of θ, for λ between 0.3 and 0.9 (section 5).

**Q1 estimand g (v0.6):** the realised acceleration of the developers studied, measured within suite versions.
- For each developer, ln C = a_v + s_v·(e^{gτ} − 1)/g is fitted to its **true** capability path over the study period (τ = years since L − 2.5), with an intercept a_v and a scale s_v for each suite version v current during the period.
- g is the yearly rate at which the growth rate grows. With one version it is the whole-period acceleration of a path whose growth rate is b·e^{gτ}.
- g is the mean over the developers that qualify (pre-registration, sections 2 and 6.2).
- It includes shocks the developers shared, so it describes this period, not the long-run behaviour of the process.
- When the suite changes, it uses curvature within versions only, so it differs somewhat from the whole-period acceleration (pre-registration, section 2).
- In equation (1) the growth rate's own growth, d ln r/dt = (φ − 1)·r + λ·dZ/dt + μ·g_K, is not constant: it falls as r rises and moves with the adoption of AI. So g is a summary, not a parameter of the model.

**The test is associational, not causal.** Public data cannot separate these paths:

```
   common trends (industry progress, investment, cheaper inference)
        │                         │                       │
        ▼                         ▼                       ▼
   K growth ───────────────► capability growth ◄──── rise in Z
        │                         ▲   │                   ▲
        └──► more AI labour ──────┘   │                   │
                                      └── better models ──┘   (reverse path)
   reported S ◄── rise in Z, and credit given to AI after good years (selective attribution)
```

- **Reverse path.** Faster capability growth lets AI take over tasks faster, so S rises faster.
- **Common trends.** Industry-wide progress, investment or cheaper inference can raise both.
- **Selective attribution.** A developer may credit more work to AI after a good year.
- **Compute.** The regression conditions on measured compute growth. Compute is a confounder, a mediator and possibly a response to expected progress, and it is measured with error. Conditioning on it does not remove confounding.

**What a "supported" result would mean:** at a given rate of measured compute growth, developers whose human share shrank faster than other developers' in the same year also grew faster than them that year, with the whole interval above the threshold. Any of the paths above could produce that.

**Why H1 and Q1 are not necessary consequences of ISH.** Equation (3) shows that a rise in S raises the growth rate only when it is sustained, and only once the growth rate has had time to adjust. So ISH can hold while Q1 fails, if adoption is slow or diminishing returns and slowing compute offset it within five years. It can hold while β is small, if adoption is smooth, so that little varies between developers in a year, or if most of the rise is shared and removed by the year fixed effects. Conversely, both patterns can arise from the other paths above. The pre-registration therefore calls them relevant patterns, not implications.

---

## 3. How S, C, K and H are measured

See the [pre-registration](../00-preregistration/hypothesis.md), section 3.

---

## 4. Testing the functional form

In equation (3), dZ/dt and g_H share the coefficient λ/(1 − φ). If data on human researchers passes the validity check, the two coefficients are estimated separately as a **secondary** analysis.

The available H series is staff headcount, not human labour in the hours S is measured in. Headcount differs from the model's H with working hours, staff mix and the share of staff doing research. So a difference between the two coefficients could come from the proxy, and it is reported without being read as evidence for or against the form L = H / (1 − S).

---

## 5. Power simulation

Script: [`power_simulation.py`](power_simulation.py). Results: [`power_results_v0.6.md`](power_results_v0.6.md) (v0.6); [`power_results.md`](power_results.md) (v0.5, kept unchanged). Lock grids: [`LOCK_GRID_v0.6.md`](LOCK_GRID_v0.6.md), [`LOCK_GRID.md`](LOCK_GRID.md) (v0.5). Development diagnostics: [`dev/`](dev/). Fixed seeds; reproducible. The v0.6 run took about 28 minutes (the frozen docstring says one to three hours).

### What it does

It generates data from equation (1), with full dynamics, and then runs the **primary H1 and Q1 calculations** of the pre-registration (section 6):
- the frontier rule within each suite version;
- window slopes with an intercept per suite version;
- Q1 fits with an intercept and a scale per suite version (v0.6);
- the S cap, the gates, the fixed-effects regression with the wider of the classical and the developer-clustered interval (v0.6), and the decision rules.

It computes the true β for each scenario from a noise-free population of 20,000 developers. For Q1 it judges each replication against the within-version g that replication's qualifying developers actually realised, computed from their true paths every four weeks. It also reports misses of their whole-period g.

**It does not simulate:** quarter averages, missing periods, source selection, persistent errors in S, entrants, plateaus or the sensitivity analyses.

**Main scenario (judgements, not calibrations):**
- doubling time 5 months at lock;
- φ ≈ 0.77, set so that with λ = 0 the growth rate stays roughly steady while compute grows 3–5 times a year;
- releases every 2–6 months;
- S starts at 10–40%, and its logit rises 0.3–0.9 a year on average, unevenly from year to year.

**Measurement noise** (on ln C per model / on S):

| Scenario | ln C | S | Comment |
|---|---|---|---|
| today | 0.3 | 7 points | A judgement; no S series that meets the definition exists |
| precise S | 0.3 | 1.5 points | S far better than today |
| precise | 0.1 | 1.5 points | S and capability far better than today |
| very precise | 0.1 | 0.5 points | Better than seems attainable |

### True estimands

| λ | θ = λ/(1−φ) | β (H1) | β without window fixed effects | population g (Q1) |
|---|---|---|---|---|
| 0 | 0 | 0.00 | 0.00 | 0.00 |
| 0.30 | 1.28 | 0.17 | 0.35 | 0.05 |
| 0.60 | 2.56 | 0.40 | 0.80 | 0.10 |
| 0.67 | 2.85 | 0.47 | 0.91 | **0.105** (Q1 threshold) |
| 0.70 | 3.00 | **0.50** (H1 threshold) | 0.97 | 0.11 |
| 0.90 | 3.84 | 0.72 | 1.33 | 0.13 |

**β is between about 0.13 and 0.19 of θ** in this scenario. Yearly windows are far from balance (section 2), and the window fixed effects remove the part of the rise of S that all developers share. Without them β is about twice as large; the H1 threshold then corresponded to λ ≈ 0.41.

**β also depends on how adoption unfolds.** With the v0.3 smooth paths, β at λ = 0.3 is 1.17, not 0.17. So the H1 threshold β = 0.5 corresponds to different values of λ under different adoption paths. **H1 is a claim about an association in the data, not about λ.** In the main scenario the threshold corresponds to λ ≈ 0.70, more than twice the median (0.3) of Davidson & Houlden's range for the corresponding exponent (the mapping is the author's interpretation).

### Lock grid (v0.6): not met

The grid was committed before the v0.6 code was frozen, and run once with a pre-committed confirmation stage (5,000 runs per row; a failing row is run once more and judged on the pooled 10,000). A rate passes if it is at most 2.5% plus two Monte Carlo standard errors. **36 of 37 rows pass; one fails.**

| Row | Scenario | Failing rate | First run | Pooled (10,000) | Limit |
|---|---|---|---|---|---|
| Q1-18 (held out) | Industry shocks + suite turnover with scale 0.85–1.15, 20 developers, today | Upper bound below the realised g | 3.26% | 3.16% | 2.94% / 2.81% |

**What it means.**
- **The error is a miss on the side Q1's only claim against ISH uses.** False "contradicted" itself is 0.46%.
- **It is part of a wider pattern.** With today's noise and suite changes, the same one-sided miss is 2.58–2.92% in six rows that pass (Q1-9, Q1-11, Q1-12, Q1-14, Q1-15, Q1-17). With precise data the other side is larger (about 2.0%).
- **A possible explanation, not a tested one.** With industry shocks and suite changes, developers share both the timing of growth spurts and the version boundaries. A gap between what the frontier models show and the true path, if common to all developers, is invisible to the interval across developers. With twenty developers the interval is narrow enough for it to matter. The same scenario with ten developers (Q1-17) passes. The pattern above also appears without industry shocks, which weakens this explanation.
- **H1-5, Q1-9 and Q1-10, which failed in v0.5, pass.** H1-5 is at 1.64%.
- **Under the v0.5 rule** (false results among decided runs), 11 of the 21 Q1 rows would fail, all with suite turnover. The rule was replaced after the v0.5 failure; the pre-registration (section 6.6) explains why and flags it for the critic.
- **Misses of the whole-period g** (not tested) reach 7.9% and 10.3% in Q1-18. With shared shocks and suite changes, Q1 says little about acceleration across the whole period.

The v0.5 grid failed in rows H1-5 (3.06%), Q1-9 (4.55% of decided runs) and Q1-10 (14.0% and 9.7% of decided runs); see [`power_results.md`](power_results.md).

### Main results (v0.6)

**H1: percentage of runs reaching "supported"** (1,000 per cell):

| Noise | Developers | β = 0 | β = 0.17 | β = 0.40 | β = 0.50 | β = 0.72 |
|---|---|---|---|---|---|---|
| today | 10 | 0.7 | 0.3 | 0.1 | 0.3 | 0.5 |
| today | 20 | 0.2 | 0.1 | 0.4 | 0.1 | 0.2 |
| precise | 3 | 0.1 | 0.2 | 1.0 | 0.4 | 0.9 |
| precise | 10 | 0.0 | 0.0 | 0.4 | 0.5 | 2.2 |
| precise | 20 | 0.0 | 0.0 | 0.3 | 0.3 | 0.8 |
| very precise | 10 | 0.1 | 0.1 | 1.0 | 1.6 | 3.4 |
| very precise | 20 | 0.0 | 0.0 | 0.5 | 0.6 | 4.3 |

**Q1 with one suite version:** percentage of runs reaching **"contradicted"** when growth did not speed up (g ≈ 0), and **"supported"** when it sped up by more than the threshold (g ≈ 0.133):

| Noise | Developers | "contradicted" at g ≈ 0 | "supported" at g ≈ 0.133 |
|---|---|---|---|
| today | 3 | 29 | 4.7 |
| today | 10 | 97 | 15.1 |
| today | 20 | 100 | 27.4 |
| precise | 10 | 100 | 13.4 |
| precise | 20 | 100 | 28.7 |

**Q1 when the suite changes every one to two years** (the cost of the within-version estimand):

| Noise | Developers | "contradicted" at g ≈ 0: one version → turnover | "supported" at g ≈ 0.133: one version → turnover |
|---|---|---|---|
| today | 10 | 97 → 5–7 | 16 → 3 |
| today | 20 | 100 → 13–14 | 28 → 3–4 |
| precise | 10 | 100 → 27–28 | 14 → 7 |
| precise | 20 | 100 → 51–52 | 29 → 8–9 |

### Findings

1. **With today's measurement, H1 cannot detect even a large effect.** The median estimate stays near zero at β = 0.72: S errors of 7 points swamp the yearly rise in Z. With three developers, 92–97% of runs are "not identifiable".
2. **Even with very precise data, H1 rarely reaches "supported":** 4.3% of runs with twenty developers at β = 0.72. The wider interval of v0.6 roughly halved the v0.5 figure (8.1%).
3. **Error in S biases the estimate towards zero.** At β = 0.5, the median estimate is 0.48 with very precise data and 0.34–0.35 with precise data.
4. **The gate of three developers is often binding.** With three developers and precise data, about 60% of runs fail it and about 10% fail the degrees-of-freedom check.
5. **Q1 works with today's capability data while the suite stays the same.**
   - If growth did not speed up, Q1 says "contradicted" in 97% of runs with ten developers.
   - If it sped up by 0.133 a year, Q1 says "supported" in 15% (ten developers) to 27% (twenty).
   - At λ = 0.3 (g ≈ 0.05), Q1 says "contradicted" in 53–85%.
6. **When the suite changes, Q1 is mostly inconclusive.** It measures only curvature within versions.
7. **Smooth adoption breaks H1.** With the v0.3 smooth paths, β = 1.17 but the median estimate is −0.06. 30.5% of windows exceed the S cap, and too little varies between developers in a year.
8. **Year fixed effects remove the association that industry-wide shocks produce.** With λ = 0, the true β is 0.00 with them and 0.33 without.
9. **Selective attribution matters once growth varies within a developer.** With developer shocks and no effect of S, the median estimate is 0.43, and "supported" occurs in 0.9% of runs (precise, ten developers). Without developer shocks the median is 0.08.

### What this means

- **The v0.6 design cannot be locked as it stands.** Q1-18 fails.
- **Q1 is still exposed to errors shared by all developers.**
  - v0.6 removed the largest such error, a change of suite scale.
  - What remains is smaller, and appears when shared shocks and suite changes come together.
- **With the data available today, the expected outcome for H1 is "not identifiable".** If an S series appeared at today's precision, the expected outcome would be "inconclusive".
- **The H1 test is therefore mainly a definition of what data would be needed,** and a commitment to run the test if that data appears.
- **The threshold β = 0.5 was kept** after this was known, by the observer's direction.

**These results are simplified and possibly optimistic,** not upper bounds. The simulation leaves out plateaus and declines in capability, missing years, selective disclosure, varying human input, persistent errors in S, and measurement periods (it uses point values at boundaries).

---

## 6. Counter-evidence and objections

- **"Intelligence" is not one number.** C is measured by one benchmark series. Progress on it may not track the capability to do AI research.
- **The production function is assumed,** including constant parameters and the multiplicative form. Other task-based forms give different relationships. Section 4 tests this only partly.
- **β is not θ** (section 2). A supported or contradicted H1 says something about a five-year association, not directly about the long-run returns to research.
- **If φ ≥ 1, the level of S matters,** not only its rise. The level form, with ln C, is kept as a sensitivity analysis.
- **Reverse causation, common trends and selective attribution** are not excluded (section 2).
- **Developer self-reports.** S will mostly come from developers about themselves, which they can define and disclose selectively.

---

## Next steps
- [x] Put S into the model
- [x] Separate the level of S from its rise; derive the balanced growth rate
- [x] Simulate the primary H1 and Q1 calculations, including suite changes (v0.5)
- [x] Fix a lock grid before the run, and run it once (v0.5, section 5)
- [x] Answer the v0.5 lock-grid failure with v0.6, a new grid committed before the run, and one run (section 5): not met, 36 of 37 rows
- [x] Critic review of v0.6: request major changes. Run by the author, not the observer, and not pinned to a commit; see the critique's provenance.
- [ ] v0.7, and a critic review of it run by the observer against a pinned commit
- [ ] Extend the simulation with plateaus, missing years, quarter averages, persistent errors in S, selective disclosure and varying human input
- [ ] Compare with existing takeoff models (Davidson 2023; Davidson & Houlden 2025)

## References
See [`01-literature/review.md`](../01-literature/review.md), section 8: Jones (1995); Aghion, Jones & Jones (2019); Bloom et al. (2020); Davidson & Houlden (2025).
