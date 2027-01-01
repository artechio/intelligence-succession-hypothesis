# Code audit of v0.8, part B (verbatim)

**Provenance.**
- **Critic:** GPT-6.2 (OpenAI), as shown in the model picker, thinking effort Medium, in a ChatGPT **temporary, unpersonalized** chat, 2026-12-24. ChatGPT reports "Worked for 1m 15s".
- **Who ran it:** the author, in the browser pane, at the observer's direction ("Go ahead"; logs/human-interventions.md). Recorded deviation: the observer should run the critic.
- **What was sent:** one message, the prompt of [`AUDIT_BRIEF_v0.8.md`](AUDIT_BRIEF_v0.8.md) for part B, filled in with commit `3770c15a6ab6e81bb559055c5d19c00b83686617` and the archive `ish-3770c15a6ab6.bundle` (SHA-256 `0bbfcb7c73c01b6d9ceb40c1e60f90ec0779391dc40b4bdec4ac1196cb77d217`), which was attached. Prompt: 2,562 characters, SHA-256 `689c24659718990cbc527d7cd63cca78e20bb737d83c8fe29a2c9af661d59273`, read back with ChatGPT's "Copy message" button.
- **What is below:** the Markdown that ChatGPT's "Copy" button gives for the answer, unedited: 18,447 characters, SHA-256 of its UTF-8 text `c25e7c78c3fb033398c25ef3ef133202bed6ff2a21022a9b264d23aefb2a08f9` (everything after the first line "---", without the blank line that follows it and without the final newline).

---

## **Critic identity**

| Field            | Value                                                         |
| ---------------- | ------------------------------------------------------------- |
| Project          | Intelligence Succession Hypothesis (ISH)                      |
| Role             | Independent cross-vendor code critic                          |
| Model            | GPT-6.2                                                       |
| Vendor           | OpenAI                                                        |
| Date             | 2026-12-24                                                    |
| Part             | B — measurement preparation, uncertainty, output and manifest |
| Commit           | `3770c15a6ab6e81bb559055c5d19c00b83686617`                    |
| Archive SHA-256  | Verified — exact match                                        |
| Checkout         | Successful                                                    |
| Code executed    | Yes — independently written tests                             |
| Python           | 3.13.5                                                        |
| NumPy            | 2.3.5                                                         |
| SciPy            | 1.17.0                                                        |
| External sources | None                                                          |

The audit concerns implementation fidelity, not the scientific merits of ISH. I read the assigned code from line 436 to the end of `prepare.py` and compared it with the specified registration and schema sections.

## **Coverage**

All line numbers refer to the checked-out commit. “Yes” in the test column means execution of my own test, either directly or through a caller.

| Function / step              | Read in full | Own test run | Result                                                                                                                                       |
| ---------------------------- | ------------ | ------------ | -------------------------------------------------------------------------------------------------------------------------------------------- |
| `prepare_measurements` (436) | Yes          | Yes          | Partial compliance. Validity checks, alignment, cutoff, consistency and source hierarchy implemented. Period grouping and logging defective. |
| `rank` (549, nested)         | Yes          | Yes          | Correct tag, earliest publication and series-ID ordering in tested cases.                                                                    |
| `uncertainty` (588)          | Yes          | Yes          | Correct rejection of negative, nonfinite and unrepresentable squared values.                                                                 |
| `measurement_value` (601)    | Yes          | Yes          | Correct quadrature structure and midpoint calculation for ordinary values. Malformed-input ambiguities remain.                               |
| `prepare` (639)              | Yes          | Yes          | Correct orchestration, cohort filtering and returned structure on inspection; basic execution verified.                                      |
| `fmt` (674)                  | Yes          | Yes          | Correct float representation and missing-value formatting.                                                                                   |
| `write_csv` (678)            | Yes          | Yes          | Correct columns, UTF-8 and LF output implementation.                                                                                         |
| `write_processed` (686)      | Yes          | Yes          | Writes the required processed files.                                                                                                         |
| `write_text` (697)           | Yes          | Yes          | Correct LF-writing configuration.                                                                                                            |
| `sha256` (703)               | Yes          | Yes          | Correct byte-level SHA-256.                                                                                                                  |
| `manifest_files` (707)       | Yes          | Yes          | Defective: nested processed files omitted.                                                                                                   |
| `hash_text_lf` (714)         | Yes          | Yes          | Correct CRLF normalization.                                                                                                                  |
| `current_hashes` (720)       | Yes          | Yes          | Correct registered code-file list; inherits processed-file omission.                                                                         |
| `write_manifest` (727)       | Yes          | Yes          | Correct commit and environment recording; inherits incomplete file coverage.                                                                 |
| `check_manifest` (744)       | Yes          | Yes          | Detects added raw files; misses nested processed-file changes.                                                                               |
| `environment` (758)          | Yes          | Yes          | Correct version collection.                                                                                                                  |
| `environment_changes` (764)  | Yes          | Yes          | Correct unchanged-environment result; changed-version branch inspected only.                                                                 |
| `manifest_digest` (771)      | Yes          | Yes          | Correct normalized manifest digest.                                                                                                          |
| `main` (777)                 | Yes          | Yes          | Successful independent CLI freeze with synthetic data.                                                                                       |
| Module entry point           | Yes          | Yes          | Correct invocation of `main`.                                                                                                                |

**Summary: one major and two minor reproduced defects.** No critical defect established.

## **Defects**

### **1. Different measurement periods incorrectly treated as revisions**

- **Location:** `prepare_measurements`, lines 481–490.
- **Severity:** Major.
- **Can change H1:** Yes.
- **Can change Q1:** No direct effect.

**Input:** Lock date `2028-08-15`. One otherwise valid S series containing exactly four consecutive yearly measurements. Add the following competing record for its first boundary:

| Field            | Valid record | Competing record |
| ---------------- | ------------ | ---------------- |
| `period_start`   | 2029-04-01   | 2029-05-01       |
| `period_end`     | 2029-06-30   | 2029-06-30       |
| `published_date` | 2029-07-01   | 2029-06-30       |
| `value`          | 0.4          | 0.4              |
| `se_reported`    | 0.01         | 0.01             |

**Observed:** No boundary rows returned. The log excludes the valid quarter under rule 5.1.5, excludes the competing record for misalignment, and excludes the entire series for having fewer than four consecutive measurements.

**Registered rule:** Sections 3.3, 3.4 and 5.1.5 require exact calendar quarters and the first-published figure **for each period**. These records concern different periods, not revisions of one period.

**Expected:** Exclude the May–June measurement; retain the four valid quarterly measurements and the series.

**Cause:** Grouping uses only `period_end`, ignoring `period_start`.

**Fix:** Group S and K by the complete measurement period. For H, grouping by the count date remains appropriate. Apply the vintage rule within each distinct period.

### **2. Successful inclusion decisions are absent from the log**

- **Location:** `prepare_measurements`, lines 527–585.
- **Severity:** Minor.
- **Can change H1 or Q1:** No numerical effect; reduces freeze auditability.

**Input:** One valid S series with four consecutive valid measurements and no competing sources.

**Observed:**

```python
len(result["boundaries"]) == 5
len(result["log"]) == 0
```

The series is selected and its four measurements are included, but the inclusion log contains no entries. The CLI independently reproduced this:

```plaintext
capability records: 0 (0 observations);
boundaries rows: 5; log entries: 0
```

**Registered rule:** Section 5.3.1 requires every inclusion and exclusion decision, with its reason, to be logged.

**Expected:** Explicit inclusion decisions identifying the selected series and measurements, with their reasons.

**Fix:** Log successful series selection and retained measurements. Distinguish validity-check acceptance from final source selection.

### **3. The manifest does not bind nested processed files**

- **Location:** `manifest_files`, lines 707–711.
- **Severity:** Minor.
- **Can change H1 or Q1:** No demonstrated effect on the current analysis inputs.

**Input:** Before freezing, create:

```plaintext
processed/nested/x
```

with contents `a`. Freeze, then change its contents to `b`.

**Observed:**

```plaintext
nested bound False
nested change accepted True
```

`check_manifest()` accepts the changed directory.

**Registered rule:** SCHEMA.md section 1 requires SHA-256 hashes of every raw and processed file. Section 5.3 requires the manifest to bind the frozen data.

**Expected:** The nested file appears in the manifest, and changing it causes verification to fail.

**Cause:** Raw files are enumerated recursively using `rglob("*")`, while processed files use `glob("*")`.

**Fix:** Enumerate processed files recursively, excluding only the manifest itself.

## **Not reproduced**

The following are ambiguous rules or potential problems. Some underlying behaviours were reproduced, but I have not classified them as defects because the required alternative behaviour is insufficiently specified.

| Issue                                         | Observation and assessment                                                                                                                                                                                                                                     |
| --------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Same-day contradictory figures                | Reproduced: values 0.4 and 0.8 published on the same day produce 0.4 in first-vintage mode and 0.8 in latest-vintage mode, according to record identifiers. The registration does not specify a measurement-level publication tie-breaker.                     |
| Malformed dates                               | Reproduced: `period_start="bad"` raises an unhandled `ValueError`. The schema requires ISO dates but does not specify whether malformed dates should stop preparation or be excluded and logged.                                                               |
| Range endpoints outside the quantity's domain | Reproduced: S range −0.2 to 0.8 is accepted at midpoint 0.3. K range −2 to 4 is accepted at midpoint 1. Only the midpoint is validated. The registration does not explicitly define endpoint validation.                                                       |
| Contradictory point and range                 | Reproduced: `value=0.4`, range 0.7–0.9 and SE 0.01 returns `(0.4, 0.01)`. The schema describes ranges as alternatives to point values but gives no conflict-resolution rule.                                                                                   |
| S exactly 0 or 1                              | Code rejects both endpoints. The mathematical definition permits them in principle, but the downstream transformation may require exclusion. The assigned sections do not settle this explicitly.                                                              |
| Source URLs and units                         | On inspection, measurement source URLs and the `unit` field are not validated. The schema requires source URLs and says figures must be copied as published, but also prescribes normalized quantity units. Responsibility for conversion should be clarified. |
| Human validity judgements                     | Probability sampling, attribution quality, definition changes and actual public availability depend on recorded judgements. The code cannot independently verify their truth. This is consistent with the registered critic-review workflow.                   |
| Earliest publication of a series              | Ranking uses the earliest publication among retained measurements. It is not explicit whether excluded historical measurements should influence the series-level tie-breaker. Not independently tested.                                                        |
| Extreme arithmetic                            | Section 5.2 explicitly acknowledges certain underflow and midpoint-overflow limitations. I do not count already registered limitations as new defects.                                                                                                         |
| Data collection deadline                      | `prepare.py` has no upper publication-date cutoff at L + 66 months. The schema schedules the freeze at that date but does not explicitly require mechanical enforcement.                                                                                       |

## **Own tests**

These are the main excerpts from my independent tests. They were executed against the checked-out code, not substituted implementations.

### **Fixture**

```python
import sys
import math
from datetime import date, timedelta

sys.path.insert(0, "03-data/scripts")
import prepare as p

L = date(2028, 8, 15)
B = p.boundary_dates(L)

def row(kind, **kw):
    return dict.fromkeys(p.COLUMNS[kind], "") | kw

def raw(q="S", sid="a"):
    s = row(
        "series", series_id=sid, quantity=q,
        developer_id="A", source_tag="I",
        check_public="pass", check_defined="pass",
        check_scope="pass", sampling_design="probability",
        attribution_method_url="u",
        attribution_method_published="2028-01-01"
    )
    ms = []
    for i in range(1, 5):
        a, b = p.target_quarter(B[i])
        ms.append(row(
            "measurements",
            record_id=f"{sid}{i}", series_id=sid,
            period_start=str(a) if q != "H" else "",
            period_end=str(b),
            published_date=str(b + timedelta(days=1)),
            value=".4" if q == "S" else "10",
            se_reported=".01" if q == "S" else "",
            source_url="u"
        ))
    return dict(series=[s], measurements=ms)

def run(r, vintage="first"):
    log = []
    out = p.prepare_measurements(
        r, L, B, {"A": "A"}, vintage, p.TAGS, log
    )
    return out, log
```

### **Boundary dates, missing records and conflicting periods**

```python
r = raw()
assert r["measurements"][0]["period_end"] == "2029-06-30"

bad = dict(
    r["measurements"][0], record_id="bad",
    period_start="2029-05-01",
    published_date="2029-06-30"
)
r["measurements"].append(bad)
assert run(r)[0] == []  # Reproduces defect 1

r = raw()
r["measurements"][0]["published_date"] = str(L)
assert run(r)[0] == []

r = raw()
r["series"][0]["attribution_method_published"] = (
    r["measurements"][0]["period_start"]
)
assert run(r)[0] == []

r = raw()
r["measurements"][0]["published_date"] = ""
assert run(r)[0] == []

r = raw("H")
assert run(r)[0][0]["ln_h"] == math.log(10)
```

### **Ties and row ordering**

```python
r = raw()
t = raw(sid="b")
r["series"] += t["series"]
r["measurements"] += t["measurements"]

a = run(r)
r["series"].reverse()
r["measurements"].reverse()
b = run(r)

assert a[0] == b[0]
assert a[0][0]["s_series"] == "a"

r = raw()
r["measurements"].append(dict(
    r["measurements"][0], record_id="z", value=".8"
))
assert run(r)[0][0]["s"] == .4
assert run(r, "latest")[0][0]["s"] == .8
r["measurements"].reverse()
assert run(r)[0][0]["s"] == .4
```

### **Extreme and contradictory values**

```python
for x in ["1e-170", "1e155", "nan", "-1", "inf"]:
    try:
        p.uncertainty(x, "test")
    except p.SchemaError:
        pass
    else:
        raise AssertionError(x)

assert p.uncertainty("0", "test") == 0

m = row(
    "measurements", record_id="x",
    range_low="-.2", range_high=".8",
    se_reported=".01"
)
print(p.measurement_value(m, "S"))
# (0.30000000000000004, 0.2888482877451991)
```

### **Inclusion logging and manifest coverage**

```python
out, log = run(raw())
assert len(out) == 5
assert log == []  # Reproduces defect 2
```

Executed inside a temporary data directory `d`, with valid raw and processed files:

```python
nested = d / "processed" / "nested"
nested.mkdir()
p.write_text(nested / "x", "a")

man = p.write_manifest(d)
assert "processed/nested/x" not in man

p.write_text(nested / "x", "b")
assert p.check_manifest(d) == man  # Defect 3

assert p.environment_changes(d) == {}
assert p.manifest_digest(d) == p.hash_text_lf(
    d / "processed" / "MANIFEST.json"
)

p.write_text(d / "raw" / "new", "x")
try:
    p.check_manifest(d)
except SystemExit:
    pass
else:
    raise AssertionError("Undetected added raw file")
```

I also executed the CSV-writing, processed-output, hash-normalization and full CLI freeze paths using temporary synthetic data.

**Completion statement:** Part B is complete at the function-review level. Every assigned function was read and exercised. This is not exhaustive branch coverage: changed-environment reporting, every invalid-schema combination and every possible source-ranking configuration were not independently tested. My first CLI fixture lacked the series file and failed correctly; after repairing the fixture, the CLI freeze succeeded. No repository implementation was patched.

**Verdict:** Part B requires correction before approval. Defect 1 is the principal substantive finding because it can remove otherwise eligible S or K data and consequently alter H1 identifiability or its result.
