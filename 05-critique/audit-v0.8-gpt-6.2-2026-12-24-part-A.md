# Code audit of v0.8, part A (verbatim)

**Provenance.**
- **Critic:** GPT-6.2 (OpenAI), as shown in the model picker, thinking effort Medium, in a ChatGPT **temporary, unpersonalized** chat, 2026-12-24. ChatGPT reports "Worked for 1m 28s".
- **Who ran it:** the author, in the browser pane, at the observer's direction ("Go ahead"; logs/human-interventions.md). Recorded deviation: the observer should run the critic.
- **What was sent:** one message, the prompt of [`AUDIT_BRIEF_v0.8.md`](AUDIT_BRIEF_v0.8.md) for part A, filled in with commit `3770c15a6ab6e81bb559055c5d19c00b83686617` and the archive `ish-3770c15a6ab6.bundle` (SHA-256 `0bbfcb7c73c01b6d9ceb40c1e60f90ec0779391dc40b4bdec4ac1196cb77d217`), which was attached. Prompt: 2,551 characters, SHA-256 `f3ff12c75d782cb389c9593545c3eb12860e5d7401a2d12af971a9e6791e8e1d`, read back with ChatGPT's "Copy message" button.
- **What is below:** the Markdown that ChatGPT's "Copy" button gives for the answer, unedited: 19,865 characters, SHA-256 of its UTF-8 text `90bdd6b8c70be17bc7d5e13f7f58be81126947eb8813d8631897dc34c03735b3` (everything after the first line "---", without the blank line that follows it and without the final newline).

---

## **Critic identity**

| Field                    | Value                                      |
| ------------------------ | ------------------------------------------ |
| Model                    | GPT-6.2                                    |
| Vendor                   | OpenAI                                     |
| Date                     | 2026-12-24                                 |
| Part                     | A — data preparation                       |
| Commit                   | `3770c15a6ab6e81bb559055c5d19c00b83686617` |
| SHA-256 verification     | PASS — exact match                         |
| Clone and checkout       | Successful                                 |
| Code executed            | Yes                                        |
| Python                   | 3.13.5                                     |
| NumPy                    | 2.3.5                                      |
| SciPy                    | 1.17.0                                     |
| External sources         | None                                       |
| Repository modifications | None                                       |

**Verdict: defects found.** Most of the ordinary capability-selection and prospective-cutoff rules are implemented correctly. However, the linking diagnostic can abort preparation even when the registered linking condition is satisfied. Malformed version metadata can also silently change the selected capability observation.

All assigned functions, including the two nested functions, were read and exercised. Findings below concern implementation, not research design.

## **Coverage**

All line numbers refer to `03-data/scripts/prepare.py` at the specified commit.

| Function                       | Read in full | Own test run | Result against registered requirements                                                                                      |
| ------------------------------ | ------------ | ------------ | --------------------------------------------------------------------------------------------------------------------------- |
| `parse_date` (76–77)           | Yes          | Yes          | Correct for prescribed dates; accepts some noncanonical formats.                                                            |
| `add_months` (80–84)           | Yes          | Yes          | Correct calendar-month arithmetic and month-end clipping.                                                                   |
| `boundary_dates` (87–89)       | Yes          | Yes          | Matches schema §2.1.                                                                                                        |
| `study_time` (92–100)          | Yes          | Yes          | Matches schema §3: linear interpolation between boundaries.                                                                 |
| `quarter_of` (103–107)         | Yes          | Yes          | Correct calendar-quarter calculation.                                                                                       |
| `target_quarter` (110–121)     | Yes          | Yes          | Correct nearest quarter and earlier-quarter tie-breaking.                                                                   |
| `read_csv` (126–134)           | Yes          | Yes          | Correct normal reading; malformed-row handling is incomplete.                                                               |
| `load_raw` (137–143)           | Yes          | Yes          | Loads declared files; silently substitutes empty lists for absent CSV files.                                                |
| `num` (146–150)                | Yes          | Yes          | Parses numbers; accepts nonfinite values, requiring caller validation.                                                      |
| `developer_roots` (155–179)    | Yes          | Yes          | Correct parent-organisation consolidation under §5.2.                                                                       |
| `root` (163–172)               | Yes          | Yes          | Correct transitive parent resolution, cycle and unknown-parent detection.                                                   |
| `link_fit` (184–203)           | Yes          | Yes          | **Fail:** diagnostic regression can prevent required offset linking.                                                        |
| `check_unique` (209–214)       | Yes          | Yes          | Correctly rejects empty and duplicate identifiers when invoked.                                                             |
| `capability_ln` (217–238)      | Yes          | Yes          | Correct conversion for ordinary inputs; secondary conversion lacks output validation.                                       |
| `model_cutoff` (241–269)       | Yes          | Yes          | Matches model-wide cutoff in §5.1.2 for tested inputs.                                                                      |
| `prepare_capability` (272–431) | Yes          | Yes          | **Fail:** version-order validation and consecutive-version linking. Ordinary vintage, designation and cutoff handling pass. |
| `to_chain_scale` (393–400)     | Yes          | Yes          | Correct offset traversal on tested ordinary chains; inherits erroneous chain construction.                                  |

## **Defects**

### **1. Linking diagnostic can abort confirmatory data preparation**

- **Location:** `link_fit`, lines 197–203.
- **Severity:** Major.
- **H1/Q1 impact:** Yes, indirectly. Prevents preparation of both analyses, although linking is not supposed to affect either.

**Input:**

```python
x = [1 + i*1e-10 for i in range(5)]
y = [2 + i*1e-10 for i in range(5)]
link_fit(x, y)
```

**Actual result:** `LinAlgError: Singular matrix`.

Also reproduced through `prepare_capability` using ten capability records covering five models on two versions.

**Registered rule (§3.1):** Five overlapping models suffice for offset linking. The regression slope is diagnostic only.

**Required result:** Successful linking with an offset of approximately 1.

**Cause:** Direct inversion of `X.T @ X` is numerically unstable.

**Suggested fix:** Use centred regression and a numerically stable variance calculation. An unestimable diagnostic must not prevent offset linking.

### **2. Nonconsecutive suite versions are linked**

- **Location:** `prepare_capability`, lines 360–384.
- **Severity:** Minor.
- **H1/Q1 impact:** No. Affects descriptive generation counts.

**Input:** Three registered suite versions, ordered 1, 2, 3. Five models measured at 10 minutes on versions 1 and 3. No measurements on version 2.

**Actual result:**

```plaintext
old=1, new=3, decision=link
n_overlap=5, a=0.0
```

**Registered rule (§3.1, schema §3):** Link consecutive versions; versions that cannot be linked start separate chains.

**Required result:** Versions 1 and 3 belong to separate chains because neither transition through version 2 has sufficient overlap.

**Cause:** The code constructs its version sequence from surviving figures instead of the registered version sequence.

**Suggested fix:** Construct adjacency from the registered suite-version order, including versions with no usable figures.

### **3. Contradictory suite-version orders silently change observations**

- **Location:** `prepare_capability`, lines 361–367.
- **Severity:** Major.
- **H1/Q1 impact:** Yes, potentially both.

**Input:** One model measured on version 1 at 10 minutes and version 2 at 20 minutes.

Version-order records:

```plaintext
version,order
1,1
2,2
1,3
```

**Actual result:** Version 1 is selected, ln C = 2.302585093.

Reverse the metadata rows:

```plaintext
version,order
1,3
2,2
1,1
```

Version 2 is selected, ln C = 2.995732274.

**Registered rule (§3.1, schema §§2.4 and 3):** Use the newest version, according to its chronological order.

**Required result:** Reject contradictory version metadata. No unique chronological order exists for this input.

**Cause:** Dictionary construction silently overwrites earlier entries.

**Suggested fix:** Validate unique `(series, suite_version)` keys and unambiguous chronological ranks before selecting figures.

This is a malformed-input defect, not evidence that correctly specified version orders are mishandled.

### **4. Secondary capability conversion produces an infinite eligible observation**

- **Location:** `capability_ln`, line 238.
- **Severity:** Major.
- **H1/Q1 impact:** Potentially both secondary-series analyses.

**Input:**

```python
index_value = "1e308"
secondary_points_per_doubling = 0.01
```

**Actual result:** `ln_c = inf`. Through `prepare_capability`, the observation retains `eligible = 1`.

**Registered rule (§3.1):** Convert ECI using ln C = ECI × ln(2) / k.

**Required result:** A valid converted capability value. This particular result is not representable in ordinary double precision and must not enter the analysis as valid.

**Suggested fix:** Validate k and the converted value for finiteness and reject unrepresentable conversions.

This is an extreme-value validation defect. It does not demonstrate a problem with realistic ECI scores. The registered text does not explicitly prescribe overflow handling.

### **5. Noncanonical dates can reverse first-publication selection**

- **Location:** `parse_date`, line 77; `prepare_capability`, line 344.
- **Severity:** Major.
- **H1/Q1 impact:** Potentially both.

**Input:** Two records of the same model and version.

| Record | Publication date | Horizon |
| ------ | ---------------- | ------- |
| a      | `20280202`       | 10      |
| b      | `2028-02-03`     | 20      |

**Actual result:** Record b is selected, ln C = 2.995732274.

**Registered rule (§5.1.5, schema §2):** Dates use `YYYY-MM-DD`; the first-published figure is used.

**Required result:** Reject record a's malformed date, or consistently normalise dates before comparison. If normalised, record a is the earlier figure.

**Cause:** `date.fromisoformat` accepts compact dates, but vintage selection sorts the original strings.

**Suggested fix:** Enforce the prescribed date format at input, and sort using parsed dates.

### **6. Missing suite-version order is not always detected**

- **Location:** `prepare_capability`, lines 360–367.
- **Severity:** Minor.
- **H1/Q1 impact:** No demonstrated effect on the selected observation.

**Input:** Two records on versions 1 and 2, with the version 2 value missing and no suite-version metadata.

**Actual result:** Version 1 is accepted without error.

**Registered rule (schema §2.4):** Suite-version ordering is needed when a series has more than one version.

**Required result:** Under a literal reading of the schema, require ordering metadata for both versions.

**Suggested fix:** Validate version metadata against raw capability records, rather than only surviving figures.

## **Not reproduced**

The following behaviours were reproduced, but I do **not** classify them as definite registered-rule defects because the required handling is insufficiently specified.

| Issue                                       | Observation and uncertainty                                                                                                                                                              |
| ------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Same-day contradictory figures              | Two figures published on the same day are resolved by record ID. Reversing row order does not change the result. The registered text provides no capability-vintage tie-breaker.         |
| Missing CSV files                           | `load_raw` substitutes empty lists. Missing files and deliberately empty tables become indistinguishable. Required-file failure behaviour is unspecified.                                |
| Malformed CSV row                           | An extra field causes `AttributeError` rather than `SchemaError`. The input is rejected, but without a useful schema diagnostic.                                                         |
| Negative calibration constant               | k = −1 is accepted and reverses the capability scale. Whether this function must independently validate the lock-time calibration is unspecified.                                        |
| Zero calibration constant                   | The truth-value check treats zero as absent. The schema describes failed calibration as an absent field.                                                                                 |
| Empty model identifier                      | A record with `model_id=""` becomes an eligible observation. The schema requires stable identifiers but does not explicitly specify missing-ID handling.                                 |
| Unlisted developer with missing designation | Excluded without designation validation. Schema §3 says designation is checked before records are dropped, but also directs exclusion of unlisted developers. The precedence is unclear. |
| Earliest record missing its value           | The later usable figure is selected. This follows the operation order in schema §3; it is unclear whether an unavailable earlier published value should instead disqualify the model.    |
| Developer inclusion evidence                | Parent relationships are validated, but qualifying dates and sources are not checked here. These appear to be freeze-review responsibilities rather than automatic preparation rules.    |
| Newest-version exclusions                   | Older-version figures removed by the one-observation rule do not receive individual exclusion entries. Whether these count as exclusions requiring logging is unclear.                   |

Two further scope limitations: enforcement of uncalibrated ECI being Q1-only and exclusion of post-lock entrants occurs outside the assigned functions. I do not make findings about their downstream implementation.

## **Own tests**

The following is a compact version of the principal independent tests executed. These use the actual checked-out implementation, not a reimplementation of it.

### **Test fixture**

Run from the repository root:

```python
import sys
import math
from datetime import date, timedelta

sys.path.insert(0, "03-data/scripts")
import prepare as p

L = date(2028, 1, 31)
B = p.boundary_dates(L)

def row(kind, **kw):
    return dict.fromkeys(p.COLUMNS[kind], "") | kw

def r(i, v="1", m="m", **kw):
    defaults = dict(
        record_id=i, series="primary",
        developer_id="A", model_id=m,
        suite_version=v,
        release_date="2028-02-01",
        published_date="2028-02-02",
        designation_date="2028-02-01",
        designation_source_url="u",
        designated_frontier="1",
        horizon_minutes="10"
    )
    return row("capability", **(defaults | kw))

def run(rs, vs=(), study=None, series="primary"):
    raw = dict(
        capability=rs,
        study=study or {},
        suite_versions=[
            row("suite_versions", series=series,
                suite_version=v, order=str(n))
            for v, n in vs
        ]
    )
    return p.prepare_capability(
        raw, L, B, {"A": "A"}, series, "first", []
    )

def probe(name, fn):
    try:
        print(name, fn())
    except Exception as e:
        print(name, type(e).__name__, str(e))
```

### **Linking and version tests**

```python
# Diagnostic must not prevent linking.
probe("near-singular", lambda: p.link_fit(
    [1+i*1e-10 for i in range(5)],
    [2+i*1e-10 for i in range(5)]
))
# LinAlgError: Singular matrix

# Integrated reproduction.
probe("integrated", lambda: run([
    r(f"{i}{v}", v, str(i),
      horizon_minutes=str(
          math.exp(1+(v=="2")+i*1e-10)
      ))
    for i in range(5) for v in ("1", "2")
], [("1", 1), ("2", 2)]))
# LinAlgError: Singular matrix

# Missing intermediate version.
print(run([
    r(f"{i}{v}", v, str(i))
    for i in range(5) for v in ("1", "3")
], [("1", 1), ("2", 2), ("3", 3)])[1])
# Incorrect link 1 -> 3

# Contradictory metadata and row order.
rs = [r("a"), r("b", "2", horizon_minutes="20")]
vs = [("1", 1), ("2", 2), ("1", 3)]

for order in (vs, vs[::-1]):
    print(run(rs, order)[0][0]["suite_version"])
# 1, then 2

# Multiple raw versions, no version metadata.
print(run([
    r("a"), r("b", "2", horizon_minutes="")
])[0])
# Accepted

# Positive control: offsets accumulate.
rs = [
    r(f"{i}{v}", v, str(i),
      horizon_minutes=str(10*2**(int(v)-1)))
    for i in range(5) for v in ("1", "2", "3")
] + [r("old", "1", "old")]

obs, _ = run(rs, [("1", 1), ("2", 2), ("3", 3)])
print([o["ln_c_chain"] for o in obs
       if o["model_id"] == "old"])
# 3.6888794541139363 = ln(40), correct
```

### **Values, dates and vintage tests**

```python
print(run(
    [r("a", series="secondary", index_value="1e308")],
    study={"secondary_points_per_doubling": .01},
    series="secondary"
)[0])
# ln_c=inf, eligible=1

print(run([
    r("a", published_date="20280202"),
    r("b", published_date="2028-02-03",
      horizon_minutes="20")
])[0][0]["record_id"])
# b: incorrect chronological selection

# Same-day vintage tie and reversed input.
rs = [r("b"), r("a", horizon_minutes="20")]
for records in (rs, rs[::-1]):
    print(run(records)[0][0]["record_id"])
# a, a: deterministic, but tie rule unspecified

# Evaluation exactly on L.
print(p.model_cutoff(
    [r("a", first_evaluated_date=L.isoformat())],
    {"A": "A"}, L, {}
))
# evaluated on or before L: correct

probe("NaN horizon", lambda: p.capability_ln(
    r("a", horizon_minutes="nan"), "primary", {}
))
# SchemaError: correct

print(p.add_months(date(2028, 3, 31), -1))
# 2028-02-29

print(p.study_time(B[1]-timedelta(days=1), B))
# 0.9972677595628415

print(p.study_time(B[-1]+timedelta(days=1), B))
# 5.002737850787132

print(p.target_quarter(date(2028, 11, 15)))
# 2028-07-01 through 2028-09-30: earlier tie
```

### **Reader and developer tests**

```python
import tempfile
from pathlib import Path

with tempfile.TemporaryDirectory() as d:
    raw = Path(d)/"raw"
    raw.mkdir()
    (raw/"study.json").write_text("{}")
    f = raw/"developers.csv"
    f.write_text(
        ",".join(p.COLUMNS["developers"])
        + "\nA,a,,,,,,extra\n"
    )
    probe("extra field", lambda: p.read_csv(
        f, "developers"
    ))
    # AttributeError
    f.unlink()
    print(p.load_raw(raw.parent))
    # Missing CSV files become empty lists.

print(p.developer_roots([
    dict(developer_id="c", parent_id="b"),
    dict(developer_id="b", parent_id="a"),
    dict(developer_id="a", parent_id="")
], []))
# c -> a, b -> a, a -> a: correct

probe("cycle", lambda: p.developer_roots([
    dict(developer_id="a", parent_id="a")
], []))
# SchemaError: correct

probe("empty ID", lambda: p.check_unique(
    [{"id": ""}], "id", "x"
))
# SchemaError: correct
```

**Completion:** Part A is complete. No assigned function remains unread or untested. The repository's existing tests were inspected for overlap; the findings above come from independent executed probes, not a rerun of its test suite.

**Qualification:** These are targeted code tests, not exhaustive verification. H1/Q1 impact classifications describe potential effects through the prepared data or failure to prepare it; I did not run downstream confirmatory regressions, which are outside Part A. For malformed inputs, I distinguished explicit registered requirements from defensive-validation expectations.

**Priority:** Fix defect 1 before locking. It is the strongest finding because it occurs with finite, positive, schema-compatible capability measurements and directly contradicts the registered rule that linking diagnostics must not determine linking.
