"""The registered confirmatory analysis (pre-registration, section 6).

Reads the frozen data set made by 03-data/scripts/prepare.py, checks it against
its manifest (section 5.3), and runs:

    H1   section 6.1: yearly windows, gate, reliability rule, fixed-effects
         regression, decision rule
    Q1   section 6.2: per-developer quadratic fit, interval across developers
    6.5  the nine sensitivity analyses
    4    generations and intervals (descriptive only)

    python 04-analysis/confirmatory.py --data 03-data --out 04-analysis/results

This script must not be run on real data before the freeze. Any difference
between it and section 6 is an error in one of them. It was checked against
the simulation's procedure (02-model/power_simulation.py) on simulated data:
see 04-analysis/tests/test_against_simulation.py.

Units: a unit is a developer within one benchmark segment (section 3.1). With
no unlinked suite versions, units and developers are the same.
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
REL_MIN = 0.8
LEVEL = 0.95
WINDOWS = (1, 2, 3, 4)          # window w runs from boundary w to boundary w + 1
MIN_MODELS_WINDOW = 3
MIN_WINDOWS = 3                 # gate: a unit qualifies with >= 3 eligible windows
MIN_UNITS = 2
MIN_MODELS_Q1 = 6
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


def unit_models(cap):
    """unit -> (developer, sorted list of (t, ln C)) for frontier observations."""
    units = {}
    for o in cap:
        if o["frontier"] and o["eligible"]:
            units.setdefault(o["unit_id"], (o["developer_id"], []))[1].append((o["t"], o["ln_c"]))
    for u in units:
        units[u][1].sort()
    return units


def slope(ts, ys):
    t, y = np.asarray(ts), np.asarray(ys)
    tm, ym = t.mean(), y.mean()
    return float(((t - tm) * (y - ym)).sum() / ((t - tm) ** 2).sum())


# ---------------------------------------------------------------- decisions

def decide(est, lo, hi, sesoi, contra=None):
    contra = sesoi if contra is None else contra
    if lo > sesoi:
        return "supported"
    if hi < contra:
        return "contradicted"
    return "inconclusive: positive, size unresolved" if lo > 0 else "inconclusive"


def category(outcome):
    return outcome.split(":")[0]


# ---------------------------------------------------------------- H1

def h1_windows(cap, bnd, lagged=False, need_h=False, exclude_dev=None):
    """Eligible windows (section 6.1). Returns records and counts of dropped windows."""
    units, B = unit_models(cap), boundary_table(bnd)
    recs, dropped = [], dict(too_few_models=0, missing_s_or_k=0, s_cap=0, no_lag=0, missing_h=0)
    with_models = 0
    for u, (dev, models) in sorted(units.items()):
        if dev == exclude_dev:
            continue
        for w in WINDOWS:
            pts = [(t, y) for t, y in models if w <= t < w + 1]
            if len(pts) < MIN_MODELS_WINDOW:
                dropped["too_few_models"] += 1
                continue
            with_models += 1
            r = slope([p[0] for p in pts], [p[1] for p in pts])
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
            recs.append(dict(unit=u, dev=dev, w=w, r=r, dz=z1 - z0, dk=k1["ln_k"] - k0["ln_k"],
                             dh=dh, b0=b0, b1=b1,
                             v0=(x0["se_s"] / (1 - x0["s"])) ** 2,
                             v1=(x1["se_s"] / (1 - x1["s"])) ** 2,
                             n_models=len(pts),
                             zbar=(z0 + z1) / 2, kbar=(k0["ln_k"] + k1["ln_k"]) / 2,
                             cbar=float(np.mean([p[1] for p in pts]))))
    return recs, dropped, with_models


def gate(recs):
    """Units with >= 3 eligible windows. The gate itself (>= 2) counts distinct
    developers, so one developer split into segments cannot pass it alone."""
    counts = {}
    for r in recs:
        counts[r["unit"]] = counts.get(r["unit"], 0) + 1
    qual = sorted(u for u, c in counts.items() if c >= MIN_WINDOWS)
    return [r for r in recs if r["unit"] in qual], qual


def n_developers(units):
    return len({u.rsplit("|", 1)[0] for u in units})


def noise_cov(recs):
    """Error covariance of dZ: dZ error = e(b1) - e(b0) at the developer's boundaries."""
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


def h1_estimate(recs, qual, window_fe=True, extra_h=False, sesoi=SESOI_BETA):
    """Reliability rule, regression and decision (section 6.1, 6.3)."""
    n = len(recs)
    extra = ("dk", "dh") if extra_h else ("dk",)
    Mz = fe_design(recs, qual, window_fe, extra)
    pz = Mz.shape[1]
    out = dict(n_windows=n, n_units=len(qual), units=qual, estimate=None, lo=None, hi=None,
               reliability=None, outcome=NOT_ID)
    if n - pz < 1 or np.linalg.matrix_rank(Mz) < pz:
        out["reason"] = "reliability not computable"
        return out
    dz = np.array([r["dz"] for r in recs])
    res_z = dz - Mz @ np.linalg.lstsq(Mz, dz, rcond=None)[0]
    var_z = res_z @ res_z / (n - pz)
    annih = np.eye(n) - Mz @ np.linalg.pinv(Mz)
    noise_var = np.trace(annih @ noise_cov(recs)) / (n - pz)
    rel = 1 - noise_var / var_z if var_z > 0 else -math.inf
    out["reliability"] = float(rel)
    M = np.column_stack([dz, Mz])
    p = M.shape[1]
    if n - p < 2 or np.linalg.matrix_rank(M) < p:
        out["reason"] = "regression not estimable (rank or degrees of freedom)"
        return out
    y = np.array([r["r"] for r in recs])
    coef, *_ = np.linalg.lstsq(M, y, rcond=None)
    resid = y - M @ coef
    cov = (resid @ resid / (n - p)) * np.linalg.inv(M.T @ M)
    est, se = float(coef[0]), math.sqrt(cov[0, 0])
    tq = stats.t.ppf(0.5 + LEVEL / 2, n - p)
    out.update(estimate=est, se=se, lo=est - tq * se, hi=est + tq * se, df=n - p,
               coef_dk=float(coef[1]))
    if extra_h:
        se_h = math.sqrt(cov[2, 2])
        out.update(coef_dh=float(coef[2]), coef_dh_lo=float(coef[2] - tq * se_h),
                   coef_dh_hi=float(coef[2] + tq * se_h))
    if rel < REL_MIN:
        out["reason"] = "S too imprecise (reliability %.3f < %.1f)" % (rel, REL_MIN)
        return out
    out["outcome"] = decide(est, out["lo"], out["hi"], sesoi, contra=rel * sesoi)
    out["reason"] = ""
    return out


def run_h1(cap, bnd, window_fe=True, lagged=False, extra_h=False, exclude_dev=None):
    recs, dropped, with_models = h1_windows(cap, bnd, lagged, extra_h, exclude_dev)
    recs, qual = gate(recs)
    base = dict(dropped=dropped, windows_with_models=with_models,
                s_cap_share=dropped["s_cap"] / with_models if with_models else None)
    if n_developers(qual) < MIN_UNITS:
        base.update(outcome=NOT_ID, reason="gate: fewer than %d qualifying developers" % MIN_UNITS,
                    n_units=len(qual), units=qual, n_windows=len(recs), estimate=None)
        return base, recs
    base.update(h1_estimate(recs, qual, window_fe, extra_h))
    return base, recs


# ---------------------------------------------------------------- Q1

def accel(ts, ys):
    tau = np.asarray(ts) - 2.5
    X = np.column_stack([np.ones_like(tau), tau, tau * tau])
    a, b, c = np.linalg.lstsq(X, np.asarray(ys), rcond=None)[0]
    return (2 * c / b if b > 0 else None), float(b)


def run_q1(cap):
    units = unit_models(cap)
    per = {}
    for u, (dev, models) in sorted(units.items()):
        pts = [(t, y) for t, y in models if 0 < t <= T_END]
        if len(pts) < MIN_MODELS_Q1:
            per[u] = dict(n_models=len(pts), qualifies=False, reason="fewer than 6 frontier models")
            continue
        a_d, b_d = accel([p[0] for p in pts], [p[1] for p in pts])
        per[u] = dict(n_models=len(pts), slope=b_d, accel=a_d, qualifies=a_d is not None,
                      reason="" if a_d is not None else "fitted slope not positive")
    acc = [v["accel"] for v in per.values() if v["qualifies"]]
    qual = [u for u, v in per.items() if v["qualifies"]]
    out = dict(units=per, n_units=len(acc), estimate=None, lo=None, hi=None)
    if n_developers(qual) < MIN_UNITS:
        out.update(outcome=NOT_ID, reason="gate: fewer than %d qualifying developers" % MIN_UNITS)
        return out
    D = len(acc)
    a = float(np.mean(acc))
    se = float(np.std(acc, ddof=1) / math.sqrt(D))
    tq = stats.t.ppf(0.5 + LEVEL / 2, D - 1)
    out.update(estimate=a, se=se, lo=a - tq * se, hi=a + tq * se, df=D - 1,
               outcome=decide(a, a - tq * se, a + tq * se, SESOI_Q1), reason="")
    return out


# ---------------------------------------------------------------- section 4

def generations(cap):
    """Doubling crossings from each unit's frontier value at L (descriptive)."""
    out = {}
    by_unit = {}
    for o in cap:
        by_unit.setdefault(o["unit_id"], []).append(o)
    for u, os_ in sorted(by_unit.items()):
        os_.sort(key=lambda o: (o["release_date"], o["model_id"]))
        before = [o["ln_c"] for o in os_ if o["t"] <= 0]
        after = [o for o in os_ if o["frontier"] and o["eligible"] and 0 < o["t"] <= T_END]
        if not after:
            continue
        base = max(before) if before else after[0]["ln_c"]
        start = "frontier value at L" if before else "first frontier model after L"
        crossings, level = [], 1
        for o in after:
            while o["ln_c"] >= base + level * math.log(2):
                crossings.append(dict(generation=level, date=o["release_date"], t=o["t"]))
                level += 1
        ts = [c["t"] for c in crossings]
        intervals = [b - a for a, b in zip(ts, ts[1:])]
        ratios = [b / a if a > 0 else None for a, b in zip(intervals, intervals[1:])]
        out[u] = dict(counted_from=start, crossings=crossings, intervals_years=intervals,
                      interval_ratios=ratios)
    return out


# ---------------------------------------------------------------- level form

def level_form(recs_all, qual_min=MIN_WINDOWS):
    """Sensitivity 3: ln r = a_d + (phi-1) ln C-bar + lam Z-bar + mu ln K-bar, r > 0."""
    recs = [r for r in recs_all if r["r"] > 0]
    recs, qual = gate(recs)
    if n_developers(qual) < MIN_UNITS:
        return dict(outcome="not estimable", reason="gate after keeping r > 0")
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
    """Sensitivity 5: r on dZ and dlnK for each unit separately, where estimable."""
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
                         ("9b_revised_secondary", dict(series="secondary", vintage="latest"))):
            alt = prep.prepare(data_dir, raw=raw, **kw)
            if alt["options"]["series"] == "secondary" and not alt["options"]["secondary_calibrated"]:
                sens[name] = dict(h1=dict(outcome="not used", estimate=None,
                                          reason="ECI conversion not calibrated at lock; "
                                                 "Q1 only (its estimand does not depend on the scale)"))
            else:
                sens[name] = dict(h1=run_h1(alt["capability"], alt["boundaries"])[0])
            if name.startswith(("7", "9")):
                sens[name]["q1"] = run_q1(alt["capability"])
    sens["8_lagged_dZ"] = run_h1(cap, bnd, lagged=True)[0]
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
         "| Question | Outcome | Estimate [95% interval] | Units | Notes |",
         "|---|---|---|---|---|",
         "| H1 (β ≥ 0.5) | **%s** | %s | %s | reliability %s; %s |" % (
             h1["outcome"], fmt_interval(h1), h1.get("n_units"),
             "%.3f" % h1["reliability"] if h1.get("reliability") is not None else "—",
             h1.get("reason") or "—"),
         "| Q1 (A ≥ 0.105) | **%s** | %s | %s | %s |" % (
             q1["outcome"], fmt_interval(q1), q1["n_units"], q1.get("reason") or "—"),
         ""]
    d = h1["dropped"]
    L += ["Windows with at least three frontier models: %d. Dropped: S above 0.95 at a boundary %d "
          "(share %s); S or K missing %d." % (h1["windows_with_models"], d["s_cap"],
                                               "%.1f%%" % (100 * h1["s_cap_share"]) if h1["s_cap_share"] is not None else "—",
                                               d["missing_s_or_k"]), ""]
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
                  "9b_revised_secondary"):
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
    note = "Data checked against the frozen manifest (%d files)." % len(man)
    (out / "confirmatory_results.json").write_text(json.dumps(res, indent=2, default=str) + "\n", encoding="utf-8")
    (out / "confirmatory_results.md").write_text(report(res, note), encoding="utf-8")
    print("H1:", res["h1"]["outcome"], "| Q1:", res["q1"]["outcome"])


if __name__ == "__main__":
    main()
