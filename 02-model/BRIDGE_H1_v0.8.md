# Bridging check of the current H1 procedure: rules

**Status:** fixed before the run, and committed together with the code it tests. The commit that adds this file is the version of `04-analysis/confirmatory.py`, `03-data/scripts/prepare.py` and `02-model/bridge_h1_v08.py` under test. The simulator, `02-model/power_simulation.py`, is unchanged since the freeze commit `e4044c8`.

**Why.** The v0.8 lock grid was run with the frozen simulator's H1 code. Since then the registered H1 procedure has a different solver and a conditioning limit (observer's decision, 2026-12-23). The fifth GPT-6.2 re-review of v0.8 (finding 1) asks for a targeted check with an acceptance criterion.

## What is run

All 41 H1 rows of the grid (36 tested, 5 reported), with the grid's own seeds, λ, chunks and numbers of replications: 1,620,000 replications. Each is analysed three times on the same draws:

| Arm | Data | Analysis |
|---|---|---|
| frozen | as in the grid | the frozen `analyse_h1` |
| solver | as in the grid | `condition`, `estimable`, `wider_interval` and `decide_h1` of `confirmatory.py` |
| current | release dates as calendar days; S series without four consecutive yearly figures dropped (validity check 5) | as in "solver" |

## Criteria

1. **Reproduction.** The frozen arm gives every published H1 count and denominator exactly, and the grid's stopping rule stops where it did.
2. **Error rates.** In both the solver and the current arm, every tested rate is within the grid's pass limit for the denominator that arm reaches. A rate with no runs fails. The solver arm shows the effect of the changed calculation alone; the current arm is the nearest to the registered procedure. Both must pass.
3. **Same decisions.** The solver arm gives the same outcome as the frozen arm in every replication. Two differences are allowed, and would be listed: a refusal by the conditioning limit, and a frozen lower bound within 1e-9 of 0.5.

The current arm may differ from the frozen arm, because its data differ. Those differences are counted and reported.

The run is reported whatever it shows. It is not repeated with other seeds or settings. If the program fails for a technical reason, it is fixed and run again, and that is stated.

## What follows

- **All three met:** the result is evidence that the grid's H1 results carry over to the current procedure. It does not by itself satisfy the grid's own rule, under which a changed procedure needs a new grid with new seeds. **Whether to accept this check instead of a new grid is the observer's decision.**
- **Any one not met:** the grid's H1 results do not carry over, and a new grid is needed before the lock.

## What the author already knew

These make the outcome largely predictable, so the check is a confirmation and not a blind test:

- the grid's published H1 results, on the same seeds;
- `diag_v08_dates.log`: every lock row with calendar dates and the old solver (HO7-3 only to 100,000 runs), no tested rate above its limit;
- `diag_v08_consecutive.log`: validity check 5 on the three rows with unpublished S figures, nothing changed;
- `diag_v08_numerics.log` and `diag_v08_solver.log`: no decision changed in 36,891 and 14,789 simulated designs;
- two smoke runs of this script (200 replications a row, other seeds), used to test it: no difference between the frozen and solver arms.

## Limits

- It uses the grid's seeds, so it can show that the new procedure agrees with the old one on these data. It is not independent evidence of the error rates.
- It does not run `prepare.py`, and it builds the windows and the gate again from the simulated data. The link to the real pipeline is the parity test (1,800 replications), plus a comparison with `confirmatory.h1_estimate` on the first 200 replications of every row, which stops the program if they differ.
- Q1 is not covered. Its primary procedure has not changed since the grid.
- Selective attribution is still reported, not tested.
