# Steps of the lock day

**Status:** author's proposal, 2026-12-30, changed 2026-12-31 after the critic's [review](../05-critique/review-v0.9-final-gpt-6.2-2026-12-30-part-A.md) (A4, A5, A8) and its [check of the corrections](../05-critique/review-v0.9-corrections-gpt-6.2-2026-12-31.md) (D2, D3); **approved by the observer, "Approve all three", 2026-12-31**, as are the rules they carry out ("Approve all eight" and "Approve all three", 2026-12-31). This is not the approval of the lock (step 9). **Target date: 2027-01-05** (confirmed by the observer, 2027-01-01)**.** Nothing here is done before the observer says so. L is the day the tag `prereg-v1` is created. If that is another day, steps 1 to 8 are done again for it, because the lists depend on L.

**Before the day.** The critic's review of the final version is answered and the observer has approved the open proposals (pre-registration §10).

| | When | Who | Step |
|---|---|---|---|
| 1 | the day before | Author | Read METR's [time-horizon page](https://metr.org/time-horizons/), [updates](https://metr.org/blog/), [reports](https://metr.org/risk-assessment/) and [notes](https://metr.org/notes/), and Epoch's [changelog](https://epoch.ai/data/eci-documentation/changelog), for anything new since 2026-12-30. A new horizon or method change is added to `lock_files.py` or the texts, and shown to the observer |
| 2 | the day before | Author | Download the two files below, and the data file with the pooled horizons of METR's [November update](https://metr.org/blog/2026-11-20-q4-2026-capability-update/), after the observer's go-ahead. Record their SHA-256 |
| 3 | the day before | Author | Write `metr_changes.md` and `index_changes.md`, **outside `03-data/raw/`**, which must not exist before step 4: the publishers' present words on tasks or benchmarks, weights and calculation, with links and date. Later changes are compared with these. Also `before_L_expected.md`: **every** model with a figure in the two METR files or in `TEXT_FIGURES` whose developer may be on the list, with the version, the source, the date and source that show it is public (pre-registration §3.1), and whether it counts. A model left out has its reason. The author has seen the horizons on Time Horizon 1.1 in the rehearsals, but not the pooled ones. The list is committed and pushed before step 4, so that its order can be checked. **First public days** (pre-registration §5.2; observer, "Approve both", 2026-12-31): bring [`public_dates.csv`](../03-data/public_dates.csv) up to date with the files of step 2. The critic checks every new or changed line, without figures, and the changes to `lock_files.py` since its last check. (Decided, pre-registration §3.1: no figure of GPT-5.6 Sol or o1 counts; Gemini 3.1 Pro counts, but not for k; GPT-4 is not used for k.) The answer is committed before step 4 |
| 4 | L | Author | `lock_files.py` (below): both lists of developers, the models with both measures, empty raw files. Then copy the three Markdown files of step 3 into `raw/`; the program copies `public_dates.csv`, and the file with the pooled horizons into `raw/metr/`. Enter the pooled horizons in `raw/capability_before_L.csv` by hand: the program has written a line for each, with the date and an empty `horizon_minutes`. A model for which METR gives no pooled horizon loses its line, with the reason in `before_L_expected.md`; a line left empty stops `prepare.py`. Every line of `before_L_expected.md` that counts has a figure, and no other model has one. The program leaves out `claude_mythos_preview_early_inspect`, which is not public (pre-registration §3.1, "What public means"), and prints that it did |
| 5 | L | Author | `calibrate_secondary.py`: k and the bend, or the finding that k cannot be set |
| 6 | L | Author | `prepare.py`, **without** `--freeze`: must report 0 records, which means 0 in `capability.csv` and `measurements.csv`. `capability_before_L.csv` is not empty, and the 0 says nothing about whether it is right or complete. All tests. Commit `raw/`; `processed/` holds empty tables at this point and is deleted, not committed |
| 7 | L | Critic | Checks this commit only: do the lists, the pairs of models, the figures from before L and k follow from the publishers' files in `raw/`? It compares `before_L_expected.md` and `capability_before_L.csv` with all models in METR's files. An omission without a reason stops the lock. A short chat; the answer is committed |
| 8 | L | Author | Show the observer the commit, both lists, the figures from before L, k, the bend and the critic's answer |
| 9 | L | **Observer** | **Approves this commit explicitly,** with the points below |
| 10 | L | Author | Change the status lines to "locked", commit, create the tag `prereg-v1` on that commit, push. Only the status lines may differ from what was approved. The tag's date must be L (UTC) |
| 11 | from the day after L | Author | First monthly copy of the ECI, at the latest one month after L. Data collection begins |

**Files.** `https://epoch.ai/data/eci_scores.csv` (about 36 KB on 2026-12-27) and `https://metr.org/assets/benchmark_results_1_1.yaml` (about 16 KB).

```
python 03-data/scripts/lock_files.py --lock 2027-01-05 --eci eci_scores.csv --eci-date 2027-01-04 --metr benchmark_results_1_1.yaml --dates 03-data/public_dates.csv --out 03-data
python 03-data/scripts/calibrate_secondary.py 03-data/raw/secondary_calibration_overlap.csv --study 03-data/raw/study.json
python 03-data/scripts/prepare.py
```

## What stops the lock

- Fewer than three developers on METR's list. By what is known on 2026-12-31 there are three up to a lock on 2027-02-19.
- A developer whose place depends on a day that is not settled, because no other model gives it a place (pre-registration §5.2; approved by the observer, "Approve both", 2027-01-01). By what is known on 2026-12-31 this is ByteDance for a lock from 2027-02-15 on, so the latest day is 2027-02-14, unless the day of Doubao Seed 2.0 Lite is settled.
- A model that is not in the list of first public days, or whose date in the publisher's file has changed since; a developer whose place on a list depends on a public day that the sources do not settle.
- A model or an organisation that the tables of `lock_files.py` do not know, a value that is not a number, or any failing test. For a new organisation the author records whether it is a developer of its own or part of another, with a source, and the critic checks it in step 7.
- An unanswered finding of the critic that must be fixed before the lock.
- No explicit approval.

**After figures are seen.** The author has known METR's horizons on Time Horizon 1.1 and Epoch's values since the rehearsals of 2026-12-27 to 31; the pooled horizons are seen from step 4 on. From the observer's approval of the rules, corrections are limited to places where the approved rules were demonstrably not applied. A change of a rule is recorded as one, with what had been seen by then and the reason, and is never called a correction made without knowledge of the figures. The observer may always refuse the lock.

**k failing does not stop it.** The registered consequence applies: H1 is not computed on the ECI, and the bend is "not known" (§§3.1, 4.2).

## What the observer approves in step 9

1. The study in this commit, with both lists, k and the bend.
2. That it is a conditional observational study which will **probably give no formal answer** (§6.7; known limits 5 and 6).
3. That H1 can be supported but never contradicted (§7.1).
4. That Q1 measures acceleration only within a benchmark version (§2).

After the tag, every change is an amendment ([`AMENDMENTS.md`](AMENDMENTS.md)).
