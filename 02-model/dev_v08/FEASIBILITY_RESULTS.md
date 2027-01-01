# How often would the study give an answer? Results, 2026-12-27

Plan, committed before the run (`cdfff8d`): [`FEASIBILITY_PLAN.md`](FEASIBILITY_PLAN.md). All 176 rows: [`dev_feasibility_table.md`](dev_feasibility_table.md). Counts: `dev_feasibility.json`. 1,000 runs per row, so a share is uncertain by up to about 3 points (95%).

**In short: in the case named in advance as closest to today, neither question gets an answer in 93–95% of runs, whatever the true effect.**

## The case closest to today

No usable S data, today's precision, a new benchmark version every 1–2 years. H1 is "not identifiable" by rule. Each cell gives the range over the four values of λ.

| Developers | Figures published for | Neither question decides |
|---|---|---|
| **10 (named in advance)** | **every frontier model** | **92.9–95.2%** |
| 10 | half of them | 98.8–99.7% |
| 5 | every frontier model | 94.3–95.6% |
| 5 | half of them | 99.8–99.9% |

**When Q1 does decide there, it is often wrong.** In the named case:

| λ | Right answer | Q1 decides | of which wrong |
|---|---|---|---|
| 0 | "contradicted" | 7.1% | 0.7 points |
| 0.3 | "contradicted" | 4.8% | 1.7 points |
| 0.9 | "supported" | 5.1% | 1.9 points |
| 1.2 | "supported" | 6.2% | 0.5 points |

The right answer is given for the population's mean g with one version; "wrong" is counted against the realised g of each run. Each wrong share is below the 2.5% that the design allows. But because decisions are rare, about a tenth to more than a third of them are wrong.

## What makes an answer likely

**A benchmark that does not change.** Neither question decides, with 10 developers, today's precision and no S data:

| Benchmark | λ = 0 | λ = 0.3 | λ = 0.9 | λ = 1.2 |
|---|---|---|---|---|
| One version for five years | 0.6% | 38.4% | 87.0% | 64.6% |
| New version every 2–3 years | 78.4% | 89.1% | 90.6% | 85.0% |
| New version every 1–2 years | 92.9% | 95.2% | 94.9% | 93.8% |
| New version every 0.5–1 year | 100% | 100% | 100% | 100% |

- **More developers and more precise figures help too, but less.** With versions of 1–2 years, 20 developers and precise figures, 51–89% of runs still give no answer.
- **Even with one version, a real speed-up is hard to confirm:** at λ = 0.9 Q1 says "supported" in 12.7% of runs with 10 developers. A clear absence of speed-up is easy to show (99.4%).

## H1

- **The best case named in advance** (very precise data, 20 developers, one version, λ = 0.9, true β = 0.72): "supported" in 3.8% of runs. It confirms the 4.2% of the v0.7 simulations for the final design.
- With a much stronger effect (λ = 1.2, true β = 1.12) it is 16.6%. That is the highest of all rows.
- With today's precision it is at most 0.7%, whatever the effect.

## What this does not show

See the plan: no scenario has a known probability, so there is no single chance of an answer. The figures are probably optimistic. They say how often the formal test decides, not whether five years of data are worth collecting.

## Checks

- The program agrees with the full `confirmatory.analyse` in 528 runs (3 in each row).
- Where they overlap, the results agree with the earlier simulations (pre-registration §6.6): Q1 "contradicted" at λ = 0.3 with one version 61.6% and 92.4% (earlier 59% and 92%).
