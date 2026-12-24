# Code audit of v0.8, part C (verbatim)

**Provenance.**
- **Critic:** GPT-6.2 (OpenAI), as shown in the model picker, thinking effort Medium, in a ChatGPT **temporary, unpersonalized** chat, 2026-12-24. ChatGPT reports "Worked for 1m 16s".
- **Who ran it:** the author, in the browser pane, at the observer's direction ("Go ahead"; logs/human-interventions.md). Recorded deviation: the observer should run the critic.
- **What was sent:** one message, the prompt of [`AUDIT_BRIEF_v0.8.md`](AUDIT_BRIEF_v0.8.md) for part C, filled in with commit `3770c15a6ab6e81bb559055c5d19c00b83686617` and the archive `ish-3770c15a6ab6.bundle` (SHA-256 `0bbfcb7c73c01b6d9ceb40c1e60f90ec0779391dc40b4bdec4ac1196cb77d217`), which was attached. Prompt: 2,545 characters, SHA-256 `2930e67dd46b0245f2de02e5b2cc90f7328523eff62eb9c273661c0d0e2903f2`, read back with ChatGPT's "Copy message" button.
- **What is below:** the Markdown that ChatGPT's "Copy" button gives for the answer, unedited: 15,760 characters, SHA-256 of its UTF-8 text `939a4706e36c8c21d90611996d7d831395abb203585cbdfe50ba2a3f36dea00d` (everything after the first line "---", without the blank line that follows it and without the final newline).

---

## **Critic identity**

| Field              | Verified information                                |
| ------------------ | --------------------------------------------------- |
| Project            | Intelligence Succession Hypothesis (ISH)            |
| Audit scope        | Part C only                                         |
| Critic model       | GPT-6.2                                             |
| Vendor             | OpenAI                                              |
| Date               | 2026-12-24                                          |
| Commit             | `3770c15a6ab6e81bb559055c5d19c00b83686617`          |
| SHA-256            | Exact match                                         |
| Clone and checkout | Successful                                          |
| Code executed      | Yes, independent Python tests using NumPy and SciPy |
| External sources   | None                                                |

The verified archive SHA-256 was:

`0bbfcb7c73c01b6d9ceb40c1e60f90ec0779391dc40b4bdec4ac1196cb77d217`

I read `confirmatory.py` through line 452, the end of `run_h1`, and compared it with the specified pre-registration and schema sections. I did not assess the research design or the validity of the underlying hypothesis.

## **Coverage**

“Yes” in the test column includes functions exercised indirectly through an independent integration test.

| Function           | Read in full | Own test run | Result against registered requirements                                                             |
| ------------------ | ------------ | ------------ | -------------------------------------------------------------------------------------------------- |
| `load_processed`   | Yes          | Yes          | Correct conversion of processed CSV fields. Validity checking is delegated to preparation.         |
| `boundary_table`   | Yes          | Yes          | Correct missing-value conversion; contradictory duplicates are order-dependent.                    |
| `models_by`        | Yes          | Yes          | Correct frontier filtering, grouping and sorting.                                                  |
| `seg_slope`        | Yes          | Yes          | Correct version-specific intercept formulation and minimum observations. All-tied dates rejected.  |
| `n_developers`     | Yes          | Yes          | Distinct-developer counting fails for IDs containing a pipe. Defect 1.                             |
| `h1_windows`       | Yes          | Yes          | Correct half-open windows and strict S cap. Cap accounting discrepancy. Defect 2.                  |
| `gate`             | Yes          | Yes          | Correct three-window qualification for ordinary records.                                           |
| `noise_cov`        | Yes          | Yes          | Correct shared-boundary covariance for consistent records; asymmetric for contradictory variances. |
| `fe_design`        | Yes          | Yes          | Correct developer and window fixed effects.                                                        |
| `reliability`      | Yes          | Yes          | Correct residualization, degrees-of-freedom requirement and descriptive status.                    |
| `h1_estimate`      | Yes          | Yes          | Correct ordinary regression, interval selection and decision on tested data.                       |
| `h1_label`         | Yes          | Yes          | Correct full registered outcome name.                                                              |
| `h1_reading`       | Yes          | Yes          | Correct distinction between negative association and exclusion of the smallest effect.             |
| `h1_bias_analysis` | Yes          | Yes          | Correct residual-direction search; S-scale conversion discrepancy. Defect 3.                       |
| `lower` (nested)   | Yes          | Yes          | Correct perturbation and interval recomputation on tested design.                                  |
| `scaled`           | Yes          | Yes          | Correct column normalization on tested design.                                                     |
| `condition`        | Yes          | Yes          | Correct scaled condition number on tested design.                                                  |
| `estimable`        | Yes          | Yes          | Implements the registered conditioning limit.                                                      |
| `ols`              | Yes          | Yes          | Agrees with independent NumPy least-squares calculation.                                           |
| `wider_interval`   | Yes          | Yes          | Implements classical and CR1 intervals using the wider half-width.                                 |
| `decide_h1`        | Yes          | Yes          | Correct strict threshold; equality is inconclusive.                                                |
| `decide_q1`        | Yes          | Yes          | Correct strict thresholds; equality is inconclusive.                                               |
| `run_h1`           | Yes          | Yes          | Correct orchestration except for inherited defects.                                                |

Section 3.4's eight validity checks are upstream responsibilities. The scoped code consumes prepared data rather than independently repeating those checks. I do not classify that division of responsibility as a defect.

## **Defects**

### **1. Developer identifiers are incorrectly truncated**

**Location:** `n_developers`, lines 121–122; `run_h1`, line 445.

**Severity:** Major\
**Can change H1 or Q1 outcome:** Yes, H1; the shared helper also presents a potential Q1 exposure.

**Input:**

```python
n_developers(["A|x", "A|y", "B"])
```

**Actual result:** `2`.

**Required result:** `3`, when these are three distinct primary-analysis developer identifiers.

I also reproduced the failure through `run_h1` using three eligible windows for each of those developers:

```python
n_units = 3
n_windows = 9
outcome = "not identifiable"
reason = "gate: fewer than 3 qualifying developers"
```

**Registered rule:** Section 6.1 and SCHEMA §5 count distinct developers. The schema describes developer identifiers as short, stable identifiers and does not specify a prohibition on pipes.

**Fix:** Count the actual `dev` fields of qualifying records. Represent developer-version identifiers as tuples rather than concatenated strings.

The reproduced integration failure is specifically a wrong gate decision. I did not establish a final supported-versus-inconclusive reversal for this fixture.

### **2. S-cap exclusion is masked by missing compute**

**Location:** `h1_windows`, lines 150–156.

**Severity:** Minor\
**Can change H1 or Q1 outcome:** No. Changes exclusion diagnostics.

**Input:** One window with three frontier models, a computable slope, and:

| Boundary | S    | SE(S) | ln K    |
| -------- | ---- | ----- | ------- |
| 1        | 0.96 | 0.01  | Missing |
| 2        | 0.20 | 0.01  | 0       |

**Actual result:**

```python
windows_with_slope = 1
missing_s_or_k = 1
s_cap = 0
```

The resulting S-cap share is zero.

**Registered rule:** Section 6.1 says a window whose measured S exceeds 0.95 at either boundary is dropped and that the denominator of the cap share is windows with a computable slope.

On the literal reading, this window meets the cap-exclusion criterion, giving a share of 1 rather than 0.

**Fix:** Count measured cap violations independently of missing compute, or explicitly register the precedence of mutually exclusive exclusion reasons.

The text does not explicitly settle overlapping exclusion reasons; this is a reproduced diagnostic discrepancy under its literal reading, not an outcome error.

### **3. Bias analysis substitutes transformed mean Z for mean S**

**Location:** `h1_bias_analysis`, line 346.

**Severity:** Minor\
**Can change H1 or Q1 outcome:** No. Bias analysis is descriptive.

The code calculates:

```python
s_bar = 1 - np.exp(-zbar)
```

where `zbar` is the arithmetic mean of the endpoint Z values.

**Input:** Endpoint S values of 0 and 0.75.

- Arithmetic mean S: 0.375.
- Mean Z: ln(2).
- Code's reconstructed S: 0.5.

Using my independent supported-regression fixture and this `zbar`, the bias function returned:

| Quantity                                    | Actual     | Required using arithmetic mean S |
| ------------------------------------------- | ---------- | -------------------------------- |
| SD of implied Z error                       | 0.06424533 | 0.06424533                       |
| SD of equivalent S error, percentage points | 3.212267   | 4.015333                         |

The reported S-equivalent error is 20% smaller.

**Registered rule:** Section 6.1 specifies multiplication by \\(1-S\\) at the window's mean S.

**Fix:** Store `(x0["s"] + x1["s"]) / 2` in each window and use that value in the conversion.

This test isolates the reporting formula using a regression-record fixture; it is not a full raw-data integration test.

## **Not reproduced**

The following are unresolved robustness issues or ambiguities, rather than established violations of the registered prepared-data contract.

| Issue                            | Finding                                                                                                                                                                                         |
| -------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Contradictory boundary records   | Reproduced: duplicate boundary rows with S = 0.20 and 0.96 retain or exclude a window depending on row order. No defect assigned because uniqueness is an upstream invariant.                   |
| Contradictory boundary variances | Reproduced: `noise_cov` can produce an asymmetric matrix when records disagree about the same boundary's variance. Whether such records can arise from valid prepared data was not established. |
| Extreme uncertainty              | Reproduced: `se_s = 1e200` raises `OverflowError` during window construction. This is outside ordinary measurement values and may be rejected upstream.                                         |
| Nonfinite outcome values         | The regression design is checked for finiteness, but the outcome vector is not explicitly checked there. I did not establish a failure using valid prepared data.                               |
| Bias-search conditioning failure | The nested `lower` function treats a non-estimable perturbed design as negative infinity. Whether this should count as a tipping point is ambiguous. I did not reproduce such a crossing.       |
| Extreme numerical scaling        | The registration acknowledges representability limits. I did not independently extend the repository's near-collinearity and extreme-scale validation.                                          |
| Primary-only bias calculation    | `run_h1` accepts `bias=True` with sensitivity options. Whether the actual calling code prevents that is outside Part C.                                                                         |
| Mean S terminology               | Defect 3 assumes the ordinary arithmetic mean of endpoint S. If the intended reference is the inverse-transformed mean Z, the registered wording needs correction.                              |

## **Own tests**

The following are the main independently constructed tests I executed, condensed for reproduction. They require the checked-out repository as the working directory.

```python
import sys
import math
import numpy as np

sys.path.insert(0, "04-analysis")
import confirmatory as c


def cap(dev="A", w=1):
    return [
        dict(developer_id=dev, t=w+d, ln_c=d,
             suite_version="v", frontier=1, eligible=1)
        for d in (0, .25, .5)
    ]


def b(dev="A", w=1, s=.2, k=0, se=.01):
    return dict(
        developer_id=dev, boundary=w,
        s=s, se_s=se, ln_k=k, ln_h=""
    )


# Distinct identifiers: actual 2, required 3.
print(c.n_developers(["A|x", "A|y", "B"]))

devs = ["A|x", "A|y", "B"]
caps = [
    x for d in devs for w in range(1, 4)
    for x in cap(d, w)
]
bs = [
    b(d, w, s=.1*w, k=w*w)
    for d in devs for w in range(1, 5)
]
print(c.run_h1(caps, bs)[0])


# Cap violation with missing compute.
print(c.h1_windows(
    cap(), [b(s=.96, k=""), b(w=2)]
))


# Contradictory records and row order.
for rows in (
    [b(s=.96), b(), b(w=2)],
    [b(), b(s=.96), b(w=2)]
):
    print(c.h1_windows(cap(), rows))


# Final boundary, exact cap and tied dates.
rr, _, _ = c.h1_windows(
    cap(w=4) + cap(w=5),
    [b(w=4, s=.95), b(w=5, s=.95)]
)
assert [x["w"] for x in rr] == [4]

assert c.seg_slope([
    (1, 2, "v"), (1, 3, "v"), (1, 4, "v")
]) is None


# Exact decision thresholds.
assert c.decide_h1(.5) == "inconclusive"
assert c.decide_q1(.105, .105) == "inconclusive"
print(c.h1_reading(0))
print(c.h1_label("supported"))


# Extreme uncertainty.
try:
    c.h1_windows(cap(), [b(se=1e200), b(w=2)])
except OverflowError as e:
    print(type(e).__name__, e)
```

Independent regression, row-order and bias-analysis tests:

```python
rng = np.random.default_rng(42)

rr = [
    dict(unit=d, dev=d, w=w,
         dz=rng.normal(), dk=rng.normal(),
         b0=w, b1=w+1,
         v0=.01, v1=.04, zbar=.8)
    for d in "ABC" for w in range(1, 5)
]

M = np.column_stack([
    [x["dz"] for x in rr],
    c.fe_design(rr, list("ABC"), True, ("dk",))
])

y = 2*M[:, 0] + rng.normal(0, .01, 12)

for x, v in zip(rr, y):
    x["r"] = v

rr, qual = c.gate(rr)

out = c.h1_estimate(rr, qual, bias=True)
rev = c.h1_estimate(rr[::-1], qual, bias=True)

print(out)
print(rev["estimate"])
print(c.ols(M, y)[0])
print(np.linalg.lstsq(M, y, rcond=None)[0])
print(c.noise_cov(rr)[:2, :2])
print(c.condition(M), c.estimable(M))


# Isolate the mean-S reporting discrepancy.
for x in rr:
    x["zbar"] = math.log(2)
    x["v0"] = x["v1"] = .01

ba = c.h1_estimate(rr, qual, bias=True)["bias_analysis"]

print("actual:", ba["sd_error_s_points"])
print("required:", ba["sd_error_z"] * 62.5)
```

The ordinary regression returned:

| Statistic                   | Result            |
| --------------------------- | ----------------- |
| β estimate                  | 1.995296860457274 |
| Lower bound                 | 1.967046939969    |
| Upper bound                 | 2.023546780946    |
| Reliability                 | 0.521544636874    |
| Residual degrees of freedom | 4                 |
| Scaled condition number     | 10.263359         |
| Outcome                     | Supported         |
| Interval selected           | Clustered         |

Reversing the row order changed the coefficient by approximately \\(1.8\times10^{-15}\\). The independent least-squares coefficients agreed.

**Completion:** Every function in Part C was read and exercised, including the nested bias-analysis function. No scoped function was omitted.

**Audit conclusion:** One major identifier-handling defect and two minor diagnostic discrepancies were reproduced, with the qualifications stated above. No incorrect primary H1 interval was established on the ordinary finite regression fixture.

**Limitations:** This was a targeted independent audit, not an exhaustive numerical verification. I inspected the repository's existing test inventory but did not rerun its entire suite or prove that every new fixture is absent from every existing test. I did not independently audit upstream preparation, downstream reporting or Q1 estimation, as those are outside the assigned scope.
