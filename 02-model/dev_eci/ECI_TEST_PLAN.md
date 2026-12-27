# Plan: tests of a draft design with Epoch's index as the main measure

**Status:** development, committed before any rate below was computed. Not a lock grid and not a pass towards the lock. The registered design, with METR's time horizon, stays in force. Observer's direction, 2026-12-27: "Draft the redesign". Program: [`dev_eci_q1.py`](dev_eci_q1.py).

**Already seen by the author:** the [check of the index](../../04-analysis/exploratory/ECI_CHECK_RESULTS.md), all earlier simulations, and the program's own checks, which print pass or fail and how many decisions they covered. No trend in the index has been calculated, and none is used here: the simulated speed is the earlier one (a doubling every five months).

## The draft design being tested

- **Capability is the ECI,** all values from one final fit published after the study period. So there is one benchmark version, and Q1's calculation (`run_q1`) needs no change.
- **Two ways to answer Q1:**
  - **Plain:** the registered rule. It speaks about growth *on the ECI's scale*.
  - **Bend-proof:** the same, but "supported" or "contradicted" counts only if it stays the same after the scale is straightened at each end of the measured bend. Otherwise the result is "inconclusive".

## The bend

The scale's slope against true ln C changes by the factor e^{kx}, x being true ln C since the lock. The bend is given as **d, the yearly speed-up that steady growth at the starting speed would falsely show**. The check found 0.09, 95% interval −0.10 to 0.28. The threshold is 0.105. This form can never make the scale fall, unlike the fitted square. Its slope is set to 1 at the lock; in reality the point where k was measured would play that role.

Shifting or stretching the whole scale changes nothing (checked by the program).

## Who publishes how much

| Case | Developers and frontier models a year |
|---|---|
| 4, 6, 10 developers | One every 2–6 months, as in the earlier simulations |
| As counted | 17 developers with the numbers counted in the ECI file for the last 12 months: 9, 6, 6, 6, 5, 5, 5, 4, 4, 3, 2, 2 and five with 1 |
| **Cautious (named in advance as the main case)** | Half of those numbers, and each developer has a 15% chance a year of stopping |

"As counted" uses models that beat all earlier ones of their developer, a stand-in for the developers' own designations. Google is counted with Google DeepMind and the joint Mistral AI/Nvidia model with Mistral AI. Rates and stops do not depend on the simulated figures. The rates of "cautious" are the author's judgement.

**Error of a figure:** 0.20 in ln C, the median from the check.

## Parts

- **A. Does the procedure work on the ECI's own scale?** The mean g on that scale is set to the threshold (new λ for each bend). Bends −0.05, 0, 0.09 and 0.28; five cases; with and without shocks shared by the industry. Also, for the last three cases and bends 0 and 0.09: figures of the newest year twice as noisy; the index ends after four or three years. 20,000 runs a row. *At −0.10 no simulated process reaches the threshold on the ECI's scale, however strong the feedback (found in the calibration), so −0.05 is used; with shared shocks its highest value is 0.094.* Target: Q1's fit to the error-free ECI.
- **S. An error shared by all developers,** drawn once a year with a spread of 0.05, 0.1 or 0.2. Q1's interval cannot see it; how large it is in the ECI is unknown. Reported, no mark.
- **B. What do the answers say about true capability?** True g is 0, 0.05, 0.105, 0.2 or 0.25 on average (0.3 was intended, but the simulator does not reach it); seven bends across the measured interval; plain and bend-proof. 10,000 runs a row. A decision is **wrong** if it is on the other side of 0.105 than the same fit to the developers' true ln C.
- **H1,** converted with a fixed constant: true β = 0.5, 20 developers, very precise S data; the constant right, 7% too low and 7.5% too high; four bends. 10,000 runs. Reported, no mark.

New seeds: `[20881227, row, block]`. Run once.

## Marks and what follows

| | Mark | If missed |
|---|---|---|
| 1 | Part A: all four error rates of the lock grid within its limit for the number of runs | The procedure does not suit the ECI; the draft says so |
| 2 | Part B, plain: wrong "supported" and wrong "contradicted" each within that limit in every row | A plain answer may be called a result only "on the ECI's scale", never about capability itself |
| 3 | Part B, bend-proof: the same | The bend-proof answer is dropped |
| 4 | Main case, straight scale: the bend-proof answer decides rightly in at least 25% of runs, averaged over g = 0, 0.05, 0.2 and 0.25 (the mark used for the [shared-models test](../dev_v08/Q1_LINK_RESULTS.md)) | The draft must say that the redesign rarely gives an answer about capability itself |

The author expects mark 2 to be missed, because a bend near the end of the interval moves g by more than the threshold, and is unsure about mark 4, above all for a real speed-up. No mark adopts the design: that needs the observer, the critic and a new lock grid.

## What this cannot show

- How likely any bend is. The interval comes from 20 models, with horizons up to 16 hours; the study would use the scale beyond that.
- A bend that is not of this form, or that is outside the interval.
- Slow drift shared by all developers: [measured before](../dev_v08/Q1_DRIFT_RESULTS.md) for one version of about five years, where an error that overstates the gain by a tenth and speeds up moves g by +0.03.
- Faster true growth makes a given bend look larger. The bend-proof answer allows for that, the values of d do not.
