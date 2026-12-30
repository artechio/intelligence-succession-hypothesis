# Review of the final version, part B: the data code, GPT-6.2, 2026-12-30 (verbatim)

**Provenance.** One temporary, unpersonalized ChatGPT chat for this part, 2026-12-30, GPT-6.2, thinking effort Medium. ChatGPT reports "Worked for 2m 18s". The author (Claude Opus 5.6) ran it at the observer's direction ("submit the final methodology for independent review"); the observer should run the critic (deviation).
- **What was sent:** the prompt for part B of the [brief](REVIEW_BRIEF_v0.9_FINAL.md) at commit `861c971edb4b215e9f7835dc8dd20df8ea6cf550`, filled in. Nothing else was sent.
- **Attached:** `ish-final-861c971edb4b.zip`, 1,582,043 bytes, SHA-256 `c1a5218b2550965533d600e4fe4add56198c022163237919c9fcf9fda37ccb91`: the repository's files at that commit and the difference from commit `c8fd713`.
- **What is below:** the Markdown that ChatGPT's "Copy" button gives for the answer, unedited except that line ends are LF: 10,190 characters, SHA-256 `884efb2dc7d80dd8f5c2c018c49dcbed10bb060251cf29d2d57a5a4c62ad22af`. It covers everything after the first line "---", without the blank line that follows it and without the final newline.

---

## **Critic identity**

- **Model:** GPT-6.2
- **Vendor:** OpenAI
- **Date:** 2026-12-30
- **Commit:** `861c971edb4b215e9f7835dc8dd20df8ea6cf550` (as identified by the archive)
- **Part:** B — The data code
- **Code execution:** Python available; NumPy and SciPy imported successfully.
- **Archive integrity:** SHA-256 verified exactly. Archive unpacked successfully.

The review uses only the supplied archive. The repository history is unavailable, so the commit identity cannot be independently verified against Git history.

## **Verdict**

**Not ready.** The supplied regression tests pass in all three partitions, but passing them is not sufficient to certify the final data rules. In particular, the new lock preparation procedure and the calibration input require independent validation before the prospective lock.

## **Findings**

### **B1 — Non-finite ECI values count as measurements at lock**

- **Place:** `lock_files.py`, `build()`, lines 92–130; §4.2.
- **Severity:** Major.
- **Must fix before lock:** Yes.
- **Can change H1 or Q1:** Not directly for the primary series. Affects the index population and secondary calibration.

I supplied this Epoch CSV:

```csv
Model,eci,date,Organization
GPT-5.6 Sol,160,2026-07-09,OpenAI
Gemini 3.1 Pro,NaN,2026-02-19,Google DeepMind
```

With a METR YAML containing Gemini 3.1 Pro's horizon, the command completed successfully.

**Observed:**

```plaintext
Epoch's list, 2: Google DeepMind; OpenAI
models with both measures: 2
rows of Epoch's file without value, date or organisation: none
```

The overlap CSV contained `NaN` as an ECI measurement. The code checks whether the string is nonempty, not whether it represents a finite number.

**Required:** Reject malformed or non-finite numeric values before writing the lock files. A missing measurement must not establish eligibility or count towards calibration.

Apply corresponding validation to METR's horizons, requiring finite positive values.

### **B2 — Duplicate models satisfy the minimum calibration sample size**

- **Place:** `calibrate_secondary.py`, `main()` and `fit()`; §3.1.
- **Severity:** Major.
- **Must fix before lock:** Yes.
- **Can change H1 or Q1:** H1's secondary sensitivity analysis, but not primary H1 or Q1.

I supplied ten overlap rows containing only two distinct models, each repeated five times:

```csv
model_id,developer_id,release_date,eci,horizon_minutes,source_url
m0,A,2026-01-01,100,1,u
m1,A,2026-01-01,110,2,u
```

**Observed:**

```plaintext
calibrated {
    'n_models': 10,
    'a': 100.00000000000001,
    'k': 10.000000000000028,
    'r2': 1.0
}
```

The program wrote a successful calibration into `study.json`.

**Required:** Calibration needs at least ten distinct models, not ten rows. Duplicate model identifiers must stop calibration as a data error.

The normal lock-file generator reduces the likelihood of this defect, but the calibration command itself does not enforce the registered requirement.

### **B3 — Contradictory same-day publication rules**

- **Place:** `SCHEMA.md`, §§2.3 and 3, item 2; hypothesis §3.1.
- **Severity:** Minor.
- **Must fix before lock:** Yes.
- **Can change H1 or Q1:** Potentially, through selection of capability measurements.

This is a documentation defect.

Section 2.3 correctly describes rejection of two figures for the same model, version and publication date. Section 3, item 2, still states that the record identifier determines which same-day figure is selected.

These instructions contradict each other.

**Required wording:**

> Keeps the first published figure per developer, model and suite version (or the latest for sensitivity 9). Multiple records for the same model, series, version and publication date are a data error and stop preparation. Record identifiers never resolve such a conflict.

### **B4 —&#x20;**`one_figure()`**&#x20;ignores developers belonging only to the index cohort**

- **Place:** `prepare.py`, lines 1041–1051.
- **Severity:** Major.
- **Must fix before lock:** Yes.
- **Can change H1 or Q1:** Not directly; can change the separate §4.2 index analysis.

`one_figure()` constructs its developer mapping exclusively from `raw["developers"]`, ignoring `raw["index_developers"]`.

I took the existing `index_raw()` fixture, retained one index-only developer, duplicated a capability record under a different record identifier and increased its index value by ten points. Both records had the same model, version and publication date.

**Observed:** `one_figure()` accepted the duplicate. More importantly, the actual command

```bash
python 03-data/scripts/prepare.py --data "$D" --freeze
```

returned exit code 0, completed the analysis trial run and wrote the freeze manifest.

**Required:** Reject the conflicting records before freezing. Check both developer populations using their respective parent mappings.

The new index-value consistency check does not repair this: it accepts an edition value if it matches *any* record among the newest same-day records. It therefore cannot substitute for duplicate detection.

This is a reproduced bypass of the newly introduced freeze safeguard.

## **Answers**

**1. Code versus text.** B1–B4 identify reproduced validation defects and a contradictory instruction in the schema. I have not completed the entire line-by-line comparison.

**2. Independent attempts to break the code.** Three independent malformed-input cases succeeded: a non-finite lock measurement, duplicate calibration models and conflicting same-day index records. The last passed the actual freeze command.

**3. Changes in&#x20;**`CHANGES.patch`**.** The new safeguards are not all correct. `one_figure()` misses the index-only population. The index-value comparison consequently remains ambiguous in that population. The lock generator needs numeric validation. I verified programmatically that all 20 non-null entries in `PAIRS` exactly match the earlier exploratory `MATCH` table. That establishes consistency with the previous mapping, not independently verified model identity.

**4. Registered tests.** All three requested commands ran successfully:

| Partition           | Result           |
| ------------------- | ---------------- |
| `test_rules.py 1/3` | PASS — 18 tests  |
| `test_rules.py 2/3` | PASS — 18 tests  |
| `test_rules.py 3/3` | PASS — 18 tests  |
| **Total**           | **54/54 passed** |

## **Attempts that failed**

The supplied tests successfully rejected ordinary same-version, same-day duplicates in the main cohort, unknown METR model names, missing paired Epoch names, malformed index files and an unsuccessful analysis trial run before freezing.

The comparison of the non-null `PAIRS` entries against the earlier mapping found no differences.

## **Not reproduced**

The following are open questions, not established code defects:

- Whether `SAME` sufficiently implements the requirement to merge subsidiaries with their parents.
- Whether hardcoded text and pooled horizons adequately enforce the publication cutoff if L changes.
- Whether calibration correctly rejects every non-finite or rank-deficient input.
- Whether the source-selection hierarchy correctly handles series first published before their earliest eligible measurement.
- Whether all six `None` entries in `PAIRS` remain justified.
- Whether the lock-day instructions conflict operationally: step 3 writes files under `raw/`, while step 4 refuses an existing `raw/` directory.

The last item should be checked before conducting the actual lock-day procedure.

## **Not covered**

I did not complete:

- The exhaustive comparison of all 1,084 lines of `prepare.py` against the requested sections.
- Independent adversarial tests of every measurement-selection, window-boundary and version-selection branch.
- The complete review of every hunk in `CHANGES.patch`.
- Independent source verification of the METR–Epoch model identities. The original publisher datasets used in the rehearsal are not included in the archive.

All three requested test partitions were run. No external sources were consulted.

## **Own tests**

The essential reproducer for B1, using the CSV above:

```yaml
# metr.yaml
results:
  gemini_3_1_pro:
    release_date: 2026-02-19
    metrics:
      p50_horizon_length:
        estimate: 384
```

```bash
python 03-data/scripts/lock_files.py \
  --lock 2027-01-05 \
  --eci eci.csv --eci-date 2027-01-04 \
  --metr metr.yaml --out /tmp/ish-own
```

B2:

```python
import csv

with open("overlap.csv", "w") as f:
    w = csv.writer(f)
    w.writerow([
        "model_id", "developer_id", "release_date",
        "eci", "horizon_minutes", "source_url"
    ])
    for i in range(10):
        j = i % 2
        w.writerow([
            f"m{j}", "A", "2026-01-01",
            100 + 10*j, 2**j, "u"
        ])
```

```bash
python 03-data/scripts/calibrate_secondary.py \
  overlap.csv --study /tmp/ish-own/raw/study.json
```

B4, including the actual freeze command, run from the repository root:

```python
import sys
import tempfile
import pathlib
import json
import subprocess

sys.path.insert(0, "04-analysis/tests")
import test_rules as t

p = t.prep
r = t.index_raw(devs=("X",))

a = r["capability"][0].copy()
a["record_id"] = "duplicate"
a["index_value"] = str(float(a["index_value"]) + 10)
r["capability"].append(a)

p.one_figure(r)  # Incorrectly succeeds.

with tempfile.TemporaryDirectory() as d:
    q = pathlib.Path(d) / "raw"
    q.mkdir()

    for k in p.COLUMNS:
        p.write_csv(q / p.RAW_FILES[k],
                    p.COLUMNS[k], r[k])

    (q / "study.json").write_text(
        json.dumps(r["study"])
    )

    z = subprocess.run([
        sys.executable,
        "03-data/scripts/prepare.py",
        "--data", d, "--freeze"
    ], capture_output=True, text=True)

    print(z.returncode, z.stdout, z.stderr)
    # Incorrectly returns 0 and freezes.
```

The B4 test deliberately reuses the supplied fixture to isolate the new defect rather than introduce unrelated data errors.

## **Completion**

**partial** — All 54 registered tests passed; three code defects reproduced and one documentation inconsistency identified. Exhaustive line-by-line and patch review remains incomplete.
