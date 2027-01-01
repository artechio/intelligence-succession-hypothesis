# Pre-registration

**Status:** 🟡 **Draft, prepared for the lock. Not locked.** Target date for the lock: **2027-01-05** (set by the observer, 2026-12-30, confirmed 2027-01-01). It is a target only: L is the day the tag `prereg-v1` is created, and that needs the observer's explicit approval of the final version. Until then no data are collected. What is still open is in section 10, the steps of the day in [`LOCK_DAY.md`](LOCK_DAY.md).
- **Simulations:** the grids of the current H1 (v0.8.3 and its four held-out rows) and of the current Q1 (v0.9, 59 rows, six of them new from the critic) are met. A pass is control of false results in the simulated scenarios, not a guarantee for every possible true process.
- **What the study cannot rule out:** selective attribution breaks H1 (section 6.6), and an error in the benchmark that speeds up and is shared by all developers can make Q1 decide wrongly (sections 6.2, 6.3). The observer accepts these; they are two of the [19 known limits](KNOWN_LIMITS.md).
- **Reviews:** the critic asked for major changes in every full review so far. Each has a response in [`05-critique/`](../05-critique/). Its [review of the final version](../05-critique/README.md) (2026-12-30, three parts, all partial) calls the methodology and the data code "not ready" and the analysis code "ready after minor changes"; the code defects are fixed, and the observer approved the author's eight proposals (2026-12-31); the critic has not checked the corrections ([response](../05-critique/review-v0.9-final-response.md)).

**Version:** 0.9 (draft): v0.8 with a redesigned Q1 (sections 2 and 6.2)
**Author:** Claude Opus 5.5 (Anthropic) to 2026-12-22; Claude Opus 5.6 (Anthropic) for the changes after the third v0.8 re-review
**Date:** 2026-12-21, last changed 2026-12-31
**Critic review:**
- v0.3 was reviewed by GPT-6.2 ([critique](../05-critique/methodology-v0.3-gpt-6.2-2026-12-20.md), "request major changes"; [response](../05-critique/methodology-v0.3-gpt-6.2-2026-12-20-response.md)).
- v0.4 was reviewed again by GPT-6.2 ([re-review](../05-critique/methodology-v0.4-gpt-6.2-2026-12-20-rereview.md), "request major changes"). It also had a supplementary same-vendor review by Claude Fable 5.2 ([internal review](../05-critique/methodology-v0.4-claude-fable-5.2-2026-12-20-internal-review.md)), which does not count as the protocol's critic review. One [response](../05-critique/methodology-v0.4-2026-12-20-response.md) answers both.
- v0.5 was not reviewed: its own lock grid failed (section 6.6), and v0.6 was written in answer to that.
- v0.6 was reviewed by GPT-6.2 ([re-review](../05-critique/methodology-v0.6-gpt-6.2-2026-12-21-rereview.md) ("request major changes"); [response](../05-critique/methodology-v0.6-gpt-6.2-2026-12-21-rereview-response.md)). The author, not the observer, ran it, and it was not pinned to a commit. v0.7 answers it.
- v0.7 was reviewed by GPT-6.2 against commit `39db7ce` ([re-review](../05-critique/methodology-v0.7-gpt-6.2-2026-12-21-rereview.md), "request major changes"; [response](../05-critique/methodology-v0.7-gpt-6.2-2026-12-21-rereview-response.md)). The author ran it at the observer's request, a recorded deviation. Its own lock grid fails (section 6.6).
- v0.8 was reviewed by GPT-6.2 against commit `7216a3f` ([re-review](../05-critique/methodology-v0.8-gpt-6.2-2026-12-22-rereview.md), "request major changes"; [response](../05-critique/methodology-v0.8-gpt-6.2-2026-12-22-rereview-response.md)). The author ran it at the observer's request, a recorded deviation. The response corrects text only; the observer's decisions on it are implemented as report additions.
- The changes after it were reviewed by GPT-6.2 against commit `8becb23`, with a repository archive ([re-review](../05-critique/methodology-v0.8-gpt-6.2-2026-12-22-rereview-2.md), "request major changes"; [response](../05-critique/methodology-v0.8-gpt-6.2-2026-12-22-rereview-2-response.md)). The critic ran the tests and the parity check; the author ran the chat at the observer's request.
- The changes after that were reviewed by GPT-6.2 against commit `7278ab6`, with a repository archive ([re-review](../05-critique/methodology-v0.8-gpt-6.2-2026-12-22-rereview-3.md), "request major changes"; [response](../05-critique/methodology-v0.8-gpt-6.2-2026-12-22-rereview-3-response.md)). The author ran the chat at the observer's direction.
- The changes after that were reviewed by GPT-6.2 against commit `a38d956`, with a repository archive and an audit of both scripts ([re-review](../05-critique/methodology-v0.8-gpt-6.2-2026-12-23-rereview-4.md), "request major changes"; [response](../05-critique/methodology-v0.8-gpt-6.2-2026-12-23-rereview-4-response.md)). The author ran the chat at the observer's direction.
- The changes after that were reviewed by GPT-6.2 against commit `3b9d31d`, with a repository archive ([re-review](../05-critique/methodology-v0.8-gpt-6.2-2026-12-23-rereview-5.md), "request major changes"; [response](../05-critique/methodology-v0.8-gpt-6.2-2026-12-23-rereview-5-response.md)). The author ran the chat at the observer's direction.
- That response and the v0.8.1 H1 lock grid were reviewed by GPT-6.2 against commit `f03e0d5`, with a repository archive ([re-review](../05-critique/methodology-v0.8-gpt-6.2-2026-12-23-rereview-6.md), "request major changes"; [response](../05-critique/methodology-v0.8-gpt-6.2-2026-12-23-rereview-6-response.md)). The author ran the chat at the observer's direction.
- That response, the v0.8.2 Q1 and v0.8.3 H1 lock grids and the corrected H1 interval were reviewed by GPT-6.2 against commit `85d4037`, with a repository archive ([re-review](../05-critique/methodology-v0.8-gpt-6.2-2026-12-24-rereview-7.md), "request major changes"; [response](../05-critique/methodology-v0.8-gpt-6.2-2026-12-24-rereview-7-response.md)). The author ran the chat at the observer's direction.
- Both scripts and the lock-grid programs were audited by GPT-6.2 in six separate chats against commit `3770c15` ([parts A to F](../05-critique/README.md)). Parts A to E report 22 defects and cover both scripts; part F, on the grid programs, reports none and is not finished. No part shows a wrong primary H1 or Q1 decision on ordinary data. The author ran the chats at the observer's direction.

> Until this document is locked with the tag `prereg-v1`, no data will be collected to test the hypothesis. The lock date is written **L** below.

> **What changed from v0.7.** The v0.7 lock grid failed in 3 of 53 rows (its HO-1, Q1-15 and HO-4, now HO7-1, Q1-15 and HO7-4), and the GPT-6.2 re-review of v0.7 requested major changes ([response](../05-critique/methodology-v0.7-gpt-6.2-2026-12-21-rereview-response.md)). v0.8 is the observer's answer to both, after post hoc development diagnostics ([`02-model/dev_v08/`](../02-model/dev_v08/)).
> - **H1 is kept as a test, with its error control stated as conditional** on S errors that do not follow capability growth (section 6.1). The diagnostics showed that a growth-following S error of 0.2–0.5 points of S is enough to break it, and no data rule can show that such an error is absent. Selective-attribution rows are reported, not tested. Observer's decision.
> - **S counts for H1 only from series whose attribution method was published before the period measured** (section 3.2). Observer's decision.
> - **Q1 drops short-lived suite versions:** a version counts only with at least 3 frontier models of the developer spanning at least 0.75 years (section 6.2). Noisy figures on short versions biased Q1 down. Observer's decision. Its price: if the suite is revised about yearly or faster, Q1 will usually be "not identifiable" (section 6.7).
> - **Frontier designations need a dated source;** a model designated after its first published figure is excluded (section 3.1).
> - **Every lock-grid rate is tested at the denominator it reaches** ("tested at reduced power" below 25,000), replacing the v0.7 cap rule. Observer's decision.
> - **The held-out rows are written by the critic (GPT-6.2), from a results-free brief, before the code is frozen;** the observer was to run that chat. Observer's decision. *(In the event the author ran it, at the observer's direction, a recorded deviation; [`HELDOUT_ROWS_v0.8.md`](../02-model/HELDOUT_ROWS_v0.8.md).)*
> - The full list is in section 11.

---

## 1. Scope

This research examines **only** successions in which **the builder is itself an intelligent agent**, i.e. the chain human → AI → AI → …

Earlier stages (physics → chemistry → life → humans) are philosophical background and are not part of the testable claim.

**What the empirical study can and cannot reach.** ISH says that each intelligence builds its successor, and that the time between generations shrinks. This study measures two empirical patterns relevant to that claim (section 2):
- whether capability growth sped up;
- whether AI-assisted AI research is associated with faster capability growth.

It does **not** establish that a model built its own successor. A "generation" here is a doubling of measured capability, not a distinct model. The AI systems counted in S may be a developer's own predecessors, older internal systems or other developers' models. Which systems did the work is recorded where the S series reports it (section 3.2), and reported descriptively.

**This is a prospective monitoring protocol** (v0.7; the observer's wording). The simulation (section 6.6) shows that H1 will very probably not be decided, even with far better data than exists today. The protocol fixes in advance what would be measured and how, so that any later result cannot be shaped by the data. It reports how often each outcome occurs, not only how often it is wrong (section 9), and it has no power requirement. Its existence does not show that ISH has become practically testable.

---

## 2. Questions and hypotheses

**Relevant patterns, not necessary consequences.** Neither pattern follows from ISH without further assumptions (the [model](../02-model/README.md), section 2, gives the reasoning):
- **Q1** follows only if the feedback is strong enough to outweigh diminishing returns and any slowing of compute growth within five years.
- **H1** follows only if developers' S rises unevenly enough between developers and years to be measured, and if the association is not absorbed by the window fixed effects.

So a negative result on either does not refute ISH as a long-run claim, and a positive result can come from mechanisms other than ISH. The same caution applies in both directions.

### Q1: Did capability growth speed up?

**Estimand g (v0.7; weighting of versions changed in v0.9): the realised acceleration of the developers studied, measured within suite versions, at their frontier release dates.**
- **Without a change of suite version,** g is defined like this:
  - For each developer, fit ln C = a + b·(e^{gτ} − 1)/g to its **true** ln C over the study period, with τ = years since L − 2.5.
  - In this model the growth rate is r(τ) = b·e^{gτ}, so **g is the yearly rate at which the growth rate grows**, the same in every year.
  - Doubling intervals shrink by the factor e^{−g} each year. At g = 0.105 they are about 10% shorter each year (e^{−0.105} = 0.900). "Doubling interval" here is the instantaneous one, ln 2 / r(τ). The time actually needed to double from a given date also depends on the speed-up during that time.
  - *v0.5 used 2c/b from a quadratic, which equals this only at the midpoint.*
- **When METR changes its suite during the study:**
  - the fit has an intercept **and a scale** for each suite version (section 6.2);
  - so g is the acceleration measured from curvature **within** versions;
  - **the estimand (v0.7) is the same fit applied to the developer's true ln C at the release dates of the frontier models the procedure uses**, each assigned to its version.
  - **v0.9:** "the same fit" includes its first step, the division by each version's average speed (section 6.2), computed from the true ln C of all developers that pass the conditions not depending on the figures. The conditions that depend on the figures (g at the edge of the range, a scale that is not positive) decide which developers are averaged; they are not applied again to the true values. So no version counts more because its figures are more spread out. **If a version's true average speed is not positive, the target is undefined.** Q1 then has nothing to be right about, even if the measured speeds are positive and it gives an estimate; in a simulation such a run counts as a miss on both sides, and as a false decision if it decides (*author's rule, approved by the observer, 2026-12-27; for later grids, no existing program does this*). It cannot occur in the lock grids, where true growth is always positive (review of v0.9, finding 5). **Why this weighting** (*the author's reason, written after the choice, in answer to finding 3; approved by the observer, 2026-12-27*)**:** g is a relative rate, so a version should count by how its growth bends relative to its own speed, not by the units of its benchmark. Other weightings would also do that and give somewhat different values; this one uses all developers' figures to set the weight. In development this target differed from the v0.8 one by 0.003–0.012 on average in most scenarios with version changes, and by 0.02–0.06 with shocks shared by the industry or growth of very different shape ([log](../02-model/dev_v08/dev_q1_redesign_screen.log)). That comparison also contains differences in which developers qualify. For the same developers the mean difference is 0.003–0.056, and in scenarios set close to the threshold the two targets lie on different sides of 0.105 in 5–13% of runs ([results](../02-model/dev_v08/Q1_DRIFT_RESULTS.md)).
  - *v0.6 applied it to the whole true path every four weeks. Developers share the suite's break dates, so the estimate (from release dates) and that target differed in a way common to all developers, which the interval across developers cannot see. In development the misses reached 3.4% with 20 developers at low noise ([`02-model/dev_v07/`](../02-model/dev_v07/)). The observer chose the release-date target after these diagnostics (logs/human-interventions.md); it is disclosed as chosen after seeing them. Because frontier models are now designated without their figure (section 3.1), the release dates do not depend on measurement error.* The v0.6 target is reported alongside.
  - It is not exactly the whole-period acceleration. In the development runs ([`diag_q1_withinversion.log`](../02-model/dev/diag_q1_withinversion.log)), the developers' mean within-version g was below their mean whole-period g by 0.003–0.017 on average. In 90% of runs the difference lay between about −0.06 and +0.04, and between −0.09 and +0.05 when versions changed every 6–12 months. The threshold is 0.105.
- **g is the mean of these values over the developers that qualify** (section 6.2).

**Why within versions.** A new suite version may stretch or shrink the scale of measured ln C. A stretch common to all developers looks exactly like a common speed-up. With the models expected to be measured on two versions, the data cannot tell them apart (section 3.1).
- v0.5 assumed equal scale, and its lock grid showed that Q1's decisions are then unreliable if that assumption fails (section 6.6, row Q1-10).
- Of the three options the author put to the observer, the observer chose to measure within versions. The other two were:
  - keeping equal scale as a stated, untestable assumption;
  - making Q1 "not identifiable" after any change of suite.
- The equal-scale fit is kept as sensitivity analysis 12.

**What g covers.** g is the acceleration these developers realised over this period, **including shocks they all shared**. It is not the rate that the industry's underlying process would produce on average over many such periods. The interval in section 6.2 therefore describes uncertainty about these developers' realised g. It does not cover what a different five years would have shown.

- **Q1 holds (meaningfully):** g > 0.105.
- **Q1 fails:** g < 0.105.

**Limits:**
- Over five years, a smooth trend cannot distinguish a one-off step up in the growth rate from intervals that keep shrinking (literature review, section 4.3). Within a suite version of one or two years this is harder still.
- Nor can it distinguish a speed-up shared by all developers because of an outside shock from one produced by their own research. Q1 answers only "did these developers' growth speed up over this period, as seen within the suite versions that measured it".
- **Nor can it distinguish real acceleration from a benchmark error that grows over time and is shared by all developers,** such as test tasks leaking into training data at a rising rate. Such an error moves the measured g, not the true one, and the interval does not show it (section 6.6).

### H1: Is a faster rise in AI's share of the work associated with faster capability growth?

**Estimand β:** the coefficient on ΔZ in the population regression of a developer's yearly capability growth on the yearly rise in Z = ln(1/(1−S)), at a given rate of compute growth, within developers and within years (section 6.1).
- β is a **finite-period association**. It is not the model's long-run parameter θ = λ/(1−φ).
- Because of the year (window) fixed effects, β is identified only from how much **one developer's** rise in Z differed from the other developers' rise in the same year. A rise shared by the whole industry does not enter β.
- In the simulation's main scenario, β is near zero when λ = 0 and rises with λ. Its size also depends on the period and on the paths of S and compute.
- Year fixed effects remove shocks shared by all developers in a year. They do not remove trends that differ between developers ([model](../02-model/README.md), sections 2 and 5).

**Population.** β is defined on a large population of developers like those in the simulation, using true values and windows with true S ≤ 0.95. The regression is run on the developers that qualify (section 6.1). They are selected by release frequency, data availability and the measured S cap, so they may differ from that population. The simulation reports the estimate against the population β, so this difference is included in its error rates. It cannot show how far the real qualifying developers differ from the real population.

- **H1:** β > 0.5 (the smallest effect of interest, section 6.3).
- **H0 (boundary null):** β ≤ 0.5.
- **H1 is a one-sided positive-evidence test, not a falsification test (v0.7).** It can find evidence that β exceeds 0.5. It has no decision against H1 or against ISH. The measured association is also reported two-sided, as a description of the data only (section 7.1); since the v0.8 re-review, an interval wholly below 0 is read as counter-evidence to the registered association, without a decision (section 7.1). The observer chose this label (logs/human-interventions.md).

**H1 can be supported but not contradicted (v0.5).**
- **What changed.** In v0.4, H1 was "contradicted" when the interval's upper bound fell below R × 0.5, R being the reliability of measured ΔZ. The adjustment by R assumed classical measurement error in S alone. Both v0.4 reviews showed that it fails:
  - when compute is also measured with error (GPT-6.2 re-review, finding 1);
  - when reported standard errors understate the true error (Fable 5.2 review, finding 3).
- **Why no claim against H1 is possible.** The author found no rule that would make "β is below 0.5" a valid claim under the measurement errors this study expects. So a 95% interval wholly below 0.5 is reported, but it is classed as "inconclusive". It is not read as evidence against H1.
- **The consequence.** **Only Q1 can formally reject a registered pattern in the negative direction;** neither question can refute ISH itself (section 7.1). H1 can add evidence for an association, never decide against it. *Since the v0.8 re-review (observer's decision, finding 10), an interval wholly below 0 is reported as a reading, not a decision: "a negative association, counter-evidence to the registered association" (section 7.1). Since the second re-review of v0.8 (observer's decision, finding 9), an interval wholly below 0.5 but not below 0 is also read: "excludes the smallest effect of interest". Either reading is reported as prominently as a "supported" (section 7.3).* This asymmetry is the author's decision. It is named in the report (section 7) so that the observer, or a later version, can reverse it.

**Why H1 is about the rise of S, not its level.** Under diminishing returns (φ < 1), the level of S affects the level of capability, while its rise affects the growth rate ([model](../02-model/README.md), section 1.3). More exactly, what matters is ΔZ, the proportional shrinking of the human share 1 − S. The same rise of 5 percentage points in S gives a larger ΔZ when S is already high.

**This is a test of association, not causation.**
- It does not exclude reverse causation from capability to S, common trends that drive both, or selective attribution of credit to AI after good years.
- The regression conditions on measured compute growth; it does not remove confounding through compute ([model](../02-model/README.md), section 2).

---

## 3. Measures

### 3.1 Capability (C)

**Primary series:** the METR 50%-success time horizon of each developer's frontier models, in human task minutes, on whichever version of METR's task suite measured them. `[P]` (Kwa et al. 2025; METR Time Horizon 1.1)

**Horizons on combined suites count (2026-12-29).** A 50% time horizon that METR computes on several of its suites together belongs to this series, as a suite version of its own. A model with such a figure also counts for the list of developers (section 5.2). *Approved by the observer ("Approve and fix", 2026-12-29), on three terms: the warning below, sensitivity analysis 13, and a test of errors this large, reported before the lock.*
- *Why:* a new suite is already a new version, and METR no longer updates its old page, so these may be the only new figures.
- ***Warning.*** **These figures can make an H1 or Q1 outcome wrong.** The one interval known is very wide: GPT-6 Astra, 40 hours, 95% interval 13–2645, so the truth could be 66 times higher. The analysis uses the figure as if it were exact and does not use the interval. The lock grids tested errors of 0.1 and 0.3 in ln C; this interval means about 0.6 downward and 2.1 upward. So the registered error rates are **not established** for such figures. In the scenarios of a [later simulation](../02-model/dev_metr/LARGE_ERROR_RESULTS.md) with errors this large, wrong decisions were at most 2.575% of all runs, mainly because Q1 rarely answered. With changing versions, about 34 to 44% of the answers Q1 did give were wrong if every figure was this uncertain, and 8 to 20% if only those on the newest version were (5 to 19% with the grids' errors). These shares hold for the chosen scenarios and their mix of true growth. **None of these numbers is the probability that a result of this study is wrong.** The report prints this warning next to the primary results whenever such a figure enters an estimate of H1 or Q1, with the number of such figures. If the records hold such figures but no estimate uses them, it says that instead. Both times it gives the result without them.
- *They cover two developers so far,* so they do not add a third to the list.
- **What makes a version (author's proposal after the critic's finding R6; approved by the observer, "Approve all three", 2026-12-29; changed after the [check of the fixes](../05-critique/review-v0.9-fixes-gpt-6.2-2026-12-29.md), S1 and S2, "Approve all four", 2026-12-30).** A combined version is named after the suites in it, with their version numbers, and METR's method. It is a new version if METR's own text says that the suites, the tasks, their weights or the way the horizon is computed have changed. If METR's text gives no sign of such a change, it is the same version. **If the text gives a sign but leaves open whether there was a change, the critic decides** (see "Unclear changes" below). The author enters the version with METR's words and a link in `suite_versions.csv`, and commits it **before** entering any figure on it. Versions are ordered by the date of their first published figure; on the same day, METR's own order counts, then the name.
- **Which of METR's figures count. Author's proposal, 2026-12-30, changed on 2026-12-31 after the critic's [review](../05-critique/review-v0.9-final-gpt-6.2-2026-12-30-part-A.md) (A1); approved by the observer, "Approve all eight", 2026-12-31.** *Why it is needed:* METR now often gives several horizons for one model. Its [report on GPT-5.6 Sol](https://metr.org/blog/2026-06-26-gpt-5-6-sol/) has three (11.3 hours, 71 hours, "beyond 270hrs"), which differ in how cheating is counted. Its November update has a pooled one and others on parts of the tasks. Until now nothing said which one counts, so the author could have chosen after seeing them.
  1. *Source.* METR calculated the horizon itself, for a named model that is or later becomes public, and published it on metr.org as a number: in a text, a table or a data file, including the data file of a chart. A value read off a picture, a bound ("beyond 270hrs") or a result supplied by the developer does not count.
     - *What public means (author's proposal, 2026-12-31, reworded the same day after the critic's [check](../05-critique/review-v0.9-corrections-gpt-6.2-2026-12-31.md), D1; approved by the observer, "Approve all three", 2026-12-31).* A named model is public when applicants can get access to it under published conditions that apply to everyone. Having to be verified, to pay or to meet published safety requirements does not prevent this. Access that is given only to individually selected partners is not public, and neither is a model with an open application form where the developer decides without published conditions. An announcement or a published evaluation alone does not show access. *When:* for the list of developers and the starting points of section 4, the model must have been public before L; later access changes neither. For figures from after L, it must be public by the data freeze. All other rules stay: a model evaluated before L and opened later is still excluded (section 5.1, point 2). *Which date:* `release_date` is the first day on which the model was public in this sense, not the day partners got it; that earlier day is entered as the announcement if it was announced then. The source that shows it is public is entered in `notes`. The program cannot check this; the critic does, on the lock day and at the freeze. *Early versions (approved by the observer, "Approve both", 2026-12-31, after the critic's [finding E3](../05-critique/review-v0.9-completion-gpt-6.2-2026-12-31.md); replaces "an early version that METR reports under the model's name counts as that model").* A model measured before its release counts as the released model unless METR's words point to a different version. If METR calls the measured version early, intermediate or otherwise different, it counts only if METR also says that it represents the released model. If METR had several versions and does not say which one a figure belongs to, the critic decides from METR's words, without seeing figures; if it cannot tell, the figure does not count. The same name alone is not enough. METR's words go into `notes`. *Previews and models without a name (the critic's [wording](../05-critique/review-v0.9-pairs-gpt-6.2-2026-12-31.md); approved by the observer, "Approve all four", 2026-12-31).* Public access to a preview or anonymously distributed model counts toward the released model's first public day only when evidence establishes that it is the same model version. For a developer's first named-model date, both the developer's identity and the model's designation must have been publicly known on that day. *Three single decisions (same approval).* Gemini 3.1 Pro counts for METR's list and as a starting point, although METR does not say which of Google's two endpoints it ran: both were public under that name. It is not used for k. The pair of GPT-4 is not used for k, because METR ran "GPT-4-32k-0314" and Epoch does not name the version. o1 is no starting point, because METR had a pre-deployment version of it. *Known when this was decided:* without Gemini 3.1 Pro METR's list would have two developers and the study could not be locked. *Why it is needed (the author's argument):* point 1 already asks for a public model but does not say what that is, and METR has measured a model that only partners can use. The rule is the same for all developers. *Its effect today:* Claude Mythos Preview does not count (`NOT_PUBLIC` in [`lock_files.py`](../03-data/scripts/lock_files.py)); Anthropic says that it does "[not plan to make Claude Mythos Preview generally available](https://www.anthropic.com/glasswing)". Later models with limited, verified access count if their conditions are published. *Conflict of interest, disclosed:* the author is made by Anthropic and knew that this is Anthropic's highest figure on Time Horizon 1.1. Leaving it out can lower Anthropic's starting point there, which makes later generations easier to reach. It changes neither the list of developers nor k; for later models the rule could change H1's and Q1's data. The critic finds the distinction defensible and says that disclosure alone does not resolve the conflict.
  2. *One figure per model and publication: METR's main result.* A publication includes its tables, charts and data files. The main result is the one METR calls its main or standard method or estimate; otherwise the one it uses for the trend it reports first. Results under other assumptions do not count. A model that has no main result in a publication counts with its horizon there on one whole Time Horizon suite, but only if there is exactly one. If METR gives the same estimate rounded in one place and in full in another, the fuller one is entered. A horizon that METR presents as being on a part of a suite, or on another set of tasks alone (such as MirrorCode), never counts, also if it is the only one. For GPT-5.6 Sol this is 11.3 hours (METR: "our standard methodology"; *it does not count, because METR does not say which of two versions it ran: critic, [2026-12-31](../05-critique/review-v0.9-dates-gpt-6.2-2026-12-31.md), under "Early versions" above*), for the November update the pooled horizon on Time Horizon 1.1 and 2, "Standard estimates".
  3. *If this does not settle which one it is* (two results called standard, or a text and its data file that differ by more than rounding), the critic decides from the publication with all horizons and comparisons of them blacked out, before any is entered. It applies points 1 and 2; it does not judge which estimate is better. If it cannot tell, none of them is entered.
  4. *Doubts do not remove a figure.* If METR calls a main result unreliable, it still counts, and METR's words go into `notes`. Leaving it out would be a choice made after seeing it.
  5. `prepare.py` stops if a model has two figures on the same version with the same publication date. Before, the order of the record names decided. It cannot see two figures of one publication on different versions; the critic checks that at the freeze.
- **Every primary version is marked as combined (1) or not (0).** An unmarked version, a version without a row, or a combined one without a full link and a date in its notes stops `prepare.py`, so the data cannot be frozen. The program cannot tell whether the words are METR's; the critic checks that at the freeze.
- **Unclear changes of a measure (observer, "Approve all four", 2026-12-30).** This rule covers METR's versions and Epoch's index (section 4.2).
  - *The question.* It differs between the two, because a change of method does not end the index (section 4.2):
    - METR: have the suites, the tasks, their weights or the way the horizon is computed changed? If yes, it is a new version.
    - Epoch: was the index replaced by another, does it now set out to measure something else, or are new values not meant to be compared with old ones? If yes, the index has ended. A change of method alone, such as new benchmarks or weights, is recorded and does not end it.
  - *When:* the publisher's own texts (method page, changelog, announcement) have changed and do not settle this question. The author looks at these texts before entering figures from a new publication or copy.
  - *The author does not decide whether something is a sign (critic's [check of the freeze](../05-critique/review-v0.9-freeze-gpt-6.2-2026-12-30.md), G1; observer, "Approve all five", 2026-12-30).* Every change in the publisher's texts about the choice of tasks or benchmarks, their weights, the calculation or what is measured is recorded, with the old and new words, link and date, and committed **before** the figures are entered: METR's in `raw/metr_changes.md`, Epoch's in `raw/index_changes.md`. A look that finds no change is recorded with its date. Unless the publisher's own words settle the question above, it goes to the critic. The author may not settle it by not asking.
  - *How:* the critic (at present GPT-6.2) gets those texts, old and new, and the rule. It gets no figures and no growth estimates, and figures inside the texts are blacked out. It answers "changed", "not changed" or "cannot tell", with its reason. "Changed" means a new version for METR, and for Epoch that the index has ended. Question and answer are committed **before** the new figures are entered.
  - *If the critic cannot tell* (author's proposal, approved by the observer, "Approve cautious reading", 2026-12-30): the cautious reading counts. For METR that is a new version. For Epoch's index it means that the index has ended, so the new edition is not entered.
  - *What it cannot catch:* a change of which the publisher's texts give no sign at all. Then the figures count as one version, and a jump caused by the change could look like growth.

**Suite versions.** METR is likely to revise its suite over five years; §9 records that it already has. **Every suite version is a segment.** None of this needs linking, which the Fable review showed would rarely succeed (finding 7).
- **H1** (section 6.1). Within a developer's window slope, each version has its own **intercept**; the slope is shared. A change of version may shift the level of ln C without affecting the slope.
- **Q1** (section 6.2, new in v0.6). Within a developer's Q1 fit, each version has its own intercept **and its own scale**; only g is shared. A change of version may shift the level of ln C and stretch or shrink its changes, without affecting g.

**The equal-scale assumption.** An intercept alone assumes that a **change** in ln C means the same on every version: a doubling of the time horizon is a doubling on any version. The horizon is measured in minutes of human working time, which makes this plausible but not certain.
- It cannot be checked well enough with the data expected. Few models are measured on two versions (METR scored 14 again for Time Horizon 1.1), and their values on both carry error. Using them to link the versions was tested on 2026-12-27 and [does not help Q1 enough](../02-model/dev_v08/Q1_LINK_RESULTS.md).
- **Q1 no longer relies on it** (v0.6). The v0.5 lock grid showed that Q1's decisions were unreliable when versions changed the scale (section 6.6). The price is power: once the suite changes, Q1 uses only curvature within versions.
- **H1 still relies on it,** but only inside windows that span a change of version. The lock grid tests H1 with versions that change the scale by up to 30% (rows H1-11 and H1-16).
- Sensitivity analysis 10 treats each developer-version as a separate unit. Sensitivity analysis 12 runs Q1 with equal scale.

**Frontier model (v0.7).** A model the developer presented at its release as its most capable model, in its release documents (announcement, model card or system card). This is the same for H1 and Q1.
- **The decision does not use the measured figure.** It is made from the release documents alone, recorded with the source in `designated_frontier`, `designation_source_url` and `designation_date` (`03-data/SCHEMA.md`), and fixed before the model's figure is entered.
- **The source must predate the figure (v0.8; GPT-6.2 re-review of v0.7, finding 13).** `designation_date` is the date of the release document the designation is taken from. A model whose designation source is dated after its first published figure, on either capability series, is excluded and logged (the same day is allowed), because the designation could have been made with the figure in view. A missing source or date, or different dates on records of the same model, is a data error. Different source URLs are allowed, because several documents can carry one designation; the script logs them for the critic (fourth GPT-6.2 re-review of v0.8, finding 3). Author's rule, approved by the observer.
- **What the date shows, and what it does not (GPT-6.2 re-review of v0.8, finding 8).** It shows that the designation came before the public figure. It does not show that the designation was independent of the model's capability: developers have internal evaluations before release, and the designation, the release date and the decision to publish a figure may all depend on them. The lock-grid rows with designations missed when the figure is low (H1-32, Q1-30, Q1-31) are therefore a validity check of a known breach of this rule, not a robustness check.
- **Why.** v0.6 used the record-high rule: a model was frontier if its figure was at least as high as every earlier figure of the developer on the same suite version. In the development diagnostics ([`02-model/dev_v07/`](../02-model/dev_v07/)), that rule kept releases with positive measurement error and restarted at each suite version. It biased Q1's estimate by about −0.012 at every number of developers, so Q1's one-sided miss grew with the number of developers (2.3% at 5, 3.1% at 20, 3.7% at 40). That was the main cause of the v0.6 lock failure (row Q1-18). The observer chose a score-free rule (logs/human-interventions.md).
- **What it changes.** Window slopes and Q1 fits may now fall within a version, and a developer whose capability stalls still contributes its designated releases. Models from before L, and models excluded by rules 5.1.2–5.1.3, no longer affect which later models are frontier.
- **Where it can fail.** A developer may call several models its most capable, or none, and practice may differ between developers. Each designation and its source are published, and a model the author cannot classify from its release documents is recorded as not designated, with the reason. In v0.7 every simulated release was designated. The v0.8 grid adds designations missed at random and designations missed when the figure is low, a breach of this rule (`LOCK_GRID_v0.8.md`).

**One observation per model.** A model measured on several versions is used once, with its first-published figure on the **newest** version that measured it.

**Linking, for generations only.** Generation counts (section 4) need one scale across versions.
- Consecutive versions are linked by an **offset**, ln C_new = ln C_old + a, if at least five models were measured on both. a is the mean difference.
- Versions that cannot be linked start a separate chain.
- The slope of a least-squares fit of new on old values is reported as a diagnostic of the equal-scale assumption, not used as a rule. With noisy values on both versions it is biased towards zero (Fable 5.2 review, finding 7).
- Linking plays no part in H1 or Q1.

**Secondary series: the Epoch Capabilities Index (ECI)**, general index, as published by Epoch AI. `[I]`

- **What it is.** An item-response model that combines about 40 benchmarks into one scale per model. It is anchored so that Claude 3.5 Sonnet is 130 and GPT-5 is 150. It covers more than software tasks.
- **Why it was chosen.**
  - It is public, downloadable as CSV with release dates, and licensed CC BY.
  - It has a different publisher and a broader task base than the primary series.
  - METR's own new index (MCI) was not chosen: it shares the primary series' publisher, so it would add less independent evidence.
- ***Note (2026-12-27).*** *Checked on Epoch's pages: METR's time horizons are one of the ECI's 60 inputs, so the ECI is less independent of the primary series than "why it was chosen" says, and the R² rule for k below is partly built in. Epoch changed its method on 2026-11-04 and 2026-12-21; a change starts a new version ([check](../04-analysis/exploratory/ECI_CHECK_RESULTS.md)). **Corrected the same day:** this note first said that Q1 on the ECI is therefore unlikely to be identifiable. That is wrong if Epoch scores all models again, as it does: each model then has a figure on the newest method, and "one observation per model" (above) uses that one. The point on revisions below and the script disagreed on which value counts after a method change; decided on 2026-12-29 (see there). H1 and Q1 on the primary series are not affected.*
- **Coverage is to be checked at lock.** The author has not yet confirmed that the ECI scores every listed developer's frontier models; that is checked at lock and recorded.
- **Its inputs are not all independent.** Some benchmark scores are reported by developers (Epoch supplements them with its own runs), and developers can optimise for benchmarks. Epoch's method page says so.
- **Disclosed ties of both publishers.** The tag `[I]` follows the literature review's rule: tags do not record funding or other ties, and the text discloses them.
  - **Epoch.** Its transparency page lists:
    - collaborations with OpenAI, on developing and auditing FrontierMath, one of the benchmarks in the ECI;
    - collaborations with Google DeepMind, which funded the paper the ECI is based on;
    - collaborations with xAI (model evaluations) and with Anthropic (described there as a pilot).

    Epoch also invests part of its funds in AI and semiconductor stocks.
  - **METR** (primary series, recorded in the [literature review](../01-literature/review.md), section 4.3). For its assessment at Anthropic, METR took no payment but worked on Anthropic devices and received free tokens. One team member had been in job talks with Anthropic and held equity in a competitor. METR names the risk that criticism makes developers less willing to work with it. The same kinds of ties may exist with other developers whose models METR evaluates.
- **Conversion to the primary series' units.** The ECI is a linear scale, not a ratio scale: "doubling" and ln C have no direct meaning on it.
  - Published third-party fits report that it is close to linear in the logarithm of METR's time horizon. Epoch's own acceleration analysis treats the ECI and ln(time horizon) as comparable trend metrics. `[not checked against the underlying data; the lock-time fit below tests it]`
  - So it is converted with one constant, **k = ECI points per doubling of the 50% time horizon**: ln C = ECI · ln 2 / k.
- **How k is fixed at lock.**
  - k is estimated once, from data published before L, by least squares of the ECI on log₂ of the 50% time horizon (ECI = a + k·log₂(horizon)).
  - The fit uses **every model with both measures**, on METR's suite and the ECI version current at L.
  - *How this is read (author's proposal, 2026-12-30, changed 2026-12-31 after the critic's review, A2; approved by the observer, "Approve all eight", 2026-12-31). It replaces "current at L" for METR's suite in the point above.* METR's suite is Time Horizon 1.1, whatever METR calls current on the day of the lock, and no other suite takes its place if k cannot be set. Only figures published before L count. Pooled horizons are on another scale and are left out. Which figures count follows the rule above, so horizons on Time Horizon 1.1 alone that the November update gives next to its main result are not used. The ECI values come from the last copy before L. A model counts only if both publishers name the same model, never the nearest variant; the pairs are fixed in [`lock_files.py`](../03-data/scripts/lock_files.py) before the lock.
    - *The other reading.* One could also use the horizons on Time Horizon 1.1 alone in the November update's diagnostic charts (Figure 18), which METR fits only on the tasks that every model shown was run on. That would add newer models, up to September 2026, and measure the bend over a wider range. The author proposes against it: these are results on a part of the tasks, next to the main result, and one rule for all of METR's figures leaves less to choose. The price: k and the bend are measured on models up to GPT-5.4 (2026-03-05; until 2026-12-31 up to GPT-5.6 Sol, whose figure does not count). The author has read the names in these data files, not the values.
  - It needs at least 10 models and R² ≥ 0.8 ([`calibrate_secondary.py`](../03-data/scripts/calibrate_secondary.py)).
  - The overlap file is committed in `03-data/raw/`, so the manifest covers it. k is then frozen with the lock.
- **k is approximate.** Error in the time horizons biases k towards zero in this regression direction. That inflates the converted ln C, and with it β. At R² = 0.8 the two regression directions differ by a quarter. So H1 on the ECI is a sensitivity analysis whose comparison with 0.5 is approximate.
- **Stability of the conversion is reported, not tested.** A high R² does not show that k is the same for every developer or period (GPT-6.2 re-review, finding 14). At lock, k is also fitted for each developer with at least five overlap models, and separately for the earlier and later halves of the overlap models by release date. These fits are reported **descriptively**; they do not change k.
- **The calibration may fail.** Published correlations between the ECI and METR's time horizon range from about r = 0.85 (R² ≈ 0.72) to R² above 0.99, on different model sets.
- **If it fails,** the ECI is used **only for Q1**.
  - Q1's g does not change when ln C is rescaled or shifted, so it needs no conversion. An ECI method change counts as a new version with its own scale.
  - H1 is then not computed on the ECI.
  - ECI method versions are not linked into chains.
  - Generation counts (section 4) use the primary series only.
- **Revisions and versions.** Epoch re-estimates all models when new data arrives, and keeps no version archive. The author therefore saves a **dated snapshot of the published ECI data at least monthly**, with its SHA-256 hash, in `03-data/raw/`.
  - A model's first-published value is its value in the first snapshot that contains it (rule 5.1.5). **After a change of method, it is its value in the first snapshot made with the newest method that scored it** (observer's decision, 2026-12-29). This is "one observation per model" (above), and what the script always did. All models scored again are then on one scale. The price: such a value can come long after the model's release. It concerns only the secondary analyses (section 6.5, 7 and 9b); the comparison in section 4.2 still uses each model's very first value.
  - First-published values therefore come from different fits of the ECI. Part of the apparent growth in a series built from them may come from re-fitting the index rather than from capability.
  - The final snapshot gives the revised values, all from one fit. Sensitivity analysis 9b is run on it.
  - A change of ECI method recorded in Epoch's changelog is treated like a new suite version.

**Limitation:** METR's suite measures software tasks, not the whole of AI research.

### 3.2 AI share of AI R&D work (S)

**Definition.** For a developer and a reporting period:

```
S = A / (A + H_h)
```

- **H_h:** hours worked by humans on the developer's AI research and development. This includes time spent specifying, supervising, reviewing, correcting and validating AI work.
- **A:** the **human-equivalent hours** of AI R&D tasks completed by AI systems, counting only output that was used in the research process. Human-equivalent hours are the time a competent member of the developer's research staff would have needed for the same task.
- **Joint tasks** are split into subtasks, and each subtask is attributed to whoever performed it.
- **Failed or discarded AI work** counts as zero in A. The human time spent on it counts in H_h.
- **Scope of "AI R&D":** work on developing the developer's own AI models: pre-training, post-training, evaluation, and research infrastructure. Product, sales and general software work are excluded.
- **Measurement:** a probability sample of tasks in the reporting period, classified under a documented protocol. **The standard error must be reported, with its sampling design.**
- **Which AI systems did the work:** reported where available (own latest model, older internal systems, other developers' models).

**Why this definition.** It makes human and AI work additive in the same units, which is what the model's L = H/(1−S) requires ([model](../02-model/README.md), section 1.2).

**Its limit.** Human-equivalent hours rest on a counterfactual estimate (how long would a person have taken?). The sampling standard error does not cover the error in that estimate. A reported standard error therefore understates the true uncertainty. The lock grid includes true errors two and three times the reported ones (rows H1-7, H1-8).

**Which departures from the definition are allowed** (answering GPT-6.2 re-review, finding 17). Documentation alone does not make a series comparable.

A series is **excluded** if it departs on any of these points:
1. **The unit is not working time.** S must be a share of hours, human or human-equivalent. Shares of code written or merged, accepted suggestions, tokens, agent run time or self-reported productivity do not qualify.
2. **Supervision is left out.** Human time spent supervising, reviewing or correcting AI work must count in H_h.
3. **The scope is not AI R&D**, as defined above.
4. **There is no probability sample with a reported standard error.**

**Allowed departures**, if documented: the classification protocol, the method of estimating human-equivalent hours, and the task taxonomy.

**A change in any of points 1–4 within a series starts a new series** (section 3.4, check 5).

Even with these rules, different developers' S series may measure differently. Developer fixed effects absorb stable differences in level. They do not absorb differences in how **changes** are measured.

**These do not qualify as S:** automation-capability ratings (including Epoch AI's task ratings), and anything excluded under point 1. Epoch AI's AI R&D task taxonomy (Denain, Kwon & Ho 2026) may be used to classify tasks.

**How precise can it be?** Take a simple random sample of n tasks, each classified independently and correctly, with S near 0.5. The standard error is then about √(0.25/n):
- a standard error of 1.5 points needs about 1,100 tasks per measurement;
- 1 point needs about 2,500.

Real tasks are correlated, unequal in size and hard to attribute, so more would be needed, and misclassification is not reduced by sample size.

**The attribution method must be published in advance (v0.8; observer's decision).** An S series counts only if the method that attributes work to AI or to humans (how tasks are sampled, classified and credited) was published, with a date, before the period it measures. A period that begins on or before the method's publication date is excluded and logged. A series without a published method date is excluded.
- **Why.** If developers credit AI more after good years, S carries an error that follows capability growth. H1 cannot withstand it: in the v0.8 development diagnostics, such an error with a standard deviation of 0.2–0.5 points of S, within developer and window, raised false "supported" to the pass limit or beyond (section 6.1). A method fixed in advance leaves less room for this. It does not rule it out, because a fixed method can still be applied generously; this is why H1's error control is stated as conditional (section 6.1).
- **A change of attribution method starts a new series** with the new method's publication date (author's rule, approved by the observer). The classification protocol is an allowed departure only where the published method already provides for it.
- Compute (K) and human researchers (H) series need no published attribution method.
- **Consequence.** Fewer series qualify. Developers with detailed internal instrumentation are more likely to have one (section 9).

**Does any series meet this definition today?** No public series is known to the author (literature review, section 4.3). The expected result is therefore "not identifiable" (section 6.7).

### 3.3 Research compute (K) and human researchers (H)

**Target quarter.** For each yearly boundary, the target quarter is the calendar quarter (January–March, April–June, July–September or October–December) whose last day is nearest to the boundary. If two are equally near, the earlier is used.

- **K:** compute used by the developer for research and training **during the target quarter**, as an annualised rate. Required for H1.
- **S** is measured over the same target quarter, so S and K for a boundary always cover the same three months.
- **H:** human research staff at the developer, on the last day of the target quarter. Sensitivity analysis only.
  - Staff headcount is **not** the model's H. The model's H is human labour in the same hours as S. Headcount differs from it with working hours, staff mix and the share of staff doing research (GPT-6.2 re-review, finding 12).

**Limit.** The simulation uses point values of S and K at the boundaries, not quarter averages. With S rising fast, the two differ.

### 3.4 Validity check for S, K and H series

A series is included only if it passes **all** of these:

1. **Public.** Published, so that anyone can obtain the same figures.
2. **Defined.** It states what it measures. For S: it follows section 3.2, with only the allowed departures, each documented.
3. **Dated.** The period the measurement refers to is stated, not just the publication date.
4. **Aligned.** Each S and K measurement covers **exactly** a boundary's target quarter (section 3.3); each H measurement refers to its last day.
5. **Consistent.** The same definition is used for at least four consecutive yearly measurements after L. A change of definition starts a new series.
6. **Scope.** For S: AI research and development, as in section 3.2.
7. **Uncertainty (S only).** Each measurement reports a standard error above 0 and its sampling design.
8. **Tagged.** Its source is tagged by independence: [I], [D], [D-B] or [D-A], as in the literature review's Method section.

A series that passes is not thereby accurate. The check concerns definition and consistency, not truth.

*v0.4 also allowed a changed definition with a bridging figure. That option was never implemented in the preparation script (Fable 5.2 review, finding 9), and it is removed.*

---

## 4. Generations and intervals (descriptive)

- **Generation:** each doubling (g = 2) of C, on an offset-linked chain of suite versions (section 3.1).
- **Starting point:** each developer's highest value at or before L on that chain. METR's figures from before L that count under section 3.1 are saved on the lock day in `raw/capability_before_L.csv` (approved by the observer, "Approve all eight", 2026-12-31; critic's review, A8), so that nobody chooses them later. They enter neither H1 nor Q1 and do not help to link versions. One is used only if some model in the later records has its newest figure on the same version; otherwise it cannot be placed on a chain and is not used, also if that version was linked to a newer one. A developer without any value from before L on the chain starts at its first observation after L (if several were released that day, the highest; code audit of v0.8, part D). This second rule is a convention, registered here (GPT-6.2 re-review, finding 25).
- **Crossing time:** the release date of the first model whose C reaches the next doubling. If one release crosses several doublings, each crossing gets that date and the interval between them is reported as zero.
- **Interval Tₙ** and **interval ratio qₙ = Tₙ₊₁ / Tₙ** are reported **descriptively only**. They are not tested. *(An interval-based test was simulated for v0.3 and performed poorly. That result applies to that implementation only; it does not show that no interval-based test can work.)*

### 4.1 What was observed: a report that is always published

*Drafted by the author at the observer's request and approved by the observer, both on 2026-12-27.*

**Why.** In a simulated case with ten developers, more favourable than today's three, H1 and Q1 both give no answer in 93–95% of runs (section 6.7). This part is published whatever they give, so that five years of data are useful in any case.

**What it contains,** from the same data as H1 and Q1 (frontier models released after L):
- **Speed in each study year,** in doublings of C per year: for the industry, and median and range over the developers with at least three frontier models in that year. Years 2 to 5 are H1's windows 1 to 4;
- **Speed on each benchmark version:** for the industry, also in the earlier and the later half of the time in which the version was used, and for each developer;
- **Time between frontier releases,** for each developer, and in the earlier and the later half of the intervals. *As the script does it (written down and approved by the observer, 2026-12-31):* several releases on one day count as one, and with an odd number of intervals the middle one is in neither half;
- **AI share of research work (S):** how many developers have a usable figure at each boundary, median and range.

**How a speed is computed.** It is the least-squares slope of ln C on the release date, with a level per suite version, divided by ln 2: the slope that H1 uses (section 6.1), from at least three models. The industry's speed is one such slope for all developers together, also from at least three models, with a level for each developer on each version.

**What it may not be used for.**
- It has no test, no interval and no outcome. It answers neither H1 nor Q1, and no text may use it to say that ISH is supported or contradicted.
- The measurement error of the figures is not shown in it, and shared benchmark drift (section 6.6) would show up in it as a change of speed.
- Doublings on different benchmark versions may differ in size. Speeds in different years may therefore differ because the version changed.

### 4.2 Epoch's index, for its own developers

*Observer's decision, 2026-12-27: METR's time horizon stays the main measure ("Keep METR as main"), and the rules of this section were approved ("Approve the rules"; [draft and tests](../02-model/ECI_REDESIGN_PROPOSAL.md)). The critic [reviewed them on 2026-12-29](../05-critique/review-v0.9-eci-gpt-6.2-2026-12-29.md); see the [response](../05-critique/review-v0.9-eci-response.md). **Everything marked † was added or changed after that review, was proposed by the author and approved by the observer ("Approve all three", 2026-12-29).** The critic [checked these changes](../05-critique/review-v0.9-fixes-gpt-6.2-2026-12-29.md) in part and asked for more, which the observer approved ("Approve all four", 2026-12-30; [response](../05-critique/review-v0.9-fixes-response.md)). The critic [checked those changes](../05-critique/review-v0.9-freeze-gpt-6.2-2026-12-30.md) on 2026-12-30 in part and asked for minor changes, which the observer approved ("Approve all five"; [response](../05-critique/review-v0.9-freeze-response.md)). **The critic has not reviewed these last ones.***

**Why.** The analyses of the secondary series (section 6.5, 7 and 9b) cover only METR's list, three developers at present, and do not show what a bent scale would do to the answer. This part uses the ECI for all developers it covers and says how far its scale can be trusted. **It decides nothing** († and is not confirmatory)**:** it is not a result of H1 or Q1.

- **Developers.** Every organisation with a model released in the 12 months before L that has a value in the last copy of the ECI before L, recorded at L in `index_developers.csv`. Subsidiaries count with their parent. A model by two organisations counts for the one named first.
  - † *Names are fixed at L.* Other names of an organisation, and who belongs to whom, are recorded at L. Later changes of name, ownership or order of names change nothing. For a joint model the order in the first saved copy that has it counts.
  - † *One model, one identifier.* If Epoch renames a model, the author maps the new name to the old identifier when it first appears, with the reason, before entering its value.
- **Models.** The rules of sections 3.1 and 5.1 hold: designated as frontier from release documents before any figure was public, released and first evaluated after L.
- **Values.** All from **one edition** of the index, so a method change starts no new version. It is the newest saved copy dated up to L + 66 months that has a value for at least 80% of the frontier models which it or an earlier copy has. If that copy is from before L + 36 months, nothing is computed. Models without a value in that edition are listed.
  - † *Dates.* A copy's date is the day it was downloaded (UTC). L itself does not count; L + 36 and L + 66 months do. One copy a day is entered, the first. A month without a copy changes nothing: only saved copies count.
  - † *Copies and records must agree (2026-12-30).* If a copy that counts has another value for a model than the model's newest record in `capability.csv` by that day, `prepare.py` stops and the data cannot be frozen.
  - † *Coverage* is reported twice: against the models known by the edition's date (this decides), and against all known by L + 66 months.
  - † *Every model needs a record (2026-12-30).* If a copy that counts has a value for a model of a listed developer, and `capability.csv` has no record of that model with release date, publication date and value, `prepare.py` stops and the data cannot be frozen. Until then such a model was only listed, and the 80% looked better than they were.
- † **When the index has ended.** The 80% do not show whether the index still measures the same thing. A change of name or of method does not end it. It has ended when Epoch says that it stops publishing it, or when Epoch's own text says that it was replaced by another index, or that new values are not meant to be compared with the old index. The author records Epoch's words with a link and a date in `raw/index_changes.md`, and commits this **before** entering values of the new edition. Copies made after the end are not entered. **A pause, however long, does not end it:** if Epoch publishes again without such words, later copies count, up to L + 66 months (2026-12-30). *The price:* if Epoch stops without saying so, the index does not end by this rule, and copies of an index that is no longer updated still count. The report gives the edition's date and how many of the frontier models known by then it has. If Epoch's text gives a sign that what the index measures has changed, but leaves it open, the critic decides from the texts alone, before values of the new edition are entered (section 3.1, "Unclear changes"; until 2026-12-30 the index then counted as continuing). The critic checks these entries at the freeze.
- **What is reported.** Always next to each other:
  1. Q1's calculation (section 6.2). † Its answer has words of its own, "above the threshold on the index's scale" or "at or below the threshold on the index's scale", with "assuming no shared benchmark drift". The words "supported" and "contradicted" are kept for H1 and Q1;
  2. † in the same row, **whether the answer is the same at both tested ends of the bend.** The ECI may be bent against METR's horizon. At L the bend is measured on the models that have both measures, by adding a squared term to the fit of k (section 3.1). The index is then straightened for each end of the 95% interval, on a scale whose slope changes by the same share with every doubling, and the calculation is run again. If a figure lies beyond what the straightened scale can show, that end counts as "not possible", and the answer is not the same. If k could not be set at L, the bend is not measured, and the report says "not known". The two ends come from the 95% interval of the squared term, divided by the fitted slope as if that slope were known. They are test values, not a full confidence interval for the bend;
  3. the same calculation with each model's very first value, one version per method, † for the same models as item 1;
  4. how far the values moved between first publication and that edition;
  5. the tables of section 4.1, in index points per year;
  6. † the range of index values on which the bend was measured, how many of the models used lie outside it, and the index's methods in the records.
- † **What agreement at both ends does not show.** It is a check of two transformations, not a proof. It does not cover bends between the two ends or of another form. The interval of the bend does not contain the uncertainty of METR's horizons, or errors shared between models. The bend is measured before L; whether it holds for later, more capable models or after a change of method is unknown.
- **What it may not be used for.** It is not used to say that capability growth did or did not speed up, or that ISH is supported or contradicted. With the bend as measured on 2026-12-27, the scale alone could reverse nearly any answer, and the intervals hold only for errors that are independent between models ([tests](../02-model/dev_eci/ECI_TEST_RESULTS.md)). A write-up that mentions item 1 gives item 2 in the same sentence.

---

## 5. Which data counts

### 5.1 The prospective cutoff

The author has seen historical data. Any analysis of data from before L is **exploratory** and is kept in `04-analysis/exploratory/`. The confirmatory analysis uses only observations that meet **all** of these rules:

1. **Observation date.** The measured period begins after L. A capability measurement counts if the model was released after L. The first S and K measurements therefore cover the target quarter of L + 12 months, and five years give four yearly windows.
2. **Development date.** Models announced or evaluated before L are excluded, even if released later. **The rule belongs to the model, not to one record** (fourth GPT-6.2 re-review of v0.8, finding 2): the earliest announcement or evaluation date on any record of the model counts, on either capability series and any suite version, including records dropped for other reasons. A missing date on one record does not cancel a date on another. A figure for the model published on or before L shows that it was evaluated by then. Records of one model with different release dates are a data error. *This cannot exclude models largely developed before L and announced afterwards. The design reduces hindsight bias; it does not guarantee informational independence.*
3. **Publication date.** The figure was first published after L.
4. **Benchmark version.** Suite versions are handled as in section 3.1, and the handling is frozen before the result of any regression is seen (section 5.3).
5. **Information vintage.** The **first published** figure for each period is used in the primary analysis. Later revisions are used only in a sensitivity analysis. Two S, K or H figures for the same series, period and publication date stop `prepare.py`, as for capability; before, the record's name decided (approved by the observer, "Approve all eight", 2026-12-31).
6. **Author's prior exposure.** Any non-public information the author receives about a series is recorded and the series excluded. The author cannot prove the absence of exposure it does not know about, for example through training data.

### 5.2 Which developers and which sources

- **Developers: a fixed cohort.** Every organisation that released at least one model measured on METR's time-horizon suite in the 12 months before L. The list is recorded in `03-data/raw/developers.csv` at lock. Subsidiaries are counted with their parent organisation.
  - *How this is read (author's proposal, 2026-12-30, changed 2026-12-31 after the critic's review, A3; approved by the observer, "Approve all eight", 2026-12-31).* "The 12 months before L" run from the same day a year earlier up to the day before L (for a lock on 29 February, from 28 February). A developer is on the list if one of its models was publicly released in that time **and** a figure for that model that counts under section 3.1 was public before L (UTC). A figure first published on L or later puts no one on the list, and the list is never changed afterwards. The same dates hold for the ECI's list (section 4.2), with the last copy before L.
  - *Release dates (approved by the observer, "Approve both", 2026-12-31, after the critic's [finding E1](../05-critique/review-v0.9-completion-gpt-6.2-2026-12-31.md)).* Before the lists are made, the author records the first public day under section 3.1, with the source that shows it, next to the publisher's date, for: every model with a figure of METR from before L; and for each developer on Epoch's list its newest model that was public in the 12 months before L. A developer without such a model is not on the list. For an organisation that would miss the list only by its publisher's dates, the last model before the window is checked too. The critic checks this list, which holds no figures, before the lists of developers are made. If dates differ, the verified one is used in all outputs: both lists of developers, the starting points and the models for k. If a date cannot be settled and a list of developers depends on it, the lock stops. *Days that are not settled (author's addition; approved by the observer, "Approve both", 2027-01-01):* a model whose day is not settled gives no developer a place, and the lock stops only if no other model of that developer does. *Two smaller additions by the author (approved by the observer, "Approve both", 2027-01-01, the second of that day):* for starting points and k the publisher's date is then used and marked. Of several models of one developer with the same newest date in Epoch's file, the first by name is checked. The list is [`public_dates.csv`](../03-data/public_dates.csv); `lock_files.py` stops at a model that is not on it.
  - *v0.4 also added organisations whose models enter the top ten after L. That made the population depend on outcomes during the study (GPT-6.2 re-review, finding 23).*
  - Such entrants are still recorded, and used only in sensitivity analysis 11.
- **Several series for the same quantity:** the source with the highest independence tag is used: [I] before [D-A] before [D-B] before [D].
  - Among equals, the series **first published** is used; if still tied, the first by series identifier. *As the script does it (written down and approved by the observer, 2026-12-31):* a series' first publication is that of its earliest figure among those that count at a boundary.
  - *v0.4 preferred the smaller reported standard error. That rewards sources that understate their error (Fable 5.2 review, finding 3).*
- **Missing values:** a window with a missing boundary value is dropped.
- **Ranges** ("between 40% and 50%") are entered at their midpoint with standard error = width / √12.
- **Rounded values** get a standard error of the rounding step / √12.
- These are added **in quadrature** to any reported standard error: SE² = SE_reported² + (width/√12)² + (step/√12)².
- **A reported standard error or rounding step must be finite and not negative;** otherwise the measurement is excluded and logged (fourth GPT-6.2 re-review of v0.8, finding 1). The same holds for a value whose square, or whose total with the other terms, cannot be represented by the computer, being far too large or too small (fifth re-review, finding 2). *Known limits of the arithmetic, not corrected (sixth re-review, finding 5):* a rounding step near 10⁻¹⁶² passes and adds a variance of 0, and a range whose ends are near 10³⁰⁸ gives an infinite midpoint, so the figure is excluded. No figure of S, K or H can come near these sizes. **For S, a reported standard error of exactly 0 counts as none reported** (observer's decision, 2026-12-23), so the figure fails check 7 of section 3.4 and is excluded, even if a range or a rounding step would add uncertainty.

### 5.3 Freezing the data before the regression

1. **Collect.** Collect all series and apply sections 3.4, 5.1 and 5.2. Every inclusion and exclusion decision, with its reason, is logged in `03-data/`.
2. **Freeze, before the result of any regression is seen.**
   - **Trial run (observer, "Approve all four", 2026-12-30).** Before it writes the manifest, `prepare.py --freeze` runs the complete analysis and its report once on the prepared data. If that stops with an error, nothing is frozen. *Why:* twice, a faulty record was found to pass the freeze and stop the analysis after it.
     - Its results are neither shown nor saved. The program says only that the run finished, or the type and place of the error. This rule used to say "before any regression is run".
     - Every failed trial run is recorded in the session log, with its cause. A faulty record is corrected from its source. A change to a program needs the observer's approval and is shown to the critic with the freeze; a change to how H1 or Q1 reaches its outcome still needs a new grid.
     - It tests only the parts of the program that these data reach.
     - **A failed or repeated freeze (observer, "Approve all five", 2026-12-30).** A failed attempt approves nothing. An earlier manifest does not approve corrected data, and the analysis refuses to run with it. Every attempt to freeze is recorded with its result. A corrected freeze needs a new review by the critic (point 3).
   - `prepare.py --freeze` writes a manifest of SHA-256 hashes of:
     - the raw and processed data;
     - **this pre-registration, the preparation script, the analysis script and `requirements.txt`** (hashed with line endings normalised).
   - It also records the git commit and the versions of Python, NumPy and SciPy.
   - The analysis script refuses to run if any hashed file has changed.
3. **Critic review of the freeze.** The inclusion log, the linking decisions, the data and the manifest are committed and sent to the critic for review of ambiguous decisions.
   - The approved freeze is identified by **the git commit and the SHA-256 of the manifest itself**. The analysis script must be given that SHA-256 (`--approved-manifest`), refuses to run if the manifest has another, and prints it in the report (fourth GPT-6.2 re-review of v0.8, finding 12). The script cannot know whether the value typed in is the approved one: whoever runs it copies it from the critic-review file, and a reader can compare the report with that file and the tag. Both are recorded in the critic-review file and in the tag `data-freeze-v1`, outside the files the manifest covers (GPT-6.2 re-review, finding 16).
   - Capability data is public, so this cannot hide the outcomes from anyone; it fixes the data before any result of the analysis is seen.
4. **Run.** Only then is the registered analysis script run for its results, unchanged.
   - The report gives the Python, NumPy and SciPy versions used and compares them with those recorded at the freeze. A difference is reported, and does not stop the analysis (fifth GPT-6.2 re-review of v0.8, finding 6).
5. **Report.** All developers' results are reported, whatever their direction.

---

## 6. Analysis plan

### 6.1 H1: the registered procedure

**Windows.** Yearly boundaries are at L + 12, 24, 36, 48 and 60 months. Window w runs from boundary w to boundary w + 1 (w = 1 … 4). A model released exactly on a boundary belongs to the window that starts there.

**For each developer d and window w:**
- **r_{d,w}:** the least-squares slope of ln C against release date over the developer's frontier models released in the window, with **an intercept for each suite version** present (section 3.1).
  - Needs **at least three** models and at least one residual degree of freedom (so four models if the window spans two versions); otherwise the window is dropped.
- **ΔZ_{d,w} = Z(end) − Z(start)**, with Z = ln(1/(1 − S)) from the S measurements at the two boundaries.
- **Δln K_{d,w}:** the change in ln K between the two boundaries.
- **S cap:** a window whose measured S exceeds 0.95 at either boundary is dropped, because the model form does not hold near full automation.
  - A window that also lacks S or K at a boundary is counted as missing, not as above the cap (as the script always did; code audit of v0.8, part C, defect 2).
  - The share of windows dropped this way is reported. Its denominator is the windows with a computable slope, in the analysis script and the simulation alike (GPT-6.2 re-review, finding 10). *Known discrepancy (second GPT-6.2 re-review of v0.8, simulation section 5): the frozen simulator counts a window with a missing S figure as above the cap, while the analysis script counts it as missing. Decisions and estimates are unaffected, and no published share is affected: the share is published only for noise-free populations, which have no missing S.* *Second known discrepancy (found by the author while extending the parity test): the frozen simulator does not apply validity check 5 of section 3.4 (at least four consecutive yearly figures), which drops a developer's whole S series. A series that fails it has at most two windows with both S figures, so the developer fails the gate of three windows in either script, and no decision or estimate can differ: re-running the three lock rows with unpublished S figures (H1-25, H1-26, HO-3) with the lock seeds, with the check applied, gives exactly the published counts ([`diag_v08_consecutive`](../02-model/dev_v08/diag_v08_consecutive.log)). Only the exclusion counts differ. *This is equivalence of decisions under the current gate, not of procedures: under another gate the check could matter (third re-review of v0.8, finding 5), so any later simulator must apply it (section 6.6).* The parity test now computes the expected counts of both scripts from the simulated figures and checks them in every replication (0 mismatches; 559 windows kept by the simulator only).* *Third known discrepancy (since 2026-12-23): the simulator solves H1 with inv(X′X) and checks only the rank, while the analysis script uses the solver and the conditioning limit below; no decision differs in the simulated designs.* *Release dates: the simulator uses continuous release times; the data files, and so the analysis script, use whole days. The lock grid's rates are for continuous times; the parity test shows that the two scripts agree given the same rounded dates. How much this matters was measured after the third re-review of v0.8 (finding 6; post hoc; [`diag_v08_dates`](../02-model/dev_v08/diag_v08_dates.log)): all 78 lock rows, with the lock seeds, each run analysed with continuous times and again with whole days.*
    - ***Calendar dates*** *(a release is recorded on the day it falls in, so it stays in its window; this is what a published date records). Of 15,753 H1 runs "supported" with continuous times, 223 (1.4%) become "inconclusive", and 206 become "supported" that were not: 15,736 in all. These totals pool all 41 H1 rows; the five reported selective-attribution rows supply 4,921 of the 15,753. Q1 decisions change in 199 of 185,000 runs (0.1%), never from "supported" to "contradicted" or back. The largest change in a full-size H1 rate is 0.03 percentage points.*
    - ***Nearest day*** *(the parity test's conversion, which can move a release into the next window; the earlier figure of 8 in 198 came from it). 895 (5.7%) are lost and 763 gained.*
    - *No tested rate is above its limit under either convention. The H1 rates have the grid's size (except HO7-3, stopped at 100,000 runs); the Q1 rows had only 5,000 runs each. The runs reuse the lock grid's draws, so this shows that dates do not change its verdict; it is not a second, independent validation. A published date can also be a day off (time zones), which this does not cover. Any later grid must use calendar dates (section 6.6). The observer accepted this check in place of a separate calendar-based validation run for v0.8 (2026-12-23).*
    - *The same runs check the screen of the bias diagnostic (finding 2). That diagnostic used nearest-day dates, and on these lock rows such a screen would miss 188 of 15,621 "supported" runs, about 1.2% (157 of the 15,590 with a continuous lower bound, at or below 0.3, and 31 with none, not identifiable in continuous time). So its support rates are probably slightly low. This is indicative: the diagnostic's own rows and seeds were not rerun without the screen. With calendar dates the screen would miss none on these rows (lowest continuous lower bound 0.313).*

**Gate.**
- A developer **qualifies** if it has at least **three** eligible windows. Only qualifying developers are used.
- At least **three** must qualify; otherwise H1 is **"not identifiable"**.
- *v0.4 required two, but with two developers and four windows the regression below has at most one residual degree of freedom, so it could never be estimated (GPT-6.2 finding 8; Fable finding 5).*
- The causes of non-identification (gate, degrees of freedom, or an almost collinear design with its condition number) are reported separately.

**Regression.**

```
r_{d,w} = a_d + γ_w + β · ΔZ_{d,w} + κ · Δln K_{d,w} + e_{d,w}
```

- Ordinary least squares with developer fixed effects (a_d) and window fixed effects (γ_w, one per year of the study).
- **95% interval (v0.6): the wider of two intervals.**
  - The classical interval: t distribution, n − p degrees of freedom.
  - The interval **clustered by developer**: the sandwich estimator with the CR1 small-sample factor G/(G − 1)·(n − 1)/(n − p), where G is the number of developers, and a t distribution with G − 1 degrees of freedom.
  - *Why:* errors within a developer are correlated (adjacent windows share an S measurement; growth persists), and the classical interval ignores this. In the development runs, with industry shocks and very precise data from 20 developers, it gave 3.5% false "supported" against a nominal 2.5%; the clustered one gave 2.4% (02-model/dev/diag_h1_se.log).
  - With three developers the clustered interval has only two degrees of freedom and its standard error is itself unreliable: it gave 4.3% there. Taking the wider of the two keeps the classical interval in that case.
  - This rule was chosen after the v0.5 lock grid failed in row H1-5, and is disclosed as such.
- **If n − p < 2, or the design matrix is rank-deficient or almost so, H1 is "not identifiable".** "Almost" means a condition number above 10⁸ after dividing each column by its length (observer's decision, 2026-12-23; fourth GPT-6.2 re-review of v0.8, finding 4).
  - The regression is solved by a singular value decomposition of the scaled design. Until this change it used inv(X′X), as the frozen simulator does. On designs made almost collinear on purpose, that gave bounds that were badly wrong in either direction, while the rank check still passed ([`diag_v08_numerics`](../02-model/dev_v08/diag_v08_numerics.log)).
  - *The registered H1 procedure therefore changed after the lock grid.* **A bridging check on the grid's own H1 rows and seeds** ([results](../02-model/bridge_h1_v08_results.md), [rule](../02-model/BRIDGE_H1_v0.8.md); fifth GPT-6.2 re-review of v0.8, finding 1) finds the same outcome in all 1,620,000 replications, every tested rate within its limit, and a largest scaled condition number of 895. It shows agreement on those data; it is not new evidence of the error rates, and it is not a new grid, which the earlier grids required after any change. **The observer therefore decided on a new H1 grid (2026-12-23); that procedure passes it** (v0.8.1, section 6.6). The solver was corrected once more after that, and the procedure described here passes the v0.8.3 grid (points below). *Before that, in 14,789 simulated designs from the 41 H1 lock rows, none reaches the limit (the largest condition number is 145; 185 in the 36,891 designs of the earlier check), no decision differs, and the lower bound differs by at most 5 × 10⁻¹¹ ([`diag_v08_solver`](../02-model/dev_v08/diag_v08_solver.log)).* (Two earlier statements here were wrong. One said that the limit, not the solver, is the main protection; in fact the solver of that time lost accuracy below the limit. The other said that just below the limit the bound is within 1% of the exact one; that was one design family. See the point on accuracy below.)
  - **The clustered variance is summed from one score per developer** (its weights times its residuals), on the scaled columns, whose lengths are divided out last. Observer's decision, 2026-12-24, because of the next point. The formula, the limit of 10⁸ and the decision rule are the same. Against the same 60-digit arithmetic and the same designs, the largest error of the lower bound at 0.99 × 10⁸ is now below 0.00001% of the half-width, no decision is wrong, and the author's criterion is met for the designs tested, at every condition number tried below the limit; that is not an error bound for every possible design (seventh re-review, finding 5) ([log](../02-model/dev_v08/diag_v08_near_collinear_fixed.log)). A rule test compares the interval with exact rational arithmetic. H1 passes a new lock grid with this calculation (v0.8.3, section 6.6).
  - **How accurate the bound was before that correction (sixth GPT-6.2 re-review of v0.8, finding 2; post hoc; [`diag_v08_near_collinear`](../02-model/dev_v08/diag_v08_near_collinear.log)).** Compared with 60-digit arithmetic on designs from five families of near collinearity, with 4, 10 and 20 developers: 60 per condition number, then 600 more at 10⁷, 3 × 10⁷ and 0.99 × 10⁸, added after the first result was known. The figures are the largest seen, not bounds:
    - up to a condition number of 10⁷, the lower bound was within 0.1% of the interval's half-width of the exact one;
    - **between 10⁷ and the limit it could be off by much more:** at 0.99 × 10⁸ by more than 1% of the half-width in 11% of the 600 designs and by up to 12%, in either direction; at 1.01 × 10⁸, just above the limit, by up to 27%. The author's criterion (1%, and no wrong decision, in every design below the limit) was **not met**. The script states it as fixed before the run, but script and log were committed together, so the git history does not show that order;
    - the cause was rounding in the clustered variance, which grew with the square of the condition number. The coefficient and the classical interval were accurate to about 10⁻⁸;
    - with exact bounds placed 5% of a half-width from 0.5, 2 of the 600 designs at 0.99 × 10⁸ got a wrong decision; none did at 3 × 10⁷ or below;
    - designs at 0.99 × 10⁸ are accepted and those at 1.01 × 10⁸ refused, as exact arithmetic says. At 10⁹ and above, bounds and decisions were often wrong. The limit stays, although the corrected calculation is accurate there too.
    
    No simulated design came near this range: the largest condition number is 2,070 in the v0.8.1 grid and 1,046 in the v0.8.3 grid. The report prints the number for the real design.
  - In exact arithmetic the scaled condition number does not depend on the units of the columns. In the code this holds only while the lengths and the results are representable numbers. In the design of the rule test, multiplying a column by 10⁻³⁰⁰, 10⁻¹⁶⁰, 10¹⁶⁰ or 10³⁰⁷ only rescales the interval; in a separate check, 10³⁰⁸ failed. Before the correction above, 10⁻¹⁶⁰ already gave an infinite variance (fifth GPT-6.2 re-review of v0.8, finding 5; sixth, finding 3). The registered columns are changes in Z and in ln K and indicators, with values nowhere near these.
  - The same solver and limit apply to the bias analysis, to the per-developer slopes and to sensitivity analyses 3 and 5.

**Reliability of ΔZ: reported, not used.**
- The reliability R of measured ΔZ is computed as in v0.4 and **reported descriptively**:
  - SE(Z) = SE(S)/(1 − S);
  - shared boundaries give consecutive windows negatively correlated errors;
  - R = 1 − noise variance / residual variance of ΔZ.
- R is reported only for a design that H1 accepts, by its conditioning limit and by its rule on degrees of freedom (n − p ≥ 2), and is computed with the same scaling; otherwise it is given as unavailable (fifth GPT-6.2 re-review of v0.8, finding 3; sixth, finding 4).
- R can be negative: the assumed noise is then larger than the variation observed. Either the noise model does not fit the data, or it is chance: R is an estimate from few windows. It does not show which, and it is not a negative share of true variation (sixth GPT-6.2 re-review of v0.8, finding 7; seventh, finding 7).
- It no longer decides any outcome. In v0.4 it decided whether H1 was identifiable and set the threshold for "contradicted"; that rule was invalid (section 2).
- R can misstate the noise:
  - reported standard errors understate true error (section 3.2), so R overstates reliability;
  - errors that persist across periods can bias R either way: for errors with correlation ρ, the error in a difference has variance 2σ²(1 − ρ), so positive persistence makes ΔZ more reliable than assumed and negative correlation less (GPT-6.2 re-review of v0.7, finding 10);
  - SE(S)/(1 − S) is a poor approximation as S nears 1 (GPT-6.2 re-review, finding 7).
- Systematic attribution bias (crediting AI after good years) is not noise, and R cannot detect it (section 7.1).
- **The error covariance behind R is assumed, not estimated** (third GPT-6.2 re-review of v0.8, finding 12). R uses the reported standard errors and assumes that errors at different boundaries are independent. Reported standard errors cannot show whether that holds: a developer that uses one attribution method, or one reporting practice, every year may have persistent errors. So R may not be the actual random-error precision of ΔZ either. The report says this next to R. R stays descriptive; no rule based on it may be added without a new validation. No covariance sensitivity analysis is registered (observer's decision, 2026-12-23).
- **Other assumptions behind R** (fourth GPT-6.2 re-review of v0.8, finding 11). SE(Z) is a first-order approximation. The residual variance of ΔZ is what is left after Δln K and the fixed effects, themselves estimated from few windows. R describes only the windows that remain after the S cap and after missing S figures are dropped.
- **R is a precision figure, conditional on the random-error model above, not a validity figure** (GPT-6.2 re-review of v0.8, finding 9). If measured Z = true Z + b + u, with b a systematic attribution error and u random error, reported uncertainty can at best describe u. A highly reproducible attribution method can give a high R and a biased β̂. The report states this next to R.

**Measurement error still biases β.**
- Random error in S or in compute biases it. With one mismeasured regressor and classical error, the bias is towards zero, and in the simulations error in S moved the median estimate that way. That is not a general result: with several regressors, error in compute as well, or errors correlated with each other or with growth, the bias can go either way (fourth GPT-6.2 re-review of v0.8, finding 10).
- Selective attribution of credit to AI after good years biases it upwards.
- **Compute error with correlated adoption and compute growth (v0.7; GPT-6.2 re-review of v0.6, finding 1).** If the rise in Z and compute growth move together, error in ln K leaves part of compute's effect to ΔZ. The lock grid tests it in rows H1-17 to H1-24. In H1-17 to H1-20 the correlation is between developers' averages, which the developer fixed effects absorb. In H1-21 to H1-24 it is between year-to-year deviations within developers. In development these moved the estimate down, not up, in this model (`02-model/dev_v07/diag_v07_rho.log`). The direction depends on the model and is not a general result.
- The lock grid tests the procedure against these (rows H1-7 to H1-9, H1-12, H1-17 to H1-24, v0.7's held-out row HO-1, now HO7-1, which adds selective attribution at the threshold; in v0.8 it is reported, not tested).
- **The procedure does not withstand selective attribution at the threshold.** v0.7's held-out row HO-1, now HO7-1 (selective attribution with industry shocks and developer shocks of 0.2, true β = 0.5, very precise data, 20 developers) gives a false "supported" in 4.1% of all runs and 4.7% of identifiable runs, against a pass limit of about 2.8%. Row H1-12 had tested selective attribution only at β ≈ 0, where it passes (0.9%). The v0.7 grid did not show which part of the combination drives the excess (section 6.6); the v0.8 diagnostics below did. In the v0.8 grid the row gives 4.2% / 4.8%. Measured reliability of S does not screen this out (section 7.1).

**H1's registered assumption (v0.8; observer's decision).** H1's error control holds only if the error in measured S does not follow capability growth. The v0.8 development diagnostics ([`02-model/dev_v08/`](../02-model/dev_v08/), post hoc, development seeds only) located the v0.7 failure (HO-1):
- without selective attribution, that row's shocks give 1.6% false "supported", within the limit; the failure needs developer shocks **and** an S error that follows growth;
- the effect is not monotone in the error's size: it peaks at a quarter of the row's strength (7%), so the row understated the exposure;
- a growth-following error with a standard deviation of 0.2 points of S, within developer and window, gives 2.4% (limit 2.8%); 0.5 points gives 3.5%. The true yearly change in S has a standard deviation of about 8 points.

No data rule can show that such an error is absent. The attribution rule of section 3.2 makes it less likely. **A "supported" result therefore means: a positive association above the threshold, valid if developers' S errors do not follow their capability growth.** Its error rate of 2.5% is nominal: it was measured in the simulated scenarios only (section 6.3). The lock grid runs selective-attribution rows and reports them; they are not tested (rows H1-12, HO7-1, H1-R1 to H1-R3). Since the GPT-6.2 re-review of v0.8 (finding 1; observer's decision, 2026-12-22) the outcome carries the condition in its name: **"supported under H1's attribution assumption"** (section 6.3).

**Registered bias analysis for selective attribution: a residual-direction perturbation (v0.8, after the re-review; observer's decision; wording tightened after the second re-review of v0.8, findings 1–4).** Whenever H1's lower bound is above 0.5, the report gives the first tipping point found: how large a growth-following error in measured ΔZ would have to be to bring the lower bound down to 0.5.
- **The model of the error.** Measured ΔZ = true ΔZ + k·e, where e is the residual of the H1 regression: each developer-window's growth not explained by ΔZ, compute and the fixed effects. This is the form of GPT's derivation (an error proportional to the outcome's error term, which adds k·Var(e) to the covariance).
- **The calculation.** The regression is re-run with ΔZ − k·e and the same wider-of interval. k* is the first k found at which the lower bound is at most 0.5 (a scan of k from 10⁻⁴ to 100 on a geometric grid, refined by bisection). The coefficient has a single minimum in k, but the lower bound also depends on two standard errors and on which is wider, so the scan does not prove that no smaller crossing exists between grid points. Because e is orthogonal to every regressor, the coefficient at k is (β̂·X'X − k·e'e)/(X'X + k²·e'e), X being ΔZ net of the other regressors; a unit test checks this.
- **What is reported.** k*, and the standard deviation over windows of the implied error in units of Z (the primary quantity) and, as a first-order, window-level equivalent, in points of S (k*·e times 1 − S, S taken at the window's mean Z, times 100: 1 − S is then the geometric mean of 1 − S at the two boundaries, which is what the script always computed; the text said "at the window's mean S" until the code audit of v0.8, part C, defect 3; the exact change is (1 − S)(1 − e^−δ)). It is set next to the median reported standard error of ΔZ. *It is not on the scale of the development figures above (0.2 points of S gave 2.4% false "supported"): those were the standard deviation of an error added to S at each boundary, net of developer and boundary means, while this is the error in ΔZ in each window; the report does not compare them.*
- **What it is not.** It does not change the outcome and claims no error rate. e is the fitted residual of the measured regression, so this is a one-step sensitivity figure: it does not recover the true ΔZ, and it does not test whether such an error exists. Two limits matter most (second GPT-6.2 re-review of v0.8, findings 1 and 2):
  - e is orthogonal to the measured ΔZ, so the analysis cannot represent an attribution error already aligned with measured ΔZ, which is the error that matters most. If reported S follows growth closely, e is small and so is any tipping error.
  - It perturbs the ΔZ column freely. A real error comes from errors in the boundary S figures, shared by adjacent windows and bound by S's range and the 0.95 cap; the analysis does not respect these, so k* is not the amount a developer would have to misreport.
  
  So a small tipping error, of the order of the reported errors, means the "supported" is fragile to selective attribution; a large one does not show that it is robust.
- **How it behaves in simulation (development diagnostic, post hoc, after the second re-review of v0.8, finding 1; [`diag_v08_bias_analysis`](../02-model/dev_v08/diag_v08_bias_analysis.log)).** In runs that give "supported" (very precise data, 20 developers), the tipping error is as small without selective attribution as with it. Expressed as the ratio of its standard deviation in Z to the median reported standard error of ΔZ, the median is 0.39–0.44 without it (true β = 0.5), 0.39–0.46 with the weak forms of rows H1-R1 and H1-R2, and 0.35–0.47 with a true β of 0.7. The strong forms of rows H1-R3 and HO7-1 give *larger* ratios (medians 0.74 and 1.04): selective attribution makes the "supported" look less fragile, not more. In 77–100% of "supported" runs in every row the ratio is below 2. **So the figure does not detect selective attribution and does not separate a false "supported" from a true one.** The report prints this result, with the numbers, next to every tipping point, and says that a larger figure is not evidence of sounder attribution (third GPT-6.2 re-review of v0.8, finding 1). It is not a validity threshold. *The diagnostic's "supported" rates are screened estimates: only runs whose lower bound in the simulator was above 0.3 went through the full pipeline (finding 2). On the lock rows such a screen misses about 1.2% of "supported" runs, so the rates are probably slightly low (the paragraph on release dates above).* It stays registered as the observer decided, as a sensitivity figure only; the report's wording already claims no more. The observer decided to keep it on these terms (2026-12-23).

**Validity of the interval.** These intervals assume independent errors. That is doubtful:
- there are industry shocks, and the window fixed effects absorb only those shared by all developers in a year;
- adjacent ΔZ values share a measurement, so their errors are negatively correlated;
- growth is persistent within a developer.

A clustered interval alone is not reliable with three to ten developers, which is why the wider of the two is used. Neither covers shocks shared across developers within a year beyond what the window fixed effects absorb. So **the lock grid** tests the false-result rate of the whole procedure ([`02-model/LOCK_GRID_v0.8.md`](../02-model/LOCK_GRID_v0.8.md) for v0.8, committed alone in `3ee3e38`, after the critic's held-out rows and before the commit that froze the code, `e4044c8`; run once from that commit). The v0.7 grid ([`LOCK_GRID_v0.7.md`](../02-model/LOCK_GRID_v0.7.md)) was committed, with its rows, seeds and pass rule, in the same commit that froze the v0.7 code (`16fc553`), before the run. The simulator was changed in three commits: the procedure and the lock-grid driver in `d385802`, before the held-out rows existed; the yearly adoption–compute correlation and rows H1-21 to H1-24 in `8998233`; the held-out rows and the cap rule in `16fc553`. *(Corrected after the GPT-6.2 re-review of v0.7: an earlier version said the grid was fixed before the code was frozen.)* Section 6.6 gives the result.

### 6.2 Q1: the registered procedure

Q1 has its **own** sample. It does not depend on S or K data.

- **Data:** each developer's frontier models released in (L, L + 60 months].
- **Fit, for each developer:**

  ```
  ln C_i / b_v = a_{d,v} + s_{d,v} · (e^{g_d τ_i} − 1) / g_d
  ```

  - by least squares;
  - **b_v is the industry's average speed on suite version v** (v0.9; next point);
  - an intercept a_{d,v} **and a scale s_{d,v}** for each suite version v (section 3.1);
  - one g_d for the developer: the yearly rate at which its growth rate grows;
  - τ is the release time in years minus 2.5, for every developer.
- **The average speed b_v (v0.9; observer's decision, 2026-12-24).**
  - It is computed once, before any fit, from all developers that pass the conditions of the gate below that do not depend on the figures: after the version rule, at least six models, at least two residual degrees of freedom, and a version with three or more distinct release dates.
  - b_v = Σ (t − t̄)(ln C − mean ln C) / Σ (t − t̄)², summed over the models of these developers on version v; t̄ and mean ln C are each developer's own means on that version. Developers with fewer than two distinct release dates on v add nothing. It is called the industry's average speed for short; developers with more releases, or releases further apart, count more in it.
  - It is not computed again if a developer then fails the rest of the gate.
  - If any b_v is not positive, Q1 is "not identifiable", **for every developer**, even if only one of them used that version. A b_v that is positive but close to zero is accepted, and gives its version a very large weight. No minimum is set, because any would be arbitrary (*author's choice, approved by the observer, 2026-12-27*); every b_v is reported. In simulated rows with version changes, 29 of 75,368 runs lost Q1 this way ([results](../02-model/dev_v08/Q1_DRIFT_RESULTS.md)).
  - *Why:* a new benchmark version may stretch ln C. In the v0.8 fit, a version whose figures are multiplied by s counted s² times as much, but the target weighted all versions equally. The held-out row CH-8 failed because of it (section 6.6). Now multiplying or shifting all figures of one version changes nothing. With one version, g_d is exactly that of the v0.8 fit; only the rule for an average speed that is not positive is new there. The design was chosen by rules published before the comparison ([rules](../02-model/dev_v08/Q1_REDESIGN_RULES.md), [proposal](../02-model/Q1_REDESIGN_PROPOSAL.md)).
  - *Its known risk:* an error in b_v is shared by all developers, so the interval cannot see it. With measurement errors that are independent between models, that part is small: at most 10% of the variance of Q1's error in development runs of the lock grid's 59 rows ([results](../02-model/dev_v08/Q1_DRIFT_RESULTS.md)). A measurement error shared by all developers is another matter (section 6.6).
- **How g_d is found.**
  - For each g, the intercepts and scales are ordinary least squares.
  - g is searched on a grid from −3 to 3 in steps of 0.005.
  - The grid point with the smallest residual sum of squares is refined by a parabola through it and its two neighbours.
- **Units are developers.** A developer measured on several versions is one unit with one fit, not several (GPT-6.2 finding 6; Fable finding 7).
- **Short-lived suite versions are dropped (v0.8; observer's decision).** For each developer, a suite version is used only if the developer has at least **three** frontier models on it whose release dates span at least **0.75 years**; its other models are dropped before the fit. *Why:* in the v0.8 development diagnostics, with today's noise and versions replaced every six to twelve months, noisy figures on short versions biased g down by about 0.04, and the interval fell below the realised g in about 3% of runs. With the rule, the bias was gone where versions last 0.75 years or more. The span is measured on the developer's own release dates on that version, which is how "in use for 0.75 years" is made checkable (author's operational choice). The values were fixed before the rule was tested once on development seeds.
- **A version whose models share one release date** gets an intercept and no scale: its models count towards the gate below but say nothing about g. Only the report in the next point can meet such a version, because the rule above drops it from every other fit (fourth GPT-6.2 re-review of v0.8, finding 6).
- **What the rule drops is reported (v0.8, after the re-review; observer's decision; GPT-6.2 re-review of v0.8, finding 3).** Benchmarks may be replaced because progress was fast, so the dropped versions may not be a neutral sample. For each developer the report gives the models and versions dropped, the observed release-span coverage before and after the rule (the union of each version's span from first to last frontier release, among the models in the prepared data; it does not show that capability was observed throughout those years, or count models never published), and whether it would pass Q1's gate without the rule; in total, the share of frontier models dropped and the developers that lose qualification. Reported, not used in any decision.
- **Gate.** A developer qualifies if, after that:
  - it has at least **six** frontier models;
  - the fit has at least two residual degrees of freedom: n − (number of versions) − (number of versions with at least two distinct release dates) − 1 ≥ 2 (this said "at least two models" until the code audit of v0.8, part D; the two differ only for a version whose models share one date, which the point above already gives no scale);
  - at least one version has three or more distinct release dates, since curvature cannot be seen within a version otherwise;
  - the best g is not at the edge of the grid;
  - every fitted scale is positive. This is checked at the best grid point, which is at most half a grid step (0.0025) from the refined g (fourth GPT-6.2 re-review of v0.8, finding 5; in 213,239 simulated fits, checking at the refined g gave the same answer every time: [`diag_v08_numerics`](../02-model/dev_v08/diag_v08_numerics.log)).

  At least **three** developers must qualify; otherwise Q1 is **"not identifiable"**. The reason each developer fails is reported, and so is every b_v. Whether a developer would pass without the version rule is computed with the same steps, b_v included, with no version dropped for any developer.
- **Estimate:** g = the mean of g_d over qualifying developers. Its 95% interval is the t interval across developers, with D − 1 degrees of freedom.
- **How much shared drift would change the answer (v0.9; observer's decision, 2026-12-25; review of v0.9, finding 2).** Printed next to the Q1 result, unless Q1 is "not identifiable". It decides nothing.
  - An assumed benchmark error, the same for all developers, is taken out of the figures, and Q1 is run again on what is left. On each suite version the error grows from 0 at the first release used to its full size at the last.
  - Its size is a share of the industry's **measured** gain on the version: b_v times the version's length. Every version gets the same share. (Section 6.6 measures errors as a share f of the *true* gain; for a steady error f = share / (1 − share).)
  - Two shapes: steady (proportional to time) and speeding up (to time squared). Two directions: the benchmark overstates progress, or understates it.
  - For each of the four, the report gives the smallest share that changes Q1's outcome, in steps of 0.5% up to 50%, the outcome then, and the estimate if the share is 10%.
  - *What it is not:* an estimate of the error. A large share does not show that there is no error, and other shapes, or errors that differ between versions, are not tried. *The design of the figure (shapes, the same share on every version, the measured gain as the base, steps and the limit of 50%) is the author's choice, approved by the observer, 2026-12-27.*
- **With one suite version** the fit is ln C = a + b·(e^{gτ} − 1)/g: one intercept, one scale, one g. Dividing by b_v only rescales a and b. Sensitivity analysis 10 has one version per unit, so it uses no b_v.

**What the interval covers.**
- The estimand is the **realised** within-version g of these developers (section 2). The interval's width comes from how much the developers' fitted g differ. That includes real differences between them as well as error. With one suite version, the v0.7 lock grid finds it conservative: it misses the realised g on each side in 0–0.9% of runs. With suite changes it is close to nominal, at about 1.1–2.6% on each side in most rows, and above the pass limit in two rows where versions change every six to twelve months (Q1-15 and v0.7's HO-4: the interval falls below the realised g in 3.1% and 2.9% of runs; section 6.6). v0.8 drops short-lived versions, and in the v0.8 grid every such row passes, mainly because Q1 is then almost always "not identifiable"; with versions every 0.75 years or more, the misses are 1.1–2.5% on each side. **This does not hold when industry shocks meet benchmark versions of very different scale:** in the held-out row CH-8 the misses are 9.1% and 8.6% (v0.8.4, section 6.6). The v0.8 fit gave a version whose figures are multiplied by s a weight of s², while its target gave every version the same weight. **v0.9 removes this.** In development its misses in CH-8 are at most 1.2% on either side, and at most 2.64% in the 19 confirmation rows with about 15,000 or more gate-passing runs (up to 2.85% in the three rows that rarely pass the gate, in about 4,800 runs each). In its lock grid CH-8 gives 1.0% and 0.5%, and no row more than 2.62% on either side (v0.9, section 6.6).
- **It does not cover shocks shared by all developers**, because those are part of the estimand.
- **It does not cover measurement errors shared by all developers,** which are not part of the estimand. "95%" is the interval's nominal level. That it covers the realised g about that often was shown only for errors that are independent between models (section 6.6).
- *The Fable 5.2 review showed that, if the estimand were instead the rate of the industry's underlying process, shared shocks would make this interval invalid: about 27% false "supported" with ten developers (finding 1). The realised estimand (adopted in v0.5) avoids that. The lock grid tests it under industry shocks (rows Q1-5 to Q1-7, Q1-17, Q1-18, Q1-22, Q1-23, v0.7's HO-6 (now HO7-6), and in v0.8 the critic's HO-6). Q1-18, which combines industry shocks with suite changes, failed in v0.6 against the v0.6 target; in v0.7 and v0.8 it passes against the release-date target (section 6.6).*
- **It does not cover the difference between within-version and whole-period acceleration** (section 2). The lock grid reports, without testing, how often the interval misses the whole-period value. With industry shocks and suite changes the interval misses it far more often than nominal: in the v0.8 grid 9.5% and 9.8% in Q1-18, 15–23% in Q1-22 and Q1-23 (section 6.6).

### 6.3 Decision rules and smallest effects of interest

**H1**, for a 95% interval [lo, hi], applied in this order:

| Order | Outcome | Rule |
|---|---|---|
| 1 | **Not identifiable** | the gate fails, or the regression cannot be estimated |
| 2 | **Supported under H1's attribution assumption** | lo > 0.5 |
| 3 | **Inconclusive** | any other result, including an interval wholly below 0.5 |

*The H1 outcome in row 2 is coded "supported" in the scripts and the lock grid and is written "supported" for short elsewhere in this document. Its full name, used in every report, carries the condition of section 6.1 (since the GPT-6.2 re-review of v0.8, finding 1; observer's decision). The rule itself is unchanged.*

**Q1**, for a 95% interval [lo, hi]:

| Order | Outcome | Rule |
|---|---|---|
| 1 | **Not identifiable** | the gate fails |
| 2 | **Supported** | lo > 0.105 |
| 3 | **Contradicted** | hi < 0.105 |
| 4 | **Inconclusive** | any other result |

*Every Q1 outcome except "not identifiable" is reported with its assumption: "supported, assuming no shared benchmark drift", and likewise for "contradicted" and "inconclusive" (observer's decision, 2026-12-25; review of v0.9, finding 2). Shared drift is a benchmark error that grows or shrinks over time for all developers alike (section 6.6). The scripts and the lock grid code the outcomes without it, and so does the rest of this document, for short. The rule itself is unchanged.*

The outcomes of each question are mutually exclusive and cover every case. *v0.4's subtype "inconclusive: positive, size unresolved" is removed: it added a label without a decision.*

**What the outcomes test.**
- Each decisive outcome is a one-sided test at a **nominal** level of 2.5% against a **boundary null**:
  - H1 "supported" rejects β ≤ 0.5;
  - Q1 "supported" rejects g ≤ 0.105;
  - Q1 "contradicted" rejects g ≥ 0.105.
- When the true value is exactly at the threshold, a decisive outcome is an error. The lock grid counts it as a false result (GPT-6.2 re-review, finding 26).
- **The level is nominal** (critic's review of the final version, A7; approved by the observer, "Approve all eight", 2026-12-31). The error rates actually reached were measured in the registered simulated scenarios only. That S errors do not follow growth, or that the benchmark has no shared drift, is not enough by itself to guarantee this rate for real data.

**Smallest effect of interest for H1: β = 0.5.** Because of the window fixed effects, β compares developers in the same year (section 2).
- **Example.** Suppose that in some year one developer's S rises 10 points more than the other developers' S, around S = 50%. Its ΔZ then exceeds theirs by about 0.22. At β = 0.5, its capability grows faster than theirs that year by about 0.11 in ln C.
- At a 5-month doubling time (r ≈ 1.66), that makes its generation interval about 6% shorter than theirs, for that year.
- The size depends on where S is:

| One developer's S, over a year, against others' unchanged S | ΔZ difference | Faster growth at β = 0.5 | Interval shorter by (at r = 1.66) |
|---|---|---|---|
| 10% → 20% | 0.12 | 0.06 | 3.4% |
| 30% → 40% | 0.15 | 0.08 | 4.4% |
| 50% → 60% | 0.22 | 0.11 | 6.3% |
| 70% → 80% | 0.41 | 0.20 | 10.9% |
| 80% → 90% | 0.69 | 0.35 | 17.3% |

**Why this threshold.** It is a judgement.
- **What it means.** A developer that automates its research faster than its competitors should, under ISH, pull ahead of them in the years it does so. An association below 0.5 would mean that even a lead of 10 points a year in S, around the middle of its range, shortens that developer's generation interval by less than about 6% relative to its competitors.
- **What β does not measure.** A rise in S shared by the whole industry is not measured by β at all. Q1 is the only test of an industry-wide speed-up.
- **How it maps to λ.**
  - In the simulation's main scenario, β = 0.5 corresponds to λ ≈ 0.70. That is more than twice the median (0.3) of Davidson & Houlden's range for the corresponding exponent (the mapping is the author's interpretation).
  - Without window fixed effects, the same λ gives a much larger β. At λ = 0.3 it is 0.35 against 0.17 (power_results.md, true-estimand table), so 0.5 corresponded to λ ≈ 0.41 (reproduced in the Fable 5.2 review, E3). The threshold therefore asks for a stronger mechanism than it did before window fixed effects entered.
- **Why it was kept.** The author kept it after this was known, and the observer directed that it be kept (logs/human-interventions.md). It is set on the association, not on λ.

**Smallest effect of interest for Q1: g = 0.105 a year.** This is also a judgement.
- **What it means.** At g = 0.105 ≈ ln(1/0.9), generation intervals shorten by about 10% each year, and the growth rate at the end of the study is e^{0.525} ≈ 1.7 times the rate at the start. *(Unchanged from v0.5. There it held only near the midpoint, because v0.5 measured 2c/b from a quadratic.)*
- **Why this size.** ISH claims that generation intervals shrink. A smaller speed-up would leave the doubling time at the end of five years less than about 40% shorter than at the start. The author judges that too slow to count as the shrinking ISH describes within this period. It would be consistent with ordinary growth in investment.
- **"Contradicted" does not mean no speed-up.** It means a speed-up smaller than this. In the simulation, λ = 0.3 gives g ≈ 0.05, a real but slower speed-up, which this rule classes as "contradicted".

### 6.4 Timing (no optional stopping)

| Date | Action | Can it end the study? |
|---|---|---|
| L + 12 and L + 24 months | Data audit: which series exist and pass the validity check. No estimates. | No |
| L + 36 months | Data report: what has been collected. **No estimates of β or g.** | No |
| L + 66 months | Data freeze and critic review (section 5.3), covering periods to L + 60. The six months allow for publication lags. | No |
| **After the freeze** | **The single confirmatory analysis of H1 and Q1.** | Yes |

### 6.5 Sensitivity analyses

These are reported alongside the primary results. They do not change them.

1. **Without window fixed effects**, for comparison.
2. **Adding Δln H**, with its coefficient estimated separately. H is staff headcount, not the model's human labour (section 3.3). So a difference from β may come from the proxy, and it is reported without being read as evidence for or against the form L = H/(1−S).
3. **Level form for φ ≥ 1:** ln r_{d,w} = a + (φ−1)·ln C̄_{d,w} + λ·Z̄_{d,w} + μ·ln K̄_{d,w}, using window averages.
   - Only windows with r > 0 whose models are all on one suite version are used, since levels of ln C differ between versions.
   - Each developer-version gets its own fixed effect. The gate is the usual one: at least three such windows per developer, on any version, and three developers (code audit of v0.8, part E, defect 1: the script asked for three windows on one version).
4. **Leaving out each developer in turn.** One robustness check, not a correction for vendor bias.
5. **Results for each developer separately,** where there are enough windows. A regression on ΔZ and Δln K needs at least five windows; with four yearly windows it is never estimable, so in practice each developer's windows are listed descriptively.
   - **The per-developer table (after the second GPT-6.2 re-review of v0.8; promised in the response to the v0.7 re-review, finding 9).** The report has a table "H1 by developer", one row per developer with frontier models: windows with a slope; windows dropped because S or K is missing and because of the S cap; eligible windows (left before the developer gate); whether the developer is in the H1 gate; windows in the H1 regression (none for a developer outside the gate; until the third re-review of v0.8, finding 8, the table called the eligible windows "used"); the source tags of the S figures at the boundaries its eligible windows span; and **its own signed slope with a 95% interval**. The slope comes from one pooled regression with a ΔZ column for each gated developer and the H1 model's other terms (Δln K, developer and window fixed effects), so shocks common to all developers are removed, unlike sensitivity 5; the interval is classical, from the pooled residual variance (a cluster-robust one is not possible for one developer). **It is model-based: it assumes independent errors with one variance for all developers, the assumption the primary H1 interval was built to avoid. Its coverage has not been validated and may be below 95%, and the table must not be used to rank developers or to call one more supportive of ISH than another** (third re-review of v0.8, finding 7; stated in the report). With D gated developers the design has 2D + 4 coefficients, so it needs at least 2D + 5 windows (five developers with three windows each are enough; three or four are not unless some have four windows); when it is not estimable the table says so. Descriptive only: no decision uses it, and the slopes of single developers are imprecise (`per_developer_table`, unit test with a hand-computed fit).
6. **Independent sources only:** [I] alone, and [I] with [D-A], reported separately.
7. **The secondary capability series** (section 3.1), for the developers of section 5.2. The ECI for its own developers is reported separately (section 4.2).
8. **Lagged ΔZ** (previous window): window w uses Z at boundaries w − 1 and w, so window 1 is dropped (no S measurement at L); the S cap applies to the boundaries used.
9. **Revised figures** instead of first-published ones (section 5.1); **9b** the same for the ECI's final snapshot.
10. **Each suite version as a separate unit** (new in v0.5). Each developer-version gets its own window slopes, its own fixed effect and its own Q1 fit. For H1 this tests the equal-scale assumption of section 3.1; the gates still count distinct developers. *As the script does it (written down and approved by the observer, 2026-12-31):* H1's clustered interval treats each developer-version as a cluster of its own here, so errors shared by two versions of one developer are not covered.
11. **With entrants** (new in v0.5). Adds organisations whose models entered the top ten after L (section 5.2).
12. **Q1 with equal scale** (new in v0.6). The v0.6 fit with an intercept per version but **one scale** shared by all versions, and no division by b_v (equal scale is what it assumes), so curvature across versions counts. This was v0.5's assumption. Its result holds only if every version measures changes in ln C on the same scale, which the data cannot check (section 3.1). It is reported as conditional on that assumption, never in place of the primary Q1 result.
13. **Without METR's horizons on combined suites** (new, 2026-12-29; approved by the observer, "Approve and fix"). H1 and Q1 without the figures on versions marked as combined (section 3.1). A model that also has a figure on an older version falls back to that one. What the left-out records say about dates still counts. The list of developers fixed at L stays the same, also for one that is on it only because of such a figure: the analysis leaves out measurements and does not undo the choice of developers. It decides nothing.

### 6.6 What the simulation shows

The primary H1 and Q1 calculations above are simulated in [`02-model/power_simulation.py`](../02-model/power_simulation.py) ([v0.8 results](../02-model/power_results_v0.8.md); [v0.7 results](../02-model/power_results_v0.7.md); [v0.6 results](../02-model/power_results_v0.6.md) and [v0.5 results](../02-model/power_results.md), kept unchanged; [model page](../02-model/README.md), section 5).

*Row names: in v0.8, HO-1 to HO-6 are the critic's held-out rows. The v0.7 held-out rows are HO7-1 to HO7-6; where text about v0.7 below says HO-n, it means v0.7's row, now HO7-n.*

**The v0.8 lock grid.** It was fixed in [`LOCK_GRID_v0.8.md`](../02-model/LOCK_GRID_v0.8.md), committed alone (`3ee3e38`) after the critic's held-out rows (`1734d62`) and before the commit that froze the code (`e4044c8`), with seed 20291223 + i. Its content:
- every v0.7 row, as a regression row; the v0.7 held-out rows are renamed HO7-1 to HO7-6 and are no longer held out;
- 16 author rows for the options added after the re-review of v0.7: missing S figures (at random and after slow years), persistent S error, capability-dependent release timing, missed and figure-dependent designations, and frequent suite changes with the Q1 version rule (H1-25 to H1-32, Q1-24 to Q1-31);
- reported rows, not tested, for selective attribution: H1-12, HO7-1 and H1-R1 to H1-R3;
- six held-out rows written by the critic from the brief in [`HELDOUT_BRIEF_v0.8.md`](../02-model/HELDOUT_BRIEF_v0.8.md), committed verbatim before the grid.

**Pass rule (v0.8).** Every tested rate passes if its count is at most the 99.9% quantile of Binomial(n, 0.025), at whatever denominator n it reaches. A rate whose n is below 25,000 is labelled "tested at reduced power", with its power against a true 3%. A rate with n = 0 is **"not assessable"**: no run reached the analysis, so the run says nothing about it. **The lock condition is met only if no tested rate is not assessable** (observer's decision, 2026-12-22, after the second GPT-6.2 re-review of v0.8, finding 6; it replaces the earlier rule, under which such a rate passed). *The frozen v0.8 simulator still implements the earlier rule. The change does not alter the v0.8 verdict: no tested rate had n = 0, as the author's count and the critic's independent audit of the results file both found. Any later lock grid must implement the new rule in its code.* In the development check of the stopping rule ([`diag_v08_stop`](../02-model/dev_v08/diag_v08_stop.log)), the chance of a false failure at a true 2.5% was 0.085–0.104% at every identification rate from 1% to 100%, for both kinds of rate. *The 0.1% bound is exact only at a fixed n; under the stopping rule this simulation estimates it, so the per-rate figure, and the grid-wide bound built on it, are approximate (finding 6).* Power against 3% for a conditional rate is 96–97% down to 7% identification, 61% at 3% and 13% at 1%.

**v0.8 lock grid: the lock condition is met, for the procedure frozen in `e4044c8`.** The v0.8.3 grid for H1 and the v0.8.2 grid for Q1, both below, now take its place.
- **The run.** Once, from the freeze commit `e4044c8`, on 2026-12-21 (17:17–18:38 UTC), with no confirmation stage ([results](../02-model/power_results_v0.8.md), committed unedited in `8074bcb`; console log [`lock_v08_run.log`](../02-model/lock_v08_run.log)).
- **The registered acceptance condition is met: every one of the 73 tested rows passes, at all 220 tested rates.** How strong that evidence is, is a separate question (fourth GPT-6.2 re-review of v0.8, finding 9): it is strong for the 211 full-size rates under the simulated models, weak for the 9 at reduced power, and says nothing about conditions outside those models. Of the 220, 211 were tested at full size (n ≥ 25,000) and 9, in five rows, at reduced power (power against 3% of 1–12%, below); none had n = 0. The five selective-attribution rows are reported, not tested, and three of them are above the limit (below). *(Breakdown added after the GPT-6.2 re-review of v0.8, finding 5: the count alone describes the registered rule, not the strength of the validation.)* Under the union bound in the grid file, a procedure whose rates were all exactly 2.5% would have failed somewhere with probability up to about 22%; the bound is approximate, because the per-rate 0.1% is estimated under the stopping rule (at up to 0.104%, which would give 22.9%).
- **The H1 threshold rows are approximately boundary-calibrated** (second GPT-6.2 re-review of v0.8, finding 7). λ is set where the noise-free β of one population of 20,000 developers (seed 1) is 0.5; on five such populations β at that λ is 0.4987–0.5086 (standard deviation about 0.005; results file). So the true β in those rows may differ from 0.5 by about that much, in either direction, which the false-"supported" rates do not include. *Two post-hoc checks:*
  - ***Local sensitivity*** *([`diag_v08_calibration`](../02-model/dev_v08/diag_v08_calibration.log)), for two of the grid's 15 H1 threshold processes. The estimated population mean of β at the grid's λ, over 20 populations, is 0.504 (standard error 0.001) for the main model and 0.512 (0.002) for H1-13's. Moving the target β by 0.005 around the seed-1 calibration moves the support rate by about 0.03–0.06 percentage points. This is sensitivity around the original calibration, not a corrected one, and above β = 0.5 a "supported" is not false; the log's label "false 'supported'" is wrong there (third re-review of v0.8, findings 3 and 4).*
  - ***Recalibration*** *([`diag_v08_recalibration`](../02-model/dev_v08/diag_v08_recalibration.log)), for all 15 processes. At the grid's λ the estimated mean β is 0.491–0.514, and below 0.5 in seven of them. So an earlier statement here, that the published rates slightly overstate the error at 0.5, was wrong in general: it held for the two models examined. λ was then reset so that the mean over 20 populations is 0.5, and every H1 threshold row was rerun with new seeds under the grid's stopping and pass rules (at most 100,000 runs). All 36 tested rows pass; the highest full-size rate is 1.83% (HO7-2; 1.88% in the same row in the lock run, limit about 2.8%). HO7-3's conditional rate again has almost no power (785 identifiable runs). On 20 further populations the mean β at the new λ is 0.4985–0.509, so the recalibrated rows are not exactly at the boundary. These are estimates with sampling error (for HO-2, 0.5089 with standard error 0.0021), not a guaranteed tolerance (fourth GPT-6.2 re-review of v0.8, finding 7). The script uses the grid's original evaluator, in which a rate with no runs would pass; here no denominator was 0, the smallest being 785 (finding 8). The reported rows HO7-1, H1-R2 and H1-R3 remain above the limit (3.9–4.5%, 3.3% and 6.7–6.8%).*
- **The held-out rows (HO-1 to HO-6, written by GPT-6.2) all pass**, with false-result rates of 0.0–1.5%:
  - H1: HO-1 0.15%, HO-2 1.1%, HO-3 1.1% false "supported";
  - Q1: HO-5 at most 1.5% on any rate; HO-4 and HO-6 had no false result and no miss of the realised g in 25,000 runs. In HO-6 (industry shocks) Q1 decides in two-thirds of runs (32.8% "supported", 34.8% "contradicted"), always correctly against the realised g of those runs: the shared shocks move the realised g itself away from 0.105. Zero misses are not surprising: the interval's width comes from differences between developers, which is conservative when the developers share most of their shocks (Q1-6 to Q1-8 miss in 0.06–0.14% of runs).
- **The held-out pass is a weak test of the known weak spots.** None of the six critic rows has suite versions shorter than a year, and none has selective attribution; three gave 0.0–0.15%. They probed other conditions (adoption–compute correlation, persistent and missing S, release timing, designation), and the procedure withstood those. **The held-out rows are a limited external stress test, not independent validation** (GPT-6.2 re-review of v0.8, finding 7): another vendor's model may share the author's assumptions and blind spots.
- **The 16 v0.8 author rows all pass:** H1-25 to H1-32 at 1.0–1.6% false "supported"; Q1-24 to Q1-31 at 0.1–2.5% on any rate. The highest full-size rates in the grid are in Q1 rows with suite changes: Q1-28 (release timing with scale turnover) 2.55% and Q1-26 2.52%, near the nominal 2.5% and within the limit (about 2.8%).
- **Five rows were tested at reduced power.** The grid named three of them before the run (Q1-15, Q1-24, HO7-4); HO7-6 (same 0.5–1 year gap, offset turnover) and HO7-3 (an H1 row identifiable in under 1% of runs) were not named, an omission recorded as an erratum in the grid file after the run. HO7-6 passed v0.7 at full size; here its conditional rates have 12% power. Their rates over all runs are tested at full size; their rates over gate-passing or identifiable runs are not:

| Row | Runs reaching the analysis | Largest conditional rate | Power against 3% |
|---|---|---|---|
| Q1-15 (failed in v0.7) | 494 of 400,000 | 2.23% | 1% |
| Q1-24 | 3,199 of 400,000 | 2.41% | 8% |
| HO7-3 | 3,299 of 400,000 | 1.55% | 10% |
| HO7-4 (failed in v0.7 as HO-4) | 3,267 of 400,000 | 2.63% | 9% |
| HO7-6 | 3,701 of 400,000 | 1.38% | 12% |

- **What any later lock grid must do** (done for H1 in the v0.8.1 and v0.8.3 grids and for Q1 in the v0.8.2 grid, all below). The frozen v0.8 simulator is a historical record, not a reusable implementation of the current protocol. A later simulator and its lock evaluator must, in code (third re-review of v0.8, findings 3, 5, 6 and 11):
  - label a tested rate with n = 0 "not assessable" and block the lock, with an executable test of that case;
  - apply validity check 5 of section 3.4;
  - count a window with a missing S figure as missing, not as above the cap;
  - use calendar release dates;
  - solve H1 with the stable solver and apply the conditioning limit of section 6.1;
  - set the threshold λ from many populations, and report the uncertainty of the true β;
  - fail a rate with no runs in its own code (fourth GPT-6.2 re-review of v0.8, finding 8).
- **The two v0.7 Q1 failures pass because Q1 now declines to answer**, as the grid said in advance for them: with suite versions every six to twelve months, Q1 is "not identifiable" in 99.2–99.9% of runs. These rows do not show that Q1's interval became accurate in those conditions. **They are a feasibility result:** with suite versions that short, Q1 has essentially no ability to answer (GPT-6.2 re-review of v0.8, finding 2). Their rates over all runs (8 rates in the four Q1 rows of the table above, tested at full size) are low mainly because Q1 almost never decides; the same holds for H1 in HO7-3.
- **Selective attribution still breaks H1 at the threshold.** The reported rows (outside H1's registered assumption, not tested) give false "supported" in:
  - H1-12 (β ≈ 0): 0.9%;
  - H1-R1 (×0.02 strength): 2.2%;
  - H1-R2 (×0.05): 3.3%, above the limit;
  - H1-R3 (×0.25, with industry shocks): 6.8%, above it;
  - HO7-1 (the v0.7 failure): 4.2% of all runs, 4.8% of identifiable runs, above it.
  v0.8 did not make H1 withstand this; it moved it out of what H1 claims to control (section 6.1). A "supported" holds only under that assumption.

**v0.8.1 lock grid, H1 only: the lock condition is met, for the procedure frozen in `198d116`.** The v0.8.3 grid, below, now takes its place. Observer's decision, 2026-12-23: a new simulation instead of the bridging check.
- **The run.** The plan ([`LOCK_GRID_H1_v0.8.1.md`](../02-model/LOCK_GRID_H1_v0.8.1.md), `cf441c8`) and then the code (`198d116`) were committed before the run. It was run once from the freeze commit, 2026-12-23, 04:32–06:07 UTC ([results](../02-model/lock_h1_v081_results.md), unedited; [counts per block](../02-model/lock_h1_v081_counts.json); [log](../02-model/lock_h1_v081_run.log)).
- **What was tested.** The registered `run_h1` itself, on calendar dates, with validity check 5, new seeds, 4,870,000 replications fixed in advance, and λ set from 60 populations. In 668 replications it gave the same outcome as the full pipeline ([`test_lock_h1.py`](../04-analysis/tests/test_lock_h1.py)).
- **Result.** All 72 tested rates in 36 rows pass, all at full size. The highest is 1.90% (HO7-2, identifiable runs; 534 of 28,149, limit 786). The mean true β of that row's model is 0.498 on the check populations, so its error rate exactly at 0.5 would be slightly higher, by a few hundredths of a point if it behaves like the two models examined (sensitivity check above). The conditioning limit was never reached (largest condition number 2,070).
- **HO7-3 now has a full-size test:** 481 false "supported" in 28,818 identifiable runs, 1.67%. In the v0.8 grid it had 3,299 such runs and 10% power. It took 3,500,000 replications, because H1 can be analysed in under 1% of runs in that row.
- **Selective attribution still breaks H1 at the threshold** (reported, not tested; share of identifiable runs): 2.3% (H1-R1), and above the limit 3.4% (H1-R2), 6.6% (H1-R3) and 4.6% (HO7-1).
- **How strong the evidence is.** It is new evidence of the error rates of the current procedure under the simulated models, at a true β close to 0.5 (0.495–0.503 on check populations, so not exactly at the boundary). The rows and the likely result were known in advance, and no row was new or held out. It says nothing about data these models do not describe.
- **Together with Q1 (proposed by the author before the run, approved by the observer after it, 2026-12-23; replaced on 2026-12-24 by the v0.8.2 grid for Q1, below).** The lock condition on the simulation is this grid for H1 and the v0.8 grid for Q1. Q1's registered procedure has not changed, so its 37 rows keep their v0.8 results. Those come from the frozen simulator, with continuous release times and the old n = 0 rule in its code; no Q1 rate had n = 0, and the check with calendar dates had only 5,000 runs a row. The two grids together: 73 tested rows and 220 tested rates, all passing, 212 at full size and 8, all Q1, at reduced power.
- **Changes after this pass** (proposed by the author before the run, approved by the observer after it, 2026-12-23): a later change to how H1 reaches its outcome needs a new grid and new seeds; changes to report text, descriptive figures or sensitivity analyses do not.

**v0.8.2 lock grid, Q1 only: the lock condition is met.** Sixth GPT-6.2 re-review of v0.8, finding 1; observer's decision, 2026-12-24.
- **Why.** Q1's registered procedure had not changed, but the v0.8 grid tested the frozen simulator's copy of it, with continuous release times. The check with calendar dates had only 5,000 runs a row.
- **The run.** The observer approved the plan's five choices before it was committed ([`LOCK_GRID_Q1_v0.8.2.md`](../02-model/LOCK_GRID_Q1_v0.8.2.md), `12de6d0`). The code was frozen in `ed9e46c` and run once from it, 2026-12-24, 11:11–12:24 UTC ([results](../02-model/lock_q1_v082_results.md), unedited; [counts per block](../02-model/lock_q1_v082_counts.json); [log](../02-model/lock_q1_v082_run.log)).
- **What was tested.** The registered `run_q1` itself, on calendar dates, with new seeds, 35,395,000 replications fixed in advance, and λ set from 60 populations. In 1,175 replications it gave the same result as the frozen simulator's Q1 on the same dates, and in 222 the same as the full pipeline ([`test_lock_q1.py`](../04-analysis/tests/test_lock_q1.py)).
- **Result.** All 148 rates in 37 rows pass, all at full size. The highest is 2.51% (Q1-11, lower bound above the realised g; 754 of 30,000, limit 835). Rows with suite changes sit at 1.0–2.5% on each side, close to the nominal 2.5%; rows with one suite version are at 0.0–0.9%.
- **The four rows at reduced power in v0.8 now have a full-size test.** Over runs that pass the gate, lower / upper side: Q1-15 2.45% / 2.36%, Q1-24 2.42% / 2.48%, HO7-4 2.39% / 2.49%, HO7-6 1.53% / 1.26%. So when Q1 does answer in these conditions, its miss rates are within the pass limit in these models. It still almost never answers: the gate is passed in 0.13% (Q1-15) to 0.93% (HO7-6) of runs.
- **What it does not show.** The rows were all known, so it is not a held-out test (finding 8). It says nothing about data these models do not describe, or about how often Q1 will decide.
- **Changes after this pass** (approved by the observer before the run): a later change to how Q1 reaches its outcome needs a new grid and new seeds; changes to report text, descriptive figures or sensitivity analyses do not.

**v0.8.3 lock grid, H1 only: the lock condition is met.** Observer's decision, 2026-12-24 ("Fix and rerun H1"), after the sixth GPT-6.2 re-review of v0.8, finding 2.
- **Why.** The calculation of H1's clustered variance was corrected (section 6.1), and a change to how H1 reaches its outcome needs a new grid.
- **The run.** The plan ([`LOCK_GRID_H1_v0.8.3.md`](../02-model/LOCK_GRID_H1_v0.8.3.md), `2508700`) and then the code (`21e3650`) were committed before the run. It was run once from the freeze commit, 2026-12-24, 12:46–13:47 UTC ([results](../02-model/lock_h1_v083_results.md), unedited; [counts per block](../02-model/lock_h1_v083_counts.json); [log](../02-model/lock_h1_v083_run.log)). It is the v0.8.1 program with new seeds: the same rows, λ, numbers of replications and pass rule.
- **Result.** All 72 tested rates in 36 rows pass, all at full size, in 4,870,000 replications. The highest is 1.90% (HO7-2, identifiable runs; 535 of 28,195, limit 787). HO7-3 gives 1.51% (436 of 28,783). The largest condition number is 1,046.
- **Selective attribution still breaks H1 at the threshold** (reported, not tested; share of identifiable runs): 2.4% (H1-R1), and above the limit 3.5% (H1-R2), 6.8% (H1-R3) and 4.7% (HO7-1).
- **How strong the evidence is.** The pass was expected: all rows were known, they passed the v0.8.1 grid, and the correction makes no practical difference at condition numbers this low. The grid does not test the correction itself; the comparison with high-precision arithmetic does (section 6.1). No row was new or held out.
- **Lock condition on the simulation, until the held-out grid was added:** this grid for H1 together with the v0.8.2 grid for Q1, 73 tested rows and 220 rates, all passing at full size. The observer has since required the held-out grid v0.8.4 as well, and it is not met (below). The observer decided on the correction and the rerun. The author carried the other choices, this pairing and the rule for changes after a pass over from the grids the observer had approved, and did not put them to the observer again.
- **Q1's grid ran on the earlier `confirmatory.py`** (`ed9e46c`). Since then only `wider_interval`, the function for H1's interval, has changed, and `run_q1` does not call it. The author therefore judges that Q1 reaches its outcome as before and needs no new grid. With the current file, row Q1-1 of the v0.8.2 grid (30,000 runs) gives exactly the committed counts, and `test_lock_q1.py` passes.

**v0.8.4 held-out lock grid, H1 and Q1: the lock condition is NOT met.** Seventh GPT-6.2 re-review of v0.8, finding 3; observer's decision, 2026-12-24, before any scenario existed: this grid must pass too, and a failure stops the lock.

- **The run.** The rules ([`LOCK_GRID_HELDOUT_v0.8.4.md`](../02-model/LOCK_GRID_HELDOUT_v0.8.4.md), `3770c15`), the critic's scenarios (`72da255`) and the code (`7d96f7e`) were committed in that order, then it was run once, 2026-12-24, 18:28–18:34 UTC ([results](../02-model/lock_heldout_v084_results.md), unedited; [counts per block](../02-model/lock_heldout_v084_counts.json); [log](../02-model/lock_heldout_v084_run.log)).
- **H1: all four rows pass,** at 0.2–1.4%.
- **Q1: three of four rows pass; CH-8 fails** (industry shocks, versions replaced every 1.3–2.2 years with scales 0.6–1.6, precise data, 20 developers). Q1's interval lies wholly above the realised g in 9.12% of runs (2,736 of 30,000) and wholly below it in 8.64% (2,592), against a limit of 835. In the same row Q1's two false-decision rates pass (0.75% and 0.70% of all runs). All four rates are tested, so the row fails.
- **The failure is not a program error.** A separate recount gives the same numbers, a rerun of the row gives the same blocks, and the program agrees with the full pipeline on this row.
- **The cause** ([diagnosis](../02-model/dev_v08/diag_v084_ch8.log); post hoc, development seeds). The simulated benchmark multiplies ln C by its own scale in every version. Q1's fit gives such a version a weight equal to its scale squared; the registered target, the same fit to the true ln C, weights all versions equally. When growth does not follow the Q1 curve exactly, the two weightings give different values of g. All developers share the difference, so an interval built from the differences between developers does not see it. The misses stay when measurement noise is removed (12.7% and 13.1%) and disappear when every version has the same scale (0.6% and 0.3%).
- **Why the earlier grids did not show it.** None of their Q1 rows combines industry shocks with a scale range wider than 0.85–1.15.
- **Selective attribution** (reported, not tested): 6.6% (CH-R1) and 4.2% (CH-R2), both above the limit.
- **What follows.** The observer chose a changed Q1 design, tested again with fresh held-out scenarios, over dropping Q1. The observer approved the [proposal](../02-model/Q1_REDESIGN_PROPOSAL.md) on 2026-12-24; section 6.2 now has the new design. Its lock grid is met (below).

**v0.9 lock grid, Q1 only: met.** The redesigned Q1, in the 53 known rows and in six new scenarios from the critic. The observer required all 59 to pass, with no second run.
- **The run.** Rules and brief ([`LOCK_GRID_Q1_v0.9.md`](../02-model/LOCK_GRID_Q1_v0.9.md), `c9d5d74`), the critic's scenarios (`ed6ce96`) and the code (`3606553`) were committed in that order, then it was run once, 2026-12-24, 21:52–23:16 UTC, 37,205,000 replications ([results](../02-model/lock_q1_v09_results.md), unedited, `7af5beb`; [counts per block](../02-model/lock_q1_v09_counts.json); [log](../02-model/lock_q1_v09_run.log)).
- **All 59 rows pass,** at 236 of 236 rates, all at full size (at least 29,086 runs). The highest is 2.62% (Q1-12, 917 of 34,999, limit 967). A separate recount gives the same numbers.
- **CH-8,** which failed in v0.8.4, gives 1.01% and 0.51%.
- **The six new rows pass.** Four are far below the limit (at most 0.11%). CN-3 (all versions compressed) reaches 2.53% and CN-5 (versions every 0.75–1.25 years, missed designations) 2.41%.
- **What is weak about it.** The design was chosen on the 53 known rows, with other seeds; only the six new rows are independent of that choice. Four of them (CN-1, CN-2, CN-4, CN-6) have no change of benchmark version, where the new fit equals the old one: they are new tests of Q1, but not of what changed. The independent evidence for the change itself is CN-3 and CN-5, whose misses are 2.1–2.5%. With version changes the misses are often close to 2.5%, so the pass does not show that every true rate is at most 2.5%. The author had put the chance of a failure in the known rows at about one in three. In Q1-15, Q1-24, HO7-4 and HO7-6 Q1 still passes its gate in only 0.1–0.9% of runs, and in CN-5 in 7.5%.
- **Later change, report only (2026-12-25).** `confirmatory.py` now prints Q1's assumption and the drift figure (section 6.2), so its hash differs from the one in the results. All 28 functions and constants that `run_q1` uses are identical to the freeze ([check](../04-analysis/tests/check_outcome_path.py)). *The same holds for the changes of 2026-12-31 (more decimals near a threshold, one table heading, one sentence, and starting points from before L for the descriptive generation counts; [response](../05-critique/review-v0.9-final-response.md)).*
- **A rule for later grids** (review of v0.9, finding 8). This grid's plan let the author drop a new row that crashed or could not be calibrated. None was dropped. In any later grid, such a row stops the work until the observer decides about it. *Author's proposal, approved by the observer, 2026-12-27.*
- **The lock condition on the simulation is now met:** this grid for Q1, with v0.8.3 and the four H1 rows of v0.8.4 for H1. The design is still not locked; the other open items are in section 10.

**Shared benchmark drift: not in any grid, and harmful** (review of v0.9, finding 2; development, [plan](../02-model/dev_v08/Q1_DRIFT_PLAN.md), [results](../02-model/dev_v08/Q1_DRIFT_RESULTS.md)). Every simulated measurement error is independent between models. The critic showed that an error which grows over time and is the same for all developers can reverse Q1's decision. The author then added such errors to 12 rows of the grid. f is the error's total growth as a share of the industry's true gain on a version.
- **A steady error does little:** f = 10% shifts Q1's estimate by about −0.01.
- **An error that speeds up does a lot:** f = 10% shifts it by +0.03 with one version over the whole period, and by +0.07 to +0.12 with versions of 1.3–2.3 years. False "supported" then reaches 33% of runs in the worst row, and in some rows harm shows from f = 1%.
- **The v0.8 fit is hit about equally.** No calculation on the same figures can tell such an error from real acceleration. *That is the author's argument, not a simulation result:* true progress plus a shared error gives exactly the figures that different true progress would give without one. The error's size in practice is unknown.
- **So the grids' error rates hold only if benchmark errors shared by all developers do not grow or shrink over time.** **The observer accepts this as a known limit** (2026-12-25), on condition that every Q1 result states it and the report shows how much drift would change the answer (sections 6.2, 6.3, 7.3). That makes the risk visible; it does not reduce it.

**What the grids establish, and what they do not** (sixth GPT-6.2 re-review of v0.8, finding 6). They show control of false results **in the scenarios simulated, at a true value close to the threshold**. They do not bound the error rate over every process with a true value on the wrong side of it, and no claim of that kind is made. For H1, four rows were also run with the true β on both sides of 0.5 ([`diag_v08_threshold`](../02-model/dev_v08/diag_v08_threshold.log); post hoc; share of identifiable runs):

| Row | β = 0.30 | 0.40 | 0.45 | 0.50 (v0.8.1 grid) | 0.55 | 0.60 | 0.70 |
|---|---|---|---|---|---|---|---|
| H1-1 | 1.2% | 1.3% | 1.4% | 1.5% | 1.9% | 2.0% | 2.1% |
| H1-13 | 0.4% | 0.8% | 1.1% | 1.5% | 1.8% | 2.4% | 3.5% |
| HO7-2 | 1.4% | 1.8% | 1.9% | 1.9% | 2.1% | 2.3% | 2.5% |
| HO-2 | 0.5% | 0.7% | 0.9% | 1.1% | 1.1% | 1.2% | 1.6% |

Up to 0.5 a "supported" is false; above it, it is true. Below the threshold the false rate does not exceed the rate at 0.5 beyond simulation error in these four rows, so the threshold is the hard case there. Above it, H1 is hardly more likely to say "supported": at β = 0.7 it does so in at most 3.5% of runs. That is the low power of section 6.7. These runs, and the other H1 diagnostics before 2026-12-24, used the earlier calculation of the clustered variance. At the condition numbers in simulated designs the two agree: the first 5,000 replications of each of the 41 rows of the v0.8.1 grid give the same counts with both.

**What the v0.7 simulation implements, and what it leaves out.** *(v0.8 adds missing S figures, persistent S error, capability-dependent release timing and missed designations, as options in the grid above; the other omissions below remain.)*
- **It implements:**
  - the designated frontier (every simulated release is designated, section 3.1);
  - window slopes with an intercept per version;
  - the Q1 fit with an intercept and a scale per version;
  - the S cap, the gates, the regression with the wider-of interval, and the decision rules.
- **It leaves out:**
  - quarter averages (it uses point values at the boundaries);
  - missing reporting periods;
  - source selection;
  - errors in S that persist across periods;
  - entrants;
  - the sensitivity analyses.
- So it does not implement the whole of this section (GPT-6.2 re-review, finding 10).
- The analysis script gives identical outcomes and estimates on its simulated data (section 10). That shows the two implementations agree; it does not show that either is statistically valid (GPT-6.2 re-review, finding 15).

**v0.7 lock grid: the lock condition is not met.**
- **The run.** The grid ([`LOCK_GRID_v0.7.md`](../02-model/LOCK_GRID_v0.7.md)) was committed with the frozen code in `16fc553` and run once from that commit, with lock seed 20281222 + i and no confirmation stage ([results](../02-model/power_results_v0.7.md); console log [`lock_v07_run.log`](../02-model/lock_v07_run.log)). Each row ran in chunks of 5,000 replications until every tested rate had a denominator of at least 25,000, up to 400,000.
- **The pass rule.** A tested rate passes if its count is at most the 99.9% quantile of Binomial(n, 0.025). For every n from 25,000 to 400,000, a rate whose true value is 2.5% fails with probability at most 0.1%, and one whose true value is 3.0% fails with probability at least 95.8%.
- **Tested rates.** 157 of 158 were tested. In held-out row HO-3 the H1 analysis is possible in about 0.8% of runs, so the rate over identifiable runs had a denominator of 3,313 at the cap and, under the cap rule in the grid file, is reported but not tested (1.87%). That rule was added by the author after the feasibility check and before any error count existed; the observer has not ruled on it. It does not change the verdict: the grid fails either way.
- **Grid-wide chance of failure.** If every tested rate were exactly 2.5%, the grid would fail by chance with probability at most 15.8% (union bound: 158 rates × 0.1%). *(Corrected after the GPT-6.2 re-review of v0.7, findings 5 and 16: an earlier version said 14.6%, which is 1 − 0.999¹⁵⁸ and assumes independent rates; rates in one row are not independent.)* Most rates are well below 2.5%, so the real figure is lower.
- **50 of 53 rows pass; three fail:**

| Row | Seen before the run? | Scenario | Failing rate | Value | Pass limit |
|---|---|---|---|---|---|
| HO-1 (H1) | No, held out | Industry shocks + developer shocks (0.2) + selective attribution; true β = 0.5; very precise; 20 developers | False "supported", all runs / identifiable runs | 4.08% (1,224 / 30,000) / 4.66% (1,224 / 26,257) | 2.78% / 2.80% |
| Q1-15 | Yes (development: 2.88%, n = 10,554) | Suite turnover with scale 0.85–1.15, versions every 0.5–1 years; today's noise; 10 developers | Upper bound below the realised g, gate-passing runs | 3.10% (789 / 25,461) | 2.81% |
| HO-4 (Q1) | No, held out | Smooth adoption + suite turnover with scale 0.7–1.3, versions every 0.5–1 years; today's noise; 20 developers | Upper bound below the realised g, gate-passing runs | 2.90% (738 / 25,462) | 2.81% |

**What the failures show, and what they do not.**
- **HO-1 is a false decision, not a one-sided miss.** It is the first test of selective attribution at the threshold (true β = 0.5); H1-12 tested it only at β ≈ 0. The held-out agent proposed it for this reason: if developers credit more work to AI after a good year, the measured rise in Z follows their own growth shocks and pushes β̂ up. That is what the run shows. The excess is large (4.1% against a nominal 2.5%), so a single run is unlikely to explain it.
- **The grid does not isolate the cause of HO-1.** The row combines three things: industry shocks, developer shocks of 0.2 and selective attribution. The highest author row with the first two (H1-13, developer shocks of 0.15) gives 1.7%. No row runs selective attribution alone at the threshold.
- **Q1-15 and HO-4 are one-sided misses of the estimand.** Their false "supported" and false "contradicted" rates are below 1%. The interval falls wholly below the realised g, which is the direction that matters for Q1's only claim against ISH ("contradicted").
- **A pattern, not a diagnosis.** Both Q1 failures have scale turnover with versions every six to twelve months. HO-6 (offset turnover with the same gap, with industry shocks) passes at 1.6–1.8%. With versions changing less often (every 0.75–3 years), the same miss is 1.1–2.3% in every row. The grid does not show why frequent scale changes push the miss up.
- **Q1-15 passed in development and fails here.** At development seeds it gave 2.88% over 10,554 gate-passing runs, below the 3.0% rate the pass rule is built to catch; at the lock it gives 3.10% over 25,461. Both values are consistent with a true rate near 3.0%, the rate the pass rule is built to fail.
- **The v0.6 failure (Q1-18) passes in v0.7, against a different target.** v0.7 changed the frontier rule and moved Q1's estimand to the release dates. Q1-18 now gives 2.45% / 2.10% against that estimand and 2.73% / 2.42% against the v0.6 target (reported only). Its misses of the whole-period g are 9.2% and 9.5% (below).

**Rows that pass include:**
- **Every author H1 row**, at 0.4–1.8%, including compute error with adoption–compute correlation (H1-17 to H1-24, 0.4–1.3%) and selective attribution at β ≈ 0 (H1-12, 0.9%).
- **Held-out rows HO-2, HO-3, HO-5 and HO-6.**
- **Every Q1 row with one suite version**, at 0.0–0.9% on each side, and every Q1 row with versions every one to two years.

**The v0.5 rule would still reject Q1 under suite changes.** Counting false results among decided runs, as v0.5 did, the Q1 rows with suite turnover still fail, as in v0.6: in Q1-9, for example, 0.87% of all runs are a false "supported" and 2.3% of runs are "supported", so more than a third of the "supported" decisions are false (judged against the realised g). The test was replaced in v0.6 (section 12); a critic should judge that replacement.

**Decision rates** (v0.7; section 9; the v0.8 grid gives the same picture: H1 "supported" in 0.0–1.6% of runs in tested rows at the threshold, Q1 decided in up to 33–35% of runs each way with industry shocks, in the critic's HO-6). The grid reports how often each outcome occurs in every row ([results](../02-model/power_results_v0.7.md)). At the threshold, where every decision is false:
- H1 is "supported" in 0.0–1.7% of runs in passing rows and "inconclusive" or "not identifiable" in the rest;
- Q1 is decided in about 2.5% of runs in each direction with today's noise and no shared shocks; with industry shocks it is decided far more often, in up to 25–33% of runs in each direction (Q1-6, Q1-7, Q1-23), but those decisions are about the realised g, which then differs from the population value.

**Misses of the whole-period acceleration** (reported, not tested; v0.8 grid).
- In most rows they are close to the within-version misses: up to about 3.2%.
- **With industry shocks and suite changes they are not:** 6.1% and 6.3% (Q1-17), 9.5% and 9.8% (Q1-18), 15.4% and 16.4% (Q1-22), 21.8% and 23.4% (Q1-23), against a nominal 2.5% on each side (v0.7: 6.0/6.1, 9.2/9.5, 16.0/16.4, 22.4/22.9). In row HO7-6 (v0.7's HO-6) they are 3.1% and 3.4%.
- So when METR changes its suite in a period of shared shocks, **a Q1 decision says little about the whole-period acceleration**, only about the acceleration within versions.

**Main results** (1,000 runs per cell, development seed; [v0.8 results](../02-model/power_results_v0.8.md)). They are the same as in v0.7 except in the Q1 cells with suite turnover, where the version rule changes outcome rates by at most 2.3 points; the one quoted figure that changes is marked.
- **H1 with today's measurement** (S error of 7 points):
  - "supported" in at most 0.8% of runs, whatever β;
  - the median estimate is near zero even at β = 0.72;
  - with three developers, 75–77% of runs are "not identifiable".
- **H1 with better measurement.** "Supported" at β = 0.72 in 2.2% of runs (precise, ten developers), 3.4% (very precise, ten) and 4.2% (very precise, twenty).
- **H1 with three developers:** about 55–61% of runs fail the gate and about 9–11% the degrees-of-freedom check (precise or very precise data).
- **In these simulations, error in S moves H1's estimates towards zero.** At β = 0.5, the median estimate is 0.48 with very precise data and 0.34–0.35 with precise data.
- **Q1 with one suite version and today's capability data:**
  - if growth did not speed up, "contradicted" in 99% of runs with ten developers and 100% with twenty;
  - at λ = 0.3 (g ≈ 0.05), "contradicted" in 59% and 92%;
  - at λ = 0.9 (g ≈ 0.133), "supported" in 15% and 26%.
- **Q1 when the suite changes** (versions every one to two years). The power cost of the within-version estimand is large:
  - if growth did not speed up, "contradicted" falls from 99% to 5–7% of runs (ten developers, today's noise), and from 100% to 10–11% (twenty);
  - with precise capability data and twenty developers, from 100% to about 48–50% (v0.7: about 51%);
  - at λ = 0.9, "supported" falls from 15% to 3–5% (ten developers) and from 26% to 4–5% (twenty).
- **Selective attribution with developer shocks** (true β = 0.00): median estimate 0.43, "supported" in 0.8% of runs (precise, ten developers).
- **Industry shocks with no effect of S:** true β = 0.00 with window fixed effects, 0.33 without.

These results are simplified and possibly optimistic (model, section 5).

**The v0.6 lock grid (for the record).** It was not met. Everything in this block refers to the v0.6 procedure and its run.
- **The run.** The grid ([`LOCK_GRID_v0.6.md`](../02-model/LOCK_GRID_v0.6.md)) was run once, from the frozen commit `1d95e9a`: 5,000 replications per row, lock seed 20261222, with the confirmation stage.
- **The pass rule.** A rate passes if it is at most 2.5% plus two Monte Carlo standard errors: 2.94% over 5,000 runs, 2.81% over the pooled 10,000.
- **36 of 37 rows pass; one fails:**

| Row | Scenario | Failing rate | First run (5,000) | Pooled with confirmation (10,000) | Limit |
|---|---|---|---|---|---|
| Q1-18 (held out) | Industry shocks + suite turnover with scale 0.85–1.15, 20 developers, today's noise | Upper bound below the realised g | 3.26% | 3.16% | 2.94% / 2.81% |

**What the failure means.**
- **It is a one-sided miss of the estimand, not a false decision.** In Q1-18, false "supported" (0.25%) and false "contradicted" (0.46%) are well below the limit. But the interval falls wholly below the realised g in 3.16% of runs, against a nominal 2.5%.
- **The interval misses from below, and Q1's only claim against ISH is "contradicted"** (the upper bound below 0.105). So this is the direction that matters for the asymmetry of section 2. It is not a large excess, but it survived the confirmation run.
- **The row was held out.** No form of it was run before the grid was committed. The same scenario with ten developers (Q1-17) passes, at 2.60% on the same side.
- **A possible explanation, not a tested one.** With industry shocks, all developers share the timing of their growth spurts, and with suite changes they also share the version boundaries. The estimate uses the frontier models at their release dates, while the estimand uses each true path every four weeks. If the two disagree in a way that is common to all developers, the interval across developers cannot see it. With 20 developers the interval is narrower, so a shared error of the same size is missed more often. This is the same kind of failure as v0.5's row Q1-10, at a much smaller size.
- **It is the largest case of a wider pattern, not an isolated one.**
  - With today's noise and suite changes, the same one-sided miss (upper bound below the realised g) is above the nominal 2.5% in six rows that pass: Q1-9, Q1-11, Q1-12, Q1-14, Q1-15 and Q1-17, at 2.58–2.92%.
  - With precise capability data it is the other side that is larger: the lower bound is above the realised g in about 2.0% of runs, against 1.3–1.5% below.
  - So the within-version interval under suite changes runs at or slightly above nominal on one side, depending on the noise. Q1-18 is where it crosses the limit.
  - This pattern also occurs without industry shocks, which weakens the explanation above. That explanation remains untested.
- **Industry shocks without suite changes (Q1-5 to Q1-7) pass easily,** at 0.2–1.1% on each side.

**Rows that pass include:**
- **H1-5**, which failed in v0.5 at 3.06%. With the wider-of interval it gives 1.64%.
- **Every other H1 row**, including:
  - S error two and three times the reported value;
  - compute error doubled;
  - industry and developer shocks together;
  - suite changes with scale changes up to 30%;
  - selective attribution with developer shocks at β ≈ 0 (H1-12: 0.9%).
- **Q1-9 and Q1-10**, which failed in v0.5, by the v0.6 tests.
- **Q1 under scale changes up to 50% (Q1-21), and versions changing every six to twelve months (Q1-15).**

**What the old rule would say, stated plainly.**
- Under the v0.5 rule (false results among decided runs), **11 of the 21 Q1 rows would fail**. Every one of them has suite turnover. Their failing rates are 4.2–21.9%, against limits of about 3.8–4.7%.
- **The reason.** With suite changes, the procedure makes a false decision in about 1% of all runs in each direction, but reaches a decision in only about 5%. So about 1 in 5 decisions in each direction (roughly 20%) are false. Without suite changes, false decisions are rarer, at 0–0.14% of all runs, so the same rule passes.
- The test was replaced for this reason (section 13 and the grid file). But the replacement was made **after** the v0.5 failure, and the old rule would reject the v0.6 procedure. A critic should judge whether the replacement is justified.

**The v0.5 lock grid (for the record).** It was run once from commit `cc0b0b1` ([`LOCK_GRID.md`](../02-model/LOCK_GRID.md), [results](../02-model/power_results.md)). 19 of 22 rows passed. Three failed:
- H1-5: false "supported" 3.06%, limit 2.94%;
- Q1-9: false "supported" among decided runs 4.55%, limit 4.42%;
- Q1-10: 14.0% false "supported" and 9.7% false "contradicted" among decided runs, limit 3.59%.

v0.6 answers those failures (section 13).

### 6.7 Expected result

- **What is being locked** (fourth GPT-6.2 re-review of v0.8, finding 13). A prospective, conditional, observational study that will probably decide little. Controlling false results is not the same as being able to answer: the grid shows the first under its models, and shows that the second is unlikely for H1, and for Q1 once the suite changes often.
- **H1: "not identifiable".** No public S series meets section 3.2. If one appeared with today's precision, H1 would most likely be "inconclusive": in the simulations, error in S of that size moves the estimate close to zero.
- **Even with far better S data, H1 would most likely be "inconclusive".** In v0.7, at β = 0.72 and very precise data, it reaches "supported" in at most 4.2% of runs. The H1 test is a precise statement of what data would settle the question, and a commitment to run it if that data appears. It is not an adequately powered test.
- **Both together, with the final design** ([calculation of 2026-12-27](../02-model/dev_v08/FEASIBILITY_RESULTS.md)). In a case more favourable than today's (METR's data cover three developers; here: no S data, ten developers with a figure for every frontier model, a new suite version every 1–2 years), neither question is decided in 93–95% of simulated runs.
- **Q1 depends on whether METR changes its suite.**
  - **Without a change during the study,** a decision is likely if enough developers qualify. In the main scenario the threshold is reached only at λ ≈ 0.67, so the most likely decision is "contradicted": 59–92% of runs with 10–20 developers at λ = 0.3. That would mean a speed-up smaller than the threshold, not none.
  - **With a change,** Q1 will most likely be "inconclusive". §9 records that METR has already introduced a new suite, so this is the more likely case.
- **v0.8 makes both less likely to be decisive.**
  - **H1** now needs an S series with an attribution method published before the period. That is rarer still, so "not identifiable" is even more likely. If H1 is "supported", it holds only under the assumption of section 6.1.
  - **Q1** drops suite versions that a developer used for less than 0.75 years or for fewer than three frontier models. In the development check, with versions replaced every six to twelve months, Q1 passed its gate in 49 of 40,000 runs with ten developers and 289 with twenty. METR's Time Horizon 1.1 was saturated within about a year (section 9). If the suite keeps changing at that pace, Q1 will most likely be "not identifiable".
- **The simulation grids are met only after a redesign:** Q1 failed one held-out row (v0.8.4), was changed, and then passed a full new grid (v0.9, section 6.6); H1's grid is v0.8.3. In the scenarios of the two v0.7 Q1 failures Q1 is still almost always "not identifiable", and selective attribution still produces false "supported" results above the limit in three of the five reported rows.

This is recorded **before** the data, so that:
- an inconclusive or non-identifiable result is not read as evidence against ISH;
- a Q1 "contradicted" is read as "a speed-up smaller than the threshold, if any", not as "no speed-up";
- the project is not tempted to change the analysis to get a decisive answer.

---

## 7. Interpretation

### 7.1 What each H1 outcome means

- **Supported (under H1's attribution assumption):** if developers' S errors do not follow their growth (section 6.1), then at a given rate of compute growth, developers whose human share of AI R&D shrank faster than other developers' in the same year also grew faster than them that year. The whole 95% interval is above the smallest effect of interest.
  - Reverse causation, common trends and selective attribution could produce this too.
  - In particular, reliability of measured S does not screen out selective attribution: attribution error adds variance to ΔZ that behaves like signal (Fable 5.2 review, finding 4). Lock row H1-12 measures how often it produces "supported" when S has no effect (0.9%). v0.7's held-out row HO-1 (now HO7-1) measures it at the threshold, and there it produces a false "supported" in 4.1% of runs, above the pass limit (section 6.6). **So a "supported" from developers' self-reported S would not, under v0.7, be protected against selective attribution.** v0.8 does not change that; it states H1's error control as conditional on its absence (section 6.1). In the v0.8 grid the reported selective-attribution rows give 2.2–6.8% false "supported" at the threshold (section 6.6).
- **Inconclusive:** the data cannot show an association of at least 0.5.
  - This includes an interval wholly below 0.5, which is reported but **is not a decision against H1** (section 2). An interval between 0 and 0.5 is not a decision against H1, because errors in S and compute can move the estimate below the latent association (in the simulations, error in S did); it gets the reading "excludes the smallest effect of interest" (below). An interval wholly below 0 is read as counter-evidence, without a decision (below).
- **Not identifiable:** the public data needed does not exist, or too few developers qualify. This is a finding about public evidence, not about the hypothesis.

**Two-sided description (v0.7).** Whatever the outcome, the report also gives β̂ with its 95% interval as a description of the measured association, read in both directions. It describes the measured data only. It is not a test of the latent β, and an interval wholly below 0.5 is still not a finding against H1. The analysis script prints it next to the H1 outcome.

**A negative association (v0.8, after the re-review; observer's decision; GPT-6.2 re-review of v0.8, finding 10).** If the whole interval is below 0, the report adds the reading: "a negative association, counter-evidence to the registered association". It is a reading, not a decision: the outcome stays "inconclusive" and no error rate is claimed for it, since the lock grid did not test it. *The author's argument, not a simulation result:* the two biases that block a "contradicted" rule, attenuation towards zero from classical error in S and selective attribution upwards, would not by themselves move the estimate below zero. Other errors might (fourth GPT-6.2 re-review of v0.8, finding 10): compute error with correlated adoption and compute growth moved the median estimate down (from 0.50 to 0.39 at the threshold in the v0.7 diagnostics), and whether it can make it negative was not tested.

**An interval below the smallest effect of interest (observer's decision, 2026-12-22; second GPT-6.2 re-review of v0.8, finding 9).** If the whole interval is below 0.5 but not below 0, the report adds the reading: "excludes the smallest effect of interest: the registered association is not found at the size H1 tests". It too is a reading, not a decision: the outcome stays "inconclusive", no error rate is claimed, and the report says that errors in S or compute can move the estimate in either direction, so the latent association may be larger or smaller than measured. Both readings are printed in the headline results row and the console line, next to the outcome.

**The asymmetry, stated plainly.** H1 is a one-sided positive-evidence test. Its only decision counts for ISH, never against it. Only Q1 can formally reject a registered pattern in the negative direction. Neither question can refute ISH itself (approved by the observer, "Approve all eight", 2026-12-31). From H1 there are at most the two readings above, which claim no error rate.

The report of the confirmatory analysis states this asymmetry next to the H1 result. The author chose it, because no valid rule for "contradicted" was found (section 2). The observer may reverse it before the lock.

### 7.2 What no outcome can show

- **Causation,** or that the ISH feedback mechanism operates (section 2).
- **That any model built its successor** (section 1).
- **Developers outside the cohort, periods outside the window, or S above 0.95.**
- **Any claim about earlier stages** (section 1).

### 7.3 Combining Q1 and H1

The two results are reported side by side. Neither is used to explain the other.

**A "supported" H1 keeps its condition everywhere** (fifth GPT-6.2 re-review of v0.8, finding 7). The title, abstract, summary, conclusions and any public statement must give the full label, "supported under H1's attribution assumption", and say that selective attribution could have produced the result. It must not be called confirmation of ISH, or of AI-driven succession.

**Q1 keeps its condition everywhere too** (observer's decision, 2026-12-25). The title, abstract, summary, conclusions and any public statement that give a Q1 outcome other than "not identifiable" say that it assumes no shared benchmark drift, whichever way the outcome points. In every row of the table below, Q1's part holds only under that assumption. The write-up also gives the smallest share of drift that would change the answer (section 6.2). *Author's proposal, approved by the observer, 2026-12-27:* it gives Q1's result on the secondary series too (sensitivity analysis 7), and says so if the two disagree. *With section 4.2, approved by the observer, 2026-12-27:* if it mentions the ECI for its own developers, section 4.2 says how.

**METR's combined horizons keep their warning too** (author's proposal, approved by the observer, "Approve all three", 2026-12-29). If H1 or Q1 uses such a figure, every text that gives the outcome also says how uncertain these figures are, and gives the outcome without them (sensitivity analysis 13) in the same place. No text may turn the simulated rates into a reliability: "at most 2.575% of all runs" does not mean that a decision is right with 97% probability, and among simulated runs with a decision the share of wrong ones was much higher.

**The attribution assumption is always reported as assumed, not as shown** (seventh GPT-6.2 re-review of v0.8, finding 4; *proposed by the author on 2026-12-24, approved by the observer, 2026-12-27*). This is a rule for the written conclusions; the analysis script prints H1's conditional label but not this line. Every write-up of H1 states one of two things:
- **"Not verified"**, the default. Nothing in this study can change it: not a passed validity check, a high R, a published attribution method or the bias analysis, which only says how large a bias would have to be.
- **"Supported by outside evidence"**, only if a source independent of the developer checked that developer's S against records of who did the work, for the periods used. The source is cited, and the developers and periods it does not cover are named.

Neither changes H1's outcome or its label.

**Equal prominence (observer's decision, 2026-12-22; second GPT-6.2 re-review of v0.8, finding 9).** In the synthesis, the summary and any public statement of the results, an H1 reading ("excludes the smallest effect of interest" or "a negative association") is reported with the same prominence as an H1 "supported": in the same place, at the same level of heading or emphasis, and in the same sentence as the Q1 result where the Q1 result is stated. The table below names the outcome; where H1 is inconclusive with a reading, the reading is stated with it.

*In this table, "Q1 growth" means the acceleration Q1 estimates: the realised acceleration of the qualifying developers' growth, measured at their frontier release dates, within qualifying suite versions (at least three of the developer's frontier models spanning at least 0.75 years; section 6.2). It is not the whole-period acceleration when the suite changed, and it does not cover versions that the rule drops. (Revised after the GPT-6.2 re-review of v0.8, finding 11: the cells previously said "overall".) "Supported" for H1 holds only under its attribution assumption (section 6.1).*

| Q1 | H1 | Reading |
|---|---|---|
| Supported | Supported | Both patterns are found over this period: Q1 growth sped up beyond the threshold, and the registered association is found. Consistent with ISH; does not confirm its mechanism. |
| Supported | Inconclusive or not identifiable | Q1 growth sped up beyond the threshold; the study does not find the registered association with S. What the H1 interval shows is stated in the same sentence (below). |
| Contradicted | Supported | Q1 growth did not speed up by the threshold amount, but developers whose S rose faster than others' grew faster than them. |
| Contradicted | Inconclusive | Q1 growth sped up by less than the threshold, if at all. This counts against the speed-up that ISH predicts, over this period and within these versions. H1 does not decide whether the association with S reaches its threshold; what the H1 interval shows is stated in the same sentence (below). Neither result refutes ISH as a long-run claim (section 2), and nothing is said about periods covered only by dropped versions. |
| Contradicted | Not identifiable | Q1 growth sped up by less than the threshold, if at all. This counts against the speed-up that ISH predicts, over this period and within these versions. H1 gives no estimate: the public data do not show whether the association exists, and this is not evidence against it. Neither result refutes ISH as a long-run claim (section 2), and nothing is said about periods covered only by dropped versions. |
| Inconclusive or not identifiable | Any | Nothing can be said about whether Q1 growth sped up. The H1 result is reported on its own. |

*The rows "Contradicted / Inconclusive" and "Contradicted / Not identifiable" were one until 2026-12-31. It said "neither pattern reaches its threshold" even when H1 had given no estimate (critic's review, A6; approved by the observer, "Approve all eight", 2026-12-31).*

**What the H1 interval shows when H1 is inconclusive or not identifiable** (third GPT-6.2 re-review of v0.8, finding 9: the cells above used to say "cannot say whether this is associated with S" and "nothing can be said about S", which contradicted the readings of section 7.1). In every row of the table, including the last, one of these is stated:

| H1 result | Stated in the synthesis |
|---|---|
| Interval wholly below 0 | The *measured* association is negative: counter-evidence to the registered association. |
| Interval wholly below 0.5, not wholly below 0 | The *measured* association excludes the smallest effect of interest. |
| Interval that includes 0.5 | The *measured* association is too imprecise to say whether it reaches 0.5. |
| Not identifiable | The public data do not allow an estimate of the association. |

The first two are readings of the measured association, without an error rate. None of the four is a conclusion about the latent β, because errors in S can move the estimate (section 6.1).

**If METR changed its suite during the study,** every Q1 reading above refers to acceleration **within** qualifying suite versions (section 2). A Q1 "contradicted" then means "within the versions that measured it, growth sped up by less than the threshold, if at all". The equal-scale result (sensitivity analysis 12) is reported next to it, as conditional on an assumption the data cannot check.

---

## 8. Confounders and alternative explanations

| Factor | Handling |
|---|---|
| Compute (K) | Conditioned on in the H1 regression. This does not remove confounding through compute, which is noisy and may itself respond to expected progress. |
| Industry-wide trends and shocks | H1: window (year) fixed effects absorb shocks common to all developers in a year; shocks shared by only some developers are not absorbed. Q1: shared shocks are part of the realised estimand (section 6.2). Both simulated (section 6.6). |
| Human researchers (H) | Sensitivity analysis 2 (headcount, a proxy) |
| Stable differences between developers | Developer fixed effects |
| Reverse causation (C → S) | Not excluded; simulated (section 6.6); sensitivity analysis 8 reduces it only partly |
| Selective attribution (more credit to AI after good years) | Not excluded. Outside H1's registered assumption (section 6.1): in the v0.8 grid, rows H1-12, HO7-1 and H1-R1 to H1-R3 are reported, not tested; at the threshold they give 2.2–6.8% false "supported", above the limit in three of the four threshold rows (section 6.6) |
| Changes of benchmark suite | H1: intercept per suite version. Q1: intercept and scale per version (v0.6). In the lock grid (rows H1-10, H1-11, H1-16, Q1-9 to Q1-21); sensitivity analyses 10 and 12 |
| Algorithmic breakthroughs, cheaper inference, benchmark optimisation, release policy, spillovers between developers | Not modelled. Any of these could produce the predicted association. |
| Benchmark errors that grow over time for all developers (leaked tasks, better test software) | Not excluded. Q1: a small error that speeds up can produce a false "supported" (section 6.6). H1: the part common to all developers in a year goes into the window fixed effects. The secondary series (sensitivity analysis 7) is a partial check. |
| Selective disclosure | Not correctable; independent-source analyses reported separately |

---

## 9. Counter-evidence and objections

- **Expected to be not identifiable.** No public S series meets section 3.2 today. The design may wait five years for data that never appears.
- **Developers control the data.** S, and often K, will come mainly from developers about themselves.
  - Developers with detailed internal instrumentation, or that credit AI generously, are more likely to produce eligible data.
  - **The attribution rule of v0.8 (section 3.2) favours developers that publish their measurement methods in advance.** That may include the author's developer, Anthropic, which publishes figures relevant to S. The rule's purpose is to limit selective attribution, not to select developers; its effect on who qualifies is reported.
  - The validity check covers definition and consistency, not truth.
- **One capability benchmark,** measuring software tasks. Partly addressed by the secondary series.
- **The primary series is changing.**
  - METR's November 2026 update reports that models saturated Time Horizon 1.1 within a year.
  - It describes a new suite (TH2, with 36 tasks) and a new IRT index (MCI).
  - It says METR "historically" used the time-horizon metric, and that its evals are now its "current primary way of measuring model capabilities".
  - Time horizons are still published, but the series may change suite again, become sparser, or stop within the study period.
  - If METR stops measuring new frontier models, windows without three frontier models are dropped, and H1 or Q1 may become "not identifiable".
  - The secondary series is reported either way; it does **not** replace the primary.
  - ***Note (2026-12-27; main measure decided the same day, see the last points; the two rules were read on 2026-12-29).*** *METR's [time-horizon page](https://metr.org/time-horizons/) has said since 2026-09-08 that it is "no longer actively updated". The author missed this when the observer was asked to keep the series on 2026-12-20. What the author read on METR's pages:*
    - *The last model added to that page is from 2026-05-08. The page gives no reason and names no replacement.*
    - *The [November update](https://metr.org/blog/2026-11-20-q4-2026-capability-update/) still computes 50% horizons, on the old and new suites combined. Its table gives two models, with very wide intervals (GPT-6 Astra: 40 hours, 95% interval 13–2645). Others appear in figures, which the author has not read.*
    - *The 15 models it typically ran on both suites all come from two developers, OpenAI and Anthropic. H1 and Q1 each need at least three.*
    - *Not known: whether METR will publish horizons for new models, for which developers, and how often. "Time horizons are still published" above is true only in this limited sense.*
    - *If this continues, H1 and Q1 are both "not identifiable" on the primary series. Two rules also need a reading: whether a horizon on combined suites belongs to the registered series (section 3.1), and which developers are in the list at L (section 5.2). Both are answered in section 3.1 since 2026-12-29: such horizons count, as a version of their own.*
    - *The author then [checked whether the ECI could take its place](../04-analysis/exploratory/ECI_CHECK_RESULTS.md) (exploratory): four of six marks met; it would need a redesign, and its scale may be bent enough to imitate or hide a speed-up. METR's file covers three developers, the minimum. The list at L would have fewer for a lock after 2027-02-19, unless METR measures more; how many depended on whether the November runs count. They do since 2026-12-29 (section 3.1), which adds no third developer.*
    - *A [draft redesign around the ECI](../02-model/ECI_REDESIGN_PROPOSAL.md) was written and tested the same day. It is not in force. The scale's bend is too uncertain for answers about capability; the author recommends keeping METR's horizon as the main measure and improving the secondary analysis on the ECI, which decides nothing.*
    - ***Decided by the observer, 2026-12-27: "Keep METR as main".*** *The time horizon stays the primary series, with these facts known. The ECI gets a better secondary analysis (section 4.2). Consequence for the lock date: unless METR measures more, the list of section 5.2 has three developers only for a lock up to 2027-02-19; after that H1 and Q1 cannot be identified.*
    - *Note, 2026-12-30: the author read METR's reports, updates and notes since 2026-01-05 again for the list of developers. Two things were missing above. METR also gave a horizon on Time Horizon 1.1 for GPT-5.6 Sol (OpenAI, published 2026-06-26). And its [report of 2026-05-19](https://metr.org/blog/2026-05-19-frontier-risk-report/) covers a model of Meta, but it was internal and scored with Meta's own results, so it does not count. The list still has three developers: Anthropic, Google DeepMind and OpenAI. The data files of the November update's trend charts (Figures 10 and 11) were read for names and release dates: pooled horizons for 15 models, all of OpenAI or Anthropic, the last released on 2026-09-22; for Google DeepMind only the models of METR's data file, the last released on 2026-02-19. So the limit of 2027-02-19 stands. Some reports were read only in part, with a summary of the rest.*
    - *Note, 2026-12-29: horizons on combined suites count, with a warning and sensitivity analysis 13 (section 3.1; "Approve and fix"). A [test with errors as large as theirs](../02-model/dev_metr/LARGE_ERROR_RESULTS.md) was run; the observer then confirmed that these figures stay in H1 and Q1 and accepted known limit 19 ("Approve all three").*
- **Why the primary series was kept.** The observer directed that it be kept (logs/human-interventions.md). The author's scientific reasons are:
  1. **Its units have a meaning.** The time horizon is measured in minutes of human working time. A doubling of it is a doubling of something concrete, which gives ln C, β's scale and the generation count (section 4) a meaning. The ECI and MCI are index scales on which "doubling" has no direct meaning.
  2. **It has a long record.** It has per-model measurements going back years, so each developer's frontier at L is defined.
  3. **Suite changes no longer make H1 impossible.** Under v0.4 rules, a new unlinked suite every one to two years made the H1 gate fail in every simulated run. With an intercept per suite version (section 3.1), H1 is identifiable in about a third (ten developers) to two-thirds (twenty) of such runs and its error rates pass the lock grid (rows H1-10, H1-11). Q1 under suite changes passes the v0.7 grid when versions change every 0.75–3 years, but fails in two rows where the scale changes every six to twelve months (Q1-15, v0.7's HO-4; section 6.6), and it works only by measuring acceleration within versions, at a large cost in power. So this reason is still incomplete.
- **The model's functional form is assumed** (model, section 6).
- **Vendors on both sides.**
  - The author's developer, Anthropic, is likely in the sample. Anthropic publishes figures relevant to S.
  - The critic's developer, OpenAI, is likely in the sample too. The same disclosure applies to it: the critic's vendor is not a neutral comparator (GPT-6.2 re-review, finding 20).
  - The same rules apply to every developer, and sensitivity analysis 4 leaves each out in turn.
- **The design's power is asymmetric** (Fable 5.2 review, finding 12).
  - The only decisive result against ISH (Q1 "contradicted") is much more likely than any decisive result for it.
  - Developers' incentives point both ways. A result of "no acceleration found" could ease pressure for regulation; a result of acceleration could support claims made to investors, customers and governments about AI-assisted research. Neither is assumed to suit every developer, and the same applies to the author's developer (Anthropic) and the critic's (OpenAI). *(Revised after the GPT-6.2 re-review of v0.7, finding 12: an earlier version said a "no acceleration" result would suit every frontier developer.)*
  - The author records this here so that such a result is read with that in mind.
  - **Decision rates are reported next to error rates (v0.7).** The lock grid's results give, for every row, how often each outcome occurs, not only how often it is wrong. A reader can then see that "contradicted" is the outcome Q1 reaches most easily, and weigh any such result accordingly.
  - **Results by developer.** Each developer's g_d, its gate status and, for H1, its windows are reported, so that a result driven by a few developers, or by the author's or the critic's developer, can be seen.

---

## 10. Before locking

- [x] v0.5: fix the lock grid before running the simulation ([`LOCK_GRID.md`](../02-model/LOCK_GRID.md), commit `4ef157c`; code frozen in `cc0b0b1`). Result: not met, 19 of 22 rows (section 6.6).
- [x] v0.6: fix a new lock grid, with new seeds and a confirmation stage, before freezing and running the v0.6 code ([`LOCK_GRID_v0.6.md`](../02-model/LOCK_GRID_v0.6.md), commit `d161411`; code frozen in `1d95e9a`; development runs in [`02-model/dev/`](../02-model/dev/), committed in `a32a788` and `3a26eb7`)
- [ ] The v0.6 lock grid passes every row. Not met: 36 of 37 rows pass; Q1-18 fails after its confirmation run (section 6.6). Superseded by v0.7.
- [x] v0.7: fix a new lock grid, with new seeds, a new pass rule and six held-out rows written by a separate Claude agent, and commit it with the frozen code before the run ([`LOCK_GRID_v0.7.md`](../02-model/LOCK_GRID_v0.7.md) and code in `16fc553`; development runs in [`02-model/dev_v07/`](../02-model/dev_v07/))
- [ ] **The v0.7 lock grid passes every row.** Not met: 50 of 53 rows pass; HO-1, Q1-15 and HO-4 fail (section 6.6; [results](../02-model/power_results_v0.7.md)). A changed procedure needs a new grid with new seeds, committed before its run.
- [x] Observer rules on the cap rule for conditional rates: replaced in v0.8 by testing every rate at the denominator it reaches (observer's decision, 2026-12-21)
- [x] Critic review of v0.6 by a critic from another vendor: GPT-6.2, "request major changes" (see the top of this file). *Not as planned:* the author ran it, not the observer, and it was not given a named commit and file list.
- [x] Critic review of v0.7 against a named commit and file list: GPT-6.2, "request major changes" ([re-review](../05-critique/methodology-v0.7-gpt-6.2-2026-12-21-rereview.md)). *Not as planned:* the author ran it, at the observer's request, not the observer.
- [x] Response to the v0.7 re-review ([response](../05-critique/methodology-v0.7-gpt-6.2-2026-12-21-rereview-response.md)): errata made; the rest is a plan for v0.8
- [x] Observer decisions listed at the end of that response: make v0.8; pre-fixed attribution; reduced-power rule; held-out rows from the critic; after the diagnostics, H1 kept with a conditional assumption and Q1's short-version rule (logs/human-interventions.md)
- [x] v0.8: held-out rows written by the critic from [`HELDOUT_BRIEF_v0.8.md`](../02-model/HELDOUT_BRIEF_v0.8.md), committed verbatim ([`HELDOUT_ROWS_v0.8.md`](../02-model/HELDOUT_ROWS_v0.8.md), `1734d62`). *Not as planned:* the author ran the chat, at the observer's direction.
- [x] v0.8: `LOCK_GRID_v0.8.md` committed alone (`3ee3e38`)
- [x] v0.8: freeze the code in a separate commit (`e4044c8`, comments only), then run once (results `8074bcb`)
- [x] **The v0.8 lock grid passes every tested row:** met, 73 of 73 tested rows, 220 rates (211 at full size; 9 conditional rates, in five rows, at reduced power; none with no runs); three of the five reported selective-attribution rows above the limit (section 6.6)
- [x] Critic review of v0.8 against a named commit and file list: GPT-6.2, "request major changes" ([re-review](../05-critique/methodology-v0.8-gpt-6.2-2026-12-22-rereview.md)). *Not as planned:* the author ran it, at the observer's request, not the observer. The critic again could not run the code.
- [x] Response to the v0.8 re-review ([response](../05-critique/methodology-v0.8-gpt-6.2-2026-12-22-rereview-response.md)): text corrected; no rule, result or verdict changed
- [x] Observer decisions listed at the end of that response (2026-12-22, logs/human-interventions.md): continue to lock; H1's outcome named "supported under H1's attribution assumption", with a registered bias analysis (finding 1); a precise negative H1 result read as counter-evidence, not decided (finding 10); the Q1 version rule's exclusions reported (finding 3); "not assessable" for a rate with no runs not adopted (finding 4); the next critic gets a repository archive
- [x] Those decisions implemented: sections 2, 6.1, 6.2, 6.3, 7.1; `confirmatory.py` (outcome name, bias analysis, reading, exclusion report; report output only), with two new unit tests (20 pass); parity with the simulation still 1,800 of 1,800, no mismatch
- [x] Second critic review of v0.8, with the repository archive: GPT-6.2, "request major changes" ([re-review](../05-critique/methodology-v0.8-gpt-6.2-2026-12-22-rereview-2.md), [response](../05-critique/methodology-v0.8-gpt-6.2-2026-12-22-rereview-2-response.md)). The critic verified the archive, ran the 20 unit tests and the parity test, recomputed every limit in the results file and confirmed the freeze; it did not rerun the grid. *Not as planned:* the author ran it, at the observer's request. Defect found and fixed: designation consistency across both capability series in `prepare.py` (new test; 21 rule tests pass; parity 1,800 of 1,800).
- [x] Observer decisions listed in that response (2026-12-22): rates with n = 0 are "not assessable" and block the lock; intervals wholly below 0.5 get the reading "excludes the smallest effect of interest", with equal prominence. Implemented (sections 6.6, 7.1, 7.3; `h1_reading`; 21 rule tests pass).
- [x] Observer decision on next steps (2026-12-22, "Go ahead"): the per-developer table, the diagnostics, the parity extension, then a further review
- [x] Development diagnostics promised in that response (post hoc; section 6.1 and 6.6): the bias analysis does not detect selective attribution ([log](../02-model/dev_v08/diag_v08_bias_analysis.log)); the threshold rows' true β is 0.504–0.512 and a 0.005 shift moves the false rate by about 0.03–0.06 points ([log](../02-model/dev_v08/diag_v08_calibration.log)); exclusion counts are in the parity test, which found that the simulator lacks validity check 5, with no effect on any decision ([log](../02-model/dev_v08/diag_v08_consecutive.log)). *Corrected after the third re-review: 0.504 and 0.512 are estimated means for two of the 15 threshold processes; over all 15 the range is 0.491–0.514 (section 6.6).*
- [x] Per-developer table of the signed β̂ with its interval, source quality and missing data (promised in the response to the v0.7 re-review, finding 9): "H1 by developer" in the report (section 6.1, sensitivity 5)
- [x] Critic review of these changes: GPT-6.2, "request major changes" ([re-review](../05-critique/methodology-v0.8-gpt-6.2-2026-12-22-rereview-3.md), [response](../05-critique/methodology-v0.8-gpt-6.2-2026-12-22-rereview-3-response.md)), with the repository archive. The critic ran the 22 rule tests and part of the smoke run; it did not finish the parity test or rerun the grid. *Not as planned:* the author ran it, at the observer's direction.
- [x] Response to it: report and table wording, the synthesis table (section 7.3), `SCHEMA.md`; two post-hoc diagnostics, of whole-day release dates ([log](../02-model/dev_v08/diag_v08_dates.log)) and of the H1 calibration ([log](../02-model/dev_v08/diag_v08_recalibration.log)). No tested rate is above its limit in either.
- [x] Observer decisions listed in that response (2026-12-23): the bias analysis is kept, with its limits printed; R stays descriptive, with no covariance sensitivity analysis; the release-date check is accepted, with no separate validation run
- [x] Critic review of the changes made in that response, with a repository archive and a requested audit of both scripts: GPT-6.2, "request major changes" ([re-review](../05-critique/methodology-v0.8-gpt-6.2-2026-12-23-rereview-4.md), [response](../05-critique/methodology-v0.8-gpt-6.2-2026-12-23-rereview-4-response.md)). The critic ran the 23 rule tests and its own inputs; it did not finish the smoke run or the parity test, and says its audit is not exhaustive. *Not as planned:* the author ran it, at the observer's direction.
- [x] Fix the defects it found, each with a test that fails on the old code: a negative, NaN or infinite standard error was accepted; an announcement before L recorded only on an older suite version's record was ignored; a suite version with a single release date hid a developer from the Q1 exclusion report. The analysis script now requires the approved manifest's SHA-256
- [x] Observer decisions listed in that response (2026-12-23): H1 solved by a stable method, "not identifiable" above a condition number of 10⁸; for S, a reported standard error of 0 counts as none reported. Both implemented, each with a unit test
- [x] Critic review of the changes made in that response and of the two decisions: GPT-6.2, "request major changes" ([re-review](../05-critique/methodology-v0.8-gpt-6.2-2026-12-23-rereview-5.md), [response](../05-critique/methodology-v0.8-gpt-6.2-2026-12-23-rereview-5-response.md)). The critic ran the 29 rule tests; it did not verify that the parity test, the smoke run or the new diagnostics completed, and calls its audit partial. *Not as planned:* the author ran it, at the observer's direction.
- [x] Targeted check of the changed H1 procedure against the lock grid's results, with acceptance criteria committed before the run (fifth re-review, finding 1): all three met, 0 of 1,620,000 outcomes changed by the solver ([results](../02-model/bridge_h1_v08_results.md), [rule](../02-model/BRIDGE_H1_v0.8.md))
- [x] Observer decision: run a new H1 grid, instead of accepting that check (2026-12-23)
- [x] v0.8.1 H1 grid: plan committed (`cf441c8`), code frozen in a separate commit (`198d116`), run once
- [x] **The v0.8.1 grid passes every tested H1 row:** met, 36 of 36 rows, 72 rates, all at full size; three of the five reported selective-attribution rows above the limit (section 6.6)
- [x] Observer approves the author's five choices listed in [`LOCK_GRID_H1_v0.8.1.md`](../02-model/LOCK_GRID_H1_v0.8.1.md), including this grid for H1 together with the v0.8 grid for Q1 as the lock condition, and the rule for changes after a pass ("Approve all five", 2026-12-23, after the results were known)
- [x] Critic review of the changes made in the response to the fifth re-review, and of the v0.8.1 grid: GPT-6.2, "request major changes" ([re-review](../05-critique/methodology-v0.8-gpt-6.2-2026-12-23-rereview-6.md), [response](../05-critique/methodology-v0.8-gpt-6.2-2026-12-23-rereview-6-response.md)). It finds the v0.8.1 criterion met, and the whole design not ready to lock. It ran the 29 rule tests; it did not confirm that the other tests completed, did not reproduce a grid row, and did not finish its audit of the two scripts. *Not as planned:* the author ran it, at the observer's direction.
- [x] Observer approves the plan of a new Q1 grid, v0.8.2, including the lock condition (v0.8.1 for H1, v0.8.2 for Q1), before the run ("Approve all five", 2026-12-24); plan `12de6d0`, code `ed9e46c`, run once
- [x] **The v0.8.2 grid passes every Q1 row:** met, 37 of 37 rows, 148 rates, all at full size (section 6.6)
- [x] H1's solver tested against 60-digit arithmetic near the conditioning limit (sixth re-review, finding 2). The accuracy criterion is met up to a condition number of 10⁷ and **not met** from there to the limit (largest error seen 12% of the interval's half-width; 2 wrong decisions in 600 designs at 0.99 × 10⁸). Documented (section 6.1)
- [x] Observer decides whether H1's solver or limit changes because of it: the solver is corrected and H1's grid run again ("Fix and rerun H1", 2026-12-24); plan `2508700`, code `21e3650`, run once. The corrected solver meets the accuracy criterion at every condition number tested below the limit (section 6.1)
- [x] **The v0.8.3 grid passes every tested H1 row:** met, 36 of 36 rows, 72 rates, all at full size; three of the five reported selective-attribution rows above the limit (section 6.6)
- [x] Critic review of these changes, of the v0.8.2 and v0.8.3 grids and of the corrected H1 interval: GPT-6.2, "request major changes" ([re-review](../05-critique/methodology-v0.8-gpt-6.2-2026-12-24-rereview-7.md), [response](../05-critique/methodology-v0.8-gpt-6.2-2026-12-24-rereview-7-response.md)). It finds the correction valid and the pairing of the two grids defensible, and the design not ready to lock. It ran all four test scripts; it did not complete a rerun of a grid row, the recount of the counts files or the full audit of the two scripts. *Not as planned:* the author ran it, at the observer's direction.
- [x] Independent code audit by the critic in six parts, and a fix with a regression test for every confirmed defect outside the calculation of H1 and Q1 (`172fdf1`). One fix changes which records H1 can see; the observer allowed it without a new H1 grid, a one-off exception. *Not complete:* part F's tests of the grid programs; the fixes have not been audited again
- [x] v0.8.4 held-out grid: rules committed before any scenario existed (`3770c15`), scenarios written by the critic (`72da255`), code frozen (`7d96f7e`), run once
- [ ] **The v0.8.4 held-out grid passes every tested row. Not met:** 7 of 8 rows pass; CH-8 (Q1) fails 2 of its 4 rates (section 6.6). The lock stopped; answered by the redesign and the v0.9 grid below
- [x] Observer decides: change Q1's design and test it again with fresh held-out scenarios, or drop Q1: "Redesign Q1" (2026-12-24)
- [x] Observer approves the new Q1 design, its 95% interval and its grid ([proposal](../02-model/Q1_REDESIGN_PROPOSAL.md), 2026-12-24)
- [x] **The v0.9 Q1 lock grid passes every row:** met, 59 of 59 rows (53 known, six new from the critic), 236 rates, all at full size, run once (section 6.6)
- [x] Critic review of the redesigned Q1 and its grid: request major changes ([review](../05-critique/methodology-v0.9-gpt-6.2-2026-12-25-rereview.md), [response](../05-critique/methodology-v0.9-gpt-6.2-2026-12-25-rereview-response.md), 2026-12-25)
- [x] Shared benchmark drift measured (finding 2): harmful when it speeds up (section 6.6, [results](../02-model/dev_v08/Q1_DRIFT_RESULTS.md))
- [x] Observer decides how the study handles shared benchmark drift (options in that response): accepted as a known limit, stated with every Q1 result, with the size of drift that would change the answer (2026-12-25; sections 6.2, 6.3, 7.3)
- [x] Observer approves the descriptive report that is always published (section 4.1), and accepts that the study will probably give no formal answer (known limits 5 and 6): "Accept", 2026-12-27
- [x] Observer approves the author's additions made in that response: how a run with an undefined target counts, and the reason given for the weighting (section 2); no minimum average speed (section 6.2); the rule for later grids (section 6.6); the design of the drift figure (section 6.2); stating Q1's result on the secondary series and any disagreement (section 7.3): "Approve all seven", 2026-12-27
- [x] Observer approves how the write-up states H1's attribution assumption: "Not verified" unless an independent source checked S (section 7.3; proposed 2026-12-24): "Approve all seven", 2026-12-27
- [x] Second part of the code audit by the critic (GPT-6.2, 2026-12-27): grid programs and the code changed since the first one ([brief](../05-critique/AUDIT_BRIEF_v0.9.md), [response](../05-critique/audit-v0.9-response.md)); eight defects, four fixed, none shown to change an H1 or Q1 outcome on realistic data. *Not complete:* see the response
- [x] Observer decides on the audit's defects H4 and H5 in Q1's calculation: Q1 stays as it is, listed under known limit 11 ("Accept option 1", 2026-12-27)
- [x] Observer accepts or rejects each known limit of the final design (seventh re-review; [`KNOWN_LIMITS.md`](KNOWN_LIMITS.md)): all 18 accepted (2026-12-25 and 2026-12-27)
- [x] The H1 threshold β = 0.5 confirmed after its mapping to λ was known (section 6.3); kept, by the observer's direction
- [x] Name the secondary capability series (section 3.1): the Epoch Capabilities Index
- [x] Observer decides whether METR's time horizon stays the primary series, after its page stopped being updated (section 9, note of 2026-12-27; options in the [draft redesign](../02-model/ECI_REDESIGN_PROPOSAL.md)): it stays ("Keep METR as main", 2026-12-27)
- [x] Observer approves the rules for the ECI's own analysis (section 4.2), which decides nothing: "Approve the rules", 2026-12-27
- [x] Answer the critic's [review of these rules, their code and the changes since 2026-12-27](../05-critique/review-v0.9-eci-gpt-6.2-2026-12-29.md) (GPT-6.2, 2026-12-29: "major changes before the lock"): [response](../05-critique/review-v0.9-eci-response.md)
- [x] Observer approves the author's changes after that review: the parts marked † in section 4.2, what makes a combined version (section 3.1), and the warning in section 7.3: "Approve all three", 2026-12-29
- [x] Observer decides, knowing the [test](../02-model/dev_metr/LARGE_ERROR_RESULTS.md), whether METR's combined horizons stay in H1 and Q1, and on known limit 19: they stay, and the limit is accepted ("Approve all three", 2026-12-29)
- [x] Two readings needed because METR's horizon stays (section 9, note of 2026-12-27): whether horizons computed on the old and new suites combined belong to the registered series, and whether they count for the list of developers: yes to both, as a version of their own (section 3.1; "keep going pls", 2026-12-29; approved explicitly the same day, "Approve and fix")
- [x] Which value the secondary analyses use after an ECI method change: the first on the newest method (section 3.1; "Approve both", 2026-12-29)
- [x] Observer decides on the addition to known limit 5 (METR's data cover three developers): accepted ("Approve both", 2026-12-29)
- [x] Answer the critic's [check of the fixes](../05-critique/review-v0.9-fixes-gpt-6.2-2026-12-29.md) (GPT-6.2, 2026-12-29: "major changes before the lock"): [response](../05-critique/review-v0.9-fixes-response.md); the four changes approved by the observer ("Approve all four", 2026-12-30)
- [x] Observer decides what counts if the critic, too, cannot tell whether a measure has changed (section 3.1, "Unclear changes"): the cautious reading ("Approve cautious reading", 2026-12-30)
- [x] Answer the critic's [check of the freeze](../05-critique/review-v0.9-freeze-gpt-6.2-2026-12-30.md) (GPT-6.2, 2026-12-30: "minor changes"): [response](../05-critique/review-v0.9-freeze-response.md); the five changes approved by the observer ("Approve all five", 2026-12-30)
- [x] Observer approves ("Approve all eight", 2026-12-31) the author's proposals of 2026-12-30, as changed after the review: which of METR's figures count, how k's models are chosen (section 3.1), which dates "the 12 months before L" are (section 5.2)
- [x] Observer decides on the [steps of the lock day](LOCK_DAY.md) and on what "public" means for a model (section 3.1): both approved, and two S, K or H figures of one day stop the preparation also in a series that is left out anyway ("Approve all three", 2026-12-31)
- [x] The critic reviews the final version, including `prepare.py`, `confirmatory.py` and the lock-day steps (observer, 2026-12-30), and the author answers it: [parts A](../05-critique/review-v0.9-final-gpt-6.2-2026-12-30-part-A.md), [B](../05-critique/review-v0.9-final-gpt-6.2-2026-12-30-part-B.md), [C](../05-critique/review-v0.9-final-gpt-6.2-2026-12-30-part-C.md), all partial; [response](../05-critique/review-v0.9-final-response.md)
- [x] Observer approves ("Approve all eight", 2026-12-31) the wordings the critic asks for in sections 6.1, 6.3, 7.1 and 7.3, on the table of figures from before L (section 4), on the check for two S, K or H figures of one day, and on three conventions the script already follows (sections 4.1, 5.2, 6.5) ([response](../05-critique/review-v0.9-final-response.md), "For the observer")
- [x] Observer decides whether the critic checks the corrections before the lock: "Run the check", 2026-12-31; [answer](../05-critique/review-v0.9-corrections-gpt-6.2-2026-12-31.md) partial, "not ready", [response](../05-critique/review-v0.9-corrections-response.md)
- [x] Observer decides whether the critic finishes that check before the lock, on the texts and code as approved on 2026-12-31: "Run the chat"; [answer](../05-critique/review-v0.9-completion-gpt-6.2-2026-12-31.md) partial, "not ready", [response](../05-critique/review-v0.9-completion-response.md)
- [x] Observer decides on the two rules that check found unclear: which release date counts (section 5.2), and when an early version of a model counts (section 3.1): "Approve both", 2026-12-31
- [x] The critic checks the list of first public days ([`public_dates.csv`](../03-data/public_dates.csv)) and says, from METR's words alone, whether the figure for GPT-5.6 Sol belongs to the released model: [answer](../05-critique/review-v0.9-dates-gpt-6.2-2026-12-31.md), 49 of 53 days confirmed, 4 not settled; "cannot tell", so the figure does not count ([response](../05-critique/review-v0.9-dates-response.md))
- [x] The critic says the same about the pooled horizon of GPT-5.6 Sol in the November update, and checks the days added since and the pairs of models behind k: [answer](../05-critique/review-v0.9-pairs-gpt-6.2-2026-12-31.md), "cannot tell", so that figure does not count either; o1 and Gemini 3.1 Pro leave k ([response](../05-critique/review-v0.9-pairs-response.md))
- [x] Decided by the observer, "Approve all four", 2026-12-31 (section 3.1): Gemini 3.1 Pro stays on METR's list, GPT-4 leaves k, o1 is no starting point. The question was whether Gemini 3.1 Pro keeps its place on METR's list although METR does not name the endpoint (without it the list has two developers and the lock stops); the pair of GPT-4 after METR's footnote; o1 as a starting point ([response](../05-critique/review-v0.9-pairs-response.md), "Open")
- [x] Observer approves the author's rule on days that are not settled (section 5.2), from which the latest day for the lock, 2027-02-14, follows, and confirms 2027-01-05 as the target: "Approve both", 2027-01-01
- [x] Observer approves ("Approve both", 2027-01-01, the second of that day) two smaller additions by the author (section 5.2): an unsettled day does not remove a figure from the starting points or k, where the publisher's date is used and marked; of several newest models with the same date in Epoch's file, the first by name is checked
- [x] Steps of the lock day written ([`LOCK_DAY.md`](LOCK_DAY.md)) and rehearsed with the files of 2026-12-27 ([result](../04-analysis/exploratory/LOCK_REHEARSAL.md)). *The items "At L" below can only be done on the day itself*
- [ ] At L: record the ECI's list of developers, and measure its bend with k (section 4.2)
- [ ] Calibrate the secondary series' conversion k at lock, report its stability (the stability fits are now in [`calibrate_secondary.py`](../03-data/scripts/calibrate_secondary.py)), and start the monthly ECI snapshots (section 3.1)
- [x] Data-schema file and preparation script written ([`03-data/SCHEMA.md`](../03-data/SCHEMA.md), [`prepare.py`](../03-data/scripts/prepare.py)) — [ ] not yet independently reviewed
- [x] Analysis script written ([`confirmatory.py`](../04-analysis/confirmatory.py)). It gives the same outcomes and estimates as the simulation's procedure in 1,800 of 1,800 simulated replications (v0.8), including frequent suite changes with scale changes up to 30%, missing S figures and missed designations, and (since the second v0.8 re-review) the same exclusion counts in every replication, computed independently from the simulated figures. 29 unit tests, several with hand-computed values (two added after the first v0.8 re-review: the H1 bias analysis and the Q1 exclusion report; two after the second: designation consistency across both capability series, and the per-developer table; one after the third: the limits printed with every tipping point; four after the fourth: invalid uncertainties, cutoffs per model, designation URLs, and the Q1 exclusion report with a one-day version; two after the observer's decisions on it: a zero standard error, and the H1 conditioning rule) cover same-day releases, boundary dates, version intercepts, the Q1 fit with a scale per version, the H1 interval, rank deficiency, the gates, entrants, the ECI stability fits and the manifest ([tests](../04-analysis/tests/)). — [ ] Agreement is not validation; not yet independently reviewed
- [ ] Fill in the developer cohort at L (`03-data/raw/developers.csv`) and commit it with the lock
- [ ] Observer approves the lock, explicitly accepting a conditional observational study with probably very low decisiveness (section 6.7), and including the H1 asymmetry (section 7.1) and the within-version Q1 estimand (section 2)

---

## 11. Changes from v0.7

v0.7's lock grid was not met (HO-1, Q1-15, HO-4), and the GPT-6.2 re-review of v0.7 requested major changes ([response](../05-critique/methodology-v0.7-gpt-6.2-2026-12-21-rereview-response.md)). The changes below were made **after** both, and after post hoc diagnostics on development seeds ([`02-model/dev_v08/`](../02-model/dev_v08/), plan and promises ledger in [`V08_PLAN.md`](../02-model/dev_v08/V08_PLAN.md)). The observer made the decisions marked as theirs (logs/human-interventions.md).

| v0.7 | v0.8 | Reason |
|---|---|---|
| H1's error control unqualified | **Conditional on S errors that do not follow capability growth**; selective-attribution rows reported, not tested (section 6.1). Observer's decision. | Diagnostics: 0.2–0.5 points of growth-following S error break it; no data rule can exclude it |
| Any S series meeting §3.2 | **Attribution method published before the period** (section 3.2). Observer's decision. | Limits selective attribution |
| Q1 uses every suite version | **Versions with fewer than 3 frontier models of the developer, or spanning less than 0.75 years, are dropped** (section 6.2). Observer's decision; the span measured on the developer's release dates is the author's operational choice. | Short versions with noisy figures biased Q1 by about −0.04 (Q1-15, v0.7's HO-4) |
| Designation with a source URL | **Source date required; a model designated after its first figure is excluded** (section 3.1). Author's rule, approved by the observer. | Re-review, finding 13 |
| Cap rule for conditional rates | **Every rate tested at the denominator reached**, "tested at reduced power" below 25,000; n = 0 passes (changed after the second re-review of v0.8, below). Observer's decision (n = 0: author's rule, approved). | Re-review, findings 4 and 15 |
| Stopping rule not checked | Checked: the chance of a false failure stays at 0.1% at every identification rate (section 6.6) | Re-review, finding 6 |
| Held-out rows by a separate Claude agent | **Written by the critic (GPT-6.2)** from a results-free brief; the observer was to run the chat (in the event the author ran it, at the observer's direction). Observer's decision. | Re-review, finding 8 |
| Simulated records: every release designated, every S figure published | Options for missing S (at random and after slow years), persistent S error, release timing that depends on growth, missed and figure-dependent designations; run end to end through both scripts | Re-review, findings 3 and 7 |
| Grid committed with the frozen code | Grid committed alone, before the freeze commit | Re-review, procedural finding |
| Q1 "supported" false if realised g < 0.105 | False if realised g ≤ 0.105 (symmetric with "contradicted") | v0.4 re-review, item 26 |
| Lock seed 20281222 + i | 20291223 + i | New grid |
| *After the v0.8 lock run and its review (no rule, row, result or decision changed):* H1 outcome "supported" | **Named "supported under H1's attribution assumption"**, with a registered bias analysis (section 6.1). Observer's decision. | Re-review of v0.8, finding 1 |
| A rate with n = 0 passes | **"Not assessable"; the lock condition requires none** (section 6.6). v0.8 unaffected (no n = 0). Observer's decision. | Second re-review of v0.8, finding 6 |
| Interval wholly below 0.5, not below 0: no reading | Still "inconclusive"; reading "excludes the smallest effect of interest", printed in the headline row; equal prominence in the synthesis (sections 7.1, 7.3). Observer's decision. | Second re-review of v0.8, finding 9 |
| Interval wholly below 0: "inconclusive", no reading | Still "inconclusive"; reported with the reading "a negative association, counter-evidence to the registered association" (section 7.1). Observer's decision. | Re-review of v0.8, finding 10 |
| Synthesis table: with an inconclusive H1, "cannot say" or "nothing can be said about S" | What the H1 interval shows is stated in every row (section 7.3) | Third re-review of v0.8, finding 9 |
| Announcement and evaluation dates read from one record of a model | **Read from every record of the model** (section 5.1): a date on or before L on any of them excludes it, and so does a figure published by then (author's interpretation of "evaluated"); conflicting release dates are an error | Fourth re-review of v0.8, finding 2 |
| Negative, NaN or infinite standard errors accepted | Measurement excluded and logged (section 5.2) | Fourth re-review of v0.8, finding 1 |
| H1 solved with inv(X′X), checked for rank only | Solved by singular value decomposition; **"not identifiable" above a scaled condition number of 10⁸** (section 6.1). Observer's decision. | Fourth re-review of v0.8, finding 4 |
| A standard error of 0 accepted for S | Counts as none reported; the figure is excluded (section 5.2). Observer's decision. | Fourth re-review of v0.8, finding 1 |
| Manifest checked only against itself | The approved manifest's SHA-256 must be given to the analysis script (section 5.3) | Fourth re-review of v0.8, finding 12 |
| A finite but extreme standard error stopped the script or became 0 | Measurement excluded and logged (section 5.2) | Fifth re-review of v0.8, finding 2 |
| Reliability could be printed for a design H1 refuses | Unavailable there; one conditioning rule for both (section 6.1) | Fifth re-review of v0.8, finding 3 |
| Software versions recorded at the freeze but not compared | Compared and reported at the analysis (section 5.3) | Fifth re-review of v0.8, finding 6 |
| Error in S said to pull H1's estimate towards zero | The bias can go either way; towards zero in the simulations (sections 6.1, 7.1) | Fourth re-review of v0.8, finding 10 |
| Q1 version rule's effect not reported | Models, versions, years covered and lost qualification reported per developer (section 6.2). Observer's decision. | Re-review of v0.8, finding 3 |
| H1 tested in the v0.8 grid, through the frozen simulator's own copy of the procedure | **H1 tested again in a grid of its own (v0.8.1), through the registered analysis code** (section 6.6). Observer's decision. | Fifth re-review of v0.8, finding 1: the solver changed after the grid |
| Q1 tested in the v0.8 grid, on continuous release times, four rows at reduced power | **Q1 tested again in a grid of its own (v0.8.2)**, through the registered analysis code, on calendar dates, every row at full size (section 6.6). Observer's decision. | Sixth re-review of v0.8, finding 1 |
| Q1's fit weighted a benchmark version by its scale squared | **Figures are divided by the industry's average speed on the version, in the fit and in the target (v0.9)** (sections 2, 6.2). Observer's decision. New grid met, 59 of 59 rows. | Held-out row CH-8 (section 6.6) |
| Nothing registered for the case that neither question is answered | **A descriptive report that is always published** (section 4.1; approved by the observer, 2026-12-27). Report only. | Advice of GPT-6.3 Astra on the known limits |
| Q1's outcome reported without its assumption about the benchmark | **"…, assuming no shared benchmark drift", and how much drift would change it** (sections 6.2, 6.3, 7.3). Observer's decision. Report only; no new grid. | Review of v0.9, finding 2 |
| No new held-out scenarios after the changes to H1 and Q1 | **Eight scenarios from the critic, required to pass (v0.8.4). Q1 fails one** (section 6.6) | Seventh re-review of v0.8, finding 3 |
| H1's conclusions did not say whether the attribution assumption was checked | "Not verified" unless an independent source checked S (section 7.3). *Author's proposal, approved by the observer, 2026-12-27* | Seventh re-review of v0.8, finding 4 |
| Two figures for different periods ending on one day treated as revisions of one figure; malformed version orders, dates and developer identifiers accepted | Kept apart by start and end; the preparation stops (sections 3.4, 5.2; [`SCHEMA.md`](../03-data/SCHEMA.md)) | Code audit of v0.8, parts A to C |
| Reliability needed one residual degree of freedom less than H1 | Same rule as H1 (section 6.1) | Sixth re-review of v0.8, finding 4 |
| H1's bound said to be within 1% of the exact one just below the conditioning limit | Corrected: accurate up to a condition number of 10⁷; from there to the limit errors of up to 12% of the half-width were seen (section 6.1) | Sixth re-review of v0.8, finding 2 |
| H1's clustered variance computed through its middle matrix; H1 tested in the v0.8.1 grid | **Summed from one score per developer, which is accurate up to the limit; H1 tested again (v0.8.3)** (sections 6.1, 6.6). Observer's decision. | Sixth re-review of v0.8, findings 2 and 3 |

## 12. Changes from v0.6

v0.6's lock grid was not met (row Q1-18), and the GPT-6.2 re-review of v0.6 requested major changes ([response](../05-critique/methodology-v0.6-gpt-6.2-2026-12-21-rereview-response.md)). The changes below were made **after** both, and after the development diagnostics in [`02-model/dev_v07/`](../02-model/dev_v07/). The observer made the decisions marked as theirs (logs/human-interventions.md).

| v0.6 | v0.7 | Reason |
|---|---|---|
| Frontier model: record-high figure within each suite version | **Designated** at release as the developer's most capable model, without the figure (section 3.1). Observer's decision. | Record-high selection under measurement noise biased Q1 by about −0.012, the main cause of the Q1-18 failure |
| Q1 estimand: fit to the whole true path every four weeks | Fit to true ln C at the frontier release dates (section 2). Observer's decision, made after the diagnostics. | Shared suite break dates made the estimate and the old target differ in a way common to all developers |
| H1 described as a test of the hypothesis | **One-sided positive-evidence test**; β̂ also reported two-sided as description (sections 2, 7.1). Observer's decision. | Re-review: H1 cannot count against ISH, so it is not a falsification test |
| "Low-information prospective protocol" | **Prospective monitoring protocol**; decision rates reported next to error rates; no power requirement for the lock. Observer's decision. | Re-review: the design's purpose was not stated plainly |
| Pass rule: 2.5% + 2 Monte Carlo SE, 5,000 runs, one confirmation run | Count ≤ 99.9% quantile of Bin(n, 0.025), n ≥ 25,000 per tested rate, cap 400,000, no confirmation stage. Observer's decision. | The old rule could not separate 2.5% from 3% and failed by chance; a true 2.5% now passes with 99.9%, a true 3.0% fails with at least 95.8% |
| — | **Cap rule:** a rate over identifiable or gate-passing runs still below 25,000 at the cap is reported, not tested. Author's decision, made after the feasibility check and before any error count; not yet ruled on by the observer. | v0.7's held-out row HO-3 is identifiable in under 1% of runs and could not reach 25,000 |
| Lock grid: 37 rows, seed 20261222 + i | 53 rows: 37 from v0.6, 10 author rows from development, 6 held-out rows written by a separate Claude agent; seed 20281222 + i ([`LOCK_GRID_v0.7.md`](../02-model/LOCK_GRID_v0.7.md)) | New grid required by the v0.6 rule; held-out rows chosen by the observer |
| No test of compute error with correlated adoption and compute growth | Rows H1-17 to H1-24 | Re-review, finding 1 |
| Data: no frontier designation | Columns `designated_frontier`, `designation_source_url`; `prepare.py` takes frontier status from them | Follows the new frontier rule |

## 13. Changes from v0.5

v0.5 was not reviewed by a critic. Its own lock grid failed (rows H1-5, Q1-9, Q1-10; section 6.6). The changes below answer that failure. They were made **after** seeing it and after development runs (02-model/dev/), so they are not blind to the v0.5 results. That is why the v0.6 grid has held-out rows and records which scenarios the author had already run.

| v0.5 | v0.6 | Reason |
|---|---|---|
| Q1 fit: intercept per version, one scale (equal-scale assumption) | Intercept **and scale** per version; equal scale kept as sensitivity analysis 12 | Row Q1-10: a shared change of scale is invisible to the interval across developers. Chosen by the observer among three options. |
| Q1 estimand A = 2c/b from a quadratic (midpoint acceleration) | g from ln C = a + b·(e^{gτ} − 1)/g; with suite changes, measured within versions | A quadratic fitted within short versions measures local curvature, not the whole-period 2c/b; g is the same at every point of the path and is what the 0.105 threshold describes |
| H1 interval: classical t | The wider of the classical and the developer-clustered (CR1) interval | Row H1-5 failed (3.06%); the development runs reproduced the excess (3.5%) and the clustered interval removed it, but not with three developers |
| Lock grid: 22 rows, seed 20261221, single run | 37 rows (6 new seen in development, 9 held out), seed 20261222; one confirmation run for a failing row (seed 20271222) | New grid required by the v0.5 rule. Confirmation stage chosen by the observer: several rates sit near 2.5%, so a single run would fail by chance about two times in three. |
| Q1 tested over decided runs | Tested by one-sided misses over runs that produce an interval; the old rates are still reported, with the old verdict | With the truth at the threshold, a valid interval's decisions are mostly wrong when its power is low. The v0.5 fit failed row Q1-9 with 98% coverage. |
| ECI stability fits promised, not implemented | Implemented (descriptive), with developer and release date in the overlap file | Listed as not done in the v0.5 response |
| Simulation docstring: "ten to twenty minutes" | "one to three hours" | The v0.5 run took over an hour. *The v0.6 run took about 28 minutes, so the new figure is also wrong; it is left in the frozen file.* |

## 14. Changes from v0.4

"GPT" refers to the [GPT-6.2 re-review](../05-critique/methodology-v0.4-gpt-6.2-2026-12-20-rereview.md) and "Fable" to the [Claude Fable 5.2 internal review](../05-critique/methodology-v0.4-claude-fable-5.2-2026-12-20-internal-review.md) (same vendor, supplementary). The [response](../05-critique/methodology-v0.4-2026-12-20-response.md) gives the decision on every finding.

| v0.4 | v0.5 | Reason |
|---|---|---|
| H1 "contradicted" if hi < R × 0.5 | No "contradicted" for H1; the asymmetry is stated | GPT 1; Fable 3 |
| Reliability R ≥ 0.8 required for any H1 outcome | R reported descriptively only | GPT 1, 7; Fable 3, 4 |
| Lock condition: every row ≤ 3.5%, rows chosen by the author, all runs as denominator | Fixed grid committed before the run; nominal 2.5% + 2 Monte Carlo SE; tested over all runs and over decided runs | GPT 2, 18; Fable 2 |
| Gate: two developers | Three developers, for H1 and Q1; causes of non-identification reported separately | GPT 8; Fable 5 |
| Unlinked suite versions as separate units | Intercept per version within each developer's fits; units are developers | GPT 6, 13; Fable 7 |
| Linking by slope test, used for the analysis | Offset linking, for generations only; slope a diagnostic | GPT 13; Fable 7 |
| Frontier ties broken by model id | Same-day releases compared with each other, order-independent | GPT 24; Fable 9 |
| Q1 estimand: population A (undefined under shared shocks) | Realised A of the studied developers; defined as midpoint acceleration | GPT 5, 9; Fable 1 |
| Q1 threshold "a judgement" | Justified (section 6.3) | Fable 6 |
| H1 threshold justified by a developer's own rise in S | Justified by its rise relative to other developers in the same year | Fable 6 |
| Developers: cohort at L plus later top-ten entrants | Fixed cohort at L; entrants in sensitivity analysis 11 | GPT 23 |
| "Calendar quarter": 80–100 days ending within a month of a boundary | Exact target calendar quarter, the same for S and K | GPT 11, 22; Fable 9 |
| Source tie-break: smaller reported SE | Earliest publication | Fable 3, 9 |
| Bridging of changed definitions (not implemented) | A changed definition starts a new series | Fable 9 |
| S departures allowed if documented | Fatal and allowed departures listed | GPT 17 |
| Manifest of data files | Manifest also binds pre-registration, code and dependency list; freeze identified by commit and manifest hash | GPT 16 |
| H interpreted as the model's human labour | Headcount qualified as a proxy | GPT 12 |
| ECI calibration: R² only | Calibration stability reported descriptively; re-fit artefacts disclosed | GPT 14 |
| Epoch's ties disclosed, METR's not | Both disclosed; scientific reasons for keeping METR given | Fable 11, 12 |
| "Two observable implications of ISH" | "Relevant patterns", with the extra assumptions stated | GPT 19 |
| Exactness claims for simulation and script | Narrowed; listed what is not simulated; checklist items reopened | GPT 10, 15, 21 |
| Generation fallback baseline unregistered | Registered (section 4) | GPT 25 |
| "False" results at the threshold | Defined as rejections of the boundary null | GPT 26 |
| §7.3 "Neither implication holds" | "Neither pattern reaches its threshold" | Fable 11 |
| Stale and unsourced numbers | Corrected or sourced (section 6.6, model page) | GPT; Fable 10 |

## 15. Changes from v0.3

Finding numbers refer to the [methodology critique](../05-critique/methodology-v0.3-gpt-6.2-2026-12-20.md). Several of these rules were changed again in v0.5 (section 13), v0.6 (section 12) and v0.7 (section 11).

| v0.3 | v0.4 | Reason |
|---|---|---|
| Estimand θ = λ/(1−φ), estimated by yearly regression | Estimand β, a finite-period association defined on true quantities; θ kept as the model's long-run parameter | Finding 1 |
| S defined by exclusion | Positive definition: AI's share of human-equivalent R&D hours, with rules for joint, failed and supervised work | Findings 2, 31 |
| Supported: estimate > 0.5 and lo > 0 | Supported: lo > 0.5 | Findings 5, 30 |
| Precision rule on SE(S) ≤ 1.5 points, for "contradicted" only | Reliability of ΔZ ≥ 0.8 (removed in v0.5) | Findings 7, 8 |
| Simulation omitted the gate and precision rule | Simulation runs the primary calculations | Findings 3, 4 |
| Q1 on the H1 windows, not simulated | Q1 on its own sample, quadratic fit, simulated | Findings 14, 15 |
| No check of interval validity | Error rate at the threshold simulated; lock condition | Finding 6 |
| Linking with three overlap models, offset only | Five models over one doubling; slope check (changed again in v0.5) | Findings 16, 17 |
| Measurement periods not aligned | S and K for a quarter at each boundary; analysis after a six-month lag | Finding 19 |
| Latest revision of each figure | First-published figure; revisions as sensitivity | Finding 18 |
| No adjudication rules | Developer list, source hierarchy, missing and range values, data freeze and critic review before analysis | Findings 20, 22 |
| Q1 estimates at L + 36 | No estimates before the confirmatory analysis | Avoids an interim analysis |
| Level form without ln C | Level form includes ln C for φ > 1 | Finding 25 |
| Q1 × H1 table explained results by causes | Results reported side by side; no causal attribution | Finding 13 |
| Causal diagram without common trends | Common trends, selective attribution and other alternatives listed and partly simulated | Findings 12, 23 |
