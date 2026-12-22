# v0.8 plan and promises ledger (working file)

Status: **working draft, not part of the pre-registration.** It lists every commitment the v0.7 response (and earlier responses still open) made for the next version, the observer's v0.8 decisions, and where each item ends up. Each row is ticked only when the change is committed.

## Observer decisions (logs/human-interventions.md, 2026-12-21)

| Decision | Where it goes |
|---|---|
| Make v0.8 | everything below |
| H1 takes only S series whose attribution method was published before the period measured; plain self-reports are not eligible | §3.2, §3.4, `prepare.py`, `SCHEMA.md`, series template, tests, §6.7, §9 |
| Every rate tested with the 99.9 % binomial rule at the denominator reached; below 25,000 labelled "tested at reduced power" with its power stated; replaces the cap rule | `power_simulation.py` (`check_rate`, `verdict_of`, results text), lock grid |
| Final held-out scenarios written by the GPT critic from a results-free brief, before the code is frozen; the observer was to run that chat (in the event the author ran it, at the observer's direction); the author sees no outcome of them before the run | held-out brief, freeze order |

## Promises from the v0.7 response

| # | Promise | Status |
|---|---|---|
| 1 | No waiver; new grid, new seeds, new scenarios; failed rows kept; diagnostics on development seeds, labelled post hoc | diagnostics in `02-model/dev_v08/` use seeds 20300101+ |
| 2 | Option (a) as decided above | done: `prepare.py`, tests, §3.2, §6.1 (conditional assumption), §9 |
| 3 | Grid rows where release timing depends on recent capability growth; report release-date g, whole-period g and process statements separately; check documents for drift | rows H1-29, H1-30, Q1-27, Q1-28; the results file reports the three Q1 quantities separately; drift check before the write-up |
| 4 | Reduced-power rule (as decided) | done: `check_rate`, `verdict_of`, §6.6 |
| 6 | Operating characteristics of the stopping rule, 1 %–100 % identification | done: `diag_v08_stop` |
| 7 | Simulated records with missing periods, persistent S errors, results-dependent disclosure, irregular release dates, inconsistent designations, run end to end through both scripts; grid rows where they change the model or measurement, parity tests where they change only files | done: options in `simulate`/`measure`; rows H1-25 to H1-32, Q1-27 to Q1-31; parity 1,800 of 1,800 |
| 8 | Every failed row of v0.5–v0.7 kept as a regression row; held-out set from the critic | all v0.7 rows kept (they include the failed v0.5/v0.6 rows); brief written; critic's rows pending |
| 9 | Reports attach "supported" to "the registered positive association"; signed β̂ with interval, source quality and missing data per developer, in one table | label: done after the v0.8 re-review ("supported under H1's attribution assumption"); per-developer table done after the second v0.8 re-review ("H1 by developer", §6.1) |
| 13 | Designation's source and date must predate the model's first published figure; logged | done: `prepare.py`, test, §3.1, SCHEMA |
| 14 | Results file states the full pass rule | done in `main()` |
| 26 (v0.4) | Grid states the Q1 threshold case explicitly and symmetrically | done in code and results text (≤ 0.105 / ≥ 0.105); grid file pending |
| commit order | Grid committed alone, before the commit that freezes the code | freeze order |
| boundary value | Results file states the noise-free population's own error for β at the calibrated λ (0.50013) | done in `main()`: five populations (smoke run: sd about 0.005) |
| next review | `git bundle` of the reviewed SHA, with SHA-256, if the observer agrees to send it | observer agreed (2026-12-22); procedure in `CRITIC_BRIEF.md`, tested; bundle made when the review is sent |
| 3 (drift) | Drift check across documents | not done thoroughly before the write-up: the GPT-6.2 re-review of v0.8 found the §7.3 drift (finding 11); fixed after it, with §2 and §7.1 reconciled with the negative reading |

## Freeze order

1. Commit the procedure and simulator, including the new options (items 3, 7).
2. Write the results-free held-out brief from that simulator: what options exist, mapping rules, what happens to a proposal that cannot be implemented. The observer was to run the GPT chat; the author ran it at the observer's direction.
3. Commit GPT's rows verbatim with a hash. Crash check only; no rule change after reading them.
4. Commit the grid alone.
5. A separate freeze commit, then one run with new seeds.

## Development diagnostics (post hoc, after the v0.7 lock run; development seeds 20300101–20300501 only)

Logs are next to the scripts in this folder. None of these runs used a lock seed.

**H1: HO-1 decomposed** (`diag_v08_ho1`, `diag_v08_ho1_small`, `diag_v08_sel_size`; very precise noise, 20 developers, true β = 0.5, 25,000 runs per row; limit 2.81 %):

| Data-generating process | False "supported" | Median β̂ |
|---|---|---|
| industry + developer shocks 0.2, no selective attribution | 1.62 % | 0.49 |
| selective attribution alone (v0.7 strength) | 0.28 % | 0.33 |
| selective + developer shocks 0.2 | 5.58 % | 0.66 |
| HO-1 (industry + developer 0.2 + selective) | 3.78 % | 0.60 |
| HO-1 form, selective ×0.02 / ×0.05 / ×0.1 / ×0.25 / ×0.5 / ×0.75 | 2.42 / 3.54 / 4.96 / 7.06 / 6.62 / 5.19 % | 0.58 / 0.66 / 0.73 / 0.77 / 0.72 / 0.66 |
| developer shocks 0.2, selective ×0.5 | 9.89 % | 0.80 |
| developer shocks 0.15, selective ×0.02 / ×0.05 / ×0.1 | 1.96 / 2.64 / 3.78 % | 0.55 / 0.60 / 0.66 |

- The interval is not the problem: without selective attribution HO-1's shocks give 1.6 %. The failure needs developer shocks **and** an S error that follows capability growth.
- The effect is not monotone in strength. It peaks near ×0.25 (7 %) and falls at the v0.7 strength, where the error dominates the regressor. HO-1 sat past the peak, so v0.7 **understated** H1's exposure.
- Size, in points of S, within developer and window (what the regression sees): the v0.7 strength is an error with sd 10.2 points; ×0.02 is 0.20 points; ×0.05 is 0.51 points. The true yearly change in S has sd 7.8 points; the "very precise" sampling SE is 0.5 points.
- So H1 holds its error rate only if the part of the S error that follows capability growth is below about **0.2–0.5 points of S**, and less when developer shocks are larger. A rule that the attribution method is published in advance makes such an error less likely; it cannot show that it is that small. Under option (a), H1's validity is conditional on that assumption, which the data cannot check.

**Q1** (`diag_v08_q1`, `diag_v08_q1_bias`; population g = 0.105):

- Upper bound below the realised g is about 3.0 % only with suite versions replaced every 0.5–1 years **and** today's capability noise (σ = 0.3), with 20 developers; 2.7–2.8 % with 10. Scale range does not matter. With versions every 0.75–1.5 or 1–2 years every cell is at or below 2.57 %; with precise capability figures every cell is at or below 2.31 %.
- Cause: in those cells the estimate is biased downwards, median ĝ − realised g = −0.034 to −0.045; with precise figures −0.001. Noisy figures on short-lived suite versions pull ĝ towards zero. The interval is wide enough to keep each tail near 2.5–3 %, but not below 2.5 %.
- HO-4 (smooth adoption, same turnover) is the same cell: 3.07 %.

**Stopping rule** (`diag_v08_stop`, finding 6; 1,000,000 simulated rows per setting): at a true rate of 2.5 % the chance of a false failure is 0.085–0.104 % for every identification rate from 1 % to 100 %, for rates over all runs (errors drawn only among the runs that reach an analysis) and conditional rates. Power against 3 % for a conditional rate is 96–97 % down to 7 % identification, 61 % at 3 % and 13 % at 1 % (reduced power). No change to a fixed number of runs is needed.

## Author's additions not yet approved by the observer (finding 15)

1. A model whose designation source is dated **after** its first published figure, on either series, is excluded and logged (rule 3.1); the same day is allowed. A missing designation source or date is a schema error.
2. Under the reduced-power rule, a rate with denominator 0 passes (no run reached the analysis; count 0 ≤ limit 0).
3. A change of attribution method within an S series starts a new series, whose method date is the new method's publication date (as for the other changes in §3.2, points 1–4). The classification protocol remains an allowed departure only if the published method already allows for it.
4. K series need no published attribution method.

## Observer decisions after the diagnostics (logs/human-interventions.md, 2026-12-21)

- **H1:** kept as a test under pre-fixed attribution, with its error control stated as conditional on no S error that follows capability growth above about 0.2 points of S. Selective-attribution rows are reported, not tested; HO-1 is reclassified by this decision.
- **Q1:** suite versions with fewer than 3 frontier models of the developer, or spanning less than 0.75 years, are dropped before the fit (values fixed before the test below).
- **Additions 1–4 above:** approved.

**Test of the Q1 rule** (`diag_v08_q1_rule`, seeds 20300601+, one run, no tuning after it): with versions every 0.75–1.5 or 1–2 years the bias is gone (median ĝ − realised g −0.005 to +0.001) and every one-sided miss is at or below 2.52 %. With versions every 0.5–1 years Q1 almost never qualifies (49 of 40,000 runs pass the gate with 10 developers, 289 with 20); its false decisions over all runs are at most 0.02 %. The price: if the real suite is revised about yearly or faster, Q1 will usually be "not identifiable".
