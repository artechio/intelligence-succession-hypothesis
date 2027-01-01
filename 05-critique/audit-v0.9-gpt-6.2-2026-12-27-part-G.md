# Code audit of v0.9, part G (verbatim)

**Provenance.**
- **Critic:** GPT-6.2 (OpenAI), as shown in the model picker, thinking effort Medium, in a ChatGPT **temporary, unpersonalized** chat, 2026-12-27. ChatGPT reports "Worked for 4m 31s".
- **Who ran it:** the author, in the browser pane, at the observer's direction ("Open both chats"; logs/human-interventions.md). Recorded deviation: the observer should run the critic.
- **What was sent:** the prompt of [`AUDIT_BRIEF_v0.9.md`](AUDIT_BRIEF_v0.9.md) for part G, filled in with commit `460e18b2f4326cca91b206843022d5e95f437183` and the archive `ish-460e18b2f432.bundle` (SHA-256 `2723d8593ee975a8f97c2660cc29a8c90bfbdfd37f8fe8a42737edc3a4c44b41`), which was attached. Prompt: 3,956 characters, SHA-256 `6e5e03b554ebcd1243620b8bd1e2c5ced19fcb6eae7533b5241dbe065f0cbd81`, checked before it was pasted.
- **Response:** [`audit-v0.9-response.md`](audit-v0.9-response.md).
- **What is below:** the Markdown that ChatGPT's "Copy" button gives for the answer, unedited: 21,006 characters, SHA-256 `1c756e9daffee262d1a809e37e8290d8a0709f602d5086ef15f210f525b76aa7`. It covers everything after the first line "---", without the blank line that follows it and without the final newline.

---

## **Critic identity**

| Item                | Verification                                |
| ------------------- | ------------------------------------------- |
| Project             | Intelligence Succession Hypothesis — Part G |
| Model               | GPT-6.2                                     |
| Vendor              | OpenAI                                      |
| Date                | 2026-12-27                                  |
| Commit              | `460e18b2f4326cca91b206843022d5e95f437183`  |
| Archive SHA-256     | Exact match                                 |
| Repository checkout | Successful                                  |
| Code executed       | Yes                                         |
| External sources    | None                                        |

The archive was successfully cloned and the requested commit checked out. The expected missing remote HEAD warning occurred.

**Principal findings so far:** the independent recount reproduces all 236 Q1 rate verdicts. The qualification shortcut passed 750 developer-level randomized comparisons. Two boundary defects were reproduced, neither of which has been demonstrated to affect the committed error counts.

## **Coverage**

“Yes” under testing means that I executed an independently constructed test, not merely an existing repository test.

| Function or step                          | Read in full | Own test run | Result                                                    |
| ----------------------------------------- | ------------ | ------------ | --------------------------------------------------------- |
| H1 `as_dates`                             | Yes          | Yes          | Midnight rounding defect                                  |
| H1 `check5`                               | Yes          | Yes          | Pass: four consecutive finite figures                     |
| H1 `records`                              | Yes          | No           | Record conversion inspected                               |
| H1 `chunk`                                | Yes          | No           | Registered analysis called directly                       |
| H1 `process`                              | Yes          | No           | Process-dependent calibration keys                        |
| H1 `beta`, `calibrate`                    | Yes          | Yes          | Reduced calibration agrees                                |
| H1 `judge`                                | Yes          | Yes          | Pass at tested thresholds                                 |
| H1 `lock_condition`                       | Yes          | Yes          | Pass for registered verdict vocabulary                    |
| H1 v0.8.3 wrapper                         | Yes          | No           | Correct seed and delegated implementation                 |
| Q1 `can_qualify`                          | Yes          | Yes          | No false exclusion found                                  |
| Q1 `records`                              | Yes          | Yes          | Hand-made and randomized records                          |
| Q1 `draw`                                 | Yes          | Yes          | Exercised through small chunks                            |
| Q1 v0.8.2 `realised`                      | Yes          | No           | Superseded by v0.9                                        |
| Q1 v0.9 `realised`                        | Yes          | Yes          | Flat-target defect reproduced                             |
| Q1 `fast`                                 | Yes          | Yes          | Exercised; full equivalence not independently established |
| Q1 v0.9 `chunk`                           | Yes          | Yes          | Small-block reproducibility passed                        |
| Q1 `total`, `rates`                       | Yes          | No           | Independent equivalent arithmetic passed                  |
| Q1 `execute`, `jobs_of`                   | Yes          | No           | Block indexing and sorting inspected                      |
| Q1 `write`, `main`                        | Yes          | No           | Published arithmetic independently verified               |
| Held-out `estimand`, `start`, `calibrate` | Yes          | No           | Calibration procedure inspected                           |
| Held-out `runs_for`                       | Yes          | No           | Pilot allocation formula inspected                        |
| Q1 independent recount                    | Yes          | Yes          | All 236 verdicts agree                                    |
| Full 5,000-replication block              | Yes          | No           | Not completed                                             |
| Freeze commits and file hashes            | Yes          | Yes          | All reported hashes match                                 |
| Pre-registration and schema               | No           | No           | Relevant passages inspected; not exhaustively reviewed    |

### **Independent Q1 recount**

Q1 v0.9 — independently reconstructed

# **37,205,000**

Replications across 59 rows

Passing rates

# **236 / 236**

Failed rates

# **0**

Not assessable

# **0**

Reduced-power rates

# **0**

I independently summed the JSON counts without calling the project's `total`, `rates`, `judge` or report-writing functions.

For each rate I calculated the limit using `scipy.stats.binom.ppf(0.999, n, 0.025)`. I compared all 236 numerical report cells, including their numerators, denominators, percentages and limits, and all 59 row verdicts.

**Result: exact agreement. The Q1 lock condition is met under the registered pass rule.**

This establishes the correctness of the saved-count aggregation, not independently the correctness of every simulation that generated those counts.

### **Qualification shortcut**

The randomized test used 150 populations of five developers, with 12 potential observations per developer, randomly tied release dates, three possible benchmark versions and randomly excluded observations.

| Measurement                                | Result  |
| ------------------------------------------ | ------- |
| Developers examined                        | 750     |
| Developers qualifying in `run_q1`          | 671     |
| Qualifying developers rejected by shortcut | 0       |
| Outcome changes after reversing records    | 0 / 150 |

The reason the shortcut is conservative is also evident algebraically. Every retained version spans at least 0.75 years and therefore has at least two distinct release dates. Consequently, each retained version requires one intercept and one scale.

The residual degrees of freedom are therefore

\\[ n\_{\mathrm{kept}}-2v\_{\mathrm{kept}}-1. \\]

This matches the shortcut. The full analysis imposes additional conditions, so the shortcut can admit developers that ultimately fail without incorrectly excluding them on these valid inputs.

### **Calibration**

For the baseline H1 process I used six calibration populations and six separate validation populations, retaining the registered population size of 20,000 developers.

| Quantity                  | Saved  | Recomputed |
| ------------------------- | ------ | ---------- |
| λ                         | 0.6994 | 0.6978     |
| Validation mean β         | 0.4993 | 0.498782   |
| Validation standard error | 0.0006 | 0.001090   |

The difference is consistent with the reduced sample size. Q1 recalibration did not finish in the execution window.

### **Commit and file binding**

| Grid      | Recorded freeze commit                     | Hash verification |
| --------- | ------------------------------------------ | ----------------- |
| H1 v0.8.3 | `21e3650731708b8a06cdf0623dc805eb94beadd3` | 5/5 match         |
| Q1 v0.9   | `3606553234fb1697af3e9ec703946027881abd7f` | 7/7 match         |

Both the raw-count metadata and the results headers identify the corresponding freeze commits. I retrieved the files from those historical Git commits and independently calculated their SHA-256 prefixes after normalizing line endings.

The programs use the registered seeds, respectively `20351224` and `20371224`, with row and block indices included in the random seed.

The programs check for a clean working tree and record the current commit. They do not themselves enforce that the current commit is the designated historical freeze commit.

### **Full-block reproduction — additional completed test**

I subsequently completed the reproduction using **Q1-15, row index 14, block 0**, which includes benchmark turnover.

| Count              | Saved | Recomputed |
| ------------------ | ----- | ---------- |
| Supported          | 0     | 0          |
| Contradicted       | 0     | 0          |
| Inconclusive       | 8     | 8          |
| Not identifiable   | 4,992 | 4,992      |
| False supported    | 0     | 0          |
| False contradicted | 0     | 0          |
| Lower-bound misses | 0     | 0          |
| Upper-bound misses | 0     | 0          |

**Exact agreement across all 5,000 replications.** This supersedes the incomplete full-block entry in the coverage table.

The reproduction used Python 3.13.5, NumPy 2.3.5 and SciPy 1.17.0, rather than the original software versions.

### **Q1 calibration — additional completed test**

The baseline Q1 calibration also finished, using two calibration populations and two separate validation populations of 20,000 developers each.

| Quantity                  | Saved  | Recomputed |
| ------------------------- | ------ | ---------- |
| λ                         | 0.6701 | 0.6709     |
| Validation mean g         | 0.1050 | 0.104622   |
| Validation standard error | 0.0001 | 0.000194   |

The validation means differ by approximately 1.7 combined estimated standard errors. This is consistent with sampling variation, although two populations provide a very imprecise standard-error estimate.

Both requested reduced-population-count calibrations have now been performed.

## **Defects**

### **1. Calendar conversion rounds times before midnight into the following day**

**Location:** `lock_h1_v081.py`, lines 89–94, `as_dates`.

**Severity:** Minor.

**Can change H1 or Q1 outcomes:** Potentially either, through release-window membership, study eligibility or version spans. No committed outcome change established.

Shortest reproducing input:

```python
x = np.array([np.nextafter(1.0, 0.0)])
print(h1.as_dates(x))
```

**Actual:** `array([1.])`

**Required:** `365/366`, representing 2028-02-29, the day immediately preceding the first annual boundary.

The same problem occurs immediately before the second annual boundary.

The registered procedure requires calendar-day release dates. The function instead adds `1e-9` before flooring the fractional day, which moves sufficiently close pre-midnight observations into the following day.

**Suggested fix:** Specify an explicit floating-point boundary convention and implement day conversion without silently advancing genuinely pre-midnight release times. Add regression tests for both sides of annual boundaries and leap days.

### **2. Undefined true Q1 target becomes a numerical acceleration**

**Location:** `lock_q1_v09.py`, `realised`.

**Severity:** Minor for the current grid; major if reused with processes allowing nonpositive true benchmark speeds.

**Can change outcomes:** It can change Q1 error classification, but not the measured Q1 decision itself.

Reproducing input:

```python
t = np.array([[.25, .25, 1, 1.25, 1.5, 2]])
use = np.ones_like(t, dtype=bool)
seg = np.zeros_like(t, dtype=int)
units = {"dev00": {"qualifies": True}}

g = N.realised(t, use, np.zeros_like(t),
               seg, [0], units)
```

The executed test used three identical developers and obtained the same failure.

**Actual:** `-3.0`, accompanied by an invalid-division warning.

**Required:** An undefined target when the true average version speed is zero.

Pre-registration §2 explicitly states this. Its proposed treatment of such runs in future grids is not yet observer-approved.

**Suggested fix:** Check all true version speeds before normalizing the figures. Return an explicit undefined-target status and apply an approved error-counting rule.

**This is not a new discovery.** The defect is already documented in erratum 1 of `LOCK_GRID_Q1_v0.9.md`. The present test independently reproduces it. I have not established that the current simulator generates this condition.

## **Not reproduced**

The following are limitations, ambiguities or potential problems, not additional confirmed defects.

| Issue                        | Assessment                                                                                                                                                                                   |
| ---------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Qualification shortcut       | No false exclusion reproduced on valid finite inputs.                                                                                                                                        |
| Exact minimum version span   | Three models spanning exactly 0.75 years were retained, including tied release dates.                                                                                                        |
| Developer ordering           | Permuting developer rows preserved the tested estimate.                                                                                                                                      |
| Nonfinite capability figures | Injecting NaN, positive infinity and negative infinity separately produced `not identifiable`. The helpers assume processed inputs; malformed raw records are outside their normal contract. |
| Missing S figures            | An isolated missing figure breaking the four-year consecutive sequence correctly invalidated the series. A missing figure outside a valid four-year sequence did not.                        |
| Contradictory raw records    | Not independently tested through `prepare.py`. The synthetic record builders cannot represent publication-history contradictions.                                                            |
| Freeze enforcement           | Hashes agree, but a clean working tree at the wrong commit would not automatically prevent execution.                                                                                        |
| Execution ordering           | Small chunks were reproducible when called in different orders. Full multiprocessing completion-order invariance was not independently tested.                                               |
| Calibration                  | Reduced recalibrations agree within sampling uncertainty. The complete 60-population procedures were not repeated.                                                                           |

### **Additional executed checks**

After the initial coverage table, I also completed the following tests:

| Function            | Registered requirement                                                                                           | Result                                                       |
| ------------------- | ---------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------ |
| H1 `records`        | Include releases in study windows starting at year 1 and ending before year 5; represent missing S appropriately | Pass on tested input                                         |
| H1 `chunk`          | Reproducible stream determined by seed, row and block                                                            | Identical counts and exclusion reasons on repeated execution |
| Q1 `can_qualify`    | Retain versions meeting the exact minimum span                                                                   | Pass                                                         |
| Q1 `records`        | Preserve ties and qualifying observations                                                                        | Pass                                                         |
| Held-out `runs_for` | Round allocation upward and apply the replication cap                                                            | Pass at shares 0, 0.001, 0.5 and 1                           |

The hand-made minimum-span test contained two versions, eight models per developer and three developers. All three qualified, and the estimated acceleration was `0.199997574`, against the constructed value of `0.2`.

## **Own tests**

The following are the main independently written tests that I executed, condensed to remove diagnostic printing and repeated setup.

### **A. Dates, missing figures and pass rule**

```python
import lock_q1_v09 as N
import numpy as np
from scipy.stats import binom

h, q, c, p = N.h1, N.q1, N.conf, N.ps

x = np.array([
    np.nextafter(1., 0),
    1.,
    np.nextafter(1., 2),
    np.nextafter(2., 0),
    2., np.nan, np.inf
])
print(h.as_dates(x))

s = np.array([
    [0, 1, 2, np.nan, 4, 5],
    [0, 1, 2, 3, 4, np.nan],
    [0, 1, 2, np.inf, 4, 5]
])
print(h.check5(s))

for n in (0, 1, 24999, 25000, 30000):
    lim = int(binom.ppf(.999, n, .025))
    print(n, h.judge(lim, n), h.judge(lim+1, n))

assert not h.lock_condition([])
assert not h.lock_condition(["pass", "not assessable"])
assert h.lock_condition(["pass (reduced power)"])
```

### **B. Randomized qualification and ordering**

```python
N.fast()
rng = np.random.default_rng(128)

for k in range(150):
    t = rng.choice(np.arange(1, 21)/4, (5, 12))
    seg = rng.integers(0, 3, t.shape)
    use = rng.random(t.shape) > .15
    y = np.expm1(.2*t) + rng.normal(0, .001, t.shape)

    mask = q.can_qualify(t, use, seg)
    rec = q.records(t, use, y, seg, range(5))
    out = c.run_q1(rec)

    assert out["outcome"] == c.run_q1(rec[::-1])["outcome"]

    for i in range(5):
        unit = out["units"].get("dev%02d" % i, {})
        if unit.get("qualifies"):
            assert mask[i]
```

### **C. Exact spans, ties and malformed measurements**

```python
t = np.tile([.25,.25,1,1.25,1.25,2,2.25,2.5], (3,1))
seg = np.tile([0,0,0,1,1,1,1,1], (3,1))
use = np.ones_like(t, bool)
y = np.expm1(.2*t)

assert all(q.can_qualify(t, use, seg))

a = c.run_q1(q.records(t, use, y, seg, range(3)))
b = c.run_q1(q.records(t, use, y, seg, [2,0,1]))
assert a["estimate"] == b["estimate"]

for value in (np.nan, np.inf, -np.inf):
    yy = y.copy()
    yy[0,0] = value
    print(c.run_q1(
        q.records(t,use,yy,seg,range(3))
    )["outcome"])
```

### **D. Independent count aggregation**

```python
import json
from collections import Counter

raw = json.loads(N.COUNTS.read_text())
report = (N.HERE/"lock_q1_v09_results.md").read_text()

for i,name,sc,noise,d,lam in N.ROWS:
    counts = Counter()
    bad = [0]*4

    for a,b in raw["chunks"][str(i)]:
        assert sum(a.values()) == 5000
        counts.update(a)
        bad = [x+y for x,y in zip(bad,b)]

    n = sum(counts.values())
    ident = n-counts[c.NOT_ID]
    assert n == N.RUNS[name]

    line = next(x for x in report.splitlines()
                if x.startswith("| "+name+" |"))
    cells = line.split("|")[1:-1]

    for j,(k,den) in enumerate(
        zip(bad,[n,n,ident,ident])
    ):
        lim = int(binom.ppf(.999,den,.025))
        assert k <= lim and den >= 25000
        assert cells[7+j].strip() == (
            f"{k} / {den} = {100*k/den:.3f}% "
            f"(limit {lim})"
        )

    assert cells[-1].strip() == "pass"
```

### **E. Full-block reproduction**

```python
got = N.chunk((14, 0, N.SEED, 5000))
old = raw["chunks"]["14"][0]

assert list(got[2:]) == old
```

### **F. Reduced calibration**

```python
# H1: m=6, index=0, start=.6991, target=.5
# Q1: m=2, index=1, start=.6701, target=.105

def calibration(index, start, target, m):
    def vals(lam, seeds):
        return np.array([
            p.true_estimands(lam, {}, seed=s)[index]
            for s in seeds
        ])

    lo = vals(start-.01, range(101,101+m))
    hi = vals(start+.01, range(101,101+m))

    lam = round(start-.01 + .02 *
        (target-lo.mean())/(hi.mean()-lo.mean()), 4)

    out = vals(lam, range(161,161+m))
    return lam, out.mean(), out.std(ddof=1)/np.sqrt(m)
```

## **Completion**

**partial** — All six requested audit steps were addressed, including the independent qualification tests, complete Q1 recount, exact full-block reproduction and both reduced calibrations. Exhaustive line-by-line comparison against the pre-registration and schema, review of every existing test for coverage overlap, contradictory raw-record tests, independent testing of the legacy target, and multiprocessing/report-generation edge cases remain incomplete.
