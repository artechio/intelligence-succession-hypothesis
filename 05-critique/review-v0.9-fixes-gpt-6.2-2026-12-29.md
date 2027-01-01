# Check of the fixes after the review of 2026-12-29, GPT-6.2 (verbatim)

**Provenance.** One temporary, unpersonalized ChatGPT chat, 2026-12-29, GPT-6.2, thinking effort Medium. ChatGPT reports "Worked for 3m 9s". The author (Claude Opus 5.6) ran it at the observer's direction ("Run the check"); the observer should run the critic (deviation).
- **What was sent:** the prompt of the [brief](REVIEW_BRIEF_v0.9_FIXES.md) at commit `d59d6dede11756c7c6529f8fdca670ca468ef4c8`, filled in (3,999 characters). *Deviation:* the browser turned its line breaks into spaces; nothing else differs (SHA-256 of the text as sent `bb39da6c751e5224d94448801512bbc61d4d5b51fa9fcdc7352940805040a036`). Nothing else was sent.
- **Attached:** `ish-fixes-d59d6dede117.zip`, 1,547,257 bytes, SHA-256 `fd95a29e6ce114a11c12ac3169fbae951900623b9775debe24164f35de692513`: the repository's files at that commit and the difference from commit `f5bc046`.
- **What is below:** the Markdown that ChatGPT's "Copy" button gives for the answer, unedited except that line ends are LF: 28,508 characters, SHA-256 `d4f3d5bd9fb44e783d71b38d3faf7ba105e8219ff56be488f3293f2e77d48d2e`. It covers everything after the first line "---", without the blank line that follows it and without the final newline. In T2 the answer showed a chart; the copy holds only its numbers, without the layout.

---

## **Critic identity**

| Field               | Details                                    |
| ------------------- | ------------------------------------------ |
| Model               | GPT-6.2                                    |
| Vendor              | OpenAI                                     |
| Date                | 2026-12-29                                 |
| Commit under review | `d59d6dede11756c7c6529f8fdca670ca468ef4c8` |
| SHA-256             | Exact match                                |
| Archive extraction  | Successful                                 |
| Code execution      | Available; NumPy 2.3.5, SciPy 1.17.0       |
| External sources    | None used                                  |

The archive's integrity is verified. Its commit identity and the historical order of the commits cannot independently be authenticated from an archive without repository history.

## **Verdict**

**Major changes before the lock.**

Most earlier findings have received substantive corrections, and all 48 archived rule tests pass. However, I reproduced a failure in which a successful freeze is followed by a crash in the secondary analysis, and the large-error test needs a more qualified interpretation before it can justify retaining combined-suite horizons.

## **Earlier findings**

### **Rules and code**

| Finding                           | Status          | Reason                                                                                                                                                         |
| --------------------------------- | --------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| R1 — Index continuity             | Partly resolved | Publisher-based criteria are now fixed, but a material change in the measured construct can still count as continuity without an explicit publisher statement. |
| R2 — Coverage and edition dates   | Resolved        | Both coverage denominators, date boundaries and snapshot tie-breaking are specified.                                                                           |
| R3 — Developer and model identity | Resolved        | Attribution, ownership and canonical identifiers are now governed by explicit rules.                                                                           |
| R4 — Bend endpoint interpretation | Partly resolved | The endpoint limitation is acknowledged, but the uncertainty of the fitted slope used as the denominator remains insufficiently addressed.                     |
| R5 — Calibration extrapolation    | Resolved        | The report provides the calibration range, counts outside it and methodological qualifications.                                                                |
| R6 — Combined-suite identity      | Partly resolved | Version criteria and chronological ordering are specified, but undocumented changes and mandatory version metadata remain problematic.                         |
| R7 — Combined-suite uncertainty   | Partly resolved | Warnings, sensitivity analysis and simulations are added, but the simulations leave important questions about conditional error rates.                         |
| R8 — Observer approval            | Resolved        | The intervention log records explicit approval replacing the earlier inferred approval.                                                                        |
| R9 — Confusion with primary Q1    | Resolved        | Index-specific outcome labels and non-confirmatory headings are implemented.                                                                                   |
| R10 — Feasibility estimates       | Resolved        | The earlier ten-developer scenario is qualified rather than treated as representative of present coverage.                                                     |
| C1 — Infinite straightened values | Resolved        | The original infinite-result case is now explicitly rejected.                                                                                                  |
| C2 — Calculation before month 36  | Resolved        | `index_analysis` returns before calculating Q1 when no qualifying edition is available.                                                                        |
| C3 — Separated bend qualification | Resolved        | The classification and endpoint assessment appear in the same row.                                                                                             |

### **Wording**

The dated corrections at the top of the historical documents are an acceptable way to preserve the original decision record, provided those corrections always accompany it.

| Finding                          | Status   | Reason                                                                               |
| -------------------------------- | -------- | ------------------------------------------------------------------------------------ |
| W1 — Bend-proof and safe answers | Resolved | The correction explicitly limits the claim to two tested transformations.            |
| W2 — Conditional reliability     | Resolved | Conditional wrong-decision counts and insufficient-decision cells are now disclosed. |
| W3 — Calculation works           | Resolved | The claim is restricted to the 58 tested independent-error scenarios.                |
| W4 — More data make things worse | Resolved | The statement is restricted to uncorrected scale misspecification.                   |
| W5 — Simulations unnecessary     | Resolved | The correction distinguishes predicting a direction from estimating its frequency.   |
| W6 — Fourteen times more models  | Resolved | The assumptions behind the rough estimate are stated.                                |
| W7 — Rounded zero                | Resolved | Approximately 0.04% is distinguished from literal zero.                              |
| W8 — Rejected redesign           | Resolved | The rejection is expressly limited to the tested design.                             |

### **Earlier items under “Not reproduced”**

| Finding                       | Status              | Reason                                                                                              |
| ----------------------------- | ------------------- | --------------------------------------------------------------------------------------------------- |
| Same-day first values         | Partly resolved     | Record-ID ordering is deterministic but need not represent actual publication order.                |
| Joint developers              | Resolved            | Canonical attribution is now required by the collection rules.                                      |
| Missing model records         | Partly resolved     | Missing metadata are disclosed but can still inflate measured coverage.                             |
| Edition-comparison population | Resolved            | First-published comparisons are restricted to models in the selected edition.                       |
| Bend calibration              | Partly resolved     | Uncertainty limitations are clearer, but malformed calibration parameters can still crash analysis. |
| ECI stopping                  | Partly resolved     | Edition selection observes the date limit, but some reported metadata are not similarly restricted. |
| Primary execution failure     | Partly resolved     | The original malformed-edition case is fixed, but another post-freeze failure is reproduced below.  |
| Interior bends                | Resolved as a claim | The rules no longer imply that endpoint agreement establishes interior agreement.                   |
| Redesign simulation parity    | Not resolved        | Independent reproduction of the rejected redesign's simulations remains outstanding.                |

## **Rules**

**S1 — Incomplete identification of combined versions**

Place: §3.1, “What makes a version.” Severity: major.

- **Case:** METR changes task selection or weighting without announcing it explicitly.
- **Why it matters:** Treating the measurements as one version could turn a measurement discontinuity into apparent acceleration.
- **Suggested wording:** “Version classification follows the available publisher documentation. If continuity cannot be established, the uncertainty is recorded and independently reviewed before the figures enter the analysis.”

**S2 — Missing combined-suite classifications**

Place: §3.1, §6.5 analysis 13, SCHEMA §2.4. Severity: major.

- **Case:** A version is entered with an empty `combined` field.
- **Why it matters:** The software treats it like a non-combined version, potentially defeating both the warning and sensitivity analysis.
- **Suggested wording:** “Every primary version must have an explicit classification of 0 or 1. An unknown classification blocks the freeze. Combined versions require the supporting publisher documentation.”

**S3 — ECI continuity when documentation is ambiguous**

Place: §4.2, “When the index has ended.” Severity: major.

- **Case:** Epoch retains the index name but changes its measured construct without expressly declaring a replacement.
- **Why it matters:** Coverage does not establish measurement continuity.
- **Suggested wording:** “An unresolved change in the measured construct must be recorded and reviewed independently of the resulting growth estimates before the new edition is accepted.”

**S4 — The bend interval remains conditional**

Place: §4.2, item 2 and its qualification. Severity: minor.

- **Case:** The estimated quadratic coefficient is uncertain, and the estimated central slope is also uncertain.
- **Why it matters:** Dividing the quadratic coefficient's confidence limits by the estimated slope does not generally produce a 95% confidence interval for their ratio.
- **Suggested wording:** “The endpoint parameters use the quadratic coefficient's 95% interval conditional on the fitted central slope. They are sensitivity parameters, not a fully propagated confidence interval for the bend.”

**S5 — Missing records can determine the selected edition**

Place: §4.2 coverage rule; SCHEMA §2.7. Severity: major.

- **Case:** Only 80 of 100 frontier models have their associated capability records entered.
- **Why it matters:** An edition containing those 80 can appear to have complete coverage, and the completeness of data entry can determine which edition is selected.
- **Suggested wording:** “Every edition model belonging to a listed developer must have a resolved eligibility status before edition selection. Unresolved records block the freeze rather than reducing the denominator.”

**S6 — Sensitivity analysis 13 does not reverse cohort selection**

Place: §3.1 and §6.5. Severity: minor.

- **Case:** An organisation qualifies for the locked cohort solely through a combined-suite figure before L.
- **Why it matters:** Removing combined-suite figures after L does not remove that organisation from the cohort.
- **Suggested wording:** “Sensitivity analysis 13 retains the locked cohort, including developers whose original eligibility depended on combined-suite figures. It tests exclusion of measurements, not reversal of the cohort-selection rule.”

I recommend retaining the fixed cohort; recalculating it would answer a different question.

**S7 — Warning terminology**

Place: §7.3 and known limit 19. Severity: major.

- **Case:** A reader interprets “wrong decisions stayed at or below 2.6%” as meaning a reported decision has at least 97.4% reliability.
- **Why it matters:** That interpretation is incompatible with the much larger observed conditional error rates.
- **Suggested wording:** “Across the specified development simulations, wrong decisions occurred in at most 2.575% of all runs. Among runs producing decisions, the proportion wrong was substantially higher. Neither figure estimates the probability that this study's eventual decision is wrong.”

## **Code defects**

The following findings were reproduced by executing the archived code. I distinguish defects in computation from defects in validation and reporting.

### **D1 — Successful freeze followed by an analysis crash**

Location: `prepare.py:main`, `confirmatory.py:straighten`.

Severity: **major**. Primary impact: prevents publication of H1 and Q1 results, without changing their calculated classifications.

- **Input:** A valid synthetic ECI dataset with `secondary_bend["slope"] = 0` in `study.json`.
- **Result:** The preparation CLI exits successfully, writes the manifest and prints its SHA-256. The confirmatory CLI accepts that manifest but exits with `ZeroDivisionError`.
- **Required result:** Malformed secondary calibration data must be detected before the freeze.
- **Suggested fix:** Validate all bend parameters, including required fields, finite values, positive slope and ordered endpoints, before writing the manifest. Execute the complete analysis as a pre-freeze validation step.

This establishes that the earlier freeze-isolation problem is not completely resolved.

### **D2 — Empty combined-suite classification silently accepted**

Location: `prepare.py:combined_versions`.

Severity: **major**. Primary impact: no direct change to the primary calculation, but defeats its mandatory qualification.

- **Input:** One primary model on version `both`, with a corresponding version row containing `combined=""`.
- **Result:** `combined_versions` returns `([], [])`. Analysis 13 excludes nothing, and no uncertainty warning appears.
- **Required result:** SCHEMA specifies either 0 or 1 for the primary classification.
- **Suggested fix:** Reject empty classifications and require an explicit row for every primary version.

The archived tests explicitly expect the problematic behaviour. They establish consistency with the implementation, not with the stated schema.

### **D3 — Warning claims that excluded measurements were used**

Location: `confirmatory.py:analyse`, `report`.

Severity: minor. Primary impact: reporting only.

- **Input:** One combined-suite model released the day before L, with no eligible primary observations.
- **Result:** The report prints “These results use METR's horizons on combined suites.”
- **Required result:** Such a statement must distinguish figures present in the records from figures actually used by H1 or Q1.
- **Suggested fix:** Track combined-suite observations entering each primary calculation separately from combined-suite versions present in the raw files.

A conservative warning whenever combined figures are recorded is acceptable, but it must describe that condition accurately.

### **Other code findings**

| Function             | Assessment                                                                                      |
| -------------------- | ----------------------------------------------------------------------------------------------- |
| `without_versions`   | Preserves raw metadata while excluding designated measurements.                                 |
| `prepare_capability` | Retains the earlier records' designation and date information when excluding combined versions. |
| `prepare_index`      | Implements the two coverage denominators and selected-edition model population.                 |
| `bend`               | Calculates the stated local quadratic curvature, conditional on the fitted slope.               |
| `index_label`        | Separates ECI classifications from primary decisions.                                           |
| `straighten`         | Original infinity defect corrected; calibration validation remains insufficient.                |
| `index_analysis`     | Corrects early-edition computation and first-value population mismatch.                         |
| `report_index`       | Correctly places the endpoint check alongside the index classification.                         |
| `analyse`            | Preserves primary result isolation in the tested case.                                          |
| `report`             | Includes analysis 13 and the warning, subject to D2 and D3.                                     |
| `prepare.main`       | Improved validation, but does not establish that the complete subsequent analysis will succeed. |

**Primary isolation test:** I constructed three developers with sufficiently accelerating primary capability trajectories and added the independent ECI dataset.

| Result             | ECI present      | ECI removed      |
| ------------------ | ---------------- | ---------------- |
| H1                 | Not identifiable | Not identifiable |
| Q1                 | Supported        | Supported        |
| Complete H1 object | Identical        | Identical        |
| Complete Q1 object | Identical        | Identical        |

I did not reproduce a change in a successfully calculated primary outcome caused by the new secondary analysis. D1 nevertheless prevents the primary results from being written.

## **Test with large errors**

### **T1 — Main numerical results reproduced**

I independently aggregated `dev_large_error.json` and recalculated the pass limits using the archived binomial pass rule.

| Quantity                                     | Recomputed |
| -------------------------------------------- | ---------- |
| Simulation cells                             | 137        |
| Runs per cell                                | 4,000      |
| Total stored runs                            | 548,000    |
| Rates assessed by the results document       | 452        |
| Rates exceeding their limits                 | 6          |
| Constant-error cells exceeding limits        | 2          |
| Growing-error cells exceeding limits         | 4          |
| Maximum wrong decision rate, one direction   | 2.350%     |
| Maximum wrong decision rate, both directions | 2.575%     |
| Maximum false H1 support, all runs           | 1.750%     |

The six excesses are all upper-side interval misses, as reported.

| Developers and versions | True growth | Error        | Rate   | Limit  |
| ----------------------- | ----------- | ------------ | ------ | ------ |
| 10, changing            | Near zero   | 1.4          | 3.764% | 3.466% |
| 10, changing            | Threshold   | 2.1          | 3.661% | 3.570% |
| 10, one version         | Threshold   | Growing skew | 3.975% | 3.300% |
| 10, changing            | Near zero   | Growing      | 3.925% | 3.377% |
| 10, changing            | Threshold   | Growing      | 3.608% | 3.320% |
| 10, changing            | 0.2         | Growing skew | 3.467% | 3.291% |

The published numbers are correctly rounded.

### **T2 — Conditional wrong-decision rates reproduced**

These figures pool the near-zero and 0.2 growth scenarios, excluding the threshold scenarios.

### **Wrong decisions among decisions given**

Q1 with changing benchmark versions

3 developers

10 developers

Grid errors

18.9%

5.3%

0.6

34.7%

18.9%

1.4

40.0%

40.0%

2.1

40.9%

44.4%

Skew

40.4%

34.0%

Newest 1.4

20.9%

7.5%

Newest skew

19.1%

7.8%

Growing

32.1%

29.3%

Growing skew

29.4%

20.3%

Recomputed from stored simulation counts, not from a new simulation run.

The main results table agrees with my recomputation. For newest-version errors, the published table pools the two error shapes; the chart separates them.

The reported 41% wrong for three developers with error 2.1 is indeed 9 wrong decisions out of only 22. Its sampling uncertainty is substantial.

I also reproduced the range of 71.6–98.45% of runs without an estimate for three developers, changing versions and the largest constant errors.

### **T3 — H1's conditional rate was omitted**

Severity: major omission in the evaluation, although the stored numbers are sufficient to repair it.

The H1 lock grid assesses false support both across all runs and among identifiable runs. The large-error program assesses the former.

I independently calculated the latter for all 32 H1 cells:

- Maximum conditional false-support rate: 33/1,307 = **2.525%**.
- Its corresponding pass limit: 51/1,307 = 3.902%.
- No additional H1 cell exceeds its conditional limit.

Thus this omission does **not** reverse the recommendation on the stored data. Nevertheless, the rate should be included, and the total should become 484 assessed rates rather than 452.

The program also does not calculate H1's interval misses: its corresponding count fields are set to zero. Those zeros must not be interpreted as measured coverage performance.

### **T4 — Error distribution does not follow directly from the METR interval**

The asymmetric error model uses a split distribution, giving a higher probability to errors in which truth exceeds the reported figure.

This creates a nonzero mean error as well as asymmetry. The original METR confidence interval does not establish either that sampling distribution or its mean.

The plan acknowledges that the actual error shape is unknown. That qualification is important and should remain prominent.

Suggested wording:

> “The skewed scenarios use one assumed asymmetric and negatively biased measurement-error distribution inspired by the reported interval. The interval does not establish that METR's estimates follow this distribution.”

The symmetric-error implementation correctly adds noise in quadrature to the existing measurement error. The growing-error implementation increases it over study time. The newest-version implementation identifies the final version separately for each simulated industry.

### **T5 — Recommendation under the written plan**

**The recommendation follows from the numerical interpretation used in the results document.**

Two constant-error cells exceed their limits, neither by one percentage point. Requiring three excess cells to reverse the recommendation therefore does not trigger reversal.

However, the plan uses the phrase “narrow single excesses,” while the results allow two such excesses. The intended numerical threshold can be inferred from rule 2, but the wording should have been exhaustive before execution.

The defensible conclusion is:

> “The simulated outcomes did not trigger the prespecified numerical rejection criterion. This does not establish satisfactory error control or decision reliability under METR's actual measurement uncertainty.”

The latter distinction is more important than whether the two narrow excesses are statistically meaningful.

### **T6 — Strength of the conclusions**

The results document is generally careful, particularly in its final paragraph. Three qualifications should be strengthened:

- The 34–44% conditional error range refers to specified scenarios, not a general property of combined-suite measurements.
- The estimates come from mixtures of two chosen growth scenarios; a different mixture can produce a different conditional wrong-decision proportion.
- The large-error exercise is not a replacement for a lock grid, nor evidence that its original error-control claims extend to these measurements.

Known limit 19 is therefore justified, but its numerical statements should explicitly retain their simulation-specific scope.

## **Not reproduced**

These are remaining suspicions or incomplete checks, not additional established code defects.

- **Interior bends:** I have not established whether an interior transformation can reverse an otherwise agreeing pair of endpoints. The revised wording appropriately avoids that guarantee.
- **Calibration stability:** Near-collinear calibration horizons and uncertainty in the fitted slope remain insufficiently tested.
- **Stopping date:** Adding a capability record for a method at L + 67 months made that method appear in `prepare_index()["methods"]`. I reproduced this reporting behaviour, but the intended scope of “methods in the records” is not precise enough to classify it as a code defect.
- **Missing edition metadata:** The rules intentionally permit incomplete coverage denominators. A one-record edition produced coverage of 1/1 while 53 other eligible capability records were absent from the edition. This illustrates the denominator's restricted meaning rather than an implementation error.
- **Other post-freeze failures:** Preparation still does not exercise every sensitivity-analysis and reporting branch. Further failures may be possible.
- **Identifiable H1 isolation:** My independent primary-isolation test had an identifiable Q1 but not an identifiable H1.
- **Simulation parity:** I did not independently repeat the five original grid blocks or regenerate the complete large-error simulation.

## **Own tests**

The following are condensed versions of the independent tests actually executed. They reuse fixture builders from the archive, but introduce new input combinations.

Run from `ish/`.

### **1. CSV and CLI freeze failure**

```python
import sys
import json
import tempfile
import subprocess

sys.path.insert(0, "04-analysis/tests")
from test_rules import *

r = index_raw()
r["study"]["secondary_bend"]["slope"] = 0

with tempfile.TemporaryDirectory() as d:
    p = Path(d)
    (p / "raw").mkdir()
    (p / "raw/study.json").write_text(
        json.dumps(r["study"])
    )

    for k in prep.COLUMNS:
        prep.write_csv(
            p / "raw" / prep.RAW_FILES[k],
            prep.COLUMNS[k], r.get(k, [])
        )

    a = subprocess.run([
        sys.executable,
        "03-data/scripts/prepare.py",
        "--data", d, "--freeze"
    ])

    b = subprocess.run([
        sys.executable,
        "04-analysis/confirmatory.py",
        "--data", d,
        "--out", d + "/out",
        "--approved-manifest",
        prep.manifest_digest(d)
    ])

    assert a.returncode == 0
    assert b.returncode == 1
```

Result: freeze succeeds; analysis fails with division by zero.

### **2. Blank classification and false warning**

```python
r = base_raw(("A",))
add_model(r, "A", "m",
          LOCK + timedelta(days=10),
          10, version="both")

r["suite_versions"] = [
    row("suite_versions", series="primary",
        suite_version="both", order=1,
        combined="")
]

assert prep.combined_versions(r) == ([], [])

p = prep.prepare(None, raw=r)
x = conf.analyse(
    p["capability"], p["boundaries"], raw=r
)

assert "**Warning: very uncertain figures" \
       not in conf.report(x, "")
```

In a second case, I used `combined=1` and released the model before L. The observation had `eligible=0`, but the warning claimed the results used it.

### **3. Primary result isolation**

```python
r = index_raw()
r["developers"] = [
    row("developers", developer_id=d, name=d)
    for d in "ABC"
]

for d in "ABC":
    for j in range(18):
        day = LOCK + timedelta(days=20 + 95*j)
        t = prep.study_time(day, B)
        value = math.exp(
            2*math.expm1(.3*t)/.3
            + .02*math.sin(j)
        )
        add_model(r, d, str(j), day,
                  value, version="old")

p = prep.prepare(None, raw=r)
a = conf.analyse(
    p["capability"], p["boundaries"], raw=r
)

r["index_editions"] = []
b = conf.analyse(
    p["capability"], p["boundaries"], raw=r
)

assert a["q1"]["outcome"] == "supported"
assert a["q1"] == b["q1"]
assert a["h1"] == b["h1"]
```

Result: both complete primary result objects remain identical.

### **4. Recalculate simulation pass limits**

```python
import json
import sys

sys.path.insert(0, "02-model/dev_metr")
import dev_large_error as d

j = json.load(open(
    "02-model/dev_metr/dev_large_error.json"
))

for name, x in j.items():
    n = sum(x[:4])
    est = sum(x[:3])

    if name.startswith("Q1"):
        rates = zip(x[4:], [n, n, est, est])
    else:
        rates = [(x[4], n), (x[4], est)]

    for k, den in rates:
        if k > d.ps.pass_count(den):
            print(name, k, den,
                  100*k/den,
                  100*d.ps.pass_count(den)/den)
```

Result: the same six excesses, with no additional conditional H1 excess.

### **Archived regression tests**

I also executed:

```bash
python 04-analysis/tests/test_rules.py
```

Result:

```plaintext
PASS (48 tests)
```

Passing those tests does not establish that malformed input cannot reach an approved manifest.

## **Completion**

**partial** — All four requested parts addressed; independent CSV/CLI tests and stored-count recalculations completed, but full simulation parity, numerical calibration stress testing, identifiable-H1 isolation and exhaustive post-freeze failure testing remain incomplete.
