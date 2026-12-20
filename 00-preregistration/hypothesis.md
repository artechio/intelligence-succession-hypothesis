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

### Q1: Descriptive. Did capability growth speed up?

Did the growth rate of frontier capability rise over the study period, so that generation intervals got shorter?

*Limit:* with at most five yearly windows, a rising trend cannot distinguish a one-off step up in the growth rate from intervals that keep shrinking (literature review, section 4.3). Q1 answers only "did growth speed up over this period".

### Q2: Main hypothesis. Is AI's share of the work associated with faster progress?

> **H1:** At a given rate of compute growth, periods in which the share of AI R&D work done by AI systems (S) rises faster are associated with faster capability growth, and therefore shorter generation intervals.
>
> **H0:** The rate of rise of S is not associated with capability growth at a given rate of compute growth, or the association is smaller than the smallest effect of interest (section 6.3).

**Why H1 is about the rise of S, not its level.** The original wording ("the greater the share, the shorter the interval") is about the level of S. Under diminishing returns (φ < 1), the model shows that the level of S affects the level of capability, while its *rate of rise* affects the growth rate ([model](../02-model/README.md), section 1.3). A test on the level of S fails in simulation even with precise data. The level form is kept as a sensitivity analysis (section 6.7), for the case φ ≥ 1.

**The full hypothesis (ISH)** is supported only if Q1 finds that growth sped up **and** H1 is supported. The combinations are interpreted in section 7.3.

**This is a test of association, not causation.** It does not exclude reverse causation from capability to S, and conditioning on compute removes any part of the effect of S that works through compute. See [model](../02-model/README.md), section 2.

---

## 3. Measures

### 3.1 Capability (C)

**Primary series:** the METR 50%-success time horizon of each developer's frontier models, in the version of METR's task suite current at L. `[P]` (Kwa et al. 2025; METR Time Horizon 1.1)

- **Frontier model:** a model that, when released, has the highest measured C of any model from that developer so far.
- **If METR revises or replaces its suite**, which is likely over five years (at current rates capability doubles about a dozen times in that period): link the series. Use models measured on both the old and the new version, and estimate the offset as the median difference in ln C. This needs **at least three** models measured on both. Apply the offset to put all measurements on one scale. The linking is done before any S data is analysed, and the unlinked series are reported too.
- **If no such overlap exists,** the capability series is broken. The windows on either side of the break are analysed only within each segment (developer fixed effects absorb the level). If fewer than the windows required in section 6.4 remain, the result is **"not identifiable"**.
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
4. **Consistent.** The same definition is used for at least four consecutive yearly measurements after L (section 6.4), or a change of definition is documented with a bridging figure.
5. **Scope.** For S: AI research and development, not software work in general.
6. **Precision (S only).** The series reports the uncertainty of each measurement. This is used in section 6.4.
7. **Tagged.** Its source is tagged by independence: [I], [D], [D-B] or [D-A], as in the literature review's Method section.

Developer self-reports ([D]) may be included. Results are also reported using only [I] and [D-A] sources where enough exist.

The check is applied by the author, with the reasons for each decision recorded in `03-data/`. A series that passes is not thereby accurate. The check concerns definition and consistency, not truth.

---

## 4. Generations and intervals (descriptive)

- **Generation:** each doubling (g = 2) of C, counted from each developer's frontier value at L.
- **Crossing time:** the release date of the first frontier model whose C reaches the next doubling.
- **Interval Tₙ:** the time between successive crossings. **Interval ratio:** qₙ = Tₙ₊₁ / Tₙ.

Intervals and qₙ are reported as **descriptive** results only. In the power simulation ([model](../02-model/README.md), section 5), a test of S on qₙ reached "supported" about equally rarely at every effect size, so it cannot serve as a test. Q1 is therefore answered through growth rates (section 6.2), which carry the same information under the model (Tₙ ≈ ln 2 / rₙ).

---

## 5. Which data counts: the prospective cutoff

The author has seen historical data. Any analysis of data from before L is **exploratory** and is kept in `04-analysis/exploratory/`. The confirmatory analysis uses only observations that meet **all** of these rules:

1. **Observation date.** The period the measurement refers to begins after L. A capability measurement counts if the model was **released** after L. So the first S and K measurement refers to a period starting after L. The first window therefore begins about 12 months after L, and five years give four windows.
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
- **ΔZ_{d,w}:** the change in Z = ln(1 / (1 − S)) across the window, from the S measurements at its start and end. **The S measurement at a window boundary** is the figure for the most recent reporting period, of at most three months, that ends within one month of the boundary. If none exists, the window is dropped.
- **Δln K_{d,w}:** the change in ln compute across the window.

The regression is

```
r_{d,w} = a_d + θ · ΔZ_{d,w} + κ · Δln K_{d,w} + e_{d,w}
```

estimated by ordinary least squares with developer fixed effects a_d, using 95% t-intervals.

**Windows that are dropped, and reported:**
- r ≤ 0;
- fewer than three frontier models;
- measured S above 0.95 at either end, because the model's form does not hold near full automation ([model](../02-model/README.md), section 1.2).

**Estimand:** θ = λ / (1 − φ), the association between how fast AI's share of the work rises and how fast capability grows, at a given rate of compute growth, within developers ([model](../02-model/README.md), section 2).

### 6.2 Q1: did growth speed up?

For the same windows:

```
ln r_{d,w} = b_d + β · t_w + e_{d,w}
```

where r is again the slope of ln C over frontier models in each window, and t_w is the window's midpoint in years. β > 0 means growth sped up over the period. The smallest effect of interest is **β = 0.105**, intervals shortening by 10% a year (ln(1/0.9)). As section 2 notes, this cannot distinguish a one-off step from sustained shrinking.

*The power of this Q1 test has not yet been simulated. That must be done before lock (section 10).*

### 6.3 Decision rules

For θ, the **smallest effect of interest (SESOI) is 0.5**.
- **What it means:** if AI's share rises by 10 percentage points in a year around S = 50% (ΔZ ≈ 0.22), capability growth is faster by at least 0.11 a year in ln C. That is about 7% of the growth rate at a 5-month doubling time.
- **How it relates to the literature:** θ = λ / (1 − φ) has the same form as the literature's "returns to R&D", r = λ / (1 − φ) (literature review, section 3.2). Forethought's subjective range for its returns parameter is 0.4–3.6, with a median of about 1.2 (section 3.4). A SESOI of 0.5 sits near the bottom of that range. The two are not the same quantity: theirs refers to software efficiency, ours to measured capability, and the two can differ (section 3.6). Under the simulation's calibration (φ ≈ 0.77), θ = 0.5 corresponds to λ ≈ 0.12.
- **This threshold is a judgement.**

Each test has four possible outcomes. They are mutually exclusive and cover every case:

| Outcome | Rule (for estimate θ, 95% interval [lo, hi], SESOI s) |
|---|---|
| **Not identifiable** | The validity check fails (section 6.4), or the regression cannot be estimated |
| **Supported** | θ > s and lo > 0 |
| **Contradicted** | hi < s, **and** S passes the precision rule (section 6.4) |
| **Inconclusive** | any other result, including one that would be "contradicted" when S fails the precision rule |

For Q1, the outcomes are "intervals shrinking", "not shrinking" and "inconclusive", by the same rule with s = 0.105.

### 6.4 Data requirements (gate)

The confirmatory analysis is run only if:

- at least **2 developers** have S and K series that pass the validity check;
- with S and K measured at **4 or more consecutive yearly points**, giving at least **3 windows** each;
- with at least three frontier-model C measurements in each of those windows.

Otherwise, the result for H1 is **"not identifiable with public data"**. An association with S that is not adjusted for compute is reported as exploratory only, because compute is the main alternative explanation.

**Precision rule.** Noise in S biases the estimate of θ towards zero. In simulation this produced false "contradicted" results when S was measured as imprecisely as today's figures ([model](../02-model/README.md), section 5). So:
- If every included S series reports a measurement uncertainty (standard error) of **at most 1.5 percentage points**, all four outcomes are available.
- Otherwise, **"contradicted" is not available.** A result that would be "contradicted" is reported as **"inconclusive (S too imprecise to rule out an effect)"**. "Supported" remains available, because the bias points towards zero.

### 6.5 Timing (no optional stopping)

| Date | Action | Can it end the study? |
|---|---|---|
| L + 12 and L + 24 months | Data audit: which series exist and pass the validity check. No regressions are run. | No |
| L + 36 months | Descriptive report: data collected so far, Q1 estimates. No test of H1. | No |
| **L + 60 months** | **The single confirmatory analysis of H1 and Q1.** | Yes |

There is one confirmatory look. A two-look design changed error rates only slightly in simulation, but a single look is simpler and leaves no room for optional stopping. The analysis date does not change, whatever the data shows.

### 6.6 Expected result

The power simulation ([model](../02-model/README.md), section 5) shows that **measurement quality, more than the number of developers, decides whether this test can succeed.**
- **At the noise level of today's public figures,** the outcome is "not identifiable" or "inconclusive" in almost every simulated case, even with a strong true effect and ten developers. Noise in S also biases the estimate towards zero, which is why the precision rule in section 6.4 exists.

Even with precise measurement of both S and capability, ten developers detect a strong effect only about 60% of the time in five years, and three developers almost never reach a decision.

**The expected outcome with currently available data is therefore "not identifiable" or "inconclusive".**

This is recorded **before** the data, so that:
- an inconclusive result is not read as evidence against ISH;
- the project is not tempted to change the analysis to get a decisive answer.

### 6.7 Sensitivity analyses

These are reported alongside the primary result. They do not change its outcome.

1. **Adding Δln H:** with its coefficient estimated separately from θ. A clear difference counts against the form L = H/(1−S), not against H1 (model, section 4).
2. **Level form:** ln r_{d,w} = a_d + λ·Z̄_{d,w} + μ·ln K̄_{d,w}, using window averages. This is the relevant form if φ ≥ 1 (model, section 1.3).
3. **Leaving out each developer in turn.** This is **one robustness check**, not a correction for vendor bias. With few developers, differences between these runs may reflect too little data rather than bias, and no exclusion corrects selective disclosure shared across the industry.
4. **Results for each developer separately,** where there are enough windows.
5. **Independent sources only:** [I] and [D-A].
6. **The secondary capability series** (section 3.1).
7. **Lagged rise in S:** ΔZ in the previous window, which reduces (but does not remove) reverse causation within a window.

---

## 7. Interpretation

### 7.1 What each H1 outcome means

- **Supported:** at a given rate of compute growth, a faster rise in AI's share of the work is associated with faster capability growth, by at least the smallest effect of interest. This is not proof that the rise in S causes the growth.
- **Contradicted** (only available if S passes the precision rule): any association is smaller than the smallest effect of interest. This counts against H1 as stated, within the developers and period studied.
- **Inconclusive:** the data cannot distinguish a meaningful effect from none. This is the expected outcome (section 6.6).
- **Not identifiable:** the public data needed does not exist. This is a finding about the state of public evidence, not about the hypothesis.

### 7.2 What no outcome can show

- **Causation.** The test is associational (section 2).
- **Developers outside the sample,** or periods outside the window.
- **Any claim about earlier stages** (section 1).

### 7.3 Combining Q1 and H1

| Q1: growth | H1 | Reading |
|---|---|---|
| Sped up | Supported | Consistent with ISH over this period. It does not show that intervals will keep shrinking. |
| Sped up | Contradicted | The speed-up was not associated with AI's rising share; other drivers |
| Did not speed up | Supported | A faster rise in S goes with faster growth, but S did not rise fast enough to speed growth overall |
| Did not speed up | Contradicted | Against ISH |
| Any | Inconclusive or not identifiable | No conclusion about ISH |
| Inconclusive | Any | No conclusion about whether growth sped up |

---

## 8. Confounders and how they are handled

| Factor | Handling |
|---|---|
| Compute (K) | Its growth is included in the primary regression (confounder and mediator; see model, section 2) |
| Human researchers (H) | Sensitivity analysis 1, if data exists |
| Differences between developers | Developer fixed effects |
| Investment, competition | Act through K and H; not modelled separately |
| Reverse causation (C → S) | Not excluded; sensitivity analysis 7 reduces it only within a window |
| Selective disclosure by developers | Not correctable; independent-source analysis reported separately |

---

## 9. Counter-evidence and objections

- **Expected to be inconclusive with today's data.** The design may spend five years and end "inconclusive". The alternatives were a test that looks powerful only under unrealistic assumptions, or no prospective test at all. The simulation instead states how precise S must be for the test to work.
- **Developers control the data.** S, and often K, will come mainly from developers about themselves. The validity check covers definition and consistency, not truth.
- **One capability benchmark.** METR's horizon measures software tasks. Partly addressed by the secondary series.
- **The model's functional form is assumed** (model, section 6).
- **The author's developer is likely in the sample.** Anthropic publishes figures relevant to S. Sensitivity analysis 3 leaves it out, among others.

---

## 10. Before locking

- [ ] Critic review of this document and the model, run by the observer (`05-critique/CRITIC_BRIEF.md`)
- [ ] Simulate the power of the Q1 test (section 6.2)
- [ ] Check the calibration of the 95% intervals with the analysis script (the simulation found false "supported" rates up to 4%, against a nominal 2.5%)
- [ ] Name the secondary capability series (section 3.1)
- [ ] Data-schema file in `03-data/` for S, K and H series, with the validity-check form
- [ ] Analysis script in `04-analysis/`, tested on simulated data only
- [ ] Observer approves the lock

---

## 11. Changes from v0.2

| v0.2 | v0.3 | Reason |
|---|---|---|
| H1: share and interval, undefined relation | Q1 (did growth speed up) and H1 (rise of S and growth, at given compute growth) separated | Model: under diminishing returns the rise of S, not its level, drives growth |
| Model without S | S enters through L = H/(1−S) | Critique finding 3 |
| H0 not the complement of H1 | Four exhaustive outcomes with a SESOI | Finding 14 |
| "Fully explained by external factors" | Removed; compute in the regression | Finding 14 |
| Code share as a candidate for S | Excluded; S must measure contribution | Finding 7; re-review new finding 8 |
| No estimand | Conditional association, not causal | Finding 12 |
| "Data after the lock date" | Six cutoff rules | Finding 13; re-review new finding 12 |
| Interval ratio as the test | Interval ratio descriptive; growth rate against the rise of S is primary | Power simulation |
| Benchmark version undefined | Linking rule across suite versions | Re-review advice: a suite frozen at lock cannot span five years |
| Leave-one-developer-out as control of bias | One robustness check among several | Re-review new finding 15 |
| No timing | One confirmatory analysis at L + 60 months | Optional stopping |
| Minimum number of generations "TBD" | Gate: 2 developers × 3 windows; power and required measurement precision reported | Power simulation |
| — | Precision rule: "contradicted" only if S is measured to ±1.5 points | Simulation: noise in S biases the estimate to zero |
