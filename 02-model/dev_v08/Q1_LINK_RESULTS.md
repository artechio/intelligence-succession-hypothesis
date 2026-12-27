# Can models scored on two benchmark versions help Q1? Results, 2026-12-27

Plan, committed before the run (`5d5974f`, one clause corrected in `be87806`): [`Q1_LINK_PLAN.md`](Q1_LINK_PLAN.md). All rows: [`dev_q1_link_table.md`](dev_q1_link_table.md). The two rules applied: [`dev_q1_link_verdict.log`](dev_q1_link_verdict.log).

**In short: it helps, but not enough. Rule 1 fails, so by the rule fixed in advance the author does not propose a redesign of Q1.** And if the shared models do not represent the new ones, the method gives false answers without any sign of it.

## Rule 1, more answers: not met

The case closest to today: 10 developers, "today" data, a new version every 1–2 years, 14 shared models over a wide range. Right decisions, mean over λ = 0, 0.3, 0.9 and 1.2:

| | Right decisions | Wrong decisions | Required |
|---|---|---|---|
| Registered Q1 | 5.0% | 0.9% | |
| L1 (one level) | 14.4% | 0.2% | 25% |
| L2 (a level per version) | 18.1% | 0.1% | 25% |

With 30 shared models, about twice as many as METR scored again, L2 reaches 24.9%: at the bar, within the error of the run. Whether 14 or 30 is realistic depends on METR.

**When it would help more.** If the figures were three times as precise (error 0.1 instead of 0.3 in ln C), L2 would decide correctly in 52% of runs, against 16% for the registered Q1. Shared models over a narrow range ("recent") do not help with today's data.

## Rule 2, not more errors: met

At the threshold, with an unbroken link: none of the 156 rates of either variant is above 3.5%; the highest is 2.25%.

## The broken link

If the shared models show a scale that is off for the new models, by a random 10% or 20% at each change (at the threshold, 10 developers):

| Data, new version every | Off by | L1 false "supported" / "contradicted" | L2 false "supported" / "contradicted" |
|---|---|---|---|
| today, 1–2 years | 10% | 1.1% / 0.9% | 1.1% / 1.5% |
| today, 1–2 years | 20% | 4.5% / 2.4% | 5.9% / 4.1% |
| precise, 1–2 years | 10% | 3.2% / 2.5% | 3.8% / 2.6% |
| precise, 1–2 years | 20% | 9.5% / 8.1% | 11.3% / 8.2% |

The interval misses its target far more often than that: in up to 33% of runs on one side (precise, a new version every 0.5–1 year, 20%). **More precise data make this worse, not better,** because the interval gets narrower around a wrong value.

**Whether it happens is unknown; the 20% rows are a stress case.** METR gives old and new figures for seven models (below). The fit gives a scale of 1.27 on all seven, and 1.06 on the five newest. With so few models that difference may be chance, but nobody could tell which value applies to the next models.

| Model | Time Horizon 1, minutes | Time Horizon 1.1, minutes |
|---|---|---|
| GPT-4 0314 | 5.4 | 3.5 |
| GPT-4 1106 | 8.5 | 3.6 |
| Claude Sonnet 3.7 | 56 | 60 |
| Claude Opus 4 | 86 | 101 |
| o3 | 94 | 121 |
| GPT-5 | 138 | 214 |
| Claude Opus 4.5 | 289 | 320 |

*Read from [METR's post](https://metr.org/blog/2026-1-29-time-horizon-1-1/) by an automated fetch on 2026-12-27; not checked against METR's data files. `dev_q1_link_verdict.py` computes the two scales.*

## What follows

- **Q1 stays as it is.** Nothing in H1 or Q1 changed.
- Figures of models on both versions are recorded in any case (pre-registration §3.1). If figures become much more precise, the idea could be used in an exploratory analysis, labelled as such.
- What remains for the case without an answer is the [descriptive report](../../00-preregistration/hypothesis.md) (§4.1).

## Limits of this test

500 runs per row away from the threshold and 2,000 at it, so the shares carry an error of about 2 points (rule 1, mean of four rows) and the error rates about 0.7 points (95%). The rest is in the plan.
