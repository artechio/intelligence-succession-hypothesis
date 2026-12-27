# Known limits, for the observer to accept or reject before the lock

**Status:** proposed by the author on 2026-12-25, extended the same day after the critic's [review of v0.9](../05-critique/methodology-v0.9-gpt-6.2-2026-12-25-rereview.md); **item 14 accepted by the observer on 2026-12-25, items 2, 4, 5, 6, 7, 11, 12 and 15 on 2026-12-27; items 1, 3, 8, 9, 10 and 13 not yet decided.** Items 5 and 6 were extended on 2026-12-27, before they were accepted.

**New or changed after that review:** items 3, 6, 8, 9, 14 and 15.

The seventh GPT-6.2 re-review of v0.8 asks for explicit acceptance of the design's limits before the lock. This is the whole list, in plain words. Accepting a limit does not remove it. It means: the study may be locked with it, and the final report must state it. Rejecting one means the design changes first.

## What a result can mean

1. **H1 rests on an assumption that nobody can check from public data.** It assumes that errors in the reported AI share of work (S) do not follow capability growth. If developers with faster progress also overstate S more, H1 can say "supported" wrongly: in 3.5–6.8% of runs with an estimate in five of the seven simulated scenarios of this kind, against a target of 2.5%.
2. **H1 can be supported but never contradicted.** An interval wholly below the threshold gets a reading ("excludes the smallest effect of interest"), not a decision.
3. **Q1 measures acceleration within a benchmark version, not over the whole period.** Versions with fewer than three frontier models of a developer, or used for less than 0.75 years, are dropped.
   **Its target is defined by its own fit:** the value the same calculation gives on the true figures. It is a summary of acceleration, not a natural constant. The redesign moved it, by 0.02–0.06 on average in simulated scenarios with shocks shared by the industry or very uneven growth, and by 0.012 or less in the others. The threshold is 0.105. In simulated scenarios close to the threshold, the old and the new target lie on different sides of it in 5–13% of runs. If a version's true average speed is not positive, the target does not exist.
4. **No result confirms the hypothesis or its cause.** The study measures associations over about five years.

## How likely an answer is

5. **H1 will most likely be "not identifiable":** no public S series meets the rules today. Even with very precise data, the v0.7 simulations reached "supported" in at most 4.2% of runs when the true effect was above the threshold (β = 0.72). With the final design it is 3.8% in the same case.
   **Neither question is likely to be answered.** In the case closest to today (no S data, ten developers, a new benchmark version every 1–2 years), neither H1 nor Q1 decides in 93–95% of simulated runs, whatever the true effect. When Q1 does decide there, a tenth to more than a third of its decisions are wrong ([calculation of 2026-12-27](../02-model/dev_v08/FEASIBILITY_RESULTS.md)).
6. **Q1 will most likely give no answer if the benchmark changes often.** In four simulated scenarios with frequent changes, it could be estimated in only 0.1–0.9% of runs. If the industry's average speed on any benchmark version used is zero or negative, Q1 gives no answer for anybody, even if only one developer used that version. This was rare in simulation (29 of 75,368 runs). A speed just above zero is accepted and gives that version a very large weight. Linking the versions through models scored on both was tested on 2026-12-27 and [does not help enough](../02-model/dev_v08/Q1_LINK_RESULTS.md).

   **Items 5 and 6 accepted by the observer (2026-12-27):** the study will probably give no formal answer, and says so openly. It is kept as a monitoring study, and the descriptive report (pre-registration §4.1) is always published. This does not make an answer more likely.

## What the simulations show

7. **Passing is not proof that the error rate is at most 2.5%.** A row passes when its rate is not clearly above 2.5%: up to about 2.8% with 30,000 runs. The highest tested rate is 2.62% (Q1, v0.9 grid). With benchmark changes Q1's misses are often close to 2.5%.
8. **The held-out scenarios are new, the kinds of problem in them are not.** GPT-6.2 combined options the simulator already had, for H1 (four rows) and for the redesigned Q1 (six rows). A problem the simulator cannot express was not tested. The effect is tested close to the threshold, not at every possible value. The new Q1 was chosen on the other 53 rows of its grid, so those are not independent evidence for it. Of its six new rows, only two have a change of benchmark version and so test what was changed.
   **An error shared by all developers cannot be seen by Q1's interval,** including an error in the industry's average speed that Q1 now divides by. When measurement errors are independent, that part is small (at most 10% of the variance of Q1's error). When they are not, see item 14.

## The code

9. **The code audit is not complete.** GPT-6.2 finished its parts on the two scripts, but not its attempts to break the grid programs (part F). The fixes made after the audit, and one after the review of v0.9, were tested by the author, not audited again.
10. **One fix was made without a new H1 grid,** against the observer's own rule, by the observer's one-off exception. It changes which records H1 sees when two figures for different periods end on the same day.
11. **Two numerical limits inside Q1's calculation stay.** At zero acceleration a rounding error of about 3 × 10⁻⁹ remains, and the fit fails for values near 10³⁰⁶ (in the sensitivity analyses without the average speed, near 10¹⁵⁵). Real values of ln C are between about −10 and 30.
12. **Extremely large or small figures (near 10³⁰⁸ or 10⁻¹⁶²) can be mishandled** when uncertainties are combined. No real figure comes near them.

## Who checks whom

13. **Author and critic are both AI systems sold by AI companies,** and may share assumptions. The author, not the observer, ran the critic's chats. Every answer is stored word for word, but only the observer can confirm that nothing was left out.

## Added after the review of v0.9

14. **A benchmark error that grows over time for all developers can make Q1 wrong, and nothing in Q1 shows it.** Examples: test tasks leak into training data more and more, or the test software improves. If the error speeds up, a small one is enough: when the benchmark overstates the industry's gain by a tenth at the end of each version, false "supported" results reach 33% of runs in the worst simulated scenario ([results](../02-model/dev_v08/Q1_DRIFT_RESULTS.md)). A steady error does much less. More data do not help, and in the author's view no other calculation on the same figures can. How large such errors are in practice is unknown.
    **Accepted by the observer (2026-12-25), on two conditions:** every Q1 result states this assumption, and the report shows how much drift would change the answer. This makes the risk visible; it does not reduce it.
15. **The new Q1 was chosen for reliable error rates, not for giving more answers.** In one simulated scenario (S2), the share of runs with a decision fell from 25.6% to 19.6%, and the interval became about a fifth wider.

## Not on this list, because still to be done

The conversion factor and monthly snapshots of the second capability series, and the list of developers at the lock date.
