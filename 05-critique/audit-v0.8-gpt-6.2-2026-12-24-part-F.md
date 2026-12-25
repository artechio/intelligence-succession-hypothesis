# Code audit of v0.8, part F (verbatim)

**Provenance.**
- **Critic:** GPT-6.2 (OpenAI), as shown in the model picker, thinking effort Medium, in a ChatGPT **temporary, unpersonalized** chat, 2026-12-24. ChatGPT reports "Worked for 1m 25s".
- **Who ran it:** the author, in the browser pane, at the observer's direction ("Go ahead"; logs/human-interventions.md). Recorded deviation: the observer should run the critic.
- **What was sent:** one message, the prompt of [`AUDIT_BRIEF_v0.8.md`](AUDIT_BRIEF_v0.8.md) for part F, filled in with commit `3770c15a6ab6e81bb559055c5d19c00b83686617` and the archive `ish-3770c15a6ab6.bundle` (SHA-256 `0bbfcb7c73c01b6d9ceb40c1e60f90ec0779391dc40b4bdec4ac1196cb77d217`), which was attached. Prompt: 3,169 characters, SHA-256 `169a267dbe7cce0212517cf88c9e8d7c2c6c32d8871db240248fefce75c7df95`, read back with ChatGPT's "Copy message" button.
- **What is below:** the Markdown that ChatGPT's "Copy" button gives for the answer, unedited: 13,276 characters, SHA-256 of its UTF-8 text `525c972ef96401f8c2851208374370a9c6e22f975c020263440b54e08019eb2b` (everything after the first line "---", without the blank line that follows it and without the final newline).

---

## Critic identity

| Field                 | Value                                      |
| --------------------- | ------------------------------------------ |
| Project               | Intelligence Succession Hypothesis (ISH)   |
| Audit scope           | Part F — H1 and Q1 lock grids              |
| Critic model          | GPT-6.2                                    |
| Vendor                | OpenAI                                     |
| Date                  | 2026-12-24                                 |
| Commit                | `3770c15a6ab6e81bb559055c5d19c00b83686617` |
| Code executed         | Yes                                        |
| External sources used | None                                       |
| Archive integrity     | Verified                                   |

The archive's computed SHA-256 exactly matches the supplied value:

`0bbfcb7c73c01b6d9ceb40c1e60f90ec0779391dc40b4bdec4ac1196cb77d217`

Cloning and checking out the requested commit succeeded, with the expected missing remote HEAD warning.

**Independent verdict calculation:** Both recorded lock conditions are met under their registered pass rules.

| Metric                      | H1 v0.8.3 | Q1 v0.8.2  |
| --------------------------- | --------- | ---------- |
| Saved replications          | 4,870,000 | 35,395,000 |
| Total rows                  | 41        | 37         |
| Tested rows                 | 36        | 37         |
| Report-only rows            | 5         | 0          |
| Tested rates                | 72        | 148        |
| Passing rates               | 72        | 148        |
| Failing rates               | 0         | 0          |
| Not assessable              | 0         | 0          |
| Reduced-power tested rates  | 0         | 0          |
| Verdict discrepancies       | 0         | 0          |
| Matching frozen file hashes | 5/5       | 5/5        |

All row-level error counts, denominators, binomial limits and verdicts match the saved results. The calculation used independent aggregation code and `scipy.stats.binom.ppf`, rather than the project's aggregation or verdict functions.

### Seeded block reproduction

One complete block of 5,000 replications was rerun for each grid, using the requested seeds and row indices.

| Count                       | H1-1 saved | H1-1 rerun |
| --------------------------- | ---------- | ---------- |
| Supported                   | 30         | 30         |
| Inconclusive                | 1,577      | 1,577      |
| Not identifiable            | 3,393      | 3,393      |
| Gate failures               | 2,951      | 2,951      |
| Degrees-of-freedom failures | 442        | 442        |
| Conditioning-limit failures | 0          | 0          |

H1 seed: `20351224`, row index 0, block 0, λ = 0.6994.

| Count                        | Q1-1 saved | Q1-1 rerun |
| ---------------------------- | ---------- | ---------- |
| Supported                    | 152        | 152        |
| Contradicted                 | 104        | 104        |
| Inconclusive                 | 4,744      | 4,744      |
| Not identifiable             | 0          | 0          |
| False supported              | 5          | 5          |
| False contradicted           | 5          | 5          |
| Lower bound above realised g | 46         | 46         |
| Upper bound below realised g | 31         | 31         |

Q1 seed: `20321224`, row index 16, block 0, λ = 0.6701.

**Both blocks reproduce every integer count exactly.** H1's largest condition number differs by approximately \\(1.1\times10^{-11}\\), an immaterial floating-point difference.

## Coverage

The following assesses the grid implementation, not the underlying research design or the statistical correctness of the entire confirmatory analysis.

| Step                          | Read in full | Own test run | Registered requirement and result                                                                                                    |
| ----------------------------- | ------------ | ------------ | ------------------------------------------------------------------------------------------------------------------------------------ |
| Archive verification          | Yes          | Yes          | Exact SHA-256 and checkout. Matches.                                                                                                 |
| H1 pass rule                  | Yes          | Yes          | Binomial limit, two rates per tested row. All 72 agree.                                                                              |
| Q1 pass rule                  | Yes          | Yes          | Four rates per row, appropriate denominators. All 148 agree.                                                                         |
| H1 aggregation                | Yes          | Yes          | Sum saved blocks; exclude five report-only rows from lock verdict. Matches.                                                          |
| Q1 aggregation                | Yes          | Yes          | Sum outcomes and four error counts. Matches.                                                                                         |
| H1 freeze hashes              | Yes          | Yes          | Hash files at `21e3650`. All match.                                                                                                  |
| Q1 freeze hashes              | Yes          | Yes          | Hash files at `ed9e46c`. All match.                                                                                                  |
| H1 seeded reproduction        | Yes          | Yes          | Independent 5,000-run block. Exact integer agreement.                                                                                |
| Q1 seeded reproduction        | Yes          | Yes          | Independent 5,000-run block. Exact integer agreement.                                                                                |
| H1 `as_dates`                 | Yes          | No           | Convert continuous release times to calendar days. Implements conversion; boundary cases untested.                                   |
| H1 `check5`                   | Yes          | No           | Require four consecutive finite yearly S figures. Implements consecutive-run counting.                                               |
| H1 `records`                  | Yes          | Partial      | Construct processed frontier and boundary records; missing S becomes `None`. Exercised through block reproduction.                   |
| H1 `chunk`                    | Yes          | Yes          | Registered analysis, specified seed, outcome counting. Reproduced.                                                                   |
| H1 calibration                | Yes          | No           | Two sets of 60 populations, interpolation and independent check. Implementation follows plan; calibration not rerun.                 |
| H1 scheduling                 | Yes          | Partial      | Fixed replication numbers and independent blocks. Saved block sizes and row totals verified.                                         |
| H1 v0.8.3 wrapper             | Yes          | Partial      | Reuse v0.8.1 implementation with new seed. Correct seed reproduced.                                                                  |
| Q1 `can_qualify`              | Yes          | Partial      | Screen developers who cannot meet necessary gate conditions. Exercised through block reproduction; adversarial equivalence untested. |
| Q1 `records`                  | Yes          | Partial      | Construct eligible frontier records. Exercised through block reproduction.                                                           |
| Q1 `realised`                 | Yes          | Partial      | Fit true capability at retained release dates, averaging qualifying developers. Implements stated target.                            |
| Q1 `fast`                     | Yes          | Partial      | Disable descriptive calculations. Exercised through block reproduction.                                                              |
| Q1 `draw`                     | Yes          | Partial      | Frozen generator and calendar release dates. Exercised through block reproduction.                                                   |
| Q1 `chunk`                    | Yes          | Yes          | Registered analysis and four error predicates, including equality at the SESOI. Reproduced.                                          |
| Q1 calibration                | Yes          | No           | Two sets of 60 populations, independent check. Implementation follows plan; calibration not rerun.                                   |
| Q1 scheduling and aggregation | Yes          | Partial      | Fixed block counts and stable row indices. Saved row totals verified.                                                                |
| Q1 results writing            | Yes          | Yes          | Report counts, denominators, limits and verdicts. Independently verified.                                                            |

## Defects

**None reproduced within the completed tests.**

In particular, I found no discrepancy that changes either saved grid's lock verdict. This is not a defect-free certification of the grid implementation.

## Not reproduced

The following remain untested or incompletely verified:

- **Boundary dates:** exact year boundaries, leap days and floating-point values immediately adjacent to midnight in `as_dates`.
- **Missing and malformed values:** isolated missing S figures, nonfinite values, malformed release times and contradictory processed records.
- **Q1 ties:** tied release dates, exact minimum version spans and agreement between the preliminary qualification shortcut and the registered gate.
- **Malformed counts:** neither aggregation procedure appears designed to validate arbitrary corrupted count files. The plans do not explicitly prescribe handling of such files.
- **Freeze enforcement:** the ordinary grid drivers check for a clean working tree but do not appear to require the specific freeze commit. The registered procedure requires that commit. I did not reproduce a wrong-commit execution.
- **Calibration:** the implementation was inspected, but the population calculations and all calibration constants were not independently reproduced.
- **Execution order:** block seeds use fixed row indices, and serialization sorts blocks. I did not independently test shuffled execution order.

## Own tests

The main independent tests below were executed. Imports and formatting checks are shortened for presentation.

**1. Independent aggregation and verdict calculation**

```python
from scipy.stats import binom

for i, name, scenario, noise, devs in module.ROWS:
    parts = raw["chunks"][str(i)]

    n = sum(sum(p[0].values()) for p in parts)
    ident = n - sum(
        p[0]["not identifiable"] for p in parts
    )

    assert n == module.RUNS[name]
    assert all(
        sum(p[0].values()) == 5000 for p in parts
    )

    if module == h:
        k = sum(p[0]["supported"] for p in parts)
        counts, denominators = [k, k], [n, ident]
    else:
        counts = [
            sum(p[1][j] for p in parts)
            for j in range(4)
        ]
        denominators = [n, n, ident, ident]

    for k, den in zip(counts, denominators):
        limit = int(binom.ppf(.999, den, .025))
        verdict = (
            "not assessable" if den == 0 else
            "FAIL" if k > limit else
            "pass" if den >= 25000 else
            "pass (reduced power)"
        )
        # Compared counts, denominators and limits
        # against the corresponding Markdown cells.
```

Result: all 78 rows, including the five H1 report-only rows, agree with the reported counts and limits. All 220 tested rates pass.

**2. Frozen file hashes**

```python
import subprocess
import hashlib

data = subprocess.check_output([
    "git", "show", freeze + ":" + filename
])

actual = hashlib.sha256(
    data.replace(b"\r\n", b"\n")
).hexdigest()[:16]

assert actual == recorded_hash
```

Result: all ten recorded hash entries match their respective frozen Git objects, using the registered LF normalization.

**3. Independent seeded block reproduction**

```python
import lock_h1_v081 as h
import lock_q1_v082 as q

a = h.chunk((
    0, 0, "main", "precise", 3,
    0.6994, 20351224, 5000
))

b = q.chunk((
    16, 0, "main", "today", 3,
    0.6701, 20321224, 5000
))
```

Result: exact agreement with every saved integer count in both selected blocks.

---

**Completion status: partial.** Steps 1–3 of Part F are complete at the requested sampling depth. Step 4 was inspected but not fully tested. I did not complete the requested adversarial tests for boundary dates, ties, missing or contradictory records, extreme values and row ordering. I also did not complete a line-by-line cross-check against the full pre-registration and data schema.

**Critic conclusion:** Both saved lock-grid verdicts are arithmetically correct, their recorded freeze hashes are authentic, and the sampled seeded counts reproduce exactly. No defect was reproduced, but the implementation audit remains open.
