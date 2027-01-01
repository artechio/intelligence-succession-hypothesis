# Review of the final version, part A: the methodology as a whole, GPT-6.2, 2026-12-30 (verbatim)

**Provenance.** One temporary, unpersonalized ChatGPT chat for this part, 2026-12-30, GPT-6.2, thinking effort Medium. ChatGPT reports "Worked for 1m 3s". The author (Claude Opus 5.6) ran it at the observer's direction ("submit the final methodology for independent review"); the observer should run the critic (deviation).
- **What was sent:** the prompt for part A of the [brief](REVIEW_BRIEF_v0.9_FINAL.md) at commit `861c971edb4b215e9f7835dc8dd20df8ea6cf550`, filled in. Nothing else was sent.
- **Attached:** `ish-final-861c971edb4b.zip`, 1,582,043 bytes, SHA-256 `c1a5218b2550965533d600e4fe4add56198c022163237919c9fcf9fda37ccb91`: the repository's files at that commit and the difference from commit `c8fd713`.
- **What is below:** the Markdown that ChatGPT's "Copy" button gives for the answer, unedited except that line ends are LF: 15,791 characters, SHA-256 `3d5fbc23aeeb3270ab72ec736c2b71475b3ee3ba1a2945c0a15c473eabc4dd3a`. It covers everything after the first line "---", without the blank line that follows it and without the final newline.

---

## **Critic identity**

| Field             | Value                                      |
| ----------------- | ------------------------------------------ |
| Model             | GPT-6.2                                    |
| Vendor            | OpenAI                                     |
| Date              | 2026-12-30                                 |
| Commit            | `861c971edb4b215e9f7835dc8dd20df8ea6cf550` |
| Part              | A — Methodology as a whole                 |
| Code executed     | Yes                                        |
| Environment       | Python 3, NumPy 2.3.5, SciPy 1.17.0        |
| Archive integrity | SHA-256 matches exactly                    |

The archive was successfully unpacked. The review uses only its contents. The hash verifies the archive, not independently its correspondence to the stated Git commit, since Git history is absent.

## **Verdict**

**Not ready.**

The study is substantially more defensible as a conditional prospective monitoring protocol than as a test of ISH itself. I would not reopen its statistical design merely because of the 19 accepted limits, but several operational rules and interpretation statements still need correction before the lock.

## **Findings**

### **A1 — The main-result selection rule still permits ambiguity**

**Place:** §3.1, "Which of METR's figures count", points 2–3.\
**Severity:** Major. **Must fix before lock:** Yes.\
**Can change H1 or Q1:** Both.

**Case:** METR publishes two estimates, both described as standard, on different complete suites. Alternatively, it publishes a horizon in a blog post and a different horizon in its accompanying data file.

**Result:** The proposed rule does not establish a unique choice. It also does not define whether accompanying files constitute the same publication.

The duplicate-record check in point 5 cannot resolve alternatives on different versions.

**Required wording:**

> A publication includes its accompanying tables, charts and data files. Select the unique eligible horizon explicitly identified by METR as its main or standard estimate. If there is none, select the unique eligible horizon underlying the first reported trend. If neither rule settles the choice, accept a horizon only if exactly one eligible estimate remains. Otherwise refer the question to the critic with horizon values and numerical comparisons removed. If the critic cannot establish a unique choice under these rules, exclude all competing estimates from that publication.

The critic should apply the registered hierarchy, not exercise unrestricted judgement about which estimate is scientifically preferable.

### **A2 — The calibration rule hard-codes a potentially obsolete suite**

**Place:** §3.1, "How this is read", under calibration of k.\
**Severity:** Minor. **Must fix before lock:** Yes.\
**Can change H1 or Q1:** Secondary analyses only.

**Case:** Before L, METR replaces Time Horizon 1.1 as its current suite.

**Result:** The general rule requires the suite current at L, while the proposed reading names Time Horizon 1.1. Both cannot be followed.

**Required wording:**

> For calibration, Time Horizon 1.1 is the designated reference suite, regardless of later changes to METR's current suite. Use eligible main results on that suite published before L, and the last ECI copy before L. Do not substitute another suite if calibration fails.

Alternatively, retain the original current-at-L rule and specify how the replacement suite is determined. I prefer the fixed reference suite because it removes another future choice.

Excluding November's diagnostic subsets is defensible. It preserves the reference measurement procedure, at the acknowledged cost of a narrower calibration range.

### **A3 — The cohort's information cutoff is incomplete**

**Place:** §5.2, "How this is read".\
**Severity:** Major. **Must fix before lock:** Yes.\
**Can change H1 or Q1:** Both.

**Case:** A developer released a model six months before L, but METR first publishes its horizon on L.

**Result:** Its release falls inside the specified window, and its horizon meets §3.1. The proposed reading does not explicitly settle whether the developer belongs to the cohort.

**Required wording:**

> A developer qualifies if at least one of its models was publicly released in the specified twelve-month interval and an eligible METR figure for that model was publicly available before L (UTC). Figures first published on or after L cannot establish membership. The cohort is never retrospectively expanded or reduced.

Also specify that for a February 29 lock the preceding year's interval begins February 28, matching `in_window()`.

The ordinary calendar boundary convention is otherwise acceptable.

### **A4 — The lock-day procedure cannot be followed literally**

**Place:** `LOCK_DAY.md`, steps 3–4; `lock_files.py`.\
**Severity:** Minor. **Must fix before lock:** Yes.\
**Can change H1 or Q1:** Not directly.

**Case:** Step 3 is completed as written, creating `raw/metr_changes.md` and `raw/index_changes.md`.

**Result:** The `raw/` directory then exists. `lock_files.py` explicitly refuses to write into an existing `raw/` directory.

**Required wording:**

> Prepare the publisher-method records outside `03-data/raw/`. After `lock_files.py` successfully creates the raw directory, copy the records into it before calibration, preparation and review.

The rehearsal explicitly covered steps 4–6, not this preceding step. This is a procedural contradiction, not a reported new code defect.

### **A5 — The lock-day unknown-organisation safeguard is not implemented for Epoch**

**Place:** `LOCK_DAY.md`, "What stops the lock"; `lock_files.py`, `org_of_epoch()` and `build()`.\
**Severity:** Minor. **Must fix before lock:** Yes.\
**Can change H1 or Q1:** No direct primary-outcome effect; affects the separate ECI cohort.

**Reproduced code defect.**

**Input:** A valid synthetic ECI row whose organisation is `New Subsidiary`, alongside the GPT-5.6 Sol row required by the current hard-coded table.

**Actual result:** `build()` accepts `New Subsidiary` as an independent developer, with an empty `parent_id`.

**Required result:** An unknown organisation must stop the lock pending classification, according to `LOCK_DAY.md`. Subsidiaries must count with their parents under §4.2.

The code's description that it "chooses nothing" and that unknown names stop it is consequently too strong.

Use an explicit reviewed organisation registry, including recognised standalone organisations, aliases and parent relationships. Alternatively, require a separate documented classification review for every organisation in the ECI file before approval.

### **A6 — The combined interpretation mistakes absence of evidence for evidence of absence**

**Place:** §§7.1 and 7.3, especially the fourth row of the synthesis table.\
**Severity:** Major. **Must fix before lock:** Yes.\
**Can change H1 or Q1:** No; changes their scientific interpretation.

**Case:**

- Q1: contradicted.
- H1: not identifiable because no qualifying S measurements exist.
- The true β could nevertheless be 1.0.

**Result:** The registered synthesis says, "Neither pattern reaches its threshold."

That is not established. Only Q1 has supplied evidence against its threshold. H1 has supplied no estimate at all.

This contradicts the otherwise careful distinction between non-identification and counter-evidence in §§2, 6.7 and 7.1.

**Required replacement for the fourth row:**

> Q1 supplies conditional evidence that within-version acceleration was below its registered threshold. H1 does not establish whether the latent association exceeds its threshold. The H1 reading is reported separately. Only the Q1 result provides formal evidence against one of the registered empirical patterns; neither result refutes ISH.

Replace the corresponding phrase in §7.1, "A decision against ISH in this study can come only from Q1", with:

> Only Q1 can formally reject a registered empirical pattern in the negative direction. Neither question directly falsifies ISH.

This is not a request to reverse the accepted H1 asymmetry.

### **A7 — The nominal error rate is presented too categorically**

**Place:** §6.3, "What the outcomes test"; §6.1, registered attribution assumption.\
**Severity:** Major. **Must fix before lock:** Yes.\
**Can change H1 or Q1:** No; changes the warranted confidence in their outcomes.

**Case:** S errors do not follow capability growth, but the error process differs materially from those simulated. Or Q1 has no shared benchmark drift but has a different structure of measurement dependence.

**Result:** The stated attribution or drift assumption is satisfied, yet the registered grids do not establish a 2.5% error bound in these circumstances.

The document explains this elsewhere, particularly in known limits 7, 8 and 19. However, §6.3 calls each decisive outcome a test "at the 2.5% level", and §6.1 describes support as valid if the attribution assumption holds. These are stronger claims than the evidence supports.

**Required wording:**

> Each decisive outcome uses a nominal one-sided level of 2.5%. The achieved error rates have been evaluated under the registered simulation scenarios. Neither the absence of selective attribution nor the absence of shared benchmark drift is by itself sufficient to establish the nominal error rate for real data.

The existing conditional outcome names can remain.

### **A8 — The descriptive baseline requires historical data not explicitly collected**

**Place:** §§3.1, 4 and `LOCK_DAY.md`.\
**Severity:** Minor. **Must fix before lock:** Yes.\
**Can change H1 or Q1:** No.

**Case:** A developer has a pre-lock pooled horizon, but those horizons are used only for cohort membership and are not preserved as capability records.

**Result:** Section 4 defines the doubling baseline using the highest applicable value at or before L. The lock-day procedure instead creates empty capability files and downloads the Time Horizon 1.1 data file. It does not explicitly establish a complete historical baseline for the combined-suite versions.

There is room to decide later which historical records to use, potentially changing the descriptive generation counts.

**Required wording:**

> Preserve at L a separate historical baseline table containing all eligible pre-lock figures intended for descriptive generation counts, including their suite versions and sources. These records are excluded from H1 and Q1. If no eligible pre-lock baseline exists for a chain, use the already registered first-post-lock-observation convention.

This need not alter the confirmatory pipeline.

## **Answers**

**1. Can the study be locked as written?** No. A1–A8 should be resolved first. I found no reason within this methodological review to demand another redesign of the H1 or Q1 estimators. Most required changes concern operational determinacy and the distinction between statistical evidence and interpretation.

**2. The four proposals of 2026-12-30.**

| Proposal                 | Decision | Required change |
| ------------------------ | -------- | --------------- |
| Which METR figures count | Change   | A1              |
| §3.1 — How this is read  | Change   | A2              |
| §5.2 — How this is read  | Change   | A3              |
| `LOCK_DAY.md`            | Change   | A4, A5, A8      |

The selection of GPT-5.6 Sol's 11.3-hour standard-method estimate rather than its 71-hour alternative or its reported bound is defensible. So is choosing November's standard pooled estimate rather than diagnostic task subsets. Both follow a publisher-defined criterion rather than choosing the most favourable result. This judgement is conditional on the accuracy of the publisher descriptions reproduced in the archive; I did not independently verify the external publications.

**3. Is the study honest and complete about how little it can probably answer?** Substantially yes. Its treatment of low decisiveness, the H1 asymmetry, shared benchmark drift, uncertain combined horizons, selective publication and the limited relationship to ISH is unusually explicit. The distinction between a simulated false-result rate and the probability that a particular decision is wrong is correctly made. The remaining overstatements are A6 and A7. The study is defensible as monitoring, not as a well-powered direct test of intelligence succession.

## **Attempts that failed**

- **Calendar boundary:** I tested the proposed lock of 2027-01-05. The code includes 2026-01-05 and excludes 2027-01-05, as required.
- **Calibration selection:** I could not identify an outcome-driven reason for including Sol's standard estimate or excluding November's diagnostic subsets. The rehearsal documents the consequence for k.
- **H1 asymmetry:** I found no internal requirement to produce a formal negative H1 decision. The asymmetry is explicitly registered and accepted.
- **Optional stopping:** The scheduled audits do not authorise early confirmatory decisions. The written timetable is coherent.
- **Low power:** I found no concealed power requirement or claim that passing the grids establishes practical feasibility.

## **Not reproduced**

These are open questions, not confirmed defects:

- Whether redacting numerical values from METR publications sufficiently blinds a critic familiar with the models and publications.
- Whether every hard-coded model pair and pooled-horizon release date in `lock_files.py` is correct.
- Whether the post-lock treatment of organisational mergers and research-team transfers is sufficiently operational for primary-cohort membership.
- Whether monthly ECI snapshots adequately preserve first-publication values when revisions occur between downloads.

None of these is presented as a reproduced failure of the statistical code.

## **Not covered**

- Full independent audit of `prepare.py` and `confirmatory.py`, assigned to the other review parts.
- Rerunning the registered H1 and Q1 simulation grids.
- Independent verification of simulation counts, seeds and historical commits.
- Full execution of the lock-day rehearsal and regression-test suite.
- Independent verification of METR's and Epoch's original publications.
- Exhaustive line-by-line verification of the historical simulation discussion in §6.6 and all earlier critic responses.

I inspected the methodology, known limits, lock-day procedure, relevant rehearsal results and lock-file construction code. My executable checks were targeted rather than a comprehensive software audit.

## **Own tests**

Run from the extracted `ish/` directory:

```python
import sys
from datetime import date

sys.path.insert(0, "03-data/scripts")
import lock_files as m

L = date(2027, 1, 5)

# Calendar boundaries: passed.
assert m.in_window(date(2026, 1, 5), L)
assert not m.in_window(L, L)

# A5: synthetic organisation absent from the mapping.
rows = [
    dict(Model="GPT-5.6 Sol", eci="150",
         date="2026-07-09",
         Organization="OpenAI"),
    dict(Model="X", eci="100",
         date="2026-09-01",
         Organization="New Subsidiary"),
]

_, index, _, _ = m.build(L, rows, {})

print([(r["name"], r["parent_id"])
       for r in index])
```

Actual output for the final test:

```plaintext
[('New Subsidiary', ''), ('OpenAI', '')]
```

Expected under the stated unknown-name safeguard: stop pending classification.

Archive integrity was checked with:

```bash
sha256sum /mnt/data/ish-final-861c971edb4b.zip
```

Result:

```plaintext
c1a5218b2550965533d600e4fe4add56198c022163237919c9fcf9fda37ccb91
```

## **Completion**

partial — methodological assessment and all four proposal decisions delivered; exhaustive historical simulation verification and full executable validation not completed.
