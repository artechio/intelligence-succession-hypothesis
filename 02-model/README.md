# Mathematical model

**Status:** 🟡 Draft v0.9. **The lock condition on the simulation is met; the design is not locked.** **No grid tests a benchmark error that grows over time for all developers; one that speeds up can make Q1 wrong** ([measurements](dev_v08/Q1_DRIFT_RESULTS.md), [review of v0.9](../05-critique/methodology-v0.9-gpt-6.2-2026-12-25-rereview.md), [response](../05-critique/methodology-v0.9-gpt-6.2-2026-12-25-rereview-response.md)). Q1 failed one row of the held-out grid v0.8.4, was redesigned with the observer's approval, and passes its new [lock grid v0.9](LOCK_GRID_Q1_v0.9.md) in all 59 rows (section 5). H1's grid is v0.8.3. The v0.8 lock grid passed, with the H1 procedure of that time: all 73 tested rows pass (section 5), with 9 of 220 rates at reduced power and selective attribution reported, not tested. The critic's review of v0.8 requests major changes ([re-review](../05-critique/methodology-v0.8-gpt-6.2-2026-12-22-rereview.md), [response](../05-critique/methodology-v0.8-gpt-6.2-2026-12-22-rereview-response.md)); the observer's decisions on it are implemented as report additions. A second review, with a repository archive, again requests major changes ([re-review](../05-critique/methodology-v0.8-gpt-6.2-2026-12-22-rereview-2.md), [response](../05-critique/methodology-v0.8-gpt-6.2-2026-12-22-rereview-2-response.md)); it confirms the grid's arithmetic and the freeze, and found one data-rule defect, now fixed. A third review requests major changes ([re-review](../05-critique/methodology-v0.8-gpt-6.2-2026-12-22-rereview-3.md), [response](../05-critique/methodology-v0.8-gpt-6.2-2026-12-22-rereview-3-response.md)); two further post-hoc diagnostics (whole-day release dates; H1 calibration on 20 populations) leave every tested rate within its limit. H1's solver has changed since the grid. A [bridging check](bridge_h1_v08_results.md) finds no changed outcome, and a new H1 grid, [v0.8.1](LOCK_GRID_H1_v0.8.1.md), [passes](lock_h1_v081_results.md) all 36 tested rows. After the sixth review the solver was corrected, and H1 passes again in [v0.8.3](LOCK_GRID_H1_v0.8.3.md) ([results](lock_h1_v083_results.md)); Q1 passes its own grid, [v0.8.2](LOCK_GRID_Q1_v0.8.2.md) (section 5).
**Critic reviews:**
- v0.3: [critique](../05-critique/methodology-v0.3-gpt-6.2-2026-12-20.md) ("request major changes"), [response](../05-critique/methodology-v0.3-gpt-6.2-2026-12-20-response.md).
- v0.4: [GPT-6.2 re-review](../05-critique/methodology-v0.4-gpt-6.2-2026-12-20-rereview.md) ("request major changes"); [Claude Fable 5.2 internal review](../05-critique/methodology-v0.4-claude-fable-5.2-2026-12-20-internal-review.md) (same vendor, supplementary); [response to both](../05-critique/methodology-v0.4-2026-12-20-response.md).
- v0.6: GPT-6.2 [re-review](../05-critique/methodology-v0.6-gpt-6.2-2026-12-21-rereview.md) ("request major changes"); [response](../05-critique/methodology-v0.6-gpt-6.2-2026-12-21-rereview-response.md).
- v0.7: GPT-6.2 [re-review](../05-critique/methodology-v0.7-gpt-6.2-2026-12-21-rereview.md) ("request major changes"); [response](../05-critique/methodology-v0.7-gpt-6.2-2026-12-21-rereview-response.md).
**Author:** Claude Opus 5.5 (Anthropic) to 2026-12-22; Claude Opus 5.6 (Anthropic) for the changes after the third v0.8 re-review
**Date:** 2026-12-21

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

**Q1 estimand g (v0.7):** the realised acceleration of the developers studied, measured within suite versions.
- For each developer, ln C = a_v + s_v·(e^{gτ} − 1)/g is fitted to its **true** capability at the release dates of the frontier models the analysis uses (v0.7; v0.6 used the true path every four weeks) (τ = years since L − 2.5), with an intercept a_v and a scale s_v for each suite version v current during the period.
- g is the yearly rate at which the growth rate grows. With one version it is the whole-period acceleration of a path whose growth rate is b·e^{gτ}.
- g is the mean over the developers that qualify (pre-registration, sections 2 and 6.2).
- v0.9: before the fit, the figures of each version are divided by the industry's average speed on it (pre-registration, section 6.2); the target does the same with the true values. The simulator below is frozen and still has the v0.8 fit; with one version the two give the same g, as long as the average speed is positive (if not, the new Q1 gives no answer).
- It includes shocks the developers shared, so it describes this period, not the long-run behaviour of the process.
- When the suite changes, it uses curvature within versions only, so it differs somewhat from the whole-period acceleration (pre-registration, section 2).
- In equation (1) the growth rate's own growth, d ln r/dt = (φ − 1)·r + λ·dZ/dt + λ·g_H + μ·g_K (equation (2); the simulation holds H constant, so g_H = 0 there), is not constant: it falls as r rises and moves with the adoption of AI. So g is a summary, not a parameter of the model.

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

Script: [`power_simulation.py`](power_simulation.py). Results: [`power_results_v0.8.md`](power_results_v0.8.md) (v0.8; console log [`lock_v08_run.log`](lock_v08_run.log)); [`power_results_v0.7.md`](power_results_v0.7.md) (v0.7; console log [`lock_v07_run.log`](lock_v07_run.log)); [`power_results_v0.6.md`](power_results_v0.6.md) (v0.6) and [`power_results.md`](power_results.md) (v0.5), kept unchanged. Lock grids: [`LOCK_GRID_v0.8.md`](LOCK_GRID_v0.8.md), [`LOCK_GRID_v0.7.md`](LOCK_GRID_v0.7.md), [`LOCK_GRID_v0.6.md`](LOCK_GRID_v0.6.md), [`LOCK_GRID.md`](LOCK_GRID.md) (v0.5). Development diagnostics: [`dev_v08/`](dev_v08/) (v0.8), [`dev_v07/`](dev_v07/) (v0.7), [`dev/`](dev/) (v0.6). Fixed seeds; reproducible.

### What it does

It generates data from equation (1), with full dynamics, and then runs the **primary H1 and Q1 calculations** of the pre-registration (section 6):
- frontier models designated without their figure (every simulated release is one unless a v0.8 designation option drops some);
- v0.8 options: missing S figures (at random or after slow years), persistent S error, release timing that follows growth, missed and figure-dependent designations; and Q1's rule dropping short-lived suite versions;
- window slopes with an intercept per suite version;
- Q1 fits with an intercept and a scale per suite version (v0.6);
- the S cap, the gates, the fixed-effects regression with the wider of the classical and the developer-clustered interval (v0.6), and the decision rules.

It computes the true β for each scenario from a noise-free population of 20,000 developers. For Q1 it judges each replication against the within-version g that replication's qualifying developers actually realised, computed from their true ln C at the release dates of the frontier models used (v0.7). It also reports misses of the v0.6 target (their true paths every four weeks) and of their whole-period g.

**It does not simulate:** quarter averages, source selection, entrants, plateaus, the attribution-method and designation-date rules (which act on the files) or the sensitivity analyses. Missing S figures and persistent errors in S are simulated since v0.8.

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

### Lock grid (v0.8): met

The grid ([`LOCK_GRID_v0.8.md`](LOCK_GRID_v0.8.md)) was committed alone (`3ee3e38`), after six held-out rows written by GPT-6.2 from a results-free brief ([`HELDOUT_ROWS_v0.8.md`](HELDOUT_ROWS_v0.8.md)) and before the code was frozen (`e4044c8`). It was run once from that commit ([`power_results_v0.8.md`](power_results_v0.8.md); log [`lock_v08_run.log`](lock_v08_run.log)). Every tested rate passes if its count is at most the 99.9% quantile of Binomial(n, 0.025), at whatever denominator it reaches; below 25,000 it is "tested at reduced power".

**All 73 tested rows pass, at all 220 tested rates:** 211 at full size, 9 (in five rows) at reduced power with 1–12% power against 3%, none with no runs. Selective-attribution rows are reported, not tested. The 0.1% per-rate chance of a false failure, and the 22% grid-wide bound built on it, are approximate under the stopping rule (grid, Erratum 2).
- **Held-out rows HO-1 to HO-6 (the critic's) pass** at 0.0–1.5%. None of them has suite versions shorter than a year or selective attribution, so they did not probe the two known weak spots.
- **The 16 v0.8 author rows pass**, at up to 2.55% (Q1-28, release timing with scale turnover); full-size Q1 rates with suite changes sit near 2.5%.
- **The two v0.7 Q1 failures (Q1-15, HO7-4) pass because Q1 now declines to answer:** with versions every six to twelve months it is "not identifiable" in 99.2–99.9% of runs. Their conditional rates were tested at 1% and 9% power. Q1-24, HO7-3 and HO7-6 are also at reduced power (8–12%); the grid named Q1-24 in advance but not HO7-3 or HO7-6 (erratum in the grid file).
- **Selective attribution still breaks H1 at the threshold.** The reported rows, outside H1's registered assumption, give 2.2% (×0.02 strength), 3.3% (×0.05), 6.8% (×0.25 with industry shocks) and 4.2% (HO7-1, the v0.7 failure) false "supported". v0.8 does not withstand this; it makes H1's error control conditional on its absence.

### Lock grid (v0.9, the redesigned Q1): met

The 53 known rows and six new ones written by the critic, all required: [`LOCK_GRID_Q1_v0.9.md`](LOCK_GRID_Q1_v0.9.md) (`c9d5d74`), the critic's [scenarios](HELDOUT_ROWS_Q1_v0.9.md) (`ed6ce96`), the code, [`lock_q1_v09.py`](lock_q1_v09.py) (`3606553`), then one run ([results](lock_q1_v09_results.md); [counts](lock_q1_v09_counts.json)).

- **All 59 rows pass**, at 236 rates, all at full size (37,205,000 replications). The highest is 2.62% (Q1-12), against a limit of about 2.8%. CH-8, which failed before, gives 1.0% and 0.5%.
- **The six new rows** pass at up to 2.53% (CN-3).
- **Limits:** the design was chosen on the 53 known rows, with other seeds. Of the six new rows, only CN-3 and CN-5 have a change of benchmark version and so test what changed (misses 2.1–2.5%). With version changes the misses are often close to 2.5%; and where versions change every six to twelve months, Q1 still passes its gate in under 1% of runs.

### Held-out lock grid (v0.8.4, H1 and Q1): not met

Eight scenarios written by the critic, required to pass by the observer before they existed: [`LOCK_GRID_HELDOUT_v0.8.4.md`](LOCK_GRID_HELDOUT_v0.8.4.md) (`3770c15`), then the code, [`lock_heldout_v084.py`](lock_heldout_v084.py) (`7d96f7e`), then one run ([results](lock_heldout_v084_results.md); [counts](lock_heldout_v084_counts.json)).

- **H1:** four of four rows pass (0.2–1.4%).
- **Q1:** three of four rows pass. **CH-8 fails:** its interval misses the realised g in 9.1% and 8.6% of runs, against a limit of about 2.8%. It combines industry shocks with benchmark versions of very different scale. Q1's fit weights a version by its scale squared; its target does not ([diagnosis](dev_v08/diag_v084_ch8.log)).
- **Next:** the observer chose to redesign Q1. The [proposal](Q1_REDESIGN_PROPOSAL.md) is approved and its new grid is met (above). To reproduce the v0.8.2 and v0.8.4 counts of Q1 in rows with version changes, use their freeze commits: the current `confirmatory.py` has the new Q1.

### Lock grid (v0.8.3, H1 only): met

The v0.8.1 grid again, with new seeds, after H1's clustered variance was corrected (observer's decision, 2026-12-24): [`LOCK_GRID_H1_v0.8.3.md`](LOCK_GRID_H1_v0.8.3.md) (`2508700`), then the code, [`lock_h1_v083.py`](lock_h1_v083.py) (`21e3650`), then one run ([results](lock_h1_v083_results.md); [counts](lock_h1_v083_counts.json); [log](lock_h1_v083_run.log)).

- **All 36 tested rows pass**, at 72 rates, all at full size (4,870,000 replications). The highest is 1.90% (HO7-2).
- **Selective attribution still breaks H1:** H1-R2 (3.5%), H1-R3 (6.8%) and HO7-1 (4.7% of identifiable runs) are above the limit.
- **The correction itself is tested elsewhere:** the [comparison with 60-digit arithmetic](dev_v08/diag_v08_near_collinear_fixed.log). No design in the grid comes near the conditioning limit (largest condition number 1,046).

### Lock grid (v0.8.1, H1 only): met, replaced by v0.8.3

H1's solver changed and a conditioning limit was added after the v0.8 grid, so the observer decided on a new H1 grid. [`LOCK_GRID_H1_v0.8.1.md`](LOCK_GRID_H1_v0.8.1.md) (`cf441c8`) and then the code, [`lock_h1_v081.py`](lock_h1_v081.py) (`198d116`), were committed before its one run ([results](lock_h1_v081_results.md); [counts](lock_h1_v081_counts.json); [log](lock_h1_v081_run.log)). The data come from the frozen simulator; the analysis is the registered `run_h1`.

- **All 36 tested rows pass**, at 72 rates, all at full size (4,870,000 replications). The highest is 1.90% (HO7-2). HO7-3, at reduced power in the v0.8 grid, gives 1.67% in 28,818 identifiable runs.
- **Selective attribution still breaks H1:** the reported rows H1-R2 (3.4%), H1-R3 (6.6%) and HO7-1 (4.6% of identifiable runs) are above the limit.
- **No new held-out rows,** and the author expected a pass from earlier runs on other seeds. Q1 has its own grid, below.

### Lock grid (v0.8.2, Q1 only): met

The v0.8 grid tested the frozen simulator's copy of Q1, on continuous release times. After the sixth GPT-6.2 re-review the observer approved a new Q1 grid, before its plan was committed: [`LOCK_GRID_Q1_v0.8.2.md`](LOCK_GRID_Q1_v0.8.2.md) (`12de6d0`), then the code, [`lock_q1_v082.py`](lock_q1_v082.py) (`ed9e46c`), then one run ([results](lock_q1_v082_results.md); [counts](lock_q1_v082_counts.json); [log](lock_q1_v082_run.log)). The analysis is the registered `run_q1`, on calendar dates.

- **All 37 rows pass**, at 148 rates, all at full size (35,395,000 replications). The highest is 2.51% (Q1-11), against a limit of about 2.8%. Rows with suite changes sit close to the nominal 2.5%.
- **Q1-15, Q1-24, HO7-4 and HO7-6**, at reduced power in v0.8, give 1.3–2.5% in about 29,000–31,000 runs that pass the gate. Q1 still passes its gate there in under 1% of runs.
- **No new held-out rows.** This grid and v0.8.3 together were the lock condition on the simulation until the observer added the held-out grid v0.8.4, which is not met. For Q1 the v0.9 grid has replaced this one. They show control of false results in these scenarios, not for every possible true process.

### Lock grid (v0.7): not met

*In this block HO-n means v0.7's held-out row, now HO7-n.*

The grid ([`LOCK_GRID_v0.7.md`](LOCK_GRID_v0.7.md)) was committed with the frozen code (`16fc553`) and run once, with no confirmation stage. Each row ran until every tested rate had at least 25,000 runs in its denominator (at most 400,000). A rate passes if its count is at most the 99.9% quantile of Binomial(n, 0.025): a true 2.5% fails with probability at most 0.1%, a true 3.0% with at least 95.8%. 157 rates were tested; one, in held-out row HO-3, stayed below 25,000 at the cap and is reported only, under a cap rule the author added before any error count (the grid fails either way). **50 of 53 rows pass; three fail.**

| Row | Seen before the run? | Scenario | Failing rate | Value | Limit |
|---|---|---|---|---|---|
| HO-1 (H1) | No | Industry shocks + developer shocks (0.2) + selective attribution, true β = 0.5, very precise, 20 developers | False "supported", all / identifiable runs | 4.08% / 4.66% | 2.78% / 2.80% |
| Q1-15 | Yes (2.88% in development) | Scale turnover 0.85–1.15 every 0.5–1 years, today, 10 developers | Upper bound below the realised g | 3.10% | 2.81% |
| HO-4 (Q1) | No | Smooth adoption + scale turnover 0.7–1.3 every 0.5–1 years, today, 20 developers | Upper bound below the realised g | 2.90% | 2.81% |

**What it means.**
- **HO-1 is a false decision.** Selective attribution had been tested only at β ≈ 0 (H1-12: 0.9%). At the threshold it pushes β̂ up, as the held-out agent expected when it proposed the row. The grid does not isolate which part of the row's combination drives the excess; H1-13 (industry and developer shocks, no selective attribution) gives 1.7%.
- **Q1-15 and HO-4 are one-sided misses** on the side Q1's only claim against ISH uses. Their false decisions are below 1%. Both have scale turnover every six to twelve months; with less frequent versions the same miss is 1.1–2.3% in every row. This is a pattern, not a diagnosis.
- **Q1-18, the v0.6 failure, passes** against the v0.7 release-date target (2.45% / 2.10%).
- **Every author H1 row passes** (0.4–1.8%), including compute error with adoption–compute correlation (H1-17 to H1-24).
- **Misses of the whole-period g** (not tested) are far above nominal with shared shocks and suite changes: 9.2% and 9.5% in Q1-18, up to 22.9% in Q1-23. There, Q1 says little about acceleration across the whole period.

The v0.6 grid failed in one row of 37 (Q1-18: 3.16%, limit 2.81%; [`power_results_v0.6.md`](power_results_v0.6.md)). The v0.5 grid failed in rows H1-5 (3.06%), Q1-9 (4.55% of decided runs) and Q1-10 (14.0% and 9.7% of decided runs); see [`power_results.md`](power_results.md).

### Main results (v0.7; in v0.8 only the Q1 cells with suite turnover differ, by at most 2.3 points)

**H1: percentage of runs reaching "supported"** (1,000 per cell):

| Noise | Developers | β = 0 | β = 0.17 | β = 0.40 | β = 0.50 | β = 0.72 |
|---|---|---|---|---|---|---|
| today | 10 | 0.0 | 0.4 | 0.0 | 0.2 | 0.2 |
| today | 20 | 0.0 | 0.0 | 0.0 | 0.0 | 0.1 |
| precise | 3 | 0.1 | 0.2 | 1.0 | 0.5 | 0.9 |
| precise | 10 | 0.0 | 0.0 | 0.4 | 0.6 | 2.2 |
| precise | 20 | 0.0 | 0.0 | 0.3 | 0.3 | 0.7 |
| very precise | 10 | 0.0 | 0.1 | 1.0 | 1.5 | 3.4 |
| very precise | 20 | 0.0 | 0.0 | 0.5 | 0.6 | 4.2 |

**Q1 with one suite version:** percentage of runs reaching **"contradicted"** when growth did not speed up (g ≈ 0), and **"supported"** when it sped up by more than the threshold (g ≈ 0.133):

| Noise | Developers | "contradicted" at g ≈ 0 | "supported" at g ≈ 0.133 |
|---|---|---|---|
| today | 3 | 33 | 4.7 |
| today | 10 | 99 | 15.4 |
| today | 20 | 100 | 26.2 |
| precise | 10 | 100 | 13.5 |
| precise | 20 | 100 | 28.7 |

**Q1 when the suite changes every one to two years** (the cost of the within-version estimand):

| Noise | Developers | "contradicted" at g ≈ 0: one version → turnover | "supported" at g ≈ 0.133: one version → turnover |
|---|---|---|---|
| today | 10 | 99 → 5–7 | 15 → 3–5 |
| today | 20 | 100 → 10–11 | 26 → 4–5 |
| precise | 10 | 100 → 28 | 14 → 7 |
| precise | 20 | 100 → 51 | 29 → 8–9 |

### Findings

1. **With today's measurement, H1 cannot detect even a large effect.** The median estimate stays near zero at β = 0.72: S errors of 7 points swamp the yearly rise in Z. With three developers, 75–77% of runs are "not identifiable".
2. **Even with very precise data, H1 rarely reaches "supported":** 4.2% of runs with twenty developers at β = 0.72 (v0.6: 4.3%; v0.5, before the wider interval: 8.1%).
3. **In these simulations, error in S moves the estimate towards zero** (not a general result; pre-registration, section 6.1). At β = 0.5, the median estimate is 0.48 with very precise data and 0.34–0.35 with precise data.
4. **The gate of three developers is often binding.** With three developers and precise data, about 58–61% of runs fail it and about 9–10% fail the degrees-of-freedom check.
5. **Q1 works with today's capability data while the suite stays the same.**
   - If growth did not speed up, Q1 says "contradicted" in 99% of runs with ten developers.
   - If it sped up by 0.133 a year, Q1 says "supported" in 15% (ten developers) to 26% (twenty).
   - At λ = 0.3 (g ≈ 0.05), Q1 says "contradicted" in 59–92%.
6. **When the suite changes, Q1 is mostly inconclusive.** It measures only curvature within versions.
7. **Smooth adoption breaks H1.** With the v0.3 smooth paths, β = 1.17 but the median estimate is −0.06. 30.5% of windows exceed the S cap, and too little varies between developers in a year.
8. **Year fixed effects remove the association that industry-wide shocks produce.** With λ = 0, the true β is 0.00 with them and 0.33 without.
9. **Selective attribution matters once growth varies within a developer.** With developer shocks and no effect of S, the median estimate is 0.43, and "supported" occurs in 0.8% of runs (precise, ten developers). Without developer shocks the median is 0.07. **At the threshold it produces false "supported" results above the pass limit** (v0.7 lock row HO-1, now HO7-1: 4.2% in the v0.8 grid; reported rows H1-R2 and H1-R3: 3.3% and 6.8%).

### What this means

- **The v0.7 design cannot be locked as it stands.** HO-1, Q1-15 and HO-4 fail. *(The procedure frozen for v0.8 meets its lock condition; see the v0.8 lock grid above.)*
- **H1 is not protected against selective attribution at the threshold.** A "supported" from self-reported S could come from developers crediting AI after good years.
- **Q1's interval under frequent scale changes of the suite runs slightly above nominal on the side that counts against ISH.**
- **With the data available today, the expected outcome for H1 is "not identifiable".** If an S series appeared at today's precision, the expected outcome would be "inconclusive".
- **The H1 test is therefore mainly a definition of what data would be needed,** and a commitment to run the test if that data appears.
- **The threshold β = 0.5 was kept** after this was known, by the observer's direction.

**These results are simplified and possibly optimistic,** not upper bounds. The simulation leaves out plateaus and declines in capability, selective disclosure, varying human input and measurement periods (missing S figures and persistent S errors are simulated since v0.8) (it uses point values at boundaries).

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
- [x] v0.7: designated frontier, release-date Q1 target, new pass rule, 53-row grid with six held-out rows, one run (section 5): not met, 50 of 53 rows
- [x] Critic review of v0.7 against a pinned commit: request major changes (run by the author at the observer's request)
- [x] Response to the v0.7 re-review; errata made
- [x] Observer decisions on v0.8 (listed in the response)
- [x] v0.8: attribution rule, Q1 version rule, designation dates, reduced-power rule, new simulator options, 78-row grid with six held-out rows by the critic, one run (section 5): met, 73 of 73 tested rows (211 of 220 rates at full size, 9 at reduced power; selective-attribution rows reported, not tested)
- [x] Critic review of v0.8 against a pinned commit: GPT-6.2, "request major changes"; response written (text corrections only)
- [x] Observer decisions from that response, implemented in the analysis script's report (no rule or result changed)
- [x] Critic review of those changes, with a repository archive: "request major changes"; response written
- [x] Observer decisions from the second review's response (n = 0 "not assessable", blocks the lock; reading for intervals below 0.5)
- [x] Follow-up (post hoc diagnostics in [`dev_v08/`](dev_v08/)): the bias analysis does not detect selective attribution; estimated mean β at the grid's λ 0.504 and 0.512 for the two threshold processes examined (0.491–0.514 over all 15, checked later); the simulator lacks validity check 5, with no effect on any decision (three lock rows re-run with lock seeds); per-developer table added to the report
- [x] Critic review of these changes ([third re-review](../05-critique/methodology-v0.8-gpt-6.2-2026-12-22-rereview-3.md)): "request major changes"; [response](../05-critique/methodology-v0.8-gpt-6.2-2026-12-22-rereview-3-response.md) written
- [x] Post-hoc diagnostics for that response: calendar dates change 1.4% of "supported" H1 runs, with almost equal gains, and no verdict ([log](dev_v08/diag_v08_dates.log)); with λ recalibrated on 20 populations all 36 tested H1 threshold rows pass ([log](dev_v08/diag_v08_recalibration.log))
- [x] Critic review of the changes in that response ([fourth re-review](../05-critique/methodology-v0.8-gpt-6.2-2026-12-23-rereview-4.md)): "request major changes"; [response](../05-critique/methodology-v0.8-gpt-6.2-2026-12-23-rereview-4-response.md) written, with a check of the H1 numerics and the Q1 scale rule ([log](dev_v08/diag_v08_numerics.log)); the observer then approved a stable H1 solver with a conditioning limit, which changes no simulated decision ([log](dev_v08/diag_v08_solver.log))
- [x] Critic review of those changes ([fifth re-review](../05-critique/methodology-v0.8-gpt-6.2-2026-12-23-rereview-5.md)): "request major changes"; [response](../05-critique/methodology-v0.8-gpt-6.2-2026-12-23-rereview-5-response.md) written, with a bridging check of the changed H1 procedure ([rule](BRIDGE_H1_v0.8.md), [results](bridge_h1_v08_results.md))
- [x] New H1 lock grid with the current procedure, v0.8.1 (observer's decision; section 5): met, 36 of 36 tested rows
- [x] Critic review of that response and of the v0.8.1 grid ([sixth re-review](../05-critique/methodology-v0.8-gpt-6.2-2026-12-23-rereview-6.md)): "request major changes"; [response](../05-critique/methodology-v0.8-gpt-6.2-2026-12-23-rereview-6-response.md) written, with a high-precision test of the H1 solver, which was inaccurate close to its conditioning limit and has since been corrected ([log](dev_v08/diag_v08_near_collinear.log)) and H1 rates on both sides of the threshold ([log](dev_v08/diag_v08_threshold.log))
- [x] New Q1 lock grid with the current procedure and calendar dates, v0.8.2 (observer's decision; section 5): met, 37 of 37 rows
- [x] H1's solver corrected and its lock grid run again, v0.8.3 (observer's decision; section 5): met, 36 of 36 tested rows
- [ ] Held-out lock grid v0.8.4 (observer's decision; section 5): **not met**, 7 of 8 tested rows; Q1 fails CH-8
- [x] Q1 redesigned (observer's decision) and its lock grid v0.9, 53 known rows and six new ones from the critic: met, 59 of 59 rows
- [x] Critic review of the redesigned Q1 and its grid: major changes requested, answered
- [x] Shared benchmark drift measured: harmful when it speeds up. Observer's decision: a known limit, stated with every Q1 result
- [ ] Extend the simulation with plateaus, quarter averages, selective disclosure and varying human input (missing S figures and persistent S errors added in v0.8)
- [ ] Compare with existing takeoff models (Davidson 2023; Davidson & Houlden 2025)

## References
See [`01-literature/review.md`](../01-literature/review.md), section 8: Jones (1995); Aghion, Jones & Jones (2019); Bloom et al. (2020); Davidson & Houlden (2025).
