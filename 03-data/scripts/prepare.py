"""Prepare the confirmatory data set from the raw files.

Implements sections 3.1-3.4, 4 (study time), 5.1 and 5.2 of the
pre-registration (00-preregistration/hypothesis.md). The file formats are
described in 03-data/SCHEMA.md. Any difference between this script and those
sections is an error in one of them.

    python 03-data/scripts/prepare.py --data 03-data            # writes processed/
    python 03-data/scripts/prepare.py --data 03-data --freeze   # also writes the manifest

Options for sensitivity analyses (used by 04-analysis/confirmatory.py, which
calls prepare() directly): capability series (primary / secondary), vintage
(first / latest published figure) and the source tags allowed for S, K and H.

Requires Python 3.10+, numpy and scipy.
"""

import argparse
import csv
import hashlib
import json
import math
from datetime import date, timedelta
from pathlib import Path

import numpy as np
from scipy import stats

YEARS = 5                      # boundaries at L + 12, 24, 36, 48, 60 months
TAGS = ["I", "D-A", "D-B", "D"]  # highest independence first (section 5.2)
QUANTITIES = ("S", "K", "H")
LINK_MIN_MODELS = 5            # section 3.1
LINK_MIN_SPAN = math.log(2)    # at least one doubling of C
LINK_MAX_DEV = 0.15
LEVEL = 0.95
ALIGN_DAYS = 31                # "within one month of a yearly boundary"
QUARTER_DAYS = (80, 100)       # a calendar quarter is 90-92 days
CONSECUTIVE_MIN = 4            # validity check 5

RAW_FILES = {
    "study": "study.json",
    "developers": "developers.csv",
    "capability": "capability.csv",
    "suite_versions": "suite_versions.csv",
    "series": "series.csv",
    "measurements": "measurements.csv",
}

COLUMNS = {
    "developers": ["developer_id", "name", "parent_id", "inclusion_basis", "basis_date",
                   "basis_source_url", "notes"],
    "capability": ["record_id", "series", "developer_id", "model_id", "model_name",
                   "release_date", "announced_date", "first_evaluated_date", "suite_version",
                   "horizon_minutes", "index_value", "ci_low_minutes", "ci_high_minutes", "published_date",
                   "source_url", "notes"],
    "suite_versions": ["series", "suite_version", "order", "notes"],
    "series": ["series_id", "quantity", "developer_id", "publisher", "source_tag",
               "definition_url", "sampling_design", "check_public", "check_defined",
               "check_scope", "deviations", "ai_systems", "author_exposure", "notes"],
    "measurements": ["record_id", "series_id", "period_start", "period_end", "value",
                     "range_low", "range_high", "rounding_step", "se_reported", "unit",
                     "published_date", "source_url", "notes"],
}


class SchemaError(ValueError):
    pass


# ---------------------------------------------------------------- dates

def parse_date(s):
    return date.fromisoformat(s) if s else None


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


# ---------------------------------------------------------------- reading

def read_csv(path, kind):
    if not path.exists():
        return []
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        missing = [c for c in COLUMNS[kind] if c not in (reader.fieldnames or [])]
        if missing:
            raise SchemaError("%s: missing columns %s" % (path.name, missing))
        return [{k: (v or "").strip() for k, v in row.items()} for row in reader]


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
    for r in rows:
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
    """Section 3.1 linking test: fit ln C_new = a + b ln C_old."""
    x, y = np.asarray(x_old, float), np.asarray(y_new, float)
    n = len(x)
    res = dict(n_overlap=n, span_doublings=(x.max() - x.min()) / math.log(2) if n else 0.0,
               a=None, b=None, b_lo=None, b_hi=None)
    if n < LINK_MIN_MODELS:
        return res, False, "fewer than %d overlap models" % LINK_MIN_MODELS
    if x.max() - x.min() < LINK_MIN_SPAN:
        return res, False, "overlap spans less than one doubling"
    X = np.column_stack([np.ones(n), x])
    coef, *_ = np.linalg.lstsq(X, y, rcond=None)
    resid = y - X @ coef
    s2 = resid @ resid / (n - 2)
    se_b = math.sqrt(s2 * np.linalg.inv(X.T @ X)[1, 1])
    tq = stats.t.ppf(0.5 + LEVEL / 2, n - 2)
    a, b = float(coef[0]), float(coef[1])
    res.update(a=a, b=b, b_lo=b - tq * se_b, b_hi=b + tq * se_b)
    if not (res["b_lo"] <= 1 <= res["b_hi"]):
        return res, False, "95% interval for b excludes 1"
    if abs(b - 1) > LINK_MAX_DEV:
        return res, False, "|b - 1| > %.2f" % LINK_MAX_DEV
    return res, True, "linked"


# ---------------------------------------------------------------- capability

def check_unique(rows, col, fname):
    seen = set()
    for r in rows:
        if r[col] in seen or not r[col]:
            raise SchemaError("%s: missing or duplicate %s %r" % (fname, col, r[col]))
        seen.add(r[col])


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
    return v * math.log(2) / float(k) if k else v


def prepare_capability(raw, lock, B, roots, series, vintage, log):
    check_unique(raw["capability"], "record_id", "capability.csv")
    for r in raw["capability"]:
        if r["series"] not in ("primary", "secondary"):
            raise SchemaError("capability.csv %s: series must be primary or secondary" % r["record_id"])
    rows = [r for r in raw["capability"] if r["series"] == series]
    # one figure per (developer, model, suite version): first or latest published
    groups = {}
    for r in rows:
        rid = r["record_id"]
        if r["developer_id"] not in roots:
            log.append(dict(file="capability.csv", record_id=rid, decision="exclude",
                            rule="5.2", reason="developer not in developer list"))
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
                            announced=parse_date(chosen["announced_date"]),
                            evaluated=parse_date(chosen["first_evaluated_date"]),
                            first_published=parse_date(rs[0]["published_date"]),
                            record_id=chosen["record_id"])

    # suite versions, ordered; consecutive versions linked or split (section 3.1)
    versions = sorted({k[2] for k in figures})
    order = {r["suite_version"]: int(r["order"]) for r in raw["suite_versions"]
             if r["series"] == series}
    if len(versions) > 1:
        unknown = [v for v in versions if v not in order]
        if unknown:
            raise SchemaError("suite_versions.csv: no order for %s %s" % (series, unknown))
        versions.sort(key=lambda v: order[v])
    linking, maps, seg_of = [], {}, {}
    seg = versions[0] if versions else None
    for i, v in enumerate(versions):
        if i == 0:
            seg_of[v] = seg
            continue
        old = versions[i - 1]
        if series == "secondary" and not raw["study"].get("secondary_points_per_doubling"):
            linking.append(dict(series=series, old=old, new=v, decision="segment",
                                reason="ECI conversion not calibrated: versions not linked"))
            seg = v
            seg_of[v] = seg
            continue
        by_model_old = {(k[0], k[1]): f["ln_c"] for k, f in figures.items() if k[2] == old}
        pairs = [(by_model_old[(k[0], k[1])], f["ln_c"]) for k, f in figures.items()
                 if k[2] == v and (k[0], k[1]) in by_model_old]
        res, ok, why = link_fit([p[0] for p in pairs], [p[1] for p in pairs])
        linking.append(dict(series=series, old=old, new=v, decision="link" if ok else "segment",
                            reason=why, **res))
        if ok:
            maps[old] = (res["a"], res["b"])
        else:
            seg = v
        seg_of[v] = seg

    def to_segment_scale(ln_c, v):
        """Convert a value on version v to the newest version of v's segment."""
        i = versions.index(v)
        while i + 1 < len(versions) and seg_of[versions[i + 1]] == seg_of[v]:
            a, b = maps[versions[i]]
            ln_c = a + b * ln_c
            i += 1
        return ln_c

    # one value per (developer, model, segment): the newest version's figure
    per_model = {}
    for (dev, model, v), f in figures.items():
        key = (dev, model, seg_of[v])
        rank = versions.index(v)
        if key not in per_model or rank > per_model[key][0]:
            per_model[key] = (rank, v, f)
    obs = []
    for (dev, model, sg), (rank, v, f) in per_model.items():
        reasons = []
        if not f["release"] > lock:
            reasons.append(("5.1.1", "released on or before L"))
        for d, what in ((f["announced"], "announced"), (f["evaluated"], "evaluated")):
            if d is not None and not d > lock:
                reasons.append(("5.1.2", "%s on or before L" % what))
        if not f["first_published"] > lock:
            reasons.append(("5.1.3", "figure first published on or before L"))
        for rule, why in reasons:
            log.append(dict(file="capability.csv", record_id=f["record_id"],
                            decision="not an observation", rule=rule,
                            reason=why + " (still counts for the frontier rule)"))
        obs.append(dict(series=series, developer_id=dev, segment=sg, unit_id="%s|%s" % (dev, sg),
                        model_id=model, release_date=f["release"].isoformat(),
                        t=study_time(f["release"], B), ln_c=to_segment_scale(f["ln_c"], v),
                        suite_version=v, eligible=int(not reasons), record_id=f["record_id"]))

    # frontier rule: highest measured C of the developer so far, within the segment
    obs.sort(key=lambda o: (o["unit_id"], o["release_date"], o["model_id"]))
    best = {}
    for o in obs:
        prev = best.get(o["unit_id"], -math.inf)
        o["frontier"] = int(o["ln_c"] >= prev)
        best[o["unit_id"]] = max(prev, o["ln_c"])
    return obs, linking


# ---------------------------------------------------------------- S, K, H

def prepare_measurements(raw, lock, B, roots, vintage, tags_allowed, log):
    check_unique(raw["series"], "series_id", "series.csv")
    check_unique(raw["measurements"], "record_id", "measurements.csv")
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
            groups.setdefault(m["period_end"], []).append(m)
        values = {}
        for pend, ms in groups.items():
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
            k = min(range(1, YEARS + 1), key=lambda j: abs((end - B[j]).days))
            why = None
            if abs((end - B[k]).days) > ALIGN_DAYS:
                why = ("3.4", "validity check 'aligned': period does not end within a month of a boundary")
            elif q in ("S", "K") and (start is None or not
                                      QUARTER_DAYS[0] <= (end - start).days <= QUARTER_DAYS[1]):
                why = ("3.4", "validity check 'aligned': period is not a calendar quarter")
            elif q in ("S", "K") and not start > lock:
                why = ("5.1.1", "measured period begins on or before L")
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
            ses = [v["se"] for v in c["values"].values()]
            first = min(v["first_published"] for v in c["values"].values())
            return (TAGS.index(c["tag"]), float(np.mean(ses)) if q == "S" else 0.0,
                    first, c["series_id"])
        allowed.sort(key=rank)
        chosen[(dev, q)] = allowed[0]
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
        var += (hi - lo) ** 2 / 12
    else:
        raise SchemaError("validity check: no value or range")
    if m["rounding_step"]:
        var += num(m["rounding_step"], "rounding_step " + rid) ** 2 / 12
    if m["se_reported"]:
        var += num(m["se_reported"], "se_reported " + rid) ** 2
    elif q == "S":
        raise SchemaError("validity check 'uncertainty': no standard error reported")
    if q == "S" and not 0 < v < 1:
        raise SchemaError("S must be a fraction strictly between 0 and 1")
    if not math.isfinite(v):
        raise SchemaError("value must be finite")
    if q in ("K", "H") and v <= 0:
        raise SchemaError("%s must be positive" % q)
    return v, math.sqrt(var)


# ---------------------------------------------------------------- driver

def prepare(data_dir, series="primary", vintage="first", tags_allowed=tuple(TAGS), raw=None):
    """Build the analysis data set. Returns a dict; writes nothing."""
    raw = raw if raw is not None else load_raw(data_dir)
    lock = parse_date(raw["study"]["lock_date"])
    B = boundary_dates(lock)
    log = []
    roots = developer_roots(raw["developers"], log)
    cap, linking = prepare_capability(raw, lock, B, roots, series, vintage, log)
    bnd = prepare_measurements(raw, lock, B, roots, vintage, set(tags_allowed), log)
    return dict(lock_date=lock.isoformat(), boundaries_dates=[b.isoformat() for b in B],
                options=dict(series=series, vintage=vintage, tags_allowed=list(tags_allowed),
                             secondary_calibrated=bool(raw["study"].get("secondary_points_per_doubling"))),
                capability=cap, boundaries=bnd, linking=linking, log=log)


CAP_COLS = ["series", "unit_id", "developer_id", "segment", "model_id", "release_date", "t",
            "ln_c", "suite_version", "frontier", "eligible", "record_id"]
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
    files += sorted(p for p in (d / "processed").glob("*") if p.is_file() and p.name != "MANIFEST.json")
    return files


def write_manifest(data_dir):
    d = Path(data_dir)
    man = {str(p.relative_to(d)).replace("\\", "/"): sha256(p) for p in manifest_files(d)}
    write_text(d / "processed" / "MANIFEST.json", json.dumps(man, indent=2) + "\n")
    return man


def check_manifest(data_dir):
    """Raise if any raw or processed file differs from the frozen manifest."""
    d = Path(data_dir)
    path = d / "processed" / "MANIFEST.json"
    if not path.exists():
        raise SystemExit("No MANIFEST.json: the data has not been frozen (section 5.3).")
    man = json.loads(path.read_text(encoding="utf-8"))
    now = {str(p.relative_to(d)).replace("\\", "/"): sha256(p) for p in manifest_files(d)}
    if now != man:
        changed = sorted(set(now.items()) ^ set(man.items()))
        raise SystemExit("Data differs from the frozen manifest: %s" % [c[0] for c in changed])
    return man


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--data", default=str(Path(__file__).resolve().parents[1]))
    ap.add_argument("--freeze", action="store_true", help="write processed/MANIFEST.json")
    a = ap.parse_args()
    res = prepare(a.data)
    write_processed(a.data, res)
    n_obs = sum(o["eligible"] for o in res["capability"])
    print("capability records: %d (%d observations); boundaries rows: %d; log entries: %d"
          % (len(res["capability"]), n_obs, len(res["boundaries"]), len(res["log"])))
    if a.freeze:
        man = write_manifest(a.data)
        print("frozen: %d files hashed in processed/MANIFEST.json" % len(man))


if __name__ == "__main__":
    main()
