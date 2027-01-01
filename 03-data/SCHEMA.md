# Data schema

**Status:** 🟡 Draft for pre-registration v0.9 (not yet locked)

This file defines the raw data files for the confirmatory analysis. It implements sections 3.1–3.4, 5.1 and 5.2 of the [pre-registration](../00-preregistration/hypothesis.md). [`scripts/prepare.py`](scripts/prepare.py) applies those rules mechanically; [`04-analysis/confirmatory.py`](../04-analysis/confirmatory.py) runs section 6 on its output. Any difference between this file, the scripts and the pre-registration is an error in one of them.

Empty templates for every file are in [`templates/`](templates/). **No data is collected before the lock** (pre-registration, section 5).

---

## 1. Workflow

| Step | Who | What |
|---|---|---|
| At lock | Author | Fill `raw/study.json` (the lock date L) and `raw/developers.csv` (the developer list at L, section 4 below). Save every model with both measures before L as `raw/secondary_calibration_overlap.csv` (columns `model_id`, `developer_id`, `release_date`, `eci`, `horizon_minutes`, `source_url`), then run `scripts/calibrate_secondary.py raw/secondary_calibration_overlap.csv --study raw/study.json`; it writes the ECI conversion k and the bend of the ECI into `study.json`. Fill `raw/index_developers.csv` from the last copy of the ECI before L. Check and record which listed developers the ECI covers. Commit all with the lock. |
| Monthly from lock | Author | Save a dated snapshot of Epoch's published ECI data in `raw/eci_snapshots/` (file name `eci-YYYY-MM-DD.csv`, as downloaded, never edited). Add its values for the listed developers' models released after L to `raw/index_editions.csv`. |
| L + 12 to L + 66 months | Author | Enter records in the raw files as figures are published. Record every source; fill the validity-check form (`series.csv`) for each S, K and H series. Never edit a record after entry: a corrected figure is a **new record** with its own publication date. |
| L + 66 months | Author | Run `python 03-data/scripts/prepare.py --freeze`. It checks every raw file and runs the complete analysis once without showing or keeping a result (pre-registration §5.3); if anything stops, nothing is frozen. Then it writes `processed/` and `processed/MANIFEST.json`: SHA-256 of every raw and processed file, of the pre-registration, `prepare.py`, `confirmatory.py` and `requirements.txt` (line endings normalised), with the git commit and library versions. Commit; the critic reviews the inclusion log and the linking decisions (section 5.3). The approved freeze is identified by the commit and the manifest's own SHA-256, recorded in the critic-review file and the tag `data-freeze-v1`. |
| After the review | Author | Run `python 04-analysis/confirmatory.py --approved-manifest <SHA-256>`, unchanged, with the SHA-256 recorded in the critic review. It refuses to run if any data, code or design file differs from the manifest, or if the manifest has another SHA-256. |

**Rules for entering records**
- **One record per published figure.** If a figure is published again with a different value, enter it again with the new publication date. The first-published figure is used in the primary analysis; the latest only in sensitivity analysis 9 (section 5.1, rule 5).
- **Copy figures as published.** Enter a range as a range and a rounded value with its rounding step. Do not convert units or round.
- **Every record has a source URL.** Record whether the page is archived in `notes`.
- **Judgements** (the "pass" checks in `series.csv`, which organisation a model belongs to) are explained in `notes`. The critic reviews them at the freeze.

---

## 2. Files in `raw/`

Dates are written `YYYY-MM-DD`; `prepare.py` stops at any other form. Numbers use a decimal point. Empty means missing. All files are UTF-8 CSV with a header row.

### 2.1 `study.json`

| Field | Meaning |
|---|---|
| `lock_date` | L, the date the tag `prereg-v1` is created. Boundaries are L + 12, 24, 36, 48 and 60 calendar months (if that day does not exist, the last day of the month). |
| `secondary_points_per_doubling` | k, ECI points per doubling of the primary series, written by `calibrate_secondary.py` at lock. Absent if the calibration failed: the ECI is then used for Q1 only |
| `secondary_calibration` | The fit behind k (number of models, a, k, R², decision, date) |
| `secondary_bend` | The bend of the ECI against log₂ of the time horizon (pre-registration §4.2), from the same models, if k is set: `index_low` and `index_high` (the range of their index values), `reference` (index value at their centre), `slope` (points per doubling there), and `change_low`, `change`, `change_high`: the change of the slope per doubling as a share of it, with the ends of the 95% interval of the squared term divided by the fitted slope. The field is absent if the bend was not measured. `prepare.py` stops unless all seven are finite numbers, the slope is positive and the ends are in order |

### 2.2 `developers.csv`: the developer list (section 5.2)

| Column | Meaning |
|---|---|
| `developer_id` | Short stable id, e.g. `anthropic`. It may not contain `\|` (`prepare.py` stops) |
| `name` | Organisation name |
| `parent_id` | If a subsidiary, the parent's `developer_id`; its data is counted with the parent |
| `inclusion_basis` | `measured_12m_before_L` (released a model measured on METR's time-horizon suite in the 12 months before L: the cohort) or `top10_after_L` (a model entered the top ten on that suite after L: an entrant, used only in sensitivity analysis 11) |
| `basis_date` | Date of the release or ranking that qualified it |
| `basis_source_url` | Where that is shown |
| `notes` | |

Records for an organisation not in this list are excluded and logged.

### 2.3 `capability.csv`: capability measurements (section 3.1)

| Column | Meaning |
|---|---|
| `record_id` | Unique id |
| `series` | `primary` (METR 50% time horizon) or `secondary` (Epoch Capabilities Index) |
| `developer_id` | Developer of the model |
| `model_id` | Stable id of the model; the same model on several suite versions has the same id |
| `model_name` | As published |
| `release_date` | First day on which the model was public in the sense of pre-registration §3.1 ("What public means"), not the day partners got it. `notes` holds the source that shows it |
| `announced_date` | First public announcement, if before release |
| `first_evaluated_date` | Earliest published evaluation of the model, if known |
| `suite_version` | Version of the benchmark suite. A METR horizon computed on several suites together gets a version named after all of them (pre-registration §3.1). For the ECI: the method version, named by the date of its changelog entry |
| `designated_frontier` | 1 if the developer presented the model at release as its most capable model, 0 otherwise (pre-registration §3.1, v0.7). Decided from release documents only, before and without looking at the model's measured figure; the same value on every record of the model |
| `designation_source_url` | Release document the designation is taken from |
| `designation_date` | Date of that release document (v0.8). Required, and the same on every record of the model. A model whose designation date is after its first published figure, on either series, is excluded (pre-registration §3.1); the same day is allowed |
| `horizon_minutes` | Primary series: the 50% time horizon in minutes |
| `index_value` | Secondary series: the ECI value (general index) |
| `ci_low_minutes`, `ci_high_minutes` | Published interval, recorded but not used |
| `published_date` | Date this figure was first published. For the ECI: the date of the snapshot it was copied from |
| `source_url`, `notes` | For the ECI: the snapshot file name |

**One figure per model and publication:** METR's main result (pre-registration §3.1; author's proposal, 2026-12-30). `notes` names it in METR's words, and holds METR's own doubts about it. `prepare.py` stops if a model has two records on the same version with the same publication date, on either series.

**ECI records** are copied from each snapshot. A model whose value changes between snapshots gets a new record with the later snapshot's date (one record per model and value change). For the copies that count in `index_editions.csv`, `prepare.py` checks this and stops if a copy and the model's newest record by that day differ (since 2026-12-30).

**Frontier models (v0.7)** are the models with `designated_frontier` = 1. The measured figure plays no part: v0.6's record-high rule (a model is frontier if its C is at least the highest C of the developer's earlier models on the same suite version) was dropped, because selecting on the noisy figure biased Q1 (`02-model/dev_v07/`). Models from before L may still be entered; they are not observations.

### 2.3b `capability_before_L.csv`: starting points (section 4)

METR's figures from before L that count under pre-registration §3.1, for the developers of section 2.2, saved on the lock day and not changed afterwards. Used only as starting points of the generation counts; H1 and Q1 do not read them. Columns: `developer_id`, `model_id`, `suite_version`, `release_date`, `horizon_minutes`, `source_url`, `notes`. `suite_version` has the names used in `capability.csv`: `Time Horizon 1.1` for that suite alone, `Time Horizon 1.1 and 2` for the pooled horizons of METR's November update. `prepare.py` stops at an unlisted developer, a release date not before L, a horizon that is not a positive number, two figures for one model and version, or a version without a row in `suite_versions.csv` once that file has primary versions.

### 2.4 `suite_versions.csv`: order of benchmark versions

| Column | Meaning |
|---|---|
| `series` | `primary` or `secondary` |
| `suite_version` | As in `capability.csv` |
| `order` | Integer, increasing with time |
| `combined` | Primary series: 1 if the horizons were computed on several of METR's suites together, otherwise 0 (sensitivity analysis 13; pre-registration §3.1). Never empty for a primary version; empty for the ECI |
| `notes` | |

Needed for every primary version, and for every version of the secondary series if it has more than one. For a version on combined suites, `notes` holds METR's words, the link and the date (`YYYY-MM-DD`). Every change in METR's texts, and every look that found none, is recorded in `raw/metr_changes.md` (section 2.7). `prepare.py` stops if a primary version has no row or no 0 or 1, if `notes` of a combined one has no full link or no date (since 2026-12-30; that the words are METR's is for the critic to check at the freeze), or if a version or an order is listed twice within a series.

### 2.5 `series.csv`: S, K and H series, with the validity-check form (section 3.4)

One row per series: one publisher's figures for one quantity for one developer, under one definition.

| Column | Meaning | Validity check |
|---|---|---|
| `series_id` | Unique id | |
| `quantity` | `S`, `K` or `H` | |
| `developer_id` | Developer the figures describe | |
| `publisher` | Who published them | |
| `source_tag` | `I`, `D-A`, `D-B` or `D` (literature review, Method) | 8. Tagged |
| `definition_url` | Where the definition is stated | |
| `sampling_design` | For S: the sampling design of the standard errors | 7. Uncertainty |
| `check_public` | `pass` if published so that anyone can obtain the same figures | 1. Public |
| `check_defined` | `pass` if it states what it measures; for S, follows section 3.2 or documents each difference | 2. Defined |
| `check_scope` | `pass` if, for S, it covers AI R&D as in section 3.2 (for K and H: research and training compute, research staff) | 6. Scope |
| `attribution_method_url` | For S (v0.8): the published method that attributes work to AI or to humans | 3.2 |
| `attribution_method_published` | For S (v0.8): the date that method was published. A period beginning on or before it is excluded; a series without it is excluded. A change of method starts a new series. Not needed for K or H | 3.2 |
| `deviations` | Each documented difference from section 3.2 | |
| `ai_systems` | For S: which AI systems did the work, if reported | |
| `author_exposure` | `yes` if the author received non-public information about the series (rule 5.1.6); the series is then excluded | |
| `notes` | Reasons for the judgements above | |

Checks 3 (dated), 4 (aligned) and 5 (consistent) are applied by the script to the measurements (section 3 below).

### 2.6 `measurements.csv`: S, K and H figures

| Column | Meaning |
|---|---|
| `record_id` | Unique id |
| `series_id` | The series in `series.csv` |
| `period_start`, `period_end` | The period the figure refers to. For S and K: exactly the boundary's target quarter, the calendar quarter whose last day is nearest the boundary (ties: the earlier). For H: `period_end` is the last day of that quarter, the date of the count |
| `value` | S as a fraction between 0 and 1; K as a positive rate (FLOP a year); H as a head count |
| `range_low`, `range_high` | If a range was published instead of a value |
| `rounding_step` | If the value was published rounded (e.g. `0.05` for "about 40%"); finite, not negative |
| `se_reported` | The reported standard error, in the same units as the value (required for S); finite, not negative; for S, 0 counts as none reported |
| `unit` | Unit as published |
| `published_date` | Date this figure was first published |
| `source_url`, `notes` | |

### 2.7 `index_developers.csv` and `index_editions.csv`: the ECI for its own developers (pre-registration §4.2)

Both may be absent; that part of the report then says "not computed".

- `index_developers.csv` has the columns of `developers.csv`, with `inclusion_basis` = `indexed_12m_before_L`.
- `index_editions.csv` has one row per saved copy and model: `edition_date` (date of the copy), `developer_id`, `model_id`, `index_value`. A value may not occur twice in a copy.

Every model in it also needs a record in `capability.csv` (series `secondary`), one for its first published value and one for every later change of value (section 2.3), which holds its release date, designation and announcement dates. If the record is missing, or has no release date, publication date or value, `prepare.py` stops (since 2026-12-30), because the model could not be counted for the 80%. Only copies that count (after L, up to L + 66 months) are checked. That every model of the saved snapshot was entered is not checked by the program; the critic checks it at the freeze. A renamed model keeps its `model_id`, and a joint model the developer of the first copy that has it. `raw/index_changes.md` records, before values are entered, every change of the index's name, method or meaning, with Epoch's words, link and date (approved 2026-12-29), and `raw/metr_changes.md` the same for METR's horizons; both also hold the dates on which the author looked and found no change (2026-12-30; pre-registration §3.1). A copy dated before the model's first record is an error.

---

## 3. What `prepare.py` does

**Capability (section 3.1, 5.1)**
1. Excludes records of unlisted developers or with no release date, publication date or value.
2. Keeps one figure per developer, model and suite version: the first published (or, for sensitivity 9, the latest). Two records for the same model, series, version and publication date are an error in the data: `prepare.py` stops (since 2026-12-30; for developers only on the index's list since 2026-12-31). A record's identifier never decides.
3. Keeps **one observation per developer and model**: its figure on the newest suite version that measured it. H1 and Q1 give each suite version its own intercept, so no conversion between versions is needed for them.
4. **Links consecutive suite versions for generation counts only**, by an offset (the mean difference), if at least five models were measured on both and no version registered between them lacks figures; otherwise the new version starts a new **chain**. The slope of new on old values is written to `linking.csv` as a diagnostic, empty if it cannot be computed. `ln_c_chain` is ln C converted to the newest version of its chain.
5. Marks a model as an **observation** if it was released after L, was not announced or evaluated on or before L, and its figure was first published after L. The announcement and evaluation dates are the earliest on **any** record of the model, on either capability series, and a figure published on or before L on any record counts as an evaluation. A model whose records give different release dates is rejected.
6. Marks **frontier** models: those with `designated_frontier` = 1 (v0.7). Before any record is dropped, it rejects a record whose designation, designation source or designation date is missing, or whose designation is not 0/1, and a model whose records disagree. It excludes a model whose designation date is after its first published figure (v0.8).
7. Computes **study time**: exactly k at boundary k, linear in days between boundaries.

**S, K and H (sections 3.2–3.4, 5.1, 5.2)**
1. Excludes a series if a judged check is not `pass`, its tag is missing, S has no sampling design or no attribution method with a publication date (v0.8), the author was exposed, or its developer is not listed.
2. For each period, keeps the first-published figure (or, for sensitivity 9, the latest; two figures for one series, period and publication date are an error in the data and stop `prepare.py`, since 2026-12-31). For S and K a period is its start **and** end date; until the code audit of v0.8 (part B, defect 1) figures were grouped by end date only, so one for another period could replace the right one.
3. Excludes a measurement if its period does not end on the last day of a boundary's target quarter; or, for S and K, if it does not start on that quarter's first day; or if it begins on or before L; or, for S, if it begins on or before the attribution method's publication date (v0.8); or if it was first published on or before L; or if it has no value; or if, for S, no standard error above 0 is reported; or if a standard error or rounding step is negative, not finite, or too large or too small to compute with.
4. Converts ranges to their midpoint, and adds width/√12 and rounding step/√12 to the standard error (section 5.2).
5. Excludes a series with fewer than four consecutive yearly measurements left (check 5).
6. If several series pass for one developer and quantity, uses the highest tag ([I] > [D-A] > [D-B] > [D]); then the earliest first publication; then the series identifier. (v0.4 preferred the smaller standard error, which rewards understatement.)
7. Excludes developers listed as `top10_after_L`, unless run for sensitivity analysis 11.

Every exclusion, every series used, every S, K and H figure used and every capability observation is written, with its rule and reason, to `processed/inclusion_log.csv` (inclusions since the code audit of v0.8, part B, defect 2).

**Outputs in `processed/`**: `capability.csv` (one row per developer and model, with its suite version, chain, study time, ln C on its version, ln C on its chain, frontier and observation flags), `boundaries.csv` (S, SE(S), ln K and ln H for each developer at boundaries 1–5), `linking.csv`, `inclusion_log.csv`, `study.json`, and, after `--freeze`, `MANIFEST.json`.

---

## 4. The developer list at L

The list is defined by a rule (section 5.2) that refers to L. It is therefore filled in **at lock**, from METR's published results for the 12 months before L, and committed with the lock. It is not filled in now, because L is the day of the tag. "The 12 months before L" run from the same day a year earlier up to the day before L, and the figure must be public before L. [`scripts/lock_files.py`](scripts/lock_files.py) writes the lists and the overlap file; the steps are in [`LOCK_DAY.md`](../00-preregistration/LOCK_DAY.md). *(Approved by the observer, 2026-12-31.)*

**First public days** ([`public_dates.csv`](public_dates.csv); section 5.2, observer, "Approve both", 2026-12-31). One line per model, made by hand before `lock_files.py` runs and copied into `raw/`. It holds no capability figures. Columns: `file` (`metr` or `epoch`), `model` (the name in that file), `publisher_date` (the date there), `public_date` (the first public day under section 3.1; empty if the model is not public; `unsettled` if the sources do not settle it), `source_url`, `notes`. The program uses `public_date` in every output. It stops if a model is missing, if the publisher's date has changed, or if a developer has no other model than one with an unsettled day.

---

## 5. Interpretations the critic should check

These points are written into the pre-registration (since v0.5; sections 3.1, 4, 5.2, 6.1, 6.2 and 6.5), and the scripts implement them as follows.
- **Frontier designation (v0.7).** Whether a model is a frontier model does not depend on other models or on any measured figure, so models before L, or excluded by rules 5.1.2–5.1.3, no longer affect it.
- **Units.** H1 and Q1 use developers as units, with an intercept per suite version inside each developer's window slopes and Q1 fit. Sensitivity analysis 10 uses developer-versions instead. **Gates count distinct developers** (at least three), in H1 and Q1.
- **Several versions.** A model measured on several versions uses its first-published figure on the newest of them.
- **Ranges and rounding.** Their standard errors are added in quadrature to the reported one.
- **ECI conversion.** k is fitted by regressing the ECI on log₂ of the time horizon, not the reverse. Without k, H1 is not run on the ECI, and ECI method versions are not linked into chains.
- **ECI vintages.** First-published values come from the first snapshot containing each model or, after a method change, from the first snapshot made with the newest method that scored it (observer's decision, 2026-12-29); sensitivity 9 also runs on the final snapshot for the ECI.
- **Reliability (descriptive only).** Two windows share measurement error whenever they use the same developer's S at the same boundary.
- **Level form (sensitivity 3).** Only windows whose models are all on one suite version, with a fixed effect per developer-version.
- **Lagged ΔZ (sensitivity 8).** Window w uses Z at boundaries w − 1 and w, so window 1 has no lag and is dropped; the S cap applies to the boundaries used.
- **Sensitivity 5 (each developer separately)** needs at least five windows for a regression with ΔZ and Δln K; with four windows it is never estimable, and the windows are listed instead.
- **After the v0.8 re-review (observer's decisions, 2026-12-22; report only).** H1's outcome coded "supported" is reported as "supported under H1's attribution assumption". The H1 bias analysis (pre-registration §6.1) is computed only for the primary H1 result and only when its lower bound is above 0.5; it takes e as the residual of that same regression. **H1 readings** (§7.1, `h1_reading`; not decisions, the outcome stays "inconclusive"): upper bound below 0, "negative association"; upper bound at least 0 but below 0.5, "excludes the smallest effect of interest" (observer's decision after the second re-review); no reading if the upper bound is 0.5 or more. The headline results row and the console print them, and §7.3 says what the synthesis must state for each. The Q1 exclusion report counts, per developer, models released in (L, L + 60 months] before and after the version rule, and covers years with the union of each version's span of release dates ("observed release-span coverage").
- **After the review of v0.9 (observer's decision, 2026-12-25; report only).** Q1's outcome is reported with "assuming no shared benchmark drift", and `q1_drift` prints how much such drift would change it (pre-registration §§6.2, 6.3).
- **Descriptive report (approved 2026-12-27; pre-registration §4.1).** `descriptive` uses the frontier models released in (L, L + 60 months], without Q1's version rule. Study year y covers [y − 1, y), the last one also its end, so years 2 to 5 are H1's windows 1 to 4. The halves of a version split the time between its first and last frontier release in the middle. The industry's speed uses only developer-versions with at least two release dates. It needs at least three such models and one residual degree of freedom (since the second code audit, 2026-12-27). Several models released on one day count as one date in the release intervals.
- **The ECI for its own developers (approved 2026-12-27; pre-registration §4.2).** `prepare_index` applies the rules of section 3 to the secondary series with the list of `index_developers.csv`, then replaces every value by the one in the chosen edition. A copy counts from the day after L to L + 66 months. The 80% are counted over the frontier models that are observations. `ln_c` is the index times ln 2, so that speeds are in index points. `straighten` assumes a slope that changes by the same share per doubling; if a figure lies beyond what such a scale can show, or the result is not finite, that end is "not possible". `prepare.py` reads the index files and both capability series before it writes anything, so a malformed record stops it before the freeze and not the analysis after it (since 2026-12-29). With `--freeze` it also runs the whole analysis first and shows no result (since 2026-12-30).
- **Designation across series (since the second GPT-6.2 re-review of v0.8, finding 5).** A model's `designated_frontier` and `designation_date` must agree on every record of the model on both capability series, checked before either series is prepared. The source URLs may differ; a difference is logged as a note.
- **After the fourth GPT-6.2 re-review of v0.8 (data rules).** The author's interpretations, not yet reviewed: a figure published on or before L on any record of a model shows that the model was evaluated by then, so the model is excluded under rule 5.1.2 even if its figure on the newest suite version is later; conflicting release dates stop the preparation; differing designation URLs are logged, not rejected; for S, a reported standard error of exactly 0 counts as none reported, so the figure is excluded (observer's decision, 2026-12-23). In the Q1 exclusion report, a suite version with a single release date has an intercept and no scale.
- **After the third GPT-6.2 re-review of v0.8 (report only).** Every tipping point is printed with the diagnostic result that it does not detect selective attribution. "H1 by developer" separates *eligible* windows (before the developer gate) from windows *in the H1 regression*, gives source tags for the boundaries of the eligible windows, and labels its intervals as model-based with unvalidated coverage. The reliability of ΔZ assumes independent S errors between boundaries; the covariance is not estimated.
