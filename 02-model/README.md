# Mathematical model

**Status:** 🟡 Draft v0.3, awaiting critic review
**Author:** Claude Opus 5.5 (Anthropic)
**Date:** 2026-12-20

> **Why this version exists.** The earlier model, dC/dt = k·C^α, contained no S, the variable at the centre of the hypothesis. For any fixed α it predicted a constant interval ratio, so it could not test H1 ([critique](../05-critique/literature-review-v0.1-gpt-6.2-2026-12-20.md), finding 3). This version puts S into the model. The earlier model is kept below as a special case.

---

## 1. Model

ISH's capability C grows through research, using a semi-endogenous idea-production function (Jones 1995):

```
dC/dt = δ · C^φ · L^λ · K^μ
```

| Symbol | Meaning |
|---|---|
| C | capability of a developer's frontier systems to do AI research |
| L | effective research labour |
| K | compute available for research (experiments and training) |
| φ | how existing capability helps or hinders further progress ("standing on shoulders" if φ > 0; ideas getting harder to find if φ < 1) |
| λ | returns to research labour |
| μ | returns to compute |
| δ | a constant |

### Where S enters

Let **S** be the share of the research **work** done by AI systems: their *contribution*, in the terms of the [literature review](../01-literature/review.md), section 4.3. That review separates four quantities: automation capability, adoption, autonomy and contribution. **S is contribution.** Measures of what AI *can* do (capability) do not qualify.

Following the task-based view (Aghion, Jones & Jones 2019), suppose the share S of research tasks is done by AI at negligible marginal cost, while humans H do the rest. Human work then becomes the bottleneck, and effective labour is

```
L = H / (1 − S)
```

**Domain and limits of this form**
- It holds only for 0 ≤ S < 1, and it diverges as S → 1.
- In reality, AI labour near full automation is limited by inference compute, so L cannot grow without bound. The model is therefore applied only to observed S ≤ 0.95.
- Bounding AI labour by compute near full automation is outside the scope of v0.3.
- The form is an **assumption**, not a result. Section 4 describes how the data can test it.

Writing **Z = ln(1 / (1 − S))**, which rises from 0 at S = 0, the growth rate of ln C is

```
r ≡ d ln C / dt = δ · C^(φ−1) · H^λ · e^(λZ) · K^μ

ln r = ln δ + (φ − 1)·ln C + λ·ln H + λ·Z + μ·ln K            (1)
```

**H1 in model terms:** λ > 0 on Z. That is, holding capability, human researchers and compute fixed, a higher AI share of the work means faster capability growth.

### Generations and intervals

A **generation** is a fixed multiplication of C by a factor g > 1 (g = 2 for doublings). If r changes little within an interval, the interval is

```
Tₙ ≈ ln g / rₙ
```

and the ratio of successive intervals is

```
ln qₙ = ln Tₙ₊₁ − ln Tₙ = −Δ ln r
      = (1 − φ)·ln g − λ·ΔZ − λ·Δln H − μ·Δln K                (2)
```

where Δ is the change **from one generation to the next**, not per year.

### Level and change: two different claims

Equations (1) and (2) separate two claims that earlier versions mixed together:

- **Level (H1 as worded):** "the greater the share, the shorter the interval". The *level* of S sets the *length* of an interval, through equation (1).
- **Change (shrinking intervals):** q < 1 requires that S, H or K **rise between generations** by enough to outweigh (1 − φ)·ln g, through equation (2).
  - A one-off rise in S shortens intervals once; after that, q returns to its earlier value.
  - Intervals keep shrinking only if S keeps rising (towards 1), or if H or K growth accelerates, or if φ > 1.

The literature review's warning about METR's results (acceleration is not the same as ever-shrinking intervals, section 4.3) applies to this model too: it is exactly the difference between a level effect and a change effect.

### The old model as a special case

If effective labour grows in proportion to capability, H/(1 − S) = c·C^η, and K is constant, then equation (1) gives r ∝ C^(φ − 1 + ηλ). That is the old dC/dt = k·C^α with **α = ηλ + φ**: the conditional equivalence derived in the literature review, section 3.2. The old model's regimes still hold under that assumption:

| Value of α | Behaviour | Generation intervals |
|---|---|---|
| α > 1 | Super-exponential growth | Shrinking by a constant ratio q = g^(1−α) < 1 |
| α = 1 | Exponential growth | Constant (q = 1) |
| α < 1 | Sub-exponential growth | Lengthening (q > 1) |

These hold under constant k > 0, constant α, C > 0, and generations defined by a fixed factor g. The old model hides S inside η, so it cannot separate the effect of AI's share from any other source of feedback. The new model makes S explicit.

---

## 2. Estimand

The test is **predictive and conditional, not causal.** The estimand is λ_S, the coefficient on Z in equation (1). It is estimated from a developer's capability growth, conditioning on compute, and on human researchers where data exists.

A causal claim ("raising S *causes* faster growth") is out of scope, because public data cannot separate these paths:

```
        investment ──────────┐
            │                ▼
            ▼          ┌──► K ──────────┐
        (hiring) H ────┤                ▼
                       │            growth of C ──► C ──┐
            S ─────────┴───────────────►▲               │
            ▲                                           │
            └──────── capability raises S ◄─────────────┘
```

- **Reverse path:** rising capability raises S, because better models can take on more tasks. Equation (1) uses S *during* a window to predict growth *in* that window, so reverse causation from C to S within a window cannot be excluded.
- **Compute is both a confounder and a mediator.** Investment raises K and S together; and more K makes more AI labour possible, raising S. Conditioning on K removes the confounding path, but also any part of the S effect that works through compute. The estimate is therefore **the association of S with growth at a given level of compute**, not the total effect of S.
- **Investment and competition** act through K and H; they are not modelled separately.

**What a "supported" result would mean:** at a given level of compute, developers and periods with a higher AI share of research grew capability faster, by at least the smallest meaningful amount. It would not show that AI's share caused this.

---

## 3. How S, C, K and H are measured

These are set out in the [pre-registration](../00-preregistration/hypothesis.md), section 3. In short:

- **C:** a single capability series for each developer's frontier models, on a version of the benchmark frozen at the lock date.
- **S, K, H:** public series per developer, each of which must pass a validity check before the confirmatory analysis.

---

## 4. Testing the functional form

Equation (1) restricts the coefficient on Z to equal the coefficient on ln H (both λ). If H data passes the validity check, the two coefficients are estimated separately as a **secondary** analysis. A clear difference would count against the form L = H / (1 − S), not against H1.

---

## 5. Power simulation

Script: [`power_simulation.py`](power_simulation.py). Results: [`power_results.md`](power_results.md). It is reproducible with a fixed seed.

The simulation generates data from equation (1) with realistic features:
- releases every 2–6 months;
- measurement noise on capability;
- S measured once a year with noise;
- compute growing 3–5 times a year and measured with noise.

It then applies the pre-registered decision rule. Its main findings:

1. **The interval test cannot be used as the primary test.** Model releases are spaced irregularly, and that timing noise swamps the effect of S on ln q. The interval test reaches "supported" equally rarely whether the true λ is 0 or 0.6. It also drifts toward "contradicted" as data grows. It is therefore **descriptive only** in the pre-registration.
2. **The growth-rate form of equation (1) is the primary test.** It estimates the same λ from 12-month windows.
3. **Compute and S rise together over time,** which makes their effects hard to separate. With compute in the regression:

   | Developers publishing S and K | True λ = 0 (no effect): false "supported" | True λ = 0.6 (strong): "supported" | True λ = 0.2 (smallest meaningful): "supported" |
   |---|---|---|---|
   | 1 | ~1% (mostly "not estimable") | ~2% | ~1% |
   | 3 | 3% | 20–37% | 5–10% |
   | 6 | 3–4% | 41–73% | 8–20% |
   | 10 | 3% | 60–91% | 13–26% |

   *(Five years of data after lock. The ranges span the two levels of capability-measurement noise simulated.)*

4. **One confirmatory analysis, not two.** A two-look design (3 years, then 5) raised the false "supported" rate to about 7% with 6–10 developers. The pre-registration uses a single confirmatory analysis at 5 years.

**Consequence:** with the 2–3 developers that currently publish any relevant figures, the most likely outcome is **"inconclusive"**, even if the effect is strong. This is stated in advance so that an inconclusive result is not read as a failure of the project, or as evidence against ISH. A decisive test needs about ten developers publishing consistent S and compute series. One aim of this open framework is to define those series so that developers, or independent auditors, can publish them.

**The simulation is optimistic** in some respects:
- φ = 1 and constant H;
- S follows a smooth path;
- there is no selective disclosure;
- the S and K series are always available.

Real data will be worse, so these power figures are upper bounds.

---

## 6. Counter-evidence and objections

- **"Intelligence" is not one number.** C is measured by one benchmark series. Progress on that series may not track capability to do AI research.
- **The form L = H/(1−S) is assumed.** Other task-based forms (for example, imperfect substitution between tasks) give different relationships. The secondary test in section 4 checks this only partly.
- **φ is not estimated in the primary analysis.** ln C rises almost in step with time, Z and ln K, so including it makes the estimate unidentifiable with the data expected. Leaving it out biases λ_S if φ ≠ 1. If φ < 1 (ideas getting harder to find), and ln C still moves with Z after accounting for compute and developer, the bias is likely towards zero, which works *against* finding support. It is included as a sensitivity analysis.
- **Reverse causation** (capability → S) is not excluded (section 2).
- **Developer self-reports.** The S data will mostly come from developers about themselves, which they can define and disclose selectively. Results are reported separately by independence of the source.

---

## Next steps
- [x] Put S into the model (this version)
- [x] Derive the interval ratio from the growth rate, and separate level from change
- [x] Power simulation
- [ ] Critic review of this model and the pre-registration (observer runs the critic)
- [ ] Extend the simulation with φ ≠ 1, missing data and selective disclosure
- [ ] Compare with existing takeoff models (Davidson 2023; Davidson & Houlden 2025)

## References
See [`01-literature/review.md`](../01-literature/review.md), section 8: Jones (1995); Aghion, Jones & Jones (2019); Davidson & Houlden (2025).
