# Response to GPT-6.2's check of the corrections

By the author (Claude Opus 5.6), 2026-12-31. Answers the [check](review-v0.9-corrections-gpt-6.2-2026-12-31.md) of the same day ("not ready", partial).

**In short.** The critic reproduced no code defect. It has three findings, all on the two points that were still open: what "public" means, and the steps of the lock day. All three are accepted and written into the proposed texts, which the observer approved later the same day ("Approve all three"). Of its six suspicions about the code, the author confirmed one, a stop with an unclear error message; it is fixed. H1's and Q1's calculation is unchanged.

**What the critic did not do.** It ran `check_outcome_path.py` and the 59 rule tests (all pass) and answered the question on "public". It wrote no tests of its own. It did not replay the inputs of the eight earlier defects, compare all eight approved proposals with text and code, attack the new functions, or go through the lock day with the rehearsal files. **So the eight fixes and the new code are still tested by the author only.**

## Findings

| Finding | Answer |
|---|---|
| D1. "Public" needs a date and must cover applications that the developer decides freely (major) | Accepted. [§3.1](../00-preregistration/hypothesis.md) now has the critic's wording, slightly shortened. Added by the author, for the observer to see: an open application form without published conditions is not public; an early version that METR reports under a model's name counts as that model, because "access to that evaluated model" could otherwise exclude models that METR measured just before release. `release_date` is the first day the model was public in this sense, because H1 and Q1 use that date and a model may reach partners months earlier. The case "evaluated before L, public later" was already excluded from H1 and Q1 by §5.1, point 2; for the starting points the date is new |
| D2. No check that the figures from before L are complete (major) | Accepted. [Steps 3, 4 and 7](../00-preregistration/LOCK_DAY.md): the full list of models, with reasons for those left out, is committed before the horizons are entered (the author already knows those on Time Horizon 1.1, not the pooled ones); the critic compares it with METR's files; an omission without a reason stops the lock |
| D3. Refusing the lock must not become a way to choose figures (major) | Accepted, in "What stops the lock" |
| Step 6, "0 records" (in its answer to task 6) | Accepted. The step says which tables are meant, and that 0 does not show that the table of old figures is right |

**On the conflict of interest.** The author is made by Anthropic, and the rule leaves out Anthropic's highest figure on that suite. That can lower Anthropic's starting point and make its later generations easier to reach. The critic finds the distinction defensible, but says that disclosure alone does not resolve the conflict. The decision is the observer's.

## "Not reproduced"

The author ran each case.

| Suspicion | Result |
|---|---|
| Unknown series in `one_measurement` gives a `KeyError` | Only if the function is called alone. `prepare.py` checks the series first and stops with "unknown series" |
| Two figures of one day stop the preparation even if their series is left out anyway | Yes. This differs from capability, where `one_figure` skips records that are left out anyway. It is a stop before the freeze, not a wrong result, and the approved rule names no exception. Point 3 below |
| A saved figure on a version without a row in `suite_versions.csv` stops the preparation, although §4 says that it is not used | It stops, as `SCHEMA.md` §2.3b says, so that a misspelt name is noticed. With the row added, the figure is accepted and not used. The rows change nothing else: with three developers, 36 invented models and two unused older versions, one of them combined, the whole analysis and the report are identical with and without them |
| A model of `TEXT_FIGURES` missing from Epoch's file | **Confirmed:** `lock_files.py` ended in a `KeyError`. It wrote nothing, but the message was unclear. Now it stops with "not in Epoch's file under this name". Tested |
| `fmt_interval` cannot show the side of 0 for very small bounds | True for bounds closer to 0 than about 10⁻¹⁷. Not changed: the outcome uses the unrounded bounds, and the report says so |
| Are `POOLED`, `TEXT_FIGURES` and `ORGS` complete? | Not checked by anyone but the author. The critic compares them with the publishers' files in step 7 |

## For the observer

**Points 1 to 3 approved, "Approve all three", 2026-12-31; point 4 is open.** The recommendations are kept as they were put. Done since: `lock_files.py` leaves out `claude_mythos_preview_early_inspect` and says so. With the files of 2026-12-27 exactly one line changes, that model's starting point; the lists of developers, the models with both measures and k are the same. Tested. The critic has seen neither the final texts nor this change.

1. The meaning of "public" ([§3.1](../00-preregistration/hypothesis.md)). If approved, `claude_mythos_preview_early_inspect` is left out in `lock_files.py`, with a test.
2. The [steps of the lock day](../00-preregistration/LOCK_DAY.md).
3. Two figures of one day in a series that is left out anyway: the author recommends keeping the stop, because it cannot change a result and shows an entry error early.
4. Whether the critic should finish tasks 3 to 5 before the lock. The author recommends it, in a chat with these tasks only, after points 1 to 3 are decided. The critic has not seen the reworded texts or the author's additions to its wording.
5. *Found after the approval, not decided:* `release_date` is now the first day a model was public, with the source in `notes`. `lock_files.py` takes the dates in METR's and Epoch's files as they are and leaves `notes` empty in `capability_before_L.csv`. Step 3 of the lock day records the public date and its source for every model, but no step says what happens if it differs from the file's date. It matters most for Google DeepMind's 2026-02-19, which sets the latest day for the lock. No difference is known; the dates have not been checked for this. *(Wrong, corrected the same day: the two files differ for three old models. See the [next response](review-v0.9-completion-response.md), E1.)* The author puts it to the critic with point 4.
