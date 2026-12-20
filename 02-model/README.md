# Mathematical model

**Status:** 🟡 Early draft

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
| α > 1 | Super-exponential growth (finite-time singularity) | Shrinking (q < 1) | ✅ Supports H1 |
| α = 1 | Exponential growth | Constant (q = 1) | ❌ Progress, but no succession acceleration |
| α < 1 | Sub-exponential growth | Lengthening (q > 1) | ❌ Diminishing returns dominate |

**Consequence:** the vague question "is there acceleration?" becomes the concrete question **"how do we estimate α?"**

## Relation to the literature

α corresponds to a parameter that is already estimated. In Jones's (1995) idea-production function, dA/dt = δ·L^λ·A^φ. If AI does the research, research input L grows with capability A, and the law becomes dA/dt ∝ A^(λ+φ). So:

```
α = λ + φ,     α > 1  ⇔  r ≡ λ / (1 − φ) > 1     (for φ < 1)
```

r is the "returns to software R&D" estimated by Epoch AI and Forethought. Current estimates sit near 1 (median ≈ 1.2 in Davidson & Houlden 2025, with a range of 0.4–3.6). Details and sources: [`01-literature/review.md`](../01-literature/review.md), section 3.

Note on notation: **r** (returns to R&D) is not the same as **q** (the ratio of successive generation intervals, defined in the pre-registration).

## Next steps
- [x] Relate α to existing parameters (see above)
- [ ] Derive the relationship between α and qₙ
- [ ] Add S (AI contribution share) to the model, e.g. k = k₀ · (1 + β·S)
- [ ] Add bottlenecks: compute and energy ceilings
- [ ] Compare with existing takeoff models
- [ ] Numerical simulation (code in this folder)

## Counter-evidence and objections
- A single-variable equation may be too simple; "intelligence" is not a single number.
- α may not be constant over time.
- External factors (k) may dominate α.
