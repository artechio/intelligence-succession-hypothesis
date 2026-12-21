# Lock grid (v0.6)

**Status:** fixed before the v0.6 code was frozen and before any run with the v0.6 lock seed. The v0.5 grid ([`LOCK_GRID.md`](LOCK_GRID.md)) failed (rows H1-5, Q1-9, Q1-10; [`power_results.md`](power_results.md)). Under its own rule, a changed procedure needs a new grid with a new seed, committed before its run. This is that grid.

**What the author saw before writing it.** Unlike v0.5, this grid is written after a failed lock run and after development runs. The v0.5 lock results, and the development diagnostics in [`dev/`](dev/) (development seed only, with logs), shaped both the v0.6 procedure and this grid. The rows below say which scenarios were run during development. Rows marked **held out** were not run in any form before this file was committed.

## What it decides

The v0.6 design may be locked only if the registered procedure (pre-registration v0.6, section 6) passes **every** row below, run **once**, with the seed below.

If a row still fails after the confirmation stage (below), the result is recorded as "lock condition not met", in `power_results_v0.6.md` and in the pre-registration. There is no further rerun. Any further change needs a new grid file and new seeds, committed before its run.

## Confirmation stage (decided by the observer before the run)

**Why it exists.** In the development runs, several of the new suite-change checks sit at 2.6–2.9% for the procedure below. That is near the nominal 2.5%, but the single-run rule fails a check whose true rate is 2.85% about one time in three, and one at 2.6% about one time in sixteen. The author estimated that the 37-row grid would fail by chance about two times in three under the single-run rule. The observer was asked, and chose a confirmation stage committed in advance (see `logs/human-interventions.md`).

**The rule.**
- Every row is first run once, with the lock seed.
- A row that fails any tested rate is run **once more**, with the confirmation seed and 5,000 new replications.
- Its verdict is then the pass rule applied to the **pooled** 10,000 replications, for every tested rate of the row, with the limit for the pooled denominator (2.81% at 10,000).
- The first-run rates are reported next to the pooled ones.
- A row that passes its first run is not run again.

**What it does and does not allow.** A true rate of 2.85% would fail the pooled test more often than it passes. So this stage does not let a real excess through, and it removes most chance failures of rates at or below 2.5%. It was added after the author saw development results, and is disclosed as such.

## Seed and size

- Lock seed: **20261222**. Row i (counted from 0, in the order below) uses seed + i.
- Confirmation seed: **20271222**. Row i uses seed + i.
- The v0.5 lock seed (20261221) is not reused. The development seed is 20261220 (with fixed offsets in `dev/`).
- **5,000 replications per row.**

## Error definitions

**H1** (unchanged from v0.5). Outcomes: supported, inconclusive, not identifiable.
- In rows where the true β is 0.5, "supported" is a false result.
- In row H1-12, where the true β is about 0, "supported" is also a false result.
- The true β is defined on the population.

**Q1** (estimand changed in v0.6; chosen by the observer between three options). g is the yearly rate at which the growth rate of ln C itself grows. The smallest effect of interest is unchanged, 0.105 = ln(1/0.9): doubling intervals 10% shorter each year.
- Q1's estimand is the **realised within-version g** of the developers studied: the mean, over the developers that pass the gate in a replication, of g_d.
- g_d is the registered Q1 fit applied to the developer's **whole true path** over the study period, on a four-weekly grid, without measurement error:
  - ln C = a_v + s_v·(e^{gτ} − 1)/g, with an intercept a_v and a scale s_v for each suite version v and one g (τ = t − 2.5);
  - each grid point is assigned to the suite version current at that time.
- Without suite changes, g_d is the whole-period g of the developer's path.
- With suite changes, it uses curvature within versions only, so it is not the whole-period g. In development runs the two differed by −0.003 to −0.019 on average, and by up to about ±0.15 in single runs with frequent changes. The misses of the whole-period g are reported for every Q1 row, not tested.
- The target does not depend on which models were released or selected, or on measurement error. It depends only on the true path and the break times between versions.
- "Supported" is false if the realised g < 0.105.
- "Contradicted" is false if the realised g ≥ 0.105.

## Pass rule

For each tested rate p̂, with denominator n:

```
p̂ ≤ 0.025 + 2 · sqrt(0.025 · 0.975 / n)
```

With n = 5,000 the limit is 2.94%. A rate with a denominator below 200 is reported but not tested.

**Tested rates.**
- **H1** (unchanged): false "supported" over all replications, and over identifiable replications.
- **Q1:**
  1. False "supported" and false "contradicted" over all replications (unchanged).
  2. **One-sided misses over replications that pass the gate**: the share with lower bound > realised g, and the share with upper bound < realised g. This **replaces** v0.5's test over decided replications.
- **Reported, not tested** (Q1): the v0.5 decided-run rates with the verdict the v0.5 rule would give, and the one-sided misses of the whole-period g.

**Why the Q1 conditional test changed.** The v0.5 grid also tested Q1's false-result rates over replications that ended "supported" or "contradicted". Those replications are selected on the outcome. In these rows, the realised g lies near the threshold by construction. Take a valid interval with low power: almost every decision it makes is driven by noise, and about half of those are on the wrong side. Its error rate among decided runs can then approach 50% while it misses the truth no more often than nominal. At the limit, with the realised value exactly at the threshold, every decision is wrong.

The development logs show this:
- The v0.5 fit under offset-only turnover covered the realised value in 98% of runs.
- With no measurement noise, its error rate was zero.
- It still failed the decided-run test in v0.5 row Q1-9.

The replacement tests what a 95% interval promises, each side separately, over every run that produced an interval.

- **Disclosure.** This change was made after the v0.5 rule failed, and informed by that failure. The decided-run rates are still **computed and reported** for every Q1 row, with the v0.5 limit and the verdict the v0.5 rule would give, marked "not tested in v0.6". So a reader, or the observer, can apply the old rule without rerunning anything. The observer may reverse the change.

## Scenario definitions

All rows use the simulation's main data-generating process unless the row says otherwise. Definitions as in the v0.5 grid, plus:

- **suite turnover (offset):** a new version every 1–2 years (uniform gaps), shared by all developers in a replication. Each version adds its own offset to measured ln C (normal, sd 0.5). The frontier rule restarts in each version.
- **suite turnover, scale a–b:** as above, and each version also multiplies measured ln C by a factor drawn uniformly from a–b.
- **every x–y years:** the gaps between versions are uniform on x–y years instead of 1–2.
- **industry shocks + developer shocks:** both v0.5 scenarios at once.

λ for each row:
- **H1 rows:** solved so that the true β = 0.5 under that row's data-generating process. Row H1-12 uses λ = 0.
- **Q1 rows:** solved so that the population g = 0.105 under that row's data-generating process.
- Measurement-only scenarios (noise, S error, compute error, suite turnover) share the main λ.

## Rows

"Seen" says whether the scenario (same noise and number of developers, any λ) was run in development before this file was committed.

| Row | Test | Scenario | Noise | Developers | Seen |
|---|---|---|---|---|---|
| H1-1 | H1 | main | precise | 3 | v0.5 lock run |
| H1-2 | H1 | main | precise | 10 | v0.5 lock run |
| H1-3 | H1 | main | very precise | 20 | v0.5 lock run; dev (H1 interval) |
| H1-4 | H1 | industry shocks | precise | 10 | v0.5 lock run; dev (H1 interval) |
| H1-5 | H1 | industry shocks | very precise | 20 | v0.5 lock run; dev (H1 interval) |
| H1-6 | H1 | developer shocks | very precise | 20 | v0.5 lock run |
| H1-7 | H1 | S error 2× | very precise | 20 | v0.5 lock run |
| H1-8 | H1 | S error 3× | very precise | 20 | v0.5 lock run |
| H1-9 | H1 | compute error 2× | very precise | 20 | v0.5 lock run; dev (H1 interval) |
| H1-10 | H1 | suite turnover | precise | 10 | v0.5 lock run |
| H1-11 | H1 | suite turnover, scale 0.85–1.15 | very precise | 20 | v0.5 lock run |
| H1-12 | H1 | selective attribution + developer shocks, λ = 0 | very precise | 20 | v0.5 lock run |
| H1-13 | H1 | industry shocks + developer shocks | very precise | 20 | **held out** |
| H1-14 | H1 | industry shocks | very precise | 6 | **held out** |
| H1-15 | H1 | S error 2× + industry shocks | very precise | 20 | **held out** |
| H1-16 | H1 | suite turnover, scale 0.7–1.3 | very precise | 20 | **held out** |
| Q1-1 | Q1 | main | today | 3 | v0.5 lock run; dev |
| Q1-2 | Q1 | main | today | 10 | v0.5 lock run; dev |
| Q1-3 | Q1 | main | today | 20 | v0.5 lock run; dev |
| Q1-4 | Q1 | main | precise | 20 | v0.5 lock run |
| Q1-5 | Q1 | industry shocks | today | 3 | v0.5 lock run |
| Q1-6 | Q1 | industry shocks | today | 10 | v0.5 lock run; dev |
| Q1-7 | Q1 | industry shocks | today | 20 | v0.5 lock run; dev |
| Q1-8 | Q1 | developer shocks | today | 10 | v0.5 lock run; dev |
| Q1-9 | Q1 | suite turnover | today | 10 | v0.5 lock run; dev |
| Q1-10 | Q1 | suite turnover, scale 0.85–1.15 | today | 10 | v0.5 lock run; dev |
| Q1-11 | Q1 | suite turnover | today | 20 | **held out** |
| Q1-12 | Q1 | suite turnover, scale 0.85–1.15 | today | 20 | dev |
| Q1-13 | Q1 | suite turnover, scale 0.85–1.15 | precise | 20 | dev |
| Q1-14 | Q1 | suite turnover, scale 0.7–1.3 | today | 10 | dev |
| Q1-15 | Q1 | suite turnover, scale 0.85–1.15, every 0.5–1 years | today | 10 | dev |
| Q1-16 | Q1 | suite turnover, scale 0.85–1.15, every 2–3 years | today | 10 | dev |
| Q1-17 | Q1 | industry shocks + suite turnover, scale 0.85–1.15 | today | 10 | **held out** |
| Q1-18 | Q1 | industry shocks + suite turnover, scale 0.85–1.15 | today | 20 | **held out** |
| Q1-19 | Q1 | suite turnover, scale 0.85–1.15 | today | 3 | **held out** |
| Q1-20 | Q1 | developer shocks + suite turnover, scale 0.7–1.3, every 0.75–1.5 years | precise | 20 | **held out** |
| Q1-21 | Q1 | suite turnover, scale 0.5–1.5 | precise | 10 | **held out** |

## What the grid does not cover

As in v0.5:
- quarter averages instead of point values at boundaries;
- missing reporting periods;
- source selection;
- persistent (autocorrelated) reporting error in S;
- selection of developers that enter after L.

New in v0.6:
- **Suite scale that changes within a version.** Scale is constant within each version in the simulation.
- **Power.** The grid tests error rates, not power. The v0.6 Q1 fit gives up most of Q1's power whenever the suite changes (pre-registration §6.6).

## Erratum (added after commit d161411, before the run's results were read)

The estimand section above says the within-version and whole-period g "differed by −0.003 to −0.019 on average, and by up to about ±0.15 in single runs with frequent changes". Those figures came from the rejected "noise-free target" diagnostic (`dev/diag_q1_target.log`), not from the within-version target this grid uses.

The within-version figures ([`dev/diag_q1_withinversion.log`](dev/diag_q1_withinversion.log)) are:
- −0.003 to −0.017 on average;
- in 90% of runs between about −0.06 and +0.04;
- between −0.09 and +0.05 when versions changed every 6–12 months.

This sentence is descriptive. No row, seed, error definition or pass rule changes.


## Erratum 2 (added after the run, in response to the GPT-6.2 re-review of v0.6, finding 2)

The confirmation-stage section above says: "A true rate of 2.85% would fail the pooled test more often than it passes. So this stage does not let a real excess through". The first sentence is true only **for a row that has already failed its first run**. The conclusion does not follow: the confirmation stage can only add passes, so for the whole procedure it raises the chance that a row passes at every true rate.

Exact binomial figures for one tested rate, 5,000 runs per stage (first run passes at ≤ 147 misses, pooled at ≤ 281):

| True rate | Single-run rule passes | With confirmation passes | Passes on confirmation, if it failed first |
|---|---|---|---|
| 2.50% | 97.7% | 99.2% | 65.9% |
| 2.75% | 80.7% | 84.9% | 21.7% |
| 2.85% | 66.9% | 70.4% | 10.6% |
| 3.00% | 42.3% | 43.8% | 2.6% |
| 3.25% | 11.5% | 11.5% | 0.1% |

The stage adds at most about four percentage points, near 2.75%. The larger weakness is the base rule itself, which passes a true rate of 2.85% two times in three (GPT finding 6).

In the v0.6 run the confirmation stage changed no verdict. Only Q1-18 was confirmed, and it failed both the first run and the pooled test.

No row, seed, error definition or pass rule of this grid changes.

**Correction to Erratum 2.** Erratum 2 says the grid's first sentence is true "only for a row that has already failed its first run". That word is wrong. Over all rows, not only failed ones, a true rate of 2.85% also fails the pooled test more often than it passes: it passes 10,000 pooled runs with probability 42.0%. The sentence is true either way; only the conclusion drawn from it ("does not let a real excess through") is wrong.
