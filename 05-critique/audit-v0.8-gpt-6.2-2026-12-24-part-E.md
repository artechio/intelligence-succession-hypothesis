# Code audit of v0.8, part E (verbatim)

**Provenance.**
- **Critic:** GPT-6.2 (OpenAI), as shown in the model picker, thinking effort Medium, in a ChatGPT **temporary, unpersonalized** chat, 2026-12-24. ChatGPT reports "Worked for 7m 21s".
- **Who ran it:** the author, in the browser pane, at the observer's direction ("Go ahead"; logs/human-interventions.md). Recorded deviation: the observer should run the critic.
- **What was sent:** one message, the prompt of [`AUDIT_BRIEF_v0.8.md`](AUDIT_BRIEF_v0.8.md) for part E, filled in with commit `3770c15a6ab6e81bb559055c5d19c00b83686617` and the archive `ish-3770c15a6ab6.bundle` (SHA-256 `0bbfcb7c73c01b6d9ceb40c1e60f90ec0779391dc40b4bdec4ac1196cb77d217`), which was attached. Prompt: 2,686 characters, SHA-256 `39b0bba6c0b0a19d3a7ed35ed8a77f98ceb8b14a4007b1b4772607e40fdeeb1c`, read back with ChatGPT's "Copy message" button.
- **Not included:** the answer links a download of its full test scripts; the link works only inside that chat and the scripts were not saved.
- **What is below:** the Markdown that ChatGPT's "Copy" button gives for the answer, unedited: 20,125 characters, SHA-256 of its UTF-8 text `8d623c082740d0d3a97f98e0f81bac4694965fb56cb3c7ee6f7e507a5ba952ae` (everything after the first line "---", without the blank line that follows it and without the final newline).

---

## **Critic identity**

| Field           | Verified value                             |
| --------------- | ------------------------------------------ |
| Model           | GPT-6.2                                    |
| Vendor          | OpenAI                                     |
| Date            | 2026-12-24                                 |
| Commit          | `3770c15a6ab6e81bb559055c5d19c00b83686617` |
| Archive SHA-256 | Matches exactly                            |
| Code executed   | Yes                                        |
| Scope           | Part E, lines 648–end of `confirmatory.py` |

The repository was successfully cloned and the specified commit checked out. The expected missing remote HEAD warning occurred.

I used only the supplied archive and locally generated synthetic inputs. I ran independent tests, including end-to-end execution of the command-line interface against synthetic frozen data. No tracked repository files were modified.

Environment: Python 3.13.5, NumPy 2.3.5, SciPy 1.17.0.

## **Coverage**

| Function / step        | Read in full | Own test run | Result                                                                                            |
| ---------------------- | ------------ | ------------ | ------------------------------------------------------------------------------------------------- |
| `level_form`           | Yes          | Yes          | Incorrect qualification gate under the registered developer-unit interpretation.                  |
| `per_unit`             | Yes          | Yes          | Correct regression and minimum-window requirement.                                                |
| `per_developer_slopes` | Yes          | Yes          | Correct pooled regression, signed coefficients and classical intervals.                           |
| `per_developer_table`  | Yes          | Yes          | Correct counts and source tags in tested cases; incorrect explanation of some non-estimable fits. |
| `analyse`              | Yes          | Yes          | All 12 numbered sensitivities dispatched; sensitivity 3 has a qualification problem.              |
| `fmt_interval`         | Yes          | Yes          | Correct formatting of tested estimates, intervals and unavailable values.                         |
| `report`               | Yes          | Yes          | Several registered reporting requirements are missing or incorrectly represented.                 |
| `main`                 | Yes          | Yes          | Manifest verification works; console reporting discrepancy.                                       |
| Main entry-point guard | Yes          | Yes          | Correct.                                                                                          |

### **Function-level comparison**

- `level_form`**&#x20;(§6.5.3):** Correctly excludes nonpositive growth and mixed-version windows, uses developer-version fixed effects, and applies the registered numerical solver. Its qualification gate is problematic (defect 1).
- `per_unit`**&#x20;(§6.5.5):** Correctly requires five windows for three coefficients and two residual degrees of freedom. Retains individual window observations.
- `per_developer_slopes`**&#x20;(§6.5.5):** Correct interaction regression with developer and window fixed effects. Independent least-squares calculations agreed with its estimates and interval endpoints to approximately \\(9\times10^{-15}\\).
- `per_developer_table`**&#x20;(§6.5.5):** Correctly distinguishes eligible windows from regression windows and counts source tags over distinct boundaries. One explanatory message is wrong.
- `analyse`**&#x20;(§6.1–6.5):** Keeps primary decisions separate from sensitivities and requests the bias analysis only for primary H1.
- `fmt_interval`**:** Correctly selects and formats the estimate and interval fields. The registration does not prescribe decimal precision.
- `report`**&#x20;(§6.1–6.5, 7.1, 7.3):** Primary outcomes, intervals, attribution-conditioned label, reliability qualification, S-cap denominator and generation interval formatting passed the tests. Reporting omissions remain.
- `main`**&#x20;(§5.3):** Rejects an incorrect approved digest and modified frozen data. Reports software-version differences without stopping execution, as required.

### **Sensitivity-analysis coverage**

| Registered sensitivity          | Execution verified | Assessment                             |
| ------------------------------- | ------------------ | -------------------------------------- |
| 1. Without window fixed effects | Yes                | Correct                                |
| 2. Adding Δln H                 | Yes                | Correct                                |
| 3. Level form                   | Yes                | Defect 1                               |
| 4. Leave-one-developer-out      | Yes                | Correct for qualifying developers      |
| 5. Separate developers          | Yes                | Calculation correct; report incomplete |
| 6a. Independent only            | Yes                | Correct                                |
| 6b. Independent and D-A         | Yes                | Correct                                |
| 7. Secondary series             | Yes                | Correct, including absent calibration  |
| 8. Lagged ΔZ                    | Yes                | Correct                                |
| 9. Revised figures              | Yes                | Correct                                |
| 9b. Revised secondary series    | Yes                | Correct                                |
| 10. Versions as units           | Yes                | Correct dispatch                       |
| 11. With entrants               | Yes                | Correct                                |
| 12. Equal-scale Q1              | Yes                | Calculated but omitted from Markdown   |

## **Defects**

### **1. Level-form sensitivity introduces an additional qualification restriction**

**Location:** `level_form`, lines 654–659.

**Severity:** Major.

**Can change H1 or Q1 outcome:** No primary outcome; can suppress sensitivity 3 entirely.

**Input:** Three developers, four positive-growth windows each, with each developer using version 1 for two windows and version 2 for two windows. Every window contains only one version.

I generated a full-rank regression with:

\\[ \ln r=0.5\bar C+0.3\bar Z+0.2\overline{\ln K}. \\]

**Actual result:**

```python
{
    "outcome": "not estimable",
    "reason": "gate after keeping r > 0 and single-version windows"
}
```

The independently constructed design has 12 observations, nine coefficients, rank nine, three residual degrees of freedom and a scaled condition number of 5.79. Its coefficients are exactly 0.5, 0.3 and 0.2 to numerical precision.

**Registered rule:** §6.5.3 changes the fixed effects to developer-version fixed effects. It does not explicitly change the developer qualification unit. Section 6.5.10, in contrast, explicitly changes units to developer-versions.

**Suggested fix:** Apply the qualification gate by developer after filtering the windows, then construct developer-version fixed effects. If the stricter per-version gate is intended, register it explicitly.

### **2. Sensitivity 12 is entirely absent from the Markdown report**

**Location:** `analyse`, line 800; `report`, lines 876–903.

**Severity:** Major.

**Can change H1 or Q1 outcome:** No; suppresses a registered robustness result.

**Shortest reproducer:**

```python
r = conf.analyse([], [])
print(r["sensitivity"]["12_equal_scale_q1"]["q1"]["outcome"])
print("equal scale" in conf.report(r, ""))
```

**Actual result:**

```plaintext
not identifiable
False
```

I also reproduced this with estimable synthetic frozen data:

| Calculation    | Estimated g |
| -------------- | ----------- |
| Primary Q1     | 0.000782    |
| Equal-scale Q1 | 0.055586    |

The second estimate is absent from the Markdown report, although present in JSON.

**Registered rule:** §§6.5.12 and 7.3 require the equal-scale result alongside primary Q1, explicitly conditional on the equal-scale assumption.

**Suggested fix:** Print its outcome, estimate, interval, non-identification reason where applicable, and assumption.

### **3. Sensitivity 5 does not descriptively list the windows in Markdown**

**Location:** `report`, lines 899–902.

**Severity:** Minor.

**Can change H1 or Q1 outcome:** No.

**Input:** One developer with one eligible window, having \\(r=1\\), ΔZ = 0.117783 and Δln K = 1.

**Actual result:**

```plaintext
- A: 1 windows; not estimable: needs at least 5 windows
```

The actual window values are retained in JSON but never printed in Markdown.

**Registered rule:** §6.5.5 explicitly requires the windows to be listed descriptively because separate developer regressions cannot be estimated with four windows.

**Suggested fix:** Print window number, growth slope, ΔZ and Δln K for every eligible window.

### **4. Q1's per-developer qualification without the version rule is omitted**

**Location:** `report`, lines 868–875.

**Severity:** Minor.

**Can change H1 or Q1 outcome:** No.

**Input:** Six observations on version 1 following a curve with \\(g=0.2\\), plus two observations on a short-lived version 2, at study times 3 and 3.1.

I ran two variants, changing the short version's capability values from increasing to decreasing.

| Quantity                       | Increasing | Decreasing |
| ------------------------------ | ---------- | ---------- |
| Qualifies without version rule | True       | False      |
| Qualifies with version rule    | True       | True       |
| Models dropped                 | 2          | 2          |

**Actual result:** Both produce the identical exclusion-report line:

```plaintext
A: 2 of 8 models dropped, 1 versions dropped;
observed release-span years, all versions 2.60,
kept versions 2.50
```

The aggregate list of developers losing qualification does not distinguish these cases either.

**Registered rule:** §6.2 requires reporting whether each developer would qualify without the version rule.

**Suggested fix:** Print `qualifies_without_version_rule` for every developer. The correct value already exists in JSON.

### **5. Incorrect reason given for non-estimable per-developer slopes**

**Location:** `per_developer_table`, lines 759–760.

**Severity:** Minor.

**Can change H1 or Q1 outcome:** No.

**Input:** Three developers with four eligible windows each. Developer A has constant ΔZ across its windows; the other developers have varying ΔZ and compute growth.

**Actual result:**

```plaintext
not estimable (too few windows for the pooled design)
```

Independent examination of the pooled design:

- Observations: 12.
- Coefficients: 10.
- Rank: 9.
- Scaled condition number: approximately \\(6.8\times10^{15}\\).

The primary H1 regression remains estimable, with β̂ = 2.016845.

The problem is collinearity, not too few windows.

**Registered rule:** §§6.1 and 6.5.5 require the numerical estimability restriction and an indication when the pooled design cannot be estimated.

**Suggested fix:** Return separate reasons for insufficient degrees of freedom, rank deficiency and excessive condition number.

### **6. Reported S-equivalent bias magnitude uses the wrong mean**

**Location:** `report`, lines 846–852. The underlying calculation originates at line 346, outside Part E.

**Severity:** Minor.

**Can change H1 or Q1 outcome:** No.

**Input:** Three developers, four windows each, varying boundary S measurements, producing primary H1 supported with β̂ = 2.016845.

**Actual result:**

```plaintext
about 4.62 points of S
```

**Independent calculation:**

| Quantity                             | Value     |
| ------------------------------------ | --------- |
| Tipping k                            | 12.932033 |
| SD of error in Z                     | 0.080512  |
| Code's S-equivalent                  | 4.618297  |
| S-equivalent using arithmetic mean S | 4.637487  |

**Registered rule:** §6.1 specifies multiplication by \\(1-\bar S\\), at the window's mean S.

The implementation instead uses:

\\[ e^{-\bar Z}=\sqrt{(1-S_0)(1-S_1)}. \\]

The ordinary arithmetic mean of the boundary S measurements requires:

\\[ 1-\bar S=\frac{(1-S_0)+(1-S_1)}{2}. \\]

These quantities differ whenever the boundary measurements differ.

**Suggested fix:** Calculate the registered arithmetic mean directly. The report's field selection is correct; its input quantity is not. I report this only as a reproduced discrepancy in Part E's output, not as a comprehensive audit of the upstream bias calculation.

### **7. H1 reading is absent from the primary console line**

**Location:** `main`, lines 963–965.

**Severity:** Minor.

**Can change H1 or Q1 outcome:** No.

**Input:** Synthetic frozen data producing H1 β̂ = −1.605644, interval [−1.658654, −1.552633], and inconclusive Q1.

**Actual console output:**

```plaintext
H1: inconclusive | Q1: inconclusive
H1 reading: negative association: ...
```

**Registered rule:** §7.1 explicitly requires the reading in the console line next to the outcome. Section 7.3 requires equal prominence and combination with Q1 in summaries.

**Suggested fix:** Include the reading in the primary console line. The Markdown headline already handles this correctly.

## **Not reproduced**

The following are ambiguities, limitations or additional observations, not classified as confirmed defects.

| Issue                                             | Assessment                                                                                                                                                                                                                         |
| ------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Level-form restriction φ ≥ 1                      | The code estimates φ−1 without a non-negativity constraint. I obtained −2 in a constructed test. The registration does not unambiguously specify constrained estimation.                                                           |
| Leave-one-out scope                               | Only qualifying H1 developers are removed in turn. Removing nonqualifying developers cannot change the primary estimate, but §6.5.4 says each developer.                                                                           |
| Developers with no eligible frontier observations | A developer with a designated frontier model excluded by a pre-lock announcement was absent from the per-developer table. Whether the table must include such developers needs clarification.                                      |
| Contradictory processed boundary rows             | Duplicating a boundary with contradictory S values produces last-row-wins behaviour. This is malformed processed input; I did not establish that valid preparation can produce it.                                                 |
| Bias-analysis diagnostic wording                  | The hard-coded diagnostic prints 0.35 for true β = 0.7, while the registered diagnostic includes medians 0.35–0.47. The printed number is real but incomplete.                                                                     |
| Bias tipping at non-estimability                  | The report describes a numerical lower-bound crossing. I did not establish whether an actual supported dataset could instead trigger the upstream non-estimability branch.                                                         |
| §7.3 synthesis                                    | The generated report presents both questions side by side but does not generate the full combined interpretation table's narrative. It is unclear whether this must be automatic or supplied in the subsequent research synthesis. |
| Optional stopping                                 | The CLI can be invoked repeatedly. Section 6.4 appears to impose a procedural restriction rather than require a software-enforced single invocation.                                                                               |

## **Own tests**

The complete test code actually executed, including the synthetic raw-data generator and end-to-end CLI tests, is available here:

Download the independent Part E test scripts

Representative tests follow.

### **Level-form qualification**

```python
rng = np.random.default_rng(42)
rows = []

for d in "ABC":
    for w in range(1, 5):
        x, z, k = rng.normal(size=3)
        rows.append(dict(
            dev=d, unit=d, w=w,
            versions=["1" if w <= 2 else "2"],
            r=math.exp(.5*x + .3*z + .2*k),
            cbar=x, zbar=z, kbar=k
        ))

print(conf.level_form(rows))
```

Result: not estimable, despite the independently verified full-rank design.

### **Missing sensitivity report**

```python
r = conf.analyse([], [])
assert "12_equal_scale_q1" in r["sensitivity"]

print("equal scale" in conf.report(r, ""))
```

Result: `False`.

### **Additional executed tests**

| Independent test                                    | Result                                      |
| --------------------------------------------------- | ------------------------------------------- |
| Releases exactly at yearly boundaries and study end | Passed tested cases                         |
| Same-day releases with different capability values  | Passed                                      |
| S exactly 0.95                                      | Retained correctly                          |
| Mixed missing-S/K and S-cap exclusions              | Correct counts and 25% cap share            |
| Reversed raw and processed row order                | Identical analysis results                  |
| Nonpositive growth in level form                    | Correctly excluded                          |
| Mixed-version windows in level form                 | Correctly excluded                          |
| NaN level-form design column                        | Correctly rejected                          |
| Extreme representable growth slopes                 | Correct estimate                            |
| Five-window separate-developer regression           | Correct coefficient                         |
| Same-time generation crossings                      | Correct zero interval and unavailable ratio |
| Actual revised primary and secondary figures        | Correct dispatch; changed estimates         |
| Uncalibrated secondary series                       | H1 skipped; Q1 executed                     |
| Adding an entrant                                   | Correct sensitivity execution               |
| Incorrect approved manifest digest                  | CLI refused, exit code 1                    |
| Modified frozen raw file                            | CLI refused, exit code 1                    |
| Correct approved digest                             | CLI succeeded, exit code 0                  |
| Different recorded NumPy version                    | Reported without blocking execution         |

**Completion:** All eight assigned functions and the entry-point guard were read in full and exercised. No Part E functions remain unfinished.

**Conclusion:** Seven reproduced defects, of which two are major and five minor. None demonstrated a change to the primary H1 or Q1 decision. The principal problems are an unregistered restriction on the level-form sensitivity and the omission of equal-scale Q1 from the Markdown report.

The archive contains no real approved study-data freeze, so the execution tests necessarily use synthetic freezes. I interpret the registered developer gate as unchanged unless explicitly overridden, mean S as the arithmetic mean, and the Markdown output as the human-readable report. The findings depend on those interpretations where identified; they do not constitute an audit of Parts A–D or F.
