# Review of the final version, part C: the analysis code, GPT-6.2, 2026-12-30 (verbatim)

**Provenance.** One temporary, unpersonalized ChatGPT chat for this part, 2026-12-30, GPT-6.2, thinking effort Medium. ChatGPT reports "Worked for 1m 49s". The author (Claude Opus 5.6) ran it at the observer's direction ("submit the final methodology for independent review"); the observer should run the critic (deviation).
- **What was sent:** the prompt for part C of the [brief](REVIEW_BRIEF_v0.9_FINAL.md) at commit `861c971edb4b215e9f7835dc8dd20df8ea6cf550`, filled in. Nothing else was sent.
- **Attached:** `ish-final-861c971edb4b.zip`, 1,582,043 bytes, SHA-256 `c1a5218b2550965533d600e4fe4add56198c022163237919c9fcf9fda37ccb91`: the repository's files at that commit and the difference from commit `c8fd713`.
- **What is below:** the Markdown that ChatGPT's "Copy" button gives for the answer, unedited except that line ends are LF: 11,884 characters, SHA-256 `2210beedb4355d06a2f88f606938128901387d2f39cff19dac2df34f2f6e577a`. It covers everything after the first line "---", without the blank line that follows it and without the final newline.

---

## **Critic identity**

- **Model:** GPT-6.2
- **Vendor:** OpenAI
- **Date:** 2026-12-30
- **Commit:** `861c971edb4b215e9f7835dc8dd20df8ea6cf550` (as declared in the archive description)
- **Part:** C — Analysis code
- **Code execution:** Available; Python code executed.
- **Archive integrity:** SHA-256 matches exactly. Archive successfully unpacked.
- **Review independence:** Only the supplied archive is used. No external sources or confirmatory data.

The archive contains no Git history, which prevents the historical comparison in `check_outcome_path.py` from completing.

## **Verdict**

**Ready after minor changes.**

The primary H1 and Q1 calculations agree with my independent implementations on all six constructed datasets. The simulation parity test passes all 1,800 replications. I reproduced two reporting defects, neither of which changes the primary statistical decisions; however, this review is partial, and I cannot certify the entire analysis code.

## **Findings**

### **C1 — Q1's drift table omits the mandatory conditional outcome label**

- **Place:** `confirmatory.py`, `report()`, approximately lines 1220–1234; sections 6.3 and 7.3.
- **Severity:** minor.
- **MUST be fixed before lock:** yes.
- **Changes H1 or Q1 outcome:** no.

**Input:** Three developers, each with six observations on one version, at times 0.2, 0.5, 1, 2, 3 and 4 years. Their capability follows the registered exponential growth model with g = 0.11.

**Reproduced report:**

| Error       | Benchmark            | Tipping share | Answer then  |
| ----------- | -------------------- | ------------- | ------------ |
| Steady      | Understates progress | 5.0%          | contradicted |
| Speeding up | Overstates progress  | 1.5%          | contradicted |

Section 6.3 requires every identifiable Q1 outcome to carry its assumption. The primary results table does this, but the drift table prints the internal outcome string directly.

**Required result:** Use `q1_label(x["outcome"])` rather than the unqualified outcome, or explicitly state in the table heading that each outcome assumes no remaining shared benchmark drift after the specified correction.

This does not challenge the observer's acceptance of shared drift as a limitation. It concerns implementation of the condition attached to that acceptance.

### **C2 — Rounding can conceal why a result passes its threshold**

- **Place:** `confirmatory.py:1172`, `fmt_interval()`.
- **Severity:** minor.
- **MUST be fixed before lock:** recommended.
- **Changes H1 or Q1 outcome:** no; it changes the reader's ability to verify it.

**Shortest reproduced input:**

```python
d = dict(estimate=.1054, lo=.1051, hi=.1057)
print(fmt_interval(d))
print(decide_q1(d["lo"], d["hi"]))
```

**Actual result:**

```plaintext
0.105 [0.105, 0.106]
supported
```

The displayed interval appears to include the threshold, although the unrounded lower bound is strictly above it. A reader applying section 6.3 to the published numbers would obtain an inconclusive result.

The decision itself is correct. The presentation is misleading at this precision.

**Required wording or implementation:** Increase the displayed precision when rounding obscures the relationship between a bound and the decision threshold. At minimum, state that decisions use unrounded bounds and provide those bounds alongside threshold-adjacent results.

The same issue can arise around H1's thresholds of 0 and 0.5.

## **Answers**

**1. Code versus registered text.** The primary procedures agree on window construction, minimum observation counts, fixed effects, the H1 gate, the wider-of-two interval, Q1's version rule, grid search, scale normalisation and strict decision inequalities in the inspected cases. I found no reproduced primary calculation defect. Sensitivity analyses and descriptive reporting were inspected but not exhaustively tested. C1 is a reproduced departure from the reporting rules.

**2. Independent recomputation.** I implemented ordinary least squares and the classical and CR1 clustered intervals independently for H1. For Q1, I explicitly fitted the registered regression at each of the 1,201 grid points using `numpy.linalg.lstsq`, followed by parabolic refinement and a developer-level t interval.

H1 results:

| Constructed β | Independent estimate | Independent 95% interval | Script outcome |
| ------------- | -------------------- | ------------------------ | -------------- |
| 0.0           | 0.000721             | [−0.030907, 0.032349]    | Inconclusive   |
| 0.5           | 0.500721             | [0.469093, 0.532349]     | Inconclusive   |
| 1.0           | 1.000721             | [0.969093, 1.032349]     | Supported\*    |

Q1 results:

| Constructed mean g | Independent estimate | Independent 95% interval | Script outcome |
| ------------------ | -------------------- | ------------------------ | -------------- |
| −0.19              | −0.190004            | [−0.214846, −0.165162]   | Contradicted†  |
| 0.11               | 0.110000             | [0.085158, 0.134842]     | Inconclusive†  |
| 0.31               | 0.310003             | [0.285161, 0.334845]     | Supported†     |

\* Under H1's attribution assumption.

† Assuming no shared benchmark drift.

All estimates and interval bounds agree with the production script to within 10⁻¹². My independent Q1 tests use one suite version; they do not independently validate the multi-version normalisation.

**3. Can the report mislead?** Yes. C2 demonstrates a numerical presentation that obscures the decision rule. C1 demonstrates omission of a mandatory qualification. The empty-data report completes successfully. I did not reproduce a false primary estimate or outcome.

**4. Required tests.** Both requested scripts were executed, unmodified.

**test_against_simulation.py**

PASS

Replications

# **1,800**

Skipped replications

# **0**

H1 mismatches

# **0**

Q1 mismatches

# **0**

H1 exclusion-count mismatches: 0. File-based route matches. Manifest verification rejects changed data, changed code and an unapproved manifest.

**check_outcome_path.py**

Blocked — missing Git history

The historical comparison at line 88 terminates with Git exit status 128.

The simulation test exercised these outcomes:

**H1**

Supported\*

9 (0.5%)

Inconclusive

651 (36.2%)

Not identifiable

1,140 (63.3%)

**Q1**

Supported†

98 (5.4%)

Contradicted†

196 (10.9%)

Inconclusive†

1,313 (72.9%)

Not identifiable

193 (10.7%)

Outcome-path coverage, not an independent estimate of statistical error rates or study power. Conditional labels apply as above.

The blocked test attempted:

```bash
git show 21e3650:04-analysis/confirmatory.py
```

The required historical object is absent from the archive. I did not fabricate Git history or bypass the comparison to obtain a pass.

## **Attempts that failed**

The following attempts did not reveal a defect:

- Independent H1 calculation below, at and above the registered threshold.
- Independent reconstruction of the CR1 variance and wider-of-two interval.
- Independent Q1 calculation producing each of its three identifiable outcomes.
- Generating a complete report from empty capability and boundary datasets.
- Running the full simulation parity test.
- The parity test's checks against changed data, changed code and an unapproved manifest.

The parity test also reproduced the already documented discrepancy of 559 windows retained only by the simulator because validity check 5 is not simulated. It produced no outcome or exclusion-accounting mismatch under the test's registered expectations. I do not report this as a new finding.

## **Not reproduced**

Three areas warrant further checking. These are suspicions or rule ambiguities, **not established defects**.

- **Sensitivity 10:** H1 clusters by developer-version unit rather than original developer. Section 6.1 specifies developer clustering, while section 6.5 changes the analysis unit. It should be explicit whether versions of the same developer are treated as separate error clusters. I did not reproduce a resulting interval or outcome difference.
- **Section 7.3:** The report presents primary and secondary Q1 outcomes in separate locations. I did not establish whether every disagreement is explicitly identified as the registered synthesis requires, or whether that requirement is reserved for the subsequent written conclusions.
- **Section 4.1:** The descriptive release-interval calculation removes duplicate release dates and omits the middle interval from the half-period comparisons when the number of intervals is odd. The text does not fully specify these conventions. They may be reasonable, but should be checked against the intended descriptive quantity.

I found no basis in the completed tests for reopening the observer's 19 accepted limits.

## **Not covered**

I did not complete:

- An exhaustive line-by-line comparison of every function with sections 4, 6 and 7.
- Independent multi-version Q1 recomputation, including version-scale invariance.
- Numerical testing of every sensitivity analysis.
- Exhaustive testing of the H1 bias diagnostic and the ECI bend transformations.
- Every branch of the Markdown report.
- Historical outcome-path verification, because the required Git objects are absent.

I read `KNOWN_LIMITS.md` in full. I inspected the primary analysis functions, sensitivity dispatch, descriptive calculations and principal reporting functions. I did not exhaustively reread the previous critiques or independently verify every simulation claim in section 6.6.

## **Own tests**

The essential independent H1 calculation was the following. I used three developers with four windows each, three capability observations per window, varying S and compute growth, developer and year effects, and small seeded residual errors.

```python
import numpy as np
from scipy.stats import t

def independent_h1(X, y, developer):
    n, p = X.shape
    V = np.linalg.inv(X.T @ X)
    b = V @ X.T @ y
    e = y - X @ b

    groups = np.unique(developer)
    G = len(groups)

    scores = np.array([
        X[developer == d].T @ e[developer == d]
        for d in groups
    ])

    classical = (e @ e) / (n - p) * V
    clustered = (
        G / (G - 1) * (n - 1) / (n - p)
        * V @ scores.T @ scores @ V
    )

    h = max(
        t.ppf(.975, n-p) * np.sqrt(classical[0, 0]),
        t.ppf(.975, G-1) * np.sqrt(clustered[0, 0])
    )

    return b[0], b[0] - h, b[0] + h
```

The independent single-version Q1 fit:

```python
def independent_q1(times, y):
    tau = np.asarray(times) - 2.5
    grid = np.linspace(-3, 3, 1201)
    rss = []

    for g in grid:
        u = np.expm1(g*tau)/g if g else tau
        X = np.column_stack([np.ones(len(tau)), u])
        b = np.linalg.lstsq(X, y, rcond=None)[0]
        rss.append(np.sum((y-X@b)**2))

    i = np.argmin(rss)
    if i == 0 or i == len(grid)-1:
        return None

    l, m, r = rss[i-1:i+2]
    return grid[i] + .005*(l-r)/(2*(l-2*m+r))
```

The Q1 datasets were generated using:

```python
times = np.array([.2, .5, 1., 2., 3., 4.])

for g in [-.2, .1, .3]:
    fits = []
    for d in range(3):
        gd = g + .01*d
        y = (d+1)*np.expm1(gd*(times-2.5))/gd
        fits.append(independent_q1(times, y))

    mean = np.mean(fits)
    h = t.ppf(.975, 2)*np.std(fits, ddof=1)/np.sqrt(3)
    print(mean, mean-h, mean+h)
```

These are independent numerical checks on well-conditioned, qualifying designs, not replacement implementations for every registered gate or numerical safeguard. I chose these synthetic designs myself, without using confirmatory observations.

## **Completion**

**partial** — six independent primary numerical comparisons completed, two reporting defects reproduced, simulation parity passed; exhaustive code comparison, remaining sensitivity tests and historical outcome-path verification are missing.
