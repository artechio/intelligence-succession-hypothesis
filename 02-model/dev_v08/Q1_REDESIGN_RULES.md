# Redesign of Q1: candidates and selection rules

**Status:** development, fixed before any candidate below was compared by this rule. Nothing here is a lock grid or changes the registered analysis. Observer's decision, 2026-12-24: "Redesign Q1", after the held-out grid v0.8.4 failed in row CH-8.

**Already seen by the author:** the diagnosis of CH-8, and candidate B at 95% in nine rows on small samples ([log](diag_v084_q1_weights.log)). Candidate P has not been run.

## What a design must do

1. Multiplying all figures of one benchmark version by a constant, or adding a constant to them, changes nothing.
2. The target is the same calculation on the true ln C at the same release dates.
3. With a single benchmark version it is the registered fit.
4. The version rule, the gate, the threshold of 0.105 and the form of the decision rule stay as registered. The interval's level may change (below); if it does, it is part of the design the observer approves.

## Candidates

All minimise the sum over versions of weight × RSS_v(g), for each developer.

| | Weight of version v | In words |
|---|---|---|
| R | 1 | The registered fit, for comparison. Fails requirement 1 |
| B | S_v / TSS_v, from the developer's own figures (S_v: sum of squared deviations of its release dates; TSS_v: of its figures) | Each developer's figures are divided by their own spread |
| P | 1 / b_v², b_v the average speed on version v over all qualifying developers: sum of S_v × slope, over sum of S_v | Figures on a version are divided by the industry's average speed on it |

P's reason: a version's scale is the same for every developer, so it can be estimated from all of them, and an average slope is not inflated by measurement noise, as TSS_v is. If b_v is not positive the version's weight is undefined and Q1 is "not identifiable".

**Who qualifies.** First, developers are kept by conditions that do not depend on their figures: the version rule, at least six models, at least two residual degrees of freedom, and a version with three release dates. P computes b_v from all of these, once. Then each design's own fit is made, and a developer whose g is at the edge of the search range, or whose fitted scale is not positive, drops out, as registered. At least three developers must remain. b_v is not computed again.

**P's known risk.** Noise in b_v is shared by all developers, and an interval built from the differences between developers cannot see a shared error. That is the kind of failure CH-8 showed. It is largest with few developers, noisy figures and very different scales, so several of the harder rows have those.

Each is tried with the interval at 95% (registered), 96% and 97%.

## Rows

- The 37 Q1 rows of the lock grid and the four held-out Q1 rows. All are known, so they are development rows now.
- Twelve harder rows by the author, which combine what broke CH-8 (shocks shared by developers, very different version scales) with other options, in both noise levels and with 3 to 20 developers. Every λ is one already calibrated for the same process (`lock_q1_v082.py`, `lock_heldout_v084.py`).

| Row | Options | Noise | Developers | λ |
|---|---|---|---|---|
| S1 | industry shocks; versions every 1–2 years, scale 0.4–1.8 | precise | 20 | 0.7044 |
| S2 | as S1 | today | 20 | 0.7044 |
| S3 | as S1 | today | 3 | 0.7044 |
| S4 | industry shocks; every 0.85–1.4 years, scale 0.5–1.6 | today | 5 | 0.7044 |
| S5 | industry shocks; every 1.3–2.2 years, scale 0.6–1.6 | precise | 5 | 0.7044 |
| S6 | industry shocks; every 2–3 years, scale 0.4–1.8 | precise | 10 | 0.7044 |
| S7 | smooth adoption; every 1–2 years, scale 0.4–1.8 | precise | 20 | 0.4417 |
| S8 | heterogeneous, idio 0.25, rho_zk 0.6; every 1–1.6 years, scale 0.4–1.8 | today | 10 | 0.7741 |
| S9 | industry shocks, idio 0.2, rho_zk_year 0.7, release timing 1.5; every 1–2 years, scale 0.4–1.8 | today | 20 | 0.7363 |
| S10 | industry shocks; every 1–1.6 years, scale 0.5–1.7; designations missed 0.15, and 0.4 when low | today | 10 | 0.7044 |
| S11 | every 0.85–1.4 years, scale 0.4–1.8 | today | 4 | 0.6701 |
| S12 | industry shocks; every 1–2 years, offsets only | precise | 20 | 0.7044 |

## Checks of the program, before any rate is read

They print pass or fail only: scaling or shifting one version changes neither g nor who qualifies (B, P); with one version each design equals the registered fit; without measurement noise each design's estimate equals its own target; design R equals the registered `run_q1` and its realised target.

## Selection

1. **Screening:** every row, 6,000 replications (300,000 in the four rows where Q1 rarely passes its gate). The four rates of the lock grid are counted, each design against its own target. Seeds `[20841227, row, block]`.
2. **Confirmation, on new seeds:** 30,000 replications for every row in which any candidate, at any level, had a rate of at least 2.2% in the screening. Every candidate is counted in it, on the same draws. Seeds `[20841228, row, block]`. In the four rare-gate rows: 4,000,000 replications for Q1-15 and 600,000 for Q1-24, HO7-4 and HO7-6, about 5,000 that pass the gate.
3. **A candidate is eligible** if in the confirmation no rate is above 2.65% (the lock grid's limit at 30,000 is 2.78%), except that a conditional rate in a rare-gate row is held to the lock grid's limit for its denominator; and in the screening no rate is above the lock grid's limit for its denominator.
4. **Choice:** the first eligible one in this order: P 95%, B 95%, P 96%, B 96%, P 97%, B 97%. That is the least change to the interval first, and P before B for the reason above.
5. **If none is eligible,** the author says so and brings that to the observer. The rows and rules are not changed to find one.

The share of runs that reach a decision, the interval's width and the distance between the new target and the registered one are reported, and do not decide.

## Notes added on 2026-12-25 (review of v0.9, findings 7 and 13; nothing above has changed)

- **"Any candidate" in step 2 meant B and P.** The program did not count R, the registered fit shown for comparison. With R, seven more rows would have been confirmed: CH-8, S1, S5, S6, S7, S8 and S9. All designs would have been run on them too, so the rule was looser than its wording there; in the screening B and P were below 2.2% in each.
- **The "width" in the program's output is the interval's half-width.**
- **The reported distance between the new and the registered target mixes two things:** the weighting of versions, and which developers qualify under each design. [`Q1_DRIFT_RESULTS.md`](Q1_DRIFT_RESULTS.md) gives it for the same developers.
