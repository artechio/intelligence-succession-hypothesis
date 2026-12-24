# Known limits, for the observer to accept or reject before the lock

**Status:** proposed by the author on 2026-12-25; not yet decided by the observer.

The seventh GPT-6.2 re-review of v0.8 asks for explicit acceptance of the design's limits before the lock. This is the whole list, in plain words. Accepting a limit does not remove it. It means: the study may be locked with it, and the final report must state it. Rejecting one means the design changes first.

## What a result can mean

1. **H1 rests on an assumption that nobody can check from public data.** It assumes that errors in the reported AI share of work (S) do not follow capability growth. If developers with faster progress also overstate S more, H1 can say "supported" wrongly: in 3.5–6.8% of runs with an estimate in five of the seven simulated scenarios of this kind, against a target of 2.5%.
2. **H1 can be supported but never contradicted.** An interval wholly below the threshold gets a reading ("excludes the smallest effect of interest"), not a decision.
3. **Q1 measures acceleration within a benchmark version, not over the whole period.** Versions with fewer than three frontier models of a developer, or used for less than 0.75 years, are dropped.
   **Its target is defined by its own fit:** the value the same calculation gives on the true figures. It is a summary of acceleration, not a natural constant. The redesign moved it, by 0.02–0.06 on average in simulated scenarios with shocks shared by the industry or very uneven growth, and by 0.012 or less in the others. The threshold is 0.105.
4. **No result confirms the hypothesis or its cause.** The study measures associations over about five years.

## How likely an answer is

5. **H1 will most likely be "not identifiable":** no public S series meets the rules today. Even with very precise data, the v0.7 simulations reached "supported" in at most 4.2% of runs when the true effect was above the threshold (β = 0.72).
6. **Q1 will most likely give no answer if the benchmark changes often.** In four simulated scenarios with frequent changes, it could be estimated in only 0.1–0.9% of runs. If the industry's average speed on any benchmark version used is zero or negative, Q1 gives no answer at all.

## What the simulations show

7. **Passing is not proof that the error rate is at most 2.5%.** A row passes when its rate is not clearly above 2.5%: up to about 2.8% with 30,000 runs. The highest tested rate is 2.62% (Q1, v0.9 grid). With benchmark changes Q1's misses are often close to 2.5%.
8. **The held-out scenarios are new, the kinds of problem in them are not.** GPT-6.2 combined options the simulator already had, for H1 (four rows) and for the redesigned Q1 (six rows). A problem the simulator cannot express was not tested. The effect is tested close to the threshold, not at every possible value. The new Q1 was chosen on the other 53 rows of its grid, so those are not independent evidence for it. Of its six new rows, only two have a change of benchmark version and so test what was changed.
   **An error shared by all developers cannot be seen by Q1's interval,** including an error in the industry's average speed that Q1 now divides by. No simulated scenario showed harm from that.

## The code

9. **The code audit is not complete.** GPT-6.2 finished its parts on the two scripts, but not its attempts to break the grid programs (part F). The fixes made after the audit were tested by the author, not audited again.
10. **One fix was made without a new H1 grid,** against the observer's own rule, by the observer's one-off exception. It changes which records H1 sees when two figures for different periods end on the same day.
11. **Two numerical limits inside Q1's calculation stay.** At zero acceleration a rounding error of about 3 × 10⁻⁹ remains, and the fit fails for values near 10³⁰⁶ (in the sensitivity analyses without the average speed, near 10¹⁵⁵). Real values of ln C are between about −10 and 30.
12. **Extremely large or small figures (near 10³⁰⁸ or 10⁻¹⁶²) can be mishandled** when uncertainties are combined. No real figure comes near them.

## Who checks whom

13. **Author and critic are both AI systems sold by AI companies,** and may share assumptions. The author, not the observer, ran the critic's chats. Every answer is stored word for word, but only the observer can confirm that nothing was left out.

## Not on this list, because still to be done

The conversion factor and monthly snapshots of the second capability series, and the list of developers at the lock date.
