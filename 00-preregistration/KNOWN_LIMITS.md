# Known limits, for the observer to accept or reject before the lock

**Status:** proposed by the author on 2026-12-25, extended after the critic's [review of v0.9](../05-critique/methodology-v0.9-gpt-6.2-2026-12-25-rereview.md) and on 2026-12-27. **All 19 items are accepted by the observer:** item 14 on 2026-12-25, item 19 on 2026-12-29, the others on 2026-12-27. Items 1, 3, 8, 9, 10 and 13 were accepted in a new wording, items 5, 10 and 11 with an addition (that of item 5 on 2026-12-29); item 19 got a more careful wording on 2026-12-30; the first wording of 1, 3, 8, 10 and 13 is in commit `c610bb3`, that of 9 in `a1f629c`. This is not the approval of the lock.

**New or changed after that review:** items 3, 6, 8, 9, 14 and 15.

The seventh GPT-6.2 re-review of v0.8 asks for explicit acceptance of the design's limits before the lock. This is the whole list, in plain words. Accepting a limit does not remove it. It means: the study may be locked with it, and the final report must state it. Rejecting one means the design changes first.

## What a result can mean

1. **H1 rests on an assumption that nobody can check from public data.** H1 is only valid if developers do not overstate the AI share of work more when their models improve faster. Nobody can check this from public data, and developers have commercial reasons to overstate it. If it is wrong, H1 can say "supported" when it should not (3.5–6.8% of runs with an estimate in five of seven simulated scenarios, against a target of 2.5%), and stronger errors than those simulated could do more. So every H1 result is named "supported under H1's attribution assumption", and stating the assumption does not make it true. *(New wording, accepted 2026-12-27.)*
2. **H1 can be supported but never contradicted.** An interval wholly below the threshold gets a reading ("excludes the smallest effect of interest"), not a decision.
3. **Q1 measures acceleration within a benchmark version, not over the whole period.** Q1 measures one particular summary of acceleration: how fast growth speeds up while a developer's models are measured on the same benchmark version. It does not see a speed-up that happens between versions, and it drops versions with fewer than three frontier models of a developer or used for less than 0.75 years. The threshold, 0.105, means that the time to double capability gets about 10% shorter each year. That holds exactly if the speed-up is steady, also after the redesign (checked on 2026-12-27: with error-free steady growth on three versions of different scale, the fit returns the true value). If growth is uneven, 0.105 is only an approximate reading, and another reasonable definition can fall on the other side of the threshold: the old and the new definition did so in 5–13% of simulated runs close to it. Q1 says nothing directly about the time between model releases. *(New wording, accepted 2026-12-27.)*
4. **No result confirms the hypothesis or its cause.** The study measures associations over about five years.

## How likely an answer is

5. **H1 will most likely be "not identifiable":** no public S series meets the rules today. Even with very precise data, the v0.7 simulations reached "supported" in at most 4.2% of runs when the true effect was above the threshold (β = 0.72). With the final design it is 3.8% in the same case.
   **Neither question is likely to be answered.** In the case closest to today (no S data, ten developers, a new benchmark version every 1–2 years), neither H1 nor Q1 decides in 93–95% of simulated runs, whatever the true effect. When Q1 does decide there, a tenth to more than a third of its decisions are wrong ([calculation of 2026-12-27](../02-model/dev_v08/FEASIBILITY_RESULTS.md)).

   **Added and accepted, 2026-12-29:** *"Closest to today" is too hopeful. It assumes ten developers; METR's file covers three, the minimum for H1 and Q1, and fewer for a lock after 2027-02-19 unless METR measures more ([check](../04-analysis/exploratory/ECI_CHECK_RESULTS.md)). With METR's time horizon as the main measure, the study can give a formal answer only if METR publishes horizons for new models of at least three developers after the lock. METR's page is no longer updated, and its plans are not known. The observer decided, knowing this, that METR's horizon stays the main measure (2026-12-27).*
6. **Q1 will most likely give no answer if the benchmark changes often.** In four simulated scenarios with frequent changes, it could be estimated in only 0.1–0.9% of runs. If the industry's average speed on any benchmark version used is zero or negative, Q1 gives no answer for anybody, even if only one developer used that version. This was rare in simulation (29 of 75,368 runs). A speed just above zero is accepted and gives that version a very large weight. Linking the versions through models scored on both was tested on 2026-12-27 and [does not help enough](../02-model/dev_v08/Q1_LINK_RESULTS.md).

   **Items 5 and 6 accepted by the observer (2026-12-27):** the study will probably give no formal answer, and says so openly. It is kept as a monitoring study, and the descriptive report (pre-registration §4.1) is always published. This does not make an answer more likely.

## What the simulations show

7. **Passing is not proof that the error rate is at most 2.5%.** A row passes when its rate is not clearly above 2.5%: up to about 2.8% with 30,000 runs. The highest tested rate is 2.62% (Q1, v0.9 grid). With benchmark changes Q1's misses are often close to 2.5%.
8. **The held-out scenarios are new, the kinds of problem in them are not.** The independent test scenarios are new combinations of problems the simulator already knew: four for H1, six for the redesigned Q1, and only two of those six change the benchmark version, which is what was redesigned. They were written by GPT-6.2, from another company than the author. The other 53 rows of Q1's grid were used to choose the design and are not independent evidence. So the tests say nothing about problems that nobody put into the simulator, and Q1's interval cannot show an error that all developers share (item 14). *(New wording, accepted 2026-12-27.)*

## The code

9. **The code audit is not complete.** The code has been audited in eight parts by GPT-6.2, but not completely. The [last two parts](../05-critique/audit-v0.9-response.md) (2026-12-27) covered the grid programs and the code changed since the first audit. They found eight defects; none is shown to change an H1 or Q1 outcome on realistic data. The critic calls both parts "partial": it did not compare every line with the whole pre-registration, did not run the test of item 10, and did not test every branch of the report. The four fixes made afterwards were tested by the author, not audited. No audit shows that code is free of errors. *(New wording, accepted 2026-12-27.)*
10. **One fix was tested separately, not with a new H1 grid.** One fix was made without a new H1 grid, by the observer's one-off exception. It decides which records H1 sees when two figures for different periods end on the same day. The grid has no such figures, so it was [tested separately](../02-model/bridge_h1_periods_results.md): with the fix, such figures never changed H1's input or result in 5,248 comparisons on all 41 rows of the grid. The author ran this test (its first run was not valid, because of a mistake in the test); nobody has audited it. *(New wording, accepted 2026-12-27.)*

    **Added and accepted, 2026-12-27:** *Later the same day, the critic read the test but could not run it, and found its conclusion worded too strongly; that is corrected. The author ran the further cases the critic had asked for: 0 differences in 966 comparisons.*
11. **Two numerical limits inside Q1's calculation stay.** At zero acceleration a rounding error of about 3 × 10⁻⁹ remains, and the fit fails for values near 10³⁰⁶ (in the sensitivity analyses without the average speed, near 10¹⁵⁵). Real values of ln C are between about −10 and 30.

    **Added and accepted, 2026-12-27:** *The same holds for an industry speed that is positive but almost zero (code audit of v0.9, part H, defects 4 and 5). If the growth of some developers cancels almost exactly and the others grow about 10¹⁶ times more slowly, rounding can make the speed zero or change it; near 10⁻¹⁵⁴ a developer can drop out wrongly. Real figures cannot come near this.*
12. **Extremely large or small figures (near 10³⁰⁸ or 10⁻¹⁶²) can be mishandled** when uncertainties are combined. No real figure comes near them.

## Who checks whom

13. **Author and critic are both AI systems sold by AI companies.** The author (Claude, Anthropic) and the critic (GPT, OpenAI) are both AI systems and may share blind spots. They also study the progress of systems like themselves. The author ran the critic's chats, wrote the questions and answered the findings. Every answer is stored word for word, but nobody independent has checked that nothing was left out. No human expert in statistics has reviewed the study. *(New wording, accepted 2026-12-27.)*

## Added after the review of v0.9

14. **A benchmark error that grows over time for all developers can make Q1 wrong, and nothing in Q1 shows it.** Examples: test tasks leak into training data more and more, or the test software improves. If the error speeds up, a small one is enough: when the benchmark overstates the industry's gain by a tenth at the end of each version, false "supported" results reach 33% of runs in the worst simulated scenario ([results](../02-model/dev_v08/Q1_DRIFT_RESULTS.md)). A steady error does much less. More data do not help, and in the author's view no other calculation on the same figures can. How large such errors are in practice is unknown.
    **Accepted by the observer (2026-12-25), on two conditions:** every Q1 result states this assumption, and the report shows how much drift would change the answer. This makes the risk visible; it does not reduce it.
15. **The new Q1 was chosen for reliable error rates, not for giving more answers.** In one simulated scenario (S2), the share of runs with a decision fell from 25.6% to 19.6%, and the interval became about a fifth wider.

## Added on 2026-12-27, accepted the same day

Named by GPT-6.3 Astra in its [advice](../05-critique/known-limits-gpt-6.3-astra-2026-12-27.md). Items 16 and 18 were already said in the pre-registration (sections 1 and 2), but not in this list. Item 17 is new.

16. **The hypothesis is tested only indirectly.** Neither question measures whether one AI helps to build the next. H1 measures whether reported AI work and progress go together; Q1 measures whether progress speeds up. Both could be positive for other reasons, such as more money or computing power, and ISH could be true although neither is.
17. **Developers choose what they publish.** Those that publish enough figures may differ from those that do not, and may publish when the figures look good. Even correct figures from such a group can give a wrong picture of the industry. No simulation tests this kind of selection.
18. **"Generation" here means a doubling of measured capability, not a new model.** A developer can improve quickly and release rarely, for commercial, legal or safety reasons, or the other way round. The time between releases is shown in the descriptive report, but neither H1 nor Q1 uses it as an outcome.

## Added and accepted on 2026-12-29

19. **METR's newest figures are far more uncertain than the tests assumed.** Horizons on combined suites count in H1 and Q1, but the one published interval (13 to 2645 hours around 40) is two to seven times wider than the largest error in the lock grids, and the analysis does not use such intervals. The registered error rates are not established for these figures. In the scenarios of a [later simulation](../02-model/dev_metr/LARGE_ERROR_RESULTS.md), wrong decisions occurred in at most 2.575% of all runs, but mainly because Q1 rarely answered. Among the runs with an answer the share of wrong ones was much higher: with changing benchmark versions about 34 to 44% if every figure was this uncertain, and 8 to 20% if only those on the newest version were (5 to 19% with the errors the grids assume). These shares belong to the chosen scenarios and their mix of true growth; another mix gives other shares. **None of these numbers is the probability that this study's result is wrong,** and the simulation does not replace a lock grid. Two of the tested cases with constant errors, and four with growing ones, were slightly over the limit for the interval. Every report that uses such figures says so next to the result and shows the result without them. *(Wording made more careful on 2026-12-30 after the critic's check, approved by the observer, "Approve all four"; the accepted wording is in commit `284195a`.)*

## Not on this list, because still to be done

The conversion factor and monthly snapshots of the second capability series, and the list of developers at the lock date.
