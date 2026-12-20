# Mathematical model

**Status:** 🟡 Draft v0.3, awaiting critic review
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

Let **S** be the share of the research **work** done by AI systems: their *contribution*, in the terms of the [literature review](../01-literature/review.md), section 4.3. That review separates four quantities: automation capability, adoption, autonomy and contribution. **S is contribution.** Measures of what AI *can* do (capability) do not qualify.

Following the task-based view (Aghion, Jones & Jones 2019), suppose the share S of research tasks is done by AI at negligible marginal cost, while humans H do the rest. Human work then becomes the bottleneck, and effective labour is

```
L = H / (1 − S)
```

**Domain and limits of this form**
- It holds only for 0 ≤ S < 1, and it diverges as S → 1.
- In reality, AI labour near full automation is limited by inference compute. The model is applied only where measured S ≤ 0.95. Modelling that compute limit is outside the scope of v0.3.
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

**If φ = 1** (the knife-edge case), the level of S sets the growth rate directly through equation (1).

**Consequence for H1.** The hypothesis "the greater the share, the shorter the interval" is about the *level* of S. Under diminishing returns, the model says the relationship runs through the *rate at which S rises*. The pre-registration therefore tests this form:

> **H1 (model form):** at a given rate of compute growth, faster growth of AI's share of the work is associated with faster capability growth.

The power simulation (section 5) confirms that this distinction matters in practice. A test on the *level* of S fails even with near-perfect data when φ < 1, while a test on its *rate of rise* works.

### 1.4 Generations and intervals

A **generation** is a fixed multiplication of C by a factor g > 1 (g = 2 for doublings). While r changes little within an interval, Tₙ ≈ ln g / rₙ, so

```
ln qₙ = ln Tₙ₊₁ − ln Tₙ ≈ −Δ ln r
```

Intervals shrink (q < 1) only while the growth rate rises. From equation (3), sustained shrinking needs dZ/dt, g_H or g_K to keep *increasing*. A constant rate of rise in S gives a faster but steady growth rate, and therefore constant intervals. The literature review's warning (section 4.3: faster progress is not the same as ever-shrinking intervals) applies here exactly.

### 1.5 The old model as a special case

If effective labour grows in proportion to capability, H/(1 − S) = c·C^η, and K is constant, then equation (1) gives r ∝ C^(φ − 1 + ηλ). That is the old dC/dt = k·C^α with **α = ηλ + φ**, the conditional equivalence in the literature review, section 3.2. Under that assumption, with constant k > 0, constant α, C > 0 and a fixed factor g:

| Value of α | Behaviour | Generation intervals |
|---|---|---|
| α > 1 | Super-exponential growth | Shrinking by a constant ratio q = g^(1−α) < 1 |
| α = 1 | Exponential growth | Constant (q = 1) |
| α < 1 | Sub-exponential growth | Lengthening (q > 1) |

The old model hides S inside η. The new model makes it explicit.

---

## 2. Estimand

From equation (3), the primary estimand is

```
θ = λ / (1 − φ)
```

**θ is the association between how fast AI's share of the work rises and how fast capability grows, at a given rate of compute growth, within developers.** It is estimated from yearly windows (pre-registration, section 6.1). φ does not need to be estimated separately; it is absorbed into θ.

**The test is predictive and conditional, not causal.** Public data cannot separate these paths:

```
   investment ──► K growth ──────────────┐
       │                                 ▼
       └──► hiring (H) ──────────► capability growth ──► C
                                         ▲               │
   rise in S ────────────────────────────┘               │
       ▲                                                 │
       └──────────── better models raise S ◄─────────────┘
```

- **Reverse path.** Faster capability growth lets AI take over tasks faster, so S rises faster. The test cannot exclude this.
- **Compute is a confounder and a mediator.** Investment raises compute and S together, and more compute allows more AI labour. Conditioning on compute growth removes the confounding path, but also any part of the effect of S that works through compute.
- **Investment and competition** act through K and H. They are not modelled separately.

**What a "supported" result would mean:** at a given rate of compute growth, developer-years in which AI's share rose faster also showed faster capability growth, by at least the smallest meaningful amount. It would not show that the rise in S caused it.

---

## 3. How S, C, K and H are measured

See the [pre-registration](../00-preregistration/hypothesis.md), section 3.

---

## 4. Testing the functional form

In equation (3), dZ/dt and g_H share the coefficient λ/(1 − φ). If data on human researchers passes the validity check, the two coefficients are estimated separately as a **secondary** analysis. A clear difference would count against the form L = H / (1 − S), not against H1.

---

## 5. Power simulation

Script: [`power_simulation.py`](power_simulation.py). Results: [`power_results.md`](power_results.md). The script uses a fixed seed, so the results are reproducible.

The simulation generates data from equation (1) with:
- full dynamics, not the balanced-growth approximation;
- diminishing returns, calibrated so that with no effect of S the growth rate stays roughly steady while compute grows 3–5 times a year;
- releases every 2–6 months;
- only frontier models counting;
- S and compute measured once a year.

It then applies the pre-registered analysis exactly, including the S ≤ 0.95 cap.

It also applies cutoff rule 1: S and compute are first measured one year after lock, so five years give four yearly windows. It compares three levels of measurement noise:

| Noise level | Noise on ln C per model | Noise on S | Comment |
|---|---|---|---|
| **current** | 0.3 | 0.3 on the logit, about ±7 percentage points at S = 50% | Roughly today's public figures |
| **precise S** | 0.3 | 0.05 on the logit, about ±1 point | S measured far better than today; capability as today |
| **precise** | 0.1 | 0.05 on the logit | Both better than any public series available today |

### Main results

Percentage of runs reaching **"supported"**, five years after lock. λ values are the low end, median and high end of Davidson & Houlden's (2025) range for the exponent linking research labour to software progress. *(Mapping their exponent to λ here is the author's interpretation.)* The corresponding θ values are 0.64, 1.28 and 2.56.

| Noise | Developers | λ = 0 (no effect) | λ = 0.15 | λ = 0.3 | λ = 0.6 |
|---|---|---|---|---|---|
| current | 3 | 0 | 0 | 0 | 2 |
| current | 10 | 2 | 3 | 2 | 3 |
| precise S | 3 | 0 | 1 | 1 | 3 |
| precise S | 10 | 2 | 5 | 8 | 17 |
| precise | 3 | 1 | 2 | 6 | 9 |
| precise | 6 | 3 | 7 | 17 | 37 |
| precise | 10 | 3 | 11 | 33 | 61 |

*The full table, including "contradicted", "inconclusive", "not estimable" and the mean estimate of θ, is in [`power_results.md`](power_results.md).*

**Findings**

1. **The test is weak under every realistic scenario.** Even with both S and capability measured far more precisely than today, ten developers detect a strong effect only about 60% of the time in five years. Three developers almost never reach a decision.
2. **Noise in S biases the estimate towards zero.** At today's noise level, the mean estimate is close to 0 whatever the true θ (for example 0.02 when the true θ is 2.56, with ten developers). This creates **false "contradicted" results**: 10–12% with ten developers when the true effect is above the smallest effect of interest. With S measured to about ±1 point, the estimate is roughly unbiased and false "contradicted" results fall to 0–2%. The pre-registration therefore does not allow "contradicted" unless S is measured precisely enough (pre-registration, section 6.4).
3. **The false "supported" rate is 0–3%** with no effect, consistent with the nominal 2.5% one-sided rate given simulation error of about ±1 point.
4. **Many runs are "not estimable"** with 2–3 developers (44–96%), because years with fewer than three frontier models drop out.
5. **A test on the level of S fails** under diminishing returns, even with precise data. This is why the primary test uses the rate of rise.
6. **The interval test does not work as a test of S.** It reaches "supported" about equally rarely at every effect size. The simulation does not isolate why. Intervals are reported descriptively only.
7. **A two-look design** (3 years, then 5 if inconclusive) changed error rates only slightly. The pre-registration uses a single analysis anyway.

**Consequence.** With the public data available today, the expected outcome is **"not identifiable" or "inconclusive"**. This is stated before any data is collected. A decisive test would need all three of these:
- S measured to about ±1 percentage point, with that uncertainty reported;
- capability measured more precisely than today's benchmarks allow;
- around ten developers.

**What this means for the project.** As a test, this design is unlikely to settle H1 within five years. Its value is to define precisely what data would settle it, and to be ready if that data appears. This is a finding about the hypothesis's testability, and the observer may want to weigh it when deciding whether to lock.

**What the simulation leaves out**, so the real figures will be worse:
- missing years;
- selective disclosure;
- changes of definition;
- a changing benchmark (pre-registration, section 3.1).

---

## 6. Counter-evidence and objections

- **"Intelligence" is not one number.** C is measured by one benchmark series. Progress on that series may not track the capability to do AI research.
- **The form L = H/(1−S) is assumed.** Other task-based forms give different relationships. Section 4 tests this only partly.
- **The balanced-growth relation (3) is an approximation.** The growth rate adjusts towards r* at a speed of about (1 − φ)·r, roughly 0.4 a year under the simulation's calibration, so yearly windows are not at balance. The simulation includes the full dynamics, so its power figures already allow for this.
- **If φ ≥ 1, the level of S matters,** not only its rise. The level form is kept as a sensitivity analysis.
- **Reverse causation** (capability → S) is not excluded (section 2).
- **Developer self-reports.** S will mostly come from developers about themselves, which they can define and disclose selectively.

---

## Next steps
- [x] Put S into the model
- [x] Separate the level of S from its rate of rise; derive the balanced growth rate
- [x] Power simulation
- [ ] Critic review of this model and the pre-registration (run by the observer)
- [ ] Extend the simulation with missing data, selective disclosure and benchmark changes
- [ ] Simulate the power of the Q1 test
- [ ] Compare with existing takeoff models (Davidson 2023; Davidson & Houlden 2025)

## References
See [`01-literature/review.md`](../01-literature/review.md), section 8: Jones (1995); Aghion, Jones & Jones (2019); Bloom et al. (2020); Davidson & Houlden (2025).
