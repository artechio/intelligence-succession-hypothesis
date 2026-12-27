# Code audit of v0.9, part H, second answer (verbatim)

**Provenance.** The same chat as the [first answer](audit-v0.9-gpt-6.2-2026-12-27-part-H.md), before any fix. ChatGPT reports "Worked for 3m 9s".
- **What was sent** (a second message, *not in the brief*; written by the author; 914 characters, SHA-256 `7cbd7024f8eb33a41d2df1588f724dd8940ef1283b0fddcc32a21794fa5c53f4`):

  > Please finish Part H. Do the work you listed as missing under "Completion", in this order:
  > 1. Q1: exact 0.75-year spans, tied release dates, versions with conflicting curvature, version speeds close to zero.
  > 2. prepare.py: your own tests of check_dates, read_csv, prepare_capability, prepare_measurements and manifest_files, with contradictory and missing records.
  > 3. bridge_h1_periods.py: run it or parts of it, and try cases it does not cover (several competing figures for one boundary, a competing figure for only one boundary).
  > 4. generations, level_form, per_developer_table, report_descriptive, analyse, report and main, using data that went through the CSV files.
  >
  > Same rules as before: a defect only if you reproduced it by running code. Do not repeat the first answer. Give only new results, with these sections: Coverage (table), Defects (numbered from 4), Not reproduced, Own tests (short), Completion.

- **What is below:** the Markdown that ChatGPT's "Copy" button gives for the answer, unedited: 15,562 characters, SHA-256 `4c79865963ba4df32d6a620964ba2fc97b401654e4c412236bae8d6f38ea5f6d`. It covers everything after the first line "---", without the blank line that follows it and without the final newline.

---

## **Coverage**

The archive's SHA-256 and checked-out commit were verified again. All new tests use the supplied repository and synthetic inputs. No external sources were used.

The exact Q1 span threshold, tied-date qualification and conflicting-curvature fit passed independent tests. However, the tests of extremely small positive version speeds exposed a numerical failure.

| Function or step       | Read in full | Own test run | Result                                                                       |
| ---------------------- | ------------ | ------------ | ---------------------------------------------------------------------------- |
| `q1_keep`              | Yes          | Yes          | Rejects spans below 0.75; accepts exactly 0.75 and above.                    |
| `q1_versions`          | Yes          | Yes          | Correct version separation with tied dates.                                  |
| `q1_count_reason`      | Yes          | Yes          | Correctly distinguishes two from three distinct release dates.               |
| `q1_speeds`            | Yes          | Yes          | Numerical cancellation; defect 4.                                            |
| `q1_curve`             | Yes          | Yes          | Matches independent least squares except at extreme normalisation; defect 5. |
| `q1_fit`               | Yes          | Yes          | Conflicting-curvature fit correct; extreme-value qualification incorrect.    |
| `q1_fits`              | Yes          | Yes          | Incorrect qualification under extreme positive normalisation.                |
| `check_dates`          | Yes          | Yes          | Rejects malformed dates in capability, series and measurement records.       |
| `read_csv`             | Yes          | Yes          | Contradictory duplicate headers accepted; defect 6.                          |
| `prepare_capability`   | Yes          | Yes          | Missing figures excluded; contradictory model records rejected.              |
| `prepare_measurements` | Yes          | Yes          | Missing individual measurements excluded; unknown series rejected.           |
| `manifest_files`       | Yes          | Yes          | Nested files included; only the actual manifest excluded.                    |
| Bridge period test     | Yes          | No           | Independent execution not completed.                                         |
| `generations`          | Yes          | Yes          | Correct starting value for tied first releases after CSV round trip.         |
| `level_form`           | Yes          | Yes          | Correct developer gate across two versions per developer.                    |
| `per_developer_table`  | Yes          | Yes          | Correct window counts and source-tag counts.                                 |
| `report_descriptive`   | Yes          | Yes          | Generates the registered tables; previously reported S defect propagates.    |
| `analyse`              | Yes          | Yes          | All 14 sensitivity entries generated.                                        |
| `report`               | Yes          | Yes          | Generates complete Markdown report with conditional outcome labels.          |
| `main`                 | Yes          | Yes          | Accepts matching manifest digest; rejects incorrect digest.                  |

## **Defects**

### **4. Positive industry speed can disappear through floating-point cancellation**

**Location:** `confirmatory.py`, `q1_speeds`, lines 524–538.

**Severity:** Major, numerical edge case.

**Can change Q1:** Yes, through the global positive-speed gate. I reproduced the change in calculated speed and its gate condition, not an end-to-end primary outcome reversal.

**Input:** Five structurally qualifying developers on one version. Two have exactly opposing growth trajectories; three have positive trajectories multiplied by 10⁻¹⁶⁰.

**Observed:**

| Developer iteration order | Calculated version speed |
| ------------------------- | ------------------------ |
| A, B, C, D, E             | 5.6176 × 10⁻¹⁶¹          |
| E, D, C, B, A             | 0                        |

**Registered rule:** Section 6.2 accepts every positive average speed, without a minimum. The sum defining the speed is mathematically independent of developer order.

**Cause:** Sequential floating-point accumulation loses small contributions when they are added before the large cancelling contributions.

`run_q1` sorts developer identifiers, so merely reversing the CSV rows does not trigger this ordering difference. The vulnerability is in the accumulation itself.

**Suggested fix:** Accumulate developer contributions using `math.fsum`, and test cancellation explicitly.

### **5. A positive but extremely small speed incorrectly disqualifies a developer**

**Location:** `confirmatory.py`, `q1_curve`, `q1_fit`.

**Severity:** Major, numerical edge case.

**Can change Q1:** Yes. A change in the qualifying sample was reproduced; a final outcome reversal was not.

Using the same five developers:

| Developer | Result with ordinary normalisation | Result with extreme normalisation |
| --------- | ---------------------------------- | --------------------------------- |
| A         | g ≈ 0.200001                       | Rejected: g at grid edge          |
| B         | Negative scale; rejected           | Rejected: g at grid edge          |
| C, D, E   | g ≈ 0.200001                       | g ≈ 0.200001                      |

The calculation emitted floating-point warnings.

**Registered rule:** Section 6.2 explicitly accepts a positive version speed close to zero. A developer whose underlying acceleration is 0.2 and whose scale is positive must not be rejected merely because the numerical representation of its normalised figures is large.

**Cause:** Squaring normalised values overflows. The minimisation then operates on an invalid residual-sum-of-squares curve.

**Suggested fix:** Apply a common numerical rescaling to the normalised figures within each developer, preserving the relative version weights. Check the criterion and fitted scales for finiteness before minimisation.

These inputs are extreme. I did not establish that the overflow is reachable with plausible primary METR measurements.

### **6. Contradictory duplicate CSV headers silently overwrite data**

**Location:** `03-data/scripts/prepare.py`, `read_csv`, lines 148–160.

**Severity:** Major.

**Can change H1 or Q1:** Potentially both, by changing the interpreted developer identifiers or measurement fields. Silent overwriting was reproduced.

**Shortest tested input:**

```csv
developer_id,name,parent_id,inclusion_basis,basis_date,basis_source_url,notes,developer_id
A,a,,,,,,B
```

**Observed result:**

```python
[{"developer_id": "B", "name": "a", ...}]
```

The value `A` disappears without an error.

**Registered rule:** SCHEMA.md §2 defines one field per column, with `developer_id` identifying the developer. Section 5.2 requires the fixed cohort and correct developer attribution. The schema provides no rule allowing contradictory copies of a column to override one another.

**Cause:** `csv.DictReader` silently retains the last occurrence of a repeated header name. The code checks for missing columns and excess row fields, but not duplicate column names.

**Suggested fix:**

```python
if len(reader.fieldnames) != len(set(reader.fieldnames)):
    raise SchemaError("Duplicate CSV column names")
```

Reject the ambiguous file before reading any records.

## **Not reproduced**

### **Q1: exact spans and conflicting curvature**

The following cases worked correctly:

| Input                                            | Observed                                |
| ------------------------------------------------ | --------------------------------------- |
| Span 0.7499999999999999                          | Version dropped                         |
| Span 0.75                                        | Version retained                        |
| Span 0.7500000000000002                          | Version retained                        |
| Six models on two distinct dates                 | Rejected                                |
| Six models on three distinct dates, true g = 0.2 | g = 0.200001597                         |
| Two versions with g = 0.6 and −0.4               | Joint g = 0.100145156                   |
| Independent OLS profiling of those versions      | g = 0.100145156                         |
| Multiply one conflicting version by 100          | Same joint g within numerical precision |

The exact 0.75-year test is synthetic. The repository's existing tests correctly note that this exact span cannot occur between whole calendar dates under its study-time convention.

### **Preparation**

| Test                                               | Result                          |
| -------------------------------------------------- | ------------------------------- |
| Compact publication date                           | Rejected                        |
| Impossible measurement date                        | Rejected                        |
| Noncanonical attribution-method date               | Rejected                        |
| Missing capability release date                    | Model excluded                  |
| Missing capability value                           | Model excluded                  |
| Missing designation date                           | Schema error                    |
| Conflicting release dates across capability series | Schema error                    |
| Conflicting frontier designations across series    | Schema error                    |
| Conflicting designation dates across series        | Schema error                    |
| Missing measurement period start                   | Boundary measurement excluded   |
| Missing measurement publication date               | Boundary measurement excluded   |
| Missing measurement value                          | Boundary measurement excluded   |
| Measurement referencing unknown series             | Schema error                    |
| CSV row exceeding header length                    | Schema error                    |
| Removal of nested frozen raw file                  | Manifest check failed correctly |

Short CSV rows are padded with empty values, and absent CSV files return empty lists. These behaviours were reproduced, but I do not classify them as defects because the schema permits missing values and does not unambiguously specify rejection of these representations.

### **Bridge H1 periods**

I reread the bridge implementation, registered criteria and results.

The independent bridge execution was not completed. The execution attempt failed at the tool level before the test script was created.

Consequently, neither the several-competing-figures case nor the isolated-boundary contamination case has been independently validated.

One specific unresolved concern: if two unwanted figures are revisions of the same misaligned period, the earlier preparation step can exclude one under rule 5.1.5 and the other under rule 3.4. The bridge's criterion 2 counts only rule 3.4 exclusions. Its current fixtures cannot distinguish this legitimate revision handling from a missing exclusion. This remains an untested observation.

### **CSV-to-report integration**

I constructed four synthetic developers, each with four H1 windows, three models per window and two benchmark versions. The raw records were written to CSV, prepared, frozen, reloaded and analysed.

**Level-form sensitivity:** Each developer had two windows on each version. The registered developer gate requires three windows across versions, rather than three on any individual version.

Observed:

```plaintext
n_windows    = 16
n_developers = 4
n_units      = 8
df           = 5
```

Correct.

**Per-developer table:** Each developer had four computable windows, four eligible windows, four regression windows and five distinct boundary source tags counted. All four passed the gate.

**Generations:** Two models released on the first observation date had capabilities of 1 and 4. The higher starting value was used; no spurious doubling crossings appeared in the tested chain.

**Analysis and reporting:** All registered sensitivity entries were produced, and the Markdown report was generated. The report contained the Q1 drift assumption and the H1 interval reading.

**Main:** Running the actual CLI with an incorrect manifest digest returned exit code 1. Running it with the matching digest returned exit code 0 and printed both outcomes, including the required conditional wording.

These tests do not establish that every possible reporting branch is correct.

## **Own tests**

The principal new tests are below. They were executed against the checked-out repository.

**Span boundary and tied dates:**

```python
import numpy as np
import math

for end in [np.nextafter(1., 0),
            1.,
            np.nextafter(1., 2)]:
    print(c.q1_keep(
        [.25, .5, end], ["v"] * 3
    ))

for ts in [
    [.25, .25, 1, 1, 1, 1],
    [.25, .25, .5, 1, 1, 1]
]:
    pts = [
        (t, math.expm1(.2*(t-2.5))/.2, "v")
        for t in ts
    ]
    print(c.q1_fit(pts))
```

**Conflicting curvature, independent reference:**

```python
pts = [
    (t, scale*math.expm1(g*(t-2.5))/g+off, v)
    for v,g,scale,off in [
        ("a", .6, 1, 0),
        ("b", -.4, 30, 7)
    ]
    for t in [.25,.5,.75,1,1.25,1.5]
]

fits, b = c.q1_fits({"a": pts})
cost = []

for g in c.G_GRID:
    s = 0
    for v in b:
        x = np.array([
            t-2.5 for t,y,w in pts if w == v
        ])
        y = np.array([
            y/b[v] for t,y,w in pts if w == v
        ])
        u = np.expm1(g*x)/g if g else x
        M = np.column_stack([np.ones(len(x)),u])
        e = y-M@np.linalg.lstsq(
            M,y,rcond=None
        )[0]
        s += e@e
    cost.append(s)

print(c.refine(np.array(cost)))
```

**Near-zero speed and cancellation:**

```python
a = [
    (t, math.expm1(.2*(t-2.5))/.2, "v")
    for t in [.25,.5,1,2,3,4]
]

units = {
    "A": a,
    "B": [(t,-y,v) for t,y,v in a],
    **{
        d: [(t,y*1e-160,v) for t,y,v in a]
        for d in "CDE"
    }
}

print(c.q1_fits(units))
print(c.q1_speeds(
    list(reversed(list(units.values())))
))
```

**Contradictory CSV header:**

```python
f.write_text(
    ",".join(p.COLUMNS["developers"])
    + ",developer_id\n"
    + "A,a,,,,,,B\n"
)

print(p.read_csv(f, "developers"))
```

**Frozen CSV integration** (core calls, omitting synthetic fixture construction):

```python
prepared = p.prepare(data)
p.write_processed(data, prepared)
p.write_manifest(data)

cap, bnd = c.load_processed(data)

print(c.generations(cap))
print(c.level_form(c.h1_windows(cap,bnd)[0]))

h, recs = c.run_h1(cap,bnd)
print(c.per_developer_table(
    cap,bnd,recs,h["units"],
    h["estimate"] is not None
))

res = c.analyse(cap,bnd,data_dir=data)
print(c.report_descriptive(res["descriptive"]))
print(c.report(res,"synthetic"))
```

The CLI was additionally executed through `subprocess.run`, testing both matching and incorrect manifest digests.

## **Completion**

**partial** — Q1 edge cases, the five requested preparation functions and the CSV-to-report integration were tested; three new defects reproduced. The independent bridge execution and its two requested adversarial cases remain unfinished, as do an end-to-end Q1 outcome reversal test for the numerical defects and exhaustive reporting-branch tests.
