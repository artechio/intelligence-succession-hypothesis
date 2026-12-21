# Development diagnostics for v0.7

**These are not lock runs.** They were run while designing v0.7, after the v0.6 lock grid failed (row Q1-18) and after the GPT-6.2 re-review of v0.6. They use development seeds (20251221, 20251321 and 20251421, plus fixed offsets), never a lock seed. The first four scripts import `../power_simulation.py` as frozen for v0.6 (commit `1d95e9a`). The three `diag_v07_*` scripts import the v0.7 working code (commits `d385802` and `8998233`), before the held-out rows existed. They are kept with their logs so that a reader can see what the author saw before fixing the v0.7 grid.

| Script | Question | Log |
|---|---|---|
| `diag_q1_mechanism.py` | Why does Q1 miss on one side in Q1-18? For 5, 10, 20 and 40 developers, and with industry shocks, suite turnover, measurement noise or the frontier rule switched off: the mean and spread of (estimate − realised g), the interval's half-width and the two one-sided misses. 10,000 runs per line. | `diag_q1_mechanism.log` |
| `diag_q1_candidate.py` | Two candidate changes, alone and together: frontier models chosen without using the measured figure ("designated"), and a target computed at the selected release dates ("releases"). Seven rows, 20,000 runs each. | `diag_q1_candidate.log` |
| `diag_q1_residual.py` | Location, width and skew of the standardised error, split by the number of qualifying developers; and the combination of industry shocks with suite changes at "precise" noise, not in any earlier grid. | `diag_q1_residual.log` |
| `diag_q1_candidate.py`, second run | The same candidates in the two low-noise cases (rows added to the script after the residual run). | `diag_q1_candidate_2.log` |

**Notes on the scripts.**
- In `diag_q1_mechanism.py`, the line `tq = stats.t.ppf(0.975, 2)` is unused (left over from a draft). The column "halfwidth" is the half-width of the reported 95% interval, not a standard error: the SE is about halfwidth / 2.09 at 20 developers.
- In the "no noise" case the measurement noise is set to 10⁻⁹ (the frontier rule then keeps every release).

**What they showed** (details in the session log):
1. **The cause of the one-sided miss is record selection under noise.** The estimate sits about 0.012 below the realised g at every number of developers. The shortfall is the same without industry shocks and with offset-only suite changes. It vanishes without the frontier rule, without noise, or without suite turnover. Record-high selection restarts at each suite version and keeps releases with positive measurement error. That pushes later points in a version up and the fitted acceleration down. Because the bias does not shrink with more developers while the interval does, the miss grows: 2.3% at 5 developers, 3.1% at 20 and 3.7% at 40. The shared-shock explanation offered in pre-registration §6.6 (v0.6) is not the main cause.
2. **A shared error remains, and it grows as noise falls and developers increase.** Without noise the misses are 3.7% and 4.9% at 20 developers, and 7.0% and 10.0% at 40. Developers share the suite break dates. The estimate uses the release dates, while the target uses the path every four weeks, so the two disagree in a way that is common to all developers, which the interval across developers cannot see. With industry shocks, suite changes, "precise" noise and 20 developers (not in any earlier grid), the misses are 3.35% and 3.21% under the v0.6 procedure, above even v0.6's limit. The standardised error's SD is 1.04–1.12 under suite turnover, while its mean is within ±0.09 and its skew is near zero: the interval is too narrow rather than off-centre. (The author first called this part minor; that was wrong.)
3. **"Designated" selection removes the bias but not the near-nominal misses.** In Q1-18 it brings the misses to 2.68% and 2.61%. In Q1-12 they become 2.68% and 2.00%. In Q1-15 they are 2.73% and 2.88%. The "releases" target was first set aside, because it changes the estimand the observer chose and is close to the target v0.6 rejected as circular (that one used the noise-selected record models). The second run shows it removes the shared error: the low-noise combination falls from 3.1% to 1.7% and 1.3%. With "designated" selection it does not depend on measurement noise. Whether to adopt it is the observer's decision.
4. **With both candidates, near-nominal misses remain in two rows.** Q1-12 is at 2.69% (lower bound above the target) and Q1-15 at 2.70% and 2.76%. Under the approved pass rule, 25,000 runs per rate and a pass count of 703, a true rate of 2.7% passes about 87% of the time.

## Checks on the v0.7 code (before the held-out rows)

| Script | Question | Log |
|---|---|---|
| `diag_v07_code.py` | Selected rows through the v0.7 row runner, with a target denominator of 10,000 instead of 25,000 (development seed 20251521 + row index): H1 under designated selection, the new compute-error rows H1-17 to H1-20, and Q1 with the release-date target. | `diag_v07_code.log` |
| `diag_v07_rho.py` | Do the compute-error rows load the channel? Realised correlation of true ΔZ and ΔlnK (all windows, and within developers), and the median H1 estimate. Run from the repository root. | `diag_v07_rho.log` |
| `diag_v07_denoms.py` | For every row, the share of runs that give each tested rate its denominator, to check that 25,000 is reachable within the 400,000 cap (development seed 20251621 + row index, 2,000 runs per row). | `diag_v07_denoms.log` |

**What they showed.**
1. Under designated selection every H1 row checked stays at or below 1.73% false "supported". Q1-12, Q1-15 and Q1-18 are at or below 2.88% with the release-date target, all within the pass count at their denominators.
2. **H1-17 to H1-20 do not test what they were meant to.** `rho_zk` correlates developer means. H1 has developer fixed effects, which absorb them: the within-developer correlation of ΔZ and ΔlnK is −0.005. The option `rho_zk_year` was added to correlate the year-to-year deviations. Rows H1-21 to H1-24 use it, with within-developer correlations of 0.36 (0.5) and 0.58 (0.8). H1-17 to H1-20 are kept as committed. In these rows the median H1 estimate is 0.50 and 0.39, against a true 0.5. In this model, correlated compute error moves the estimate down, not up.
3. The largest number of runs needed is about 77,000 (H1-1, where about a third of runs pass the H1 gate). The cap is 400,000. For every n from 25,000 to 400,000, the pass rule's chance failure at a true 2.5% is at most 0.1%, and its power at a true 3.0% is at least 95.87%.
