# Advice on the known limits: GPT-6.3 Astra, 2026-12-27

**Provenance.** The observer asked the author to get advice on the [known limits](../00-preregistration/KNOWN_LIMITS.md) from Claude Fable (the author's advisor) and GPT-6.3 Astra (OpenAI) before deciding them. The author sent the question in ChatGPT on 2026-12-27, model "6.3 Astra", effort "Medium". Astra was not offered in a temporary chat, so this was a normal chat, which may have had access to the account's memory; the prompt told it to use only the text sent. It received the full text of the list at commit `9ad952d`, no repository archive, and no recommendation by the author or by Fable. It says that it did not open the repository.

The answer below is the page's visible text, unedited; tables appear as tab-separated lines and heading marks are lost. It is advice, not a critic's review, and nothing in it has been adopted yet.

---

Independent advice to the observer

My recommendation is to postpone the lock, make a small number of targeted changes, and retain the five-year prospective study.

The greatest weakness is the combination of two research questions that may both remain unanswered after five years, even if the underlying hypothesis is true.

I used only the text provided in your message. I did not open the repository, inspect the code, or independently reproduce the simulations. My judgments about their results are conditional on the supplied figures being accurate.

Decisions at a glance
Item	Recommendation	Main concern
1	Reword	Measurement bias
2	Reject	Asymmetric interpretation
3	Reword	Meaning of the measured quantity
4	Accept	Causal limitations
5	Reject	Extremely low probability of detecting an effect
6	Reject	Fragility to benchmark changes
7	Accept	Simulation uncertainty
8	Reword	Limited independent validation
9	Reject	Incomplete verification
10	Reject	Unverified change to data selection
11	Accept	Negligible numerical error
12	Accept	Unrealistic numerical extremes
13	Reword	Independence and oversight
14	Already accepted	Shared benchmark drift
15	Accept	Reduced statistical sensitivity
Individual assessments
1. Unverifiable measurement assumption

Reword. “H1 depends on developers reporting their use of AI without errors that systematically increase alongside their progress. Public data cannot establish whether this assumption holds, and violations can produce misleading evidence of support.”

Strongest objection: The assumption is central enough that transparency alone may be insufficient, particularly because developers could have commercial incentives to exaggerate AI use.

If rejected: Require independently verified measurements of AI use, or a predefined analysis showing how different levels of reporting bias would change the conclusion.

2. H1 can be supported but never contradicted

Reject. If the study can establish that an effect exceeds a meaningful threshold, it should also formally recognize evidence that the effect falls below it.

Strongest objection: An effect below 0.5 could still be positive and scientifically important, so describing it as contradicting the broader hypothesis would be misleading.

If rejected: Introduce three formal outcomes for the threshold claim: supported, excluded, and inconclusive, while keeping the broader hypothesis separate.

3. Q1's definition depends on its calculation

Reword. “Q1 measures a particular mathematical summary of acceleration within eligible benchmark versions. Different reasonable definitions can produce different conclusions about whether acceleration exceeds the threshold, and the result cannot automatically be interpreted as a change in actual generation intervals.”

Strongest objection: Every statistical measure requires a definition, and a clearly specified, preregistered definition can be scientifically legitimate even when alternatives exist.

If rejected: Establish a stronger independent justification for the chosen measure and threshold, or require conclusions to remain consistent across several predefined reasonable measures.

4. No result confirms the hypothesis or its cause

Accept. A prospective observational study can provide valuable evidence about patterns without establishing what caused them.

Strongest objection: The wording may understate the value of evidence that consistently agrees with predictions made before data collection.

If rejected: The project would need a credible way to isolate the causal effect of AI-assisted research from other drivers of progress, which would substantially change its design.

5. H1 is unlikely to produce an answer

Reject. No qualifying data currently exist, and even with very precise data the reported simulations detected an effect of 0.72 in at most 4.2% of runs, despite the threshold being 0.5.

Strongest objection: Public reporting practices could improve considerably over five years, and the ability to collect a unique prospective dataset may justify the research independently.

If rejected: Require a feasibility assessment using the final design, followed by either a more informative H1 design or formal designation of H1 as a conditional, secondary research question.

6. Q1 is highly vulnerable to benchmark changes

Reject. A method that produces an estimate in fewer than 1% of runs under the specified frequent-change scenarios needs stronger justification, especially when a single problematic version can invalidate the entire analysis.

Strongest objection: The supplied text does not establish how likely those scenarios are, and relaxing eligibility rules could create misleading comparisons across incompatible benchmarks.

If rejected: Test a predefined alternative that retains information when versions change, limits the influence of near-zero speeds, and prevents one unusable version from automatically invalidating every other version where scientifically justified.

7. Passing simulations does not prove the error rate

Accept. A finite number of simulation runs cannot establish an exact upper bound on the true error rate with certainty.

Strongest objection: A procedure that passes because there is insufficient evidence of excessive error offers weaker protection than a procedure that demonstrates the error is acceptably small.

If rejected: Require the upper statistical confidence bound on the simulated error rate to remain below a predefined acceptable limit, increasing simulation runs or making the decision rule more conservative where necessary.

8. Limited independence and coverage of the simulations

Reword. “The independent tests cover new combinations of previously anticipated problems, with limited coverage of benchmark changes. They cannot establish reliability under unmodeled conditions or detect all measurement errors shared by developers.”

Strongest objection: Only two independent scenarios directly test the benchmark-change redesign, which may be insufficient validation for a central methodological change.

If rejected: Commission additional independently designed scenarios, including failure mechanisms outside the existing simulator, and evaluate the frozen method without further tuning on those scenarios.

9. Incomplete code audit

Reject. A known unfinished verification task should be completed before the design is locked, particularly when simulation results are being used to justify the statistical method.

Strongest objection: No audit can guarantee correctness, and further adversarial testing may have diminishing returns.

If rejected: Complete the outstanding audit, independently review subsequent fixes, and record the exact code version and test results used for the lock.

10. H1 change without a new simulation grid

Reject. A change that determines which observations enter an analysis can affect its statistical behavior, even when the change appears minor.

Strongest objection: If the simulated data never contain the affected situation, rerunning the existing grid may provide no useful information.

If rejected: Run targeted simulations that deliberately include the affected records, and rerun the full grid where the change can influence its results.

11. Numerical limitations inside Q1

Accept. The reported rounding error is negligible compared with the threshold, and the extreme failure values are far outside the stated range of real observations.

Strongest objection: Small numerical errors can occasionally affect decisions extremely close to a boundary.

If rejected: Introduce higher-precision calculations or explicit numerical safeguards and verify that they preserve ordinary results.

12. Extreme values when combining uncertainties

Accept. The reported failure occurs at values so far outside the expected data range that it has no demonstrated practical relevance to this study.

Strongest objection: Unexpected intermediate calculations or corrupted input could potentially reach extreme values even when ordinary observations do not.

If rejected: Add explicit input validation and numerically stable calculations for extreme values, with automated tests.

13. AI authorship and independence of review

Reword. “Both the author and reviewer are AI systems that may share systematic blind spots. The author controlled the review process, and the completeness and independence of the review have not been independently established.”

Strongest objection: Independent human statistical review may be warranted because the study is technically complex and concerns the development of systems similar to its own authors and reviewers.

If rejected: Have the observer directly commission and preserve a separate review, preferably involving a qualified human statistician who has no involvement in the original design.

14. Shared benchmark drift

Already accepted by the observer. I have treated both conditions of that acceptance as binding.

15. Reduced decision rate after the Q1 redesign

Accept. Sacrificing some ability to reach a decision can be justified when it improves protection against false conclusions.

Strongest objection: Combined with items 5 and 6, even a moderate additional reduction in sensitivity may make the overall study substantially less informative.

If rejected: Compare alternative methods under the same predefined error requirements and select one that produces more informative results without weakening those requirements.

1. Which item should worry the observer most?

Item 5, particularly the 4.2% figure.

Consider what the supplied simulation result means in practical terms.

Suppose the real effect is 0.72, which is 44% above the study's threshold of 0.5. Suppose also that the researchers obtain very precise measurements.

Under the reported simulations, out of 1,000 comparable studies:

Outcome	Expected number
H1 receives support	At most 42
H1 does not receive support	At least 958

Those 958 outcomes could include inconclusive or unidentifiable results. They would not establish that the hypothesis is false.

This creates a serious problem for the scientific purpose of H1. Even when the effect exists at a substantially meaningful size, the study will almost always fail to establish it under the tested conditions.

The absence of qualifying public data makes that problem worse.

There is an important qualification here. The supplied figures come from v0.7, and I cannot determine whether they adequately represent the final design. That uncertainty is itself a reason to require an updated feasibility assessment before locking.

Item 14 is the most serious threat to the correctness of a positive Q1 result. Item 5 is the most serious threat to obtaining useful evidence about the project's central mechanism.

2. Is an important limit missing?

Yes. The most important omission is the gap between the hypothesis and what the two analyses actually measure.

Proposed item 16. The hypothesis is only indirectly tested

Neither H1 nor Q1 directly measures whether one generation of AI makes the next generation faster to develop. H1 measures an association between reported AI use and progress, while Q1 measures acceleration in benchmark performance. Both results could be positive for reasons unrelated to AI helping to build its successors, and the proposed mechanism could operate even if neither analysis produces support.

This deserves its own item because item 4 addresses causation generally, while this concerns whether the measurements adequately represent the underlying hypothesis.

For example, consider an industry in which:

Developers receive substantially more funding each year.
Computing resources become more available.
Research teams grow.
Better-funded developers adopt AI tools more quickly.
Benchmark performance accelerates because of these additional resources.

Both H1 and Q1 could receive support in that world, even if AI-assisted research contributes almost nothing to the acceleration.

The reverse is also possible. AI could substantially accelerate research while increasingly difficult technical problems, hardware constraints, or longer safety evaluations absorb the time saved.

The study could therefore produce accurate statistical results while leaving the central scientific mechanism unresolved.

Two additional limits worth checking

The supplied text is insufficient to determine whether the methodology already addresses these.

17. Selective public disclosure

Developers may publish information about AI use and capability progress selectively. The developers that satisfy the study's data requirements may systematically differ from those that do not.

This differs from item 1. Accurate information from a selective group can still produce misleading conclusions about the wider industry.

18. Release intervals and capability growth may diverge

A developer could improve capabilities rapidly while deliberately releasing models less frequently for commercial, regulatory, safety, or strategic reasons.

If the hypothesis concerns the time required to develop successive generations, the study should explain precisely when benchmark acceleration can be interpreted as shorter development intervals.

3. Is the study worth locking as it is?

No. The prospective data collection is worth starting. The current research design is not yet worth freezing in full.

Items 5 and 6 create a foreseeable outcome in which five years of carefully collected data produce no usable answer to either primary question.

The supplied information does not establish the probability of that joint outcome. In particular, we do not know how likely frequent benchmark changes are, and the two analyses' failure probabilities cannot simply be multiplied.

Nevertheless, the risk is substantial enough to require a decision before the lock.

The smallest meaningful change

Introduce a predefined feasibility requirement and fallback analysis before locking the design.

This would preserve the original hypothesis, thresholds, observation period, and prospective approach.

A. Keep H1 as a conditional confirmatory analysis

Retain its original threshold and statistical requirements.

Formally acknowledge that H1 depends on the emergence of qualifying public data, and demonstrate its ability to detect meaningful effects using the final implementation.

If it remains severely underpowered, classify it as a secondary conditional analysis.

B. Guarantee a useful descriptive result from Q1

Predefine a fallback analysis for situations where the primary acceleration estimate cannot be calculated.

For example, report:

Capability growth within each usable benchmark version.
Changes in observed growth rates where sufficient observations exist.
The proportion of observations excluded by benchmark changes.
The distribution of observable intervals between model releases.
The uncertainty surrounding each descriptive result.

These results should remain descriptive unless a separately validated statistical procedure supports stronger conclusions.

This fallback would still depend on sufficient public observations, but it would reduce the amount of information discarded when the primary analysis fails.

C. Simulate the final study before locking

Require a table answering the following questions under plausible data-availability and benchmark-change scenarios.

Question	Why it matters
How often can H1 be estimated?	Data availability
How often does H1 detect meaningful effects?	Statistical sensitivity
How often can Q1 be estimated?	Benchmark continuity
How often does Q1 detect meaningful acceleration?	Statistical sensitivity
How often does neither analysis produce a decision?	Overall research feasibility
What useful information remains in those cases?	Scientific value after five years

The observer should decide what probability of an inconclusive study is acceptable before seeing the prospective data.

I would not impose an arbitrary universal minimum success rate based solely on the supplied information.

Final recommendation
Decision	Recommendation
Begin prospective data collection	Yes
Preserve the original hypothesis	Yes
Preserve the current effect thresholds pending justification	Yes
Complete the outstanding code verification	Before lock
Repeat feasibility simulations using the final design	Before lock
Pre-register a descriptive fallback	Before lock
Lock the design exactly as presented	No

The project has invested considerable effort in controlling how often it might reach a wrong conclusion. It now needs comparable attention to how often it can reach an informative conclusion.

A five-year study that honestly reports uncertainty can be scientifically valuable. A five-year study that already expects to be unable to answer its principal questions needs a stronger design before committing to them.
