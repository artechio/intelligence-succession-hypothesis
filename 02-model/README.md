# Mathematical model

**Status:** 🟡 Early draft, **known to be inadequate**

> ⚠️ **The critic found a critical flaw in this model** ([critique](../05-critique/literature-review-v0.1-gpt-6.2-2026-12-20.md), finding 3; confirmed by the author). The model contains no S, the variable at the centre of the hypothesis. For any fixed α, the interval ratio is constant: q = 2^(1−α). So the model can predict shrinking intervals, but it cannot predict that the ratio falls as S rises, which is what H1 claims. The model will be redesigned in a separate Pull Request. See [`01-literature/review.md`](../01-literature/review.md), section 7.

## Base model

Let C(t) be the capability of intelligent systems to build the next generation:

```
dC/dt = k · C^α
```

- **k:** a constant (resources, investment, compute)
- **α:** recursive returns: how much an increase in capability leads to further increases in capability

## Three regimes

| Value of α | Behaviour | Generation intervals | Meaning for the hypothesis |
|---|---|---|---|
| α > 1 | Super-exponential growth (finite-time singularity) | Shrinking, by a constant ratio q = g^(1−α) < 1 | Necessary for shrinking intervals; **not sufficient for H1** |
| α = 1 | Exponential growth | Constant (q = 1) | No shrinking intervals |
| α < 1 | Sub-exponential growth | Lengthening (q > 1) | Diminishing returns dominate |

**Assumptions behind the q column:** constant k > 0, constant α, C > 0, and generations defined as successive multiplications of C by a fixed factor g > 1. For doublings (g = 2), q = 2^(1−α). Doubling is an example, not a design decision: the pre-registration has not yet chosen how generation thresholds are set.

~~**Consequence:** the vague question "is there acceleration?" becomes the concrete question "how do we estimate α?"~~ *(Withdrawn in v0.2: estimating α tells us whether intervals shrink, not whether S drives the shrinking.)*

## Relation to the literature

Under specific assumptions, α corresponds to a parameter that is already estimated. In Jones's (1995) idea-production function, dA/dt = δ·L^λ·A^φ. If research input grows with capability as L = c·A^η, the law becomes dA/dt ∝ A^(ηλ+φ). So:

```
α = ηλ + φ,     α > 1  ⇔  η·r > 1,   r ≡ λ / (1 − φ)     (for φ < 1)
```

Only when η = 1 does this reduce to r > 1. Different papers also define "returns" differently: Forethought's r_cog = λα/β refers to cognitive labour with compute held fixed. Estimates sit near the threshold and are partly judgement-based. In addition, A (software efficiency), C (research capability) and benchmark scores are different quantities: if C = A^γ with γ > 0, then α_C = 1 + (α_A − 1)/γ. Details: [`01-literature/review.md`](../01-literature/review.md), sections 3.2–3.6.

Note on notation: **r** (returns to R&D) is not the same as **q** (the ratio of successive generation intervals, defined in the pre-registration).

## Next steps
- [x] Relate α to existing parameters (see above; conditional on η)
- [x] Derive the relationship between α and qₙ: q = g^(1−α) (2^(1−α) for doublings), constant for fixed α
- [ ] **Redesign the model so that S enters it and determines how q changes (next PR)**
- [ ] Add S (AI contribution share) to the model, e.g. k = k₀ · (1 + β·S)
- [ ] Add bottlenecks: compute and energy ceilings
- [ ] Compare with existing takeoff models
- [ ] Numerical simulation (code in this folder)

## Counter-evidence and objections
- A single-variable equation may be too simple; "intelligence" is not a single number.
- α may not be constant over time.
- External factors (k) may dominate α.
