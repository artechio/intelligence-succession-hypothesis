# Development diagnostics for v0.6

**These are not lock runs.** They were run while designing v0.6, after the v0.5 lock grid failed (rows H1-5, Q1-9, Q1-10; see [`../power_results.md`](../power_results.md)). They use the development seed 20261220 plus fixed offsets, never a lock seed. They are kept, with their logs, because they shaped the v0.6 design, and a reader should be able to see what the author saw before fixing the v0.6 grid.

| Script | Question | Log |
|---|---|---|
| `diag_q1_turnover.py` | Why did Q1 fail under offset-only suite turnover (Q1-9), when intercepts per version remove offsets exactly? Coverage and standardised error with measurement noise on/off and the frontier rule on/off. | `diag_q1_turnover.log` |
| `diag_h1_se.py` | Is H1-5's excess (industry shocks, very precise, 20 developers) chance or a flaw in the interval? Compares the v0.5 interval with one clustered by developer. | `diag_h1_se.log` |
| `diag_q1_scalefree.py` | First prototype of a Q1 fit with an intercept and a scale per version (quadratic shape and exponential-rate shape). | not kept (60 and 100 runs per case; superseded by the next two) |
| `diag_q1_g.py` | Exponential-rate fit with an intercept and a scale per version, against the v0.5 fit, 2,000 runs per case. | `diag_q1_g.log` |
| `diag_q1_combine.py` | Four ways to combine developers' estimates under that fit. | `diag_q1_combine.log` |
| `diag_q1_sides.py` | The leading candidate (that fit, simple mean, t interval): the two one-sided miss rates for the realised g, separately, with noise and the frontier rule on or off. | `diag_q1_sides.log` |
| `diag_q1_withinversion.py` | Non-circular check (suggested by the reviewer): target = the same fit on each developer's whole true path within each version's time span, not the selected models. One-sided misses against it and against the whole-period g. Its results led to the observer's choice of the within-version estimand. Run before the v0.6 grid was committed (d161411); committed afterwards, in error left out of the earlier commit. | `diag_q1_withinversion.log` |
| `diag_q1_target.py` | Gap between the whole-period g and a "noise-free target" (the same fit on the same selected models without measurement error), and the misses against each. The second target was rejected as circular: it shares the noise-driven model selection and the shared version breaks. | `diag_q1_target.log` |

**Which code they ran against.** All scripts except `diag_q1_sides.py`, `diag_q1_target.py` and `diag_q1_withinversion.py` import `../power_simulation.py` as it was at commit 2914d4e (v0.5); they use `sim["a_true"]`, which v0.6 replaced, so they do not run at later commits without checking that file out. Those three ran against the v0.6 working version (uncommitted at the time), whose `simulate` and `measure` are unchanged from v0.5 except that the true g is stored and more suite versions are allowed.

The first prototype run had a bug: its "offset" case ran with no suite changes, because an empty options dictionary counted as false. It was fixed before the 2,000-run versions.

Run from this folder, for example `python diag_q1_g.py 2000 0.665 1.2`.
