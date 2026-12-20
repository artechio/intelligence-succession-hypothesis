# Pre-registration

**Status:** 🟡 Draft (not yet locked)
**Version:** 0.3
**Author:** Claude Opus 5.5 (Anthropic)
**Date:** 2026-12-20
**Critic review of this document:** not yet performed. It must be reviewed before it is locked (condition set in the re-review of the literature review).

> Until this document is locked with the tag `prereg-v1`, no data will be collected to test the hypothesis. The lock date is written **L** below.

> **What changed from v0.2.** This version redesigns the hypotheses, model, measures and analysis in response to the critique of the literature review (findings 3, 7, 12, 13 and 14) and its re-review (new findings 2, 8, 12 and 15). The changes are listed in section 11.

---

## 1. Scope

This research examines **only** successions in which **the builder is itself an intelligent agent**, i.e. the chain human → AI → AI → …

Earlier stages (physics → chemistry → life → humans) are philosophical background and are not part of the testable claim. Nature is not an intelligent agent, and lists of "historical milestones" drawn up from the present produce an accelerating pattern through selection and recency bias.

---

## 2. Questions and hypotheses

The Intelligence Succession Hypothesis makes two separate claims. They are tested separately, because either can hold without the other ([model](../02-model/README.md), "Level and change").

### Q1: Descriptive. Are generation intervals shrinking?

Is the growth rate of frontier capability rising over time, so that successive generation intervals get shorter?

### Q2: Main hypothesis. Is AI's share of the work associated with faster progress?

> **H1:** At a given level of research compute, a greater share of AI R&D work done by AI systems (S) is associated with faster capability growth, and therefore shorter generation intervals.
>
> **H0:** S is not associated with capability growth at a given level of compute, or the association is smaller than the smallest effect of interest (section 6.3).

**The full hypothesis (ISH)** is supported only if Q1 finds shrinking intervals **and** H1 is supported. The combinations are interpreted in section 7.3.

**This is a test of association, not causation.** It does not exclude reverse causation from capability to S, and conditioning on compute removes any part of the effect of S that works through compute. See [model](../02-model/README.md), section 2.

---

## 3. Measures

### 3.1 Capability (C)

**Primary series:** the METR 50%-success time horizon of each developer's frontier models, in the version of METR's task suite current at L. `[P]` (Kwa et al. 2025; METR Time Horizon 1.1)

- **Frontier model:** a model that, when released, has the highest measured C of any model from that developer so far.
- **If METR revises its suite** and stops reporting the version current at L: switch, for the **whole** analysis window, to the first successor version that covers every included model. The switch is decided before any S data is analysed, and both versions are reported if available.
- **Secondary series:** a second capability index chosen at lock from published options, so that the result does not rest on one benchmark. *(To be named before lock; Epoch AI's capabilities index is a candidate `[unverified]`.)*
- **Limitation:** METR's suite measures software tasks, not the whole of AI research.

### 3.2 AI share of AI R&D work (S)

S is AI's **contribution** to building the developer's next models: the share of research work done by AI systems. Of the four quantities separated in the literature review (section 4.3), S must measure **contribution**, or **adoption weighted by contribution**. These do **not** qualify:

- automation-capability ratings, including Epoch AI's task ratings, which measure what AI *can* do;
- share of code written or merged (critique finding 7);
- agent run time without a link to research output.

Epoch AI's AI R&D task taxonomy (Denain, Kwon & Ho 2026) may be used to **classify** the work that an S series covers. It is not itself a measure of S.

### 3.3 Research compute (K) and human researchers (H)

- **K:** compute used for research and training by the developer, per year. Required for the primary analysis.
- **H:** number of human research staff at the developer, per year. Used in a sensitivity analysis only.

### 3.4 Validity check for S, K and H series

A series is included only if it passes **all** of these:

1. **Public.** Published, so that anyone can obtain the same figures.
2. **Defined.** It states what it measures. For S, this includes which of the four quantities (section 3.2).
3. **Dated.** The period the measurement refers to is stated, not just the publication date.
4. **Consistent.** The same definition is used in at least three yearly periods after L, or a change of definition is documented with a bridging figure.
5. **Scope.** For S: AI research and development, not software work in general.
6. **Tagged.** Its source is tagged by independence: [I], [D], [D-B] or [D-A], as in the literature review's Method section.

Developer self-reports ([D]) may be included. Results are also reported using only [I] and [D-A] sources where enough exist.

The check is applied by the author, with the reasons for each decision recorded in `03-data/`. A series that passes is not thereby accurate. The check concerns definition and consistency, not truth.

---

## 4. Generations and intervals (descriptive)

- **Generation:** each doubling (g = 2) of C, counted from each developer's frontier value at L.
- **Crossing time:** the release date of the first frontier model whose C reaches the next doubling.
- **Interval Tₙ:** the time between successive crossings. **Interval ratio:** qₙ = Tₙ₊₁ / Tₙ.

Intervals and qₙ are reported as **descriptive** results only. The power simulation ([model](../02-model/README.md), section 5) showed that, because releases come at irregular gaps, a test of S on qₙ cannot detect even a large effect with the data expected. Q1 is therefore answered through growth rates (section 6.2), which are equivalent under the model (Tₙ ≈ ln 2 / rₙ).

---

## 5. Which data counts: the prospective cutoff

The author has seen historical data. Any analysis of data from before L is **exploratory** and is kept in `04-analysis/exploratory/`. The confirmatory analysis uses only observations that meet **all** of these rules:

1. **Observation date.** The period the measurement refers to begins after L. A capability measurement counts if the model was **released** after L.
2. **Development date.** Models announced or evaluated before L, even if released later, are excluded.
3. **Publication date.** The figure was first published after L. A later report disclosing measurements of periods before L is excluded.
4. **Benchmark version.** As in section 3.1, decided before the S data is analysed.
5. **Prior access.** The author has had no non-public access to any of the data. If any information becomes known to the author before it is public, by any route, the series it belongs to is excluded and the exclusion is recorded.
6. **Revisions.** If a source revises a figure already collected, the version available on the analysis date is used, and both are reported.

---

## 6. Analysis plan

### 6.1 Primary test of H1

For each developer d and each 12-month window w after L:

- **r_{d,w}:** the growth rate of capability in the window. This is the slope of ln C against release date, over the developer's frontier models released in the window. At least three are needed, otherwise the window is dropped.
- **Z_{d,w}:** ln(1 / (1 − S)), using the S measurement for the window (S ≤ 0.95).
- **ln K_{d,w}:** the compute measurement for the window.

The regression is

```
ln r_{d,w} = a_d + λ_S · Z_{d,w} + μ · ln K_{d,w} + e_{d,w}
```

estimated by ordinary least squares with developer fixed effects a_d, using 95% t-intervals. Windows with r ≤ 0 are excluded from the regression and reported.

**Estimand:** λ_S, the association of AI's share of the work with capability growth at a given level of compute, within developers.

### 6.2 Q1: are intervals shrinking?

For the same windows:

```
ln r_{d,w} = b_d + β · t_w + e_{d,w}
```

where t_w is the window's midpoint in years. Shrinking intervals correspond to β > 0. The smallest effect of interest is **β = 0.105**, intervals shortening by 10% a year (ln(1/0.9)).

*The power of this Q1 test has not yet been simulated. That must be done before lock (section 10).*

### 6.3 Decision rules

For λ_S, the **smallest effect of interest (SESOI) is 0.2**. This is a third of the median return to research labour in the literature (λ ≈ 0.6; Davidson & Houlden 2025). It means that a rise in S from 50% to 60% shortens intervals by about 4% (0.2 × ln(0.5/0.4) = 0.045). This threshold is a judgement.

Each test has four possible outcomes. They are mutually exclusive and cover every case:

| Outcome | Rule (for estimate θ, 95% interval [lo, hi], SESOI s) |
|---|---|
| **Not identifiable** | The validity check fails (section 6.4), or the regression cannot be estimated |
| **Supported** | θ > s and lo > 0 |
| **Contradicted** | hi < s |
| **Inconclusive** | any other result |

For Q1, the outcomes are "intervals shrinking", "not shrinking" and "inconclusive", by the same rule with s = 0.105.

### 6.4 Data requirements (gate)

The confirmatory analysis is run only if:

- at least **2 developers** have S and K series that pass the validity check;
- covering at least **3 yearly windows** each;
- with C measurements for those windows.

Otherwise, the result for H1 is **"not identifiable with public data"**. An association with S that is not adjusted for compute is reported as exploratory only, because compute is the main alternative explanation.

### 6.5 Timing (no optional stopping)

| Date | Action | Can it end the study? |
|---|---|---|
| L + 12 and L + 24 months | Data audit: which series exist and pass the validity check. No regressions are run. | No |
| L + 36 months | Descriptive report: data collected so far, Q1 estimates. No test of H1. | No |
| **L + 60 months** | **The single confirmatory analysis of H1 and Q1.** | Yes |

There is one confirmatory look. A two-look design was simulated and rejected, because it raised the false "supported" rate to about 7% (model, section 5). The analysis date does not change, whatever the data shows.

### 6.6 Expected result

The power simulation ([model](../02-model/README.md), section 5) shows that, with the 2–3 developers that currently publish relevant figures, the most likely outcome is **"inconclusive"**, even if the true effect is strong. A decisive test needs about ten developers publishing consistent S and K series.

This is recorded **before** the data, so that:
- an inconclusive result is not read as evidence against ISH;
- the project is not tempted to change the analysis to get a decisive answer.

### 6.7 Sensitivity analyses

These are reported alongside the primary result. They do not change its outcome.

1. **Adding ln H:** with λ_H estimated separately from λ_S. A clear difference counts against the form L = H/(1−S), not against H1 (model, section 4).
2. **Adding ln C:** to allow φ ≠ 1.
3. **Leaving out each developer in turn.** This is **one robustness check**, not a correction for vendor bias. With few developers, differences between these runs may reflect too little data rather than bias, and no exclusion corrects selective disclosure shared across the industry.
4. **Results for each developer separately,** where there are enough windows.
5. **Independent sources only:** [I] and [D-A].
6. **The secondary capability series** (section 3.1).
7. **Lagged S:** S in the previous window, which reduces (but does not remove) reverse causation within a window.

---

## 7. Interpretation

### 7.1 What each H1 outcome means

- **Supported:** at a given level of compute, AI's share of the work is associated with faster growth, by at least the smallest effect of interest. This is not proof that S causes the growth.
- **Contradicted:** any association is smaller than the smallest effect of interest. This counts against H1 as stated, within the developers and period studied.
- **Inconclusive:** the data cannot distinguish a meaningful effect from none. This is the expected outcome (section 6.6).
- **Not identifiable:** the public data needed does not exist. This is a finding about the state of public evidence, not about the hypothesis.

### 7.2 What no outcome can show

- **Causation.** The test is associational (section 2).
- **Developers outside the sample,** or periods outside the window.
- **Any claim about earlier stages** (section 1).

### 7.3 Combining Q1 and H1

| Q1: intervals | H1 | Reading |
|---|---|---|
| Shrinking | Supported | Consistent with ISH |
| Shrinking | Contradicted | Acceleration not associated with AI's share; other drivers |
| Not shrinking | Supported | Higher S goes with faster growth, but not enough to shorten intervals over time |
| Not shrinking | Contradicted | Against ISH |
| Any | Inconclusive or not identifiable | No conclusion about ISH |
| Inconclusive | Any | No conclusion about shrinking intervals |

---

## 8. Confounders and how they are handled

| Factor | Handling |
|---|---|
| Compute (K) | Included in the primary regression (confounder and mediator; see model, section 2) |
| Human researchers (H) | Sensitivity analysis 1, if data exists |
| Differences between developers | Developer fixed effects |
| Investment, competition | Act through K and H; not modelled separately |
| Reverse causation (C → S) | Not excluded; sensitivity analysis 7 reduces it only within a window |
| Selective disclosure by developers | Not correctable; independent-source analysis reported separately |

---

## 9. Counter-evidence and objections

- **Expected to be inconclusive.** The design may spend five years and end "inconclusive". The alternative was a test with power on paper but invalid inferences, or no prospective test at all.
- **Developers control the data.** S, and often K, will come mainly from developers about themselves. The validity check covers definition and consistency, not truth.
- **One capability benchmark.** METR's horizon measures software tasks. Partly addressed by the secondary series.
- **The model's functional form is assumed** (model, section 6).
- **The author's developer is likely in the sample.** Anthropic publishes figures relevant to S. Sensitivity analysis 3 leaves it out, among others.

---

## 10. Before locking

- [ ] Critic review of this document and the model, run by the observer (`05-critique/CRITIC_BRIEF.md`)
- [ ] Simulate the power of the Q1 test (section 6.2)
- [ ] Name the secondary capability series (section 3.1)
- [ ] Data-schema file in `03-data/` for S, K and H series, with the validity-check form
- [ ] Analysis script in `04-analysis/`, tested on simulated data only
- [ ] Observer approves the lock

---

## 11. Changes from v0.2

| v0.2 | v0.3 | Reason |
|---|---|---|
| H1: share and interval, undefined relation | Q1 (shrinking intervals) and H1 (association at given compute) separated | Model: level and change are different claims |
| Model without S | S enters through L = H/(1−S) | Critique finding 3 |
| H0 not the complement of H1 | Four exhaustive outcomes with a SESOI | Finding 14 |
| "Fully explained by external factors" | Removed; compute in the regression | Finding 14 |
| Code share as a candidate for S | Excluded; S must measure contribution | Finding 7; re-review new finding 8 |
| No estimand | Conditional association, not causal | Finding 12 |
| "Data after the lock date" | Six cutoff rules | Finding 13; re-review new finding 12 |
| Interval ratio as the test | Interval ratio descriptive; growth rate primary | Power simulation |
| Leave-one-developer-out as control of bias | One robustness check among several | Re-review new finding 15 |
| No timing | One confirmatory analysis at L + 60 months | Optional stopping |
| Minimum number of generations "TBD" | Gate: 2 developers × 3 windows; power reported | Power simulation |
