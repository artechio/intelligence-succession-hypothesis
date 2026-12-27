# How often would the study give an answer? Plan, 2026-12-27

**Status:** written before any result of this calculation. Asked for by the observer ("Start calculating") after [GPT-6.3 Astra's advice](../../05-critique/known-limits-gpt-6.3-astra-2026-12-27.md) on the known limits. Program: [`dev_feasibility.py`](dev_feasibility.py).

**Question.** With the final design (H1 as in v0.8.3, Q1 as in v0.9), how often does H1 decide, how often does Q1 decide, and how often does neither?

**This decides nothing by itself.** It is not a lock grid: it has no pass rule, and it changes neither H1 nor Q1. The observer has set no minimum for how often the study must answer.

## What counts as an answer

- **H1:** "supported". It has no other decision.
- **Q1:** "supported" or "contradicted".
- **Neither:** H1 is not "supported", and Q1 is "inconclusive" or "not identifiable".

An answer is not always a right answer. The share of runs with a wrong Q1 decision is given too: on the other side of the threshold than the realised g of that run. Error rates are tested in the lock grids, not here.

## Scenarios

Every combination of:

| What varies | Values |
|---|---|
| Feedback λ (how strongly AI's share speeds up progress) | 0; 0.3; 0.9; 1.2 |
| Benchmark versions | one for five years; a new one every 2–3 years; every 1–2 years; every 0.5–1 year (each with its own scale, 0.7–1.3) |
| Developers with data | 5; 10; 20 |
| Data | "today" (error 0.3 in ln C, 7 points in S); "precise" (0.1; 1.5 points); "very precise" (0.1; 0.5 points) |

That is 144 combinations. Added: 32 with "today" data and 5 or 10 developers in which half of the frontier models have no figure, at random (`designation_miss` 0.5).

**With no usable S data, as today, H1 is "not identifiable" by rule.** Then "neither" is simply the share of runs in which Q1 does not decide. This is computed from the "today" runs.

**The case closest to today,** named now so that it cannot be chosen after the results: no S data, "today" precision, 10 developers (the cohort is the top ten), a new benchmark version every 1–2 years. METR changed its suite within about a year. It assumes that all ten get a figure for every frontier model, which nothing guarantees; the same case with half the figures missing, and with 5 developers, is given next to it.

**The best case for H1,** also named now: "very precise" data, 20 developers, one version, λ = 0.9. It updates the 4.2% of the v0.7 simulations (limit 5).

## Method

- 1,000 runs per combination; the sampling error of a share is at most 1.6 points. Seed 20271227.
- H1 and Q1 are the registered `run_h1` and `run_q1`, applied to the same simulated industry in each run. Data, calendar dates and records come unchanged from the lock-grid programs.
- The true β and mean g for each λ are printed, from the simulator's noise-free population.

## What it cannot show

- **How likely each scenario is.** So there is no single probability that the study will answer.
- **Values near the threshold** (λ about 0.67–0.70) are left out. There the study is built to decide rarely, so these four values of λ are favourable cases.
- **The mean g printed for each λ** is that of a whole population with one benchmark version, not the target of each row.
- **It is probably optimistic:** every developer has S and compute figures in every year and releases a model every 2 to 6 months, and there is no shared benchmark drift.
