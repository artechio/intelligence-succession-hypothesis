# Can models scored on two benchmark versions help Q1? Plan, 2026-12-27

**Status:** written before any result of this test. The observer: "Do both" (draft the descriptive report, and test this idea). Program: [`dev_q1_link.py`](dev_q1_link.py).

**This is a development test.** It changes nothing in Q1. If the idea passes, a redesign of Q1 needs the observer's decision, a review, held-out scenarios and a new lock grid with new seeds.

## The idea

Q1 gives every benchmark version its own level and its own scale, because a new version may stretch or shrink the figures. That is why it can rarely decide when versions change ([feasibility](FEASIBILITY_RESULTS.md)). But when a new version appears, some older models are scored on it too. METR scored 14 older models again when it introduced Time Horizon 1.1 ([METR, January 2026](https://metr.org/blog/2026-01-29-time-horizon-1-1/)). Those models show how the two versions compare.

**This was given up once before.** Linking by scale was dropped from the design after the Fable 5.2 review (finding 7: with noise in both versions the fitted slope is too small), and on 2026-12-20 the observer chose to measure acceleration within versions only. Two things are different now: the fit below allows for error on both sides, and METR did score older models again. Variant L1 would go back to measuring acceleration over the whole period, so **it would change what Q1 measures.**

## The method tested

1. **Link.** For each change of version, a straight line is fitted to the figures of the models scored on both: new = a + b·old. The fit allows for error on both sides (orthogonal regression). Ordinary least squares would pull b towards zero.
2. **Convert** all figures to the newest version, and drop no version.
3. **Fit** g for each developer, in two variants:
   - **L1:** one level and one scale for the whole period;
   - **L2:** one scale, but a separate level on each version. It uses less of the link, so it loses some power.
4. **Interval.** The spread across developers cannot show an error in the link, because all developers share it. So the link's uncertainty is added: the covariance of (a, b), by leaving out one shared model at a time, times the effect of a and b on the estimate. Total standard error: the root of the sum of squares; t with D − 1 degrees of freedom.

The target is the same fit on the true ln C (without a link). For L1 this is acceleration over the whole period, which is closer to the hypothesis than the present target.

## Scenarios

- **Shared models at each change:** 8, 14 or 30. Their true ln C lies evenly between the industry's average at the change and 1.5 below it ("recent", about a year of progress) or 5 below it ("wide", about three years). Fresh, independent errors on both versions, as large as those of the other figures. *14 and "wide" is closest to what METR did (14 of 33 models). That is the author's judgement: METR's page gives both figures for only seven of them, from GPT-4 (5.4 minutes) to Claude Opus 4.5 (289), a range of 4.0 in ln C.*
- **Versions** every 2–3, 1–2 and 0.5–1 years, scale 0.7–1.3. **Developers:** 10; 20 in part of the rows. **Data:** "today" and "precise".
- **Feedback λ:** 0, 0.3, 0.9, 1.2 (500 runs each), and the threshold, 0.6701 (2,000 runs), where every decision about a population at the threshold is hard and errors show best.
- **Industry shocks** at the threshold (λ = 0.7044; 2,000 runs), with 10 and 20 developers.
- **Broken link:** the scale seen by the shared models differs from the one that applies to the new models, by a random 10% or 20% (standard deviation) at each change. The method cannot notice this. 20% is the size of a real change: METR reports that progress since 2023 is "20% more rapid" on Time Horizon 1.1. *(Corrected before the run: a clause here said that the two versions agree over the whole history. METR's overall trend uses the old figures for models before 2023, so it does not show that.)* On the seven models with both figures, the fit below gives b = 1.27; on the five newest of them 1.06. So the link depends on which models are scored again.
  *Note added after the run (2026-12-27):* the reason given here for 20% is wrong. A version on which progress looks 20% faster has another scale, and the link corrects for that. It is not an error of the link. Only the difference between 1.27 and 1.06 hints at one, and it may be chance. Read the 20% rows as a stress case. Neither rule uses them.
- The registered Q1 is run on the same data for comparison.

## What counts as "helps enough" (fixed now; the author's rule)

A variant is worth proposing as a redesign only if both hold:

1. **More answers.** In the case closest to today (10 developers, "today" data, a new version every 1–2 years, 14 shared models, "wide"), it decides **correctly** (on the right side of its own realised target) in at least 25% of runs on average over λ = 0, 0.3, 0.9 and 1.2. The registered Q1 decides there in about 6%, right or wrong.
2. **Not more errors.** In every row at the threshold with 14 or 30 shared models, "wide" and an unbroken link (both levels of data, all three frequencies of change, 10 and 20 developers, with and without industry shocks): false "supported", false "contradicted", and each one-sided miss of the target at most 3.5% of runs. (Aim 2.5%; 3.5% leaves room for 2,000 runs and for tuning. A lock grid would be stricter.)

The broken link is reported next to this and does not decide, because its real size is unknown. If it causes many false answers, the proposal must say so first.

## What the test leaves out

The errors on the two versions are equally large, which is what the fit assumes. The shared models are drawn separately from the study's models, though in reality some are the same. Shared benchmark drift (limit 14) is not included, and linking does not remove it. Whether METR will score older models again at the next change is not known; its page does not say.
