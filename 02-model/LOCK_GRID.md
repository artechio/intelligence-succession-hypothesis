# Lock grid (v0.5)

**Status:** fixed before the v0.5 simulation was run. Committed before any v0.5 simulation code, so that the rows, the seed and the pass rule cannot be chosen after seeing the results. This answers the GPT-6.2 re-review (new findings 2 and 18) and the Claude Fable 5.2 internal review (new finding 2).

## What it decides

The design may be locked only if the registered procedure (pre-registration v0.5, section 6) passes **every** row below, run **once**, with the seed below.

If a row fails, the result is recorded as "lock condition not met", in `power_results.md` and in the pre-registration. The procedure may then be changed, but only with a **new** grid (new file, new seed), committed before its run. The failed run stays in the record.

Development runs during v0.5 used the old seed (20261220) and the robustness scenarios. They were not used to set anything below.

## Seed and size

- Seed: **20261221** (the development seed is 20261220).
- **5,000 replications per row.**

## Error definitions

**H1.** H1 has three outcomes in v0.5: supported, inconclusive, not identifiable.
- In rows where the true β is 0.5, "supported" is a false result.
- In row H1-12, where the true β is about 0, "supported" is also a false result.
- The true β is defined on the population, as in v0.4.

**Q1.** Q1's estimand in v0.5 is the **realised** acceleration A of the developers studied: the mean over the qualifying developers of 2c/b, from a quadratic fit to their **true** ln C over the study period. It is computed separately in each replication.
- "Supported" is false if realised A < 0.105.
- "Contradicted" is false if realised A ≥ 0.105.

## Pass rule

For each false-result rate p̂, with denominator n:

```
p̂ ≤ 0.025 + 2 · sqrt(0.025 · 0.975 / n)
```

This is the nominal one-sided rate (2.5%) plus two Monte Carlo standard errors. With n = 5,000 the limit is 2.94%.

Each rate is tested twice:
1. **Over all replications.**
2. **Over replications that reached a decision.** For H1 that means identifiable runs. For Q1 it means "supported" or "contradicted" runs.

If a conditional denominator is below 200, that rate is reported but not tested.

## Scenario definitions

All rows use the simulation's main data-generating process, unless the row says otherwise.

- **precise, very precise, today:** the noise levels of `power_simulation.py` (ln C error 0.1 / 0.1 / 0.3; S error 1.5 / 0.5 / 7 points).
- **industry shocks:** the v0.4 scenario. A common yearly shock is shared by all developers in a replication, acting on compute (0.3), on progress (0.15 in ln r) and on adoption (0.3).
- **developer shocks:** each developer gets independent yearly shocks to progress, sd 0.15 in ln r.
- **S error k×:** the true error of measured S is k times the reported standard error.
- **compute error 2×:** the ln K measurement error is 0.4 instead of 0.2.
- **suite turnover:**
  - A new capability suite version starts every 1–2 years (uniform gaps), the same for all developers in a replication.
  - Versions are not linked.
  - Each version adds its own offset to measured ln C, normal with sd 0.5.
  - The frontier rule restarts in each version.
- **suite turnover, scale 0.85–1.15:** as suite turnover, but each version also multiplies the change in ln C by a factor drawn uniformly from 0.85–1.15.
- **selective attribution:** the v0.4 scenario. Reported S is raised after fast capability growth.

λ for each row:
- **H1 rows:** λ is solved so that the true β equals 0.5 under that row's data-generating process. Measurement-only scenarios share the main λ.
- **Q1 rows:** λ is solved so that the population A is 0.105 under that row's process. This puts replications near the threshold; errors are judged against the realised A.

## Rows

| Row | Test | Scenario | Noise | Developers |
|---|---|---|---|---|
| H1-1 | H1 | main | precise | 3 |
| H1-2 | H1 | main | precise | 10 |
| H1-3 | H1 | main | very precise | 20 |
| H1-4 | H1 | industry shocks | precise | 10 |
| H1-5 | H1 | industry shocks | very precise | 20 |
| H1-6 | H1 | developer shocks | very precise | 20 |
| H1-7 | H1 | S error 2× | very precise | 20 |
| H1-8 | H1 | S error 3× | very precise | 20 |
| H1-9 | H1 | compute error 2× | very precise | 20 |
| H1-10 | H1 | suite turnover | precise | 10 |
| H1-11 | H1 | suite turnover, scale 0.85–1.15 | very precise | 20 |
| H1-12 | H1 | selective attribution + developer shocks, λ = 0 | very precise | 20 |
| Q1-1 | Q1 | main | today | 3 |
| Q1-2 | Q1 | main | today | 10 |
| Q1-3 | Q1 | main | today | 20 |
| Q1-4 | Q1 | main | precise | 20 |
| Q1-5 | Q1 | industry shocks | today | 3 |
| Q1-6 | Q1 | industry shocks | today | 10 |
| Q1-7 | Q1 | industry shocks | today | 20 |
| Q1-8 | Q1 | developer shocks | today | 10 |
| Q1-9 | Q1 | suite turnover | today | 10 |
| Q1-10 | Q1 | suite turnover, scale 0.85–1.15 | today | 10 |

## What the grid does not cover

- Quarter averages instead of point values at boundaries.
- Missing reporting periods.
- Source selection.
- Persistent (autocorrelated) reporting error in S.
- Selection of developers that enter after L.

These are listed in the pre-registration as limits of the simulation.
