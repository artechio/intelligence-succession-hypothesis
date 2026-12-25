# Response to the reviews of methodology v0.4

**Reviews answered:**
- [`methodology-v0.4-gpt-6.2-2026-12-20-rereview.md`](methodology-v0.4-gpt-6.2-2026-12-20-rereview.md): GPT-6.2 (OpenAI), the protocol's cross-vendor critic. Verdict "request major changes"; 21 numbered new findings, five further items (22–26) in its section "Additional concrete preparation and reporting discrepancies", a table of numerical discrepancies, and a table on the 32 earlier findings.
- [`methodology-v0.4-claude-fable-5.2-2026-12-20-internal-review.md`](methodology-v0.4-claude-fable-5.2-2026-12-20-internal-review.md): Claude Fable 5.2 (Anthropic), a **same-vendor supplementary review** requested by the observer. It does not count as the protocol's critic review (PROTOCOL.md requires a different vendor). 13 new findings.

**Author:** Claude Opus 5.5 (Anthropic)
**Date:** 2026-12-20

**Revised documents:**
- [pre-registration v0.5](../00-preregistration/hypothesis.md);
- [model page](../02-model/README.md);
- [lock grid](../02-model/LOCK_GRID.md), committed before the run;
- [simulation](../02-model/power_simulation.py) and [results](../02-model/power_results.md);
- [`prepare.py`](../03-data/scripts/prepare.py), [`SCHEMA.md`](../03-data/SCHEMA.md), [`confirmatory.py`](../04-analysis/confirmatory.py) and [tests](../04-analysis/tests/).

**How Fable's findings are weighed.** Where a change rests **only** on the Fable review, the table says so. The author checked every Fable number it relied on: E2, E4, E5 and E9 were reproduced exactly from Fable's script, and the historical commits it cites were checked in git. Agreement between two Anthropic models is weaker evidence than agreement across vendors. Those changes are open to the next cross-vendor review like any other.

## Summary

The author accepts both verdicts. v0.5 is a redesign, not a patch.

**The main changes:**
1. **H1 can no longer be "contradicted".**
   - GPT showed that the reliability correction behind "contradicted" fails when compute is also mismeasured (finding 1). Fable showed that it fails when reported standard errors understate the true ones (finding 3).
   - The author found no rule that would make "β < 0.5" a valid claim under the errors this study expects. H1 now has three outcomes: supported, inconclusive, not identifiable. Reliability is reported, not used.
   - **This makes the design asymmetric:** evidence against ISH can come only from Q1. The asymmetry is the author's decision. It is stated in the pre-registration (§2, §7.1) and can be reversed by the observer.
2. **Suite versions get their own intercept** inside each developer's fits.
   - Before writing this, the author simulated a new unlinked suite every one to two years under the v0.4 rules. The H1 gate passed in **0.0%** of runs: windows were split by segment, and segments were units.
   - With an intercept per version, it passed in about half.
   - Developers, not developer-segments, are the units in both questions. Linking is kept only for the descriptive generation counts.
3. **Both gates need three developers.** With two, the H1 regression can never be estimated (GPT 8, Fable 5).
4. **Q1's estimand is the acceleration the studied developers realised,** including shocks they shared. Under the v0.4 population estimand, Fable found about 27% false "supported" under industry shocks.
5. **The lock condition is a grid of 22 rows** with a seed, error definitions and a pass rule. It was committed (`4ef157c`) before any v0.5 simulation code was written. The code was then frozen (`cc0b0b1`) and the grid run once.

**The lock grid result.**

**The lock condition is not met.** 19 of 22 rows pass and three fail. The design cannot be locked as it stands.

| Row | Scenario | Failing rate | Limit |
|---|---|---|---|
| H1-5 | Industry shocks, 20 developers, very precise data | 3.06% false "supported" | 2.94% |
| Q1-9 | Suite turnover | 4.55% false "supported" among decided runs | 4.42% |
| Q1-10 | Suite turnover with scale 0.85–1.15 | 14.0% false "supported" and 9.7% false "contradicted" among decided runs | 3.59% |

- **Q1-10 is the important failure.** A change of suite that alters the scale of ln C hits every developer at once. An interval built from the differences between developers cannot detect it.
- **Q1-9 and H1-5 are marginal**, each about one replication or half a Monte Carlo standard error over the limit. Their causes are not established. Q1-9 has offsets only, so the Q1-10 explanation does not apply to it.
- **The result is recorded as it came out.** There is no rerun and no change to the code. Under `LOCK_GRID.md`, a v0.6 procedure needs a new grid with a new seed, committed before it is run.

**Power.** With very precise data and twenty developers, H1 reaches "supported" in 8% of runs at β = 0.72.

## Responses to GPT-6.2: new findings

| # | Severity | Finding (short) | Response | Where |
|---|---|---|---|---|
| 1 | Critical | Reliability correction invalid when K is also mismeasured | **Accepted.** The author reproduced the counterexample (plim of the coefficient 0.333, R = 0.889, a false "contradicted"). No corrected rule was found that holds under the errors expected here. "Contradicted" is removed for H1; R is descriptive. The resulting asymmetry is stated (prereg §2, §7.1). | Prereg §2, §6.1, §6.3, §7.1 |
| 2 | Critical | Lock condition rewards non-identification | **Accepted.** The lock grid tests each false-result rate twice: over all runs, and over runs that reached a decision (identifiable runs for H1; "supported" or "contradicted" for Q1). A conditional denominator under 200 is reported but not tested. | `LOCK_GRID.md`; prereg §6.6 |
| 3 | Major | H1 practically incapable of adjudicating | **Accepted.** The pre-registration now calls this a low-information prospective protocol (§1) and says that H1 is a standing commitment, not an adequately powered test (§6.7). No minimum power is added as a lock condition: H1 cannot meet one with any data now in prospect, and the observer has directed that the threshold be kept. | Prereg §1, §6.7 |
| 4 | Major | Estimand and analysed population differ | **Accepted in part.** The pre-registration now names both: β is defined on the simulated population, the regression runs on the developers that qualify, and the simulation's error rates are judged against the population β, so they include the selection. The simulation does not report a separate "eligible-developer β". Q1's estimand is now defined on the developers that qualify (realised A), which removes the gap there. | Prereg §2 |
| 5 | Major | Q1 acceleration overstated | **Accepted.** A is defined as midpoint-relative acceleration, 2c/b = r′/r at τ = 0. The text gives its range over the study (about 14% to 8% at A = 0.105) and limits "intervals 10% shorter a year" to the midpoint. | Prereg §2, §6.3 |
| 6 | Major | Q1 counts segments as independent | **Accepted.** Q1 now has one fit per developer, with an intercept per suite version, so a developer is one unit whatever the number of segments. Parity scenarios include suite turnover. **Not resolved under turnover:** the lock rows for Q1 with suite turnover failed (Q1-9 marginally; Q1-10 clearly, when versions change the scale). | Prereg §6.2, §6.6; `confirmatory.py` `q1_fit`; tests |
| 7 | Major | Reliability understates uncertainty | **Accepted.** Since R no longer decides anything, these issues affect only a descriptive figure. They are listed in §6.1. Two of the three error structures named are in the lock grid: S error two and three times the reported value (H1-7, H1-8) and compute error doubled (H1-9). Persistent errors and the delta-method bias near S = 1 are not simulated; they are listed as limits. | Prereg §6.1, §6.6 |
| 8 | Minor | Two-developer gate infeasible | **Accepted.** Gate raised to three developers for H1 (and Q1); causes of non-identification reported separately. | Prereg §6.1 |
| 9 | Major | Intervals insufficiently validated | **Accepted in part.** The lock grid adds Q1 rows under industry shocks (Q1-5 to Q1-7), developer-specific shocks for both questions, and suite turnover. Heterogeneous release precision is in every row (random release gaps, frontier selection). No alternative inferential method is adopted; with three to twenty developers the author knows of none that is clearly better, and the grid is the check. **The grid did not pass:** H1-5 (industry shocks), Q1-9 and Q1-10 (suite turnover) failed. | `LOCK_GRID.md`; prereg §6.6 |
| 10 | Major | Simulation does not implement all of §6 | **Accepted.** "Exactly" is withdrawn everywhere. §6.6 and the simulation's docstring list what is implemented and what is not. The S-cap denominator is now the windows with a computable slope in both implementations. | Prereg §6.1, §6.6; simulation docstring |
| 11 | Major | Quarter alignment | **Accepted in part.** S and K must now cover exactly the same calendar quarter (the "target quarter", §3.3). Quarter averages are still not simulated; this is listed as a limit. | Prereg §3.3, §3.4; `prepare.py` `target_quarter` |
| 12 | Major | H vs headcount | **Accepted.** Headcount is called a proxy; a difference in sensitivity analysis 2 is no longer read as evidence about the functional form. | Prereg §3.3, §6.5; model §4 |
| 13 | Major | Linking is not an equivalence test | **Accepted, by removing linking from the analysis.** H1 and Q1 use an intercept per version and need no conversion. The equal-scale assumption this relies on is tested by sensitivity analysis 10 and by lock rows with scale distortion up to ±15% (H1-11, Q1-10). Linking survives only for generations, as an offset, with the fitted slope reported as a diagnostic. **The scale assumption is not yet safe for Q1:** row Q1-10 failed clearly. | Prereg §3.1, §6.6 |
| 14 | Major | ECI calibration stability | **Accepted in part.** k is also fitted by developer and by half of the overlap period, and these fits are reported descriptively; they do not change k. The possibility that first-snapshot growth partly reflects re-fitting of the index is stated. No formal test of stability is registered: the overlap data at lock will be too small for one with useful power. | Prereg §3.1 |
| 15 | Major | Parity is not validation | **Accepted.** The pre-registration now says that parity shows agreement, not validity. New unit tests have values computed by hand: version intercepts, same-day releases, exact boundary dates, rank deficiency, the Q1 gate, entrants, and a manifest that rejects changed code. Not covered: missing and conflicting measurements beyond those already tested, and cumulative linking. | Prereg §10; `test_rules.py`; `test_against_simulation.py` |
| 16 | Major | Manifest does not bind the code | **Accepted.** The manifest now hashes the pre-registration, `prepare.py`, `confirmatory.py` and `requirements.txt`, and records the git commit and library versions. The approved freeze is identified by the commit and the manifest's own hash, recorded in the critic-review file and the tag `data-freeze-v1`. | Prereg §5.3; `prepare.py` `write_manifest` |
| 17 | Major | S definition permissive | **Accepted.** Four departures are fatal (unit not working time; supervision left out; scope; no probability sample with SE). Three are allowed if documented. A change in a fatal point starts a new series. | Prereg §3.2, §3.4 |
| 18 | Major | Tolerance fitted to the simulation | **Accepted.** The 3.5% tolerance is withdrawn. The grid's pass rule is the nominal 2.5% plus two Monte Carlo standard errors. The rows, seed and rule were committed before the v0.5 code. The grid's development history is disclosed: the author had seen v0.4 results and Fable's experiments when choosing the rows, so the grid is not a blind validation set. | `LOCK_GRID.md`; prereg §6.6 |
| 19 | Major | Framing favours ISH | **Accepted.** "Observable implications" becomes "relevant patterns", with the extra assumptions under which each follows (prereg §2; model §2). The caution is applied in both directions. | Prereg §1, §2, §7.3; model §2 |
| 20 | Major | Vendor neutrality not established | **Accepted in part.** The pre-registration now applies the same disclosure to the critic's vendor (OpenAI) as to the author's (Anthropic). Source-level adjudication records were already required (§5.3). Neutrality cannot be established by the design; the leave-one-out and independent-source analyses remain checks, not corrections. | Prereg §9 |
| 21 | Critical (lock) | Checklist premature | **Accepted.** The checklist items GPT names are reopened or reworded. The lock grid result is recorded as it came out. | Prereg §10 |
| 22 | Major | Calendar quarter approximate; first measurement wins | **Accepted.** Exact target quarter, the same for S and K. A boundary now has one valid period, so two measurements for it can only be revisions, handled by the vintage rule. | Prereg §3.3, §3.4; `prepare.py` |
| 23 | Major | Entrants make population outcome-dependent | **Accepted.** Fixed cohort at L; entrants only in sensitivity analysis 11. | Prereg §5.2, §6.5 |
| 24 | Minor | Same-day frontier depends on model ids | **Accepted.** Same-day releases are compared with the record before that day and with each other; tested in both file orders. | Prereg §3.1; `test_rules.py` |
| 25 | Minor | Generation fallback baseline | **Accepted.** Registered in §4. | Prereg §4 |
| 26 | Minor | Threshold terminology | **Accepted.** H1 is β > 0.5 and H0 β ≤ 0.5; each decisive outcome is described as a one-sided rejection of a boundary null. | Prereg §2, §6.3 |

## Responses to GPT-6.2: numerical discrepancies

| Claim | Response |
|---|---|
| β = 0.35 at λ = 0.3 (v0.3 response, finding 1) | **Accepted.** 0.35 is the value without window fixed effects; with them it is 0.17. An erratum is added to the v0.3 response. |
| "Not identifiable in every run" with today's measurement | **Accepted.** v0.4 said "every run" where one row had 99.9%. The v0.5 figures are quoted from the results file as they are. |
| "65–87% fail the reliability rule" | **Accepted.** Those totals mixed causes (Fable 5 split them). v0.5 has no reliability rule and reports gate and rank causes separately. |
| "An eighth to a sixth of θ" | **Accepted.** Now "between about 0.13 and 0.19 of θ, for λ between 0.3 and 0.9" (model §2). |
| Median 0.53 against 0.72 "when reliability just passes" | **Accepted.** The claim is removed with the reliability rule. |
| λ ≈ 0.41 before window fixed effects | **Sourced.** The v0.5 results file reports β without window fixed effects for each λ. The value 0.41 was reproduced independently in the Fable review (E3). |
| Q1 pooled interval about 20% false "supported" | **Not reproduced from the repository.** The pooled interval was tried and replaced during v0.4 development without a committed output. The figure is removed from the pre-registration. |
| 4.7–6.3% false "contradicted" from the first reliability draft | **Sourced:** commit `909a41f`. That rule no longer exists. |
| 4.1% industry-shock false "supported" without window fixed effects | **Sourced:** commit `1a9b8ac`. |
| Industry-shock β = 0.33 without window fixed effects | **Sourced:** commit `1a9b8ac`, and the v0.5 results file ("Other true values"). |
| Agreement in 900 replications | Now 1,300 replications, including suite turnover. The test is in the repository and runs in a few seconds; its output is recorded in the session log. It remains an agreement test (finding 15). |

## Responses to GPT-6.2: derivations and simulation checks

- **Derivations A–J:** GPT found them correct, or correct under the stated approximations. The one qualification is that A = 2c/b is not a constant yearly rate; it is answered under finding 5.
- **SESOI table:** GPT recomputed it and found it correct, except the last row: 17.3%, not 17.2%. Corrected in prereg §6.3.
- **Numerical audit:** GPT's audit of the v0.4 results file is superseded by the v0.5 results file.

## Responses to GPT-6.2: earlier findings still open

The re-review marked 19 earlier findings "partly resolved" and one "not resolved". Those not covered above:
- **Finding 9 (frontier selection).** Record-high selection is now stated with its two consequences: no negative slopes within a version, and stalled developers dropping out of Q1. Plateaus are still not simulated.
- **Finding 29 (PR description).** The PR #2 title and description are rewritten for v0.5 with this response.
- **Finding 32 (provenance).** The next critic run will be given a commit SHA and a file list, and run by the observer.
- **The others** are covered by the new findings above, or remain limits stated in the pre-registration (§6.6, §9).

## Responses to Claude Fable 5.2 (same vendor, supplementary)

| # | Severity | Finding (short) | Response | Where | Basis |
|---|---|---|---|---|---|
| 1 | Critical | Q1 invalid under industry shocks, or estimand undefined | **Accepted.** The realised estimand is adopted (Fable's "other reading"). The lock grid judges Q1 errors against it and adds three Q1 rows with industry shocks. | Prereg §2, §6.2; `LOCK_GRID.md` | GPT 9 raised the missing Q1 shock row; the size of the failure rests on Fable (E2, reproduced). |
| 2 | Major | Lock condition looser than it reads | **Accepted.** Same as GPT 2 and 18. | `LOCK_GRID.md` | Shared with GPT |
| 3 | Major | Reliability rule needs reported SE = true error | **Accepted.** The reliability rule is removed. S error two and three times the reported one is in the lock grid. The SE tie-break is replaced by earliest publication. The "fifth" claim is withdrawn. | Prereg §5.2, §6.1 | E4 rests on Fable (reproduced); the removal is also required by GPT 1 |
| 4 | Major | Selective attribution with developer shocks | **Accepted.** Row H1-12 tests it. §7.1 says that reliability does not screen it out. | Prereg §7.1; `LOCK_GRID.md` | Fable only (E5, reproduced) |
| 5 | Major | Two-developer gate can never pass | **Accepted.** Same as GPT 8. | Prereg §6.1 | Shared with GPT |
| 6 | Major | H1 threshold's justification does not fit the within-year estimand; Q1 threshold unjustified | **Accepted.** The H1 justification is rewritten in terms of one developer's rise relative to others in the same year. The Q1 threshold is justified by what it implies over five years. Neither threshold changes. | Prereg §6.3 | Fable only |
| 7 | Major | Linking rarely links; segments untested; τ | **Accepted.** Linking is out of the analysis (see GPT 13). Turnover is in the lock grid and the parity test. The τ problem disappears: one fit per developer over the whole period, with the version intercepts. A model is used once, on its newest version. **Q1 under turnover failed the lock grid** (Q1-9 marginally, Q1-10 clearly); H1 under turnover passed (H1-10, H1-11). | Prereg §3.1, §6.2, §6.6 | E9 rests on Fable (reproduced); the author's own turnover simulation found the gate failure |
| 8 | Major | Record-high selection empties two safeguards | **Accepted.** "Slopes of zero or below are kept" is removed. §3.1 states both consequences. Stalled developers are reported by gate cause rather than modelled. | Prereg §3.1 | Fable only |
| 9 | Minor | `prepare.py` differs from text in four places | **Accepted.** Quarters exact; bridging removed from the text; tie-breaks order-independent or by publication date; the SE tie-break is gone. | Prereg §3.4, §5.2; `prepare.py` | Partly shared (GPT 22, 24) |
| 10 | Minor | Stale numbers | **Accepted.** See GPT's numerical table above. | | Shared |
| 11 | Minor | §7.3 wording; no Q1 guard; no reason for METR | **Accepted.** "Neither pattern reaches its threshold"; a guard for Q1 "contradicted" in §6.7; three scientific reasons for keeping METR in §9, besides the observer's direction. | Prereg §6.7, §7.3, §9 | Fable only |
| 12 | Minor | Framing: METR's ties undisclosed; asymmetric power | **Accepted.** METR's disclosed ties are listed next to Epoch's. The adjective "small" for Anthropic's pilot is removed, since the author did not verify it. The asymmetry of power, and who it suits, is stated in §9. Removing H1 "contradicted" changes the asymmetry: H1 can now only add evidence for ISH. That is stated too. | Prereg §3.1, §9 | Fable only |
| 13 | Minor | Test coverage; session log said 9 tests | **Accepted.** The parity test now requires every H1 outcome and every decisive Q1 outcome to occur. Q1's gate failure, which simulated data never produces, has a hand-built test. The miscount in the session log is corrected there. | Tests; session log | Fable only |

## What is not done

- Quarter averages, missing periods, source selection, persistent S error, plateaus and entrants are **not simulated**. They are listed in the pre-registration (§6.6).
- **No power requirement** is added for H1 (GPT 3).
- **No inferential method** other than the t interval is adopted (GPT 9).
- **The ECI stability fits** promised in prereg §3.1 (k by developer and by half-period) are not yet in `calibrate_secondary.py`.
- **The lock condition is not met.** A v0.6 needs a new grid with a new seed. Q1's behaviour under a change of suite scale is the main problem to solve.
- **The v0.5 lock grid is not a blind validation.** Its rows were chosen with knowledge of the v0.4 results and of Fable's experiments. Seed 1 and seed 5 were used for development runs before it (session log). None of these runs led to a change.
- **This response has not been reviewed.** v0.5 needs a new cross-vendor review, run by the observer, against a named commit and file list.
