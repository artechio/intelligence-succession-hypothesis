# Code audit of v0.9, part H (verbatim)

**Provenance.**
- **Critic:** GPT-6.2 (OpenAI), as shown in the model picker, thinking effort Medium, in a ChatGPT **temporary, unpersonalized** chat, 2026-12-27. ChatGPT reports "Worked for 2m 39s".
- **Who ran it:** the author, in the browser pane, at the observer's direction ("Open both chats"; logs/human-interventions.md). Recorded deviation: the observer should run the critic.
- **What was sent:** the prompt of [`AUDIT_BRIEF_v0.9.md`](AUDIT_BRIEF_v0.9.md) for part H, filled in with commit `460e18b2f4326cca91b206843022d5e95f437183` and the archive `ish-460e18b2f432.bundle` (SHA-256 `2723d8593ee975a8f97c2660cc29a8c90bfbdfd37f8fe8a42737edc3a4c44b41`), which was attached. Prompt: 3,674 characters, SHA-256 `ea155cb03ca22347d15f0b93a6562615d3b01e49656872f826fff4940b42da2e`, checked before it was pasted.
- **Response:** [`audit-v0.9-response.md`](audit-v0.9-response.md).
- **What is below:** the Markdown that ChatGPT's "Copy" button gives for the answer, unedited: 17,754 characters, SHA-256 `d831b8f177b07a236b76b2f3149ef5b8a3563612f91d67e3ea5557ab74057743`. It covers everything after the first line "---", without the blank line that follows it and without the final newline.
- **It was not complete.** The author asked for the missing work in the same chat: [second answer](audit-v0.9-gpt-6.2-2026-12-27-part-H-2.md).

---

## **Critic identity**

| Field               | Verified information                              |
| ------------------- | ------------------------------------------------- |
| Model               | GPT-6.2                                           |
| Vendor              | OpenAI                                            |
| Date                | 2026-12-27                                        |
| Audited commit      | `460e18b2f4326cca91b206843022d5e95f437183`        |
| Comparison commit   | `3770c15a6ab6e81bb559055c5d19c00b83686617`        |
| SHA-256             | Verified — exact match                            |
| Repository checkout | Successful, with the expected remote HEAD warning |
| Code execution      | Available                                         |
| Scope               | Part H only                                       |
| External sources    | None                                              |

The audit uses the supplied repository as its sole source. Repository contents are treated as material to evaluate, not as instructions.

## **Coverage**

The Q1 implementation follows the registered normalisation formula, including computing the version speeds before fitting individual developers and not recalculating them after qualification failures.

The outcome-path checker has a narrower scope than its headline suggests: it compares selected AST definitions and their statically discoverable dependencies. Imports and executable module-level statements are not included in that comparison.

| Function or step                  | Read in full | Own test run    | Result                                                                         |
| --------------------------------- | ------------ | --------------- | ------------------------------------------------------------------------------ |
| `q1_versions`                     | Yes          | Yes, indirectly | Correct midpoint and version grouping (§6.2).                                  |
| `q1_count_reason`                 | Yes          | Yes, indirectly | Implements the structural qualification requirements.                          |
| `q1_speeds`                       | Yes          | Yes, indirectly | Correct within-developer centred slope formula.                                |
| `q1_curve`                        | Yes          | Yes, indirectly | Correct profiled least-squares criterion on tested ordinary data.              |
| `q1_fit`                          | Yes          | Yes             | Recovered the known acceleration.                                              |
| `q1_fits`                         | Yes          | Yes, indirectly | Correct normalisation on tested data.                                          |
| `run_q1`                          | Yes          | Yes             | Supported at known g = 0.2; invariant to reversed rows.                        |
| `parse_date`                      | Yes          | No              | Strict calendar-date validation.                                               |
| `check_dates`                     | Yes          | No              | Checks date fields before filtering.                                           |
| `read_csv`                        | Yes          | No              | Rejects excess CSV fields.                                                     |
| `developer_roots`                 | Yes          | No              | Parent mapping and separator validation.                                       |
| `link_fit`                        | Yes          | No              | Correct centred offset-link diagnostic in ordinary arithmetic.                 |
| `version_order`                   | Yes          | No              | Rejects duplicate versions and order numbers.                                  |
| `capability_ln`                   | Yes          | No              | Validates finite positive ECI conversion factor.                               |
| `prepare_capability`              | Yes          | No              | Newest-version selection, consecutive linking and inclusion logging inspected. |
| `prepare_measurements`            | Yes          | No              | Correct grouping key for distinguishing S/K periods.                           |
| `manifest_files`                  | Yes          | No              | Manifest enumeration not independently tested.                                 |
| Bridge period test                | Yes          | No              | The test and its criteria were inspected, but not independently executed.      |
| Bridge results and interpretation | Yes          | No              | Inference requires qualification.                                              |
| `check_outcome_path`              | Yes          | Yes             | Baseline PASS verified; bypass testing undertaken.                             |
| `q1_remove_drift`                 | Yes          | Yes, indirectly | Implements shared version-specific error removal.                              |
| `q1_drift`                        | Yes          | Yes             | Produced all four registered scenarios.                                        |
| `middle`                          | Yes          | Yes, indirectly | Potential incompatibility with CSV input.                                      |
| `industry_speed`                  | Yes          | Yes, indirectly | Minimum sample-size requirement needs verification.                            |
| `descriptive`                     | Yes          | Yes             | Boundary-record representation problem identified.                             |
| `report_descriptive`              | Yes          | No              | Registered tables present.                                                     |
| `generations`                     | Yes          | No              | Correct highest-value convention for tied starting dates.                      |
| `level_form`                      | Yes          | No              | Gate now counts developers before splitting versions.                          |
| `per_developer_table`             | Yes          | No              | Descriptive reporting inspected, not independently validated.                  |
| `q1_label`                        | Yes          | No              | Adds the registered assumption.                                                |
| `analyse`                         | Yes          | No              | Includes drift and descriptive reports.                                        |
| `report`                          | No           | No              | Not fully audited.                                                             |
| `main`                            | Yes          | No              | Prints conditional outcome labels and the H1 reading.                          |

Here, “indirectly” means that the function was exercised by my own synthetic end-to-end Q1 or descriptive test, rather than by a separate function-level test. It does not imply exhaustive edge-case coverage.

## **Defects**

### **1. The outcome-path checker can return PASS after reversing Q1's decision**

- **Location:** `04-analysis/tests/check_outcome_path.py`, `parts`, `reach`.
- **Severity:** Major.
- **Can change H1 or Q1:** Yes. Q1 outcome reversal reproduced.

**Input:** Append this single executable statement to `confirmatory.py`:

```python
globals().update(decide_q1=lambda *args: "contradicted")
```

**Observed result:**

| Test                        | Result       |
| --------------------------- | ------------ |
| Original Q1 outcome         | supported    |
| Modified Q1 outcome         | contradicted |
| Checker before modification | PASS         |
| Checker after modification  | PASS         |

The synthetic data were three developers with six frontier releases each and a known acceleration of 0.2.

**Required behaviour:** The checker claims to detect changes to the code deciding H1 or Q1. Section 6.3 requires support when the lower interval bound exceeds 0.105.

**Cause:** `parts` collects function definitions and assignments but ignores executable expression statements.

**Suggested fix:** Compare the complete module AST, including imports and executable statements. Explicitly review permitted differences outside the outcome path rather than silently ignoring them.

The original source file was restored after the test.

### **2. The descriptive report silently discards S measurements when reading frozen CSV data**

- **Location:** `confirmatory.py`, `load_processed`, `descriptive`, approximately line 948.
- **Severity:** Major.
- **Can change H1 or Q1:** No; changes the mandatory descriptive report.

**Shortest reproducer:**

```python
descriptive([], [
    dict(boundary="1", s="0.2")
])["s"][0]
```

**Observed result:**

```python
dict(boundary=1, n=0, median=None,
     lowest=None, highest=None)
```

**Required result:**

```python
dict(boundary=1, n=1, median=0.2,
     lowest=0.2, highest=0.2)
```

Section 4.1 requires the number of developers with usable S measurements and their median and range.

`load_processed` leaves boundary records as CSV strings. `descriptive` compares the boundary against an integer, so no records match. Converting only the boundary to an integer causes a second problem: `middle` cannot calculate the median of string-valued measurements. I reproduced that exception too.

The existing `test_descriptive_report` supplies integer boundaries and numeric S values directly, bypassing this problem.

**Suggested fix:** Use `boundary_table` to normalise the boundary records before calculating the descriptive statistics. Test using actual CSV-loaded representations, including empty cells.

### **3. Industry speed is reported from fewer than three models**

- **Location:** `confirmatory.py`, `industry_speed`.
- **Severity:** Minor.
- **Can change H1 or Q1:** No.

**Shortest reproducer:**

```python
industry_speed([
    [(0.1, 0, "v"),
     (0.5, math.log(2), "v")]
])
```

**Observed result:**

```python
dict(speed=2.4999999999999996,
     models=2, developers=1)
```

**Required result:** No speed estimate.

Section 4.1 specifies that a speed is calculated from at least three models and describes industry speed as one such slope for all developers together.

The implementation requires only two distinct release dates and a positive denominator.

**Suggested fix:** Enforce the registered minimum of three models for the industry calculation. Clarify whether the pooled regression also requires positive residual degrees of freedom.

## **Not reproduced**

### **Q1 numerical behaviour**

The redesigned Q1 fit passed my ordinary synthetic acceleration test, including reversed row order and a large positive rescaling of the capability figures.

I did not complete tests covering:

- Nearly zero positive version speeds and floating-point overflow.
- Mixed-version fits with conflicting curvature.
- Exact 0.75-year eligibility boundaries and tied release dates.
- The distinction between primary Q1 qualification and the equal-scale sensitivity analysis.

These are untested cases, not established defects.

### **Preparation changes**

Additional independent tests were completed after the coverage table above:

| Function          | Own test                                       | Observed result                           |
| ----------------- | ---------------------------------------------- | ----------------------------------------- |
| `parse_date`      | Compact date, valid leap day, invalid leap day | Correct rejection or acceptance           |
| `developer_roots` | Developer identifier containing `\\|`          | Correctly rejected                        |
| `link_fit`        | Five identical old values                      | Offset retained; slope diagnostic empty   |
| `link_fit`        | Nearly identical old values                    | Completed without singular-matrix failure |
| `version_order`   | Two versions with identical order              | Correctly rejected                        |
| `capability_ln`   | Zero, negative, NaN and infinite calibration   | Correctly rejected                        |
| `capability_ln`   | Missing calibration                            | Returned uncalibrated ECI                 |

I did not complete independent integrated tests of capability preparation or measurement preparation. Consequently, I cannot certify the changes concerning missing versions, contradictory records, period grouping or inclusion logging.

### **Bridge H1 periods**

The bridge program implements the four comparisons specified in `BRIDGE_H1_PERIODS.md`:

| Criterion                                | Implementation inspection                                       |
| ---------------------------------------- | --------------------------------------------------------------- |
| Clean data unchanged                     | Compares current and reverted preparation                       |
| Other periods excluded                   | Compares boundaries, H1 results and exclusion identifiers       |
| Genuine revisions unchanged              | Compares current and reverted preparation                       |
| Positive control detects original defect | Checks whether the unwanted figure displaces the correct figure |

The corrected identifier prefix `"00"` addresses the first run's documented ordering mistake.

However, there are limitations I did not independently test:

- Criterion 3 checks agreement between two implementations. Agreement alone cannot establish that both select the correct revision.
- Criterion 4 detects differences in boundary records, rather than explicitly checking that the expected boundary records were lost.
- The reported comparisons add one competing figure to every measurement. They do not cover multiple competing revisions, contradictory period records or isolated contamination.
- The criterion for reaching the regression uses the absence of `"gate"` in the reason string. This is not an explicit check that a regression estimate exists.

**Reading of the results:** The recorded zero differences support equivalence for the tested synthetic cases. The statement that H1's grid therefore applies to data with such extra figures generally is stronger than the finite test establishes. The statement that the old defect could only take figures away should likewise be restricted to the tested construction.

I have not rerun the bridge or reproduced a counterexample to its conclusions. These observations are therefore not classified as defects.

## **Own tests**

The following are the principal independent tests I executed. They do not depend on the project's existing test fixtures.

**Q1 known acceleration, row order and rescaling:**

```python
import sys
import math

sys.path.insert(0, "04-analysis")
import confirmatory as c

pts = [
    (t, math.expm1(.2 * (t - 2.5)) / .2, "v")
    for t in [.1, .5, 1, 2, 3, 5]
]

cap = [
    dict(t=t, ln_c=y, suite_version=v,
         developer_id=d, frontier=1, eligible=1)
    for d in "abc" for t, y, v in pts
]

r = c.run_q1(cap)
print(r["outcome"], r["estimate"])
print(c.run_q1(cap[::-1]) == r)

print(c.run_q1([
    dict(o, ln_c=o["ln_c"] * 1e200)
    for o in cap
])["outcome"])

print(c.q1_drift(cap, r))
```

Observed:

```plaintext
supported 0.20000699265593935
True
supported
```

The drift calculation returned four scenarios. For the speeding-up, overstating benchmark error, the first changed outcome occurred at a share of 31%, becoming contradicted.

**Preparation edge cases:**

```python
p = c.prep

for s in ("20280202", "2028-02-29", "2027-02-29"):
    try:
        print(p.parse_date(s))
    except p.SchemaError:
        print("rejected", s)

for k in (0, -1, "nan", "inf", None):
    try:
        print(p.capability_ln(
            dict(record_id="x", index_value="1"),
            "secondary",
            dict(secondary_points_per_doubling=k)
        ))
    except p.SchemaError:
        print("rejected", k)

print(p.link_fit([1]*5, [2]*5))

print(p.link_fit(
    [1+i*1e-14 for i in range(5)],
    [2+i*1e-14 for i in range(5)]
))

try:
    p.version_order([
        dict(series="primary", suite_version=v,
             order="1") for v in "ab"
    ], "primary")
except p.SchemaError:
    print("duplicate order rejected")

try:
    p.developer_roots([
        dict(developer_id="a|b", parent_id="")
    ], [])
except p.SchemaError:
    print("separator rejected")
```

**Descriptive report:**

```python
print(c.descriptive([], [
    dict(boundary="1", s="0.2")
])["s"][0])

print(c.industry_speed([
    [(0.1, 0, "v"),
     (0.5, math.log(2), "v")]
]))
```

Both reproduced the defects reported above.

**Outcome-path mutation test:**

```bash
cp 04-analysis/confirmatory.py /tmp/conf-original

printf '\nglobals().update(decide_q1=lambda *args: "contradicted")\n' \
  >> 04-analysis/confirmatory.py

python 04-analysis/tests/check_outcome_path.py

# Rerun the synthetic Q1 test above.

cp /tmp/conf-original 04-analysis/confirmatory.py
git status --short
```

The checker returned PASS while Q1 returned contradicted. The working tree was clean after restoration.

## **Completion**

**partial** — Three defects reproduced; missing comprehensive Q1 boundary and mixed-version tests, independent tests of `check_dates`, `read_csv`, `prepare_capability`, `prepare_measurements`, `manifest_files`, bridge execution and adversarial tests, and complete testing of `generations`, `level_form`, `per_developer_table`, `report_descriptive`, `analyse`, `report` and `main`. I also did not finish the line-by-line comparison against every requested registration and schema section. This audit should not be treated as clearance of Part H.
