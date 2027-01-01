"""The registered confirmatory analysis (pre-registration v0.8, section 6).

Reads the frozen data set made by 03-data/scripts/prepare.py, checks it and the
code against the manifest (section 5.3), and runs:

    H1   section 6.1: yearly windows, slopes with an intercept per suite
         version, gate, fixed-effects regression, the wider of the classical
         and the developer-clustered interval, decision rule
    Q1   section 6.2: figures divided by the industry's average speed on their
         suite version, then a per-developer fit of g with an intercept and a scale per
         suite version (v0.8: short-lived versions dropped), interval across
         developers
    6.5  the sensitivity analyses
    after the v0.8 re-review (observer's decisions, 2026-12-22; report only,
         no outcome changes): H1's outcome named "supported under H1's
         attribution assumption", the H1 bias analysis (section 6.1), the
         reading of a negative H1 interval (section 7.1), and what the Q1
         version rule drops (section 6.2)
    after the review of v0.9 (observer's decision, 2026-12-25; report only):
         Q1's outcome named with its assumption, "assuming no shared benchmark
         drift", and how large a drift would change it (sections 6.2, 6.3)
    4.1  what was observed, published whatever H1 and Q1 give (descriptive only)
    4    generations and intervals (descriptive only)

    python 04-analysis/confirmatory.py --approved-manifest SHA256 --data 03-data --out 04-analysis/results

This script must not be run on real data before the freeze. The one exception is the
trial run of prepare.py --freeze, which shows and keeps no result (section 5.3). Any difference
between it and section 6 is an error in one of them. Its primary H1 and Q1
calculations were checked against the simulation's procedure
(02-model/power_simulation.py) on simulated data, including suite turnover:
see 04-analysis/tests/test_against_simulation.py. That check shows the two
implementations agree; it does not show that either is statistically valid.
"""

import argparse
import csv
import json
import math
import sys
from pathlib import Path

import numpy as np
from scipy import stats

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "03-data" / "scripts"))
import prepare as prep  # noqa: E402

SESOI_BETA = 0.5
SESOI_Q1 = 0.105
S_CAP = 0.95
LEVEL = 0.95
WINDOWS = (1, 2, 3, 4)          # window w runs from boundary w to boundary w + 1
MIN_MODELS_WINDOW = 3
MIN_WINDOWS = 3                 # a developer qualifies with >= 3 eligible windows
MIN_DEVS = 3                    # gate for H1 and Q1: distinct developers
MIN_MODELS_Q1 = 6
Q1_MIN_VERSION_MODELS = 3              # v0.8 (section 6.2): a suite version counts for Q1 only
Q1_MIN_VERSION_SPAN = 0.75             # with at least 3 frontier models spanning 0.75 years
T_END = 5.0                     # L + 60 months in study years
NOT_ID = "not identifiable"
# v0.8 (observer's decision, 2026-12-22; GPT-6.2 re-review of v0.8, finding 1):
# the outcome coded "supported" is reported under this name (section 6.3).
H1_SUPPORTED_LABEL = "supported under H1's attribution assumption"
# v0.9 (observer's decision, 2026-12-25; GPT-6.2 review of v0.9, finding 2): every
# reported Q1 outcome except "not identifiable" carries this condition (section 6.3).
Q1_ASSUMPTION = "assuming no shared benchmark drift"
COND_MAX = 1e8                  # largest condition number of a design with scaled columns (section 6.1)
BIAS_K_MAX = 100.0              # bias analysis: largest k searched (section 6.1)


# ---------------------------------------------------------------- data

def load_processed(data_dir):
    d = Path(data_dir) / "processed"
    with open(d / "capability.csv", newline="", encoding="utf-8") as f:
        cap = list(csv.DictReader(f))
    for o in cap:
        o["t"] = float(o["t"])
        o["ln_c"] = float(o["ln_c"])
        o["ln_c_chain"] = float(o["ln_c_chain"])
        o["frontier"] = int(o["frontier"])
        o["eligible"] = int(o["eligible"])
    with open(d / "boundaries.csv", newline="", encoding="utf-8") as f:
        bnd = list(csv.DictReader(f))
    return cap, bnd


def boundary_table(bnd):
    """developer -> boundary -> dict(s, se_s, ln_k, ln_h); missing values are None."""
    out = {}
    for r in bnd:
        row = {}
        for c in ("s", "se_s", "ln_k", "ln_h"):
            v = r[c]
            row[c] = None if v in ("", None) else float(v)
        out.setdefault(r["developer_id"], {})[int(r["boundary"])] = row
    return out


def models_by(cap, by_version=False):
    """key -> (developer, sorted list of (t, ln C, suite version)) for frontier
    observations. The key is the developer, or (sensitivity 10) developer|version."""
    out = {}
    for o in cap:
        if o["frontier"] and o["eligible"]:
            key = "%s|%s" % (o["developer_id"], o["suite_version"]) if by_version else o["developer_id"]
            out.setdefault(key, (o["developer_id"], []))[1].append((o["t"], o["ln_c"], o["suite_version"]))
    for k in out:
        out[k][1].sort()
    return out


def seg_slope(pts):
    """Least-squares slope of ln C on t with an intercept per suite version;
    None unless >= 3 models and >= 1 residual degree of freedom."""
    n = len(pts)
    vs = sorted({p[2] for p in pts})
    if n < MIN_MODELS_WINDOW or n - len(vs) - 1 < 1:
        return None
    sxx = sxy = 0.0
    for v in vs:
        t = np.array([p[0] for p in pts if p[2] == v])
        y = np.array([p[1] for p in pts if p[2] == v])
        sxx += float(((t - t.mean()) ** 2).sum())
        sxy += float(((t - t.mean()) * (y - y.mean())).sum())
    return sxy / sxx if sxx > 0 else None


def n_developers(keys):
    return len({k.split("|", 1)[0] for k in keys})


# ---------------------------------------------------------------- H1

def h1_windows(cap, bnd, lagged=False, need_h=False, exclude_dev=None, by_version=False):
    """Eligible windows (section 6.1). Returns records, dropped counts and the
    number of windows with a computable slope (the denominator of the S-cap share)."""
    units, B = models_by(cap, by_version), boundary_table(bnd)
    recs, dropped = [], dict(no_slope=0, missing_s_or_k=0, s_cap=0, no_lag=0, missing_h=0)
    with_slope = 0
    for u, (dev, models) in sorted(units.items()):
        if dev == exclude_dev:
            continue
        for w in WINDOWS:
            pts = [p for p in models if w <= p[0] < w + 1]
            r = seg_slope(pts)
            if r is None:
                dropped["no_slope"] += 1
                continue
            with_slope += 1
            b0, b1 = (w - 1, w) if lagged else (w, w + 1)
            if b0 < 1:
                dropped["no_lag"] += 1
                continue
            bd = B.get(dev, {})
            x0, x1 = bd.get(b0), bd.get(b1)
            k0, k1 = bd.get(w), bd.get(w + 1)
            if (x0 is None or x1 is None or k0 is None or k1 is None
                    or None in (x0["s"], x1["s"], x0["se_s"], x1["se_s"], k0["ln_k"], k1["ln_k"])):
                dropped["missing_s_or_k"] += 1
                continue
            if x0["s"] > S_CAP or x1["s"] > S_CAP:
                dropped["s_cap"] += 1
                continue
            dh = None
            if need_h:
                if k0["ln_h"] is None or k1["ln_h"] is None:
                    dropped["missing_h"] += 1
                    continue
                dh = k1["ln_h"] - k0["ln_h"]
            z0, z1 = math.log(1 / (1 - x0["s"])), math.log(1 / (1 - x1["s"]))
            vs = sorted({p[2] for p in pts})
            recs.append(dict(unit=u, dev=dev, w=w, r=r, dz=z1 - z0, dk=k1["ln_k"] - k0["ln_k"],
                             dh=dh, b0=b0, b1=b1,
                             v0=(x0["se_s"] / (1 - x0["s"])) ** 2,
                             v1=(x1["se_s"] / (1 - x1["s"])) ** 2,
                             n_models=len(pts), versions=vs,
                             zbar=(z0 + z1) / 2, kbar=(k0["ln_k"] + k1["ln_k"]) / 2,
                             cbar=float(np.mean([p[1] for p in pts]))))
    return recs, dropped, with_slope


def gate(recs):
    """Units (developers, or developer|version in sensitivity 10) with >= 3
    eligible windows. The gate itself counts distinct developers."""
    counts = {}
    for r in recs:
        counts[r["unit"]] = counts.get(r["unit"], 0) + 1
    qual = sorted(u for u, c in counts.items() if c >= MIN_WINDOWS)
    return [r for r in recs if r["unit"] in qual], qual


def noise_cov(recs):
    """Error covariance of dZ (reported S errors): dZ error = e(b1) - e(b0) at
    the developer's boundaries. Used only for the descriptive reliability."""
    n = len(recs)
    om = np.zeros((n, n))
    for i, a in enumerate(recs):
        for j, b in enumerate(recs):
            if a["dev"] != b["dev"]:
                continue
            v = 0.0
            for ba, sa, va in ((a["b0"], -1, a["v0"]), (a["b1"], 1, a["v1"])):
                for bb, sb in ((b["b0"], -1), (b["b1"], 1)):
                    if ba == bb:
                        v += sa * sb * va
            om[i, j] = v
    return om


def fe_design(recs, qual, window_fe, extra=()):
    unit_d = np.array([[r["unit"] == u for u in qual] for r in recs], float)
    cols = [np.array([r[c] for r in recs], float)[:, None] for c in extra] + [unit_d]
    if window_fe:
        wins = sorted({r["w"] for r in recs})
        cols.append(np.array([[r["w"] == w for w in wins[1:]] for r in recs], float).reshape(len(recs), -1))
    return np.column_stack(cols)


def reliability(recs, Mz):
    """Descriptive reliability of dZ (section 6.1): 1 - expected noise variance
    from the reported standard errors / residual variance, net of the other
    regressors. The covariance (noise_cov: independent errors between boundaries)
    is assumed, not estimated. Not used in any decision (since v0.5)."""
    n, pz = Mz.shape
    dz = np.array([r["dz"] for r in recs])
    # the same rules as H1, degrees of freedom and conditioning: no reliability for a
    # design H1 would refuse (fifth GPT-6.2 re-review of v0.8, finding 3; sixth, finding 4)
    if n - (pz + 1) < 2 or not estimable(np.column_stack([dz, Mz])):
        return None
    U = np.linalg.svd(scaled(Mz)[0], full_matrices=False)[0]
    annih = np.eye(n) - U @ U.T
    res_z = annih @ dz
    var_z = res_z @ res_z / (n - pz)
    noise_var = np.trace(annih @ noise_cov(recs)) / (n - pz)
    return float(1 - noise_var / var_z) if var_z > 0 else None


def h1_estimate(recs, qual, window_fe=True, extra_h=False, sesoi=SESOI_BETA, bias=False):
    """Regression and decision (sections 6.1, 6.3)."""
    n = len(recs)
    extra = ("dk", "dh") if extra_h else ("dk",)
    Mz = fe_design(recs, qual, window_fe, extra)
    out = dict(n_windows=n, n_units=len(qual), units=qual, estimate=None, lo=None, hi=None,
               reliability=reliability(recs, Mz), outcome=NOT_ID)
    dz = np.array([r["dz"] for r in recs])
    M = np.column_stack([dz, Mz])
    p = M.shape[1]
    out["condition_number"] = condition(M)            # None: a zero column or a value not finite
    if n - p < 2:
        out["reason"] = "regression not estimable (degrees of freedom: %d windows, %d coefficients)" % (n, p)
        return out
    if not estimable(M):
        c = out["condition_number"]
        out["reason"] = ("regression not estimable (design rank-deficient or almost so: scaled condition number %s, "
                         "limit %.0e)" % ("infinite" if c is None else "%.1e" % c, COND_MAX))
        return out
    y = np.array([r["r"] for r in recs])
    units = np.array([r["unit"] for r in recs])
    coef, half, info = wider_interval(M, y, units)
    est = float(coef[0])
    out.update(estimate=est, lo=est - half[0], hi=est + half[0], df=n - p,
               coef_dk=float(coef[1]), interval_used=info[0], se_classical=info[1][0],
               se_clustered=info[2][0], n_clusters=info[3])
    if extra_h:
        out.update(coef_dh=float(coef[2]), coef_dh_lo=float(coef[2] - half[2]),
                   coef_dh_hi=float(coef[2] + half[2]))
    out["outcome"] = decide_h1(out["lo"], sesoi)
    out["reason"] = ""
    out["reading"] = h1_reading(out["hi"])
    if bias:
        out["bias_analysis"] = h1_bias_analysis(M, y, units, recs, sesoi)
    return out


def h1_label(outcome):
    """The name an H1 outcome is reported under (section 6.3)."""
    return H1_SUPPORTED_LABEL if outcome == "supported" else outcome


def h1_reading(hi):
    """v0.8 (observer's decision, 2026-12-22; GPT-6.2 re-review of v0.8, finding 10).
    A reading, not a decision: no error rate is claimed for it, and the outcome
    is unchanged (section 7.1). Since the second GPT-6.2 re-review of v0.8
    (finding 9; observer's decision, 2026-12-22), an interval wholly below the
    smallest effect of interest but not below 0 also gets a reading. Either
    reading is printed in the headline row, as prominently as the outcome."""
    if hi is None:
        return ""
    if hi < 0:
        return ("negative association: the whole interval is below 0; counter-evidence to the "
                "registered association (a reading, not a decision)")
    if hi < SESOI_BETA:
        return ("excludes the smallest effect of interest: the whole interval is below %g; the "
                "registered association is not found at the size H1 tests (a reading, not a decision: "
                "errors in S or compute can move the estimate in either direction)" % SESOI_BETA)
    return ""


# printed next to every tipping-point result (third GPT-6.2 re-review of v0.8,
# finding 1); figures from 02-model/dev_v08/diag_v08_bias_analysis.log
BIAS_NO_DISCRIMINATION = (
    "**This figure does not tell a true \"supported\" from one produced by selective attribution, and a larger one is "
    "not evidence of sounder attribution.** In simulation (post hoc; very precise data, 20 developers; screened runs "
    "that gave \"supported\"), the median ratio of the tipping error to the reported standard error was 0.39–0.44 at "
    "the threshold without selective attribution, 0.39–0.46 with weak and 0.74–1.04 with strong selective attribution, "
    "and 0.35 for a true effect of 0.7 (0.47 with weak selective attribution added). It is not a validity threshold "
    "(`02-model/dev_v08/diag_v08_bias_analysis.log`).")


def h1_bias_analysis(M, y, units, recs, sesoi=SESOI_BETA):
    """Registered bias analysis for selective attribution (section 6.1; v0.8,
    observer's decision, 2026-12-22; GPT-6.2 re-review of v0.8, finding 1).

    Suppose measured dZ = true dZ + k * e, where e is the residual of the H1
    regression: the growth of each developer-window not explained by dZ, compute
    and the fixed effects. That is an S error that follows growth. For k >= 0 the
    regression is re-run with dZ - k * e and the same wider-of interval; the
    tipping point k* is the first k found at which the lower bound is at most 0.5
    (scan of k on a geometric grid, refined by bisection). The implied error is
    reported as its standard deviation over windows, in units of Z and in points
    of S (k * e_w * (1 - S_w), S_w being S at the window's mean Z), next to the median
    reported standard error of dZ. Only computed when the lower bound is above 0.5.
    It is a description; it does not change the outcome."""
    coef, half, _ = wider_interval(M, y, units)
    if coef[0] - half[0] <= sesoi:
        return dict(applies=False, reason="lower bound not above 0.5")
    e = y - M @ coef

    def lower(k):
        M2 = M.copy()
        M2[:, 0] = M[:, 0] - k * e
        if not estimable(M2):
            return -np.inf
        c, h, _ = wider_interval(M2, y, units)
        return float(c[0] - h[0])

    prev, hit = 0.0, None
    for k in np.geomspace(1e-4, BIAS_K_MAX, 600):
        if lower(k) <= sesoi:
            hit = float(k)
            break
        prev = float(k)
    if hit is None:
        return dict(applies=True, k=None, reason="no tipping point for k up to %g" % BIAS_K_MAX)
    a, b = prev, hit
    for _ in range(60):
        m = 0.5 * (a + b)
        if lower(m) <= sesoi:
            b = m
        else:
            a = m
    k = b
    s_bar = 1 - np.exp(-np.array([r["zbar"] for r in recs]))
    err = k * e
    se_dz = np.sqrt(np.array([r["v0"] + r["v1"] for r in recs]))
    return dict(applies=True, k=k, sd_error_z=float(np.std(err)),
                sd_error_s_points=float(np.std(100 * err * (1 - s_bar))),
                median_reported_se_dz=float(np.median(se_dz)),
                ratio_to_reported_se=float(np.std(err) / np.median(se_dz)) if np.median(se_dz) > 0 else None,
                reason="")


def scaled(X):
    """X with every column divided by its length, and the lengths. The largest
    absolute value is taken out first, so that squaring neither overflows nor
    becomes 0 (fifth GPT-6.2 re-review of v0.8, finding 5)."""
    top = np.abs(X).max(0)
    Y = X / top
    unit = np.sqrt((Y * Y).sum(0))
    return Y / unit, top * unit


def condition(X):
    """Condition number of X with scaled columns; None if there is none (a zero
    column, a value that is not finite) or it is infinite."""
    if not np.all(np.isfinite(X)) or not np.all(np.abs(X).max(0) > 0):
        return None
    c = float(np.linalg.cond(scaled(X)[0]))
    return c if math.isfinite(c) else None


def estimable(X):
    """Section 6.1: a condition number of at most COND_MAX after scaling the
    columns, which implies full rank, whatever the units of the columns (observer's decision,
    2026-12-23; fourth GPT-6.2 re-review of v0.8, finding 4). Beyond that,
    rounding error can make an interval wrong in either direction."""
    c = condition(X) if X.shape[0] >= X.shape[1] else None
    return c is not None and c <= COND_MAX


def ols(X, y):
    """Least-squares coefficients and (X'X)^-1, from a singular value decomposition
    of X with scaled columns. It avoids forming X'X, which squares the condition
    number. Call only if estimable(X)."""
    Xs, length = scaled(X)
    U, s, Vt = np.linalg.svd(Xs, full_matrices=False)
    R = (Vt.T / s) / length[:, None]
    return R @ (U.T @ y), R @ R.T


def wider_interval(M, y, clusters):
    """Least-squares coefficients and, for each, the half-width of the wider of
    two 95 % intervals (section 6.1):
      classical   t interval, n - p degrees of freedom;
      clustered   by unit (developer), CR1 small-sample factor
                  G/(G-1) * (n-1)/(n-p), G - 1 degrees of freedom.
    Solved as in ols(). The clustered variance is summed from one score per
    cluster, the sum of weight times residual: forming its middle matrix first
    lost accuracy with the square of the condition number (sixth GPT-6.2 re-review
    of v0.8, finding 2; observer's decision, 2026-12-24). Everything is computed
    for the scaled columns and divided by their lengths last (finding 3).
    Call only if estimable(M). Returns (coef, half-widths, (which was wider for the first coefficient,
    classical SEs, clustered SEs, G))."""
    n, p = M.shape
    Ms, length = scaled(M)
    U, s, Vt = np.linalg.svd(Ms, full_matrices=False)
    R = Vt.T / s
    W = R @ U.T                              # weights: scaled coefficients = W y
    coef = (R @ (U.T @ y)) / length
    e = y - U @ (U.T @ y)
    se_cl = np.sqrt((e @ e / (n - p)) * (R * R).sum(1)) / length
    groups = sorted(set(clusters.tolist()))
    G = len(groups)
    scores = np.array([W[:, m] @ e[m] for m in (clusters == gg for gg in groups)])
    se_cr = np.sqrt(G / (G - 1) * (n - 1) / (n - p) * (scores * scores).sum(0)) / length
    h_cl = stats.t.ppf(0.5 + LEVEL / 2, n - p) * se_cl
    h_cr = stats.t.ppf(0.5 + LEVEL / 2, G - 1) * se_cr
    half = np.maximum(h_cl, h_cr)
    used = "clustered" if h_cr[0] > h_cl[0] else "classical"
    return coef, half, (used, se_cl.tolist(), se_cr.tolist(), G)


def decide_h1(lo, sesoi=SESOI_BETA):
    """Since v0.5: H1 can be supported or inconclusive, not contradicted (section 6.3)."""
    return "supported" if lo > sesoi else "inconclusive"


def decide_q1(lo, hi, sesoi=SESOI_Q1):
    if lo > sesoi:
        return "supported"
    if hi < sesoi:
        return "contradicted"
    return "inconclusive"


def run_h1(cap, bnd, window_fe=True, lagged=False, extra_h=False, exclude_dev=None, by_version=False,
           bias=False):
    recs, dropped, with_slope = h1_windows(cap, bnd, lagged, extra_h, exclude_dev, by_version)
    recs, qual = gate(recs)
    base = dict(dropped=dropped, windows_with_slope=with_slope,
                s_cap_share=dropped["s_cap"] / with_slope if with_slope else None)
    if n_developers(qual) < MIN_DEVS:
        base.update(outcome=NOT_ID, reason="gate: fewer than %d qualifying developers" % MIN_DEVS,
                    n_units=len(qual), units=qual, n_windows=len(recs), estimate=None)
        base["outcome_label"] = h1_label(base["outcome"])
        return base, recs
    base.update(h1_estimate(recs, qual, window_fe, extra_h, bias=bias))
    base["outcome_label"] = h1_label(base["outcome"])
    return base, recs


# ---------------------------------------------------------------- Q1

NO_SPEED = "the average speed on a suite version is not positive"
G_GRID = np.linspace(-3, 3, 1201)      # Q1: values of g searched (step 0.005)
G_SAFE = np.where(np.abs(G_GRID) < 1e-9, 1e-9, G_GRID)


def g_basis(tau):
    """(exp(g tau) - 1) / g for every g in G_GRID: rows tau, columns g."""
    return np.expm1(G_SAFE[None, :] * tau[:, None]) / G_SAFE[None, :]


def refine(curve):
    """Minimiser over G_GRID, refined by a parabola through the lowest grid
    point and its neighbours; (g, index)."""
    i = int(np.argmin(curve))
    if i in (0, len(G_GRID) - 1):
        return float(G_GRID[i]), i
    y0, y1, y2 = curve[i - 1], curve[i], curve[i + 1]
    den = y0 - 2 * y1 + y2
    off = 0.5 * (y0 - y2) / den if den > 0 else 0.0
    return float(G_GRID[i] + off * (G_GRID[1] - G_GRID[0])), i


def q1_keep(t, sv):
    """v0.8 (observer's decision, 2026-12-21): Q1 uses, for each developer, only
    the suite versions on which it has at least Q1_MIN_VERSION_MODELS frontier
    models whose release dates span at least Q1_MIN_VERSION_SPAN years; the
    other versions' models are dropped before the fit. Returns a boolean mask."""
    t, sv = np.asarray(t, dtype=float), np.asarray(sv)
    keep = np.zeros(len(t), dtype=bool)
    for v in np.unique(sv):
        m = sv == v
        if m.sum() >= Q1_MIN_VERSION_MODELS and t[m].max() - t[m].min() >= Q1_MIN_VERSION_SPAN:
            keep |= m
    return keep


def q1_versions(pts):
    """tau = t - 2.5, figures, and one mask per suite version (in the order of the
    version names)."""
    sv = np.array([str(p[2]) for p in pts])
    return (np.array([p[0] for p in pts]) - 2.5, np.array([p[1] for p in pts]),
            {v: sv == v for v in sorted(set(sv.tolist()))})


def q1_count_reason(pts, equal_scale=False):
    """Why a developer cannot qualify whatever its figures are; "" if it can."""
    n = len(pts)
    if n < MIN_MODELS_Q1:
        return "fewer than 6 frontier models"
    tau, _, vers = q1_versions(pts)
    dates = [len(np.unique(tau[m])) for m in vers.values()]
    n_scale = 1 if equal_scale else sum(int(k >= 2) for k in dates)
    if n - len(vers) - n_scale - 1 < 2:
        return "fewer than 2 residual degrees of freedom"
    if max(dates) < 3 and not equal_scale:
        return "no suite version with 3 release dates"
    return ""


def q1_speeds(developers):
    """v0.9 (observer's decision, 2026-12-24): the industry's average speed on each
    suite version. Over the developers that pass q1_count_reason: the sum of
    (t - mean t)(ln C - mean ln C) over the sum of (t - mean t)^2, means per
    developer and version. A version on which no developer has two release dates
    has no speed; it has no scale either, so none is needed."""
    sxx, sxy = {}, {}
    for pts in developers:
        tau, y, vers = q1_versions(pts)
        for v, m in vers.items():
            if len(np.unique(tau[m])) >= 2:
                x = tau[m] - tau[m].mean()
                sxx[v] = sxx.get(v, 0.0) + float(x @ x)
                sxy[v] = sxy.get(v, 0.0) + float(x @ (y[m] - y[m].mean()))
    return {v: sxy[v] / sxx[v] for v in sorted(sxx)}


def q1_curve(pts, speeds=None, equal_scale=False):
    """The Q1 criterion for one developer at every g in G_GRID, and the fitted
    scales: the residual sum of squares of ln C / b_v on an intercept and a scale
    per suite version, b_v = speeds[v]. speeds=None: ln C as it is, which gives the
    same g when there is one version. equal_scale=True (sensitivity 12): one scale
    shared by all versions, ln C as it is."""
    tau, y, vers = q1_versions(pts)
    syy, suy_all, suu_all, tot = (np.zeros(len(G_GRID)) for _ in range(4))
    scales = []
    for v, m in vers.items():
        if len(np.unique(tau[m])) < 2:
            continue
        U = g_basis(tau[m])
        U = U - U.mean(0)
        yy = y[m] - y[m].mean()
        if speeds is not None and not equal_scale:
            yy = yy / speeds[v]
        suu = (U * U).sum(0)
        suy = yy @ U
        syy += yy @ yy
        suy_all += suy
        suu_all += suu
        tot += yy @ yy - suy * suy / suu
        scales.append(suy / suu)
    if equal_scale and np.all(suu_all > 0):
        tot = syy - suy_all * suy_all / suu_all
        scales = [suy_all / suu_all]
    return tot, scales


def q1_fit(pts, equal_scale=False, speeds=None):
    """Section 6.2, for one developer: ln C_i / b_v = a_v + s_v (exp(g tau_i) - 1) / g,
    tau = t - 2.5, an intercept a_v and a scale s_v for each suite version v, one g;
    least squares, g profiled over [-3, 3]. b_v (speeds) is the industry's average
    speed on the version, so that multiplying a version's figures by a constant
    changes nothing (v0.9; see q1_speeds and q1_curve).
    A version whose models share one release date gets an intercept and no scale:
    its models count, but say nothing about g (fourth GPT-6.2 re-review of v0.8,
    finding 6: it used to turn the residual sum into NaN). Only the Q1 exclusion
    report can meet one; the version rule keeps them out of every other fit.
    Returns (g or None, reason)."""
    reason = q1_count_reason(pts, equal_scale)
    if reason:
        return None, reason
    tot, scales = q1_curve(pts, speeds, equal_scale)
    if not scales:
        return None, "rank deficient"
    g, i = refine(tot)
    if i in (0, len(G_GRID) - 1):
        return None, "g at the edge of the search range"
    if np.any(np.array(scales)[:, i] <= 0):
        return None, "a fitted version scale not positive"
    return g, ""


def q1_fits(units, equal_scale=False, use_speeds=True):
    """({unit: (g or None, reason)}, speeds). units: {unit: points}. If a version's
    average speed is not positive, no developer has a fit."""
    if equal_scale or not use_speeds:
        return {u: q1_fit(p, equal_scale) for u, p in units.items()}, None
    speeds = q1_speeds([p for p in units.values() if not q1_count_reason(p)])
    if any(not b > 0 for b in speeds.values()):
        return {u: (None, q1_count_reason(p) or NO_SPEED) for u, p in units.items()}, speeds
    return {u: q1_fit(p, speeds=speeds) for u, p in units.items()}, speeds


def covered_years(pts):
    """Years of the study period covered by the release-date spans of the suite
    versions in pts (union of [first, last] release on each version)."""
    spans = sorted((min(p[0] for p in pts if p[2] == v), max(p[0] for p in pts if p[2] == v))
                   for v in {p[2] for p in pts})
    total, end = 0.0, -np.inf
    for a, b in spans:
        a = max(a, end)
        if b > a:
            total += b - a
        end = max(end, b)
    return total


def q1_exclusion(pts_all, pts_kept, g_without):
    """v0.8 (observer's decision, 2026-12-22; GPT-6.2 re-review of v0.8, finding 3):
    what the Q1 version rule drops for one developer. Reported, not used.
    g_without: the developer's g when nobody's short versions are dropped, or None."""
    v_all = {p[2] for p in pts_all}
    v_kept = {p[2] for p in pts_kept}
    return dict(models_dropped_by_version_rule=len(pts_all) - len(pts_kept),
                versions_dropped=len(v_all - v_kept),
                years_covered_all_versions=covered_years(pts_all) if pts_all else 0.0,
                years_covered_kept_versions=covered_years(pts_kept) if pts_kept else 0.0,
                qualifies_without_version_rule=g_without is not None)


def q1_exclusion_summary(per):
    """Totals over developers for the report (section 6.2)."""
    n_all = sum(v["n_models_before_version_rule"] for v in per.values())
    dropped = sum(v["models_dropped_by_version_rule"] for v in per.values())
    lost = sorted(u for u, v in per.items() if v["qualifies_without_version_rule"] and not v["qualifies"])
    return dict(models=n_all, models_dropped=dropped,
                share_models_dropped=dropped / n_all if n_all else None,
                developers=len(per), developers_with_dropped_models=sum(
                    1 for v in per.values() if v["models_dropped_by_version_rule"] > 0),
                developers_losing_qualification=lost,
                study_years=T_END)


def q1_without_rule(every, equal_scale=False, use_speeds=True):
    """Every developer's fit when no version is dropped (for the exclusion report)."""
    return q1_fits(every, equal_scale, use_speeds)[0]


def run_q1(cap, by_version=False, equal_scale=False):
    """Section 6.2. by_version (sensitivity 10): a unit has one version, so the
    speeds would change nothing and are not used."""
    per, every, kept = {}, {}, {}
    for u, (dev, models) in sorted(models_by(cap, by_version).items()):
        every[u] = [p for p in models if 0 < p[0] <= T_END]
        keep = q1_keep([p[0] for p in every[u]], [str(p[2]) for p in every[u]]) if every[u] else []
        kept[u] = [p for p, k in zip(every[u], keep) if k]
    fits, speeds = q1_fits(kept, equal_scale, not by_version)
    without = q1_without_rule(every, equal_scale, not by_version)
    for u, (g_d, reason) in fits.items():
        pts = kept[u]
        per[u] = dict(n_models_before_version_rule=len(every[u]), n_models=len(pts), n_versions=len({p[2] for p in pts}),
                      g=g_d, qualifies=g_d is not None, reason=reason)
        per[u].update(q1_exclusion(every[u], pts, without[u][0]))
    acc = [v["g"] for v in per.values() if v["qualifies"]]
    qual = [u for u, v in per.items() if v["qualifies"]]
    out = dict(units=per, n_units=len(acc), estimate=None, lo=None, hi=None, version_speeds=speeds,
               exclusion=q1_exclusion_summary(per))
    if speeds and any(not b > 0 for b in speeds.values()):
        out.update(outcome=NOT_ID, reason=NO_SPEED)
        return out
    if n_developers(qual) < MIN_DEVS:
        out.update(outcome=NOT_ID, reason="gate: fewer than %d qualifying developers" % MIN_DEVS)
        return out
    D = len(acc)
    a = float(np.mean(acc))
    se = float(np.std(acc, ddof=1) / math.sqrt(D))
    tq = stats.t.ppf(0.5 + LEVEL / 2, D - 1)
    out.update(estimate=a, se=se, lo=a - tq * se, hi=a + tq * se, df=D - 1,
               outcome=decide_q1(a - tq * se, a + tq * se), reason="")
    return out


# ---------------------------------------------------------------- section 4

def generations(cap, saved=()):
    """Doubling crossings on each offset-linked chain of suite versions (descriptive).
    Counted from the developer's highest value at or before L on the chain; if
    there is none, from its first observation after L (section 4). saved: the figures
    from before L of capability_before_L.csv, (developer, model, version, ln C). One is
    used if the records have a figure on its version, which gives the chain and the offset."""
    out = {}
    by_unit = {}
    place = {o["suite_version"]: (o["chain"], o["ln_c_chain"] - o["ln_c"]) for o in cap} if saved else {}
    have = {s[:3] for s in saved}
    at_lock = {}
    for dev, _, version, ln_c in saved:
        if version in place:
            chain, offset = place[version]
            at_lock.setdefault("%s|%s" % (dev, chain), []).append(ln_c + offset)
    for o in cap:
        by_unit.setdefault(o["unit_id"], []).append(o)
    for u, os_ in sorted(by_unit.items()):
        os_.sort(key=lambda o: (o["release_date"], o["model_id"]))
        before = at_lock.get(u, []) + [o["ln_c_chain"] for o in os_ if o["t"] <= 0
                                       and (o["developer_id"], o["model_id"], o["suite_version"]) not in have]
        after = [o for o in os_ if o["eligible"] and 0 < o["t"] <= T_END]
        if not after:
            continue
        # several first observations on one day: the highest (section 4; until the code
        # audit of v0.8, part D, the model's identifier decided)
        base = max(before) if before else max(o["ln_c_chain"] for o in after
                                              if o["release_date"] == after[0]["release_date"])
        start = "frontier value at L" if before else "first observation after L"
        crossings, level = [], 1
        for o in after:
            while o["ln_c_chain"] >= base + level * math.log(2):
                crossings.append(dict(generation=level, date=o["release_date"], t=o["t"]))
                level += 1
        ts = [c["t"] for c in crossings]
        intervals = [b - a for a, b in zip(ts, ts[1:])]
        ratios = [b / a if a > 0 else None for a, b in zip(intervals, intervals[1:])]
        out[u] = dict(counted_from=start, crossings=crossings, intervals_years=intervals,
                      interval_ratios=ratios)
    return out


# ---------------------------------------------------------------- level form

def level_form(recs_all):
    """Sensitivity 3: ln r = a_u + (phi-1) ln C-bar + lam Z-bar + mu ln K-bar, r > 0.
    ln C levels are comparable only within a suite version, so windows whose
    models span two versions are dropped and each developer-version has its own
    fixed effect. The gate is the registered one, by developer (at least 3 of
    these windows); until the code audit of v0.8 (part E, defect 1) it wrongly
    asked for 3 windows on one version."""
    recs, qual = gate([r for r in recs_all if r["r"] > 0 and len(r["versions"]) == 1])
    if n_developers(qual) < MIN_DEVS:
        return dict(outcome="not estimable", reason="gate after keeping r > 0 and single-version windows")
    n_dev = len(qual)
    recs = [dict(r, unit="%s|%s" % (r["dev"], r["versions"][0])) for r in recs]
    qual = sorted({r["unit"] for r in recs})
    n = len(recs)
    X = np.column_stack([np.array([[r["cbar"], r["zbar"], r["kbar"]] for r in recs]),
                         fe_design(recs, qual, False)])
    p = X.shape[1]
    if n - p < 2 or not estimable(X):
        return dict(outcome="not estimable", reason="rank, conditioning or degrees of freedom", n_windows=n)
    y = np.log([r["r"] for r in recs])
    coef, XtXi = ols(X, y)
    resid = y - X @ coef
    cov = (resid @ resid / (n - p)) * XtXi
    tq = stats.t.ppf(0.5 + LEVEL / 2, n - p)
    out = dict(n_windows=n, n_developers=n_dev, n_units=len(qual), df=n - p)
    for i, name in enumerate(("phi_minus_1", "lambda", "mu")):
        se = math.sqrt(cov[i, i])
        out[name] = dict(estimate=float(coef[i]), lo=float(coef[i] - tq * se),
                         hi=float(coef[i] + tq * se))
    return out


def per_unit(recs):
    """Sensitivity 5: r on dZ and dlnK for each developer separately, where estimable."""
    out = {}
    for u in sorted({r["unit"] for r in recs}):
        rs = [r for r in recs if r["unit"] == u]
        X = np.column_stack([np.ones(len(rs)), [r["dz"] for r in rs], [r["dk"] for r in rs]])
        n, p = X.shape
        row = dict(n_windows=n, windows=[dict(w=r["w"], r=r["r"], dz=r["dz"], dk=r["dk"]) for r in rs])
        if n - p < 2 or not estimable(X):
            row["estimate"] = None
            row["reason"] = ("not estimable: needs at least %d windows" % (p + 2) if n - p < 2
                             else "not estimable: rank or conditioning")
        else:
            y = np.array([r["r"] for r in rs])
            coef, XtXi = ols(X, y)
            resid = y - X @ coef
            se = math.sqrt((resid @ resid / (n - p)) * XtXi[1, 1])
            tq = stats.t.ppf(0.5 + LEVEL / 2, n - p)
            row.update(estimate=float(coef[1]), lo=float(coef[1] - tq * se), hi=float(coef[1] + tq * se))
        out[u] = row
    return out


def per_developer_slopes(recs, qual):
    """Each gated developer's own slope of r on dZ, from one pooled regression
    with a dZ column per developer and the H1 model's other terms (dlnK, a
    fixed effect per developer and per window), so shocks common to all
    developers are removed. Classical 95% interval from the pooled residual
    variance (a cluster-robust one is not possible for one developer). It assumes
    independent errors with one variance for all developers; its coverage has not
    been validated (third GPT-6.2 re-review of v0.8, finding 7). Returns
    {developer: (estimate, lo, hi)}, or {} if the design is not estimable."""
    if not recs or not qual:
        return {}
    dz = np.array([r["dz"] for r in recs])
    inter = np.column_stack([dz * np.array([r["unit"] == u for r in recs], float) for u in qual])
    X = np.column_stack([inter, fe_design(recs, qual, True, ("dk",))])
    n, p = X.shape
    if n - p < 1 or not estimable(X):
        return {}
    y = np.array([r["r"] for r in recs])
    coef, XtXi = ols(X, y)
    resid = y - X @ coef
    cov = (resid @ resid / (n - p)) * XtXi
    tq = stats.t.ppf(0.5 + LEVEL / 2, n - p)
    return {u: (float(coef[i]), float(coef[i] - tq * math.sqrt(cov[i, i])),
                float(coef[i] + tq * math.sqrt(cov[i, i]))) for i, u in enumerate(qual)}


def per_developer_table(cap, bnd, recs, qual, fitted=True):
    """Per-developer table (section 6.1; promised in the response to the GPT-6.2
    re-review of v0.7, finding 9; built after the second re-review of v0.8). For
    each developer with frontier models: windows with a slope, windows dropped
    for missing S or K and for the S cap, eligible windows (left before the
    developer gate), windows in the H1 regression (0 for a developer outside the
    gate, or if H1 was not fitted: fitted=False; third re-review, finding 8),
    whether it is in the H1 gate, the source tags of the S figures at the
    boundaries its eligible windows span, and its own signed slope with its 95%
    interval (per_developer_slopes; recs and qual are the gated windows and
    developers). Descriptive only; no decision uses it."""
    slopes = per_developer_slopes(recs, qual)
    tags = {}
    for r in bnd:
        tags.setdefault(r["developer_id"], {})[int(r["boundary"])] = r.get("s_tag") or ""
    rows = {}
    for dev in sorted({o["developer_id"] for o in cap if o["frontier"] and o["eligible"]}):
        own_recs, dropped, with_slope = h1_windows([o for o in cap if o["developer_id"] == dev], bnd)
        used = sorted({b for r in own_recs for b in (r["b0"], r["b1"])})
        tag_count = {}
        for b in used:
            tg = tags.get(dev, {}).get(b) or "—"
            tag_count[tg] = tag_count.get(tg, 0) + 1
        row = dict(windows_with_slope=with_slope, missing_s_or_k=dropped["missing_s_or_k"],
                   s_cap=dropped["s_cap"], windows_eligible=len(own_recs),
                   windows_in_regression=len(own_recs) if fitted and dev in qual else 0, in_gate=dev in qual,
                   s_tags=tag_count, estimate=None, lo=None, hi=None)
        if dev in slopes:
            row["estimate"], row["lo"], row["hi"] = slopes[dev]
            row["reason"] = None
        else:
            row["reason"] = ("not in the H1 gate (fewer than %d windows)" % MIN_WINDOWS if dev not in qual
                             else "not estimable (too few windows for the pooled design)"
                             if len(recs) - (2 * len(qual) + len({r["w"] for r in recs})) < 1
                             else "not estimable (the pooled design's columns are collinear, or nearly so)")
        rows[dev] = row
    return rows


# ---------------------------------------------------------------- driver

def q1_label(outcome):
    """The name under which a Q1 outcome is reported (section 6.3)."""
    return outcome if outcome == NOT_ID else "%s, %s" % (outcome, Q1_ASSUMPTION)


Q1_DRIFT_SHAPES = (("steady", lambda u: u), ("speeding up", lambda u: u * u))
Q1_DRIFT_STEP, Q1_DRIFT_MAX = 0.005, 0.5


def q1_remove_drift(cap, share, shape):
    """cap with an assumed benchmark error taken out of ln C (section 6.2). On each
    suite version the error is share x (the version's average speed b_v) x (its
    length) x shape(u), u running from 0 to 1 between the first and the last release
    used on it by the developers b_v is computed from. It is the same for all
    developers, so it depends on the version and the date only."""
    used = []
    for _, models in models_by(cap).values():
        pts = [p for p in models if 0 < p[0] <= T_END]
        if pts:
            pts = [p for p, k in zip(pts, q1_keep([p[0] for p in pts], [str(p[2]) for p in pts])) if k]
        if not q1_count_reason(pts):
            used.append(pts)
    error = {}
    for v, b in q1_speeds(used).items():
        t = [p[0] for pts in used for p in pts if str(p[2]) == v]
        error[v] = (min(t), max(t) - min(t), share * b * (max(t) - min(t)))
    return [dict(o, ln_c=o["ln_c"] - error[str(o["suite_version"])][2] * shape(
        (o["t"] - error[str(o["suite_version"])][0]) / error[str(o["suite_version"])][1]))
        if str(o["suite_version"]) in error else o for o in cap]


def q1_drift(cap, q1):
    """How large a shared benchmark drift would change Q1's answer (section 6.2; v0.9,
    observer's decision, 2026-12-25). For each shape and direction: the smallest
    share, in steps of 0.5% up to 50%, at which run_q1 gives another outcome once
    the error is taken out, and that outcome; and the estimate at 10%. Report only."""
    if q1["outcome"] == NOT_ID:
        return dict(applies=False, reason="Q1 is not identifiable")
    rows = []
    for name, shape in Q1_DRIFT_SHAPES:
        for sign in (1, -1):
            row = dict(shape=name, direction="overstates" if sign > 0 else "understates", share=None, outcome=None,
                       estimate_at_10=run_q1(q1_remove_drift(cap, sign * 0.1, shape))["estimate"])
            for i in range(1, round(Q1_DRIFT_MAX / Q1_DRIFT_STEP) + 1):
                got = run_q1(q1_remove_drift(cap, sign * i * Q1_DRIFT_STEP, shape))["outcome"]
                if got != q1["outcome"]:
                    row.update(share=i * Q1_DRIFT_STEP, outcome=got)
                    break
            rows.append(row)
    return dict(applies=True, rows=rows)


def middle(values):
    """Number, median, smallest and largest of the values."""
    v = [x for x in values if x is not None]
    return dict(n=len(v), median=float(np.median(v)) if v else None, lowest=min(v, default=None), highest=max(v, default=None))


def industry_speed(groups):
    """Doublings per year of all developers together: one slope of ln C on t, with a level
    for each developer on each suite version. groups: one list of points per developer.
    Counts only what tells something about the slope: two or more release dates. As in
    seg_slope, no speed from fewer than three models or without a residual degree of
    freedom (code audit of v0.9, part H, defect 3)."""
    sxx = sxy = 0.0
    n, devs, levels = 0, 0, 0
    for pts in groups:
        used = 0
        for v in {str(p[2]) for p in pts}:
            t, y = (np.array([p[k] for p in pts if str(p[2]) == v], dtype=float) for k in (0, 1))
            if len(np.unique(t)) >= 2:
                x = t - t.mean()
                sxx, sxy, used = sxx + float(x @ x), sxy + float(x @ (y - y.mean())), used + len(t)
                levels += 1
        n, devs = n + used, devs + int(used > 0)
    enough = n >= MIN_MODELS_WINDOW and n - levels - 1 >= 1
    return dict(speed=sxy / sxx / math.log(2) if enough and sxx > 0 else None, models=n, developers=devs)


def descriptive(cap, bnd):
    """Section 4.1: what was observed, published whatever H1 and Q1 give. Speeds are in
    doublings of C per year: the slope of ln C over ln 2, with a level per suite version
    (seg_slope), from at least three frontier models, or of all
    developers together (industry_speed). No interval, no test."""
    out = dict(developers={}, industry_versions=[], versions=[], years=[], s=[])
    speed = lambda pts: None if seg_slope(pts) is None else seg_slope(pts) / math.log(2)  # noqa: E731
    models = {u: [p for p in ms if 0 < p[0] <= T_END] for u, (_, ms) in sorted(models_by(cap).items())}
    models = {u: ms for u, ms in models.items() if ms}
    for u, ms in models.items():
        dates = sorted({p[0] for p in ms})
        gaps = [12 * (b - a) for a, b in zip(dates, dates[1:])]
        half = len(gaps) // 2
        out["developers"][u] = dict(models=len(ms), first=dates[0], last=dates[-1], months_between_releases=middle(gaps),
                                    months_first_half=middle(gaps[:half]), months_second_half=middle(gaps[len(gaps) - half:]))
        for v in sorted({str(p[2]) for p in ms}):
            on = [p for p in ms if str(p[2]) == v]
            out["versions"].append(dict(developer=u, version=v, models=len(on), years=on[-1][0] - on[0][0], speed=speed(on)))
    for v in sorted({str(p[2]) for ms in models.values() for p in ms}):
        on = [[p for p in ms if str(p[2]) == v] for ms in models.values()]
        first, last = min(p[0] for ms in on for p in ms), max(p[0] for ms in on for p in ms)
        mid = (first + last) / 2
        out["industry_versions"].append(dict(version=v, first=first, last=last, whole=industry_speed(on),
                                             earlier=industry_speed([[p for p in ms if p[0] <= mid] for ms in on]),
                                             later=industry_speed([[p for p in ms if p[0] > mid] for ms in on])))
    for y in range(1, int(T_END) + 1):
        during = [[p for p in ms if min(int(p[0]) + 1, int(T_END)) == y] for ms in models.values()]
        out["years"].append(dict(year=y, industry=industry_speed(during), each=middle([speed(ms) for ms in during])))
    table = boundary_table(bnd)         # records read from the CSV file are text (code audit of v0.9, part H, defect 2)
    for b in range(1, int(T_END) + 1):
        out["s"].append(dict(boundary=b, **middle([row[b]["s"] for row in table.values() if b in row])))
    return out


def report_descriptive(d, index=False):
    """The text of section 4.1; index=True: the same tables for section 4.2, in index points."""
    f = lambda x, n=2: "—" if x is None else "%.*f" % (n, x)  # noqa: E731
    span = lambda m, n=2: "%s (%s to %s)" % (f(m["median"], n), f(m["lowest"], n), f(m["highest"], n)) if m["n"] else "—"  # noqa: E731
    unit = "Index points" if index else "Doublings"
    L = ["**What was observed on the index (descriptive only).** Measurement error is not shown, and few models can make a "
         "speed look higher or lower than it is. A speed is in index points per year.", ""] if index else [
         "## What was observed (section 4.1; descriptive only)", "",
         "This part is published whatever H1 and Q1 give. **It tests nothing and answers neither question.** The figures carry "
         "measurement error that is not shown here, few models can make a speed look higher or lower than it is, and a "
         "benchmark that drifts would show up as a change of speed. A speed is in doublings of the time horizon per year. "
         "**A doubling on one benchmark version need not equal a doubling on another,** so speeds on different versions "
         "should not be compared as if they did.", ""]
    L += ["**Speed in each study year.** *Industry:* all developers together, one slope with a level for each developer on each "
         "version. *Each developer:* those with at least three frontier models in that year.", "",
         "| Study year | Industry, %s per year | Models used (developers) | Each developer: median (lowest to highest) | Developers |" % unit.lower(),
         "|---|---|---|---|---|"]
    used = lambda x: "%d (%d)" % (x["models"], x["developers"])  # noqa: E731
    L += ["| %d | %s | %s | %s | %d |" % (y["year"], f(y["industry"]["speed"]), used(y["industry"]), span(y["each"]), y["each"]["n"])
          for y in d["years"]]
    L += ["", "**Speed of the industry on each benchmark version,** and in the earlier and the later half of the time in which "
          "the version was used:", "",
          "| Version | Years after L | %s per year | Models used (developers) | Earlier half | Models used | Later half | Models used |" % unit,
          "|---|---|---|---|---|---|---|---|"]
    L += ["| %s | %.2f to %.2f | %s | %s | %s | %s | %s | %s |" % (
        v["version"], v["first"], v["last"], f(v["whole"]["speed"]), used(v["whole"]), f(v["earlier"]["speed"]), used(v["earlier"]),
        f(v["later"]["speed"]), used(v["later"])) for v in d["industry_versions"]]
    L += ["", "**Speed of each developer on each benchmark version:**", "",
          "| Developer | Version | Frontier models | Years from first to last | %s per year |" % unit, "|---|---|---|---|---|"]
    L += ["| %s | %s | %d | %.2f | %s |" % (v["developer"], v["version"], v["models"], v["years"], f(v["speed"])) for v in d["versions"]]
    L += ["", "**Time between frontier releases,** in months. It can change for commercial or safety reasons, without any "
          "change in how fast capability grows.", "",
          "| Developer | Frontier models | Median (shortest to longest) | Earlier half of the intervals, median | Later half, median |",
          "|---|---|---|---|---|"]
    L += ["| %s | %d | %s | %s | %s |" % (u, v["models"], span(v["months_between_releases"], 1), f(v["months_first_half"]["median"], 1),
                                       f(v["months_second_half"]["median"], 1)) for u, v in d["developers"].items()]
    if index:
        return L + [""]
    L += ["", "**AI share of research work (S),** where a usable figure exists:", "",
          "| Boundary (years after L) | Developers with a figure | Median (lowest to highest) |", "|---|---|---|"]
    L += ["| %d | %d | %s |" % (b["boundary"], b["n"], span(b)) for b in d["s"]]
    return L + [""]


INDEX_OUTCOME = {"supported": "above the threshold", "contradicted": "at or below the threshold"}


def index_label(outcome):
    """Section 4.2: words of its own, so that the table cannot be read as a result of Q1."""
    if outcome in (NOT_ID, "not possible"):
        return outcome
    return "%s on the index's scale, %s" % (INDEX_OUTCOME.get(outcome, outcome), Q1_ASSUMPTION)


def straighten(cap, bend, change):
    """Section 4.2: the index figures put on a scale whose slope is constant, if the
    slope of the index changes by the share `change` per doubling around the reference
    value. In doublings times ln 2. None if a figure lies beyond what such a scale can show."""
    out = []
    for o in cap:
        x = (o["ln_c"] / math.log(2) - bend["reference"]) / bend["slope"]
        if change:
            if not 1 + change * x > 0:
                if o["frontier"] and o["eligible"] and 0 < o["t"] <= T_END:
                    return None
                continue
            x = math.log1p(change * x) / change
        if not math.isfinite(x * math.log(2)):               # GPT-6.2 review of 2026-12-29, C1
            return None
        out.append(dict(o, ln_c=x * math.log(2)))
    return out


def index_analysis(raw):
    """Section 4.2 (after the observer kept METR's horizon as the main measure,
    2026-12-27): Q1 and the descriptive report on the ECI, for its own developers and
    from one edition, and whether the answer is the same after straightening the index
    at both ends of its measured bend. Reported only: it decides nothing."""
    idx = prep.prepare_index(raw)
    if idx is None:
        return dict(applies=False, reason="no developer list or no saved copies of the index")
    cap, first = idx.pop("capability"), idx.pop("first_published")
    out = dict(idx, applies=bool(cap))
    if not cap:
        out["reason"] = idx["reason"] or "no model with a value in the edition used"
        return out
    used = {(o["developer_id"], o["model_id"]) for o in cap}
    first = [o for o in first if (o["developer_id"], o["model_id"]) in used]      # the same models, other values
    out.update(q1=run_q1(cap), q1_first_published=run_q1(first), descriptive=descriptive(cap, []))
    old = {(o["developer_id"], o["model_id"]): o["ln_c"] for o in first}
    out["moved"] = middle([abs(o["ln_c"] - old[o["developer_id"], o["model_id"]]) / math.log(2)
                           for o in cap if o["frontier"] and o["eligible"]])
    bend = prep.index_bend(raw["study"])
    if bend is None:
        out["bend"] = dict(applies=False, reason="the bend was not measured at the lock")
        return out
    ends = []
    for c in (bend["change_low"], bend["change_high"]):
        s = straighten(cap, bend, c)
        ends.append(dict(change=c, **({k: v for k, v in run_q1(s).items() if k in ("outcome", "estimate", "lo", "hi")} if s else
                                      dict(outcome="not possible", estimate=None, lo=None, hi=None))))
    seen = [o["ln_c"] / math.log(2) for o in cap if o["frontier"] and o["eligible"]]
    out["bend"] = dict(applies=True, ends=ends, index_low=bend["index_low"], index_high=bend["index_high"],
                       models=len(seen), above=sum(v > bend["index_high"] for v in seen), below=sum(v < bend["index_low"] for v in seen),
                       holds=out["q1"]["outcome"] in ("supported", "contradicted")
                       and all(e["outcome"] == out["q1"]["outcome"] for e in ends))
    return out


def report_index(x):
    """The text of section 4.2."""
    L = ["## Epoch's index, for its own developers (section 4.2; not confirmatory, decides nothing)", "",
         "The main measure of this study is METR's time horizon. This part makes Q1's calculation on another measure. **It is not a result "
         "of Q1 and says nothing certain about capability itself:** the index has no natural unit, and its scale may be bent. The "
         "intervals assume that errors are independent between models; the index's errors are probably partly shared.", ""]
    if x.get("edition"):
        L += ["All values are from the edition of %s, the newest of %d saved copies that still has at least 80%% of the known frontier models%s. "
              "It has %d of the %d frontier models known by its date, and of the %d known from all copies up to L + 66 months. "
              "Methods of the index in the records, whatever their date: %s. Developers on the list: %d. Frontier models left out because this edition has no value for them: %s." % (
                  x["edition"], x["copies"], " (newer copies passed over: %s)" % ", ".join(x["passed_over"]) if x["passed_over"] else "",
                  x["covered"], x["known_then"], x["known_at_freeze"], ", ".join(x["methods"]) or "none", x["developers"], ", ".join(x["left_out"]) or "none"), ""]
    if not x["applies"]:
        return L + ["**Not computed:** %s." % x["reason"], ""]
    q, f, b = x["q1"], x["q1_first_published"], x["bend"]
    agrees = ("not known: %s" % b["reason"] if not b["applies"] else "no answer to check" if q["outcome"] not in INDEX_OUTCOME else
              "yes" if b["holds"] else "**no: the scale alone could change this answer**")
    L += ["| Q1's calculation on the index | Answer | The same at both tested ends of the bend? | g [95% interval] | Developers |", "|---|---|---|---|---|",
          "| One edition | %s | %s | %s | %d |" % (index_label(q["outcome"]), agrees, fmt_interval(q), q["n_units"]),
          "| The same models, each one's very first value, one version per method | %s | not tested | %s | %d |" % (index_label(f["outcome"]), fmt_interval(f), f["n_units"]), ""]
    if b["applies"]:
        L += ["| Index straightened for a slope that changes per doubling by | Answer | g [95% interval] |", "|---|---|---|"]
        L += ["| %+.1f%% | %s | %s |" % (100 * e["change"], index_label(e["outcome"]), fmt_interval(e)) for e in b["ends"]]
        L += ["", "The bend was measured before the lock, on models with index values from %.1f to %.1f. Of the %d frontier models here, %d lie above "
              "that range and %d below. Whether the bend holds outside it, or after a change of the index's method, is not known. Agreement at both "
              "ends does not prove agreement in between, and says nothing certain about capability. The two ends come from the 95%% interval of the "
              "squared term, divided by the fitted slope as if that were known: they are test values, not a full interval for the bend." % (
                  b["index_low"], b["index_high"], b["models"], b["above"], b["below"]), ""]
    m = x["moved"]
    L += ["Between a model's first published value and this edition, the value moved by %s index points (median of %d frontier models; "
          "largest %s)." % ("%.2f" % m["median"], m["n"], "%.2f" % m["highest"]) if m["n"] else "No frontier model after L.", ""]
    return L + report_descriptive(x["descriptive"], index=True)


def combined_use(cap, recs, versions, q1_estimated=True):
    """How many frontier figures on these versions are in the study period, in the windows of
    H1's regression (recs), and in Q1's estimate: figures of the developers whose data are
    fitted, which also set the versions' speeds. A question without an estimate uses none
    (GPT-6.2 check of the fixes, D3)."""
    n = dict(study=0, h1=0, q1=0)
    windows = {(r["dev"], r["w"]) for r in recs}
    for dev, models in models_by(cap).values():
        pts = [p for p in models if 0 < p[0] <= T_END]
        keep = q1_keep([p[0] for p in pts], [str(p[2]) for p in pts]) if pts else []
        fitted = q1_estimated and not q1_count_reason([p for p, k in zip(pts, keep) if k])
        for p, k in zip(pts, keep):
            if p[2] in versions:
                n["study"] += 1
                n["h1"] += (dev, int(p[0])) in windows
                n["q1"] += bool(k and fitted)
    return n


def analyse(cap, bnd, data_dir=None, raw=None, sensitivity=True):
    records = raw if raw is not None else prep.load_raw(data_dir) if data_dir is not None else None
    h1, recs = run_h1(cap, bnd, bias=True)
    res = dict(h1=h1, h1_windows=[{k: v for k, v in r.items()} for r in recs], q1=run_q1(cap),
               generations=generations(cap, prep.before_lock(records) if records else ()))
    res["q1"]["outcome_label"] = q1_label(res["q1"]["outcome"])
    res["h1_per_developer"] = per_developer_table(cap, bnd, recs, sorted({r["unit"] for r in recs}),
                                                  fitted=h1["estimate"] is not None)
    if not sensitivity:
        return res
    res["q1_drift"] = q1_drift(cap, res["q1"])
    res["descriptive"] = descriptive(cap, bnd)
    sens = {}
    sens["1_no_window_fe"] = run_h1(cap, bnd, window_fe=False)[0]
    sens["2_with_dlnH"] = run_h1(cap, bnd, extra_h=True)[0]
    all_recs = h1_windows(cap, bnd)[0]
    sens["3_level_form"] = level_form(all_recs)
    devs = sorted({r["dev"] for r in recs})
    sens["4_leave_one_out"] = {d: run_h1(cap, bnd, exclude_dev=d)[0] for d in devs}
    sens["5_per_developer"] = per_unit(all_recs)
    if data_dir is not None or raw is not None:
        for name, kw in (("6a_independent_only", dict(tags_allowed=("I",))),
                         ("6b_independent_and_D-A", dict(tags_allowed=("I", "D-A"))),
                         ("7_secondary_series", dict(series="secondary")),
                         ("9_revised_figures", dict(vintage="latest")),
                         ("9b_revised_secondary", dict(series="secondary", vintage="latest")),
                         ("11_with_entrants", dict(include_entrants=True))):
            alt = prep.prepare(data_dir, raw=raw, **kw)
            if alt["options"]["series"] == "secondary" and not alt["options"]["secondary_calibrated"]:
                sens[name] = dict(h1=dict(outcome="not used", estimate=None,
                                          reason="ECI conversion not calibrated at lock; "
                                                 "Q1 only (its estimand does not depend on the scale)"))
            else:
                sens[name] = dict(h1=run_h1(alt["capability"], alt["boundaries"])[0])
            if name.startswith(("7", "9", "11")):
                sens[name]["q1"] = run_q1(alt["capability"])
    if data_dir is not None or raw is not None:
        # section 6.5, 13: without METR's horizons on combined suites
        every = raw if raw is not None else prep.load_raw(data_dir)
        combined = prep.combined_versions(every)
        alt = prep.prepare(data_dir, raw=prep.without_versions(every, combined))
        sens["13_without_combined_suites"] = dict(versions=combined, used=combined_use(cap, recs if h1["estimate"] is not None else [], combined, res["q1"]["estimate"] is not None), h1=run_h1(alt["capability"], alt["boundaries"])[0],
                                                  q1=run_q1(alt["capability"]))
    sens["8_lagged_dZ"] = run_h1(cap, bnd, lagged=True)[0]
    sens["10_versions_as_units"] = dict(h1=run_h1(cap, bnd, by_version=True)[0],
                                        q1=run_q1(cap, by_version=True))
    sens["12_equal_scale_q1"] = dict(q1=run_q1(cap, equal_scale=True))
    res["sensitivity"] = sens
    if data_dir is not None or raw is not None:
        res["index"] = index_analysis(raw if raw is not None else prep.load_raw(data_dir))
    return res


def fmt_interval(d):
    """Three decimals, or as many as show on which side of 0, 0.105 and 0.5 both bounds lie
    (GPT-6.2 review of the final version, C2: 0.1051 was printed as 0.105, next to \"supported\")."""
    if d.get("estimate") is None:
        return "—"
    if d.get("lo") is None:
        return "%.3f" % d["estimate"]
    side = lambda x: [(bool(x > t), bool(x < t)) for t in (0, SESOI_Q1, SESOI_BETA)]  # noqa: E731
    for n in range(3, 18):
        if all(side(float("%.*f" % (n, x))) == side(x) for x in (d["lo"], d["hi"])):
            break
    return "%.*f [%.*f, %.*f]" % (n, d["estimate"], n, d["lo"], n, d["hi"])


def report(res, manifest_note):
    h1, q1 = res["h1"], res["q1"]
    L = ["# Confirmatory results", "",
         "Generated by `04-analysis/confirmatory.py`. Do not edit by hand. %s" % manifest_note, "",
         "## Primary results", "",
         "| Question | Outcome | Estimate [95% interval] | Developers | Notes |",
         "|---|---|---|---|---|",
         "| H1 (β ≥ 0.5; positive-evidence test, cannot be contradicted) | **%s** | %s | %s | reliability of ΔZ (descriptive; precision under an assumed error covariance, independent between boundaries, not validity) %s; %s |" % (
             h1_label(h1["outcome"]), fmt_interval(h1), h1.get("n_units"),
             "%.3f" % h1["reliability"] if h1.get("reliability") is not None else "—",
             "; ".join(x for x in (h1.get("reason"), ("**reading: %s**" % h1["reading"]) if h1.get("reading") else None) if x) or "—"),
         "| Q1 (g ≥ 0.105) | **%s** | %s | %s | %s |" % (
             q1_label(q1["outcome"]), fmt_interval(q1), q1["n_units"], q1.get("reason") or "—"),
         "",
         "Every outcome is decided on the unrounded bounds. An interval is printed with more decimals where three would hide on which side of a threshold a bound lies.",
         "",
         "**H1, described two-sided (section 7.1, v0.7).** The measured association is β̂ = %s. This is a "
         "description of the measured data only: it does not test the latent β, and H1 has no \"contradicted\" "
         "outcome (an interval wholly below 0.5 gets a reading, below and in the results row). Q1 measures acceleration within qualifying suite versions at the developers' frontier release dates." % fmt_interval(h1),
         ""]
    alt = res.get("sensitivity", {}).get("13_without_combined_suites")
    if alt and alt["versions"]:
        n = alt["used"]
        L += [("**Warning: very uncertain figures (section 3.1).** The records hold METR's horizons on combined suites (%s): %d frontier "
               "figures in the study period, of which %d are in H1's estimate and %d in Q1's. Their published "
               "intervals are very wide and the analysis does not use them, and the lock grids did not test errors this large. In "
               "simulated scenarios with such errors, chosen by the author, wrong decisions were at most 2.575%% of all runs, mainly because Q1 rarely answered. With "
               "changing benchmark versions, about 34 to 44%% of the answers Q1 did give were wrong if every figure was this uncertain, and 8 to 20%% "
               "if only those on the newest version were. None of these numbers is the probability that a result of this study is wrong. "
               if n["h1"] or n["q1"] else
               "**METR's horizons on combined suites (section 3.1).** The records hold such figures (%s): %d frontier figures in the study period, but %d "
               "are in H1's estimate and %d in Q1's. A model with such a figure is not counted on an older version, so they can still matter. ")
              % (", ".join(alt["versions"]), n["study"], n["h1"], n["q1"]) +
              "**Without these figures (sensitivity analysis 13; the list of developers stays the same; decides nothing): H1 %s, %s; Q1 %s, %s.**" % (
                  h1_label(alt["h1"]["outcome"]), fmt_interval(alt["h1"]),
                  q1_label(alt["q1"]["outcome"]), fmt_interval(alt["q1"])), ""]
    L += ["**Q1's assumption (section 6.3).** Q1 assumes that the benchmark has no error that grows or shrinks over time "
          "for all developers alike, for example because test tasks leak into training data. Such an error looks like "
          "a change in real progress. Q1's interval does not include it, and this study cannot rule it out.", ""]
    dr = res.get("q1_drift")
    if dr and dr["applies"]:
        L += ["**How much shared drift would change Q1's answer (section 6.2; descriptive).** *Share* is the part of the "
              "industry's measured gain on each suite version that would be benchmark error by the version's last release; "
              "a benchmark that understates has a hidden gain of that size. Tried in steps of %.1f%% up to %.0f%%. A small "
              "share means a fragile answer. **It is not an estimate of the error, and a large share does not show that "
              "there is none.**" % (100 * Q1_DRIFT_STEP, 100 * Q1_DRIFT_MAX), "",
              "| The error | The benchmark | Smallest share that changes the answer | Answer then, assuming no other shared benchmark drift | Estimate if the share is 10% |",
              "|---|---|---|---|---|"]
        for x in dr["rows"]:
            L.append("| %s | %s progress | %s | %s | %s |" % (
                x["shape"], x["direction"], "%.1f%%" % (100 * x["share"]) if x["share"] else "none up to %.0f%%" % (100 * Q1_DRIFT_MAX),
                x["outcome"] or "—", "%.3f" % x["estimate_at_10"] if x["estimate_at_10"] is not None else "—"))
        L.append("")
    if h1.get("reading"):
        L += ["**H1 reading (section 7.1):** %s." % h1["reading"], ""]
    if "condition_number" in h1:
        c = h1["condition_number"]
        L += ["**H1 design (section 6.1):** scaled condition number %s; above %.0e H1 is not identifiable."
              % ("infinite" if c is None else "%.3g" % c, COND_MAX), ""]
    ba = h1.get("bias_analysis")
    if ba and ba.get("applies"):
        if ba.get("k") is None:
            L += ["**H1 bias analysis (section 6.1):** %s." % ba["reason"], ""]
        else:
            L += ["**H1 bias analysis: residual-direction perturbation (section 6.1).** The first tipping point "
                  "detected in the searched range (k from 1e-4 to %g): the lower bound falls to 0.5 if measured ΔZ "
                  "contains an error equal to k = %.4g times each window's fitted residual growth, an error with a "
                  "standard deviation of %.4f in Z (the primary quantity), %s times the median reported standard "
                  "error of ΔZ (%.4f); as a first-order, window-level S-equivalent, about %.2f points of S. It perturbs "
                  "the ΔZ column without constraining it to a feasible history of boundary S figures, and it cannot "
                  "represent errors already aligned with measured ΔZ. It describes the sensitivity of this result; "
                  "it is not an estimate of the error." % (BIAS_K_MAX,
                      ba["k"], ba["sd_error_z"],
                      "%.2f" % ba["ratio_to_reported_se"] if ba["ratio_to_reported_se"] is not None else "—",
                      ba["median_reported_se_dz"], ba["sd_error_s_points"]), ""]
        L += [BIAS_NO_DISCRIMINATION, ""]
    d = h1["dropped"]
    L += ["Windows with a computable slope: %d. Dropped: S above 0.95 at a boundary %d (share %s); "
          "S or K missing %d." % (h1["windows_with_slope"], d["s_cap"],
                                  "%.1f%%" % (100 * h1["s_cap_share"]) if h1["s_cap_share"] is not None else "—",
                                  d["missing_s_or_k"]), ""]
    ex = q1["exclusion"]
    L += ["**What the Q1 version rule drops (section 6.2).** %d of %d frontier models (%s) from %d of %d developers; "
          "developers that would qualify without the rule but do not with it: %s. Observed release-span coverage (the union "
          "of each version's first-to-last frontier release, among the models in the prepared data; it does not show "
          "that capability was observed throughout, or count unpublished models), over a study period of %.0f years:" % (
              ex["models_dropped"], ex["models"],
              "%.1f%%" % (100 * ex["share_models_dropped"]) if ex["share_models_dropped"] is not None else "—",
              ex["developers_with_dropped_models"], ex["developers"],
              ", ".join(ex["developers_losing_qualification"]) or "none", ex["study_years"]), ""]
    for u, v in q1["units"].items():
        L.append("- %s: %d of %d models dropped, %d versions dropped; observed release-span years, all versions %.2f, kept versions %.2f; "
                 "qualifies without the rule: %s, with it: %s" % (
            u, v["models_dropped_by_version_rule"], v["n_models_before_version_rule"], v["versions_dropped"],
            v["years_covered_all_versions"], v["years_covered_kept_versions"],
            "yes" if v["qualifies_without_version_rule"] else "no", "yes" if v["qualifies"] else "no"))
    L.append("")
    if q1["version_speeds"]:
        L += ["Average speed on each suite version, by which its figures are divided in the Q1 fit (ln C per year, "
              "section 6.2): %s." % ", ".join("%s: %.3f" % x for x in q1["version_speeds"].items()), ""]
    stalled = [u for u, v in q1["units"].items() if not v["qualifies"]]
    L += ["Developers not qualifying for Q1: %s." % (", ".join("%s (%s)" % (u, q1["units"][u]["reason"])
                                                              for u in stalled) or "none"), ""]
    if "sensitivity" in res:
        L += ["## Sensitivity analyses (section 6.5; they do not change the primary results)", "",
              "| Analysis | H1 outcome | β [95% interval] | Notes |", "|---|---|---|---|"]
        s = res["sensitivity"]
        for k in ("1_no_window_fe", "2_with_dlnH", "8_lagged_dZ"):
            x = s[k]
            note = x.get("reason") or ""
            if k == "2_with_dlnH" and x.get("coef_dh") is not None:
                note += " Δln H coefficient %.3f [%.3f, %.3f]" % (x["coef_dh"], x["coef_dh_lo"], x["coef_dh_hi"])
            L.append("| %s | %s | %s | %s |" % (k, h1_label(x["outcome"]), fmt_interval(x), note.strip() or "—"))
        for k in ("6a_independent_only", "6b_independent_and_D-A", "7_secondary_series", "9_revised_figures",
                  "9b_revised_secondary", "10_versions_as_units", "11_with_entrants", "13_without_combined_suites"):
            if k in s:
                x = s[k]["h1"]
                note = x.get("reason") or "—"
                if "q1" in s[k]:
                    note += "; Q1: %s %s" % (q1_label(s[k]["q1"]["outcome"]), fmt_interval(s[k]["q1"]))
                L.append("| %s | %s | %s | %s |" % (k, h1_label(x["outcome"]), fmt_interval(x), note))
        for dev, x in s["4_leave_one_out"].items():
            L.append("| 4_leave_out %s | %s | %s | %s |" % (dev, h1_label(x["outcome"]), fmt_interval(x), x.get("reason") or "—"))
        eq = s["12_equal_scale_q1"]["q1"]
        L += ["", "**12. Q1 with equal scale:** %s, g %s%s; %s developers. This holds only if every suite version measures "
              "changes in ln C on the same scale, which the data cannot check (section 3.1). It is shown next to the "
              "primary Q1 result (%s, g %s) and never replaces it." % (
                  q1_label(eq["outcome"]), fmt_interval(eq), " (%s)" % eq["reason"] if eq.get("reason") else "", eq["n_units"],
                  q1_label(q1["outcome"]), fmt_interval(q1))]
        if "13_without_combined_suites" in s:
            x = s["13_without_combined_suites"]
            L += ["", "**13. Without METR's horizons on combined suites:** versions left out: %s. The list of developers stays the "
                  "same, also for one that is on it only because of such a figure." % (", ".join(x["versions"]) or "none, so this equals the primary analysis")]
        lf = s["3_level_form"]
        L += ["", "**3. Level form:** " + (", ".join("%s %s" % (k, fmt_interval(lf[k])) for k in ("phi_minus_1", "lambda", "mu"))
                                           if "lambda" in lf else lf.get("reason", "not estimable")), ""]
        L += ["**5. Each developer separately:**", ""]
        for u, x in s["5_per_developer"].items():
            L.append("- %s: %d windows; %s" % (u, x["n_windows"],
                                                fmt_interval(x) if x["estimate"] is not None else x["reason"]))
            for w in x["windows"]:
                L.append("  - window %d: r = %.3f, ΔZ = %.3f, Δln K = %.3f" % (w["w"], w["r"], w["dz"], w["dk"]))
        L.append("")
    pd_ = res.get("h1_per_developer")
    if pd_:
        L += ["## H1 by developer (section 6.1; descriptive only)", "",
              "Each developer's own slope of r on ΔZ, signed, from one pooled regression with a ΔZ column per "
              "developer and the H1 model's other terms (Δln K, developer and window fixed effects); and where its data "
              "come from and what is missing. **The intervals are model-based classical ones, conditional on independent "
              "errors with one variance for all developers; their coverage has not been validated, and it may be below "
              "95%. They must not be used to rank developers or to call one more supportive of ISH than another.** "
              "*Eligible* windows are those left before the developer gate; only developers in the gate enter the H1 "
              "regression. No decision uses this table.", "",
              "| Developer | Windows with a slope | Dropped: S or K missing | Dropped: S cap | Eligible windows | "
              "In the H1 gate (≥ 3 windows) | Windows in the H1 regression | Source tags of S at the boundaries of the "
              "eligible windows | Own slope [model-based interval, coverage unvalidated] |",
              "|---|---|---|---|---|---|---|---|---|"]
        for dev, x in pd_.items():
            tags = ", ".join("%s × %d" % (k, v) for k, v in sorted(x["s_tags"].items())) or "—"
            L.append("| %s | %d | %d | %d | %d | %s | %d | %s | %s |" % (
                dev, x["windows_with_slope"], x["missing_s_or_k"], x["s_cap"], x["windows_eligible"],
                "yes" if x["in_gate"] else "no", x["windows_in_regression"], tags,
                fmt_interval(x) if x["estimate"] is not None else (x["reason"] or "—")))
        L.append("")
    if "descriptive" in res:
        L += report_descriptive(res["descriptive"])
    if "index" in res:
        L += report_index(res["index"])
    L += ["## Generations and intervals (section 4; descriptive only)", ""]
    for u, g in res["generations"].items():
        L.append("- %s (counted from the %s): %d doublings; intervals (years) %s; ratios %s" % (
            u, g["counted_from"], len(g["crossings"]),
            ", ".join("%.2f" % x for x in g["intervals_years"]) or "—",
            ", ".join("%.2f" % x if x is not None else "—" for x in g["interval_ratios"]) or "—"))
    return "\n".join(L) + "\n"


def outputs(data_dir, digest, n_files, changes):
    """The analysis of the prepared data and its two result files, as text: (results, JSON,
    Markdown). Also used by the trial run before the freeze, so that it takes the same path."""
    cap, bnd = load_processed(data_dir)
    res = analyse(cap, bnd, data_dir=data_dir)
    res["manifest_sha256"] = digest
    note = ("Data and code checked against the frozen manifest (%d files). SHA-256 of the manifest: `%s`. It equals "
            "the value given on the command line; compare it with the critic review of the freeze and the tag "
            "`data-freeze-v1`." % (n_files, digest))
    res["environment"] = prep.environment()
    res["environment_changes"] = changes
    note += " Software: %s; %s." % (
        ", ".join("%s %s" % kv for kv in res["environment"].items()),
        "**differs from the freeze: %s**" % ", ".join("%s was %s" % (k, v[0]) for k, v in res["environment_changes"].items())
        if res["environment_changes"] else "the same versions as at the freeze")
    return res, json.dumps(res, indent=2, default=str) + "\n", report(res, note)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    root = Path(__file__).resolve().parents[1]
    ap.add_argument("--data", default=str(root / "03-data"))
    ap.add_argument("--out", default=str(root / "04-analysis" / "results"))
    ap.add_argument("--approved-manifest", required=True, metavar="SHA256",
                    help="SHA-256 of MANIFEST.json recorded in the critic review of the freeze and in the "
                         "tag data-freeze-v1 (section 5.3)")
    a = ap.parse_args()
    man = prep.check_manifest(a.data)
    digest = prep.manifest_digest(a.data)
    if digest != a.approved_manifest.strip().lower():
        raise SystemExit("MANIFEST.json is not the approved one: its SHA-256 is %s" % digest)
    res, as_json, as_text = outputs(a.data, digest, len(man), prep.environment_changes(a.data))
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    (out / "confirmatory_results.json").write_text(as_json, encoding="utf-8")
    (out / "confirmatory_results.md").write_text(as_text, encoding="utf-8")
    print("H1: %s%s | Q1: %s" % (h1_label(res["h1"]["outcome"]),
                                 " (reading: %s)" % res["h1"]["reading"] if res["h1"].get("reading") else "",
                                 q1_label(res["q1"]["outcome"])))


if __name__ == "__main__":
    main()
