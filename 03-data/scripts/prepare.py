"""Prepare the confirmatory data set from the raw files.

Implements sections 3.1-3.4, 4 (study time), 5.1, 5.2 and 5.3 (manifest) of
the pre-registration v0.8 (00-preregistration/hypothesis.md). The file formats are
described in 03-data/SCHEMA.md. Any difference between this script and those
sections is an error in one of them.

    python 03-data/scripts/prepare.py --data 03-data            # writes processed/
    python 03-data/scripts/prepare.py --data 03-data --freeze   # also writes the manifest

Options for sensitivity analyses (used by 04-analysis/confirmatory.py, which
calls prepare() directly): capability series (primary / secondary), vintage
(first / latest published figure), the source tags allowed for S, K and H, and
whether developers that entered the list after L are included.

Requires Python 3.10+, numpy and scipy.
"""

import argparse
import csv
import hashlib
import json
import math
import platform
import re
import subprocess
from datetime import date, timedelta
from pathlib import Path

import numpy as np
from scipy import stats

YEARS = 5                      # boundaries at L + 12, 24, 36, 48, 60 months
TAGS = ["I", "D-A", "D-B", "D"]  # highest independence first (section 5.2)
QUANTITIES = ("S", "K", "H")
LINK_MIN_MODELS = 5            # section 3.1: offset linking, for generations only
LEVEL = 0.95
CONSECUTIVE_MIN = 4            # validity check 5
INDEX_MIN_SHARE = 0.8          # section 4.2: share of the known frontier models an edition must still have
INDEX_FIRST_MONTH, INDEX_LAST_MONTH = 36, 66     # the edition used is from L + 36 to L + 66 months
ROOT = Path(__file__).resolve().parents[2]
# code and design files bound to the data freeze (section 5.3)
CODE_FILES = ("00-preregistration/hypothesis.md", "03-data/scripts/prepare.py",
              "04-analysis/confirmatory.py", "requirements.txt")

RAW_FILES = {
    "study": "study.json",
    "developers": "developers.csv",
    "capability": "capability.csv",
    "suite_versions": "suite_versions.csv",
    "series": "series.csv",
    "measurements": "measurements.csv",
    "index_developers": "index_developers.csv",     # section 4.2; both files may be absent
    "index_editions": "index_editions.csv",
    "before_lock": "capability_before_L.csv",       # section 4: starting points of the generations; may be absent
}

COLUMNS = {
    "developers": ["developer_id", "name", "parent_id", "inclusion_basis", "basis_date",
                   "basis_source_url", "notes"],
    "capability": ["record_id", "series", "developer_id", "model_id", "model_name",
                   "release_date", "announced_date", "first_evaluated_date", "suite_version",
                   "designated_frontier", "designation_source_url", "designation_date", "horizon_minutes", "index_value", "ci_low_minutes", "ci_high_minutes", "published_date",
                   "source_url", "notes"],
    "suite_versions": ["series", "suite_version", "order", "combined", "notes"],
    "series": ["series_id", "quantity", "developer_id", "publisher", "source_tag",
               "definition_url", "sampling_design", "check_public", "check_defined",
               "check_scope", "attribution_method_url", "attribution_method_published",
               "deviations", "ai_systems", "author_exposure", "notes"],
    "measurements": ["record_id", "series_id", "period_start", "period_end", "value",
                     "range_low", "range_high", "rounding_step", "se_reported", "unit",
                     "published_date", "source_url", "notes"],
    "index_developers": ["developer_id", "name", "parent_id", "inclusion_basis", "basis_date",
                         "basis_source_url", "notes"],
    "index_editions": ["edition_date", "developer_id", "model_id", "index_value"],
    "before_lock": ["developer_id", "model_id", "suite_version", "release_date", "horizon_minutes", "source_url", "notes"],
}


class SchemaError(ValueError):
    pass


# ---------------------------------------------------------------- dates

def parse_date(s):
    """YYYY-MM-DD (SCHEMA.md section 2) or empty. Anything else is an error in the
    raw data: date.fromisoformat also reads 20280202, which sorts before every
    dashed date as text (code audit of v0.8, part A, defect 5)."""
    if not s:
        return None
    if not re.fullmatch("[0-9]{4}-[0-9]{2}-[0-9]{2}", s):
        raise SchemaError("not a date in the form YYYY-MM-DD: %r" % s)
    try:
        return date.fromisoformat(s)
    except ValueError:
        raise SchemaError("not a calendar date: %r" % s)


def check_dates(rows, fname, idcol):
    """Every date column of every record, before any record is used or dropped."""
    for r in rows:
        for c, v in r.items():
            if c.endswith("_date") or c in ("period_start", "period_end", "attribution_method_published"):
                try:
                    parse_date(v)
                except SchemaError as e:
                    raise SchemaError("%s %s, %s: %s" % (fname, r[idcol], c, e))


def add_months(d, months):
    y, m = divmod(d.month - 1 + months, 12)
    y, m = d.year + y, m + 1
    last = (date(y + (m == 12), m % 12 + 1, 1) - timedelta(days=1)).day
    return date(y, m, min(d.day, last))


def boundary_dates(lock):
    """B_0 = L, B_k = L + 12k months (k = 1..5)."""
    return [add_months(lock, 12 * k) for k in range(YEARS + 1)]


def study_time(d, B):
    """Study time in years: exactly k at boundary B_k, linear in days between
    boundaries; outside [L, L + 60 months] days / 365.25 from the nearest end."""
    if d <= B[0]:
        return (d - B[0]).days / 365.25
    for k in range(YEARS):
        if d < B[k + 1]:
            return k + (d - B[k]).days / (B[k + 1] - B[k]).days
    return YEARS + (d - B[YEARS]).days / 365.25


def quarter_of(d):
    """(first day, last day) of the calendar quarter containing d."""
    q0 = 3 * ((d.month - 1) // 3) + 1
    start = date(d.year, q0, 1)
    return start, add_months(start, 3) - timedelta(days=1)


def target_quarter(b):
    """The calendar quarter whose last day is nearest to boundary date b (ties:
    the earlier quarter). S and K for boundary b must cover exactly this quarter;
    H is taken at its last day (section 3.3)."""
    cands = []
    start, _ = quarter_of(b)
    for k in (-1, 0, 1):
        s = add_months(start, 3 * k)
        e = add_months(s, 3) - timedelta(days=1)
        cands.append((abs((e - b).days), e, s))
    _, e, s = min(cands)
    return s, e


# ---------------------------------------------------------------- reading

def read_csv(path, kind):
    if not path.exists():
        return []
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        missing = [c for c in COLUMNS[kind] if c not in (reader.fieldnames or [])]
        if missing:
            raise SchemaError("%s: missing columns %s" % (path.name, missing))
        names = [n.strip() for n in reader.fieldnames]          # the last of two equal columns used to win silently
        if len(set(names)) < len(names):                        # (code audit of v0.9, part H, defect 6)
            raise SchemaError("%s: a column name occurs twice" % path.name)
        rows = list(reader)
        if any(None in row for row in rows):
            raise SchemaError("%s: a row has more fields than the header" % path.name)
        return [{k: (v or "").strip() for k, v in row.items()} for row in rows]


def load_raw(data_dir):
    raw = Path(data_dir) / "raw"
    study = json.loads((raw / RAW_FILES["study"]).read_text(encoding="utf-8"))
    out = {"study": study}
    for kind in COLUMNS:
        out[kind] = read_csv(raw / RAW_FILES[kind], kind)
    return out


def num(s, what):
    try:
        return float(s)
    except ValueError:
        raise SchemaError("not a number: %s = %r" % (what, s))


# ---------------------------------------------------------------- developers

def developer_roots(rows, log):
    """Map every listed developer id to its parent organisation (section 5.2)."""
    parent = {}
    check_dates(rows, "developers.csv", "developer_id")
    for r in rows:
        if "|" in r["developer_id"]:
            # "|" separates a developer from a suite version in unit identifiers
            # (code audit of v0.8, part C, defect 1)
            raise SchemaError("developers.csv: developer_id may not contain '|': %s" % r["developer_id"])
        if r["developer_id"] in parent:
            raise SchemaError("developers.csv: duplicate id %s" % r["developer_id"])
        parent[r["developer_id"]] = r["parent_id"]

    def root(x):
        seen = set()
        while parent.get(x):
            if x in seen:
                raise SchemaError("developers.csv: parent cycle at %s" % x)
            seen.add(x)
            x = parent[x]
            if x not in parent:
                raise SchemaError("developers.csv: unknown parent %s" % x)
        return x

    roots = {d: root(d) for d in parent}
    for d, r in roots.items():
        if r != d:
            log.append(dict(file="developers.csv", record_id=d, decision="merge",
                            rule="5.2", reason="subsidiary counted with %s" % r))
    return roots


# ---------------------------------------------------------------- linking

def link_fit(x_old, y_new):
    """Section 3.1 linking, used for generations (section 4) only: consecutive
    suite versions are linked by an offset, ln C_new = ln C_old + a, if at least
    five models were measured on both. The slope of a least-squares fit is
    reported as a diagnostic of the equal-scale assumption; it does not decide."""
    x, y = np.asarray(x_old, float), np.asarray(y_new, float)
    n = len(x)
    res = dict(n_overlap=n, span_doublings=(x.max() - x.min()) / math.log(2) if n else 0.0,
               a=None, b=None, b_lo=None, b_hi=None)
    if n < LINK_MIN_MODELS:
        return res, False, "fewer than %d overlap models" % LINK_MIN_MODELS
    res["a"] = float(np.mean(y - x))
    # centred, so that it cannot fail when the old values are nearly equal; without a
    # usable slope the diagnostic stays empty and the link stands (code audit of
    # v0.8, part A, defect 1: a singular matrix used to stop the preparation)
    dx, dy = x - x.mean(), y - y.mean()
    sxx = float(dx @ dx)
    if sxx > 0:
        b = float(dx @ dy) / sxx
        resid = dy - b * dx
        se_b = math.sqrt(float(resid @ resid) / (n - 2) / sxx)
        tq = float(stats.t.ppf(0.5 + LEVEL / 2, n - 2))
        if math.isfinite(b) and math.isfinite(se_b):
            res.update(b=b, b_lo=b - tq * se_b, b_hi=b + tq * se_b)
    return res, True, "linked by offset"


# ---------------------------------------------------------------- capability

def check_unique(rows, col, fname):
    seen = set()
    for r in rows:
        if r[col] in seen or not r[col]:
            raise SchemaError("%s: missing or duplicate %s %r" % (fname, col, r[col]))
        seen.add(r[col])


def version_order(rows, series):
    """{suite version: order} for one series. A version listed twice, an order used
    twice or an order that is not an integer is an error in the raw data: the
    newest version would depend on the order of the rows (code audit of v0.8,
    part A, defect 3)."""
    order = {}
    for r in rows:
        if r["series"] != series:
            continue
        try:
            n = int(r["order"])
        except ValueError:
            raise SchemaError("suite_versions.csv: order of %s is not an integer: %r" % (r["suite_version"], r["order"]))
        if r["suite_version"] in order or n in order.values():
            raise SchemaError("suite_versions.csv: %s version %s or its order %d is listed twice"
                              % (series, r["suite_version"], n))
        order[r["suite_version"]] = n
    return order


def capability_ln(r, series, study):
    """ln C for a record. Primary: ln of the 50% time horizon in minutes.
    Secondary (Epoch Capabilities Index, a linear scale that tracks ln C):
    ln C = ECI * ln 2 / k, with k ECI points per doubling of the primary series,
    fixed at lock (03-data/scripts/calibrate_secondary.py). Without k the ECI is
    used as it is ("uncalibrated"), which only Q1 may use (its estimand is
    unchanged by rescaling)."""
    rid = r["record_id"]
    if series == "primary":
        if not r["horizon_minutes"]:
            return None
        v = num(r["horizon_minutes"], "horizon_minutes " + rid)
        if not 0 < v < math.inf:
            raise SchemaError("capability.csv %s: horizon must be positive and finite" % rid)
        return math.log(v)
    if not r["index_value"]:
        return None
    v = num(r["index_value"], "index_value " + rid)
    if not math.isfinite(v):
        raise SchemaError("capability.csv %s: index value must be finite" % rid)
    k = study.get("secondary_points_per_doubling")
    if k is None or k == "":
        return v
    k = num(k, "study.json secondary_points_per_doubling")
    if not 0 < k < math.inf:
        raise SchemaError("study.json: secondary_points_per_doubling must be positive and finite")
    out = v * math.log(2) / k
    if not math.isfinite(out):
        raise SchemaError("capability.csv %s: ln C = ECI ln 2 / k is not finite" % rid)
    return out


def model_cutoff(rows, roots, lock, first_fig):
    """Rule 5.1.2 belongs to the model, not to a record: {(developer, model): reasons}
    for models announced, evaluated or with a published figure on or before L
    according to ANY of their records, on either capability series and any suite
    version, including records dropped for other reasons. (Until the fourth
    GPT-6.2 re-review of v0.8, finding 2, only the record finally used was read.)
    A model whose records give different release dates is an error in the raw data."""
    first, release = {}, {}
    for r in rows:
        if r["developer_id"] not in roots:
            continue
        key = (roots[r["developer_id"]], r["model_id"])
        for col, what in (("announced_date", "announced"), ("first_evaluated_date", "evaluated")):
            d = parse_date(r[col])
            if d is not None:
                k = (key, what)
                first[k] = min(d, first.get(k, d))
        d = parse_date(r["release_date"])
        if d is not None and release.setdefault(key, d) != d:
            raise SchemaError("capability.csv: model %s of %s has conflicting release dates"
                              % (r["model_id"], key[0]))
    out = {}
    for (key, what), d in sorted(first.items()):
        if not d > lock:
            out.setdefault(key, []).append("%s on or before L" % what)
    for key, d in first_fig.items():
        if not d > lock:
            out.setdefault(key, []).append("a figure for the model was published on or before L")
    return out


def prepare_capability(raw, lock, B, roots, series, vintage, log):
    check_unique(raw["capability"], "record_id", "capability.csv")
    check_dates(raw["capability"], "capability.csv", "record_id")
    for r in raw["capability"]:
        if r["series"] not in ("primary", "secondary"):
            raise SchemaError("capability.csv %s: series must be primary or secondary" % r["record_id"])
    # versions left out in sensitivity analysis 13 (without_versions); their records still
    # count for the designation and for the dates on which a model was known (below)
    skip = raw.get("left_out_versions", ())
    rows = [r for r in raw["capability"] if r["series"] == series and not (series == "primary" and r["suite_version"] in skip)]
    # the designation belongs to the model (section 3.1, v0.7): every record of a
    # model must carry 0 or 1, and all must agree, checked before any record is
    # dropped (missing values, vintage). Corrected after the GPT-6.2 re-review of
    # v0.7, finding 13: the check used to see only the figures kept.
    # Since the second GPT-6.2 re-review of v0.8 (finding 5) the check covers the
    # records of both capability series, not only the series being prepared, so a
    # model cannot be frontier on one series and not on the other.
    desig, desig_date, desig_url = {}, {}, {}
    for r in raw["capability"]:
        if r["developer_id"] not in roots:
            continue
        if r["designated_frontier"] not in ("0", "1"):
            raise SchemaError("capability.csv %s: designated_frontier must be 0 or 1 (section 3.1, v0.7)"
                              % r["record_id"])
        key = (roots[r["developer_id"]], r["model_id"])
        if desig.setdefault(key, r["designated_frontier"]) != r["designated_frontier"]:
            raise SchemaError("capability.csv: model %s of %s has conflicting designated_frontier values"
                              % (r["model_id"], key[0]))
        # v0.8 (GPT-6.2 re-review of v0.7, finding 13): the designation's source and
        # the date of that source are required on every record; the date must be the
        # same on all of them. The URLs may differ (several documents can carry the
        # same designation); a difference is written to the inclusion log for the
        # critic (fourth GPT-6.2 re-review of v0.8, finding 3)
        d = parse_date(r["designation_date"])
        if not r["designation_source_url"] or d is None:
            raise SchemaError("capability.csv %s: designation source URL and date are required (section 3.1, v0.8)"
                              % r["record_id"])
        if desig_date.setdefault(key, d) != d:
            raise SchemaError("capability.csv: model %s of %s has conflicting designation dates"
                              % (r["model_id"], key[0]))
        if desig_url.setdefault(key, r["designation_source_url"]) != r["designation_source_url"]:
            log.append(dict(file="capability.csv", record_id=r["record_id"], decision="note", rule="3.1",
                            reason="designation source URL differs from the model's first record"))
    # a designation whose source is dated after the model's first published figure
    # (on either capability series) could have been made with the figure in view:
    # the model's records are excluded (section 3.1, v0.8)
    first_fig = {}
    for r in raw["capability"]:
        pub = parse_date(r["published_date"])
        if r["developer_id"] in roots and pub is not None:
            key = (roots[r["developer_id"]], r["model_id"])
            first_fig[key] = min(pub, first_fig.get(key, pub))
    late = {key for key, d in desig_date.items() if key in first_fig and d > first_fig[key]}
    before_lock = model_cutoff(raw["capability"], roots, lock, first_fig)
    # one figure per (developer, model, suite version): first or latest published
    groups = {}
    for r in rows:
        rid = r["record_id"]
        if r["developer_id"] not in roots:
            log.append(dict(file="capability.csv", record_id=rid, decision="exclude",
                            rule="5.2", reason="developer not in developer list"))
            continue
        if (roots[r["developer_id"]], r["model_id"]) in late:
            log.append(dict(file="capability.csv", record_id=rid, decision="exclude", rule="3.1",
                            reason="designation source dated after the model's first published figure"))
            continue
        ln_c = capability_ln(r, series, raw["study"])
        if not r["release_date"] or not r["published_date"] or ln_c is None:
            log.append(dict(file="capability.csv", record_id=rid, decision="exclude",
                            rule="3.4", reason="release date, publication date or value missing"))
            continue
        r = dict(r, _ln_c=ln_c)
        key = (roots[r["developer_id"]], r["model_id"], r["suite_version"])
        groups.setdefault(key, []).append(r)
    figures = {}
    for key, rs in groups.items():
        rs = sorted(rs, key=lambda r: (r["published_date"], r["record_id"]))
        chosen = rs[0] if vintage == "first" else rs[-1]
        for r in rs:
            if r is not chosen:
                log.append(dict(file="capability.csv", record_id=r["record_id"],
                                decision="exclude", rule="5.1.5",
                                reason="not the %s-published figure" % vintage))
        figures[key] = dict(ln_c=chosen["_ln_c"],
                            release=parse_date(chosen["release_date"]),
                            first_published=parse_date(rs[0]["published_date"]),
                            designated=chosen["designated_frontier"] == "1",
                            record_id=chosen["record_id"])

    # suite versions, ordered. Every version is its own segment for H1 and Q1
    # (intercept per version, section 3.1); consecutive versions are linked by an
    # offset into chains for the generation counts only (section 4).
    versions = sorted({k[2] for k in figures})
    order = version_order(raw["suite_versions"], series)
    # the order is needed for every version recorded, also one whose figures were
    # all dropped (code audit of v0.8, part A, defect 6)
    recorded = sorted({r["suite_version"] for r in rows})
    if len(recorded) > 1:
        unknown = [v for v in recorded if v not in order]
        if unknown:
            raise SchemaError("suite_versions.csv: no order for %s %s" % (series, unknown))
        versions.sort(key=lambda v: order[v])
    linking, offsets, chain_of = [], {}, {}
    chain = versions[0] if versions else None
    for i, v in enumerate(versions):
        if i == 0:
            chain_of[v] = chain
            continue
        old = versions[i - 1]
        if series == "secondary" and not raw["study"].get("secondary_points_per_doubling"):
            linking.append(dict(series=series, old=old, new=v, decision="separate chain",
                                reason="ECI conversion not calibrated: versions not linked"))
            chain = v
            chain_of[v] = chain
            continue
        between = [u for u in order if order[old] < order[u] < order[v]]
        if between:
            # only consecutive registered versions are linked (code audit of v0.8,
            # part A, defect 2: a version without usable figures was skipped)
            linking.append(dict(series=series, old=old, new=v, decision="separate chain",
                                reason="not consecutive: no usable figures on %s"
                                       % ", ".join(sorted(between, key=order.get))))
            chain = v
            chain_of[v] = chain
            continue
        by_model_old = {(k[0], k[1]): f["ln_c"] for k, f in figures.items() if k[2] == old}
        pairs = [(by_model_old[(k[0], k[1])], f["ln_c"]) for k, f in figures.items()
                 if k[2] == v and (k[0], k[1]) in by_model_old]
        res, ok, why = link_fit([p[0] for p in pairs], [p[1] for p in pairs])
        linking.append(dict(series=series, old=old, new=v, decision="link" if ok else "separate chain",
                            reason=why, **res))
        if ok:
            offsets[old] = res["a"]
        else:
            chain = v
        chain_of[v] = chain

    def to_chain_scale(ln_c, v):
        """Convert a value on version v to the newest version of v's chain (offsets)."""
        i = versions.index(v)
        while i + 1 < len(versions) and chain_of[versions[i + 1]] == chain_of[v]:
            ln_c = ln_c + offsets[versions[i]]
            i += 1
        return ln_c

    # one observation per (developer, model): its figure on the newest version
    per_model = {}
    for (dev, model, v), f in figures.items():
        rank = versions.index(v)
        if (dev, model) not in per_model or rank > per_model[(dev, model)][0]:
            per_model[(dev, model)] = (rank, v, f)
    for (dev, model, v), f in sorted(figures.items()):
        if v != per_model[(dev, model)][1]:
            log.append(dict(file="capability.csv", record_id=f["record_id"], decision="not used", rule="3.1",
                            reason="the model has a figure on a newer suite version"))
    obs = []
    for (dev, model), (rank, v, f) in per_model.items():
        reasons = []
        if not f["release"] > lock:
            reasons.append(("5.1.1", "released on or before L"))
        reasons += [("5.1.2", why) for why in before_lock.get((dev, model), ())]
        if not f["first_published"] > lock:
            reasons.append(("5.1.3", "figure first published on or before L"))
        for rule, why in reasons:
            log.append(dict(file="capability.csv", record_id=f["record_id"],
                            decision="not an observation", rule=rule,
                            reason=why))
        if not reasons:
            log.append(dict(file="capability.csv", record_id=f["record_id"], decision="include", rule="5.1",
                            reason="observation; %s" % ("frontier model" if desig[(dev, model)] == "1"
                                                        else "not a frontier model, so not used by H1 or Q1")))
        ch = chain_of[v]
        obs.append(dict(series=series, developer_id=dev, suite_version=v, chain=ch,
                        unit_id="%s|%s" % (dev, ch), model_id=model,
                        release_date=f["release"].isoformat(), t=study_time(f["release"], B),
                        ln_c=f["ln_c"], ln_c_chain=to_chain_scale(f["ln_c"], v),
                        eligible=int(not reasons), record_id=f["record_id"]))

    # frontier models (section 3.1, v0.7): designated from release documents,
    # without the measured figure. v0.6's record-high rule is no longer used.
    for o in obs:
        o["frontier"] = int(desig[(o["developer_id"], o["model_id"])])
    obs.sort(key=lambda o: (o["developer_id"], o["release_date"], o["model_id"]))
    return obs, linking


# ---------------------------------------------------------------- S, K, H

def prepare_measurements(raw, lock, B, roots, vintage, tags_allowed, log):
    QUARTERS = {j: target_quarter(B[j]) for j in range(1, YEARS + 1)}
    check_unique(raw["series"], "series_id", "series.csv")
    check_unique(raw["measurements"], "record_id", "measurements.csv")
    check_dates(raw["series"], "series.csv", "series_id")
    check_dates(raw["measurements"], "measurements.csv", "record_id")
    series = {}
    for r in raw["series"]:
        if r["quantity"] not in QUANTITIES:
            raise SchemaError("series.csv %s: quantity must be S, K or H" % r["series_id"])
        series[r["series_id"]] = r
    by_series = {}
    for m in raw["measurements"]:
        if m["series_id"] not in series:
            raise SchemaError("measurements.csv %s: unknown series" % m["record_id"])
        by_series.setdefault(m["series_id"], []).append(m)

    passing = {}            # (developer, quantity) -> list of candidate series
    for sid, info in series.items():
        q = info["quantity"]
        fails = []
        dev = info["developer_id"]
        if dev not in roots:
            fails.append(("5.2", "developer not in developer list"))
        else:
            dev = roots[dev]
        for col, check in (("check_public", "public"), ("check_defined", "defined"),
                           ("check_scope", "scope")):
            if info[col] != "pass":
                fails.append(("3.4", "validity check '%s' not passed" % check))
        if info["source_tag"] not in TAGS:
            fails.append(("3.4", "validity check 'tagged' not passed"))
        if q == "S" and not info["sampling_design"]:
            fails.append(("3.4", "validity check 'uncertainty': no sampling design"))
        # v0.8 (section 3.2, observer's decision): S counts only if the method that
        # attributes work to AI or to humans was published before the period measured
        method_pub = None
        if q == "S":
            method_pub = parse_date(info["attribution_method_published"])
            if not info["attribution_method_url"] or method_pub is None:
                fails.append(("3.2", "attribution method not published in advance (no method URL or date)"))
        if info["author_exposure"] == "yes":
            fails.append(("5.1.6", "author had non-public information about this series"))

        # measurements: vintage, cutoff, alignment, value and standard error
        groups = {}
        for m in by_series.get(sid, []):
            if not m["period_end"] or not m["published_date"]:
                log.append(dict(file="measurements.csv", record_id=m["record_id"],
                                decision="exclude", rule="3.4",
                                reason="validity check 'dated': period end or publication date missing"))
                continue
            # one group per period measured. Until the code audit of v0.8 (part B, defect 1)
            # S and K figures were grouped by period end only, so a figure for May-June could
            # replace the one for April-June. H is a count on a date, the period end.
            groups.setdefault((m["period_end"], "" if q == "H" else m["period_start"]), []).append(m)
        values = {}
        for ms in groups.values():
            ms = sorted(ms, key=lambda m: (m["published_date"], m["record_id"]))
            m = ms[0] if vintage == "first" else ms[-1]
            for x in ms:
                if x is not m:
                    log.append(dict(file="measurements.csv", record_id=x["record_id"],
                                    decision="exclude", rule="5.1.5",
                                    reason="not the %s-published figure" % vintage))
            rid = m["record_id"]
            end, start = parse_date(m["period_end"]), parse_date(m["period_start"])
            first_pub = parse_date(ms[0]["published_date"])
            k = next((j for j in range(1, YEARS + 1) if QUARTERS[j][1] == end), None)
            why = None
            if k is None:
                why = ("3.4", "validity check 'aligned': period does not end on the last day of a "
                              "boundary's target quarter")
            elif q in ("S", "K") and start != QUARTERS[k][0]:
                why = ("3.4", "validity check 'aligned': period is not the target calendar quarter")
            elif q in ("S", "K") and not start > lock:
                why = ("5.1.1", "measured period begins on or before L")
            elif q == "S" and method_pub is not None and not start > method_pub:
                why = ("3.2", "measured period begins on or before the attribution method was published")
            elif q == "H" and not end > lock:
                why = ("5.1.1", "measured on or before L")
            elif not first_pub > lock:
                why = ("5.1.3", "first published on or before L")
            if why is None:
                try:
                    v, se = measurement_value(m, q)
                except SchemaError as e:
                    why = ("3.4", str(e))
            if why is not None:
                log.append(dict(file="measurements.csv", record_id=rid, decision="exclude",
                                rule=why[0], reason=why[1]))
                continue
            if k in values:
                log.append(dict(file="measurements.csv", record_id=rid, decision="exclude",
                                rule="3.4", reason="second measurement for boundary %d" % k))
                continue
            values[k] = dict(value=v, se=se, first_published=first_pub, record_id=rid)

        run = best_run = 0
        for k in range(1, YEARS + 1):
            run = run + 1 if k in values else 0
            best_run = max(best_run, run)
        if best_run < CONSECUTIVE_MIN:
            fails.append(("3.4", "validity check 'consistent': fewer than %d consecutive "
                                 "yearly measurements" % CONSECUTIVE_MIN))
        if fails:
            for rule, why in fails:
                log.append(dict(file="series.csv", record_id=sid, decision="exclude",
                                rule=rule, reason=why))
            continue
        passing.setdefault((dev, q), []).append(dict(series_id=sid, tag=info["source_tag"],
                                                     values=values))

    # source hierarchy (section 5.2)
    chosen = {}
    for (dev, q), cands in passing.items():
        allowed = [c for c in cands if c["tag"] in tags_allowed]
        for c in cands:
            if c not in allowed:
                log.append(dict(file="series.csv", record_id=c["series_id"], decision="exclude",
                                rule="6.5", reason="source tag not allowed in this analysis"))
        if not allowed:
            continue

        def rank(c):
            # v0.5: highest tag, then earliest first publication (no preference for a
            # smaller reported standard error, which would reward understatement)
            first = min(v["first_published"] for v in c["values"].values())
            return (TAGS.index(c["tag"]), first, c["series_id"])
        allowed.sort(key=rank)
        chosen[(dev, q)] = allowed[0]
        log.append(dict(file="series.csv", record_id=allowed[0]["series_id"], decision="include", rule="5.2",
                        reason="passes section 3.4; used for %s of %s%s" % (
                            q, dev, ", first in the source hierarchy" if len(allowed) > 1 else "")))
        for k, v in sorted(allowed[0]["values"].items()):
            log.append(dict(file="measurements.csv", record_id=v["record_id"], decision="include", rule="5.1",
                            reason="boundary %d" % k))
        for c in allowed[1:]:
            log.append(dict(file="series.csv", record_id=c["series_id"], decision="not used",
                            rule="5.2", reason="lower in the source hierarchy than %s"
                            % allowed[0]["series_id"]))

    bnd = []
    devs = sorted({d for d, _ in chosen})
    for dev in devs:
        for k in range(1, YEARS + 1):
            row = dict(developer_id=dev, boundary=k, s="", se_s="", ln_k="", ln_h="",
                       s_series="", s_tag="", k_series="", h_series="")
            for q in QUANTITIES:
                c = chosen.get((dev, q))
                if c is None or k not in c["values"]:
                    continue
                v = c["values"][k]
                if q == "S":
                    row.update(s=v["value"], se_s=v["se"], s_series=c["series_id"], s_tag=c["tag"])
                elif q == "K":
                    row.update(ln_k=math.log(v["value"]), k_series=c["series_id"])
                else:
                    row.update(ln_h=math.log(v["value"]), h_series=c["series_id"])
            bnd.append(row)
    return bnd


def uncertainty(s, what):
    """A standard error or rounding step: finite and not negative (fourth GPT-6.2
    re-review of v0.8, finding 1: squaring used to hide a negative one, and NaN
    or infinity passed through). A value whose square cannot be represented (it
    overflows, or becomes 0) is rejected too (fifth re-review, finding 2)."""
    v = num(s, what)
    if not 0 <= v < math.inf:
        raise SchemaError("validity check 'uncertainty': %s must be finite and not negative" % what.split()[0])
    if v > 0 and not 0 < v * v < math.inf:
        raise SchemaError("validity check 'uncertainty': %s is too large or too small to compute with" % what.split()[0])
    return v


def measurement_value(m, q):
    """Value and total standard error (section 5.2: ranges and rounded values)."""
    rid = m["record_id"]
    var = 0.0
    if m["value"]:
        v = num(m["value"], "value " + rid)
    elif m["range_low"] and m["range_high"]:
        lo, hi = num(m["range_low"], "range_low " + rid), num(m["range_high"], "range_high " + rid)
        if hi < lo:
            raise SchemaError("range_high below range_low")
        v = (lo + hi) / 2
        var += (hi - lo) * (hi - lo) / 12
    else:
        raise SchemaError("validity check: no value or range")
    if m["rounding_step"]:
        var += uncertainty(m["rounding_step"], "rounding_step " + rid) ** 2 / 12
    if m["se_reported"]:
        se = uncertainty(m["se_reported"], "se_reported " + rid)
        # observer's decision, 2026-12-23 (section 3.4, check 7): for S, 0 means that
        # no uncertainty was reported, whatever a range or rounding step adds
        if q == "S" and se == 0:
            raise SchemaError("validity check 'uncertainty': a standard error of 0 counts as none reported")
        var += se ** 2
    elif q == "S":
        raise SchemaError("validity check 'uncertainty': no standard error reported")
    if q == "S" and not 0 < v < 1:
        raise SchemaError("S must be a fraction strictly between 0 and 1")
    if not math.isfinite(v):
        raise SchemaError("value must be finite")
    if q in ("K", "H") and v <= 0:
        raise SchemaError("%s must be positive" % q)
    if not math.isfinite(var):
        raise SchemaError("validity check 'uncertainty': the total standard error is not finite")
    return v, math.sqrt(var)


# ---------------------------------------------------------------- driver

def prepare(data_dir, series="primary", vintage="first", tags_allowed=tuple(TAGS), raw=None,
            include_entrants=False):
    """Build the analysis data set. Returns a dict; writes nothing."""
    raw = raw if raw is not None else load_raw(data_dir)
    lock = parse_date(raw["study"]["lock_date"])
    B = boundary_dates(lock)
    log = []
    roots = developer_roots(raw["developers"], log)
    # section 5.2: the primary population is the cohort listed at L; organisations
    # that entered the top ten after L are added only in sensitivity analysis 11
    basis = {r["developer_id"]: r["inclusion_basis"] for r in raw["developers"]}
    if not include_entrants:
        for d in sorted(roots):
            if basis.get(roots[d]) == "top10_after_L":
                log.append(dict(file="developers.csv", record_id=d, decision="exclude",
                                rule="5.2", reason="entered after L (sensitivity analysis 11 only)"))
        roots = {d: r for d, r in roots.items() if basis.get(r) != "top10_after_L"}
    cap, linking = prepare_capability(raw, lock, B, roots, series, vintage, log)
    bnd = prepare_measurements(raw, lock, B, roots, vintage, set(tags_allowed), log)
    return dict(lock_date=lock.isoformat(), boundaries_dates=[b.isoformat() for b in B],
                options=dict(series=series, vintage=vintage, tags_allowed=list(tags_allowed),
                             include_entrants=include_entrants,
                             secondary_calibrated=bool(raw["study"].get("secondary_points_per_doubling"))),
                capability=cap, boundaries=bnd, linking=linking, log=log)


def combined_versions(raw):
    """The primary versions with figures that are marked as horizons on combined suites
    (sensitivity analysis 13). Every primary version must be marked 0 or 1, and a combined
    one needs METR's words and their link (GPT-6.2 check of the fixes, D2 and S2): an
    unmarked version would silence the warning."""
    rows = [r for r in raw["suite_versions"] if r["series"] == "primary"]
    for r in rows:
        if r["combined"] not in ("0", "1"):
            raise SchemaError("suite_versions.csv: combined of %s must be 0 or 1" % r["suite_version"])
        # a full link, and a date outside it; whether the words are METR's is for the critic
        # (GPT-6.2 check of the freeze, F1: "https://" alone used to pass)
        link = "https?://[^\\s/]+[.][^\\s/]+[^\\s]*"
        days = re.findall("(?<![0-9])[0-9]{4}-[0-9]{2}-[0-9]{2}(?![0-9])", re.sub(link, " ", r["notes"]))
        if r["combined"] == "1" and not (re.search(link, r["notes"]) and days and all(map(parse_date, days))):
            raise SchemaError("suite_versions.csv: notes of the combined version %s must hold METR's words, their link and the date (YYYY-MM-DD)" % r["suite_version"])
    used = {r["suite_version"] for r in raw["capability"] if r["series"] == "primary"}
    unlisted = sorted(used - {r["suite_version"] for r in rows})
    if unlisted:
        raise SchemaError("suite_versions.csv: no row for the primary versions %s" % unlisted)
    return sorted(r["suite_version"] for r in rows if r["combined"] == "1" and r["suite_version"] in used)


def index_bend(study):
    """The bend of the index from study.json (section 4.2), checked; None if it was not
    measured (GPT-6.2 check of the fixes, D1: a slope of 0 stopped the analysis after the freeze)."""
    if "secondary_bend" not in study:
        return None
    b = study["secondary_bend"]
    fields = ("index_low", "index_high", "reference", "slope", "change_low", "change", "change_high")
    if not isinstance(b, dict) or any(isinstance(b.get(k), bool) or not isinstance(b.get(k), (int, float))
                                      or not math.isfinite(b[k]) for k in fields):
        raise SchemaError("study.json: secondary_bend needs finite numbers for %s" % ", ".join(fields))
    if not b["slope"] > 0:
        raise SchemaError("study.json: the slope of secondary_bend must be positive")
    if not (b["index_low"] < b["index_high"] and b["change_low"] <= b["change"] <= b["change_high"]):
        raise SchemaError("study.json: the ends of secondary_bend are not in order")
    return b


def without_versions(raw, versions):
    """The raw data with the primary figures on these versions left out."""
    return dict(raw, left_out_versions=tuple(versions))


def prepare_index(raw):
    """Section 4.2: the ECI for its own list of developers, every value from one
    edition. None without a list or without copies of the index. Reported only;
    nothing here enters H1 or Q1 on the primary series.

    The rules on designation, dates and exclusion are those of prepare() on the
    secondary series; only the values are replaced. The edition is the newest one
    up to L + 66 months that has at least 80% of the frontier models which it or an
    earlier copy has. ln_c is the index times ln 2, so that a slope over ln 2 is in
    index points a year (Q1 does not depend on the unit)."""
    if not raw.get("index_developers") or not raw.get("index_editions"):
        return None
    own = dict(raw, developers=raw["index_developers"], series=[], measurements=[],
               study=dict(raw["study"], secondary_points_per_doubling=1))
    lock = parse_date(raw["study"]["lock_date"])
    start, end = add_months(lock, INDEX_FIRST_MONTH), add_months(lock, INDEX_LAST_MONTH)
    first = prepare(None, series="secondary", raw=own)
    roots = developer_roots(own["developers"], [])
    complete, published, earliest, values = set(), {}, {}, {}
    for r in raw["capability"]:
        if r["series"] == "secondary" and r["developer_id"] in roots:
            key = (roots[r["developer_id"]], r["model_id"])
            d = parse_date(r["published_date"])
            if d is not None:
                published[key] = min(d, published.get(key, d))
                if r["index_value"] and r["release_date"]:
                    complete.add(key)
                if r["index_value"]:
                    values.setdefault(key, []).append((d, num(r["index_value"], "index_value " + r["record_id"])))
                if r["index_value"]:                    # the model's very first value, whatever later methods gave
                    earliest[key] = min((r["published_date"], r["record_id"], r["suite_version"], capability_ln(r, "secondary", own["study"])),
                                        earliest.get(key, ("9999-12-31", "", "", 0.0)))
    editions, no_record = {}, set()
    for r in raw["index_editions"]:
        d, v = parse_date(r["edition_date"]), num(r["index_value"], "index_editions.csv index_value")
        if d is None or not math.isfinite(v):
            raise SchemaError("index_editions.csv: a date and a finite value are required (%s)" % r["model_id"])
        if r["developer_id"] not in roots:
            continue
        key = (roots[r["developer_id"]], r["model_id"])
        if key not in complete and lock < d <= end:     # it could not be counted for the 80%
            no_record.add(key)
        if key in published and d < published[key]:
            raise SchemaError("index_editions.csv: %s is in the copy of %s, before its first figure in capability.csv" % (r["model_id"], d))
        if key in complete and lock < d <= end:
            # the model's newest record by that day must hold the same value: a changed value is a
            # new record (SCHEMA.md 2.3; GPT-6.2 check of the freeze, F2)
            newest = max((p for p, _ in values[key] if p <= d), default=None)
            if v not in [x for p, x in values[key] if p == newest]:
                raise SchemaError("index_editions.csv: %s has %r in the copy of %s, but its newest record in capability.csv by then (%s) does not have this value"
                                  % (r["model_id"], v, d, newest or "none"))
        if key in editions.setdefault(d, {}):
            raise SchemaError("index_editions.csv: %s occurs twice in the copy of %s" % (r["model_id"], d))
        editions[d][key] = v
    if no_record:
        raise SchemaError("index_editions.csv: no complete record in capability.csv (release date, publication date, value) for %s"
                          % ", ".join("%s %s" % k for k in sorted(no_record)))
    frontier = {(o["developer_id"], o["model_id"]) for o in first["capability"] if o["frontier"] and o["eligible"]}
    usable = sorted(d for d in editions if lock < d <= end)
    chosen, passed_over = None, []
    for i in range(len(usable) - 1, -1, -1):
        known = frontier & set().union(*(editions[d] for d in usable[:i + 1]))
        if known and len(frontier & set(editions[usable[i]])) >= INDEX_MIN_SHARE * len(known):
            chosen = usable[i]
            break
        passed_over.append(usable[i])
    names = lambda keys: ["%s %s" % k for k in sorted(keys)]  # noqa: E731
    every = frontier & set().union(*(editions[d] for d in usable)) if usable else set()
    methods = sorted({r["suite_version"] for r in raw["capability"] if r["series"] == "secondary" and r["developer_id"] in roots})
    out = dict(methods=methods, covered=len(frontier & set(editions[chosen])) if chosen else 0,
               known_then=len(known) if chosen else 0, known_at_freeze=len(every), edition=chosen.isoformat() if chosen else None, passed_over=[d.isoformat() for d in passed_over],
               copies=len(usable), developers=len(set(roots.values())),
               left_out=[], capability=[], reason="",
               first_published=[dict(o, suite_version=e[2], chain=e[2], ln_c=e[3], ln_c_chain=e[3], unit_id=o["developer_id"] + "|" + e[2])
                                for o in first["capability"] for e in [earliest[o["developer_id"], o["model_id"]]]])
    if chosen is None:
        out["reason"] = "no usable edition"
        return out
    out["left_out"] = names(frontier - set(editions[chosen]))
    if chosen < start:
        out["reason"] = "the last usable edition is from before L + %d months" % INDEX_FIRST_MONTH
        return out
    for o in first["capability"]:
        key = (o["developer_id"], o["model_id"])
        if key in editions[chosen]:
            v = editions[chosen][key] * math.log(2)
            out["capability"].append(dict(o, suite_version="one edition", chain="one edition", ln_c=v, ln_c_chain=v,
                                          unit_id=o["developer_id"] + "|one edition"))
    return out


CAP_COLS = ["series", "developer_id", "suite_version", "chain", "unit_id", "model_id", "release_date",
            "t", "ln_c", "ln_c_chain", "frontier", "eligible", "record_id"]
BND_COLS = ["developer_id", "boundary", "s", "se_s", "ln_k", "ln_h", "s_series", "s_tag",
            "k_series", "h_series"]
LINK_COLS = ["series", "old", "new", "n_overlap", "span_doublings", "a", "b", "b_lo", "b_hi",
             "decision", "reason"]
LOG_COLS = ["file", "record_id", "decision", "rule", "reason"]


def fmt(v):
    return repr(v) if isinstance(v, float) else ("" if v is None else str(v))


def write_csv(path, cols, rows):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(cols)
        for r in rows:
            w.writerow([fmt(r.get(c)) for c in cols])


def write_processed(data_dir, result):
    out = Path(data_dir) / "processed"
    out.mkdir(parents=True, exist_ok=True)
    write_csv(out / "capability.csv", CAP_COLS, result["capability"])
    write_csv(out / "boundaries.csv", BND_COLS, result["boundaries"])
    write_csv(out / "linking.csv", LINK_COLS, result["linking"])
    write_csv(out / "inclusion_log.csv", LOG_COLS, result["log"])
    write_text(out / "study.json", json.dumps(
        dict(lock_date=result["lock_date"], boundaries=result["boundaries_dates"]), indent=2) + "\n")


def write_text(path, text):
    """Write with LF line endings on every platform, so the manifest hashes agree."""
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def manifest_files(data_dir):
    d = Path(data_dir)
    files = sorted(p for p in (d / "raw").rglob("*") if p.is_file())
    files += sorted(p for p in (d / "processed").rglob("*") if p.is_file() and p != d / "processed" / "MANIFEST.json")
    return files


def hash_text_lf(path):
    """SHA-256 of a text file with line endings normalised to LF, so that a
    Windows checkout (CRLF) and a Unix checkout give the same hash."""
    return hashlib.sha256(Path(path).read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def current_hashes(data_dir):
    d = Path(data_dir)
    files = {str(p.relative_to(d)).replace("\\", "/"): sha256(p) for p in manifest_files(d)}
    files.update({"code/" + c: hash_text_lf(ROOT / c) for c in CODE_FILES})
    return files


def write_manifest(data_dir):
    """Section 5.3: hashes of the raw and processed data AND of the pre-registration,
    preparation and analysis code and the dependency list, so that a change to
    any of them after the freeze is detected. The git commit and the software
    versions are recorded for information."""
    d = Path(data_dir)
    try:
        commit = subprocess.run(["git", "-C", str(ROOT), "rev-parse", "HEAD"], capture_output=True,
                                text=True, check=True).stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        commit = "unknown"
    info = dict(git_commit=commit, **environment())
    man = dict(files=current_hashes(d), info=info)
    write_text(d / "processed" / "MANIFEST.json", json.dumps(man, indent=2) + "\n")
    return man["files"]


def check_manifest(data_dir):
    """Raise if any data, code or design file differs from the frozen manifest."""
    d = Path(data_dir)
    path = d / "processed" / "MANIFEST.json"
    if not path.exists():
        raise SystemExit("No MANIFEST.json: the data has not been frozen (section 5.3).")
    man = json.loads(path.read_text(encoding="utf-8"))["files"]
    now = current_hashes(d)
    if now != man:
        changed = sorted({c[0] for c in set(now.items()) ^ set(man.items())})
        raise SystemExit("Data or code differs from the frozen manifest: %s" % changed)
    return man


def environment():
    """The versions recorded in the manifest at the freeze."""
    import scipy
    return dict(python=platform.python_version(), numpy=np.__version__, scipy=scipy.__version__)


def environment_changes(data_dir):
    """{name: (at the freeze, now)} for every recorded version that differs from the
    running one (fifth GPT-6.2 re-review of v0.8, finding 6). Reported, not an error."""
    info = json.loads((Path(data_dir) / "processed" / "MANIFEST.json").read_text(encoding="utf-8"))["info"]
    return {k: (info.get(k, "not recorded"), v) for k, v in environment().items() if info.get(k) != v}


def manifest_digest(data_dir):
    """SHA-256 of MANIFEST.json itself: with the git commit, it identifies the
    approved freeze (section 5.3)."""
    return hash_text_lf(Path(data_dir) / "processed" / "MANIFEST.json")


def trial_run(data_dir):
    """Section 5.3: the complete analysis and its report, run once on the data about to be
    frozen, so that an error shows while a record can still be corrected. The results are
    neither shown nor kept; of an error only its type and place are shown, because its
    message could hold a result. Returns "" if the run finished."""
    import contextlib
    import io
    import sys
    import traceback
    import warnings
    sys.path.insert(0, str(ROOT / "04-analysis"))
    import confirmatory
    try:
        with contextlib.redirect_stdout(io.StringIO()), warnings.catch_warnings():
            warnings.simplefilter("ignore")
            confirmatory.outputs(data_dir, "trial run before the freeze", 0, {"python": ("trial", "trial")})
    except Exception as e:
        at = traceback.extract_tb(e.__traceback__)[-1]
        return "%s in %s, line %d (%s)" % (type(e).__name__, Path(at.filename).name, at.lineno, at.name)
    return ""


def one_figure(raw):
    """Section 3.1: a publication gives one figure per model and version. Two records with the same
    date used to be ordered by record_id, so their names decided which was the first published.
    Each list of developers is checked with its own parents (GPT-6.2 review of the final version,
    B4: developers only on the index's list were skipped)."""
    for developers, series in ((raw["developers"], ("primary", "secondary")), (raw.get("index_developers") or [], ("secondary",))):
        seen, roots = {}, developer_roots(developers, [])
        for r in raw["capability"]:
            if r["developer_id"] not in roots or not r["published_date"] or r["series"] not in series:
                continue                              # left out and logged by prepare()
            key = (roots[r["developer_id"]],) + tuple(r[k] for k in ("series", "model_id", "suite_version", "published_date"))
            if seen.setdefault(key, r["record_id"]) != r["record_id"]:
                raise SchemaError("capability.csv: %s and %s are two figures for the same model, version and publication date; only the publisher's main result is entered"
                                  % (seen[key], r["record_id"]))


def one_measurement(raw):
    """Section 5.1: a series gives one S, K or H figure per period and publication date. Of two, the
    record's name used to decide which was the first published (observer, "Approve all eight", 2026-12-31)."""
    quantity, seen = {r["series_id"]: r["quantity"] for r in raw["series"]}, {}
    for m in raw["measurements"]:
        if not m["period_end"] or not m["published_date"]:
            continue                              # left out and logged by prepare()
        start = "" if quantity[m["series_id"]] == "H" else m["period_start"]      # H is a count on a date
        key = m["series_id"], start, m["period_end"], m["published_date"]
        if seen.setdefault(key, m["record_id"]) != m["record_id"]:
            raise SchemaError("measurements.csv: %s and %s are two figures for the same series, period and publication date"
                              % (seen[key], m["record_id"]))


def before_lock(raw):
    """Section 4: METR's figures from before L, saved at L as starting points of the generations.
    They enter neither H1 nor Q1. Returns (developer, model, suite version, ln C) for each."""
    rows = raw.get("before_lock") or []
    roots, lock, out = developer_roots(raw["developers"], []), parse_date(raw["study"]["lock_date"]), []
    known = {r["suite_version"] for r in raw["suite_versions"] if r["series"] == "primary"}
    for r in rows:
        name = "capability_before_L.csv: %s on %s" % (r["model_id"], r["suite_version"])
        released, minutes = parse_date(r["release_date"]), num(r["horizon_minutes"], name)
        if r["developer_id"] not in roots or not r["model_id"] or not r["suite_version"]:
            raise SchemaError(name + ": developer not listed, or model or version missing")
        if released is None or not released < lock:
            raise SchemaError(name + ": the release date must be before L")
        if not (math.isfinite(minutes) and minutes > 0):
            raise SchemaError(name + ": horizon_minutes must be a positive number")
        if known and r["suite_version"] not in known:       # else a misspelt name would silently give no starting point
            raise SchemaError(name + ": no row for this version in suite_versions.csv")
        out.append((roots[r["developer_id"]], r["model_id"], r["suite_version"], math.log(minutes)))
    if len({o[:3] for o in out}) < len(out):
        raise SchemaError("capability_before_L.csv: two figures for one model on one version")
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--data", default=str(Path(__file__).resolve().parents[1]))
    ap.add_argument("--freeze", action="store_true", help="write processed/MANIFEST.json")
    a = ap.parse_args()
    res = prepare(a.data)
    # malformed records stop here, before the freeze, not in the analysis after it
    # (GPT-6.2 review of 2026-12-29): also those that only other analyses use
    raw = load_raw(a.data)
    prepare(a.data, raw=raw, series="secondary")
    combined_versions(raw)
    one_figure(raw)
    one_measurement(raw)
    before_lock(raw)
    index_bend(raw["study"])
    prepare_index(raw)
    write_processed(a.data, res)
    n_obs = sum(o["eligible"] for o in res["capability"])
    print("capability records: %d (%d observations); boundaries rows: %d; log entries: %d"
          % (len(res["capability"]), n_obs, len(res["boundaries"]), len(res["log"])))
    if a.freeze:
        failed = trial_run(a.data)
        if failed:
            raise SystemExit("NOT FROZEN. The trial run of the analysis stopped (section 5.3): " + failed)
        print("trial run of the complete analysis finished; its results were not shown or kept")
        man = write_manifest(a.data)
        print("frozen: %d files hashed in processed/MANIFEST.json" % len(man))
        print("SHA-256 of the manifest (section 5.3; for the critic review and the tag data-freeze-v1):",
              manifest_digest(a.data))


if __name__ == "__main__":
    main()
