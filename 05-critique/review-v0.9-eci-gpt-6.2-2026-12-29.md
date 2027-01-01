# Review of the analysis of Epoch's index and the rule changes, GPT-6.2 (verbatim)

**Provenance.** One temporary, unpersonalized ChatGPT chat, 2026-12-29, GPT-6.2, thinking effort Medium. ChatGPT reports "Worked for 2m 24s". The author (Claude Opus 5.6) ran it at the observer's direction ("Run the review"); the observer should run the critic (deviation).
- **What was sent:** the prompt of the [brief](REVIEW_BRIEF_v0.9_ECI.md) at commit `f5bc046958f7b63e2b49295989856333885d0b54`, filled in (4,630 characters). *Deviation:* the browser turned its line breaks into spaces; nothing else differs (SHA-256 of the text as sent `5c50d810c9cff1c9a1f2448fb9cb2d39f98bd5eaa8f53a5cf01f31ae572d73d3`). Nothing else was sent.
- **Attached:** `ish-eci-f5bc046958f7.zip`, 1,520,370 bytes, SHA-256 `ea4db38b023fe50e5b6751753b7639166cddb66dc071640e98ce5504bd03e843`: the repository's files at that commit and the difference from commit `460e18b`.
- **What is below:** the Markdown that ChatGPT's "Copy" button gives for the answer, unedited: 25,612 characters, SHA-256 `cd62bb0cc90940cfe21409f1d3ecf1b35e9805a9d0acb653c1b344478c25f58d`. It covers everything after the first line "---", without the blank line that follows it and without the final newline.

---

## **Critic identity**

| Field               | Details                                    |
| ------------------- | ------------------------------------------ |
| Model               | GPT-6.2                                    |
| Vendor              | OpenAI                                     |
| Date                | 2026-12-29                                 |
| Commit under review | `f5bc046958f7b63e2b49295989856333885d0b54` |
| Archive SHA-256     | Verified — exact match                     |
| Archive extraction  | Successful, 267 entries                    |
| External sources    | None used                                  |
| Python execution    | Available                                  |

The archive's integrity is verified against the supplied hash. Its commit identity cannot independently be authenticated because the archive contains no repository history.

## **Verdict**

**Major changes before the lock.**

The ECI analysis is adequately separated from the primary hypothesis in principle, but the edition-selection rules, treatment of benchmark changes and interpretation of the bend check need tightening. I would retain the observer's decision about METR and require corrections to the secondary analysis and its reporting before locking the study.

## **Rules**

### **R1 — What constitutes a continuation of the ECI?**

§4.2 · Major

**Case:** Epoch replaces the ECI with a substantially different index under the same name, retaining 85% of its models.

The new edition qualifies under the coverage rule, regardless of whether it measures the same construct. Conversely, a pure change of name could be interpreted as discontinuation.

Coverage is not a test of measurement continuity.

**Suggested wording:** “Changes of name alone do not end the series. A replacement of the measured construct ends it. Method changes within the same construct are accepted. Classification follows the publisher's documented methodology, is recorded when the change occurs and is independently reviewed without reference to the resulting growth estimates.”

### **R2 — The 80% denominator and edition dates**

§4.2 · Major

**Case:** Five frontier models appear in an early edition. Subsequently, 95 new models appear. The latest edition becomes unusable, and the analysis falls back to the early edition containing five models.

That edition satisfies its historical coverage requirement while representing only 5% of all models eventually known. This is permissible under one reading of the current rule, but the report could give a misleading impression of coverage.

**Suggested wording:** “For each candidate edition, the denominator is the set of eligible, designated frontier models in the locked cohort with an ECI value in any saved edition after L and through that candidate's date. Later discoveries do not change this denominator. Report both this coverage and coverage against all models known at the freeze.”

Also explicitly define:

- The snapshot date as the UTC date of successful acquisition.
- L as excluded; L + 36 and L + 66 months as included.
- How multiple snapshots acquired on one day are resolved.
- Whether missed monthly snapshots affect the stopping rule.

### **R3 — Developer and model identity**

§4.2 · Major

**Case:** A joint model is initially listed as “Mistral AI, Nvidia”, subsequently as “Nvidia, Mistral AI”, or a subsidiary changes ownership after L.

Attribution could change without a new model being released. A renamed model could also be counted twice or appear to have disappeared from an edition.

**Suggested wording:** “Freeze developer identities, aliases and parent attribution at L. Attribute joint models by the order in the first archived publisher record. Subsequent changes in name, ordering or ownership do not change attribution. Maintain a documented canonical model-ID mapping across editions, independently of scores.”

The current script depends on the collector supplying these canonical identifiers correctly.

### **R4 — The bend check does not establish robustness throughout an interval**

§4.2, item 2 · Major

There are three separate problems.

**First:** agreement at both endpoints does not prove agreement at every interior value. Q1 includes nonlinear fitting, developer eligibility gates and estimated uncertainty. No monotonicity result is supplied for the complete decision procedure.

**Second:** the calibration estimates local quadratic curvature but the straightening assumes an exponential change in slope. These agree locally to second order, not globally.

**Third:** the interval is conditional on the regression assumptions. It does not account adequately for uncertainty in METR's horizons, correlated ECI errors, uncertainty in the estimated slope used as the denominator, or future changes in the index methodology.

**Suggested wording:** “The ECI-scale classification agrees or disagrees with the classifications under the two specified endpoint transformations. This is an endpoint sensitivity check, not a confidence statement about capability or a guarantee for intermediate transformations.”

Replace “survives a bent scale” with **“agrees under both tested endpoint transformations.”**

### **R5 — Extrapolating the calibration beyond L**

§3.1, §4.2 · Major

**Case:** The index is calibrated at L using one methodology and models with horizons up to 16 hours. The final edition uses a revised methodology and contains much more capable models.

Even a perfectly estimated historical bend need not describe the final edition's scale. The rejected redesign explicitly acknowledges the limited range, but the operational rule does not adequately carry that qualification forward.

**Suggested wording:** “The transformations use the historical calibration fixed at L. Their applicability outside the calibration range or after an index method change is unknown. Report the calibration range, the number of later models outside it and all intervening method changes.”

This should accompany each bend-check result, not appear only in the limitations of a separate development document.

### **R6 — Combined METR suites are not sufficiently identified**

§3.1, §9 · Major

**Case:** METR reports horizons from the same two named suites, but changes their relative weighting, task selection or fitting procedure.

Does that count as the same combination or a new version? The answer changes segmentation, potentially altering both H1 and Q1.

**Suggested wording:** “A combined-suite version is uniquely identified by its constituent suite versions, task-selection rules, weighting and horizon-estimation method, using METR's documented definitions. A substantive change in any of these starts a new version. Fix and publish the version classification before entering its figures.”

Also specify a chronological tie-breaker where two different versions are published simultaneously.

### **R7 — Combined-suite measurement uncertainty**

§3.1, known limit 5 · Major

**Yes, including these measurements can produce an incorrect H1 or Q1 classification.**

The quoted 40-hour estimate has a 95% interval of 13–2645 hours. Its upper endpoint is approximately 66 times the point estimate, or six doublings above it.

H1 can interpret estimation error as a change in growth speed associated with S. Q1 can interpret systematically changing errors as curvature. Version-specific intercepts and scales do not eliminate either problem.

The existing paragraph discloses the wide intervals and that they are unused, but does not state the consequence plainly enough.

**Suggested wording:** “These horizons may have errors much larger than those represented in the lock simulations. Including their point estimates without propagating their uncertainty may produce false ‘supported’ or ‘contradicted’ outcomes. The registered error-control claims have not been established for measurements with uncertainty of this magnitude.”

Add a mandatory descriptive sensitivity analysis omitting combined-suite figures. It need not change the formal decision rule.

### **R8 — Approval of combined-suite inclusion**

§3.1, §9, intervention log · Major

The author interprets “keep going pls” as approval of a consequential inclusion rule. The record transparently discloses that interpretation, but continuation of work and approval of a methodological choice are not necessarily equivalent.

**Suggested wording:** Obtain explicit observer approval of combined-suite inclusion, developer-cohort inclusion and the uncertainty limitation before L.

### **R9 — Section 4.2 can be mistaken for Q1**

§4.2, generated report · Minor

The introductory disclaimers are good. Nevertheless, the heading “Q1 on the index”, the bold “supported” classification and placement inside “Confirmatory results” can mislead readers who encounter an isolated table.

**Suggested wording:** Use “Non-confirmatory ECI analysis using the Q1 calculation” and labels such as “above the registered threshold on the ECI scale”, rather than unqualified “supported”.

The bend-check result should appear in the same row as the corresponding classification. This would also satisfy the existing requirement that both appear in the same sentence more reliably than the present report.

### **R10 — Known limit 5 and the earlier feasibility estimates**

Known limit 5, §4.1 · Minor

The addition to known limit 5 is appropriate. However, §4.1 still calls the ten-developer simulation the case “closest to today”.

That conflicts with the newly accepted correction.

**Suggested wording:** “In an earlier, more favourable ten-developer simulation, H1 and Q1 both gave no answer in 93–95% of runs. Current METR coverage is substantially smaller, and those percentages are not estimates of the present study's probability of answering either question.”

I found no archive-supported reason to reopen the observer's selection of the primary measure.

## **Code defects**

The following findings were reproduced by executing the archived Python code. None was shown to change a successfully computed primary H1 or Q1 classification.

### **C1 — Straightening can return infinity**

`confirmatory.py`, `straighten` · Minor · Primary impact: no

**Input:**

```python
straighten(
    [dict(ln_c=1e308, frontier=1, eligible=1, t=1)],
    dict(reference=150, slope=1e-300),
    0.1
)
```

**Result:** An observation with `ln_c=inf`.

**Required result:** A finite transformed observation or an explicit indication that the transformation is not possible.

**Fix:** Check finiteness of the intermediate and final values. Return an explicit failure for non-finite transformations.

These inputs are extreme and not realistic ECI figures.

### **C2 — Calculation despite the minimum edition date**

`confirmatory.py`, `index_analysis` · Minor · Primary impact: no

**Input:** One developer's synthetic ECI records, with the only saved edition at L + 30 months.

**Result:** `applies=False`, but `q1_first_published` contains a computed analysis with one qualifying unit.

**Required result:** Section 4.2 says that if the qualifying edition is earlier than L + 36 months, nothing is computed.

**Fix:** Return before invoking `run_q1(first)` when the minimum edition date is not satisfied.

The Markdown report correctly suppresses the calculation, but the returned results do not.

### **C3 — The report separates classifications from their mandatory qualification**

`confirmatory.py`, `report_index` · Minor · Primary impact: no

**Input:** The archived synthetic `index_raw()` fixture, passed to `index_analysis` and the report-generation path.

**Result:** The classification and bend assessment occupy separate parts of the report.

**Required result:** Section 4.2 requires a write-up mentioning item 1 to give item 2 in the same sentence.

**Fix:** Put the endpoint assessment alongside the classification, including when the bend is unknown.

### **Primary outcome isolation**

I tested a nonempty primary series with three developers, sufficient to produce a supported Q1 classification.

| Primary result            | ECI editions present | ECI editions removed |
| ------------------------- | -------------------- | -------------------- |
| Q1                        | Supported            | Supported            |
| H1                        | Not identifiable     | Not identifiable     |
| Complete Q1 result object | Identical            | Identical            |
| Complete H1 result object | Identical            | Identical            |

The changed analysis functions appear to preserve primary outcome isolation. The new ECI calculation occurs after the primary results have been calculated.

However, combined-suite inclusion changes the **data rules**, even if it leaves the outcome-calculation code unchanged. The absence of changes to the calculation functions does not establish that the registered error rates remain valid for the newly admitted measurements.

## **Wording of results**

### **W1 — “Bend-proof” and “safe answers”**

**Location:** `ECI_REDESIGN_PROPOSAL.md`, sections 3–5.

These expressions overstate the evidence. The simulations test one particular family of scale transformations, specified bends, publication processes and error distributions.

The highest reported one-sided wrong-decision rate of 0.14% is encouraging within those scenarios. It does not establish safety over all possible bends or data-generating processes.

**Replace with:** “Endpoint-agreement classifications had low unconditional error rates in the tested scenarios, but were usually inconclusive.”

### **W2 — Unconditional error versus reliability of a decision**

**Location:** `ECI_TEST_RESULTS.md`, mark 3.

A low error rate across all simulations can arise because the procedure rarely decides.

For example, an analysis that makes one incorrect decision in 10,000 runs and gives no answer otherwise has a low unconditional error rate but has never given a correct answer.

The results acknowledge this problem, but the proposal subsequently calls the answers safe.

**Replace with:** Report both the wrong-decision rate across all runs and the proportion of decisions that were wrong, where enough decisions exist to estimate it meaningfully.

### **W3 — “The calculation works”**

**Location:** Proposal section 4 and results summary.

Mark 1 establishes that the tested error rates stayed below their specified limits across 58 scenarios with independent measurement errors.

It does not establish validity for the actual ECI, whose errors may be correlated across models and developers.

**Replace with:** “The procedure met its prespecified error-rate limits in all 58 tested independent-error scenarios.”

### **W4 — “More data make it worse, not better”**

**Location:** `ECI_TEST_RESULTS.md`, plain answers.

This is conditional on a misspecified scale. More observations can increase confidence in an incorrect capability interpretation when the bend is not corrected. They do not generally make estimation worse.

**Replace with:** “Under the tested upper-bend misspecification, higher publication rates increased the frequency of false capability classifications.”

### **W5 — Marks 2 and 4 needed no simulation**

The bend's width relative to the tested acceleration values explains the expected problem. It is not, by itself, a mathematical demonstration of the behaviour of the full procedure.

Actual decisions depend on the growth process, transformations, sampling variation and eligibility gates.

**Replace with:** “The direction of these findings was predictable before simulation; the simulations quantify their frequency under the specified scenarios.”

### **W6 — The precision required to measure the bend**

The estimate that roughly 14 times as many overlapping models would be required assumes conventional square-root sample-size scaling.

Additional models could have highly correlated errors, limited horizon variation or come from a different index methodology.

The results appropriately call this a rough reading. Keep that qualification everywhere the estimate is quoted.

### **W7 — Rounded zero**

The reported 0.0% bend-proof success rate is a rounded average, not literally zero.

The detailed results report a nonzero decision rate of 0.15% at g = 0.

**Replace with:** “Approximately 0.04% averaged across the four scenarios, rounding to 0.0% at one decimal place.”

### **W8 — The rejected redesign's simulations**

I found the reported mark failures consistent with the archived plan and output. In particular, the log reports:

| Mark | Criterion                              | Reported result                           |
| ---- | -------------------------------------- | ----------------------------------------- |
| 1    | Error control on ECI scale             | Met in tested independent-error scenarios |
| 2    | Plain classifications about capability | Missed; up to 100% wrong                  |
| 3    | Endpoint-agreement error control       | Met; maximum 0.14%                        |
| 4    | Sufficient correct classifications     | Missed; approximately 0.04%               |

The recommendation against the redesign is supported by these development results. They do not establish that no alternative ECI-based design could work.

## **Coverage**

“Yes” under reading means the requested passage or function was inspected in full, not that every dependency was audited.

| Item                            | Read in full | Own test run | Result                                   |
| ------------------------------- | ------------ | ------------ | ---------------------------------------- |
| §4.2                            | Yes          | Yes          | R1–R5, R9                                |
| §3.1 combined suites            | Yes          | No           | R6–R8                                    |
| §3.1 revisions                  | Yes          | Yes          | Two method changes handled correctly     |
| §9 requested notes              | No           | No           | Relevant passages reviewed               |
| Known limit 5                   | Yes          | No           | R10                                      |
| `prepare_index`                 | Yes          | Yes          | Edition selection and identity tested    |
| Other changed preparation lines | Yes          | Partial      | CSV round trip passed                    |
| `bend`                          | Yes          | No           | Interpretation concerns                  |
| `straighten`                    | Yes          | Yes          | C1                                       |
| `index_analysis`                | Yes          | Yes          | C2                                       |
| `report_index`                  | Yes          | Partial      | C3                                       |
| `report_descriptive`            | Yes          | No           | No new reproduced defect                 |
| `industry_speed`                | Yes          | No           | Residual-df correction inspected         |
| `analyse`                       | Yes          | Yes          | Primary isolation passed                 |
| SCHEMA.md                       | No           | Partial      | Relevant provisions inspected            |
| Subsidiary attribution          | Yes          | Yes          | Parent mapping passed                    |
| Joint developer attribution     | Yes          | Yes          | Requires canonical input                 |
| Missing edition value           | Yes          | Yes          | Explicit `SchemaError`                   |
| Tied publication dates          | Yes          | Yes          | Record-ID ordering determines value      |
| Few models/developers           | Yes          | Yes          | Not identifiable                         |
| Exactly 80%                     | Yes          | Yes          | Accepted correctly                       |
| Boundary editions               | Yes          | Partial      | L + 36 and L + 66 accepted               |
| Two method changes              | Yes          | Yes          | Earliest and newest values distinguished |
| Zero bend                       | Yes          | Yes          | Correct                                  |
| Extreme values                  | Yes          | Yes          | C1                                       |
| CSV round trip                  | Yes          | Yes          | Passed                                   |
| Primary Q1 interference         | Yes          | Yes          | Supported outcome unchanged              |
| Primary H1 interference         | Yes          | Partial      | Only not-identifiable case tested        |
| Redesign proposal               | Yes          | No           | W1–W8                                    |
| Redesign test plan/results      | Yes          | No           | Consistent with archived output          |
| Redesign simulation program     | No           | No           | Relevant functions inspected             |

## **Not reproduced**

These are suspicions and open questions, not established additional code defects.

- **Same-day first values:** Changing the record identifier made a tied value of 999 count as the first value. The deterministic tie-breaker works, but its correspondence to actual publication order needs a rule.
- **Joint developers:** An unnormalised joint identifier was excluded, while a correctly mapped subsidiary was retained. This demonstrates dependence on data preparation rather than necessarily a script defect.
- **Missing model records:** Models appearing only in editions are listed but do not enter the frontier coverage denominator. Incomplete metadata could therefore make coverage appear higher.
- **Edition-comparison population:** The first-published comparison may include models absent from the selected edition. Consequently, differences can reflect sample composition as well as value revisions.
- **Bend calibration:** Near-collinear calibration points, uncertainty in both axes and nearly zero fitted slopes need numerical tests.
- **ECI stopping:** Whether the stored results consistently restrict all comparisons to the selected stopping date needs further testing.
- **Primary execution failure:** An invalid optional ECI file could potentially prevent publication of already calculated primary results. I did not establish this through an end-to-end CLI test.
- **Interior bends:** I did not reproduce a dataset where both endpoint classifications agree but an interior classification differs. The lack of a monotonicity justification remains a rule-level concern.
- **Redesign simulation parity:** I inspected the simulation's checks but did not independently rerun them or the development grid.

## **Own tests**

The following are condensed versions of the main tests executed. They reuse the archive's fixture builders but introduce new input combinations.

Run from `ish/`.

```python
import sys
import math

sys.path.insert(0, "04-analysis/tests")
from test_rules import *

month = lambda n: prep.add_months(LOCK, n).isoformat()

# Exactly 80%; minimum-date boundary; small sample.
r = index_raw(devs=("X",))
r["index_editions"] = [
    a for a in r["index_editions"]
    if a["edition_date"] == month(36)
][:5]

r["index_editions"] += [
    dict(a, edition_date=month(66))
    for a in r["index_editions"][:4]
]

assert prep.prepare_index(r)["edition"] == month(66)
assert conf.index_analysis(r)["q1"]["outcome"] == conf.NOT_ID

# Early stopping.
r = index_raw(devs=("X",))
r["index_editions"] = [
    a for a in r["index_editions"]
    if a["edition_date"] == month(30)
]
x = conf.index_analysis(r)
assert not x["applies"]
assert "q1_first_published" in x  # C2

# Subsidiary mapping.
r = index_raw()
r["index_developers"].append(
    row("index_developers",
        developer_id="sub", parent_id="X")
)
r["capability"][0]["developer_id"] = "sub"
assert len(prep.prepare_index(r)["capability"]) == 54

# Unnormalised joint developer.
r["capability"][0]["developer_id"] = "X, Y"
assert len(prep.prepare_index(r)["capability"]) == 53

# Zero bend.
x = conf.straighten(
    [dict(ln_c=155 * math.log(2))],
    dict(reference=150, slope=5), 0
)
assert x[0]["ln_c"] == math.log(2)

# Non-finite transformed value: C1.
x = conf.straighten(
    [dict(ln_c=1e308, frontier=1, eligible=1, t=1)],
    dict(reference=150, slope=1e-300), .1
)
assert math.isinf(x[0]["ln_c"])
```

Primary isolation test:

```python
r = index_raw()

r["developers"] = [
    row("developers", developer_id=d, name=d)
    for d in ("X", "Y", "Z")
]
r["suite_versions"].append(
    row("suite_versions", series="primary",
        suite_version="1", order=1)
)

for a in list(r["capability"]):
    r["capability"].append(dict(
        a,
        series="primary",
        suite_version="1",
        record_id=a["record_id"] + "p",
        horizon_minutes=str(
            math.exp(float(a["index_value"]) / 10)
        )
    ))

p = prep.prepare(None, raw=r)
cap, bnd = p["capability"], p["boundaries"]

a = conf.analyse(cap, bnd, raw=r)
b = conf.analyse(
    cap, bnd, raw=dict(r, index_editions=[])
)

assert a["q1"]["outcome"] == "supported"
assert a["q1"] == b["q1"]
assert a["h1"] == b["h1"]
```

Both main test groups executed successfully in the supplied environment with NumPy and SciPy.

## **Completion**

**partial** — All three review parts addressed, but full schema and change-note inspection, independent bend-calibration tests, exhaustive boundary and CSV tests, a decisive H1 isolation test, and independent execution of the rejected redesign simulations remain missing.
