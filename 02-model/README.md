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
| α > 1 | Super-exponential growth (finite-time singularity) | Shrinking (r < 1) | ✅ Supports H1 |
| α = 1 | Exponential growth | Constant (r = 1) | ❌ Progress, but no succession acceleration |
| α < 1 | Sub-exponential growth | Lengthening (r > 1) | ❌ Diminishing returns dominate |

**Consequence:** the vague question "is there acceleration?" becomes the concrete question **"how do we estimate α?"**

## Next steps
- [ ] Derive the relationship between α and rₙ
- [ ] Add S (AI contribution share) to the model, e.g. k = k₀ · (1 + β·S)
- [ ] Add bottlenecks: compute and energy ceilings
- [ ] Compare with existing takeoff models
- [ ] Numerical simulation (code in this folder)

## Counter-evidence and objections
- A single-variable equation may be too simple; "intelligence" is not a single number.
- α may not be constant over time.
- External factors (k) may dominate α.
