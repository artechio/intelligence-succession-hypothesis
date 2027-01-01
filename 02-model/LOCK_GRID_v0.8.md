# Lock grid v0.8

**Status:** fixed before any run with the v0.8 lock seed. It is committed **alone**, after the critic's held-out rows ([`HELDOUT_ROWS_v0.8.md`](HELDOUT_ROWS_v0.8.md), commit `1734d62`) and **before** the separate commit that freezes the code for the run. The v0.7 grid ([`LOCK_GRID_v0.7.md`](LOCK_GRID_v0.7.md)) was not met (HO-1, Q1-15, HO-4). Under its rule, a changed procedure needs a new grid with new seeds. This is that grid.

**What the author saw before writing it.** The v0.7 lock results, the GPT-6.2 re-review of v0.7, and the post hoc development diagnostics in [`dev_v08/`](dev_v08/) (development seeds 20300101–20300801 only, with logs; findings in [`V08_PLAN.md`](dev_v08/V08_PLAN.md)). They shaped the v0.8 procedure and the author rows. The six **held-out** rows (HO-1 to HO-6) were written by the critic, GPT-6.2, from a results-free brief ([`HELDOUT_BRIEF_v0.8.md`](HELDOUT_BRIEF_v0.8.md)). The author, not the observer, sent the brief, at the observer's direction ("You run the GPT chat"; logs/human-interventions.md), unchanged, in a temporary unpersonalized chat, and committed the answer verbatim; the author ran them only to check that they run (`dev_v08/check_v08_heldout_runs.log`), and computed no outcome or error count for them. The v0.7 held-out rows are now **seen** and are kept as regression rows HO7-1 to HO7-6.

**The procedure tested** is the v0.8 registered procedure (pre-registration §6.1–6.2), as implemented in `02-model/power_simulation.py` at the freeze commit: designated frontier models; window slopes with an intercept per suite version; the H1 regression with developer and window fixed effects and the wider of the classical and CR1 intervals; the Q1 fit with an intercept and a scale per suite version, using only versions with at least 3 frontier models of the developer spanning at least 0.75 years; gates and decision rules.

## Rows

Row i (counting from 0 in the order below) uses seed **20291223 + i**. λ: for H1 rows, the value at which the true β (noise-free population of 20,000 developers, seed 1) is 0.5; for Q1 rows, the value at which the population g is 0.105; set from the options that change the true model (`variant`, `idio`, `rho_zk`, `rho_zk_year`). Row H1-12 alone uses λ = 0. Options are those of `SC` in the code; defaults apply to options not listed.

| Row | Seed | Test | Scenario | Options | Noise | Developers | Class |
|---|---|---|---|---|---|---|---|
| H1-1 | 20291223 | H1 | main | `{}` | precise | 3 | regression (v0.5–v0.7) |
| H1-2 | 20291224 | H1 | main | `{}` | precise | 10 | regression (v0.5–v0.7) |
| H1-3 | 20291225 | H1 | main | `{}` | very precise | 20 | regression (v0.5–v0.7) |
| H1-4 | 20291226 | H1 | industry shocks | `{'variant': 'industry shocks'}` | precise | 10 | regression (v0.5–v0.7) |
| H1-5 | 20291227 | H1 | industry shocks | `{'variant': 'industry shocks'}` | very precise | 20 | regression (v0.5–v0.7) |
| H1-6 | 20291228 | H1 | developer shocks | `{'idio': 0.15}` | very precise | 20 | regression (v0.5–v0.7) |
| H1-7 | 20291229 | H1 | S error 2× | `{'s_mult': 2.0}` | very precise | 20 | regression (v0.5–v0.7) |
| H1-8 | 20291230 | H1 | S error 3× | `{'s_mult': 3.0}` | very precise | 20 | regression (v0.5–v0.7) |
| H1-9 | 20291231 | H1 | compute error 2× | `{'k_sigma': 0.4}` | very precise | 20 | regression (v0.5–v0.7) |
| H1-10 | 20291232 | H1 | suite turnover | `{'turnover': 'offset'}` | precise | 10 | regression (v0.5–v0.7) |
| H1-11 | 20291233 | H1 | suite turnover, scale 0.85–1.15 | `{'turnover': 'scale'}` | very precise | 20 | regression (v0.5–v0.7) |
| H1-12 | 20291234 | H1 | selective attribution + developer shocks, λ = 0 | `{'selective': True, 'idio': 0.15}` | very precise | 20 | reported, not tested |
| H1-13 | 20291235 | H1 | industry shocks + developer shocks | `{'variant': 'industry shocks', 'idio': 0.15}` | very precise | 20 | regression (v0.5–v0.7) |
| H1-14 | 20291236 | H1 | industry shocks | `{'variant': 'industry shocks'}` | very precise | 6 | regression (v0.5–v0.7) |
| H1-15 | 20291237 | H1 | S error 2× + industry shocks | `{'s_mult': 2.0, 'variant': 'industry shocks'}` | very precise | 20 | regression (v0.5–v0.7) |
| H1-16 | 20291238 | H1 | suite turnover, scale 0.7–1.3 | `{'turnover': 'scale', 'scale': (0.7, 1.3)}` | very precise | 20 | regression (v0.5–v0.7) |
| Q1-1 | 20291239 | Q1 | main | `{}` | today | 3 | regression (v0.5–v0.7) |
| Q1-2 | 20291240 | Q1 | main | `{}` | today | 10 | regression (v0.5–v0.7) |
| Q1-3 | 20291241 | Q1 | main | `{}` | today | 20 | regression (v0.5–v0.7) |
| Q1-4 | 20291242 | Q1 | main | `{}` | precise | 20 | regression (v0.5–v0.7) |
| Q1-5 | 20291243 | Q1 | industry shocks | `{'variant': 'industry shocks'}` | today | 3 | regression (v0.5–v0.7) |
| Q1-6 | 20291244 | Q1 | industry shocks | `{'variant': 'industry shocks'}` | today | 10 | regression (v0.5–v0.7) |
| Q1-7 | 20291245 | Q1 | industry shocks | `{'variant': 'industry shocks'}` | today | 20 | regression (v0.5–v0.7) |
| Q1-8 | 20291246 | Q1 | developer shocks | `{'idio': 0.15}` | today | 10 | regression (v0.5–v0.7) |
| Q1-9 | 20291247 | Q1 | suite turnover | `{'turnover': 'offset'}` | today | 10 | regression (v0.5–v0.7) |
| Q1-10 | 20291248 | Q1 | suite turnover, scale 0.85–1.15 | `{'turnover': 'scale'}` | today | 10 | regression (v0.5–v0.7) |
| Q1-11 | 20291249 | Q1 | suite turnover | `{'turnover': 'offset'}` | today | 20 | regression (v0.5–v0.7) |
| Q1-12 | 20291250 | Q1 | suite turnover, scale 0.85–1.15 | `{'turnover': 'scale'}` | today | 20 | regression (v0.5–v0.7) |
| Q1-13 | 20291251 | Q1 | suite turnover, scale 0.85–1.15 | `{'turnover': 'scale'}` | precise | 20 | regression (v0.5–v0.7) |
| Q1-14 | 20291252 | Q1 | suite turnover, scale 0.7–1.3 | `{'turnover': 'scale', 'scale': (0.7, 1.3)}` | today | 10 | regression (v0.5–v0.7) |
| Q1-15 | 20291253 | Q1 | suite turnover, scale 0.85–1.15, every 0.5–1 years | `{'turnover': 'scale', 'gap': (0.5, 1)}` | today | 10 | regression (v0.5–v0.7) |
| Q1-16 | 20291254 | Q1 | suite turnover, scale 0.85–1.15, every 2–3 years | `{'turnover': 'scale', 'gap': (2, 3)}` | today | 10 | regression (v0.5–v0.7) |
| Q1-17 | 20291255 | Q1 | industry shocks + suite turnover, scale 0.85–1.15 | `{'variant': 'industry shocks', 'turnover': 'scale'}` | today | 10 | regression (v0.5–v0.7) |
| Q1-18 | 20291256 | Q1 | industry shocks + suite turnover, scale 0.85–1.15 | `{'variant': 'industry shocks', 'turnover': 'scale'}` | today | 20 | regression (v0.5–v0.7) |
| Q1-19 | 20291257 | Q1 | suite turnover, scale 0.85–1.15 | `{'turnover': 'scale'}` | today | 3 | regression (v0.5–v0.7) |
| Q1-20 | 20291258 | Q1 | developer shocks + suite turnover, scale 0.7–1.3, every 0.75–1.5 years | `{'idio': 0.15, 'turnover': 'scale', 'scale': (0.7, 1.3), 'gap': (0.75, 1.5)}` | precise | 20 | regression (v0.5–v0.7) |
| Q1-21 | 20291259 | Q1 | suite turnover, scale 0.5–1.5 | `{'turnover': 'scale', 'scale': (0.5, 1.5)}` | precise | 10 | regression (v0.5–v0.7) |
| H1-17 | 20291260 | H1 | compute error 2× + adoption–compute correlation 0.5 | `{'k_sigma': 0.4, 'rho_zk': 0.5}` | very precise | 20 | regression (v0.5–v0.7) |
| H1-18 | 20291261 | H1 | compute error 3× + adoption–compute correlation 0.5 | `{'k_sigma': 0.6, 'rho_zk': 0.5}` | very precise | 20 | regression (v0.5–v0.7) |
| H1-19 | 20291262 | H1 | compute error 2× + adoption–compute correlation 0.8 | `{'k_sigma': 0.4, 'rho_zk': 0.8}` | very precise | 20 | regression (v0.5–v0.7) |
| H1-20 | 20291263 | H1 | compute error 3× + adoption–compute correlation 0.8 | `{'k_sigma': 0.6, 'rho_zk': 0.8}` | very precise | 20 | regression (v0.5–v0.7) |
| H1-21 | 20291264 | H1 | compute error 2× + yearly adoption–compute correlation 0.5 | `{'k_sigma': 0.4, 'rho_zk_year': 0.5}` | very precise | 20 | regression (v0.5–v0.7) |
| H1-22 | 20291265 | H1 | compute error 3× + yearly adoption–compute correlation 0.5 | `{'k_sigma': 0.6, 'rho_zk_year': 0.5}` | very precise | 20 | regression (v0.5–v0.7) |
| H1-23 | 20291266 | H1 | compute error 2× + yearly adoption–compute correlation 0.8 | `{'k_sigma': 0.4, 'rho_zk_year': 0.8}` | very precise | 20 | regression (v0.5–v0.7) |
| H1-24 | 20291267 | H1 | compute error 3× + yearly adoption–compute correlation 0.8 | `{'k_sigma': 0.6, 'rho_zk_year': 0.8}` | very precise | 20 | regression (v0.5–v0.7) |
| Q1-22 | 20291268 | Q1 | industry shocks + suite turnover, scale 0.85–1.15 | `{'variant': 'industry shocks', 'turnover': 'scale'}` | precise | 10 | regression (v0.5–v0.7) |
| Q1-23 | 20291269 | Q1 | industry shocks + suite turnover, scale 0.85–1.15 | `{'variant': 'industry shocks', 'turnover': 'scale'}` | precise | 20 | regression (v0.5–v0.7) |
| HO7-1 | 20291270 | H1 | v0.7 held-out HO-1 | `{'variant': 'industry shocks', 'idio': 0.2, 'selective': True}` | very precise | 20 | reported, not tested |
| HO7-2 | 20291271 | H1 | v0.7 held-out HO-2 | `{'variant': 'heterogeneous', 'idio': 0.15, 'rho_zk_year': 0.4, 'k_sigma': 0.4}` | very precise | 5 | v0.7 held-out, seen |
| HO7-3 | 20291272 | H1 | v0.7 held-out HO-3 | `{'turnover': 'scale', 'scale': (0.7, 1.3), 'gap': (0.5, 1.0), 'rho_zk_year': 0.6, 'k_sigma': 0.3}` | precise | 8 | v0.7 held-out, seen |
| HO7-4 | 20291273 | Q1 | v0.7 held-out HO-4 | `{'variant': 'smooth', 'turnover': 'scale', 'scale': (0.7, 1.3), 'gap': (0.5, 1.0)}` | today | 20 | v0.7 held-out, seen |
| HO7-5 | 20291274 | Q1 | v0.7 held-out HO-5 | `{'variant': 'heterogeneous', 'idio': 0.25, 'rho_zk': 0.6}` | today | 4 | v0.7 held-out, seen |
| HO7-6 | 20291275 | Q1 | v0.7 held-out HO-6 | `{'variant': 'industry shocks', 'idio': 0.2, 'rho_zk_year': 0.7, 'turnover': 'offset', 'gap': (0.5, 1.0)}` | precise | 20 | v0.7 held-out, seen |
| H1-25 | 20291276 | H1 | S figures missing, at random 0.2 and after slow years 0.4 | `{'s_missing': 0.2, 's_missing_slow': 0.4}` | very precise | 20 | v0.8 author |
| H1-26 | 20291277 | H1 | S figures missing after slow years 0.4 + developer shocks | `{'s_missing_slow': 0.4, 'idio': 0.15}` | very precise | 20 | v0.8 author |
| H1-27 | 20291278 | H1 | persistent S error 0.7 | `{'s_ar': 0.7}` | very precise | 20 | v0.8 author |
| H1-28 | 20291279 | H1 | persistent S error 0.7 + S error 2× | `{'s_ar': 0.7, 's_mult': 2.0}` | very precise | 20 | v0.8 author |
| H1-29 | 20291280 | H1 | release timing 1.0 | `{'release_timing': 1.0}` | very precise | 20 | v0.8 author |
| H1-30 | 20291281 | H1 | release timing 1.0 + industry shocks + developer shocks | `{'release_timing': 1.0, 'variant': 'industry shocks', 'idio': 0.15}` | very precise | 20 | v0.8 author |
| H1-31 | 20291282 | H1 | designations missed 0.2 | `{'designation_miss': 0.2}` | very precise | 20 | v0.8 author |
| H1-32 | 20291283 | H1 | designations missed when low 0.3 + suite turnover, scale 0.85–1.15 | `{'designation_low': 0.3, 'turnover': 'scale'}` | very precise | 20 | v0.8 author |
| Q1-24 | 20291284 | Q1 | suite turnover, scale 0.85–1.15, every 0.5–1 years (20 developers) | `{'turnover': 'scale', 'gap': (0.5, 1)}` | today | 20 | v0.8 author |
| Q1-25 | 20291285 | Q1 | suite turnover, scale 0.7–1.3, every 0.75–1.5 years | `{'turnover': 'scale', 'scale': (0.7, 1.3), 'gap': (0.75, 1.5)}` | today | 10 | v0.8 author |
| Q1-26 | 20291286 | Q1 | suite turnover, scale 0.7–1.3, every 0.75–1.5 years | `{'turnover': 'scale', 'scale': (0.7, 1.3), 'gap': (0.75, 1.5)}` | today | 20 | v0.8 author |
| Q1-27 | 20291287 | Q1 | release timing 1.0 | `{'release_timing': 1.0}` | today | 10 | v0.8 author |
| Q1-28 | 20291288 | Q1 | release timing 1.0 + suite turnover, scale 0.7–1.3, every 0.75–1.5 years | `{'release_timing': 1.0, 'turnover': 'scale', 'scale': (0.7, 1.3), 'gap': (0.75, 1.5)}` | today | 20 | v0.8 author |
| Q1-29 | 20291289 | Q1 | designations missed 0.2 | `{'designation_miss': 0.2}` | today | 10 | v0.8 author |
| Q1-30 | 20291290 | Q1 | designations missed when low 0.3 + suite turnover, scale 0.85–1.15 | `{'designation_low': 0.3, 'turnover': 'scale'}` | today | 10 | v0.8 author |
| Q1-31 | 20291291 | Q1 | designations missed when low 0.3 + suite turnover, scale 0.85–1.15 | `{'designation_low': 0.3, 'turnover': 'scale'}` | today | 20 | v0.8 author |
| H1-R1 | 20291292 | H1 | selective attribution ×0.02 + developer shocks 0.2 | `{'selective': 0.02, 'idio': 0.2}` | very precise | 20 | reported, not tested |
| H1-R2 | 20291293 | H1 | selective attribution ×0.05 + developer shocks 0.2 | `{'selective': 0.05, 'idio': 0.2}` | very precise | 20 | reported, not tested |
| H1-R3 | 20291294 | H1 | selective attribution ×0.25 + industry shocks + developer shocks 0.2 | `{'selective': 0.25, 'variant': 'industry shocks', 'idio': 0.2}` | very precise | 20 | reported, not tested |
| HO-1 | 20291295 | H1 | HO-1 | `{'rho_zk': 0.8, 'rho_zk_year': 0.85, 'k_sigma': 0.7, 'idio': 0.1}` | precise | 18 | held-out (critic) |
| HO-2 | 20291296 | H1 | HO-2 | `{'variant': 'industry shocks', 'idio': 0.15, 'rho_zk_year': 0.6, 's_ar': 0.7}` | precise S | 20 | held-out (critic) |
| HO-3 | 20291297 | H1 | HO-3 | `{'release_timing': 1.5, 's_missing_slow': 0.45, 's_missing': 0.05, 'idio': 0.3}` | very precise | 20 | held-out (critic) |
| HO-4 | 20291298 | Q1 | HO-4 | `{'release_timing': 1.5, 'designation_low': 0.35, 'idio': 0.25}` | today | 18 | held-out (critic) |
| HO-5 | 20291299 | Q1 | HO-5 | `{'turnover': 'scale', 'gap': (1.0, 1.6), 'scale': (0.5, 1.7), 'idio': 0.1}` | precise | 20 | held-out (critic) |
| HO-6 | 20291300 | Q1 | HO-6 | `{'variant': 'industry shocks', 'idio': 0.1, 'release_timing': 1.0}` | precise | 20 | held-out (critic) |

78 rows: 73 tested, 5 reported (not tested).

## Error definitions

- **H1:** false "supported" over all runs, and over runs that reach an estimate (identifiable runs). Every row is at the threshold (true β = 0.5) or below it (H1-12, β ≈ 0), so every "supported" is false.
- **Q1:** false "supported" over all runs (the realised g is **at most** 0.105) and false "contradicted" over all runs (the realised g is **at least** 0.105); lower bound above, and upper bound below, the realised g over runs that pass the gate. The realised g is the Q1 fit to the true ln C at the frontier release dates used. The threshold case is now symmetric (v0.4 re-review, item 26); a realised g of exactly 0.105 has probability zero in the simulation.
- **Reported, not tested:** for Q1, the same misses against the v0.6 path target and the whole-period g; for every row, the outcome rates.

## Stopping and pass rule

- Each row runs in chunks of 5,000 replications from its own random stream until every tested denominator is at least 25,000, or 400,000 replications are done. The stopping rule uses only counts of runs and gate passes, never error counts. In development ([`dev_v08/diag_v08_stop.log`](dev_v08/diag_v08_stop.log)) it did not inflate the chance of a false failure: 0.085–0.104% at a true 2.5%, for identification rates from 1% to 100%.
- **Pass rule (observer's decision, 2026-12-21; replaces the v0.7 cap rule).** Every tested rate, at whatever denominator n it reaches, passes if its count is at most the 99.9% quantile of Binomial(n, 0.025).
  - A rate with n below 25,000 is labelled **"tested at reduced power"**, with its power against a true 3% stated in the results.
  - A rate with n = 0 passes: no run reached the analysis (author's rule, approved by the observer).
- **Reported rows** (H1-12, HO7-1, H1-R1 to H1-R3) are run and their rates shown with the same limits, but their verdict is "reported, not tested". They have selective attribution, which is outside H1's registered assumption (pre-registration §6.1; observer's decision).
- **Lock condition:** every tested row passes.
- **Chance of failing by chance.** A rate whose true value is exactly 2.5% fails with probability at most 0.1%. There are 220 tested rates (73 tested rows: 2 rates per H1 row, 4 per Q1 row), so the union bound on failing at least one by chance, if every true rate were exactly 2.5%, is 22%. Many rates in the earlier grids were well below 2.5%, but not all: in the v0.8 development runs, Q1 rows with suite changes sat at 2.0–2.6% on each side. The 16 v0.8 author rows and the six held-out rows have had only a smoke or crash run. The grid is therefore not certain to pass a procedure whose rates are near 2.5%.

## Known before the run: rows that pass mainly because Q1 declines to answer

Under the Q1 version rule, rows whose suite versions change every 0.5–1 years almost never pass Q1's gate. In development the corresponding cells passed it in 49 (10 developers), 289 and 343 (20 developers) of 40,000 runs. Rows Q1-15, Q1-24 and HO7-4 are such rows. They will run to the cap of 400,000 replications and reach roughly 500 to 3,500 gate-passing runs, so their conditional rates are tested at reduced power: about 1–11% power against a true 3%. **The two v0.7 Q1 failures (Q1-15 and HO7-4) are expected to pass mainly because Q1 returns "not identifiable", not because Q1's interval has become accurate in those conditions.** Their rates over all runs (false "supported", false "contradicted") are still tested at full size.

## If a run fails for a technical reason

If the run stops before the results file is written (a crash, memory exhaustion or a power failure), it is rerun unchanged, from the freeze commit, with the same seeds; the output is deterministic given the seeds. Partial output is discarded unread. This rule was added after the held-out rows were read; it does not depend on them.

## Not changed after this commit

No row, seed, option, error definition or rule in this file changes after it is committed. Any correction is appended below as a dated erratum; nothing is deleted. The code is frozen in a separate, later commit, and the grid is run once from that commit.

## Erratum 1 (2026-12-21, written after the run)

The section "Known before the run" named three rows whose conditional rates would be tested at reduced power (Q1-15, Q1-24, HO7-4). Two more were, and were not named: HO7-6 (offset turnover with versions every 0.5–1 years, the same cause; 3,701 gate-passing runs, power 12%) and HO7-3 (an H1 row identifiable in under 1% of runs; 3,299 identifiable runs, power 10%). Both pass. Nothing else in this file changes.

## Erratum 2 (2026-12-22, after the GPT-6.2 re-review of v0.8)

Text only; no row, seed, rule, count or verdict changes.
- **"Chance of failing by chance" is approximate (finding 6).** "Fails with probability at most 0.1%" is exact for a fixed denominator. Under this grid's stopping rule the denominator is random, and the development check ([`dev_v08/diag_v08_stop.log`](dev_v08/diag_v08_stop.log)) estimated the probability at 0.085–0.104%, not proved it. So the 22% union bound is approximate; at 0.104% per rate it would be 22.9%.
- **No rate passed with n = 0 (finding 4).** In the run, all 220 tested rates had n > 0: 211 had n ≥ 25,000, and 9, in five rows (Q1-15, Q1-24, HO7-3, HO7-4, HO7-6), were tested at reduced power. A pass with n = 0 would not have been evidence about the conditional rate.
- **What the pass count covers (finding 5).** "Every tested row passes" is a statement about this file's rule. The five reduced-power rows have 1–12% power against 3% on their conditional rates. The five selective-attribution rows are reported, not tested, and three of them are above the limit.

## Addendum (2026-12-22, observer's decision after the second GPT-6.2 re-review of v0.8)

Rule change for any later lock grid; no row, seed, count or verdict of this grid changes.
- **A rate with n = 0 is "not assessable", and the lock condition requires that no tested rate is not assessable** (finding 6). This replaces the rule above that such a rate passes. This grid's verdict is the same under either rule: no tested rate had n = 0 (Erratum 2), and the critic's independent audit of the results file found the same. The frozen simulator still implements the old rule; a later grid must implement the new one in its code.
