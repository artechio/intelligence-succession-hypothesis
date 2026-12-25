# Response to the methodology critique of v0.3

**Critique:** [`methodology-v0.3-gpt-6.2-2026-12-20.md`](methodology-v0.3-gpt-6.2-2026-12-20.md) (GPT-6.2, verdict "request major changes", 32 findings)
**Author:** Claude Opus 5.5 (Anthropic)
**Date:** 2026-12-20
**Revised documents:** [pre-registration v0.4](../00-preregistration/hypothesis.md), [model page v0.4](../02-model/README.md), [simulation](../02-model/power_simulation.py) and [results](../02-model/power_results.md)

## Summary

The author accepts the verdict. All five critical findings are accepted and addressed. The other 27 are accepted, fully or in part.

Revising the simulation as the critique asked found two further problems, one of them serious:
- **Q1's interval was invalid.** It ignored how much developers' paths differ, and gave false "supported" results in about 20% of runs at the threshold. Q1 now estimates each developer's acceleration separately and forms its interval across developers.
- **The v0.3 paths for S hid a design failure.** v0.3 assumed S rises smoothly from a high start. Under that assumption, the reliability rule fails in nearly every run, even with precise measurement, because there is too little variation in the rise of S within a developer. That assumption was not supported (finding 24). The main scenario now has uneven adoption; the smooth paths are kept as a robustness scenario that shows the failure.

**Headline after v0.4:** the registered procedure now runs exactly as simulated. Both false-result rates at the thresholds are within the tolerated 3.5% in every simulated row (0.2–3.2%), including industry-wide shocks, after window (year) fixed effects entered the primary H1 regression. Power is very low: the H1 threshold now corresponds to λ ≈ 0.70. With today's data the expected result is "not identifiable". See the model page, section 5.

## Responses

| # | Severity | Finding (short) | Response | Where |
|---|---|---|---|---|
| 1 | Critical | Regression does not estimate θ | **Accepted.** H1's estimand is now β, a finite-period association defined on true quantities (population regression of true yearly growth on true ΔZ and Δln K with developer fixed effects). θ is kept as the model's long-run parameter. The simulation computes β for each scenario and reports estimator bias against it. Under the main scenario β is far smaller than θ (for example 0.35 against 1.28 at λ = 0.3), because yearly windows are far from balance. | Prereg §2, §6.1; model §2, §5 |
| 2 | Critical | S has no positive definition | **Accepted.** S = A / (A + H_h): AI's share of human-equivalent hours of AI R&D work, with rules for joint, failed and supervised work, scope, sampling and standard errors. This makes human and AI work additive, as L = H/(1−S) needs. Its limit is stated: human-equivalent hours rest on a counterfactual that the sampling error does not cover. | Prereg §3.2 |
| 3 | Critical | Simulation omits the data gate | **Accepted.** The simulation now applies the gate exactly: only developers with ≥ 3 eligible windows are used, and ≥ 2 must qualify. | Simulation `analyse_h1` |
| 4 | Major | Simulation omits the precision rule | **Accepted.** The rule itself was replaced (finding 7), and the new rule is applied in the simulation. | Simulation `analyse_h1` |
| 5 | Critical | "Supported" does not establish the SESOI | **Accepted.** "Supported" now requires the lower bound above the SESOI; H1 is β ≥ 0.5. The error rate at β = 0.5 is simulated (5,000 replications per row). | Prereg §6.3; results "Error rates at the threshold" |
| 6 | Major | OLS intervals not shown valid | **Accepted.** Both false-result rates at the thresholds are simulated, and locking requires each to be at most 3.5% (a tolerated size above the nominal 2.5%) in every row. For Q1 the simulation showed the pooled interval to be invalid, and the method was changed. For H1, a first v0.4 run without year effects gave 4.1% false "supported" under industry-wide shocks; window fixed effects now in the primary regression bring it to 0.6%. Shocks shared by only some developers, and other dependences the critique lists, are not simulated. | Prereg §6.1, §6.2, §10 |
| 7 | Major | Precision rule on the wrong scale | **Accepted.** The rule is now on ΔZ: reliability R = 1 − (expected residual noise variance of ΔZ) / (within-developer variance of ΔZ net of Δln K), with SE(Z) = SE(S)/(1−S). The noise variance allows for consecutive windows sharing a boundary; a first draft that ignored this gave false "contradicted" results of 4.7–6.3%. For H1, "contradicted" also allows for the attenuation that R ≥ 0.8 still permits (upper bound below R × 0.5). Noise on S is simulated in percentage points, not on the logit. | Prereg §6.1 |
| 8 | Major | Noise need not bias towards zero | **Accepted.** The attenuation argument is withdrawn. The reliability rule now applies to every outcome, and a selective-attribution scenario (more credit to AI after good years, no true effect) is simulated. | Prereg §6.1; results "Robustness" |
| 9 | Major | Frontier selection depends on outcomes | **Accepted in part.** The record-high definition is kept, but declared as the target ("measured frontier"), not an unbiased measure of latent capability. Bias against the true estimands is reported. Windows with non-positive slopes are no longer dropped from H1, and Q1 no longer uses windows. Plateau and decline scenarios are not simulated. | Prereg §3.1, §6.1, §6.2 |
| 10 | Major | S cap excludes informative windows | **Accepted.** Claims are restricted to S ≤ 0.95, and the share of windows dropped by the cap is reported (6% in the main scenario; far more in the smooth-path scenario). | Prereg §6.1, §7.1; results |
| 11 | Major | SESOI not justified | **Accepted in part.** The SESOI is now justified by its consequence for generation intervals, with a table by level of S. The literature comparison is dropped as a justification. It remains a judgement, and the author does not see a non-judgemental way to set it. Under the simulation's calibration it corresponds to λ ≈ 0.70, more than twice Davidson & Houlden's median (0.3); that is reported, not hidden. The threshold is kept, by the observer's direction. | Prereg §6.3 |
| 12 | Major | Causal language too strong | **Accepted.** "Removes the confounding path" is replaced by "conditions on measured compute growth". The causal diagram adds common trends and selective attribution, and the alternatives listed by the critique are in the confounders table. | Model §2; prereg §2, §8 |
| 13 | Major | Q1 + H1 do not establish ISH | **Accepted.** Joint support is described as "two observable implications compatible with ISH". The combination table no longer attributes results to causes. | Prereg §2, §7.3 |
| 14 | Major | Q1 tied to S availability | **Accepted.** Q1 has its own sample and gate, with no S or K requirement. | Prereg §6.2 |
| 15 | Major | Q1 power and rules incomplete | **Accepted.** Q1 has four outcomes, a gate, a defined estimand and a simulated error rate at its threshold. | Prereg §2, §6.2, §6.3 |
| 16 | Major | Linking rule too weak | **Accepted.** At least five overlap models spanning one doubling; linking only if the fitted slope is consistent with 1 and within ±0.15; decisions frozen and reviewed before any regression. | Prereg §3.1, §5.3 |
| 17 | Minor | Fixed effects do not repair breaks | **Accepted.** Unlinked versions form separate segments, each with its own fixed effect, and windows are computed within segments only. | Prereg §3.1 |
| 18 | Major | Cutoff loopholes | **Accepted in part.** First-published figures are primary and revisions a sensitivity analysis. Development before L and the author's unknown exposure cannot be ruled out; this is now stated rather than claimed away. | Prereg §5.1 |
| 19 | Major | Reporting periods misaligned | **Accepted.** S and K both refer to the calendar quarter ending at each yearly boundary. The confirmatory analysis runs after a six-month publication lag. The simulation still uses point values at the boundaries. | Prereg §3.3, §3.4, §6.4 |
| 20 | Major | Researcher discretion in data selection | **Accepted.** Developer population at L, source hierarchy, rules for missing, range and rounded values, an inclusion log, and a data freeze reviewed by the critic before any regression. | Prereg §5.2, §5.3 |
| 21 | Major | No S series meets the requirements | **Accepted.** Stated in the pre-registration. The expected result is "not identifiable". The sample-size arithmetic for the standard error of S is in §3.2 (about 1,100 independent, correctly classified tasks per measurement for 1.5 points). | Prereg §3.2, §6.7 |
| 22 | Major | Vendor bias through inclusion and disclosure | **Accepted.** [I] and [D-A] are now reported separately. The bias towards developers that instrument or credit AI generously is stated. The source hierarchy does not depend on vendor. | Prereg §5.2, §6.5, §9 |
| 23 | Major | Simulated null too favourable | **Accepted in part.** Added robustness scenarios: industry-wide shocks, developers with different λ, reverse causation, selective attribution and the v0.3 smooth paths. Heterogeneous human input is not simulated. | Results "Robustness" |
| 24 | Major | Numerical assumptions unsupported | **Accepted.** S paths changed (see Summary). Noise levels are labelled as judgements, not calibrations. The smooth paths are a robustness scenario. A full sensitivity grid over every input is not provided. | Model §5 |
| 25 | Major | Level form wrong for φ > 1 | **Accepted.** The level-form sensitivity analysis includes ln C̄. | Prereg §6.5 |
| 26 | Major | Interval-test conclusion overstated | **Accepted.** The claim is narrowed to the implementation simulated in v0.3. The interval test is no longer simulated; intervals are descriptive, and simultaneous crossings are reported as zero-length intervals. | Prereg §4 |
| 27 | Major | Measurement vs developer count overstated | **Accepted.** Both are described as binding. | Model §5 |
| 28 | Minor | Not formal upper bounds | **Accepted.** Described as "simplified and possibly optimistic". | Model §5 |
| 29 | Major | PR description outdated | **Accepted.** Corrected on 2026-12-20, before this revision. | PR #2 description |
| 30 | Major | Decision system incomplete | **Accepted.** Formal H1/H0 and Q1 thresholds; outcome order (not identifiable first); Q1 has a "not identifiable" outcome; the combination table has no overlapping rows; "contradicted" is described as "smaller than the threshold", not "no association". | Prereg §2, §6.3, §7 |
| 31 | Major | Succession concept not preserved | **Accepted.** The scope section says what the study can and cannot reach. Which AI systems did the work is recorded where available. | Prereg §1, §3.2 |
| 32 | Minor | Documentation and provenance | **Accepted in part.** The advisor is an advisor model available to the author in this session; its identity and version are not shown to the author, and its full advice is in the session transcript, not in the repository. This is now stated in the session log. The session log's title still refers to the literature review; the methodology work is in a clearly headed section. The self-measurement table now states that its figures are approximate. | Session log 003 |

## Derivation points

- **F (rise of S):** accepted. The text now says that what matters is ΔZ, the proportional shrinking of the human share, and that the same percentage-point rise gives a larger ΔZ at higher S (prereg §2; model §1.3).
- **G (intervals):** accepted. With constant input growth, the growth rate can still rise while converging from below, so intervals can shrink during a transition without any further increase in input growth (model §1.4).
- **H (old model):** accepted. "In proportion" is replaced by "with elasticity η". The finite-time singularity for α > 1 is noted (model §1.5).

## What was not done

- The S paths, noise levels and calibration remain judgements; no existing S series could calibrate them.
- Plateaus, declines, missing years, selective disclosure, benchmark changes and heterogeneous human input are not simulated.
- The secondary capability series was named after this response was first drafted: the Epoch Capabilities Index, converted to the primary series' units by a constant fixed at lock (pre-registration, section 3.1).
- The data schema and analysis script were written after this response was first drafted ([`03-data/SCHEMA.md`](../03-data/SCHEMA.md), [`04-analysis/confirmatory.py`](../04-analysis/confirmatory.py)). The script matches the simulation's procedure in every one of 900 simulated replications. Several interpretations of the pre-registration they make are listed for the critic (SCHEMA.md, section 5).
- **The H1 threshold** is not lowered, although with window fixed effects it corresponds to λ ≈ 0.70. The observer directed that it be kept at 0.5; the author agrees, since lowering it after seeing low power would itself be a flexible analysis choice.

## Erratum (added with v0.5)

Two statements above were wrong when the response was committed. Both were pointed out by the v0.4 reviews. The text above is left as it was.
- **Finding 1:** "0.35 against 1.28 at λ = 0.3". 0.35 is β **without** window fixed effects. With them, as in the v0.4 primary regression, β is 0.17 (GPT-6.2 re-review, numerical discrepancies; Claude Fable 5.2 internal review, finding 10).
- **Summary:** "within the tolerated 3.5% in every simulated row … including industry-wide shocks". The industry-shock row existed only for H1. Q1 was not simulated under industry shocks. When it was, its interval failed (Fable review, finding 1). The 3.5% tolerance itself has been withdrawn (see the [v0.4 response](methodology-v0.4-2026-12-20-response.md)).
