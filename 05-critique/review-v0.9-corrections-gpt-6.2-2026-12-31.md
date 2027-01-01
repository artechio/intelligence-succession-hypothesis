# Check of the corrections, GPT-6.2, 2026-12-31 (verbatim)

**Provenance.** One temporary, unpersonalized ChatGPT chat, 2026-12-31, GPT-6.2, thinking effort Medium. ChatGPT reports "Worked for 1m 17s". The author (Claude Opus 5.6) ran it at the observer's direction ("Run the check"); the observer should run the critic (deviation).
- **What was sent:** the prompt of the [brief](REVIEW_BRIEF_v0.9_CORRECTIONS.md) at commit `c72fb0f878274a5cacbdc7c5df78cb27047f9a8d`, filled in. Nothing else was sent.
- **Attached:** `ish-corrections-c72fb0f87827.zip`, 3,637,489 bytes, SHA-256 `a3adbb193a3945ab7e9f42f9b268ce7bf22824f58b46e878c0d33b38766032e4`: the branch at that commit with its Git history, without names and email addresses, and the difference from commit `861c971`.
- **What is below:** the Markdown that ChatGPT's "Copy" button gives for the answer, unedited except that line ends are LF: 15,090 characters, SHA-256 `2881130fc7af29b87cefa3ea3ab3a9ef1fce10d4a772eb73c882568712e08305`. It covers everything after the first line "---", without the blank line that follows it and without the final newline.

---

## **Critic identity**

| Item                                    | Verification                               |
| --------------------------------------- | ------------------------------------------ |
| Model                                   | GPT-6.2                                    |
| Vendor                                  | OpenAI                                     |
| Date                                    | 2026-12-31                                 |
| Public commit under review, as declared | `c72fb0f878274a5cacbdc7c5df78cb27047f9a8d` |
| Archive SHA-256                         | Verified — exact match                     |
| Archive extraction                      | Successful                                 |
| Python execution                        | Successful                                 |
| Git execution                           | Successful                                 |
| Evidence                                | Supplied archive only                      |

All 59 supplied rule tests passed. The outcome-path regression checker also passed. No failure was observed in the supplied test suite.

## **Verdict**

**Not ready.**

The supplied regression tests pass, which is reassuring for the existing H1 and Q1 calculations. However, the public-access rule still needs a precise temporal eligibility condition, and the lock-day procedure needs stronger controls on the selection and verification of historical figures. This verdict is based on a partial independent review, not a completed replication of all eight corrections.

## **Findings**

### **D1 — Public access and retrospective eligibility**

- **Place:** §3.1, point 1; §§4 and 5.2.
- **Severity:** major.
- **Must be fixed before lock:** yes.
- **Can change H1 or Q1:** yes.

The proposed distinction between publicly accessible models and models available exclusively to selected partners is defensible. I would retain that distinction, rather than automatically count every model whose measurement is public.

The failure case is a model for which applications are publicly invited, but admission remains entirely at the developer's discretion. It is unclear whether this constitutes public access or selection of partners. Another failure case is a privately evaluated model that becomes public after the lock.

The words “or later becomes public” do not specify when eligibility must be established.

**Decision: change. Required wording:**

> A named model is public when access to that evaluated model is available to applicants under published, generally applicable eligibility conditions. Verification, payment and published safety requirements do not prevent public status. Access granted solely through individually selected partnerships does not establish public status. A public announcement or published evaluation alone does not establish access.
>
> For the fixed developer lists and historical starting points, public status must have been established before L. Subsequent public access does not change either. For post-lock observations, public status must be established by the data-freeze cutoff. All other registered eligibility rules continue to apply. Record the date and source establishing public status.

The author's knowledge of Anthropic's figure creates a methodological conflict. Disclosure is necessary but does not, by itself, resolve that conflict. The rule must be justified independently of its numerical consequences and applied identically to all developers.

### **D2 — Selection of historical pooled figures**

- **Place:** `LOCK_DAY.md`, steps 1, 4 and 7.
- **Severity:** major.
- **Must be fixed before lock:** yes.
- **Can change H1 or Q1:** not directly through the saved starting-point table; potentially through associated cohort decisions.

Step 4 instructs the author to enter pooled horizons manually. Step 7 checks them afterwards. There is no explicit completeness reconciliation requiring every expected model to have either an entered figure or a documented exclusion.

A missing high historical figure could lower a developer's starting point and increase its reported number of generations. A missing low figure could have no effect, making omissions difficult to detect from the eventual report.

**Required wording:**

> Before entering the horizons, record the complete expected list of model-version pairs and the applicable source-selection decisions. For each pair, enter the qualifying figure or a documented reason for exclusion. The critic reconciles the complete list against the publisher's archived files. An unexplained omission stops the lock.

This is a procedural finding, not a reproduced code defect.

### **D3 — Approval must not become discretionary numerical selection**

- **Place:** `LOCK_DAY.md`, steps 7–10.
- **Severity:** major.
- **Must be fixed before lock:** yes.
- **Can change H1 or Q1:** potentially, through eligibility and cohort selection.

The procedure permits the observer to withhold approval after seeing the lists, historical figures, k and the bend. Withholding approval is legitimate. Changing eligibility rules in response to those figures and then repeating the procedure is a different matter.

**Required wording:**

> After the lock-day figures are inspected, corrections are limited to demonstrable failures to apply the already approved rules. Any substantive rule change must be recorded explicitly, with the information already seen and the reason for the change. It must not be presented as a correction made without knowledge of the figures.

This does not require the observer to approve a defective study.

## **Answers**

### **Task 1 — Supplied tests**

Completed.

| Command                 | Result          |
| ----------------------- | --------------- |
| `check_outcome_path.py` | PASS            |
| `test_rules.py 1/3`     | PASS — 20 tests |
| `test_rules.py 2/3`     | PASS — 20 tests |
| `test_rules.py 3/3`     | PASS — 19 tests |

The initial execution reached its timeout after the second partition. The third partition was subsequently run successfully with `OPENBLAS_NUM_THREADS=1`. No study code was changed. The Git archive's local HEAD was `3f18ee1`; this is not represented as the public commit hash.

The regression checker confirmed that the functions and constants reachable through the registered H1 and Q1 outcome paths remained identical to their respective reference versions. This does not establish the correctness of all upstream data selection.

### **Task 2 — What public means**

**Change**, as in D1.

| Reading                                              | Anthropic's historical starting point, if the relevant version is usable |
| ---------------------------------------------------- | ------------------------------------------------------------------------ |
| Public measurement suffices                          | Higher if Mythos is included as the highest qualifying figure            |
| Public model access required                         | Lower if Mythos is excluded                                              |
| Retrospective public access allowed without a cutoff | Potentially changes later, defeating a fixed historical baseline         |

A higher starting point makes subsequent doubling crossings harder to reach. A lower one makes them easier. If the historical version cannot be placed on a later chain, neither figure affects that chain's starting point.

For later models, the access rule can change the number and timing of observations, frontier growth, H1 windows, Q1 fits and identifiability. The direction of the resulting H1 or Q1 estimate is not necessarily monotonic.

The fixed list in §5.2 requires public eligibility before L. The wording “or later becomes public” needs an explicit distinction between historical eligibility and post-lock observations.

### **Task 3 — Eight claimed fixes**

The following assessments are provisional where independent reproduction remains outstanding.

| Previous defect                  | Assessment                                                                               |
| -------------------------------- | ---------------------------------------------------------------------------------------- |
| B1 — Non-finite values           | Correction present; supplied tests pass.                                                 |
| B2 — Repeated calibration models | Correction present; supplied tests pass.                                                 |
| B4 — Index-only developers       | Dedicated supplied regression test passes.                                               |
| A5 — Unknown organisations       | Explicit rejection implemented in `org_of_epoch`; independent boundary tests unfinished. |
| C1 — Drift-table condition       | Not independently verified.                                                              |
| C2 — Threshold rounding          | Ordinary cases corrected; extreme numerical cases not independently tested.              |
| A4 — Raw directory conflict      | Original textual conflict corrected: step 3 now writes outside `raw/`.                   |
| B3 — Schema publication rule     | Not independently verified against the complete schema.                                  |

I did not finish replaying all original review inputs or providing a new independent input for each defect. Consequently, I cannot certify all eight as fixed.

### **Task 4 — Eight approved proposals**

Partial inspection only.

| Proposal                    | Assessment                                                                |
| --------------------------- | ------------------------------------------------------------------------- |
| 1 — Main result             | Registered in §3.1, including unresolved ambiguity and fuller precision.  |
| 2 — Fixed calibration suite | Not fully cross-checked.                                                  |
| 3 — Strict pre-L cutoff     | Present in §5.2; interaction with later public access remains unresolved. |
| 4 — Combined interpretation | Not fully cross-checked.                                                  |
| 5 — Nominal error rates     | Corrected wording present in §6.3.                                        |
| 6 — Saved starting points   | Table and analysis implementation exist.                                  |
| 7 — Duplicate measurements  | Explicit rejection implemented in `one_measurement`.                      |
| 8 — Three conventions       | Registered wording partially verified; full code comparison unfinished.   |

I have not completed the requested three-way comparison of the pre-registration, `SCHEMA.md` and implementation.

### **Task 5 — New code**

Not completed. I inspected the requested functions but did not execute the full independent adversarial test set. In particular, I cannot classify the suspected problems below as code defects under your reproduction requirement.

### **Task 6 — Lock-day procedure**

**Change.** The original directory-ordering conflict is corrected. The nominal sequence is coherent, but manual historical figure entry requires a completeness check, and decisions made after numerical inspection need tighter governance.

Step 6 should explicitly state that zero capability records are expected while the separate historical starting-point table may be nonempty. Zero records do not establish that the historical table is correct or complete.

I have not executed the entire lock-day sequence against the archived rehearsal inputs.

## **Attempts that failed**

The supplied tests did not expose regressions in:

- The registered H1 and Q1 outcome paths.
- Duplicate calibration models.
- Same-day figures for index-only developers.
- Ordinary threshold-sensitive interval formatting.
- The supplied historical starting-point scenarios.
- Malformed inputs preventing a freeze.

These are results of the supplied tests, not claims that my own independent adversarial tests passed.

## **Not reproduced**

The following are specific suspicions from source inspection. **None is reported as a reproduced code defect.**

| Location                         | Suspicion requiring execution                                                                                                                                      |
| -------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `one_measurement`                | An unknown series identifier may produce a `KeyError` through `quantity[m["series_id"]]`.                                                                          |
| `one_measurement`                | Duplicate figures may stop preparation even when their series is otherwise excluded. The intended scope needs checking.                                            |
| `before_lock`                    | Once `suite_versions.csv` is nonempty, a saved historical version absent from it may stop preparation rather than simply remain unused. This may conflict with §4. |
| `lock_files.build`               | A `TEXT_FIGURES` model missing from Epoch's file appears to be accessed before the explicit missing-model check.                                                   |
| `fmt_interval`                   | The 17-decimal ceiling may not preserve the side of zero for sufficiently small nonzero bounds.                                                                    |
| `POOLED`, `TEXT_FIGURES`, `ORGS` | Completeness and classification of their entries have not been independently established.                                                                          |

I have not checked whether any of these questions is already adequately covered by the accepted limits. They therefore remain suspicions, not additional findings.

## **Not covered**

- Task 3: independent reproduction of every original defect and at least one new input for each.
- Task 4: exhaustive comparison of all eight proposals with text, schema and code.
- Task 5: independent execution of the specified adversarial cases for every requested function and table.
- Task 6: end-to-end execution of the lock-day rehearsal.
- Complete comparison with the 19 accepted limits.

Tasks 1 and 2 were completed. Tasks 3–6 were only partially completed. No external sources were accessed.

## **Own tests**

The commands actually executed were:

```bash
sha256sum /mnt/data/ish-corrections-c72fb0f87827.zip

git status --short
git log -1 --oneline

python 04-analysis/tests/check_outcome_path.py

python 04-analysis/tests/test_rules.py 1/3
python 04-analysis/tests/test_rules.py 2/3

OPENBLAS_NUM_THREADS=1 \
python 04-analysis/tests/test_rules.py 3/3
```

No independently authored adversarial Python test was executed. I will not substitute proposed tests for executed evidence.

## **Completion**

**partial** — tasks 3–6 remain unfinished; all 59 supplied tests and the outcome-path checker passed, but independent adversarial verification is outstanding.
