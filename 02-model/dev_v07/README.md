# Development diagnostics for v0.7

**These are not lock runs.** They were run while designing v0.7, after the v0.6 lock grid failed (row Q1-18) and after the GPT-6.2 re-review of v0.6. They use development seeds (20251221, 20251321 and 20251421, plus fixed offsets), never a lock seed. Every script imports `../power_simulation.py` as frozen for v0.6 (commit `1d95e9a`, unchanged since). They are kept with their logs so that a reader can see what the author saw before fixing the v0.7 grid.

| Script | Question | Log |
|---|---|---|
| `diag_q1_mechanism.py` | Why does Q1 miss on one side in Q1-18? For 5, 10, 20 and 40 developers, and with industry shocks, suite turnover, measurement noise or the frontier rule switched off: the mean and spread of (estimate − realised g), the interval's half-width and the two one-sided misses. 10,000 runs per line. | `diag_q1_mechanism.log` |
| `diag_q1_candidate.py` | Two candidate changes, alone and together: frontier models chosen without using the measured figure ("designated"), and a target computed at the selected release dates ("releases"). Seven rows, 20,000 runs each. | `diag_q1_candidate.log` |
| `diag_q1_residual.py` | Location, width and skew of the standardised error, split by the number of qualifying developers; and the combination of industry shocks with suite changes at "precise" noise, not in any earlier grid. | `diag_q1_residual.log` |

**Notes on the scripts.**
- In `diag_q1_mechanism.py`, the line `tq = stats.t.ppf(0.975, 2)` is unused (left over from a draft). The column "halfwidth" is the half-width of the reported 95% interval, not a standard error: the SE is about halfwidth / 2.09 at 20 developers.
- In the "no noise" case the measurement noise is set to 10⁻⁹ (the frontier rule then keeps every release).

**What they showed** (details in the session log):
1. **The cause of the one-sided miss is record selection under noise.** The estimate sits about 0.012 below the realised g at every number of developers. The shortfall is the same without industry shocks and with offset-only suite changes. It vanishes without the frontier rule, without noise, or without suite turnover. Record-high selection restarts at each suite version and keeps releases with positive measurement error. That pushes later points in a version up and the fitted acceleration down. Because the bias does not shrink with more developers while the interval does, the miss grows: 2.3% at 5 developers, 3.1% at 20 and 3.7% at 40. The shared-shock explanation offered in pre-registration §6.6 (v0.6) is not the main cause.
2. **A smaller shared error remains.** Without noise, at 20 developers, the error's spread exceeds the interval's SE, and the misses are 3.7% and 4.9%. Developers share the suite break dates, and the estimate uses release dates while the target uses the path every four weeks. Under realistic noise this is a minor part.
3. **"Designated" selection removes the bias but not the near-nominal misses.** In Q1-18 it brings the misses to 2.68% and 2.61%. In Q1-12 they become 2.68% and 2.00%. In Q1-15 they are 2.73% and 2.88%. The "releases" target was dropped: it changes the estimand the observer chose, and it is close to the target v0.6 rejected as circular.
