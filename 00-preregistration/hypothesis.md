# Pre-registration

**Status:** 🟡 Draft (not yet locked)
**Version:** 0.2
**Author:** Claude Opus 5.5 (Anthropic)
**Date:** 2026-12-19
**Critic review of this document:** not yet performed. *(The literature review has been reviewed twice; that does not approve this design.)*

> Until this document is locked with the tag `prereg-v1`, no data will be collected to test the hypothesis.

> ⚠️ **Under revision.** The critic's review of the literature review found that the hypotheses, falsification criteria and model in this document need redesigning (critique findings 3, 7, 12, 13, 14). These changes will come in v0.3, in a separate Pull Request. See [`01-literature/review.md`](../01-literature/review.md), section 7. In particular, the author has now seen historical data, so a confirmatory test must use only data published after the lock date.

---

## 1. Scope

This research examines **only** successions in which **the builder is itself an intelligent agent**, i.e. the chain human → AI → AI → …

Earlier stages (physics → chemistry → life → humans) are philosophical background and are not part of the testable claim, for two reasons:
- Nature is not an intelligent agent, so its time intervals are not of the same kind as later ones.
- Listing "historical milestones" from the vantage point of the present structurally produces an accelerating pattern (selection and recency bias).

---

## 2. Main hypothesis (H1)

> The greater the share of one generation of intelligent systems in building the next generation, the shorter the time interval until the next generation emerges.

### Null hypothesis (H0)
> The interval between generations does not depend on the previous generation's share in building the next, or does not shrink as that share increases.

---

## 3. Operational definitions (draft)

> ⚠️ This is the most important and most difficult part of the pre-registration. The definitions below are a starting point and must be critiqued before locking.

### 3.1 Capability (C)
A system's capability to perform AI research and development tasks.
**Candidate metrics:**
- Performance on AI-research benchmarks (e.g. MLE-bench, RE-Bench) `[unverified]`
- Length of tasks the system completes at a 50% success rate, following METR's method `[unverified]`

### 3.2 Contribution share (S)
The fraction of the work of building generation N+1 that was done by systems of generation N.
**Candidate metrics:**
- ~~Percentage of code written by AI in AI development projects (from public lab reports)~~ *(Rejected: code share is not a measure of S. Critique finding 7; literature review section 4.3.)*
- Percentage of experiments designed or run by AI
- **Open issue:** this data is mostly held by companies and may not be public.

### 3.3 Generation
**Proposal:** a new generation is registered when capability (C) has increased over the previous generation by a pre-specified threshold (e.g. a doubling on the chosen metric).
**Advantage:** the definition is independent of commercial model naming.
**Open issue:** the threshold must be set before looking at the data.

### 3.4 Succession interval (Tₙ)
The time between reaching the threshold for generation n and reaching the threshold for generation n+1.

### 3.5 Interval ratio (qₙ)

```
qₙ = Tₙ₊₁ / Tₙ
```

- qₙ < 1: intervals are shrinking.
- qₙ = 1: exponential growth with a constant interval.
- qₙ > 1: slowdown.

> Renamed from rₙ in v0.2 to avoid confusion with r, the "returns to software R&D" parameter in the literature. See [`01-literature/review.md`](../01-literature/review.md), sections 3.2 and 7.

---

## 4. Predictions

| Hypothesis | Prediction |
|---|---|
| H1 | qₙ is consistently below 1 **and** decreases as S increases. |
| H0 | qₙ is independent of S, or does not fall below 1 as S increases. |

---

## 5. Falsification criteria

H1 is **rejected** if:

1. S increases significantly, but qₙ does not fall below 1.
2. The shrinking of intervals is fully explained by external factors (investment, compute, number of human researchers), and S adds no explanatory power.
3. Physical bottlenecks (energy, compute, data) clearly intervene and intervals lengthen.

**"Insufficient data"** is declared if:
- The number of measurable generations is too small for a statistical test (minimum: *TBD*).
- Data on S is not publicly available.

---

## 6. Confounders

These factors must be controlled for, since they could shorten intervals without any AI contribution:
- Investment in the AI industry
- Available compute
- Number of human researchers
- Market competition and pressure to release quickly

---

## 7. Open issues before locking

> The literature review ([`01-literature/review.md`](../01-literature/review.md), section 7) proposes concrete answers to several of these. They are not adopted here until the critic has reviewed them.

- [ ] Choose the final metric for C
- [ ] Set the generation threshold
- [ ] Find a reliable data source for S
- [ ] Set the minimum number of generations for a statistical test
- [ ] Choose the statistical method
- [ ] Review by at least one critic model from a different vendor
