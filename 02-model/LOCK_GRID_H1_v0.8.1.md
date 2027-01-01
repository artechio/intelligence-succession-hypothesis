# Lock grid v0.8.1, H1 only

**Status:** fixed before any run with its seed. It is committed before the separate commit that freezes the code. The run is done once, from that freeze commit.

**Why there is a new grid.** The v0.8 grid ([`LOCK_GRID_v0.8.md`](LOCK_GRID_v0.8.md)) passed. H1's solver then changed and a conditioning limit was added (observer's decision, 2026-12-23). A [bridging check](bridge_h1_v08_results.md) on the old seeds found no changed outcome. The author recommended accepting it; the observer decided on a new simulation instead ("Run a new simulation", 2026-12-23).

**Scope.** H1 only. Q1's registered primary procedure has not changed since the v0.8 grid, so its 37 rows keep their v0.8 results.

## What the author already knew

The result is likely to be a pass, and this grid is a check on new random draws, not a blind test:
- the v0.8 grid, the bridging check and the recalibration diagnostic, which ran these rows on other seeds: every tested row passes, the highest full-size rate is about 1.9%;
- development runs of this program: the test below (up to 6,000 replications a row, seeds 20301101 + i), a few timing runs, and a smoke run of 60 replications a row, used to check that it runs;
- the reported selective-attribution rows HO7-1, H1-R2 and H1-R3 are above the limit in all of them, and are expected to be again.

The H1 changes were not made in answer to a failing row. No rows were added, and **there are no new held-out rows**: HO-1 to HO-3 and HO7-1 to HO7-3 were held out once and are now seen.

## Choices made by the author

The observer decided on a new simulation. These choices were not put to the observer before this commit:
1. H1 only, the name v0.8.1, and a lock condition that combines this grid with the Q1 rows of the v0.8 grid;
2. numbers of runs fixed in advance, instead of the v0.8 stopping rule and its cap of 400,000;
3. calibration on 60 populations;
4. no new held-out rows;
5. the rule for changes after a pass (below).

## Procedure tested

`02-model/lock_h1_v081.py`:
- **Data:** true growth and measurement are drawn by the generator of the frozen v0.8 simulator, unchanged.
- **Records:** release dates are calendar days (lock date 2027-03-01, as in the parity test). An S series without four consecutive yearly figures is dropped (validity check 5).
- **Analysis:** the registered code itself, `run_h1` in `04-analysis/confirmatory.py`: windows, gate, solver, conditioning limit, interval and decision. A missing S figure counts as missing. Only the descriptive reliability figure is switched off, for speed; it decides nothing.
- **Check:** `04-analysis/tests/test_lock_h1.py` compares it with the full pipeline (raw records, `prepare.py`, `confirmatory.py`) in at least 15 replications of each row that reach the regression, 668 in all.

For H1, this covers the list in pre-registration §6.6 of what any later lock grid must do. **It does not for Q1:** the Q1 rows remain results of the frozen v0.8 simulator, which uses continuous release times and has the old n = 0 rule in its code. No Q1 rate had n = 0, and with whole-day dates no Q1 rate was above its limit in a smaller check (5,000 runs a row).

## Rows

The 41 H1 rows of the v0.8 grid, with the same scenarios, options, noise and numbers of developers: **36 tested, 5 reported** (H1-12, HO7-1, H1-R1, H1-R2, H1-R3: selective attribution, outside H1's registered assumption). Options are listed in [`LOCK_GRID_v0.8.md`](LOCK_GRID_v0.8.md).

**Seeds.** Each block of 5,000 replications has its own random stream, from NumPy's generator seeded with [20311223, i, block], where i is the row's position in the v0.8 list, counted from 0.

**Numbers of replications, fixed in advance.** There is no stopping rule. Each row has 30,000, except:

| Row | Replications |
|---|---|
| H1-1 | 85,000 |
| H1-10 | 75,000 |
| H1-11 | 45,000 |
| H1-14 | 35,000 |
| H1-16 | 45,000 |
| HO7-1 | 35,000 |
| HO7-2 | 35,000 |
| HO7-3 | 3,500,000 |
| H1-31 | 40,000 |
| H1-32 | 45,000 |

Total: 4,870,000.

They are set from the identification rates of the earlier runs so that at least about 27,000 runs should be identifiable. If a row still ends below 25,000, its conditional rate is tested at reduced power, as in the v0.8 grid. HO7-3 had only 3,299 in the v0.8 grid, so its conditional rate was tested at reduced power (10%); it now gets enough runs for a full-size test.

## Calibration

λ is set so that the true β is 0.5 on average over 60 noise-free populations of 20,000 developers (seeds 101–160), and checked on 60 others (seeds 161–220; [log](lock_h1_v081_calibration.log)). This was run before this commit and does not use the lock seed. **λ is not adjusted in the light of the check.** The v0.8 grid used one population. Row H1-12 uses λ = 0.

| True model | Rows | λ | Mean true β, check populations | Standard error |
|---|---|---|---|---|
| main | H1-1, H1-2, H1-3, H1-7, H1-8, H1-9, H1-10, H1-11, H1-16, H1-25, H1-27, H1-28, H1-29, H1-31, H1-32 | 0.6994 | 0.4993 | 0.0006 |
| variant=industry shocks | H1-4, H1-5, H1-14, H1-15 | 0.6563 | 0.4981 | 0.0007 |
| idio=0.15 | H1-6, H1-26 | 0.6996 | 0.4973 | 0.0014 |
| idio=0.15, variant=industry shocks | H1-13, H1-30 | 0.6562 | 0.4958 | 0.0013 |
| rho_zk=0.5 | H1-17, H1-18 | 0.7155 | 0.5006 | 0.0006 |
| rho_zk=0.8 | H1-19, H1-20 | 0.6967 | 0.5006 | 0.0006 |
| rho_zk_year=0.5 | H1-21, H1-22 | 0.5474 | 0.5003 | 0.0007 |
| rho_zk_year=0.8 | H1-23, H1-24 | 0.3508 | 0.5013 | 0.0007 |
| idio=0.2, variant=industry shocks | HO7-1, H1-R3 | 0.6568 | 0.4950 | 0.0015 |
| idio=0.15, rho_zk_year=0.4, variant=heterogeneous | HO7-2 | 0.5400 | 0.4977 | 0.0014 |
| rho_zk_year=0.6 | HO7-3 | 0.4986 | 0.5005 | 0.0007 |
| idio=0.2 | H1-R1, H1-R2 | 0.7003 | 0.4967 | 0.0017 |
| idio=0.1, rho_zk=0.8, rho_zk_year=0.85 | HO-1 | 0.2473 | 0.5028 | 0.0011 |
| idio=0.15, rho_zk_year=0.6, variant=industry shocks | HO-2 | 0.4690 | 0.5028 | 0.0012 |
| idio=0.3 | HO-3 | 0.7026 | 0.4954 | 0.0024 |

The check gives 0.4950–0.5028, and it is below 0.5 for eight of the 15 models. The error can go both ways:
- where the true β is below 0.5, the rate understates the error at the threshold;
- where it is above 0.5, a "supported" is strictly not false, and the rate overstates it.

In an earlier diagnostic of two of these models, a shift of 0.005 in β moved the rate by about 0.03–0.06 points ([log](dev_v08/diag_v08_calibration.log)).

## Pass rule

As in the v0.8 grid, with the n = 0 rule the observer changed on 2026-12-22, now in the code:
- **Tested rates:** false "supported" over all runs, and over identifiable runs. That is 72 rates in 36 rows.
- **A rate passes** if its count is at most the 99.9% quantile of Binomial(n, 0.025). Below n = 25,000 it is labelled "reduced power", with its power against 3%.
- **A rate with n = 0 is "not assessable"** and blocks the lock condition.
- **The lock condition for H1 is met** only if every tested rate passes.
- **Chance of a false failure:** if every true rate were exactly 2.5%, at least one of 72 would fail with probability of at most 7.2% (72 × 0.1%).

## What follows

- **Met:** the v0.8.1 lock condition is this grid for H1 together with the v0.8 grid for Q1.
- **Not met:** it is recorded as not met. There is no second run with other seeds. Any change to the procedure needs a new grid file and new seeds.
- **After a pass (proposed; for the observer to confirm):** a later change to the H1 procedure needs a new grid file and new seeds. The H1 procedure is what `run_h1` uses to reach its outcome in `confirmatory.py` (window selection, slopes, gate, design, solver, conditioning limit, interval, decision and their constants), and the rules of `prepare.py` that decide which records it sees. Changes to report text, descriptive figures, sensitivity analyses or error messages do not count.
- **If the run stops for a technical reason** before the results file is written, it is run again unchanged, from the freeze commit, and that is stated.

**What a pass does not show:** anything about data that these models do not describe, about selective attribution, or about the conditioning limit, which no design is expected to reach. H1 will also still be undecided in most cases (pre-registration §6.7).

## Not changed after this commit

No row, seed, number of runs, λ or rule changes after this commit. Corrections are added below as dated errata.

**Note, 2026-12-23, after the run.** The observer approved the five choices listed under "Choices made by the author", including the composite lock condition and the rule for changes after a pass ("Approve all five"). The approval came after the results were known. Nothing above this note has changed.
