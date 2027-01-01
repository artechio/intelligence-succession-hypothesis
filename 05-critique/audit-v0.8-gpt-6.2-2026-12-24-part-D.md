# Code audit of v0.8, part D (verbatim)

**Provenance.**
- **Critic:** GPT-6.2 (OpenAI), as shown in the model picker, thinking effort Medium, in a ChatGPT **temporary, unpersonalized** chat, 2026-12-24. ChatGPT reports "Worked for 59s".
- **Who ran it:** the author, in the browser pane, at the observer's direction ("Go ahead"; logs/human-interventions.md). Recorded deviation: the observer should run the critic.
- **What was sent:** one message, the prompt of [`AUDIT_BRIEF_v0.8.md`](AUDIT_BRIEF_v0.8.md) for part D, filled in with commit `3770c15a6ab6e81bb559055c5d19c00b83686617` and the archive `ish-3770c15a6ab6.bundle` (SHA-256 `0bbfcb7c73c01b6d9ceb40c1e60f90ec0779391dc40b4bdec4ac1196cb77d217`), which was attached. Prompt: 2,539 characters, SHA-256 `e22df738c6e6f89ce2800abdf1a93325ef217a653495e665e58309bed5b38720`, read back with ChatGPT's "Copy message" button.
- **What is below:** the Markdown that ChatGPT's "Copy" button gives for the answer, unedited: 12,526 characters, SHA-256 of its UTF-8 text `d903f462b07f6a204c5d52bc8098e0cdc629a4de5ac3e32715b4a86568c765fd` (everything after the first line "---", without the blank line that follows it and without the final newline).

---

## Critic identity

| Item                  | Details                                       |
| --------------------- | --------------------------------------------- |
| Project               | Intelligence Succession Hypothesis (ISH)      |
| Audit scope           | Part D — Q1 and descriptive generation counts |
| Critic model          | GPT-6.2                                       |
| Vendor                | OpenAI                                        |
| Date                  | 2026-12-24                                    |
| Commit                | `3770c15a6ab6e81bb559055c5d19c00b83686617`    |
| Archive SHA-256       | Verified — exact match                        |
| Repository checkout   | Successful                                    |
| Code executed         | Yes                                           |
| External sources used | None                                          |

The audit concerns implementation fidelity, not the scientific validity of the registered research design. I used independently constructed inputs rather than relying on agreement with the project's simulator.

## Coverage

All ten functions in the assigned scope were read in full and independently exercised. References below are to the checked-out pre-registration and `confirmatory.py`.

| Function (line)              | Read in full | Own test run | Registered requirement and result                                                                                                                                                 |
| ---------------------------- | ------------ | ------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `decide_q1` (431)            | Yes          | Yes          | §6.3: strict inequalities at 0.105. Correct for valid intervals, including equality.                                                                                              |
| `g_basis` (461)              | Yes          | Yes          | §§2, 6.2: exponential growth basis. Incorrect at exactly zero; defect 1.                                                                                                          |
| `refine` (466)               | Yes          | Yes          | §6.2: grid minimum followed by parabolic interpolation. Correct on tested nondegenerate curves. Tie handling unspecified.                                                         |
| `q1_keep` (478)              | Yes          | Yes          | §6.2: three models spanning at least 0.75 study years per version. Floating-point boundary defect; defect 2.                                                                      |
| `q1_fit` (492)               | Yes          | Yes          | §6.2: version-specific intercepts and scales, shared acceleration, least squares and qualification gates. Ordinary inputs pass; numerical defect 3.                               |
| `covered_years` (545)        | Yes          | Yes          | §6.2, Schema §5: union of version-specific release spans. Correct for tested disjoint spans, gaps, singleton versions and empty input.                                            |
| `q1_exclusion` (559)         | Yes          | Yes          | §6.2: dropped models, versions, coverage and counterfactual qualification. Correct aggregation; residual-degrees-of-freedom ambiguity below.                                      |
| `q1_exclusion_summary` (572) | Yes          | Yes          | §6.2: total dropped share and developers losing qualification. Empty input handled correctly.                                                                                     |
| `run_q1` (585)               | Yes          | Yes          | §§2, 6.2–6.3, Schema §5: independent frontier sample, study dates, developer gate, mean and t interval. Tested filtering and row-order invariance pass; inherits fitting defects. |
| `generations` (617)          | Yes          | Yes          | §4: chain-specific baseline, doubling crossings, intervals and ratios. Multiple crossings and zero intervals handled correctly; same-day baseline ambiguity below.                |

## Defects

### 1. The zero-acceleration basis is not exactly linear

(Minor)

**Location:** `G_SAFE`, line 458; `g_basis`, lines 461–463.

**Outcome impact:** Q1 potentially, near numerical decision boundaries. No changed verdict reproduced. No H1 impact.

**Input:**

```python
g_basis(np.array([2.5]))[0, 600]
```

**Actual result:** `2.500000003125`

**Required result:** `2.5`

The registered exponential model has the continuous limit

\\[ \lim\_{g\to0}\frac{e^{g\tau}-1}{g}=\tau. \\]

The code substitutes \\(10^{-9}\\) for zero, introducing artificial curvature at the central grid point.

**Fix:** Explicitly assign `tau` to the zero-grid column.

### 2. An exact 0.75-year release span can fail the version rule

(Minor)

**Location:** `q1_keep`, line 487.

**Outcome impact:** Can change Q1 qualification at the function-input level. No changed verdict using actual calendar-derived dates reproduced. No H1 impact.

**Input:**

```python
q1_keep([0.4, 0.7, 1.15], ["a"] * 3)
```

**Actual result:** `[False, False, False]`

**Required result:** `[True, True, True]`

Section 6.2 explicitly includes spans of exactly 0.75 years. Binary floating-point subtraction produces a value slightly below that threshold for these inputs.

**Fix:** Compare exact calendar-derived study times, or use a narrowly specified floating-point tolerance.

**Qualification:** This is a reproduced numerical boundary defect at the function interface. Its reachability through the current calendar-date preparation procedure was not established.

### 3. Q1 fitting is not invariant to extreme finite rescaling

(Major)

**Location:** `q1_fit`, lines 525–530.

**Outcome impact:** Can change Q1 developer qualification and hence identifiability. No H1 impact established.

**Input:** Six models on one version, following the registered curve with true acceleration 0.2:

```python
pts = [
    (t, 1e155 * np.expm1(.2 * (t - 2.5)) / .2, "a")
    for t in [.5, 1, 2, 3, 4, 5]
]
q1_fit(pts)
```

**Actual result:**

```python
(None, "g at the edge of the search range")
```

Runtime warnings reported overflow and invalid subtraction.

Dividing every capability value by `1e155` produced:

```python
(0.2000026419104985, "")
```

**Registered rule:** Under §§2 and 6.2, a positive rescaling changes the fitted scale but not acceleration. These observations satisfy the count, dates, degrees-of-freedom and positive-scale requirements. The minimum should be interior.

The reported edge failure is a numerical artefact, not a genuine minimum at the grid boundary.

This magnitude is unrealistic for ordinary primary-series log horizons, but the inspected secondary-series conversion accepts finite index values without a comparable magnitude restriction.

**Fix:** Normalize the response before computing squared quantities, use numerically stable residual calculations, and explicitly reject nonfinite objective values rather than misreporting them as edge minima.

## Not reproduced

The following are ambiguities or robustness concerns, not additional confirmed defects.

**Residual degrees of freedom for same-day versions.** Section 6.2 subtracts the number of versions with at least two *models*. The implementation subtracts versions with at least two *distinct release dates*.

I tested four models on version A with distinct dates, plus two models released on the same date on version B. The code qualified the developer with `g = 0.2000024652`, whereas the literal printed formula gives only one residual degree of freedom.

However, §6.2 also explicitly requires a same-day version to receive an intercept and no scale. The implementation is consistent with that instruction. The text needs reconciliation. This affects the exclusion report, not the primary Q1 fit.

**Simultaneous first observations in generation counts.** With no pre-lock baseline, the code resolves simultaneous releases by lexicographic model identifier.

I tested two models released simultaneously, with log capabilities 0 and \\(3\ln 2\\), followed by a model with capability \\(4\ln 2\\). Changing only the first model's identifier changed the count from four generations to one.

The registered text does not specify which simultaneous observation establishes the baseline. This is reproduced identifier dependence, but not an unambiguous violation of §4. Register a tie convention.

**Malformed and contradictory intervals.** `decide_q1(0.2, 0.1)` returns `"supported"`, and `decide_q1(NaN, 0.1)` returns `"contradicted"`. Section 6.3 presupposes a valid interval. Neither malformed interval was reproduced through the ordinary Q1 pipeline.

**Equal objective minima.** `refine(np.zeros(1201))` selects the left edge, −3. The registration does not specify tie-breaking among equally good grid minima.

**Missing and contradictory processed records.** The Q1 routines rely on the preparation stage to establish unique model observations and consistent release metadata. I did not classify missing-field or duplicate-record rejection as a Part D requirement.

## Own tests

The following are the principal independently constructed tests executed against the checked-out module. They include reproductions rather than only passing assertions.

Run from the repository root using `PYTHONPATH=04-analysis`.

```python
import confirmatory as c
import numpy as np
import math

# Exact zero basis
print(c.g_basis(np.array([2.5]))[0, 600])

# Interior minimum and complete tie
print(c.refine((c.G_GRID - .123)**2))
print(c.refine(np.zeros(1201)))

# Different exact-span boundary from existing tests
print(c.q1_keep([.4, .7, 1.15], ["a"] * 3))

# Strict decision boundaries
for lo, hi in [(.105, .2), (0, .105), (.105, .105)]:
    assert c.decide_q1(lo, hi) == "inconclusive"

# Malformed intervals
print(c.decide_q1(.2, .1))
print(c.decide_q1(float("nan"), .1))

# Extreme finite response scales
for scale in [1, 1e155]:
    pts = [
        (t, scale * np.expm1(.2 * (t-2.5))/.2, "a")
        for t in [.5, 1, 2, 3, 4, 5]
    ]
    print(c.q1_fit(pts))

# Disputed residual degrees of freedom
pts = [
    (t, np.expm1(.2 * (t-2.5))/.2, "a")
    for t in [1, 2, 3, 4]
] + [(2, 0, "b")] * 2

print(c.q1_fit(pts))
print(c.q1_exclusion(pts, []))

# Disjoint coverage and singleton version
assert c.covered_years([
    (0, 0, "a"), (1, 0, "a"),
    (3, 0, "b"), (4, 0, "b"),
    (2, 0, "c")
]) == 2

assert c.covered_years([]) == 0
assert c.run_q1([])["outcome"] == c.NOT_ID
assert c.q1_exclusion_summary({})[
    "share_models_dropped"
] is None
```

Integration and generation tests:

```python
def row(t, y, m, d="A", v="a", f=1, e=1):
    return dict(
        t=t, ln_c=y, ln_c_chain=y,
        model_id=m, developer_id=d,
        suite_version=v, unit_id=d+"|1",
        release_date=f"{t:06.2f}",
        frontier=f, eligible=e
    )

# Three qualifying developers
p = [
    row(t, np.expm1(.2*(t-2.5))/.2, str(i), d)
    for d in "ABC"
    for i, t in enumerate([.5, 1, 2, 3, 4, 5])
]

# Excluded dates and flags
extra = [
    row(0, 100, "lock"),
    row(5.01, 100, "late"),
    row(2, 100, "nonfront", f=0),
    row(2, 100, "excluded", e=0)
]

a = c.run_q1(p + extra)
assert a["outcome"] == "supported"
assert a["units"]["A"]["n_models"] == 6
assert a == c.run_q1((p + extra)[::-1])

# Simultaneous baseline releases and multiple crossings
for m in ["a", "z"]:
    g = [
        row(1, 0, m),
        row(1, 3*math.log(2), "b"),
        row(2, 4*math.log(2), "c")
    ]
    print(c.generations(g))
    assert c.generations(g) == c.generations(g[::-1])
```

The integration test returned `"supported"` with estimated acceleration `0.20000264191049846`. The reversed input produced an identical result.

---

**Audit conclusion:** Part D is complete at the function-coverage level: 10/10 functions read and independently tested. Three numerical defects were reproduced, alongside specification ambiguities concerning residual degrees of freedom and simultaneous generation baselines.

No H1 defect or ordinary-data Q1 verdict reversal was demonstrated. The principal limitations are that the extreme-value defect was reproduced directly at the fitting interface, and calendar-level reachability of the exact-span defect remains unestablished. No repository code was changed, and no function in the assigned scope was left unread or untested.
