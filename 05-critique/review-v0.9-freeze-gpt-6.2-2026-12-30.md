# Check of the freeze, GPT-6.2, 2026-12-30 (verbatim)

**Provenance.** One temporary, unpersonalized ChatGPT chat, 2026-12-30, GPT-6.2, thinking effort Medium. ChatGPT reports "Worked for 1m 55s". The author (Claude Opus 5.6) ran it at the observer's direction ("Run the check"); the observer should run the critic (deviation).
- **What was sent:** the prompt of the [brief](REVIEW_BRIEF_v0.9_FREEZE.md) at commit `c8fd713e57d0e67ba5e9f629efe27838da2fc579`, filled in (3,860 characters). *Deviation:* the browser turned its line breaks into spaces; nothing else differs (SHA-256 of the text as sent `463128c8b4efdbb44e92275d6893225618d261eb24d1116f319c0b12bc7f94be`). Nothing else was sent.
- **Attached:** `ish-freeze-c8fd713e57d0.zip`, 1,563,285 bytes, SHA-256 `0c24bde9ace2b1422354382b35a0d1a9607d5491ed2c2cbbacd4521ac444d0a7`: the repository's files at that commit and the difference from commit `d59d6de`.
- **What is below:** the Markdown that ChatGPT's "Copy" button gives for the answer, unedited except that line ends are LF: 15,941 characters, SHA-256 `ad9d0e4432b6e439dba5b544fd484149664691d10bbaf9aca516674a7124b5ca`. It covers everything after the first line "---", without the blank line that follows it and without the final newline.

---

## **Critic identity**

| Field               | Details                                        |
| ------------------- | ---------------------------------------------- |
| Model               | GPT-6.2                                        |
| Vendor              | OpenAI                                         |
| Date                | 2026-12-30                                     |
| Commit under review | `c8fd713e57d0e67ba5e9f629efe27838da2fc579`     |
| SHA-256             | Exact match                                    |
| Archive extraction  | Successful                                     |
| Code execution      | Available; NumPy and SciPy import successfully |
| External sources    | None used                                      |

The archive's integrity is verified. Its correspondence to the stated Git commit cannot independently be authenticated without repository history. All experimental changes are confined to temporary files.

## **Verdict**

**Minor changes.** The new trial run closes the previously demonstrated ordinary freeze-to-analysis failure path in the cases examined. However, documentation validation remains incomplete, and several procedural rules need clarification before locking; I did not reproduce a change to a primary H1 or Q1 outcome.

## **Code defects**

### **F1 — Combined-version documentation is not adequately validated**

- **Location:** `prepare.py`, `combined_versions`.
- **Severity:** minor.
- **Changes H1 or Q1 outcome:** not demonstrated.
- **Input:** One primary model, one registered combined version, `combined=1`, `notes=https://`.
- **Result:** Freeze succeeded, trial run succeeded, confirmatory analysis exited with status 0.
- **Required result:** SCHEMA §2.4 requires METR's words, link and date.
- **Cause:** The regular expression accepts a bare URL scheme.
- **Suggested fix:** Require structured documentation fields or explicitly designate documentation completeness as a manual freeze-review check. A URL prefix alone is not evidence.

**Fix before lock:** Clarify which requirements the software enforces and which the critic checks manually. Automated verification of the publisher's words is unnecessary.

### **F2 — Inconsistent ECI records pass the freeze**

- **Location:** `prepare_index`, `index_analysis`.
- **Severity:** major for the secondary report.
- **Changes primary H1 or Q1 outcome:** no.
- **Input:** One listed index developer, one eligible frontier model, its first recorded index value of 10, and a subsequent edition containing 20, without a corresponding revised capability record.
- **Result:** Both commands succeeded. Coverage was reported as 1/1 and median movement as 10 index points.
- **Required result:** SCHEMA §2.3 requires another capability record when a snapshot changes a model's value.
- **Suggested fix:** Check each edition value against the corresponding capability vintage, including method changes. Alternatively, document explicitly that reconciliation with the saved snapshots is a mandatory manual check.

The movement calculation is arithmetically correct for the supplied numbers. The reproduced defect is acceptance of inconsistent records, not an incorrect subtraction.

**Fix before lock:** Establish a reconciliation requirement. The secondary analysis's vintage comparison depends on it.

## **Rules**

### **G1 — The trigger for independent review remains discretionary**

**Place:** §3.1, “What makes a version” and “Unclear changes of a measure.”

**Severity:** major.

**Case:** A publisher describes a refreshed task collection without saying whether the collection used to calculate horizons has changed. The author decides that this is not a sign of a measurement change and therefore does not refer it to the critic.

The cautious default applies only once the critic is consulted. The decision to consult remains with the author.

**Suggested wording:**

> Every change to publisher documentation concerning task selection, weighting, aggregation or the measured construct is recorded before entering the associated figures. If its relevance to version identity is uncertain, it is referred to the critic. The author may not resolve that uncertainty by declining referral.

This does not solve completely undocumented measurement changes, which the revised text now properly acknowledges.

**Fix before lock:** yes.

### **G2 — Publication stopping is not operationally defined**

**Place:** §4.2, “When the index has ended.”

**Severity:** minor.

**Case:** Epoch stops updating the index for nine months, then resumes publication under the same name and method.

One rule states that missing monthly copies change nothing. Another states that the index has ended when Epoch stops publishing it.

**Suggested wording:**

> An absence of new publications, regardless of duration, does not by itself establish that the index has ended. Without an explicit discontinuation or a qualifying change in the measured construct, later editions remain eligible. The latest permitted edition date remains L + 66 months.

**Fix before lock:** yes.

### **G3 — The trial-run rule does not fully specify failed-freeze handling**

**Place:** §5.3, “Trial run.”

**Severity:** minor.

**Case:** A successful freeze exists. The critic identifies a faulty record. A corrected freeze is attempted and the trial fails.

The rules say nothing is frozen, but do not distinguish failure to produce a new manifest from invalidation of an existing manifest.

**Suggested wording:**

> A failed trial produces no new valid freeze. An earlier manifest must not be presented as approving the corrected data. Every freeze attempt and its disposition are recorded; a corrected freeze requires fresh critic approval.

**Fix before lock:** yes. This is a procedural finding; I did not reproduce the failed-refreeze case.

### **G4 — Historical simulation acceptance language**

**Place:** known limit 19 and the accompanying large-error simulation documents.

**Severity:** minor.

The revised known limit correctly distinguishes unconditional wrong-decision rates, conditional wrong-decision proportions and the unknown reliability of the eventual study result.

The original simulation plan's “narrow single excesses” remains retrospectively interpreted. The dated correction acknowledges this rather than silently rewriting the plan.

**Suggested wording for future simulations:**

> Acceptance requires an explicit numerical maximum on the number and magnitude of excesses. The treatment of every remaining combination is fixed before execution.

**Fix before lock:** No further change to the historical plan is necessary. Preserve its original wording and dated qualification.

## **Earlier findings**

These statuses concern the present text and implementation, not the author's assertion that a finding was resolved.

| Finding | Status          | Reason                                                                                                                                                                             |
| ------- | --------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| S1      | Partly resolved | Independent review and a cautious default are added, but referral still depends on the author's interpretation of publisher wording.                                               |
| S2      | Partly resolved | Explicit combined classifications and registration are mandatory, but documentation checking accepts a bare URL scheme.                                                            |
| S3      | Partly resolved | Ambiguous construct changes receive independent review, but temporary publication interruptions remain undefined.                                                                  |
| S4      | Resolved        | The bend endpoints are expressly described as sensitivity values conditional on the fitted slope, not a fully propagated interval.                                                 |
| S5      | Partly resolved | Complete associated records are required for counted edition models, but consistency of edition values with those records is not enforced.                                         |
| S6      | Resolved        | The unchanged developer cohort is explicitly specified in §6.5 and the report.                                                                                                     |
| S7      | Resolved        | The warning and known limit 19 expressly prohibit interpreting simulated rates as eventual decision reliability.                                                                   |
| D1      | Resolved        | Positive finite bend validation and the shared trial-analysis path address the original zero-slope crash.                                                                          |
| D2      | Resolved        | Empty primary combined classifications and missing primary version registrations are now rejected by the implementation.                                                           |
| D3      | Partly resolved | The report distinguishes recorded figures from figures contributing to estimates, but I have not independently verified its counts for every fitted and non-fitted developer case. |
| T3      | Resolved        | The dated results correction adds the 32 conditional H1 rates, gives 484 assessed rates and identifies unmeasured interval misses as placeholders.                                 |
| T4      | Resolved        | The asymmetric error distribution is explicitly identified as an assumed negatively biased distribution.                                                                           |
| T5      | Resolved        | The historical ambiguity is acknowledged and non-rejection is distinguished from established error control.                                                                        |
| T6      | Resolved        | The scenario mixture, limited applicability and non-equivalence to a lock grid are expressly stated.                                                                               |

The T3 status concerns reporting completeness; I inspected the correction but did not independently rerun its recount.

## **Attempts that failed**

The following synthetic CSV inputs were passed through both command-line programs.

| Attempt                                            | Observed result                                                                                    |
| -------------------------------------------------- | -------------------------------------------------------------------------------------------------- |
| Combined version with minimal documentation        | Both programs succeeded; documentation defect F1.                                                  |
| Edition value inconsistent with capability vintage | Both succeeded; consistency defect F2.                                                             |
| Additional edition at L + 67 months                | The late edition did not replace the selected L + 36 edition or increase its coverage denominator. |
| Edition containing only an unlisted developer      | No index analysis was computed.                                                                    |

### **A3 — Trial-run effects**

The successful runs printed preparation counts, trial completion and the manifest digest. They did not print H1 or Q1 outcomes during preparation.

By inspection, `outputs()` constructs the result dictionary, JSON text and Markdown report in memory. `trial_run()` discards them. Result-file writing takes place in `confirmatory.main()`, which the trial does not call.

I found no direct result-writing path or intentional mutation of the analytical input in the trial. I did not establish the absence of all side channels or process-dependent numerical effects.

### **A4 — Primary outcome changes in the patch**

The changes to `prepare.py` add validation and the trial run. The changes to `confirmatory.py` affect secondary analysis validation, combined-suite usage counts, reporting and output construction.

I found no direct change in the patch to the primary H1 estimator, Q1 estimator, their thresholds or their decision functions.

A newly rejected freeze can prevent results from being produced. That is different from changing a successfully computed primary outcome.

**No new lock grid appears necessary on account of these code changes alone**, subject to completing the outstanding execution checks. The new version-classification procedure can, however, change future primary outcomes by changing which observations belong to which benchmark versions.

## **Not reproduced**

The following are open questions, not established additional code defects:

- Whether a failed repeat freeze leaves a previously approved manifest usable.
- Whether unusual but permitted calibration parameters produce a misleading non-finite result without raising an exception.
- Whether the combined-suite usage counts exactly describe every developer contributing indirectly through Q1's pooled version-speed calculation.
- Whether `prepare_index` incorrectly rejects otherwise permitted records outside the edition-selection period.
- Whether differences between the trial process and the standalone analysis process can affect numerical outcomes.
- Whether an allowed raw dataset can be rejected by the new validations.

I did not reproduce a successful freeze followed by a crash in the standalone analysis.

## **Own tests**

The principal command-line test harness used the archive's existing synthetic row constructors, with new input cases. The following is the condensed equivalent:

```python
import sys, tempfile, subprocess, json
from pathlib import Path

sys.path.insert(0, "04-analysis/tests")
from test_rules import *

def run(raw):
    p = Path(tempfile.mkdtemp())
    (p / "raw").mkdir()
    (p / "raw/study.json").write_text(
        json.dumps(raw["study"])
    )

    for k in prep.COLUMNS:
        prep.write_csv(
            p / "raw" / prep.RAW_FILES[k],
            prep.COLUMNS[k], raw.get(k, [])
        )

    def cmd(script, *args):
        return subprocess.run(
            [sys.executable, str(ROOT / script),
             "--data", str(p), *args],
            capture_output=True, text=True
        )

    r = cmd("03-data/scripts/prepare.py", "--freeze")
    print(r.returncode, r.stdout, r.stderr)

    if r.returncode == 0:
        r = cmd(
            "04-analysis/confirmatory.py",
            "--approved-manifest",
            prep.manifest_digest(p),
            "--out", str(p / "out")
        )
        print(r.returncode, r.stderr)
    return p
```

**F1:**

```python
raw = base_raw(("A",))
add_model(raw, "A", "m",
          LOCK + timedelta(days=20), 10)

raw["suite_versions"] = [
    row("suite_versions", series="primary",
        suite_version="1", order=1,
        combined=1, notes="https://")
]
run(raw)
```

**F2 and late-copy test:**

```python
raw = base_raw()
raw["index_developers"] = [
    row("index_developers", developer_id="X")
]

add_model(raw, "X", "m",
          LOCK + timedelta(days=20), "",
          series="secondary", index_value=10)

raw["index_editions"] = [
    row("index_editions",
        edition_date=prep.add_months(LOCK, 36),
        developer_id="X", model_id="m",
        index_value=20)
]
run(raw)

raw["index_editions"].append(
    dict(raw["index_editions"][0],
         edition_date=prep.add_months(
             LOCK, 67).isoformat())
)
run(raw)
```

## **Completion**

**partial** — Archive verification, targeted command-line tests and the rules review were performed; the full archived test suite, exhaustive valid-input rejection checks, independent recount, trial-state comparison and numerical patch-parity tests remain outstanding.
