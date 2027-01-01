"""Fix the conversion of the secondary capability series at lock.

The secondary series is the Epoch Capabilities Index (ECI), a linear scale.
Its values track the logarithm of the primary series (METR 50% time horizon),
but they are not themselves a ratio scale (pre-registration, section 3.1). At
lock, ECI is converted to the primary series' units by a single constant k:
ECI points per doubling of the 50% time horizon. k is estimated once, from data
published before L, and then frozen:

    ECI_m = a + k * log2(horizon_m)      ordinary least squares over models m

Input: 03-data/raw/secondary_calibration_overlap.csv, with columns model_id,
developer_id, release_date, eci, horizon_minutes, source_url: every model with
both measures published before L (METR's Time Horizon 1.1 and the last copy of the
ECI; the rule is in section 3.1). It is committed in raw/, so the manifest covers it.

Stability of k (section 3.1; GPT-6.2 re-review, finding 14) is reported, not
tested: k is also fitted for each developer with at least five overlap models,
and for the earlier and the later half of the overlap models by release date.
These fits are written next to k; they do not change it.

The regression direction is fixed: ECI on log2(horizon). Error in the
horizons biases k towards zero, which inflates the converted ln C; H1 on the
ECI is therefore a sensitivity analysis with an approximate comparison to 0.5. Rules:
- at least 10 different models;
- R^2 of the fit at least 0.8.
A model listed twice, a value that is not a number or a horizon that is not positive
is an error in the data and stops the program; nothing is written.
If either fails, k is not set: the secondary series is then used only for Q1,
whose estimand does not depend on the scale, and this is recorded.

    python 03-data/scripts/calibrate_secondary.py overlap.csv --study 03-data/raw/study.json

The bend of the index against the horizon (section 4.2) is measured on the same
models, if k is set.

The result is written into study.json (secondary_points_per_doubling,
secondary_bend and the fit details) and committed with the lock.
"""

import argparse
import csv
import json
from datetime import date
from pathlib import Path

import numpy as np
from scipy import stats

MIN_MODELS = 10
MIN_R2 = 0.8
MIN_MODELS_STABILITY = 5
LEVEL = 0.95


def check(rows):
    """Stop on rows that are not measurements of different models (GPT-6.2 review of the
    final version, B1 and B2: two models listed five times each passed as ten)."""
    seen = set()
    for r in rows:
        m = (r["model_id"] or "").strip()
        if not m or m in seen:
            raise SystemExit("model_id %s: %r" % ("occurs twice" if m else "is missing", m))
        seen.add(m)
        for field, low in (("eci", -np.inf), ("horizon_minutes", 0)):
            try:
                x = float(r[field])
            except (TypeError, ValueError):
                x = np.nan
            if not (np.isfinite(x) and x > low):
                raise SystemExit("%s of %s is not usable: %r" % (field, m, r[field]))


def fit(eci, horizon_minutes):
    x = np.log2(np.asarray(horizon_minutes, float))
    y = np.asarray(eci, float)
    n = len(x)
    res = dict(n_models=n, a=None, k=None, r2=None)
    if n < MIN_MODELS:
        return res, False, "fewer than %d models with both measures" % MIN_MODELS
    if np.ptp(x) == 0 or np.ptp(y) == 0:
        return res, False, "all models have the same value on one of the measures"
    X = np.column_stack([np.ones(n), x])
    coef, *_ = np.linalg.lstsq(X, y, rcond=None)
    resid = y - X @ coef
    r2 = 1 - (resid @ resid) / ((y - y.mean()) @ (y - y.mean()))
    res.update(a=float(coef[0]), k=float(coef[1]), r2=float(r2))
    if not coef[1] > 0:
        return res, False, "ECI does not rise with the time horizon"
    if r2 < MIN_R2:
        return res, False, "R^2 %.3f below %.1f" % (r2, MIN_R2)
    return res, True, "calibrated"


def bend(eci, horizon_minutes):
    """How far the index may be bent against log2 of the time horizon (section 4.2):
    a squared term is added to the fit. Returns the index value at the centre of the
    models (reference), the range of index values it was measured on, its slope there in points per doubling, and the change of the
    slope per doubling, as a share of it, at both ends of the 95% interval."""
    x, y = np.log2(np.asarray(horizon_minutes, float)), np.asarray(eci, float)
    n = len(x)
    if n < MIN_MODELS or len(np.unique(x)) < 3:
        return None
    x = x - x.mean()
    X = np.column_stack([np.ones(n), x, x * x])
    coef, *_ = np.linalg.lstsq(X, y, rcond=None)
    e = y - X @ coef
    half = stats.t.ppf(0.5 + LEVEL / 2, n - 3) * np.sqrt(np.linalg.inv(X.T @ X)[2, 2] * (e @ e) / (n - 3))
    if not coef[1] > 0:
        return None
    return dict(index_low=float(y.min()), index_high=float(y.max()), reference=float(coef[0]), slope=float(coef[1]),
                change_low=float(2 * (coef[2] - half) / coef[1]), change=float(2 * coef[2] / coef[1]),
                change_high=float(2 * (coef[2] + half) / coef[1]))


def slope_only(eci, horizon_minutes):
    """Least-squares k for a subset (no rules applied); None below five models."""
    x = np.log2(np.asarray(horizon_minutes, float))
    y = np.asarray(eci, float)
    if len(x) < MIN_MODELS_STABILITY or np.ptp(x) == 0:
        return dict(n_models=len(x), k=None)
    X = np.column_stack([np.ones(len(x)), x])
    coef, *_ = np.linalg.lstsq(X, y, rcond=None)
    return dict(n_models=len(x), k=float(coef[1]))


def stability(rows):
    """Descriptive fits of k by developer and by half of the release dates."""
    out = dict(by_developer={}, by_half={})
    if not rows or "developer_id" not in rows[0] or "release_date" not in rows[0]:
        out["note"] = "developer_id or release_date missing: stability fits not computed"
        return out
    devs = sorted({r["developer_id"] for r in rows})
    for d in devs:
        sub = [r for r in rows if r["developer_id"] == d]
        if len(sub) >= MIN_MODELS_STABILITY:
            out["by_developer"][d] = slope_only([float(r["eci"]) for r in sub],
                                                [float(r["horizon_minutes"]) for r in sub])
    srt = sorted(rows, key=lambda r: (r["release_date"], r["model_id"]))
    h = len(srt) // 2
    for name, sub in (("earlier", srt[:h]), ("later", srt[h:])):
        out["by_half"][name] = dict(slope_only([float(r["eci"]) for r in sub],
                                               [float(r["horizon_minutes"]) for r in sub]),
                                    first=sub[0]["release_date"] if sub else None,
                                    last=sub[-1]["release_date"] if sub else None)
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("overlap_csv")
    ap.add_argument("--study", required=True)
    a = ap.parse_args()
    with open(a.overlap_csv, newline="", encoding="utf-8") as f:
        rows = [r for r in csv.DictReader(f)]
    check(rows)
    res, ok, why = fit([float(r["eci"]) for r in rows], [float(r["horizon_minutes"]) for r in rows])
    study_path = Path(a.study)
    study = json.loads(study_path.read_text(encoding="utf-8"))
    study["secondary_calibration"] = dict(res, decision=why, date=date.today().isoformat(),
                                          input=Path(a.overlap_csv).name,
                                          stability_descriptive=stability(rows))
    if ok:
        study["secondary_points_per_doubling"] = res["k"]
    else:
        study.pop("secondary_points_per_doubling", None)
    b = bend([float(r["eci"]) for r in rows], [float(r["horizon_minutes"]) for r in rows]) if ok else None
    if b:
        study["secondary_bend"] = b
    else:
        study.pop("secondary_bend", None)
    with open(study_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(json.dumps(study, indent=2) + "\n")
    print(why, res)


if __name__ == "__main__":
    main()
