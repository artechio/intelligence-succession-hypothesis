"""The registered confirmatory analysis (pre-registration v0.8, section 6).

Reads the frozen data set made by 03-data/scripts/prepare.py, checks it and the
code against the manifest (section 5.3), and runs:

    H1   section 6.1: yearly windows, slopes with an intercept per suite
         version, gate, fixed-effects regression, the wider of the classical
         and the developer-clustered interval, decision rule
    Q1   section 6.2: per-developer fit of g with an intercept and a scale per
         suite version (v0.8: short-lived versions dropped), interval across
         developers
    6.5  the sensitivity analyses
    4    generations and intervals (descriptive only)

    python 04-analysis/confirmatory.py --data 03-data --out 04-analysis/results

This script must not be run on real data before the freeze. Any difference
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
    regressors. Not used in any decision (since v0.5)."""
    n, pz = Mz.shape
    if n - pz < 1 or np.linalg.matrix_rank(Mz) < pz:
        return None
    dz = np.array([r["dz"] for r in recs])
    res_z = dz - Mz @ np.linalg.lstsq(Mz, dz, rcond=None)[0]
    var_z = res_z @ res_z / (n - pz)
    annih = np.eye(n) - Mz @ np.linalg.pinv(Mz)
    noise_var = np.trace(annih @ noise_cov(recs)) / (n - pz)
    return float(1 - noise_var / var_z) if var_z > 0 else None


def h1_estimate(recs, qual, window_fe=True, extra_h=False, sesoi=SESOI_BETA):
    """Regression and decision (sections 6.1, 6.3)."""
    n = len(recs)
    extra = ("dk", "dh") if extra_h else ("dk",)
    Mz = fe_design(recs, qual, window_fe, extra)
    out = dict(n_windows=n, n_units=len(qual), units=qual, estimate=None, lo=None, hi=None,
               reliability=reliability(recs, Mz), outcome=NOT_ID)
    dz = np.array([r["dz"] for r in recs])
    M = np.column_stack([dz, Mz])
    p = M.shape[1]
    if n - p < 2 or np.linalg.matrix_rank(M) < p:
        out["reason"] = "regression not estimable (rank or degrees of freedom)"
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
    return out


def wider_interval(M, y, clusters):
    """Least-squares coefficients and, for each, the half-width of the wider of
    two 95 % intervals (section 6.1):
      classical   t interval, n - p degrees of freedom;
      clustered   by unit (developer), CR1 small-sample factor
                  G/(G-1) * (n-1)/(n-p), G - 1 degrees of freedom.
    Returns (coef, half-widths, (which was wider for the first coefficient,
    classical SEs, clustered SEs, G))."""
    n, p = M.shape
    XtXi = np.linalg.inv(M.T @ M)
    coef = XtXi @ (M.T @ y)
    e = y - M @ coef
    se_cl = np.sqrt((e @ e / (n - p)) * np.diag(XtXi))
    groups = sorted(set(clusters.tolist()))
    G = len(groups)
    meat = np.zeros((p, p))
    for gg in groups:
        m = clusters == gg
        u = M[m].T @ e[m]
        meat += np.outer(u, u)
    V = G / (G - 1) * (n - 1) / (n - p) * (XtXi @ meat @ XtXi)
    se_cr = np.sqrt(np.maximum(np.diag(V), 0.0))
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


def run_h1(cap, bnd, window_fe=True, lagged=False, extra_h=False, exclude_dev=None, by_version=False):
    recs, dropped, with_slope = h1_windows(cap, bnd, lagged, extra_h, exclude_dev, by_version)
    recs, qual = gate(recs)
    base = dict(dropped=dropped, windows_with_slope=with_slope,
                s_cap_share=dropped["s_cap"] / with_slope if with_slope else None)
    if n_developers(qual) < MIN_DEVS:
        base.update(outcome=NOT_ID, reason="gate: fewer than %d qualifying developers" % MIN_DEVS,
                    n_units=len(qual), units=qual, n_windows=len(recs), estimate=None)
        return base, recs
    base.update(h1_estimate(recs, qual, window_fe, extra_h))
    return base, recs


# ---------------------------------------------------------------- Q1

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


def q1_fit(pts, equal_scale=False):
    """Section 6.2, for one developer: ln C_i = a_v + s_v (exp(g tau_i) - 1) / g,
    tau = t - 2.5, an intercept a_v and a scale s_v for each suite version v,
    one g; least squares, g profiled over [-3, 3].
    equal_scale=True (sensitivity 12): one scale shared by all versions.
    Returns (g or None, reason)."""
    n = len(pts)
    if n < MIN_MODELS_Q1:
        return None, "fewer than 6 frontier models"
    tau = np.array([p[0] for p in pts]) - 2.5
    y = np.array([p[1] for p in pts])
    sv = np.array([str(p[2]) for p in pts])
    vers = [sv == v for v in sorted(set(sv.tolist()))]
    n_scale = 1 if equal_scale else sum(int(m.sum() >= 2) for m in vers)
    if n - len(vers) - n_scale - 1 < 2:
        return None, "fewer than 2 residual degrees of freedom"
    if not any(len(np.unique(tau[m])) >= 3 for m in vers) and not equal_scale:
        return None, "no suite version with 3 release dates"
    syy = np.zeros(len(G_GRID))
    suy_all = np.zeros(len(G_GRID))
    suu_all = np.zeros(len(G_GRID))
    tot = np.zeros(len(G_GRID))
    scales = []
    for m in vers:
        if m.sum() < 2:
            continue
        U = g_basis(tau[m])
        U = U - U.mean(0)
        yy = y[m] - y[m].mean()
        suu = (U * U).sum(0)
        suy = yy @ U
        syy += yy @ yy
        suy_all += suy
        suu_all += suu
        tot += yy @ yy - suy * suy / suu
        scales.append(suy / suu)
    if equal_scale:
        if not np.all(suu_all > 0):
            return None, "rank deficient"
        tot = syy - suy_all * suy_all / suu_all
        scales = [suy_all / suu_all]
    g, i = refine(tot)
    if i in (0, len(G_GRID) - 1):
        return None, "g at the edge of the search range"
    if np.any(np.array(scales)[:, i] <= 0):
        return None, "a fitted version scale not positive"
    return g, ""


def run_q1(cap, by_version=False, equal_scale=False):
    units = models_by(cap, by_version)
    per = {}
    for u, (dev, models) in sorted(units.items()):
        pts = [p for p in models if 0 < p[0] <= T_END]
        n_all = len(pts)
        if pts:
            keep = q1_keep([p[0] for p in pts], [str(p[2]) for p in pts])
            pts = [p for p, k in zip(pts, keep) if k]
        g_d, reason = q1_fit(pts, equal_scale)
        per[u] = dict(n_models_before_version_rule=n_all, n_models=len(pts), n_versions=len({p[2] for p in pts}), g=g_d,
                      qualifies=g_d is not None, reason=reason)
    acc = [v["g"] for v in per.values() if v["qualifies"]]
    qual = [u for u, v in per.items() if v["qualifies"]]
    out = dict(units=per, n_units=len(acc), estimate=None, lo=None, hi=None)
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

def generations(cap):
    """Doubling crossings on each offset-linked chain of suite versions (descriptive).
    Counted from the developer's highest value at or before L on the chain; if
    there is none, from its first observation after L (section 4)."""
    out = {}
    by_unit = {}
    for o in cap:
        by_unit.setdefault(o["unit_id"], []).append(o)
    for u, os_ in sorted(by_unit.items()):
        os_.sort(key=lambda o: (o["release_date"], o["model_id"]))
        before = [o["ln_c_chain"] for o in os_ if o["t"] <= 0]
        after = [o for o in os_ if o["eligible"] and 0 < o["t"] <= T_END]
        if not after:
            continue
        base = max(before) if before else after[0]["ln_c_chain"]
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
    fixed effect."""
    recs = [dict(r, unit="%s|%s" % (r["dev"], r["versions"][0])) for r in recs_all
            if r["r"] > 0 and len(r["versions"]) == 1]
    recs, qual = gate(recs)
    if n_developers(qual) < MIN_DEVS:
        return dict(outcome="not estimable", reason="gate after keeping r > 0 and single-version windows")
    n = len(recs)
    X = np.column_stack([np.array([[r["cbar"], r["zbar"], r["kbar"]] for r in recs]),
                         fe_design(recs, qual, False)])
    p = X.shape[1]
    if n - p < 2 or np.linalg.matrix_rank(X) < p:
        return dict(outcome="not estimable", reason="rank or degrees of freedom", n_windows=n)
    y = np.log([r["r"] for r in recs])
    coef, *_ = np.linalg.lstsq(X, y, rcond=None)
    resid = y - X @ coef
    cov = (resid @ resid / (n - p)) * np.linalg.inv(X.T @ X)
    tq = stats.t.ppf(0.5 + LEVEL / 2, n - p)
    out = dict(n_windows=n, n_units=len(qual), df=n - p)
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
        if n - p < 2 or np.linalg.matrix_rank(X) < p:
            row["estimate"] = None
            row["reason"] = "not estimable: needs at least %d windows" % (p + 2)
        else:
            y = np.array([r["r"] for r in rs])
            coef, *_ = np.linalg.lstsq(X, y, rcond=None)
            resid = y - X @ coef
            se = math.sqrt((resid @ resid / (n - p)) * np.linalg.inv(X.T @ X)[1, 1])
            tq = stats.t.ppf(0.5 + LEVEL / 2, n - p)
            row.update(estimate=float(coef[1]), lo=float(coef[1] - tq * se), hi=float(coef[1] + tq * se))
        out[u] = row
    return out


# ---------------------------------------------------------------- driver

def analyse(cap, bnd, data_dir=None, raw=None, sensitivity=True):
    h1, recs = run_h1(cap, bnd)
    res = dict(h1=h1, h1_windows=[{k: v for k, v in r.items()} for r in recs], q1=run_q1(cap),
               generations=generations(cap))
    if not sensitivity:
        return res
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
    sens["8_lagged_dZ"] = run_h1(cap, bnd, lagged=True)[0]
    sens["10_versions_as_units"] = dict(h1=run_h1(cap, bnd, by_version=True)[0],
                                        q1=run_q1(cap, by_version=True))
    sens["12_equal_scale_q1"] = dict(q1=run_q1(cap, equal_scale=True))
    res["sensitivity"] = sens
    return res


def fmt_interval(d):
    if d.get("estimate") is None:
        return "—"
    if d.get("lo") is None:
        return "%.3f" % d["estimate"]
    return "%.3f [%.3f, %.3f]" % (d["estimate"], d["lo"], d["hi"])


def report(res, manifest_note):
    h1, q1 = res["h1"], res["q1"]
    L = ["# Confirmatory results", "",
         "Generated by `04-analysis/confirmatory.py`. Do not edit by hand. %s" % manifest_note, "",
         "## Primary results", "",
         "| Question | Outcome | Estimate [95% interval] | Developers | Notes |",
         "|---|---|---|---|---|",
         "| H1 (β ≥ 0.5; positive-evidence test, cannot be contradicted) | **%s** | %s | %s | reliability of ΔZ (descriptive) %s; %s |" % (
             h1["outcome"], fmt_interval(h1), h1.get("n_units"),
             "%.3f" % h1["reliability"] if h1.get("reliability") is not None else "—",
             h1.get("reason") or "—"),
         "| Q1 (g ≥ 0.105) | **%s** | %s | %s | %s |" % (
             q1["outcome"], fmt_interval(q1), q1["n_units"], q1.get("reason") or "—"),
         "",
         "**H1, described two-sided (section 7.1, v0.7).** The measured association is β̂ = %s. This is a "
         "description of the measured data only: it does not test the latent β, and H1 has no \"contradicted\" "
         "outcome. Q1 measures acceleration within suite versions at the developers' frontier release dates." % fmt_interval(h1),
         ""]
    d = h1["dropped"]
    L += ["Windows with a computable slope: %d. Dropped: S above 0.95 at a boundary %d (share %s); "
          "S or K missing %d." % (h1["windows_with_slope"], d["s_cap"],
                                  "%.1f%%" % (100 * h1["s_cap_share"]) if h1["s_cap_share"] is not None else "—",
                                  d["missing_s_or_k"]), ""]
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
            L.append("| %s | %s | %s | %s |" % (k, x["outcome"], fmt_interval(x), note.strip() or "—"))
        for k in ("6a_independent_only", "6b_independent_and_D-A", "7_secondary_series", "9_revised_figures",
                  "9b_revised_secondary", "10_versions_as_units", "11_with_entrants"):
            if k in s:
                x = s[k]["h1"]
                note = x.get("reason") or "—"
                if "q1" in s[k]:
                    note += "; Q1: %s %s" % (s[k]["q1"]["outcome"], fmt_interval(s[k]["q1"]))
                L.append("| %s | %s | %s | %s |" % (k, x["outcome"], fmt_interval(x), note))
        for dev, x in s["4_leave_one_out"].items():
            L.append("| 4_leave_out %s | %s | %s | %s |" % (dev, x["outcome"], fmt_interval(x), x.get("reason") or "—"))
        lf = s["3_level_form"]
        L += ["", "**3. Level form:** " + (", ".join("%s %s" % (k, fmt_interval(lf[k])) for k in ("phi_minus_1", "lambda", "mu"))
                                           if "lambda" in lf else lf.get("reason", "not estimable")), ""]
        L += ["**5. Each developer separately:**", ""]
        for u, x in s["5_per_developer"].items():
            L.append("- %s: %d windows; %s" % (u, x["n_windows"],
                                                fmt_interval(x) if x["estimate"] is not None else x["reason"]))
        L.append("")
    L += ["## Generations and intervals (section 4; descriptive only)", ""]
    for u, g in res["generations"].items():
        L.append("- %s (counted from the %s): %d doublings; intervals (years) %s; ratios %s" % (
            u, g["counted_from"], len(g["crossings"]),
            ", ".join("%.2f" % x for x in g["intervals_years"]) or "—",
            ", ".join("%.2f" % x if x is not None else "—" for x in g["interval_ratios"]) or "—"))
    return "\n".join(L) + "\n"


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    root = Path(__file__).resolve().parents[1]
    ap.add_argument("--data", default=str(root / "03-data"))
    ap.add_argument("--out", default=str(root / "04-analysis" / "results"))
    a = ap.parse_args()
    man = prep.check_manifest(a.data)
    cap, bnd = load_processed(a.data)
    res = analyse(cap, bnd, data_dir=a.data)
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    note = "Data and code checked against the frozen manifest (%d files)." % len(man)
    (out / "confirmatory_results.json").write_text(json.dumps(res, indent=2, default=str) + "\n", encoding="utf-8")
    (out / "confirmatory_results.md").write_text(report(res, note), encoding="utf-8")
    print("H1:", res["h1"]["outcome"], "| Q1:", res["q1"]["outcome"])


if __name__ == "__main__":
    main()
