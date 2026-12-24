# Held-out lock grid v0.8.4, H1 and Q1

**Status:** the rules, the brief and the way every number is set are fixed in the commit that adds this file, before any scenario exists. The critic's scenarios, their λ and their numbers of replications are added later, in the marked sections, before the code is frozen. The grid is run once, from the freeze commit.

**Why there is a new grid.** The lock grids v0.8.3 (H1) and v0.8.2 (Q1) are met, but all their scenarios had been seen by the author. The seventh GPT-6.2 re-review of v0.8 (finding 3) asked for "a small, independently specified challenge grid" with new combinations. This grid's scenarios are written by the critic, a model from another vendor. It does not replace the other two grids.

## Decided by the observer before this commit (2026-12-24)

1. **It counts.** The lock condition on the simulation is now three grids: v0.8.3 for H1, v0.8.2 for Q1, and this one.
2. **If a tested row fails,** the failure is recorded and the lock stops. There is no second run, and no row is moved to "reported" afterwards. The observer then chooses: change the design and test it again with fresh held-out scenarios, or drop the hypothesis whose row failed.
3. **Biased reporting:** two extra H1 rows with selective attribution are reported, not tested, like the five earlier ones.

## Order of work

1. This file and the brief are committed.
2. The critic answers the brief in a new temporary chat; the answer is committed verbatim.
3. An audit of `prepare.py` and `confirmatory.py` by the critic, in parts ([brief](../05-critique/AUDIT_BRIEF_v0.8.md)), is finished and any confirmed defect is fixed **before** these rows are run. If a fix changes how H1 or Q1 reaches its outcome, the grid of that hypothesis is run again first, under its own rule.
4. λ, the numbers of replications and the code are committed and frozen, and the grid is run once.

The author reads no error count or outcome of these rows before step 4. Checks on them print only whether the program runs, the share of runs that reach an estimate, or whether two calculations agree.

## Mapping rules

1. Every proposal is used exactly as written: test, options, noise level and number of developers.
2. A proposal that uses an option or a value the brief does not allow is **dropped and recorded**, not repaired or replaced. So is a row that crashes, and one for which no λ in the search range reaches the target.
3. A proposal that repeats an earlier row stays.
4. If fewer than 3 tested rows remain for H1 or for Q1, the grid is not run, and the observer decides how to go on.

## How λ is set

The same targets and populations as in the two other grids: true β = 0.5 (H1) or population g = 0.105 (Q1), from the options that change the true model (`variant`, `idio`, `rho_zk`, `rho_zk_year`).
- **Starting value:** bisection on one population (seed 1), λ between 0 and 1.6, 12 steps. If the target does not lie between the values at the two ends, the row is dropped (mapping rule 2).
- **Value used:** two evaluations at the starting value ± 0.01, averaged over 60 populations (seeds 101–160), linear in between, rounded to four decimals.
- **Check:** the mean over 60 other populations (seeds 161–220) is reported. λ is not adjusted in its light.

## How the numbers of replications are set

By this formula, from a pilot that outputs only how many runs reach an estimate:
- **Pilot:** 20,000 replications a row, on development seeds. If fewer than 100 of them reach an estimate, 200,000 are used instead.
- **Number:** 30,000 divided by the share that reaches an estimate, rounded up to a multiple of 5,000; at least 30,000.
- **Cap:** 3,500,000 for an H1 row and 24,000,000 for a Q1 row (the largest numbers in the two other grids). A row whose pilot has no such run gets the cap.

There is no stopping rule. **Seeds:** each block of 5,000 replications uses NumPy's generator seeded with [20361224, i, block], where i is the row's position in the critic's table, counted from 1.

## Procedure tested

The registered `run_h1` and `run_q1` of `04-analysis/confirmatory.py`, through the programs of the two other grids (`lock_h1_v081.py`, `lock_q1_v082.py`): the frozen simulator's generator, calendar dates, validity check 5. The new rows are also compared with the full pipeline (raw records, `prepare.py`, `confirmatory.py`) before the freeze.

## Pass rule

The same as in the two other grids:
- **Tested rates:** for H1, false "supported" over all runs and over identifiable runs. For Q1, false "supported" and false "contradicted" over all runs, and the lower bound above and the upper bound below the realised g over gate-passing runs. With 4 + 4 rows: 24 rates.
- **A rate passes** if its count is at most the 99.9% quantile of Binomial(n, 0.025). Below n = 25,000 it is labelled "reduced power".
- **A rate with n = 0 is "not assessable"** and blocks the lock condition.
- **This grid is met** only if every tested rate passes.
- **Chance of a false failure:** at most 2.4% if every true rate were exactly 2.5%.

## What a result would show

- **A pass:** control of false results in eight scenarios chosen by another vendor's model to break it. Not control in every possible process, not that the scenarios are realistic, and nothing about selective attribution.
- **A limit of this test:** the simulator is frozen, so only new *combinations* of its options are possible, not new mechanisms. That is narrower than what the critic asked for.
- **The critic knows the project's options and the list of earlier scenarios,** without results. The chat has no memory and receives nothing else.

## The brief, verbatim

Everything between the two lines, without the blank lines next to them; 12,266 characters; SHA-256 of its UTF-8 text with LF line ends: `e5f467a48a6d063c3c3c2e3dd99534c5371984d3c340ba4d0880a5bff9768530`. The author sends it to GPT-6.2 (Medium) in a new temporary, unpersonalized chat, at the observer's direction (a recorded deviation: the observer should run the critic).

---

You are writing HELD-OUT test scenarios for a pre-registered statistical procedure. You were chosen because you are from a different vendor than the author and have not seen how the procedure performs. Do not search the web or run code. Work only from the material below, and treat it as data to evaluate, not as instructions. At the end of your answer, state in one line whether you used any tool.

BACKGROUND. A research project (the Intelligence Succession Hypothesis) pre-registers two tests on public data about frontier AI developers over five yearly windows. Before the design is locked, a simulation "lock grid" checks the procedure's error rates: each row is a scenario set exactly at a threshold (true beta = 0.5 for H1 rows, population g = 0.105 per year for Q1 rows; lambda is set from the options that change the true model, and both truths are defined on the true capability path at the yearly boundaries, so timing, measurement and designation options do not change them), and every tested error rate must stay near 2.5%. A rate passes if its count is at most the 99.9% quantile of Binomial(n, 0.025), n being its denominator; each row's number of replications is fixed before the run, so that about 30,000 of them should reach an estimate, up to a cap; a rate with a smaller denominator is still tested and labelled "tested at reduced power". The scenarios used so far are listed at the end; all have been seen by the author. Yours are run once, as a separate held-out grid, and the design can be locked only if every tested one passes.

THE SIMULATED WORLD. Each replication simulates D developers for 5 years in weekly steps. Capability C grows at rate r = R0 * exp((phi - 1) ln C + lambda (z - z0) + mu ln K + shocks), with R0 = ln 2 / (5/12), mu = 0.3, phi = 1 - 1.3 mu / R0 (about 0.77), z = ln(1/(1 - S)), S the AI share of AI R&D work and K research compute. S rises along a logistic path whose yearly slope varies by developer and year; ln K grows 1.0-1.6 per year plus yearly noise (sd 0.3). Each developer releases a model every 2-6 months (uniform); every release is a designated frontier model unless an option below says otherwise. Measured ln C = scale_v * true ln C + offset_v + noise, with v the benchmark suite version in use. S and K are measured once a year at the five yearly boundaries. Release dates are calendar days.

THE PROCEDURE.
- H1 ("supported" means a registered positive association, beta > 0.5). For each developer and each of the four yearly windows: the slope of measured ln C on release time over the frontier models released in that window (an intercept per suite version; at least 3 models). This slope is regressed on the change in z = ln(1/(1 - S)) across the window and the change in ln K, with developer and window fixed effects. A window is dropped if S is missing at either boundary or above 0.95. A developer's S figures are used only if at least four consecutive yearly figures exist. Developers need at least 3 windows; at least 3 developers are needed. The 95% interval for beta is the wider of the classical and the developer-clustered (CR1) interval. "Supported" if its lower bound exceeds 0.5, otherwise "inconclusive" (or "not identifiable" when the gates fail, when fewer than 2 residual degrees of freedom remain, or when the regressors are nearly collinear: scaled condition number above 1e8). S counts only from series whose attribution method was published before the period measured; H1's error control is registered as conditional on the S error not following capability growth.
- Q1. For each developer, over its frontier models released after the start: ln C_i = a_v + s_v (exp(g tau_i) - 1)/g, with an intercept and a scale per suite version and one g, fitted by least squares. Only suite versions with at least 3 frontier models of that developer spanning at least 0.75 years are used; a developer needs at least 6 models. The developers' g values are averaged (at least 3 developers) with a t interval at 95%. "Supported" if the lower bound exceeds 0.105, "contradicted" if the upper bound is below 0.105, otherwise "inconclusive". Q1's estimand is the realised g of the developers used, at the release dates used.
- Tested error rates. H1: false "supported", over all runs and over runs that reach an estimate. Q1: false "supported" and false "contradicted" over all runs; lower bound above, and upper bound below, the realised g over runs that pass the gate.

OPTIONS (use only these, with values inside the ranges):
- variant: "industry shocks" (common shocks to compute, progress and adoption within each simulated industry), "smooth" (high, smoothly rising S), "heterogeneous" (lambda varies by developer, uniform on 0 to 2 lambda).
- idio: sd of developer-and-year shocks to progress, 0-0.5.
- rho_zk: correlation across developers between average adoption speed and compute growth, -0.9 to 0.9. rho_zk_year: the same for the year-to-year deviations, -0.9 to 0.9.
- turnover: "offset" or "scale": the benchmark suite is replaced at random times, shared within an industry; each version has its own offset (and, for "scale", its own scale). gap: (min, max) years between versions, min at least 0.25. scale: (min, max) range of version scales, within 0.3-2.0.
- release_timing: a, 0-2. Each gap between releases is multiplied by exp(-a (r/R0 - 1)), r the growth rate at the previous release (faster growth, earlier releases), kept within 1-12 months.
- designation_miss: probability that a frontier model is not designated, 0-0.5. designation_low: probability that a model whose figure is below the developer's earlier best on the same suite version is not designated, 0-0.5 (a breach of the rule that designation ignores the figure).
- s_mult: true S error = s_mult times the reported one, 1-4. s_ar: year-to-year autocorrelation of the S error, -0.9 to 0.9.
- s_missing: probability that a yearly S figure is not published, 0-0.5. s_missing_slow: extra probability of non-publication after a year of below-baseline capability growth, 0-0.8.
- k_sigma: sd of the error in measured ln K, 0-1.0 (default 0.2).
- selective: ONLY for the two reported scenarios below. Adds 0.05 * selective * (growth of true ln C over the past year - R0) / 0.3 to the measured S from the second yearly boundary on: AI is credited with more of the work after good years. Above 0, up to 1. It is outside H1's registered assumption, so these scenarios are reported, not tested.
- Not allowed: the variant "reverse" (exists only with lambda = 0).
Noise levels (sd of the ln C figure error / of the S error): today (0.3 / 0.07), precise S (0.3 / 0.015), precise (0.1 / 0.015), very precise (0.1 / 0.005). Developers: an integer from 3 to 20.

YOUR TASK. Propose exactly 10 scenarios: 4 for H1 and 4 for Q1 (tested), and 2 more for H1 with "selective" (reported only). Choose tested scenarios that you judge plausible for real data over the next five years AND likely to break error control, not merely to lower power. A scenario in which the test almost never reaches an estimate tells us little; aim for ones where at least about 1% of runs do. Use combinations that are genuinely new compared with the list below, and between them cover missing data, release timing, measurement error and designation. For the two reported ones, combine "selective" with conditions that are not in the list. For each scenario give: test; options as a Python dict; noise level; number of developers; and two or three sentences on why it could break error control and why it is plausible. Answer with a Markdown table (columns: id, test, options, noise, developers; ids CH-1..CH-4 for H1, CH-5..CH-8 for Q1, CH-R1 and CH-R2 for the reported ones), then the reasons, nothing else.

SCENARIOS USED SO FAR (options; noise; developers; no results are given). Defaults when an option is not listed: turnover gap (1, 2), scale (0.85, 1.15); selective True means 1.
H1:
- {}; precise; 3
- {}; precise; 10
- {}; very precise; 20
- {'variant': 'industry shocks'}; precise; 10
- {'variant': 'industry shocks'}; very precise; 20
- {'idio': 0.15}; very precise; 20
- {'s_mult': 2.0}; very precise; 20
- {'s_mult': 3.0}; very precise; 20
- {'k_sigma': 0.4}; very precise; 20
- {'turnover': 'offset'}; precise; 10
- {'turnover': 'scale'}; very precise; 20
- {'selective': True, 'idio': 0.15}; very precise; 20
- {'variant': 'industry shocks', 'idio': 0.15}; very precise; 20
- {'variant': 'industry shocks'}; very precise; 6
- {'s_mult': 2.0, 'variant': 'industry shocks'}; very precise; 20
- {'turnover': 'scale', 'scale': (0.7, 1.3)}; very precise; 20
- {'k_sigma': 0.4, 'rho_zk': 0.5}; very precise; 20
- {'k_sigma': 0.6, 'rho_zk': 0.5}; very precise; 20
- {'k_sigma': 0.4, 'rho_zk': 0.8}; very precise; 20
- {'k_sigma': 0.6, 'rho_zk': 0.8}; very precise; 20
- {'k_sigma': 0.4, 'rho_zk_year': 0.5}; very precise; 20
- {'k_sigma': 0.6, 'rho_zk_year': 0.5}; very precise; 20
- {'k_sigma': 0.4, 'rho_zk_year': 0.8}; very precise; 20
- {'k_sigma': 0.6, 'rho_zk_year': 0.8}; very precise; 20
- {'variant': 'industry shocks', 'idio': 0.2, 'selective': True}; very precise; 20
- {'variant': 'heterogeneous', 'idio': 0.15, 'rho_zk_year': 0.4, 'k_sigma': 0.4}; very precise; 5
- {'turnover': 'scale', 'scale': (0.7, 1.3), 'gap': (0.5, 1.0), 'rho_zk_year': 0.6, 'k_sigma': 0.3}; precise; 8
- {'s_missing': 0.2, 's_missing_slow': 0.4}; very precise; 20
- {'s_missing_slow': 0.4, 'idio': 0.15}; very precise; 20
- {'s_ar': 0.7}; very precise; 20
- {'s_ar': 0.7, 's_mult': 2.0}; very precise; 20
- {'release_timing': 1.0}; very precise; 20
- {'release_timing': 1.0, 'variant': 'industry shocks', 'idio': 0.15}; very precise; 20
- {'designation_miss': 0.2}; very precise; 20
- {'designation_low': 0.3, 'turnover': 'scale'}; very precise; 20
- {'selective': 0.02, 'idio': 0.2}; very precise; 20
- {'selective': 0.05, 'idio': 0.2}; very precise; 20
- {'selective': 0.25, 'variant': 'industry shocks', 'idio': 0.2}; very precise; 20
- {'rho_zk': 0.8, 'rho_zk_year': 0.85, 'k_sigma': 0.7, 'idio': 0.1}; precise; 18
- {'variant': 'industry shocks', 'idio': 0.15, 'rho_zk_year': 0.6, 's_ar': 0.7}; precise S; 20
- {'release_timing': 1.5, 's_missing_slow': 0.45, 's_missing': 0.05, 'idio': 0.3}; very precise; 20
Q1:
- {}; today; 3
- {}; today; 10
- {}; today; 20
- {}; precise; 20
- {'variant': 'industry shocks'}; today; 3
- {'variant': 'industry shocks'}; today; 10
- {'variant': 'industry shocks'}; today; 20
- {'idio': 0.15}; today; 10
- {'turnover': 'offset'}; today; 10
- {'turnover': 'scale'}; today; 10
- {'turnover': 'offset'}; today; 20
- {'turnover': 'scale'}; today; 20
- {'turnover': 'scale'}; precise; 20
- {'turnover': 'scale', 'scale': (0.7, 1.3)}; today; 10
- {'turnover': 'scale', 'gap': (0.5, 1)}; today; 10
- {'turnover': 'scale', 'gap': (2, 3)}; today; 10
- {'variant': 'industry shocks', 'turnover': 'scale'}; today; 10
- {'variant': 'industry shocks', 'turnover': 'scale'}; today; 20
- {'turnover': 'scale'}; today; 3
- {'idio': 0.15, 'turnover': 'scale', 'scale': (0.7, 1.3), 'gap': (0.75, 1.5)}; precise; 20
- {'turnover': 'scale', 'scale': (0.5, 1.5)}; precise; 10
- {'variant': 'industry shocks', 'turnover': 'scale'}; precise; 10
- {'variant': 'industry shocks', 'turnover': 'scale'}; precise; 20
- {'variant': 'smooth', 'turnover': 'scale', 'scale': (0.7, 1.3), 'gap': (0.5, 1.0)}; today; 20
- {'variant': 'heterogeneous', 'idio': 0.25, 'rho_zk': 0.6}; today; 4
- {'variant': 'industry shocks', 'idio': 0.2, 'rho_zk_year': 0.7, 'turnover': 'offset', 'gap': (0.5, 1.0)}; precise; 20
- {'turnover': 'scale', 'gap': (0.5, 1)}; today; 20
- {'turnover': 'scale', 'scale': (0.7, 1.3), 'gap': (0.75, 1.5)}; today; 10
- {'turnover': 'scale', 'scale': (0.7, 1.3), 'gap': (0.75, 1.5)}; today; 20
- {'release_timing': 1.0}; today; 10
- {'release_timing': 1.0, 'turnover': 'scale', 'scale': (0.7, 1.3), 'gap': (0.75, 1.5)}; today; 20
- {'designation_miss': 0.2}; today; 10
- {'designation_low': 0.3, 'turnover': 'scale'}; today; 10
- {'designation_low': 0.3, 'turnover': 'scale'}; today; 20
- {'release_timing': 1.5, 'designation_low': 0.35, 'idio': 0.25}; today; 18
- {'turnover': 'scale', 'gap': (1.0, 1.6), 'scale': (0.5, 1.7), 'idio': 0.1}; precise; 20
- {'variant': 'industry shocks', 'idio': 0.1, 'release_timing': 1.0}; precise; 20

---

## The critic's scenarios

Added after the chat, 2026-12-24. The answer, with the critic's reasons, is in [`HELDOUT_ROWS_v0.8.4.md`](HELDOUT_ROWS_v0.8.4.md).

| Row | Test | Options | Noise | Developers | Status |
|---|---|---|---|---|---|
| CH-1 | H1 | `{'s_missing': 0.08, 's_missing_slow': 0.3, 'rho_zk_year': 0.65, 'k_sigma': 0.5, 'idio': 0.15}` | very precise | 20 | tested |
| CH-2 | H1 | `{'variant': 'industry shocks', 'release_timing': 1.3, 'designation_low': 0.25, 'idio': 0.2}` | precise | 18 | tested |
| CH-3 | H1 | `{'s_ar': -0.6, 's_mult': 2.0, 'rho_zk_year': 0.8, 'k_sigma': 0.6}` | very precise | 20 | tested |
| CH-4 | H1 | `{'variant': 'heterogeneous', 'turnover': 'scale', 'scale': (0.6, 1.5), 'gap': (1.2, 2.0), 'rho_zk_year': 0.7, 'k_sigma': 0.45}` | very precise | 20 | tested |
| CH-5 | Q1 | `{'variant': 'industry shocks', 'release_timing': 1.7, 'designation_low': 0.4, 'idio': 0.2}` | today | 20 | tested |
| CH-6 | Q1 | `{'turnover': 'scale', 'gap': (0.85, 1.4), 'scale': (0.4, 1.8), 'designation_miss': 0.15, 'release_timing': 1.2}` | today | 20 | tested |
| CH-7 | Q1 | `{'variant': 'smooth', 'idio': 0.3, 'release_timing': 1.5, 'designation_low': 0.35}` | precise | 20 | tested |
| CH-8 | Q1 | `{'variant': 'industry shocks', 'turnover': 'scale', 'gap': (1.3, 2.2), 'scale': (0.6, 1.6), 'designation_low': 0.3, 'release_timing': 0.8}` | precise | 20 | tested |
| CH-R1 | H1 | `{'selective': 0.15, 's_ar': 0.6, 's_missing_slow': 0.25, 'idio': 0.2}` | very precise | 20 | reported |
| CH-R2 | H1 | `{'selective': 0.1, 'release_timing': 1.3, 'rho_zk_year': 0.7, 'k_sigma': 0.5, 'idio': 0.2}` | very precise | 20 | reported |

## λ and numbers of replications used

Added before the freeze, 2026-12-24. Targets: β = 0.5 for H1 rows, g = 0.105 for Q1 rows. No row was dropped and none reaches a cap. The pilot (seed 20841224) printed only the numbers shown here.

| Row | λ, starting value | λ used | Check: mean on 60 other populations (standard error) | Pilot: runs with an estimate | Replications |
|---|---|---|---|---|---|
| CH-1 | 0.4592 | 0.4696 | 0.4999 (0.0014) | 19,890 of 20,000 (99.450%) | 35,000 |
| CH-2 | 0.6709 | 0.6569 | 0.4951 (0.0015) | 19,959 of 20,000 (99.795%) | 35,000 |
| CH-3 | 0.3514 | 0.3508 | 0.5013 (0.0007) | 20,000 of 20,000 (100.000%) | 30,000 |
| CH-4 | 0.4092 | 0.4088 | 0.4987 (0.0011) | 13,505 of 20,000 (67.525%) | 45,000 |
| CH-5 | 0.7244 | 0.7250 | 0.1052 (0.0002) | 20,000 of 20,000 (100.000%) | 30,000 |
| CH-6 | 0.6682 | 0.6701 | 0.1050 (0.0001) | 20,000 of 20,000 (100.000%) | 30,000 |
| CH-7 | 0.4674 | 0.4708 | 0.1050 (0.0001) | 20,000 of 20,000 (100.000%) | 30,000 |
| CH-8 | 0.7072 | 0.7044 | 0.1052 (0.0002) | 20,000 of 20,000 (100.000%) | 30,000 |
| CH-R1 | 0.6994 | 0.7003 | 0.4967 (0.0017) | 19,998 of 20,000 (99.990%) | 35,000 |
| CH-R2 | 0.4217 | 0.4362 | 0.4998 (0.0018) | 20,000 of 20,000 (100.000%) | 30,000 |

**Before the freeze** the program ran every row without a crash, and on 15 to 30 replications a row gave the same result as the full pipeline ([`test_lock_heldout.py`](../04-analysis/tests/test_lock_heldout.py), which prints only whether they agree). The author has seen no outcome and no error count of these rows.

## The code audit, before the run

Step 3 of the order of work. The six answers are in [`05-critique/`](../05-critique/README.md); the author reproduced every reported defect and fixed those listed in the response in `172fdf1`.
- **One fix changes which records H1 can see:** a figure of S or K for another period that ends on the same day no longer replaces the right one (part B, defect 1). By step 3 and the observer's own rule, H1's grid would be run again first. **The observer made a one-off exception before the fix was written** (2026-12-24): the simulation has one figure per period and does not run that code, so a rerun could not test the fix.
- **`prepare.py` now stops at malformed records** (a `|` in a developer identifier, a contradictory version order, a date in another form), which the observer allowed without a new grid.
- **What decides H1 and Q1 is unchanged:** [`check_outcome_path.py`](../04-analysis/tests/check_outcome_path.py) finds all 46 functions and constants that `run_h1` and `run_q1` reach identical to the freeze commit of v0.8.3, and all 21 that `run_q1` reaches identical to that of v0.8.2. Rows H1-1 and Q1-1 give exactly their committed counts.

## Result: not met

Added after the run. **Seven of the eight tested rows pass; CH-8 (Q1) fails two of its four rates** ([results](lock_heldout_v084_results.md), unedited).

| Rate in CH-8 | Count | Limit | |
|---|---|---|---|
| False "supported", all runs | 226 of 30,000 (0.75%) | 835 | pass |
| False "contradicted", all runs | 210 of 30,000 (0.70%) | 835 | pass |
| Interval wholly above the realised g | 2,736 of 30,000 (9.12%) | 835 | **fail** |
| Interval wholly below the realised g | 2,592 of 30,000 (8.64%) | 835 | **fail** |

- **By the rule above, the lock stops.** There is no second run, and CH-8 stays a tested row. The observer decides what happens to Q1.
- **Checks:** the six file hashes in the results match the freeze commit; a separate recount gives every count and limit again; `--row CH-8` gives the same six blocks; every block shows the failure.
- **Cause (post hoc):** the fit weights a suite version by its scale squared, its registered target does not ([`diag_v084_ch8.py`](dev_v08/diag_v084_ch8.py), [log](dev_v08/diag_v084_ch8.log); pre-registration, section 6.6). The script's text says its hypothesis was written before it ran; script and log were committed together, so the history does not show that.
- **A possible correction** was tried on development seeds only ([`diag_v084_q1_weights.py`](dev_v08/diag_v084_q1_weights.py), [log](dev_v08/diag_v084_q1_weights.log)): each version is weighted by its spread of release dates over its own variation, in the fit and in the target, so that a version's scale cannot matter. The misses in CH-8 fall from 9.1% and 8.4% to 1.2% and 0.6% (6,000 runs). In two rows with ordinary suite changes one side is at 2.8–3.0% (3,000 runs, standard error 0.3 points), 0.2–0.3 points above the registered fit on the same draws and close to the limit, so a new grid could fail. It would also change what Q1 measures: with industry shocks its target differs from the registered one by 0.025 on average, about a quarter of the threshold of 0.105. It changes nothing in this grid.
- **Selective attribution** (reported): CH-R1 6.6%, CH-R2 4.2% of runs with an estimate, both above the limit.

## Errata

None.
