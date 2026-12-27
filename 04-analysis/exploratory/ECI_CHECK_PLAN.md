# Could Epoch's index (ECI) replace METR's time horizon? Plan of the check

By the author, 2026-12-27, at the observer's direction ("Download and check"). **Exploratory:** all data are from before the lock. Written before any calculation.

**Seen before writing this:** the first twelve rows of the ECI file (recent top models with their intervals); the first lines and the list of models and release dates of the METR file; Epoch's documentation. So the author already knew that recent 90% intervals are about ±3 to ±5 points, and that Epoch changed its method on 2026-11-04 and 2026-12-21. The author had also read Epoch's published trend slopes for two periods, and the slope changes quoted in the literature review. Before any figure was calculated, the author had told the observer they leaned towards the ECI.

**Files** (downloaded 2026-12-27, not in the repository):

| File | SHA-256 |
|---|---|
| `https://epoch.ai/data/eci_scores.csv` | `5fbe0234de4145074489f2e4823dee65294bf0154bd82efa8d7f4ac5fc9de208` |
| `https://metr.org/assets/benchmark_results_1_1.yaml` | `aae31902b0519a4da73e16643915e5e8aca13cd3315c3aac893ce3d6dfe92ad9` |

## What is not calculated

No trend over time, no growth rate, no acceleration, for any developer or for the industry, and no Q1. Choosing a measure after seeing what it says about the hypothesis would bias the study. The program prints no such figure, and for A only counts, no list of dates with values.

## Questions and pass marks

"Frontier model" here means a model above every earlier model of its organisation on the ECI. That is a **stand-in**: the study uses the developers' own designations, which need every release document.

| | Question | Pass mark | Why this mark |
|---|---|---|---|
| A1 | Organisations with a model released in the 12 months to 2026-12-27 | at least 10 | the number in the feasibility case called closest to today |
| A2 | Organisations with at least 3 frontier models over at least 0.75 years in those 12 months | at least 5 | Q1 needs 3; five leaves room for loss |
| B | Median standard error of the frontier models of those 12 months, as ln C: (interval width / 3.29) · ln 2 / k | at most 0.3 | the "today" noise of the simulations |
| C | Method changes in the 12 months to 2026-12-27, from Epoch's changelog | at most 1 | a version under 0.75 years is dropped from Q1. **Already missed:** there were two, seven weeks apart |
| D1 | ECI against log2 of METR's 50% horizon | at least 10 models and R² at least 0.8 | the registered rule for k |
| D2 | Is that relation straight? Squared term added to D1 | its 95% interval includes 0 | Q1 measures bending; a bent scale would look like a change of speed |

- **No overall verdict.** Each item is reported against its mark. Since C is missed, the ECI cannot simply take METR's place under the present rules; the other items say whether a redesign is worth the work.
- **A2 and B describe one single fit.** Every value in the file comes from the method of 2026-12-21. The registered rule uses first-published values and treats each method change as a new version. So a pass on A2 holds only for a design that uses one final fit for all models.
- k is the slope in D1. B is also given with k = 5, Epoch's own rough figure. If D1 fails, B is judged with k = 5.
- Rows without an interval (the two anchor models) are left out of B and counted. Organisations are used as the file names them, without merging.
- D1 uses models that are the same model in both files, never the nearest variant; matches and unmatched models are listed. The mark is judged on all matches, as the registered rule says. Without models above 16 hours it is only reported, because METR calls those unreliable.
- The same counts (A1, A2) are given for METR's file, for comparison.

## What a pass would not show

- **The ECI is not independent of METR:** time horizons are one of its inputs, so D1 is partly built in.
- B covers only the error Epoch reports. Errors shared by all models, such as benchmarks that wear out, are not in it.
- Epoch reports the gap between two neighbouring models as much more certain than either interval. So B says little about differences between models, whether it is met or not.
- D2 has few models. Passing it does not show that the relation is straight.
- One file cannot show how much earlier values move when Epoch fits again.
- A pass would mean "worth designing", not "adopted". A new main measure needs a changed plan, a critic's review and new test runs.
