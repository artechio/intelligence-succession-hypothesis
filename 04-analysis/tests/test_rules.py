"""Unit tests for the data rules (pre-registration v0.8 sections 3.1, 3.4, 4,
5.1, 5.2) and for parts of the analysis the simulation does not exercise
(same-day releases, exact boundary dates, rank deficiency, the Q1 gate,
entrants, sensitivity analyses, generations), several with hand-computed values.

    python 04-analysis/tests/test_rules.py          # all
    python 04-analysis/tests/test_rules.py 1/3      # the first of three parts, which can run side by side
"""

import json
import math
import subprocess
import sys
import tempfile
from datetime import date, timedelta
from pathlib import Path

import numpy as np
from scipy import stats

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "03-data" / "scripts"))
sys.path.insert(0, str(ROOT / "04-analysis"))
sys.dont_write_bytecode = True

import prepare as prep  # noqa: E402
import confirmatory as conf  # noqa: E402

LOCK = date(2028, 2, 29)         # a leap day, to exercise the calendar arithmetic
B = prep.boundary_dates(LOCK)


def row(kind, **kw):
    r = {c: "" for c in prep.COLUMNS[kind]}
    r.update({k: str(v) for k, v in kw.items()})
    return r


def base_raw(devs=("A", "B")):
    raw = dict(study=dict(lock_date=LOCK.isoformat()), developers=[], capability=[],
               suite_versions=[], series=[], measurements=[], before_lock=[])
    for d in devs:
        raw["developers"].append(row("developers", developer_id=d, name=d))
    return raw


def add_series(raw, sid, q, dev, tag="D", values=None, se=0.01, boundaries=range(1, 6), pub_days=20, **kw):
    info = dict(series_id=sid, quantity=q, developer_id=dev, source_tag=tag,
                sampling_design="design" if q == "S" else "", check_public="pass",
                check_defined="pass", check_scope="pass", author_exposure="no")
    if q == "S":                                   # v0.8: attribution method published before L
        info.update(attribution_method_url="https://example.org/method",
                    attribution_method_published=(LOCK - timedelta(days=30)).isoformat())
    info.update(kw)
    raw["series"].append(row("series", **info))
    for b in boundaries:
        v = values[b] if values else (0.2 + 0.1 * b if q == "S" else 10.0 ** b)
        start, end = prep.target_quarter(B[b])
        raw["measurements"].append(row(
            "measurements", record_id="%s_%d" % (sid, b), series_id=sid,
            period_start=start.isoformat(), period_end=end.isoformat(),
            value=v, se_reported=se if q == "S" else "",
            published_date=(end + timedelta(days=pub_days)).isoformat()))


def add_model(raw, dev, mid, day, minutes, version="1", series="primary", published=None, **kw):
    kw.setdefault("designated_frontier", 1)
    kw.setdefault("designation_source_url", "https://example.org/release")
    kw.setdefault("designation_date", day.isoformat())
    raw["capability"].append(row(
        "capability", record_id="%s_%s_%s_%s%s" % (dev, mid, version, published or "",
                                                  "" if series == "primary" else "_" + series), series=series,
        developer_id=dev, model_id=mid, release_date=day.isoformat(), suite_version=version,
        horizon_minutes=minutes, published_date=(published or day + timedelta(days=2)).isoformat(), **kw))


def by_id(prepared, rid):
    return [o for o in prepared["capability"] if o["record_id"] == rid]


def logged(prepared, rid, rule):
    return any(e["record_id"] == rid and e["rule"] == rule for e in prepared["log"])


def test_calendar():
    assert B[1] == date(2029, 2, 28) and B[4] == date(2032, 2, 29)
    # target quarter: the calendar quarter whose last day is nearest the boundary;
    # 15 August is 46 days after 30 June and 46 before 30 September: the earlier wins
    assert prep.target_quarter(date(2029, 2, 28)) == (date(2029, 1, 1), date(2029, 3, 31))
    assert prep.target_quarter(date(2029, 8, 15)) == (date(2029, 4, 1), date(2029, 6, 30))
    assert prep.target_quarter(date(2029, 8, 16)) == (date(2029, 7, 1), date(2029, 9, 30))
    assert prep.target_quarter(date(2029, 12, 31)) == (date(2029, 10, 1), date(2029, 12, 31))
    assert prep.study_time(B[3], B) == 3.0
    assert 2 < prep.study_time(B[2] + timedelta(days=100), B) < 3
    assert prep.study_time(LOCK - timedelta(days=365), B) < 0


def test_measurement_values():
    v, se = prep.measurement_value(row("measurements", range_low="0.4", range_high="0.5",
                                       se_reported="0.02"), "S")
    assert abs(v - 0.45) < 1e-12 and abs(se - math.sqrt(0.02 ** 2 + 0.1 ** 2 / 12)) < 1e-12
    v, se = prep.measurement_value(row("measurements", value="0.5", rounding_step="0.1",
                                       se_reported="0.01"), "S")
    assert abs(se - math.sqrt(0.01 ** 2 + 0.01 / 12)) < 1e-12
    for bad in (row("measurements", value="0.5"), row("measurements", value="1.2", se_reported="0.01")):
        try:
            prep.measurement_value(bad, "S")
            raise AssertionError("accepted %r" % bad)
        except prep.SchemaError:
            pass


def test_series_rules():
    raw = base_raw(("A", "B", "Bsub"))
    raw["developers"][2]["parent_id"] = "B"
    add_series(raw, "S_A_dev", "S", "A", tag="D", se=0.005)
    add_series(raw, "S_A_ind", "S", "A", tag="I", se=0.02)           # higher tag wins over smaller SE
    add_series(raw, "S_B_1", "S", "Bsub", tag="D", se=0.005, pub_days=40)   # subsidiary counted with B
    add_series(raw, "S_B_2", "S", "B", tag="D", se=0.02, pub_days=20)  # same tag: earlier publication
                                                                      # wins, not the smaller SE (v0.5)
    add_series(raw, "K_A_short", "K", "A", tag="I", boundaries=(1, 2, 4, 5))   # not consistent
    add_series(raw, "K_A_exposed", "K", "A", tag="I", author_exposure="yes")
    add_series(raw, "K_B", "K", "B", tag="I")
    add_series(raw, "S_C", "S", "C")                                 # developer not listed
    p = prep.prepare(None, raw=raw)
    chosen = {(r["developer_id"], r["boundary"]): r for r in p["boundaries"]}
    assert chosen[("A", 1)]["s_series"] == "S_A_ind"
    assert chosen[("B", 3)]["s_series"] == "S_B_2"
    assert chosen[("A", 1)]["ln_k"] == "" and chosen[("B", 1)]["ln_k"] != ""
    assert logged(p, "K_A_short", "3.4") and logged(p, "K_A_exposed", "5.1.6") and logged(p, "S_C", "5.2")
    # independent-only analysis drops developer-reported S for B
    p2 = prep.prepare(None, raw=raw, tags_allowed=("I",))
    assert {r["s_series"] for r in p2["boundaries"] if r["developer_id"] == "B"} == {""}


def test_attribution_method_in_advance():
    """v0.8, section 3.2: an S series counts only if its attribution method was
    published (URL and date) before the period measured."""
    raw = base_raw()
    add_series(raw, "S_A_none", "S", "A", attribution_method_url="", attribution_method_published="")
    add_series(raw, "S_B_late", "S", "B",
               attribution_method_published=(B[1] + timedelta(days=10)).isoformat())
    add_series(raw, "K_A", "K", "A", tag="I")            # K needs no attribution method
    p = prep.prepare(None, raw=raw)
    assert logged(p, "S_A_none", "3.2")
    chosen = {(r["developer_id"], r["boundary"]): r for r in p["boundaries"]}
    assert chosen[("A", 1)]["s_series"] == "" and chosen[("A", 1)]["ln_k"] != ""
    # the period for boundary 1 begins before the method's date and is dropped;
    # boundaries 2-5 remain (four consecutive: the series still qualifies)
    assert logged(p, "S_B_late_1", "3.2") and not logged(p, "S_B_late_2", "3.2")
    assert [chosen[("B", b)]["s_series"] for b in range(1, 6)] == ["", "S_B_late", "S_B_late", "S_B_late", "S_B_late"]


def test_designation_source_dated_before_first_figure():
    """v0.8, section 3.1 (GPT-6.2 re-review of v0.7, finding 13): the designation
    needs a source URL and date; a model whose designation source is dated after
    its first published figure, on either series, is excluded and logged."""
    raw = base_raw()
    day = LOCK + timedelta(days=30)
    add_model(raw, "A", "ok", day, 100)
    add_model(raw, "A", "late", day, 100, designation_date=(day + timedelta(days=10)).isoformat())
    add_model(raw, "B", "late2", day, 100)
    add_model(raw, "B", "late2", day, 5.0, series="secondary", published=day - timedelta(days=1))
    p = prep.prepare(None, raw=raw)
    models = {o["model_id"] for o in p["capability"]}
    assert "ok" in models and "late" not in models and "late2" not in models
    assert logged(p, "A_late_1_", "3.1") and logged(p, "B_late2_1_", "3.1")
    for bad in (dict(designation_source_url=""), dict(designation_date="")):
        raw = base_raw()
        add_model(raw, "A", "m", day, 100, **bad)
        try:
            prep.prepare(None, raw=raw)
            raise AssertionError("missing designation source accepted (%s)" % bad)
        except prep.SchemaError:
            pass
    raw = base_raw()                                   # dates must agree across a model's records
    add_model(raw, "A", "m", day, 100)
    add_model(raw, "A", "m", day, 120, published=day + timedelta(days=5),
              designation_date=(day - timedelta(days=1)).isoformat())
    try:
        prep.prepare(None, raw=raw)
        raise AssertionError("conflicting designation dates accepted")
    except prep.SchemaError:
        pass


def test_designation_consistent_across_series():
    """Second GPT-6.2 re-review of v0.8, finding 5: a model's designation and its
    date must agree across the primary and the secondary series."""
    for field, other in (("designated_frontier", 0), ("designation_date", (LOCK + timedelta(days=5)).isoformat())):
        raw = base_raw(("A", "B", "C"))
        raw["study"]["secondary_points_per_doubling"] = 5.0
        day = LOCK + timedelta(days=40)
        add_model(raw, "A", "m1", day, 30.0)
        kw = {field: other}
        add_model(raw, "A", "m1", day, "", series="secondary", index_value=140, **kw)
        for series in ("primary", "secondary"):
            try:
                prep.prepare(None, raw=raw, series=series)
            except prep.SchemaError as e:
                assert "conflicting" in str(e), e
            else:
                raise AssertionError("conflict across series not caught: %s, %s" % (field, series))


def test_measurement_cutoffs_and_vintage():
    raw = base_raw()
    add_series(raw, "S_A", "S", "A")
    ms = raw["measurements"]
    ms[0]["period_end"] = (B[1] + timedelta(days=40)).isoformat()          # not aligned
    ms[1]["period_start"] = (B[2] - timedelta(days=200)).isoformat()       # not a quarter
    revised = dict(ms[2], record_id="S_A_3_rev", value="0.9",
                   published_date=(B[3] + timedelta(days=200)).isoformat())
    ms.append(revised)
    p = prep.prepare(None, raw=raw)
    assert logged(p, "S_A_1", "3.4") and logged(p, "S_A_2", "3.4")
    assert logged(p, "S_A", "3.4")                                          # only 3 consecutive left
    # with aligned periods the first-published figure is used, the revision only in sensitivity 9
    raw2 = base_raw()
    add_series(raw2, "S_A", "S", "A")
    raw2["measurements"].append(dict(raw2["measurements"][2], record_id="S_A_3_rev", value="0.9",
                                     published_date=(B[3] + timedelta(days=200)).isoformat()))
    first = {r["boundary"]: r for r in prep.prepare(None, raw=raw2)["boundaries"]}
    latest = {r["boundary"]: r for r in prep.prepare(None, raw=raw2, vintage="latest")["boundaries"]}
    assert abs(first[3]["s"] - 0.5) < 1e-12 and abs(latest[3]["s"] - 0.9) < 1e-12
    # a period ending far from any boundary is excluded (check 4, aligned)
    raw3 = base_raw()
    add_series(raw3, "S_A", "S", "A")
    raw3["measurements"][0]["period_start"] = (LOCK - timedelta(days=1)).isoformat()
    raw3["measurements"][0]["period_end"] = (LOCK + timedelta(days=89)).isoformat()
    assert logged(prep.prepare(None, raw=raw3), "S_A_1", "3.4")
    # the quarter before the target quarter, and a 3-month period that is not a
    # calendar quarter, are both rejected (exact calendar quarter, v0.5)
    raw4 = base_raw()
    add_series(raw4, "S_A", "S", "A")
    ms = raw4["measurements"]
    ms[0]["period_start"], ms[0]["period_end"] = "2028-10-01", "2028-12-31"
    ms[1]["period_start"], ms[1]["period_end"] = "2030-01-15", "2030-04-14"
    p4 = prep.prepare(None, raw=raw4)
    assert logged(p4, "S_A_1", "3.4") and logged(p4, "S_A_2", "3.4")


def test_capability_cutoffs_and_frontier():
    raw = base_raw()
    t0 = LOCK - timedelta(days=100)
    add_model(raw, "A", "pre", t0, 100)                                      # before L: not an observation
    add_model(raw, "A", "low", LOCK + timedelta(days=30), 90, designated_frontier=0)   # not designated
    add_model(raw, "A", "ann", LOCK + timedelta(days=60), 120, announced_date=(LOCK - timedelta(days=5)).isoformat())
    add_model(raw, "A", "old_pub", LOCK + timedelta(days=90), 130,
              published=LOCK + timedelta(days=95))
    add_model(raw, "A", "tie", LOCK + timedelta(days=120), 120)              # designated, below the record: frontier
    add_model(raw, "Z", "x", LOCK + timedelta(days=30), 100)                 # developer not listed
    p = prep.prepare(None, raw=raw)
    get = {o["model_id"]: o for o in p["capability"]}
    assert get["pre"]["eligible"] == 0 and get["pre"]["frontier"] == 1
    assert get["low"]["eligible"] == 1 and get["low"]["frontier"] == 0
    assert get["ann"]["eligible"] == 0 and get["ann"]["frontier"] == 1
    assert get["old_pub"]["eligible"] == 1 and get["tie"]["frontier"] == 1
    assert "x" not in get and logged(p, "Z_x_1_", "5.2")
    # first-published figure, first publication date for rule 5.1.3
    raw2 = base_raw()
    dd = dict(designation_date=(LOCK - timedelta(days=2)).isoformat())   # designated before the first figure
    add_model(raw2, "A", "m", LOCK + timedelta(days=30), 100, published=LOCK - timedelta(days=1), **dd)
    add_model(raw2, "A", "m", LOCK + timedelta(days=30), 200, published=LOCK + timedelta(days=40), **dd)
    p2 = prep.prepare(None, raw=raw2, vintage="latest")
    o = p2["capability"][0]
    assert abs(o["ln_c"] - math.log(200)) < 1e-12 and o["eligible"] == 0   # first published before L
    # v0.7: frontier = designation, never the figure; same-day releases and file
    # order do not matter; the designation must agree across a model's records
    for order in (1, -1):
        raw3 = base_raw()
        d0, d1 = LOCK + timedelta(days=30), LOCK + timedelta(days=90)
        rows = [("a", d0, 100, 1), ("hi", d1, 150, 0), ("lo", d1, 140, 1), ("tie", d1, 150, 1)]
        for mid, day, m, dsg in rows[::order]:
            add_model(raw3, "A", mid, day, m, designated_frontier=dsg)
        fr = {o["model_id"]: o["frontier"] for o in prep.prepare(None, raw=raw3)["capability"]}
        assert fr == dict(a=1, hi=0, lo=1, tie=1), fr
    raw5 = base_raw()
    add_model(raw5, "A", "m", LOCK + timedelta(days=30), 100, designated_frontier="")
    try:
        prep.prepare(None, raw=raw5)
        raise AssertionError("empty designation accepted")
    except prep.SchemaError:
        pass
    raw6 = base_raw()
    raw6["suite_versions"] = [row("suite_versions", series="primary", suite_version=v, order=i)
                              for i, v in enumerate(("1", "2"))]
    add_model(raw6, "A", "m", LOCK + timedelta(days=30), 100, version="1", designated_frontier=1)
    add_model(raw6, "A", "m", LOCK + timedelta(days=30), 200, version="2", designated_frontier=0)
    try:
        prep.prepare(None, raw=raw6)
        raise AssertionError("conflicting designation accepted")
    except prep.SchemaError:
        pass
    # GPT-6.2 re-review of v0.7, finding 13: a conflict on a record that is later
    # dropped (a later vintage, or a missing value) must also be caught
    for late_kw in (dict(published=LOCK + timedelta(days=60)),
                    dict(published=LOCK + timedelta(days=61), minutes="")):
        raw7 = base_raw()
        add_model(raw7, "A", "m", LOCK + timedelta(days=30), 100, designated_frontier=1)
        minutes = late_kw.pop("minutes", 120)
        add_model(raw7, "A", "m", LOCK + timedelta(days=30), minutes, designated_frontier=0, **late_kw)
        for vintage in ("first", "latest"):
            try:
                prep.prepare(None, raw=raw7, vintage=vintage)
                raise AssertionError("conflict on a dropped record accepted (%s, %s)" % (late_kw, vintage))
            except prep.SchemaError:
                pass
    # exact boundary dates: a model released on L is not an observation; one
    # released on boundary 2 belongs to window 2 (w <= t < w + 1); one released
    # on boundary 5 is the last day of the study and is used by Q1 (t <= 5)
    raw4 = base_raw()
    for mid, day in (("onL", LOCK), ("onB2", B[2]), ("onB5", B[5])):
        add_model(raw4, "A", mid, day, 100 + len(mid))
    get = {o["model_id"]: o for o in prep.prepare(None, raw=raw4)["capability"]}
    assert get["onL"]["eligible"] == 0 and get["onB2"]["t"] == 2.0 and get["onB5"]["t"] == 5.0


def test_linking_and_segments():
    rng = np.random.default_rng(3)
    raw = base_raw()
    raw["suite_versions"] = [row("suite_versions", series="primary", suite_version=v, order=i)
                             for i, v in enumerate(("1", "2", "3"))]
    day = LOCK + timedelta(days=10)
    for i in range(6):                                   # v1 -> v2: 6 overlap models, offset ln 2
        m = 20 * 1.4 ** i
        add_model(raw, "A", "o%d" % i, day + timedelta(days=i), m, version="1")
        add_model(raw, "A", "o%d" % i, day + timedelta(days=i), 2 * m * math.exp(rng.normal(0, 0.01)), version="2")
    for i in range(4):                                   # v2 -> v3: only 4 overlap models
        add_model(raw, "B", "p%d" % i, day + timedelta(days=i), 50 * 2 ** i, version="2")
        add_model(raw, "B", "p%d" % i, day + timedelta(days=i), 60 * 2 ** i, version="3")
    p = prep.prepare(None, raw=raw)
    l12, l23 = p["linking"]
    assert l12["decision"] == "link" and abs(l12["a"] - math.log(2)) < 0.02
    assert l23["decision"] == "separate chain" and "fewer than 5" in l23["reason"]
    # one observation per model, on the newest version it was measured on
    a_models = [o for o in p["capability"] if o["developer_id"] == "A"]
    assert len(a_models) == 6 and all(o["suite_version"] == "2" for o in a_models)
    assert {o["unit_id"] for o in a_models} == {"A|1"}
    b_models = [o for o in p["capability"] if o["developer_id"] == "B"]
    assert len(b_models) == 4 and {o["unit_id"] for o in b_models} == {"B|3"}
    # a designated model is frontier whatever its figure (here lower, on a new version)
    raw2 = base_raw()
    add_model(raw2, "A", "old", LOCK + timedelta(days=10), 500, version="1")
    add_model(raw2, "A", "new", LOCK + timedelta(days=50), 100, version="2")
    raw2["suite_versions"] = [row("suite_versions", series="primary", suite_version=v, order=i)
                              for i, v in enumerate(("1", "2"))]
    assert all(o["frontier"] for o in prep.prepare(None, raw=raw2)["capability"])


def test_segment_intercepts_by_hand():
    # window slope with an intercept per suite version: two pairs, each rising
    # 0.4 over 0.2 years, the second shifted up by 3.6 by a new version: slope 2
    pts = [(1.1, 1.0, "1"), (1.3, 1.4, "1"), (1.5, 5.0, "2"), (1.7, 5.4, "2")]
    assert abs(conf.seg_slope(pts) - 2.0) < 1e-12
    assert conf.seg_slope(pts[:3]) is None                      # 3 models, 2 versions: no residual df
    assert abs(conf.seg_slope(pts[:3] + [(1.2, 1.2, "1")]) - 2.0) < 1e-12
    # Q1 fit (v0.6): exact ln C = a_v + s_v (exp(g tau) - 1) / g with g = 0.3123,
    # and a new version at tau = 0 that adds 7 and stretches changes by 1.4:
    # the fit with a scale per version recovers g; the equal-scale fit does not
    g0 = 0.3123
    h = lambda t: math.expm1(g0 * t) / g0
    taus = np.linspace(-2.4, 2.4, 13)
    pts = [(t + 2.5, (7 + 1.4 * h(t)) if t > 0 else 1 + h(t), "2" if t > 0 else "1") for t in taus]
    g, why = conf.q1_fit(pts)
    assert why == "" and abs(g - g0) < 1e-3
    g_eq, _ = conf.q1_fit(pts, equal_scale=True)
    assert g_eq is None or abs(g_eq - g0) > 0.02
    same = [(t + 2.5, (7 + h(t)) if t > 0 else 1 + h(t), "2" if t > 0 else "1") for t in taus]
    assert abs(conf.q1_fit(same, equal_scale=True)[0] - g0) < 1e-3     # equal scale: both recover g
    assert abs(conf.q1_fit(same)[0] - g0) < 1e-3
    assert conf.q1_fit(pts[:5]) == (None, "fewer than 6 frontier models")
    neg = [(t, -y, v) for t, y, v in pts]
    assert conf.q1_fit(neg) == (None, "a fitted version scale not positive")
    # every version with two release dates: curvature not identified within any version
    pairs = [(0.5, 1.0, "1"), (0.9, 1.3, "1"), (1.5, 2.0, "2"), (1.9, 2.4, "2"), (2.5, 3.0, "3"),
             (2.9, 3.5, "3"), (3.5, 4.0, "4"), (3.9, 4.6, "4"), (4.5, 5.0, "5"), (4.9, 5.7, "5")]
    assert conf.q1_fit(pairs)[0] is None


def test_h1_interval_by_hand():
    # intercept only (p = 1): coefficient = mean; residual e_i = y_i - mean
    y = np.array([1.0, 2.0, 4.0, 3.0, 7.0, 5.0, 6.0, 8.0])
    cl = np.array(["A", "A", "B", "B", "C", "C", "D", "D"])
    M = np.ones((8, 1))
    coef, half, info = conf.wider_interval(M, y, cl)
    e = y - y.mean()
    n, G = 8, 4
    se_classical = math.sqrt(e @ e / (n - 1) / n)
    sums = np.array([e[cl == c].sum() for c in "ABCD"])
    se_clustered = math.sqrt(G / (G - 1) * (n - 1) / (n - 1) * (sums @ sums) / n ** 2)
    assert abs(info[1][0] - se_classical) < 1e-12 and abs(info[2][0] - se_clustered) < 1e-12
    want = max(stats.t.ppf(0.975, n - 1) * se_classical, stats.t.ppf(0.975, G - 1) * se_clustered)
    assert abs(half[0] - want) < 1e-12 and abs(coef[0] - y.mean()) < 1e-12
    # one observation per cluster: the clustered SE equals the classical one, so
    # with the same degrees of freedom the two intervals coincide
    coef, half, info = conf.wider_interval(M, y, np.arange(8))
    assert abs(info[1][0] - info[2][0]) < 1e-12


def test_q1_version_rule_by_hand():
    """v0.8, section 6.2: a suite version counts for Q1 only with at least 3 frontier
    models of the developer whose release dates span at least 0.75 years; the
    simulation and the analysis script must apply the same rule."""
    import importlib.util
    spec = importlib.util.spec_from_file_location("ps", ROOT / "02-model" / "power_simulation.py")
    ps = importlib.util.module_from_spec(spec); spec.loader.exec_module(ps)
    t = [0.10, 0.50, 0.85,      # v1: 3 models spanning exactly 0.75 -> kept
         1.00, 1.70,            # v2: 2 models -> dropped
         2.00, 2.30, 2.7499,    # v3: 3 models spanning 0.7499 -> dropped
         3.00, 3.20, 3.40, 3.80]   # v4: 4 models spanning 0.80 -> kept
    v = ["1"] * 3 + ["2"] * 2 + ["3"] * 3 + ["4"] * 4
    want = [True] * 3 + [False] * 5 + [True] * 4
    for f in (conf.q1_keep, ps.q1_keep):
        assert list(f(t, v)) == want, f
    assert conf.Q1_MIN_VERSION_MODELS == ps.Q1_MIN_VERSION_MODELS == 3
    assert conf.Q1_MIN_VERSION_SPAN == ps.Q1_MIN_VERSION_SPAN == 0.75


def test_h1_bias_analysis_by_hand():
    """v0.8 (section 6.1; GPT-6.2 re-review of v0.8, finding 1): with dZ - k e as the
    regressor, e the residual (orthogonal to every column), the coefficient is
    (b X'X - k e'e) / (X'X + k^2 e'e), X the dZ residual on the other columns; the
    tipping point k* is where the wider-of lower bound reaches 0.5."""
    rng = np.random.default_rng(7)
    recs, qual = [], ["A", "B", "C", "D", "E"]
    for d in qual:
        for w in (1, 2, 3, 4):
            dz = rng.normal(0.4, 0.3)
            recs.append(dict(unit=d, dev=d, w=w, dz=dz, dk=rng.normal(1.0, 0.2),
                             r=1.0 + 0.9 * dz + 0.1 * w + rng.normal(0, 0.05),
                             b0=w, b1=w + 1, v0=1e-4, v1=1e-4, zbar=0.5))
    out = conf.h1_estimate(recs, qual, bias=True)
    assert out["outcome"] == "supported" and out["reading"] == ""
    ba = out["bias_analysis"]
    assert ba["applies"] and ba["k"] is not None
    Mz = conf.fe_design(recs, qual, True, ("dk",))
    dz = np.array([r["dz"] for r in recs]); y = np.array([r["r"] for r in recs])
    M = np.column_stack([dz, Mz])
    coef, half, _ = conf.wider_interval(M, y, np.array([r["unit"] for r in recs]))
    e = y - M @ coef
    X = dz - Mz @ np.linalg.lstsq(Mz, dz, rcond=None)[0]
    units = np.array([r["unit"] for r in recs])
    for k in (0.3, ba["k"]):
        M2 = M.copy(); M2[:, 0] = dz - k * e
        c2, h2, _ = conf.wider_interval(M2, y, units)
        want = (coef[0] * (X @ X) - k * (e @ e)) / (X @ X + k * k * (e @ e))
        assert abs(c2[0] - want) < 1e-9
    assert abs(c2[0] - h2[0] - 0.5) < 1e-6
    M3 = M.copy(); M3[:, 0] = dz - 0.99 * ba["k"] * e
    c3, h3, _ = conf.wider_interval(M3, y, units)
    assert c3[0] - h3[0] > 0.5
    assert abs(ba["sd_error_z"] - np.std(ba["k"] * e)) < 1e-12
    assert abs(ba["sd_error_s_points"] - np.std(100 * ba["k"] * e * (1 - (1 - math.exp(-0.5))))) < 1e-9
    # computed only on request (the primary result), and not applicable when the
    # lower bound is not above 0.5
    assert conf.h1_estimate(recs, qual, bias=False).get("bias_analysis") is None
    flat = [dict(r, r=1.0 + 0.1 * r["w"] + 0.02 * ((i * 7) % 5)) for i, r in enumerate(recs)]
    nb = conf.h1_estimate(flat, qual, bias=True)
    assert nb["outcome"] == "inconclusive" and nb["bias_analysis"]["applies"] is False
    # the reported name of the outcome (section 6.3)
    assert conf.h1_label("supported") == conf.H1_SUPPORTED_LABEL == "supported under H1's attribution assumption"
    assert conf.h1_label("inconclusive") == "inconclusive" and conf.h1_label(conf.NOT_ID) == conf.NOT_ID
    # the negative reading (a reading, not a decision)
    assert conf.h1_reading(-0.01).startswith("negative association")
    # an interval below 0.5 but not below 0 (second re-review of v0.8, finding 9)
    assert conf.h1_reading(0.0).startswith("excludes the smallest effect of interest")
    assert conf.h1_reading(0.4999).startswith("excludes the smallest effect of interest")
    assert conf.h1_reading(0.5) == "" and conf.h1_reading(1.2) == ""
    assert conf.decide_h1(0.3) == "inconclusive"
    assert conf.h1_reading(None) == "" and conf.decide_h1(-0.9) == "inconclusive"


def test_per_developer_table_by_hand():
    """Per-developer table (section 6.1; v0.7 re-review response, finding 9):
    counts of windows and drops per developer, source tags at the boundaries
    used, and each slope equal to a pooled interaction fit computed by hand."""
    cap, bnd = [], []
    rng = np.random.default_rng(3)
    devs = {"A": 5, "B": 5, "C": 5, "D": 5, "E": 3, "F": 5, "G": 5}
    for d, last in devs.items():
        for w in range(1, 5):
            if d == "E" and w > 2:
                continue
            g = rng.normal(0.6, 0.15)
            for j in range(3):
                tt = w + 0.1 + 0.3 * j
                lc = g * tt + rng.normal(0, 0.02)
                cap.append(dict(developer_id=d, unit_id=d, model_id="%s%d%d" % (d, w, j), frontier=True,
                                eligible=True, t=tt, ln_c=lc, ln_c_chain=lc, suite_version="v1",
                                release_date=(LOCK + timedelta(days=int(365 * tt))).isoformat()))
        for b in range(1, last + 1):
            s = 0.97 if (d == "A" and b == 5) else min(0.9, 0.1 + 0.12 * b * rng.random() + 0.05 * b)
            bnd.append(dict(developer_id=d, boundary=b, s="" if (d == "B" and b == 4) else s, se_s=0.01,
                            ln_k=0.8 * b + rng.normal(0, 0.1), ln_h="", s_tag="I" if b % 2 else "D-A"))
    all_recs = conf.h1_windows(cap, bnd)[0]
    recs, qual = conf.gate(all_recs)
    tab = conf.per_developer_table(cap, bnd, recs, qual)
    a, b, e = tab["A"], tab["B"], tab["E"]
    assert (a["windows_with_slope"], a["missing_s_or_k"], a["s_cap"], a["windows_eligible"]) == (4, 0, 1, 3)
    assert (b["windows_with_slope"], b["missing_s_or_k"], b["s_cap"], b["windows_eligible"]) == (4, 2, 0, 2)
    assert (e["windows_with_slope"], e["windows_eligible"]) == (2, 2)
    # B and E have eligible windows, but none enters the H1 regression
    assert [tab[d]["windows_in_regression"] for d in "ABE"] == [3, 0, 0]
    assert sum(x["windows_in_regression"] for x in tab.values()) == len(recs) == 19
    unfitted = conf.per_developer_table(cap, bnd, recs, qual, fitted=False)
    assert all(x["windows_in_regression"] == 0 for x in unfitted.values())
    assert qual == ["A", "C", "D", "F", "G"] and a["in_gate"] and not b["in_gate"] and not e["in_gate"]
    assert a["s_tags"] == {"I": 2, "D-A": 2}            # boundaries 1-4 used by windows 1-3
    assert b["estimate"] is None and "not in the H1 gate" in b["reason"]
    # by hand: one dZ column per gated developer, dlnK, developer and window dummies
    dz = np.array([r["dz"] for r in recs]); y = np.array([r["r"] for r in recs])
    cols = [dz * np.array([r["unit"] == u for r in recs], float) for u in qual]
    cols.append(np.array([r["dk"] for r in recs]))
    cols += [np.array([r["unit"] == u for r in recs], float) for u in qual]
    cols += [np.array([r["w"] == w for r in recs], float) for w in sorted({r["w"] for r in recs})[1:]]
    X = np.column_stack(cols)
    assert X.shape == (19, 14) and np.linalg.matrix_rank(X) == 14
    coef = np.linalg.lstsq(X, y, rcond=None)[0]
    rs = y - X @ coef
    se0 = math.sqrt(rs @ rs / 5 * np.linalg.inv(X.T @ X)[0, 0])
    assert abs(tab["A"]["hi"] - tab["A"]["estimate"] - stats.t.ppf(0.975, 5) * se0) < 1e-9
    for i, u in enumerate(qual):
        assert abs(tab[u]["estimate"] - coef[i]) < 1e-9 and tab[u]["lo"] < tab[u]["estimate"] < tab[u]["hi"]
    res = conf.analyse(cap, bnd, sensitivity=False)
    assert res["h1_per_developer"] == tab
    txt = conf.report(res, "")
    assert "## H1 by developer" in txt and "| A | 4 | 0 | 1 | 3 | yes | 3 | D-A × 2, I × 2 |" in txt
    assert "| B | 4 | 2 | 0 | 2 | no | 0 |" in txt and "must not be used to rank developers" in txt


def test_tipping_point_is_reported_with_its_limits():
    """Every report of a tipping point says that it does not detect selective
    attribution (third GPT-6.2 re-review of v0.8, finding 1); none without one."""
    cap, bnd = [], []
    rng = np.random.default_rng(5)
    for d in "ABCDEFGH":
        z = 0.1
        lc = 0.0
        for b in range(1, 6):
            bnd.append(dict(developer_id=d, boundary=b, s=1 - math.exp(-z), se_s=0.01, ln_k=0.8 * b
                            + rng.normal(0, 0.1), ln_h="", s_tag="I"))
            dz = rng.uniform(0.1, 0.5)
            g = 2.0 * dz + rng.normal(0, 0.01)
            if b < 5:
                for j in range(3):
                    tt = b + 0.1 + 0.3 * j
                    cap.append(dict(developer_id=d, unit_id=d, model_id="%s%d%d" % (d, b, j), frontier=True,
                                    eligible=True, t=tt, ln_c=lc + g * tt, ln_c_chain=lc + g * tt, suite_version="v1",
                                    release_date=(LOCK + timedelta(days=int(365 * tt))).isoformat()))
            z += dz
    res = conf.analyse(cap, bnd, sensitivity=False)
    assert res["h1"]["outcome"] == "supported" and res["h1"]["bias_analysis"]["applies"]
    assert conf.report(res, "").count(conf.BIAS_NO_DISCRIMINATION) == 1
    res["h1"]["bias_analysis"] = dict(applies=False)
    assert conf.BIAS_NO_DISCRIMINATION not in conf.report(res, "")


def test_q1_exclusion_report_by_hand():
    """v0.8 (section 6.2; GPT-6.2 re-review of v0.8, finding 3): what the version
    rule drops, per developer and in total."""
    t = [0.10, 0.50, 0.85, 1.00, 1.70, 2.00, 2.30, 2.7499, 3.00, 3.20, 3.40, 3.80]
    v = ["1"] * 3 + ["2"] * 2 + ["3"] * 3 + ["4"] * 4
    pts = [(ti, 0.5 * ti, vi) for ti, vi in zip(t, v)]
    keep = conf.q1_keep(t, v)
    kept = [p for p, k in zip(pts, keep) if k]
    ex = conf.q1_exclusion(pts, kept, None)
    assert ex["models_dropped_by_version_rule"] == 5 and ex["versions_dropped"] == 2
    assert abs(ex["years_covered_all_versions"] - (0.75 + 0.70 + 0.7499 + 0.80)) < 1e-12
    assert abs(ex["years_covered_kept_versions"] - (0.75 + 0.80)) < 1e-12
    assert abs(conf.covered_years([(0.0, 0, "a"), (1.0, 0, "a"), (0.5, 0, "b"), (2.0, 0, "b")]) - 2.0) < 1e-12
    per = {"A": dict(n_models_before_version_rule=12, models_dropped_by_version_rule=5,
                     qualifies_without_version_rule=True, qualifies=False),
           "B": dict(n_models_before_version_rule=8, models_dropped_by_version_rule=0,
                     qualifies_without_version_rule=True, qualifies=True)}
    s = conf.q1_exclusion_summary(per)
    assert s["models"] == 20 and s["models_dropped"] == 5 and abs(s["share_models_dropped"] - 0.25) < 1e-12
    assert s["developers_with_dropped_models"] == 1 and s["developers_losing_qualification"] == ["A"]


def test_rank_deficiency():
    # dZ the same for every developer within a window: collinear with the window
    # fixed effects, so H1 is not identifiable (rank), not "inconclusive"
    recs = []
    for d in ("A", "B", "C"):
        for w in (1, 2, 3, 4):
            recs.append(dict(unit=d, dev=d, w=w, r=1.0 + 0.1 * w + (0.05 if d == "B" else 0),
                             dz=0.3 * w, dk=1.0 + 0.2 * ((w * 7 + ord(d)) % 5), b0=w, b1=w + 1,
                             v0=1e-4, v1=1e-4))
    out = conf.h1_estimate(recs, ["A", "B", "C"])
    assert out["outcome"] == conf.NOT_ID and "rank" in out["reason"]


def test_analysis_gates_and_sensitivity():
    devs = ("A", "B", "C", "D")
    raw = base_raw(devs)
    rng = np.random.default_rng(7)
    for d, dev in enumerate(devs):
        logit = rng.uniform(-2, -1) + np.cumsum(rng.uniform(0.1, 1.0, 6))   # uneven rise of S
        s_vals = {b: float(1 / (1 + math.exp(-logit[b]))) for b in range(1, 6)}
        k_vals = {b: float(math.exp(50 + np.cumsum(rng.uniform(0.5, 1.8, 6))[b])) for b in range(1, 6)}
        h_vals = {b: float(100 * math.exp(np.cumsum(rng.uniform(0, 0.4, 6))[b])) for b in range(1, 6)}
        add_series(raw, "S_" + dev, "S", dev, tag=("I", "D-A", "D-A", "D")[d], values=s_vals, se=0.002)
        add_series(raw, "K_" + dev, "K", dev, tag="I", values=k_vals)
        add_series(raw, "H_" + dev, "H", dev, tag="D", values=h_vals)
        lnc = 3.0
        for j in range(24):
            day = LOCK + timedelta(days=15 + 76 * j)
            lnc += 0.3 + rng.normal(0, 0.05)
            add_model(raw, dev, "m%d" % j, day, math.exp(lnc))
            add_model(raw, dev, "m%d" % j, day, "", series="secondary",          # ECI, 5 points a doubling
                      index_value=130 + 5 * lnc / math.log(2))
    raw["study"]["secondary_points_per_doubling"] = 5.0
    raw["suite_versions"] = [row("suite_versions", series="primary", suite_version="1", order=1, combined=0)]
    p = prep.prepare(None, raw=raw)
    cap, bnd = p["capability"], p["boundaries"]
    res = conf.analyse(cap, bnd, raw=raw)
    h1, s = res["h1"], res["sensitivity"]
    assert h1["n_units"] == 4 and h1["estimate"] is not None and h1["reliability"] is not None
    assert h1["outcome_label"] == conf.h1_label(h1["outcome"])
    assert all(x["outcome_label"] == conf.h1_label(x["outcome"]) for x in s["4_leave_one_out"].values())
    assert res["q1"]["n_units"] == 4 and res["q1"]["estimate"] is not None
    # 1: same as a direct call without window fixed effects, and a different estimate
    direct = conf.run_h1(cap, bnd, window_fe=False)[0]
    assert s["1_no_window_fe"]["estimate"] == direct["estimate"] is not None
    assert s["1_no_window_fe"]["estimate"] != h1["estimate"]
    # 2: the coefficient on dlnH is estimated
    assert s["2_with_dlnH"]["estimate"] is not None and s["2_with_dlnH"]["coef_dh"] is not None
    # 3: level form estimated
    assert "lambda" in s["3_level_form"]
    # 4: leaving out B equals a run on the data without B
    without_b = conf.run_h1([o for o in cap if o["developer_id"] != "B"], bnd)[0]
    assert s["4_leave_one_out"]["B"]["estimate"] == without_b["estimate"] is not None
    # 5: never estimable with four windows
    assert all("not estimable" in x["reason"] for x in s["5_per_developer"].values())
    # 6: only A has [I] S data (gate fails); A, B and C are [I] or [D-A]
    assert s["6a_independent_only"]["h1"]["outcome"] == conf.NOT_ID
    assert s["6b_independent_and_D-A"]["h1"]["estimate"] is not None
    # 7: the converted ECI is the primary shifted by a constant, so beta and A are unchanged
    assert abs(s["7_secondary_series"]["h1"]["estimate"] - h1["estimate"]) < 1e-9
    assert abs(s["7_secondary_series"]["q1"]["estimate"] - res["q1"]["estimate"]) < 1e-9
    # the index's own analysis changes nothing in an estimated H1 or Q1 (check of the fixes, "not reproduced")
    both = dict(raw, index_developers=[row("index_developers", developer_id=d, name=d) for d in devs],
                index_editions=[row("index_editions", edition_date=prep.add_months(LOCK, 66).isoformat(), developer_id=r["developer_id"],
                                    model_id=r["model_id"], index_value=r["index_value"]) for r in raw["capability"] if r["series"] == "secondary"])
    with_index = conf.analyse(cap, bnd, raw=both)
    assert with_index["index"]["applies"] and not res["index"]["applies"]
    assert with_index["h1"] == h1 and with_index["q1"] == res["q1"] and with_index["sensitivity"] == s
    # without the conversion, H1 is not run on the ECI, and Q1 is unchanged by the scale
    del raw["study"]["secondary_points_per_doubling"]
    unc = conf.analyse(cap, bnd, raw=raw)["sensitivity"]["7_secondary_series"]
    assert unc["h1"]["outcome"] == "not used"
    assert abs(unc["q1"]["estimate"] - res["q1"]["estimate"]) < 1e-9
    assert "9b_revised_secondary" in s and s["9b_revised_secondary"]["q1"]["estimate"] is not None
    # 8: window 1 has no lag
    assert s["8_lagged_dZ"]["estimate"] is not None and s["8_lagged_dZ"]["n_windows"] < h1["n_windows"]
    # 9: no revisions in the data, so the same result
    assert s["9_revised_figures"]["h1"]["estimate"] == h1["estimate"]
    gens = res["generations"]["A|1"]
    assert gens["counted_from"] == "first observation after L" and len(gens["crossings"]) >= 8
    assert conf.report(res, "test").startswith("# Confirmatory results")
    # 10: one suite version here, so developer-version units equal developers
    assert s["10_versions_as_units"]["h1"]["estimate"] == h1["estimate"]
    assert s["11_with_entrants"]["h1"]["estimate"] == h1["estimate"]
    # gates count developers: two developers fail, even when each version is a unit
    two = [o for o in cap if o["developer_id"] in ("A", "B")]
    split = two + [dict(o, suite_version="2") for o in two if o["t"] > 2.5]
    for data in (two, split):
        assert conf.run_q1(data)["outcome"] == conf.NOT_ID
        assert conf.run_q1(data, by_version=True)["outcome"] == conf.NOT_ID
        assert conf.run_h1(data, bnd)[0]["outcome"] == conf.NOT_ID
    # Q1 gate: three developers, one with only five frontier models after L
    short = [o for o in cap if o["developer_id"] in ("A", "B")] + \
        [o for o in cap if o["developer_id"] == "C"][:5]
    q = conf.run_q1(short)
    assert q["outcome"] == conf.NOT_ID and "gate" in q["reason"] and not q["units"]["C"]["qualifies"]


def test_schema_errors():
    raw = base_raw()
    add_model(raw, "A", "m", LOCK + timedelta(days=30), 100)
    raw["capability"].append(dict(raw["capability"][0]))                    # duplicate record id
    raw2 = base_raw()
    add_model(raw2, "A", "m", LOCK + timedelta(days=30), 100, series="primry")  # mistyped series
    for bad in (raw, raw2):
        try:
            prep.prepare(None, raw=bad)
            raise AssertionError("accepted bad data")
        except prep.SchemaError:
            pass


def test_decide():
    # H1 (v0.5): supported or inconclusive only; an interval wholly below 0.5 is inconclusive
    assert conf.decide_h1(0.51) == "supported"
    assert conf.decide_h1(0.5) == "inconclusive" and conf.decide_h1(-0.3) == "inconclusive"
    assert conf.decide_q1(0.11, 0.3) == "supported"
    assert conf.decide_q1(-0.2, 0.1) == "contradicted"
    assert conf.decide_q1(0.05, 0.2) == "inconclusive"


def test_entrants():
    raw = base_raw(("A", "E"))
    raw["developers"][0]["inclusion_basis"] = "measured_12m_before_L"
    raw["developers"][1]["inclusion_basis"] = "top10_after_L"
    for dev in ("A", "E"):
        add_model(raw, dev, "m", LOCK + timedelta(days=30), 100)
    p = prep.prepare(None, raw=raw)
    assert {o["developer_id"] for o in p["capability"]} == {"A"} and logged(p, "E", "5.2")
    p2 = prep.prepare(None, raw=raw, include_entrants=True)
    assert {o["developer_id"] for o in p2["capability"]} == {"A", "E"}



def test_calibrate_secondary():
    sys.path.insert(0, str(ROOT / "03-data" / "scripts"))
    import calibrate_secondary as cal
    rng = np.random.default_rng(1)
    h = np.exp(rng.uniform(0, 8, 20))
    eci = 120 + 6 * np.log2(h) + rng.normal(0, 1, 20)
    res, ok, _ = cal.fit(eci, h)
    assert ok and abs(res["k"] - 6) < 0.5 and res["r2"] > 0.9
    assert not cal.fit(eci[:9], h[:9])[1]                                    # too few models
    assert not cal.fit(rng.normal(130, 10, 20), h)[1]                         # no relation
    # stability fits (descriptive): developer A has k = 6 throughout; B only 4 models
    rows = [dict(model_id="m%02d" % i, developer_id="A" if i < 16 else "B",
                 release_date="2026-%02d-01" % (1 + i % 12) if i < 10 else "2027-%02d-01" % (1 + i % 12),
                 eci=str(120 + 6 * math.log2(h[i])), horizon_minutes=str(h[i])) for i in range(20)]
    st = cal.stability(rows)
    assert abs(st["by_developer"]["A"]["k"] - 6) < 1e-9 and "B" not in st["by_developer"]
    assert st["by_half"]["earlier"]["n_models"] == 10 and abs(st["by_half"]["later"]["k"] - 6) < 1e-9
    assert "note" in cal.stability([dict(model_id="x", eci="1", horizon_minutes="2")])



def test_invalid_uncertainties_rejected():
    """Fourth GPT-6.2 re-review of v0.8, finding 1."""
    for col in ("se_reported", "rounding_step"):
        for bad in ("-0.1", "nan", "inf", "-inf", "1e200", "1e-200"):
            kw = dict(value="0.5", se_reported="0.01")
            kw[col] = bad
            try:
                prep.measurement_value(row("measurements", **kw), "S")
                raise AssertionError("accepted %s = %s" % (col, bad))
            except prep.SchemaError as e:
                assert "uncertainty" in str(e)
    try:                                                       # the total overflows, not one input
        prep.measurement_value(row("measurements", range_low="1", range_high="1e200"), "K")
        raise AssertionError("accepted an infinite total")
    except prep.SchemaError as e:
        assert "uncertainty" in str(e)
    # through the whole preparation: the figure is excluded, with its reason
    raw = base_raw()
    add_series(raw, "S_A", "S", "A")
    raw["measurements"][0]["se_reported"] = "nan"
    p = prep.prepare(None, raw=raw)
    assert logged(p, "S_A_1", "3.4")
    get = {r["boundary"]: r for r in p["boundaries"]}
    assert get[1]["s"] == "" and get[2]["s"] == 0.4 and get[2]["se_s"] == 0.01


def test_zero_standard_error_of_s_is_none_reported():
    """Observer's decision, 2026-12-23."""
    for kw in (dict(value="0.5"), dict(value="0.5", rounding_step="0.05"), dict(range_low="0.4", range_high="0.5")):
        for zero in ("0", "0.0", "-0.0"):
            try:
                prep.measurement_value(row("measurements", se_reported=zero, **kw), "S")
                raise AssertionError("accepted a zero standard error for S")
            except prep.SchemaError as e:
                assert "none reported" in str(e)
    for q in ("K", "H"):                                       # not required there, so 0 adds nothing
        assert prep.measurement_value(row("measurements", value="5", se_reported="0"), q) == (5.0, 0.0)
    raw = base_raw()
    add_series(raw, "S_A", "S", "A")
    raw["measurements"][0]["se_reported"] = "0"
    p = prep.prepare(None, raw=raw)
    get = {r["boundary"]: r for r in p["boundaries"]}
    assert logged(p, "S_A_1", "3.4") and get[1]["s"] == "" and get[2]["s"] == 0.4


def test_h1_conditioning_rule():
    """Observer's decision, 2026-12-23 (section 6.1): stable solver, and a nearly
    collinear design is not identifiable although its rank is full."""
    rng = np.random.default_rng(3)
    devs = ["D%d" % i for i in range(10)]

    def recs(eps):
        out = []
        for i, d in enumerate(devs):
            for w in range(1, 5):
                dz = 0.3 + 0.1 * rng.normal()
                out.append(dict(unit=d, dev=d, w=w, r=1 + 0.5 * dz + 0.05 * rng.normal(), dz=dz,
                                dk=3 * dz + eps * rng.normal(), b0=w, b1=w + 1, v0=1e-4, v1=1e-4))
        return out

    ok, bad = recs(1e-6), recs(1e-9)
    a = conf.h1_estimate(ok, devs)
    assert a["outcome"] == "inconclusive"
    b = conf.h1_estimate(bad, devs)
    M = np.column_stack([[r["dz"] for r in bad], conf.fe_design(bad, devs, True, ("dk",))])
    assert np.linalg.matrix_rank(M) == M.shape[1]              # the rank check alone lets it through
    assert b["outcome"] == conf.NOT_ID and "scaled condition number" in b["reason"] and b["lo"] is None
    assert b["condition_number"] > conf.COND_MAX > a["condition_number"]
    # too few windows is named as its own cause
    assert "degrees of freedom" in conf.h1_estimate(ok[:9], devs[:3])["reason"]
    # the solver: a well-conditioned design against the normal equations, and a scale-free limit
    X = np.column_stack([rng.normal(size=20), np.ones(20), 1e6 * rng.normal(size=20)])
    y = rng.normal(size=20)
    c, V = conf.ols(X, y)
    assert np.allclose(c, np.linalg.lstsq(X, y, rcond=None)[0], rtol=1e-9)
    assert np.allclose(V @ (X.T @ X), np.eye(3), atol=1e-6)
    assert conf.estimable(X * np.array([1e-9, 1.0, 1e9])) == conf.estimable(X) == True
    assert not conf.estimable(np.column_stack([X, np.zeros(20)]))
    with np.errstate(all="raise"):
        for f in (1e160, 1e-170):                               # squaring would overflow or give 0
            assert abs(conf.condition(X * np.array([f, 1.0, 1.0])) / conf.condition(X) - 1) < 1e-9
    # no reliability for a design H1 refuses; otherwise as defined in section 6.1
    assert b["reliability"] is None and a["reliability"] is not None
    # ... including one with too few degrees of freedom (sixth GPT-6.2 re-review of v0.8, finding 4)
    for k, few in ((8, True), (9, True), (10, False)):         # 8 coefficients
        r = [dict(x, dk=rng.normal()) for x in ok[:k]]
        h = conf.h1_estimate(r, devs[:3])
        assert (h["reliability"] is None) == few == ("degrees of freedom" in h.get("reason", "")), (k, h)
    dz = np.array([r["dz"] for r in ok])
    wide = [dict(r, dk=rng.normal()) for r in ok]
    Mw = conf.fe_design(wide, devs, True, ("dk",))
    P = np.eye(40) - Mw @ np.linalg.pinv(Mw)
    assert abs(conf.reliability(wide, Mw) - (1 - np.trace(P @ conf.noise_cov(wide)) / (dz @ P @ dz))) < 1e-9


def test_h1_interval_near_the_conditioning_limit():
    """Sixth GPT-6.2 re-review of v0.8, findings 2 and 3 (observer's decision,
    2026-12-24): the interval against exact rational arithmetic on accepted, almost
    collinear designs, and with a column in extreme units."""
    from fractions import Fraction as F
    dev, win = np.repeat(np.arange(4), 4), np.tile(np.arange(4), 4)
    D = np.column_stack([(dev[:, None] == np.arange(4)), (win[:, None] == np.arange(1, 4))]).astype(float)
    t_cl, t_cr = stats.t.ppf(0.975, 7), stats.t.ppf(0.975, 3)
    worst = 0.0
    for seed in range(12):
        rng = np.random.default_rng(seed)
        z, dk = rng.normal(0.3, 0.1, 4)[win], rng.normal(1.3, 0.3, 16)
        noise = rng.normal(size=16)
        eps = 1e-8
        for _ in range(8):
            M = np.column_stack([z + eps * noise, dk, D])
            eps *= conf.condition(M) / 9.5e7
        assert conf.estimable(M) and conf.condition(M) > 5e7
        y = 1 + 0.5 * M[:, 0] + 0.05 * rng.normal(size=16)
        X, Y, p = [[F(float(v)) for v in r] for r in M], [F(float(v)) for v in y], 9
        A = [[sum(r[i] * r[j] for r in X) for j in range(p)] + [sum(r[i] * v for r, v in zip(X, Y)), F(int(i == 0))]
             for i in range(p)]                                  # solves for the coefficients and the first row of (X'X)^-1
        for i in range(p):
            q = max(range(i, p), key=lambda k: abs(A[k][i]))
            A[i], A[q] = A[q], A[i]
            A[i] = [v / A[i][i] for v in A[i]]
            for k in range(p):
                if k != i:
                    A[k] = [u - A[k][i] * v for u, v in zip(A[k], A[i])]
        b = [r[p] for r in A]
        w = [sum(u * r[p + 1] for u, r in zip(x, A)) for x in X]
        e = [v - sum(u * c for u, c in zip(x, b)) for x, v in zip(X, Y)]
        cl = math.sqrt(sum(v * v for v in e) / 7 * sum(v * v for v in w))
        cr = math.sqrt(F(4, 3) * F(15, 7) * sum(sum(w[i] * e[i] for i in range(16) if dev[i] == g) ** 2 for g in range(4)))
        coef, half, info = conf.wider_interval(M, y, dev)
        assert abs(coef[0] / float(b[0]) - 1) < 1e-5 or abs(coef[0] - float(b[0])) < 1e-5 * half[0]
        worst = max(worst, abs(info[1][0] / cl - 1), abs(info[2][0] / cr - 1), abs(half[0] / max(t_cl * cl, t_cr * cr) - 1))
    assert worst < 1e-5, worst
    X = np.column_stack([rng.normal(size=(16, 1)), D])           # units: the interval only changes its scale
    a = conf.wider_interval(X, y, dev)
    for f in (1e-300, 1e-160, 1e160, 1e307):
        c = conf.wider_interval(X * np.array([f] + [1.0] * 7), y, dev)
        assert abs(c[1][0] * f / a[1][0] - 1) < 1e-9 and abs(c[0][0] * f / a[0][0] - 1) < 1e-9


def test_cutoff_applies_to_the_model():
    """Fourth GPT-6.2 re-review of v0.8, finding 2: a fact on any record of the
    model, on either series or an older suite version, excludes the model."""
    day, before = LOCK + timedelta(days=30), LOCK - timedelta(days=1)

    def build(old_series="primary", other=False, **old):
        raw = base_raw()
        raw["suite_versions"] = [row("suite_versions", series="primary", suite_version=v, order=v) for v in ("1", "2")]
        pub = old.pop("published", None)
        kw = dict(designation_date=before.isoformat())
        add_model(raw, "A", "M", day, 10, "1", series=old_series, published=pub, **kw, **old)
        add_model(raw, "A", "M", day, 12, "2", **kw)
        o = [o for o in prep.prepare(None, raw=raw)["capability"] if o["model_id"] == "M"]
        assert len(o) == 1 and o[0]["suite_version"] == "2"
        return o[0]["eligible"]

    b = before.isoformat()
    assert build() == 1
    assert build(announced_date=(LOCK + timedelta(days=1)).isoformat()) == 1
    assert build(announced_date=b) == 0 and build(first_evaluated_date=b) == 0
    assert build(announced_date=LOCK.isoformat()) == 0                        # on L
    assert build(published=before) == 0                                       # a figure before L
    assert build(old_series="secondary", index_value=100, announced_date=b) == 0
    raw = base_raw()                                  # a record without a value still counts
    raw["suite_versions"] = [row("suite_versions", series="primary", suite_version=v, order=v) for v in ("1", "2")]
    add_model(raw, "A", "M", day, "", "1", announced_date=b)
    add_model(raw, "A", "M", day, 12, "2")
    p = prep.prepare(None, raw=raw)
    assert p["capability"][0]["eligible"] == 0 and logged(p, "A_M_2_", "5.1.2")
    raw = base_raw()                                  # conflicting release dates: an error
    add_model(raw, "A", "M", day, 10, "1")
    add_model(raw, "A", "M", day + timedelta(days=1), 12, "2", designation_date=day.isoformat())
    try:
        prep.prepare(None, raw=raw)
        raise AssertionError("accepted conflicting release dates")
    except prep.SchemaError as e:
        assert "release dates" in str(e)


def test_designation_url_difference_is_logged():
    raw = base_raw()
    raw["suite_versions"] = [row("suite_versions", series="primary", suite_version=v, order=v) for v in ("1", "2")]
    for v, u in (("1", "https://example.org/a"), ("2", "https://example.org/b")):
        add_model(raw, "A", "M", LOCK + timedelta(days=30), 10, v, designation_source_url=u)
    p = prep.prepare(None, raw=raw)
    assert p["capability"][0]["eligible"] == 1
    assert [e["record_id"] for e in p["log"] if e["decision"] == "note"] == ["A_M_2_"]


def test_q1_exclusion_with_same_day_version():
    """Fourth GPT-6.2 re-review of v0.8, finding 6: a version whose models were all
    released on one day must not hide that the developer qualifies."""
    pts = [(x, 0.5 * x + 0.1 * x * x + 0.001 * ((i * 7) % 5), "1") for i, x in enumerate((.1, .5, .9, 1.3, 1.7, 2.1, 2.5, 2.9))]
    both = pts + [(3.3, 2.0, "2"), (3.3, 2.1, "2")]
    assert conf.q1_fit(pts)[0] is not None
    without = lambda pts: conf.q1_without_rule({"A": pts})["A"][0]  # noqa: E731
    ex = conf.q1_exclusion(both, pts, without(both))
    assert ex["qualifies_without_version_rule"] and ex["models_dropped_by_version_rule"] == 2
    assert conf.q1_fit(both)[0] is not None and abs(conf.q1_fit(both)[0] - conf.q1_fit(pts)[0]) < 1e-9
    # its models count towards the six: 5 dated models and 2 on one day qualify
    seven = pts[:5] + both[-2:]
    assert conf.q1_fit(pts[:5])[1].startswith("fewer than 6")
    assert without(seven) is not None and without(both[-2:]) is None
    cap = [dict(developer_id="A", suite_version=v, t=x, ln_c=y, frontier=1, eligible=1) for x, y, v in both]
    a = conf.run_q1(cap)["units"]["A"]
    assert a["qualifies"] and abs(a["g"] - conf.q1_fit(pts)[0]) < 1e-9                     # the primary fit is unchanged


def test_uncalibrated_eci_versions_not_linked():
    raw = base_raw()
    raw["suite_versions"] = [row("suite_versions", series="secondary", suite_version=v, order=i)
                             for i, v in enumerate(("2026-05-04", "2026-11-04"))]
    for i in range(8):
        for v, shift in (("2026-05-04", 0), ("2026-11-04", 1)):
            add_model(raw, "A", "e%d" % i, LOCK + timedelta(days=10 + i), "", version=v,
                      series="secondary", index_value=120 + 5 * i + shift)
    p = prep.prepare(None, raw=raw, series="secondary")
    assert p["linking"][0]["decision"] == "separate chain" and "not calibrated" in p["linking"][0]["reason"]
    raw["study"]["secondary_points_per_doubling"] = 5.0
    assert prep.prepare(None, raw=raw, series="secondary")["linking"][0]["decision"] == "link"


# ---------------------------------------------------------------- code audit of v0.8 (GPT-6.2, 2026-12-24)

def refused(f, words):
    try:
        f()
    except prep.SchemaError as e:
        assert words in str(e), str(e)
        return True
    raise AssertionError("accepted: " + words)


def versions(raw, *vo):
    raw["suite_versions"] = [row("suite_versions", series="primary", suite_version=v, order=o) for v, o in vo]


def test_audit_period_is_start_and_end():
    """Part B, defect 1: a figure for another period with the same last day."""
    for q, col in (("S", "s"), ("K", "ln_k")):
        for vintage, pub in (("first", -1), ("latest", 60)):          # published before / after the right one
            raw = base_raw()
            add_series(raw, "x", q, "A")
            good = raw["measurements"][0]
            want = prep.prepare(None, raw=raw, vintage=vintage)["boundaries"]
            end = date.fromisoformat(good["period_end"])
            other = dict(good, record_id="other", value="0.9",
                         period_start=(date.fromisoformat(good["period_start"]) + timedelta(days=30)).isoformat(),
                         published_date=(end + timedelta(days=pub)).isoformat())
            for ms in ([other] + raw["measurements"], raw["measurements"] + [other]):
                p = prep.prepare(None, raw=dict(raw, measurements=ms), vintage=vintage)
                assert p["boundaries"] == want and len(want) == 5 and want[0][col] != ""
                assert logged(p, "other", "3.4")
    raw = base_raw()                                   # two figures for the SAME period: vintage still decides
    add_series(raw, "x", "S", "A")
    late = dict(raw["measurements"][0], record_id="late", value="0.9", published_date="2032-01-01")
    raw["measurements"].append(late)
    assert abs(prep.prepare(None, raw=raw)["boundaries"][0]["s"] - 0.3) < 1e-12
    assert prep.prepare(None, raw=raw, vintage="latest")["boundaries"][0]["s"] == 0.9


def test_audit_malformed_records_stop():
    """Part A, defects 3 to 6; part C, defect 1."""
    day = LOCK + timedelta(days=30)

    def two(*vo):
        raw = base_raw()
        versions(raw, *vo)
        add_model(raw, "A", "m", day, 10, "1")
        add_model(raw, "A", "m", day, 20, "2")
        return prep.prepare(None, raw=raw)
    assert two(("1", 1), ("2", 2))["capability"][0]["suite_version"] == "2"
    assert two(("2", 2), ("1", 1))["capability"][0]["suite_version"] == "2"
    for vo in ((("1", 1), ("2", 2), ("1", 3)), (("1", 3), ("2", 2), ("1", 1)), (("1", 1), ("2", 1))):
        refused(lambda: two(*vo), "listed twice")
    refused(lambda: two(("1", 1), ("2", "b")), "not an integer")
    refused(lambda: two(("1", 1)), "no order")
    raw = base_raw()                                   # the second version's value is missing
    add_model(raw, "A", "m", day, 10, "1")
    add_model(raw, "A", "m", day, "", "2")
    refused(lambda: prep.prepare(None, raw=raw), "no order")
    for bad in ("20280410", "2028-4-10", "2028-02-30", "10.04.2028", "2028-04-10T00:00"):
        for col in ("release_date", "published_date", "designation_date", "announced_date"):
            raw = base_raw()
            add_model(raw, "A", "m", day, 10)
            raw["capability"][0][col] = bad
            refused(lambda: prep.prepare(None, raw=raw), col)
        for col in ("period_start", "period_end", "published_date"):
            raw = base_raw()
            add_series(raw, "x", "S", "A")
            raw["measurements"].append(dict(raw["measurements"][0], record_id="z", **{col: bad}))
            refused(lambda: prep.prepare(None, raw=raw), col)
    raw = base_raw(("A|x", "B"))
    refused(lambda: prep.prepare(None, raw=raw), "may not contain '|'")
    r = row("capability", record_id="e", index_value="1e308")
    refused(lambda: prep.capability_ln(r, "secondary", dict(secondary_points_per_doubling=0.01)), "not finite")
    for k in (-1, 0, float("nan")):
        refused(lambda: prep.capability_ln(r, "secondary", dict(secondary_points_per_doubling=k)), "positive and finite")


def test_audit_linking():
    """Part A, defects 1 and 2: the diagnostic never stops a link; only
    consecutive registered versions are linked."""
    for step in (0, 1e-16, 1e-12, 1e-10, 1e-9, 1e-7, 1e-3, 1):
        x = [1 + i * step for i in range(5)]
        res, ok, _ = prep.link_fit(x, [v + 1 for v in x])
        assert ok and abs(res["a"] - 1) < 1e-12
    rng = np.random.default_rng(5)                     # against an independent least-squares fit
    x, y = rng.normal(3, 1, 9), rng.normal(4, 1, 9)
    res = prep.link_fit(x, y)[0]
    fit = stats.linregress(x, y)
    h = stats.t.ppf(0.975, 7) * fit.stderr
    assert np.allclose([res["b"], res["b_lo"], res["b_hi"]], [fit.slope, fit.slope - h, fit.slope + h], rtol=1e-10)
    raw = base_raw()
    versions(raw, ("1", 1), ("2", 2), ("3", 3))
    for i in range(5):
        for v in ("1", "3"):
            add_model(raw, "A", "m%d" % i, LOCK + timedelta(days=30 + i), 10 + i, v)
    p = prep.prepare(None, raw=raw)
    assert [(k["old"], k["new"], k["decision"]) for k in p["linking"]] == [("1", "3", "separate chain")]
    assert "not consecutive" in p["linking"][0]["reason"]
    assert {o["suite_version"] for o in p["capability"]} == {"3"}         # what H1 and Q1 see is unchanged


def test_audit_log_and_manifest():
    """Part B, defects 2 and 3."""
    raw = base_raw()
    add_series(raw, "x", "S", "A")
    add_model(raw, "A", "m", LOCK + timedelta(days=30), 10)
    p = prep.prepare(None, raw=raw)
    inc = [e["record_id"] for e in p["log"] if e["decision"] == "include"]
    assert inc == ["A_m_1_", "x"] + ["x_%d" % b for b in range(1, 6)] and all(e["reason"] for e in p["log"])
    with tempfile.TemporaryDirectory() as t:
        for f in ("raw/a", "processed/b", "processed/nested/c"):
            (Path(t) / f).parent.mkdir(parents=True, exist_ok=True)
            prep.write_text(Path(t) / f, "1")
        cols = prep.COLUMNS["suite_versions"]                 # a row with more fields than the header
        prep.write_text(Path(t) / "x.csv", ",".join(cols) + "\n" + ",".join("1" for _ in range(len(cols) + 1)) + "\n")
        refused(lambda: prep.read_csv(Path(t) / "x.csv", "suite_versions"), "more fields")
        for again in (cols[0], " " + cols[0]):                  # audit of v0.9, part H, defect 6
            (Path(t) / "y.csv").write_text(",".join(cols + [again]) + "\n" + ",".join(["1"] * len(cols) + ["2"]) + "\n", encoding="utf-8")
            refused(lambda: prep.read_csv(Path(t) / "y.csv", "suite_versions"), "occurs twice")
        nested = "processed/nested/c", "processed/nested/MANIFEST.json"
        prep.write_text(Path(t) / nested[1], "1")             # only the manifest itself is left out (review of v0.9)
        for f in nested:
            files = prep.write_manifest(t)
            assert set(nested) <= set(files) and "processed/MANIFEST.json" not in files and prep.check_manifest(t)
            prep.write_text(Path(t) / f, "2")
            try:
                prep.check_manifest(t)
            except SystemExit:
                pass
            else:
                raise AssertionError("a changed nested file was accepted")


def test_audit_level_form_gate():
    """Part E, defect 1: the gate counts a developer's windows on all versions."""
    rng = np.random.default_rng(42)
    recs = []
    for d in "ABC":
        for w in range(1, 5):
            x, z, k = rng.normal(size=3)
            recs.append(dict(dev=d, unit=d, w=w, versions=["1" if w <= 2 else "2"],
                             r=math.exp(.5 * x + .3 * z + .2 * k), cbar=x, zbar=z, kbar=k))
    out = conf.level_form(recs)
    assert (out["n_developers"], out["n_units"], out["n_windows"], out["df"]) == (3, 6, 12, 3)
    assert np.allclose([out[k]["estimate"] for k in ("phi_minus_1", "lambda", "mu")], [.5, .3, .2])
    assert conf.level_form([r for r in recs if not (r["dev"] == "A" and r["w"] > 2)])["outcome"] == "not estimable"


def test_audit_report_contents():
    """Part E, defects 2 to 5 and 7; part D, same-day first observations."""
    empty = conf.report(conf.analyse([], []), "")
    assert "**12. Q1 with equal scale:** not identifiable" in empty
    cap, bnd = [], []
    rng = np.random.default_rng(1)
    for d in "ABC":
        for b in range(1, 6):
            z = 0.2 * b if d == "A" else 0.2 * b + rng.uniform(0, 0.1)       # A: the same dZ in every window
            bnd.append(dict(developer_id=d, boundary=b, s=1 - math.exp(-z), se_s=0.01,
                            ln_k=b + rng.uniform(0, 0.5), ln_h="", s_tag="I"))
        for i in range(24):
            t = 0.1 + i * 0.2
            cap.append(dict(developer_id=d, model_id="m%02d" % i, suite_version="1", unit_id=d + "|1", t=t,
                            release_date="%05.2f" % t, ln_c=t + 0.05 * t * t + rng.normal(0, .01),
                            ln_c_chain=t, frontier=1, eligible=1))
    cap += [dict(cap[0], model_id="s%d" % i, suite_version="2", t=3 + i / 10, ln_c=i) for i in range(2)]
    res = conf.analyse(cap, bnd)
    text = conf.report(res, "")
    eq = res["sensitivity"]["12_equal_scale_q1"]["q1"]
    assert eq["estimate"] is not None and conf.fmt_interval(eq) in text.split("**12. Q1 with equal scale:**")[1][:200]
    for w in res["sensitivity"]["5_per_developer"]["A"]["windows"]:
        assert "  - window %d: r = %.3f, ΔZ = %.3f, Δln K = %.3f" % (w["w"], w["r"], w["dz"], w["dk"]) in text
    assert "- A: 2 of 26 models dropped" in text
    line = next(x for x in text.split("\n") if x.startswith("- A: 2 of 26 models dropped"))
    without = res["q1"]["units"]["A"]["qualifies_without_version_rule"]
    assert line.endswith("qualifies without the rule: %s, with it: yes" % ("yes" if without else "no"))
    flat = [r for r in bnd if r["developer_id"] != "A"] + [
        dict(r, s=1 - math.exp(-0.2 * r["boundary"])) for r in bnd if r["developer_id"] == "A"]
    own = conf.per_developer_table(cap, flat, *conf.gate(conf.h1_windows(cap, flat)[0]))
    assert "collinear" in own["A"]["reason"]
    for names in ("ab", "ba"):                                      # the identifier no longer decides
        g = [dict(unit_id="A|1", release_date="1", t=1, eligible=1, model_id=names[0], ln_c_chain=0.0),
             dict(unit_id="A|1", release_date="1", t=1, eligible=1, model_id=names[1], ln_c_chain=3 * math.log(2)),
             dict(unit_id="A|1", release_date="2", t=2, eligible=1, model_id="c", ln_c_chain=4 * math.log(2) + 1e-9)]
        assert len(conf.generations(g)["A|1"]["crossings"]) == 1


def test_descriptive_report():
    """Section 4.1, on data whose speeds are known: 2 doublings a year on version 1, then
    1 and 3 in the two halves of version 2."""
    ln2, cap = math.log(2), []
    def add(dev, v, dates, level):  # noqa: E306
        for t, y in zip(dates, level):
            cap.append(dict(developer_id=dev, model_id="%s%.2f" % (dev, t), unit_id=dev + "|" + v, suite_version=v, t=t,
                            release_date="%.2f" % t, ln_c=y * ln2, ln_c_chain=y * ln2, frontier=1, eligible=1))
    a = [.25, .5, .75, 1.0]
    b = [2.25, 2.5, 2.75, 3.25, 3.5, 3.75]
    add("A", "1", a, [2 * t for t in a])
    add("A", "2", b, [7 + t for t in b[:3]] + [3 * t for t in b[3:]])
    cap.append(dict(cap[0], t=.6, ln_c=99, model_id="not frontier", frontier=0))
    cap.append(dict(cap[0], t=-.5, ln_c=99, model_id="before L"))
    cap.append(dict(cap[0], developer_id="B", t=.5, model_id="only one"))
    bnd = [dict(developer_id=d, boundary=1, s=s, se_s=.01, ln_k=1, ln_h=None) for d, s in (("A", .2), ("B", .4), ("C", None))]
    before = [dict(o) for o in cap]
    d = conf.descriptive(cap, bnd)
    assert cap == before
    v1, v2 = [v for v in d["versions"] if v["developer"] == "A"]
    assert (v1["models"], v1["years"], v2["models"], v2["years"]) == (4, .75, 6, 1.5)
    assert abs(v1["speed"] - 2) < 1e-9
    one, two = d["industry_versions"]
    assert (one["first"], one["last"], two["first"], two["last"]) == (.25, 1.0, 2.25, 3.75)     # B's only model tells no speed
    assert one["whole"]["models"] == 4 and one["whole"]["developers"] == 1 and abs(one["whole"]["speed"] - 2) < 1e-9
    assert abs(two["earlier"]["speed"] - 1) < 1e-9 and abs(two["later"]["speed"] - 3) < 1e-9 and two["later"]["models"] == 3
    # two developers with 2 and 4 doublings a year at the same dates: 3 together, whatever their levels
    pair = conf.industry_speed([[(t, 2 * t * ln2, "1") for t in a], [(t, (50 + 4 * t) * ln2, "1") for t in a]])
    assert abs(pair["speed"] - 3) < 1e-9 and (pair["models"], pair["developers"]) == (8, 2)
    two_models = conf.industry_speed([[(.1, 0, "v"), (.5, ln2, "v")]])                       # audit v0.9, part H, defect 3
    assert two_models["speed"] is None and two_models["models"] == 2
    assert conf.industry_speed([[(.1, 0, "v"), (.5, ln2, "v")], [(.1, 0, "v"), (.5, ln2, "v")]])["speed"] is not None
    text = [dict(o, boundary=str(o["boundary"]), s="" if o["s"] is None else repr(o["s"])) for o in bnd]
    assert conf.descriptive(cap, text) == d                                                  # as read from the CSV file (defect 2)
    years = d["years"]
    assert [y["each"]["n"] for y in years] == [1, 0, 1, 1, 0] and years[1]["industry"]["speed"] is None
    # a model released exactly one year after L belongs to year 2, as in H1; year 5 includes its end
    assert years[0]["industry"]["models"] == 3 and years[1]["industry"]["models"] == 0
    edge = [dict(cap[0], t=t, ln_c=t) for t in (4.0, 4.5, 5.0)]
    assert [y["industry"]["models"] for y in conf.descriptive(edge, [])["years"]] == [0, 0, 0, 0, 3]
    assert [round(years[k]["industry"]["speed"], 9) for k in (0, 2, 3)] == [2, 1, 3] and abs(years[3]["each"]["median"] - 3) < 1e-9
    r = d["developers"]["A"]
    assert r["models"] == 10 and r["months_between_releases"] == dict(n=9, median=3.0, lowest=3.0, highest=15.0)
    assert r["months_first_half"]["n"] == r["months_second_half"]["n"] == 4 and r["months_second_half"]["median"] == 3
    assert d["developers"]["B"]["months_between_releases"]["n"] == 0
    assert d["s"][0] == dict(boundary=1, n=2, median=(.2 + .4) / 2, lowest=.2, highest=.4) and d["s"][1]["n"] == 0
    res = conf.analyse(cap, bnd)
    assert res["q1"]["outcome"] == conf.NOT_ID                              # published without an answer
    text = conf.report(res, "")
    assert "| 4 | 3.00 | 3 (1) | 3.00 (3.00 to 3.00) | 1 |" in text and "| A | 2 | 6 | 1.50 |" in text
    assert "| 2 | 2.25 to 3.75 |" in text and "It tests nothing and answers neither question" in text
    assert "| 5 | — | 0 (0) | — | 0 |" in conf.report(conf.analyse([], []), "")


def test_outcome_path_checker_is_not_fooled():
    """Code audit of v0.9, part H, defect 1, and other ways to replace a deciding function."""
    import check_outcome_path as chk
    was = Path(conf.__file__).read_text(encoding="utf-8")
    ok = lambda now: not any(chk.compare(was, now, ("run_h1", "run_q1"))[k] for k in (1, 3, 4))  # noqa: E731
    assert ok(was) and ok(was + "\n# a comment\nNEW = 3\n\n\ndef unused():\n    return NEW\n")
    for line in ('globals().update(decide_q1=lambda *a: "contradicted")', 'decide_q1 = lambda *a: "contradicted"',
                 'def decide_q1(*a):\n    return "contradicted"', "from math import floor as decide_q1", "SESOI_Q1 = .2",
                 'X = globals().update(SESOI_Q1=.2)', "np.median = max", "if True:\n    SESOI_Q1 = .2",
                 'def f(x=globals().update(SESOI_Q1=.2)):\n    pass'):
        assert not ok(was + "\n" + line + "\n"), line


def test_q1_drift():
    """Review of v0.9, finding 2: the drift figure takes out an error of known size
    and finds the size at which the answer changes. It uses run_q1 itself."""
    ts = {"1": [.2, .7, 1.2, 1.7, 2.2], "2": [2.6, 3.1, 3.6, 4.1, 4.6]}
    def data(error, g=(.28, .3, .32)):  # noqa: E306
        out = []
        for d, gd in zip("ABC", g):
            for v, dates in ts.items():
                for t in dates:
                    u = (t - dates[0]) / 2.0
                    out.append(dict(developer_id=d, model_id="%s%.1f" % (d, t), unit_id=d + "|" + v, suite_version=v, t=t,
                                    release_date="%.2f" % t, ln_c=(3 if v == "2" else 1) * math.expm1(gd * (t - 2.5)) / gd + error(v, u),
                                    ln_c_chain=t, frontier=1, eligible=1))
        return out
    clean = data(lambda v, u: 0)
    true = conf.run_q1(clean)
    assert true["outcome"] == "supported"
    for name, shape in conf.Q1_DRIFT_SHAPES:
        for size in (.4, -.2):                      # an error added by hand, then taken out
            cap = data(lambda v, u: size * (3 if v == "2" else 1) * shape(u))
            speeds = conf.run_q1(cap)["version_speeds"]
            shares = [size * (3 if v == "2" else 1) / (speeds[v] * 2.0) for v in ("1", "2")]
            for v, share in zip(("1", "2"), shares):
                back = conf.q1_remove_drift(cap, share, shape)
                assert all(abs(a["ln_c"] - b["ln_c"]) < 1e-12 for a, b in zip(back, clean) if a["suite_version"] == v)
        assert conf.q1_remove_drift(clean, 0.0, shape) == clean
    before = [dict(o) for o in clean]
    dr = conf.q1_drift(clean, true)
    assert clean == before                           # the data are not changed
    assert [(r["shape"], r["direction"]) for r in dr["rows"]] == [
        (s, d) for s in ("steady", "speeding up") for d in ("overstates", "understates")]
    for r in dr["rows"]:
        shape, sign = dict(conf.Q1_DRIFT_SHAPES)[r["shape"]], 1 if r["direction"] == "overstates" else -1
        out = lambda share: conf.run_q1(conf.q1_remove_drift(clean, sign * share, shape))  # noqa: E731
        assert abs(out(.1)["estimate"] - r["estimate_at_10"]) < 1e-12
        if r["share"]:
            assert out(r["share"])["outcome"] == r["outcome"] != "supported" == out(r["share"] - .005)["outcome"]
        else:
            assert out(.5)["outcome"] == out(.25)["outcome"] == "supported"
    # taking out an error that speeds up lowers g; one that hides progress raises it
    assert dr["rows"][2]["share"] and dr["rows"][2]["estimate_at_10"] < true["estimate"] < dr["rows"][3]["estimate_at_10"]
    res = conf.analyse(clean, [])
    text = conf.report(res, "")
    assert res["q1"]["outcome_label"] == "supported, assuming no shared benchmark drift"
    assert res["q1"]["outcome"] == "supported" and "**supported, assuming no shared benchmark drift**" in text
    assert "| Answer then, assuming no other shared benchmark drift |" in text      # review of the final version, C1
    assert "| speeding up | overstates progress | %.1f%% |" % (100 * dr["rows"][2]["share"]) in text
    none = conf.report(conf.analyse([], []), "")
    assert "| Q1 (g ≥ 0.105) | **not identifiable** |" in none and "How much shared drift" not in none and "Q1's assumption" in none


def test_q1_returns_a_steady_acceleration_whatever_the_scales():
    """The meaning of the threshold (section 6.3): with error-free figures and the same
    yearly acceleration g throughout, Q1 gives g for every developer, although the
    versions have different levels and scales (known limit 3)."""
    scale = (1, 1.4, .7)
    for g in (.05, .105, .3):
        units = {"d%d" % d: [(k * .25 + .05 * d, 7 * (k // 7) + scale[k // 7] * (1 + d) * math.expm1(g * (k * .25 + .05 * d - 2.5)) / g,
                              "v%d" % (k // 7)) for k in range(19)] for d in range(4)}
        fits, _ = conf.q1_fits(units)
        assert all(abs(x - g) < 1e-4 for x, _ in fits.values()), (g, fits)


def test_audit_q1_span_and_known_limits():
    """Part D, defects 1 to 3. No two calendar days are exactly 0.75 study years
    apart: whole days in years of 365 and 366 days would have to add up to it.
    The other two are known limits of the Q1 fit, listed for the observer."""
    assert all((3 * n) % 4 for n in (365, 366, 365 * 366))
    assert 0 < conf.g_basis(np.array([2.5]))[0, 600] - 2.5 < 1e-8
    pts = lambda c: [(t, c * math.expm1(.2 * (t - 2.5)) / .2, "a") for t in (.5, 1, 2, 3, 4, 5)]  # noqa: E731
    for c in (1e-6, 1, 1e6, 1e100):
        assert abs(conf.q1_fit(pts(c))[0] - 0.2) < 1e-5


def index_raw(g=.3, devs=("X", "Y", "Z"), c=0.0):
    """A list of its own, steady yearly acceleration g in index points, copies every six months.
    c: a true bend of the index (share of the slope per doubling), reference 150, 5 points a doubling."""
    raw = base_raw(("A",))
    raw["index_developers"] = [row("index_developers", developer_id=d, name=d) for d in devs]
    value = {}
    for d, dev in enumerate(devs):
        for j in range(18):
            day = LOCK + timedelta(days=20 + 100 * j + 7 * d)
            t = prep.study_time(day, B) - 2.5
            x = 2 * math.expm1(g * t) / g + d + .1 * math.sin(3 * j + d)        # doublings
            value[dev, "m%d" % j] = (day, 150 + 5 * (math.expm1(c * x) / c if c else x))
            add_model(raw, dev, "m%d" % j, day, "", series="secondary", index_value=value[dev, "m%d" % j][1] + 1.5,
                      version="method 1" if j < 9 else "method 2")
            seen = next((d for d in (prep.add_months(LOCK, m) for m in range(6, 67, 6)) if day + timedelta(days=2) <= d), None)
            if seen:                                                            # the value of the saved copies: a new record (SCHEMA.md 2.3)
                add_model(raw, dev, "m%d" % j, day, "", series="secondary", index_value=value[dev, "m%d" % j][1], published=seen,
                          version="method 1" if j < 9 else "method 2")
    raw["suite_versions"] = [row("suite_versions", series="secondary", suite_version="method %d" % i, order=i) for i in (1, 2)]
    raw["index_editions"] = [row("index_editions", edition_date=(prep.add_months(LOCK, m)).isoformat(), developer_id=d, model_id=k, index_value=v)
                             for m in range(6, 67, 6) for (d, k), (day, v) in value.items() if day + timedelta(days=2) <= prep.add_months(LOCK, m)]
    raw["study"]["secondary_bend"] = dict(index_low=140.0, index_high=160.0, reference=150.0, slope=5.0, change_low=-.001, change=0.0, change_high=.001)
    return raw


def test_index_uses_its_own_list_and_one_edition():
    raw = index_raw()
    x = conf.index_analysis(raw)
    assert x["applies"] and x["edition"] == prep.add_months(LOCK, 66).isoformat() and x["developers"] == 3 and not x["left_out"]
    assert x["q1"]["n_units"] == 3 and x["q1"]["outcome"] == "supported" and abs(x["q1"]["estimate"] - .3) < .05
    assert x["q1"]["units"]["X"]["n_versions"] == 1                          # a method change starts no new version
    assert abs(x["moved"]["median"] - 1.5) < 1e-9                            # first-published values were 1.5 points higher
    speed = x["descriptive"]["years"][2]["industry"]["speed"]
    assert 8 < speed < 12                                                    # index points a year: 2 doublings of 5 points in the middle year
    # the registered analysis does not see any of it
    p = prep.prepare(None, raw=raw)
    assert p["capability"] == [] and prep.prepare(None, raw=raw, series="secondary")["capability"] == []
    res = conf.analyse(p["capability"], p["boundaries"], raw=raw)
    assert res["q1"]["outcome"] == res["h1"]["outcome"] == conf.NOT_ID and res["index"]["q1"]["outcome"] == "supported"
    text = conf.report(res, "")
    assert "| One edition | above the threshold on the index's scale, assuming no shared benchmark drift | yes |" in text
    part = text[text.index("## Epoch's index"):text.index("## Generations")]
    assert "supported" not in part and "contradicted" not in part and "It is not a result of Q1" in part and "Industry, index points per year" in text
    # the rules on designation and dates still hold: not designated, or known before L, is left out
    n = x["q1"]["units"]["X"]["n_models"]
    for r in raw["capability"]:
        if r["developer_id"] == "X" and r["model_id"] == "m3":
            r["designated_frontier"] = "0"
        if r["developer_id"] == "X" and r["model_id"] == "m4":
            r["announced_date"] = LOCK.isoformat()
    assert conf.index_analysis(raw)["q1"]["units"]["X"]["n_models"] == n - 2
    # read from files, the same result as in memory
    raw = index_raw()
    with tempfile.TemporaryDirectory() as tmp:
        (Path(tmp) / "raw").mkdir()
        (Path(tmp) / "raw" / "study.json").write_text(json.dumps(raw["study"]), encoding="utf-8")
        for kind in prep.COLUMNS:
            prep.write_csv(Path(tmp) / "raw" / prep.RAW_FILES[kind], prep.COLUMNS[kind], raw[kind])
        disk = conf.analyse([], [], data_dir=tmp)["index"]
    assert disk["q1"]["estimate"] == conf.index_analysis(raw)["q1"]["estimate"] and disk["bend"]["holds"]
    # without the files, nothing is computed
    empty = conf.index_analysis(base_raw())
    assert not empty["applies"] and "Not computed" in "\n".join(conf.report_index(empty))


def test_index_first_values_survive_a_method_change():
    """When every model is scored again by a new method, the registered secondary analysis
    puts all of them on the newest method (one observation per model, section 3.1). The
    comparison of section 4.2 must use each model's very first value instead."""
    raw = index_raw()
    # scored again the day after the copy of month 30, and changed back to the copies' value by the copy of month 36
    again, back = prep.add_months(LOCK, 30) + timedelta(days=1), prep.add_months(LOCK, 36)
    old = {(r["developer_id"], r["model_id"]): r for r in raw["capability"] if r["suite_version"] == "method 1"}      # the newest record of each
    for r in old.values():
        for day, more in ((again, 40), (back, 0)):
            raw["capability"].append(dict(r, record_id="%s_again_%s" % (r["record_id"], day), suite_version="method 2",
                                          published_date=day.isoformat(), index_value=repr(float(r["index_value"]) + more)))
    own = dict(raw, developers=raw["index_developers"])
    assert {o["suite_version"] for o in prep.prepare(None, raw=own, series="secondary")["capability"]} == {"method 2"}
    x, plain = conf.index_analysis(raw), conf.index_analysis(index_raw())
    assert x["moved"] == plain["moved"] and abs(x["moved"]["highest"] - 1.5) < 1e-9
    assert x["q1_first_published"]["units"]["X"]["n_versions"] == 2
    assert x["q1_first_published"]["estimate"] == plain["q1_first_published"]["estimate"] is not None


def test_index_edition_rule():
    month = lambda m: prep.add_months(LOCK, m).isoformat()  # noqa: E731
    pick = lambda raw: prep.prepare_index(raw)  # noqa: E731
    raw = index_raw()
    full = raw["index_editions"]
    late = [dict(r, edition_date=prep.add_months(LOCK, 67).isoformat(), index_value="999") for r in full if r["edition_date"] == month(66)]
    raw["index_editions"] = full + late
    assert pick(raw)["edition"] == month(66)                                 # a copy after L + 66 months does not count
    last = [r for r in full if r["edition_date"] == month(66)]               # 54 frontier models
    for keep, want in ((44, 66), (43, 60)):                                  # 80% of 54 is 43.2
        raw["index_editions"] = [r for r in full if r["edition_date"] != month(66)] + last[:keep]
        got = pick(raw)
        assert got["edition"] == month(want) and len(got["left_out"]) == (54 - keep if want == 66 else 0), (keep, got["edition"], got["left_out"])
    assert pick(raw)["passed_over"] == [month(66)]
    for stop, ok in ((36, True), (30, False)):                               # the index ends early
        raw["index_editions"] = [r for r in full if r["edition_date"] <= month(stop)]
        got = pick(raw)
        assert got["edition"] == month(stop) and bool(got["capability"]) == ok
        assert all(o["t"] <= stop / 12 for o in got["capability"])
    early = conf.index_analysis(raw)
    assert "before L + 36 months" in early["reason"] and not any("q1" in k for k in early)     # nothing is computed (review C2)
    raw["index_editions"] = full + [dict(last[0])]
    refused(lambda: pick(raw), "twice")
    raw["index_editions"] = full + [dict(last[0], edition_date=LOCK.isoformat())]
    refused(lambda: pick(raw), "before its first figure")
    raw["index_editions"] = full + [dict(last[0], model_id="other", index_value="nan")]
    refused(lambda: pick(raw), "finite")
    # a model whose record is missing or lacks its release date could not count for the 80% (check of the fixes, S5)
    raw["index_editions"] = full + [dict(last[0], model_id="other")]
    refused(lambda: pick(raw), "no complete record in capability.csv (release date, publication date, value) for X other")
    raw["index_editions"] = full + [dict(last[0], model_id="other", edition_date=month(67))]        # a copy that does not count
    assert pick(raw)["edition"] == month(66)
    raw["index_editions"] = full
    mine = [r for r in raw["capability"] if r["model_id"] == last[0]["model_id"] and r["developer_id"] == last[0]["developer_id"]]
    for c in ("release_date", "index_value", "published_date"):
        kept = [r[c] for r in mine]
        for r in mine:
            r[c] = ""
        refused(lambda: pick(raw), "no complete record")
        for r, k in zip(mine, kept):
            r[c] = k
    assert pick(raw)["edition"] == month(66)


def test_index_copy_agrees_with_the_records():
    """GPT-6.2 check of the freeze, F2: a copy with 20 and a record with 10 passed."""
    raw = base_raw()
    raw["index_developers"] = [row("index_developers", developer_id="X", name="X")]
    copy = lambda m, v: row("index_editions", edition_date=prep.add_months(LOCK, m), developer_id="X", model_id="m", index_value=v)  # noqa: E731
    add = lambda m, v, **kw: add_model(raw, "X", "m", LOCK + timedelta(days=20), "", series="secondary", index_value=v,  # noqa: E731
                                       published=prep.add_months(LOCK, m), **kw)
    add(3, 10)
    raw["index_editions"] = [copy(36, 20)]
    refused(lambda: prep.prepare_index(raw), "does not have this value")
    raw["index_editions"] = [copy(36, "10.0")]                                  # the same number written otherwise
    assert prep.prepare_index(raw)["edition"] == prep.add_months(LOCK, 36).isoformat()
    add(36, 20)                                                                 # the change has its record: old copies keep the old value
    raw["index_editions"] = [copy(30, 10), copy(36, 20), copy(48, 20)]
    assert prep.prepare_index(raw)["edition"] == prep.add_months(LOCK, 48).isoformat()
    raw["index_editions"][2] = copy(48, 10)                                     # back to the old value without a record
    refused(lambda: prep.prepare_index(raw), "does not have this value")
    raw["index_editions"][2] = copy(67, 99)                                     # a copy that does not count
    assert prep.prepare_index(raw)["edition"] == prep.add_months(LOCK, 36).isoformat()
    raw["index_editions"] = [copy(36, 20)]                                      # two methods on one day: either value
    add(36, 21, version="new method")
    raw["suite_versions"] = [row("suite_versions", series="secondary", suite_version=v, order=i) for i, v in enumerate(("1", "new method"))]
    assert prep.prepare_index(raw)["copies"] == 1
    for r in raw["capability"][1:]:                                             # a first record without a value, the values only later
        r["published_date"] = prep.add_months(LOCK, 40).isoformat()
    raw["capability"][0]["index_value"] = ""
    refused(lambda: prep.prepare_index(raw), "(none) does not have this value")


def test_index_bend():
    import calibrate_secondary as cal
    # straightening undoes the bend that was put in
    for c in (-.03, .05):
        raw = index_raw(g=.2, c=c)
        cap = prep.prepare_index(raw)["capability"]
        bend = dict(reference=150.0, slope=5.0)
        flat = prep.prepare_index(index_raw(g=.2))["capability"]
        got = conf.straighten(cap, bend, c)
        assert all(abs(a["ln_c"] / math.log(2) - (b["ln_c"] / math.log(2) - 150) / 5) < 1e-8 for a, b in zip(got, flat))
    # steady growth of 2 doublings a year on a scale whose slope grows 10% per doubling looks like g = 0.2
    raw = index_raw(g=1e-6, c=.1)
    raw["study"]["secondary_bend"].update(change_low=0.0, change_high=.1)
    x = conf.index_analysis(raw)
    assert x["q1"]["outcome"] == "supported" and abs(x["q1"]["estimate"] - .2) < .02
    assert not x["bend"]["holds"] and abs(x["bend"]["ends"][1]["estimate"]) < .02 and x["bend"]["ends"][1]["outcome"] == "contradicted"
    assert "| at or below" not in conf.report_index(x)[0] and "the scale alone could change this answer" in "\n".join(conf.report_index(x))
    seen = [v / math.log(2) for v in (o["ln_c"] for o in prep.prepare_index(raw)["capability"])]
    assert (x["bend"]["above"], x["bend"]["below"]) == (sum(v > 160 for v in seen), sum(v < 140 for v in seen)) and x["bend"]["above"] > 0
    raw["study"]["secondary_bend"].update(change_low=-1.0)                   # a figure such a scale cannot show
    x = conf.index_analysis(raw)
    assert x["bend"]["ends"][0]["outcome"] == "not possible" and not x["bend"]["holds"] and conf.report_index(x)
    del raw["study"]["secondary_bend"]
    x = conf.index_analysis(raw)
    assert not x["bend"]["applies"] and "not known: the bend was not measured" in "\n".join(conf.report_index(x))
    # a figure too large to straighten is "not possible", not infinite (review C1)
    huge = dict(ln_c=1e308, frontier=1, eligible=1, t=1)
    assert conf.straighten([huge], dict(reference=150, slope=1e-300), .1) is None and conf.straighten([huge], dict(reference=150, slope=1e-300), 0) is None
    # the bend measured at the lock: exact on error-free data, an interval around it otherwise
    h = 2.0 ** np.arange(12)
    d = np.arange(12) - 5.5
    b = cal.bend(140 + 5 * d + .25 * d * d, h)
    assert (b["index_low"], b["index_high"]) == (min(140 + 5 * d + .25 * d * d), max(140 + 5 * d + .25 * d * d))
    assert abs(b["reference"] - 140) < 1e-9 and abs(b["slope"] - 5) < 1e-9 and abs(b["change"] - .1) < 1e-9
    assert abs(b["change_low"] - .1) < 1e-6 and abs(b["change_high"] - .1) < 1e-6
    b = cal.bend(140 + 5 * d + np.random.default_rng(2).normal(0, 1, 12), h)
    assert b["change_low"] < b["change"] < b["change_high"] and cal.bend(d[:9], h[:9]) is None


METR_SAYS = "METR's words, https://example.org/method, 2026-12-29"


def test_without_combined_suites():
    """Sensitivity analysis 13: the marked versions are left out, a model then falls back to
    its figure on an older version, and what the left-out records say about dates still counts."""
    raw = base_raw(("A", "B", "C"))
    for d, dev in enumerate(("A", "B", "C")):
        for j in range(18):
            day = LOCK + timedelta(days=20 + 95 * j + d)
            x = math.exp(.7 * prep.study_time(day, B) * 2 + .2 * math.sin(j + d))
            if j < 12:
                add_model(raw, dev, "m%d" % j, day, x, version="old")
            if j > 9:
                add_model(raw, dev, "m%d" % j, day, 50 * x * (1 + j % 3), version="both")
    raw["suite_versions"] = [row("suite_versions", series="primary", suite_version=v, order=i, combined=c, notes=METR_SAYS) for i, (v, c) in enumerate((("old", "0"), ("both", "1")))]
    raw["capability"].append(dict(raw["capability"][0], record_id="known", suite_version="both", published_date=LOCK.isoformat(), horizon_minutes="5",
                                  designation_date=raw["capability"][0]["designation_date"]))
    raw["capability"][0]["designation_date"] = raw["capability"][-1]["designation_date"] = LOCK.isoformat()
    p = prep.prepare(None, raw=raw)
    alt = prep.prepare(None, raw=prep.without_versions(raw, ("both",)))
    assert {o["suite_version"] for o in p["capability"]} == {"old", "both"} and {o["suite_version"] for o in alt["capability"]} == {"old"}
    assert len(alt["capability"]) == 36                                     # m10 and m11 fall back to the old version
    assert not next(o for o in alt["capability"] if (o["developer_id"], o["model_id"]) == ("A", "m0"))["eligible"]
    res = conf.analyse(p["capability"], p["boundaries"], raw=raw)
    s = res["sensitivity"]["13_without_combined_suites"]
    assert s["versions"] == ["both"] and s["q1"] == conf.run_q1(alt["capability"]) and s["q1"]["estimate"] != res["q1"]["estimate"]
    text = conf.report(res, "")
    assert "| 13_without_combined_suites |" in text and text.index("## Primary results") < text.index("**Warning: very uncertain figures") < text.index("## Sensitivity")
    # the figures counted by hand: j from 10 on is on "both"; the windows of H1's regression are given here
    t = [prep.study_time(LOCK + timedelta(days=20 + 95 * j + d), B) for d in range(3) for j in range(10, 18)]
    want = sum(0 < x <= 5 for x in t)
    assert s["used"] == dict(study=want, h1=0, q1=want) and "%d are in H1's estimate and %d in Q1's" % (0, want) in text
    assert conf.combined_use(p["capability"], [dict(dev="A", w=3)], ["both"])["h1"] == sum(3 <= x < 4 for x in t[:8]) > 0
    raw["suite_versions"][1]["combined"] = "0"                              # nothing marked: the primary analysis, and no warning
    res = conf.analyse(p["capability"], p["boundaries"], raw=raw)
    s = res["sensitivity"]["13_without_combined_suites"]
    assert s["versions"] == [] and s["q1"]["estimate"] == res["q1"]["estimate"] and "**Warning: very uncertain figures" not in conf.report(res, "")
    assert s["h1"] == res["h1"]
    for bad in ("yes", ""):                                                 # an empty mark used to silence the warning (check of the fixes, D2)
        raw["suite_versions"][1]["combined"] = bad
        refused(lambda: prep.combined_versions(raw), "0 or 1")
    raw["suite_versions"][1]["combined"] = "1"                              # words, a full link and a date (check of the freeze, F1)
    for bad in ("combined, says METR, 2026-12-29", "https://", "words, https://, 2026-12-29", "words, https://example.org/a",
                "words, https://example.org/2026-12-29"):
        raw["suite_versions"][1]["notes"] = bad
        refused(lambda: prep.combined_versions(raw), "their link and the date")
    raw["suite_versions"][1]["notes"] = "words, https://example.org/a, 2026-13-29"
    refused(lambda: prep.combined_versions(raw), "not a calendar date")
    for good in (METR_SAYS, "2026-12-29: words (https://example.org)"):
        raw["suite_versions"][1]["notes"] = good
        assert prep.combined_versions(raw) == ["both"]
    raw["suite_versions"] = []
    refused(lambda: prep.combined_versions(raw), "no row for the primary versions ['both', 'old']")


def test_combined_figure_recorded_but_not_used():
    """The warning used to say that such figures were used although none was (check of the fixes, D3)."""
    raw = base_raw(("A",))
    add_model(raw, "A", "m", LOCK - timedelta(days=1), 10, version="both")
    raw["suite_versions"] = [row("suite_versions", series="primary", suite_version="both", order=1, combined=1, notes=METR_SAYS)]
    p = prep.prepare(None, raw=raw)
    res = conf.analyse(p["capability"], p["boundaries"], raw=raw)
    text = conf.report(res, "")
    assert res["sensitivity"]["13_without_combined_suites"]["used"] == dict(study=0, h1=0, q1=0)
    assert "**Warning: very uncertain" not in text and "0 are in H1's estimate and 0 in Q1's" in text and "Without these figures" in text
    # figures after L that Q1 could fit, but with one developer there is no estimate that uses them
    for j in range(8):
        add_model(raw, "A", "k%d" % j, LOCK + timedelta(days=150 + 90 * j), 10 * 2 ** j, version="both")
    p = prep.prepare(None, raw=raw)
    res = conf.analyse(p["capability"], p["boundaries"], raw=raw)
    text = conf.report(res, "")
    assert res["q1"]["estimate"] is None and res["sensitivity"]["13_without_combined_suites"]["used"] == dict(study=8, h1=0, q1=0)
    assert "**Warning: very uncertain" not in text and "8 frontier figures in the study period, but 0 are in H1's estimate and 0 in Q1's" in text


def test_without_combined_suites_when_little_is_left():
    """All figures, or all of one developer, are on combined suites: a reason, not an error."""
    for only in ("ABC", "A"):
        raw = base_raw(("A", "B", "C"))
        for d, dev in enumerate("ABC"):
            for j in range(12):
                day = LOCK + timedelta(days=20 + 95 * j + d)
                add_model(raw, dev, "m%d" % j, day, math.exp(1.4 * prep.study_time(day, B) + .2 * math.sin(j + d)), version="both" if dev in only else "old")
        raw["suite_versions"] = [row("suite_versions", series="primary", suite_version=v, order=i, combined=i, notes=METR_SAYS) for i, v in enumerate(("old", "both"))]
        p = prep.prepare(None, raw=raw)
        res = conf.analyse(p["capability"], p["boundaries"], raw=raw)
        s = res["sensitivity"]["13_without_combined_suites"]
        assert s["h1"]["outcome"] == s["q1"]["outcome"] == conf.NOT_ID and "fewer than 3" in s["q1"]["reason"]
        assert "Q1 not identifiable" in conf.report(res, "")
    assert conf.index_label("inconclusive").endswith(conf.Q1_ASSUMPTION) and conf.index_label(conf.NOT_ID) == conf.NOT_ID


def test_malformed_index_file_stops_before_the_freeze():
    """GPT-6.2 review of 2026-12-29: such a file used to stop the analysis after the freeze."""
    raw = index_raw()
    with tempfile.TemporaryDirectory() as tmp:
        (Path(tmp) / "raw").mkdir()
        (Path(tmp) / "raw" / "study.json").write_text(json.dumps(raw["study"]), encoding="utf-8")
        old = sys.argv
        for bad in (False, True):
            if bad:
                raw["index_editions"].append(dict(raw["index_editions"][0], model_id="x", index_value="many"))
            for kind in prep.COLUMNS:
                prep.write_csv(Path(tmp) / "raw" / prep.RAW_FILES[kind], prep.COLUMNS[kind], raw[kind])
            sys.argv = ["prepare.py", "--data", tmp, "--freeze"]
            try:
                if bad:
                    refused(prep.main, "not a number")
                else:
                    prep.main()
                    assert {"raw/index_editions.csv", "raw/index_developers.csv"} <= set(prep.check_manifest(tmp))
                    (Path(tmp) / "processed" / "MANIFEST.json").unlink()
            finally:
                sys.argv = old
        assert not (Path(tmp) / "processed" / "MANIFEST.json").exists()


def test_bend_record_is_checked():
    good = index_raw()["study"]["secondary_bend"]
    assert prep.index_bend({}) is None and prep.index_bend(dict(secondary_bend=good)) == good
    for change, words in ((dict(slope=0), "positive"), (dict(slope=-5.0), "positive"), (dict(slope="5"), "finite numbers"), (dict(slope=None), "finite numbers"),
                          (dict(slope=True), "finite numbers"), (dict(reference=math.nan), "finite numbers"), (dict(change_high=math.inf), "finite numbers"),
                          (dict(change_low=.5), "order"), (dict(index_low=170.0), "order")):
        refused(lambda: prep.index_bend(dict(secondary_bend=dict(good, **change))), words)
    for bad in (None, {}, [], 5, {k: v for k, v in good.items() if k != "index_low"}):
        refused(lambda: prep.index_bend(dict(secondary_bend=bad)), "finite numbers")


def test_one_figure_per_model_and_publication():
    """Section 3.1: of two figures published together, the record's name used to choose."""
    raw = base_raw(("A",))
    day = LOCK + timedelta(days=100)
    for minutes, rid in ((678, "x"), (4260, "a")):
        add_model(raw, "A", "m", day, minutes)
        raw["capability"][-1]["record_id"] = rid
    chosen = lambda: [o["record_id"] for o in prep.prepare(None, raw=raw)["capability"]]  # noqa: E731
    assert chosen() == ["a"]                      # the defect: the name decides, not the publisher
    try:
        prep.one_figure(raw)
        raise AssertionError("two figures accepted")
    except prep.SchemaError as e:
        assert "x and a" in str(e)
    raw["capability"][1].update(published_date=(day + timedelta(days=30)).isoformat())
    prep.one_figure(raw)                          # a later correction is a new record
    assert chosen() == ["x"]
    raw["capability"][1].update(published_date=raw["capability"][0]["published_date"], suite_version="2")
    prep.one_figure(raw)                          # the same day on another version
    for change in (dict(published_date=""), dict(developer_id="unlisted")):   # records that the rules only leave out
        for r in raw["capability"]:
            r.update(dict(suite_version="1"), **change)
        prep.one_figure(raw)


def test_one_figure_for_developers_only_on_the_index_list():
    """Review of the final version, B4: such a pair passed, and the data were frozen."""
    raw = index_raw(devs=("X",))
    prep.one_figure(raw)
    twin = dict(raw["capability"][0], record_id="twin", index_value=str(float(raw["capability"][0]["index_value"]) + 10))
    raw["capability"].append(twin)
    with tempfile.TemporaryDirectory() as tmp:
        (Path(tmp) / "raw").mkdir()
        for kind in prep.COLUMNS:
            prep.write_csv(Path(tmp) / "raw" / prep.RAW_FILES[kind], prep.COLUMNS[kind], raw[kind])
        (Path(tmp) / "raw" / "study.json").write_text(json.dumps(raw["study"]), encoding="utf-8")
        r = subprocess.run([sys.executable, "-B", str(ROOT / "03-data/scripts/prepare.py"), "--data", tmp, "--freeze"],
                           capture_output=True, text=True, encoding="utf-8")
        assert r.returncode != 0 and "two figures" in r.stderr and not (Path(tmp) / "processed" / "MANIFEST.json").exists(), r.stderr


def test_two_measurements_of_one_day_stop():
    """Observer, "Approve all eight", 7: of two S, K or H figures of one day the record's name used to decide."""
    for q, other_start, stops in (("S", False, True), ("K", False, True), ("K", True, False), ("H", True, True)):
        raw = base_raw(("A",))
        add_series(raw, "x", q, "A")
        prep.one_measurement(raw)
        twin = dict(raw["measurements"][0], record_id="a_twin", value="0.9")
        if other_start:                           # another period for K; H is a count on the last day
            twin["period_start"] = "2020-01-01"
        raw["measurements"].append(twin)
        if stops:
            refused(lambda: prep.one_measurement(raw), "two figures for the same series")
        else:
            prep.one_measurement(raw)
        twin["published_date"] = (prep.parse_date(twin["published_date"]) + timedelta(days=9)).isoformat()
        prep.one_measurement(raw)                 # a later correction is a new record
        twin["published_date"] = ""
        prep.one_measurement(raw)                 # left out and logged


def test_starting_points_from_before_the_lock():
    """Section 4, observer, "Approve all eight", 6: generations start at the highest saved figure; H1 and Q1 do not use it."""
    raw = base_raw(("A",))
    for j, minutes in enumerate((100, 210, 420)):
        add_model(raw, "A", "m%d" % j, LOCK + timedelta(days=100 * (j + 1)), minutes)
    raw["suite_versions"] = [row("suite_versions", series="primary", suite_version=v, order=i, combined=0) for i, v in enumerate(("0", "1"))]
    old = lambda model, minutes, version="1", **kw: row("before_lock", **dict(dict(developer_id="A", model_id=model,  # noqa: E731
                                                       suite_version=version, release_date="2020-01-01", horizon_minutes=minutes), **kw))
    out = prep.prepare(None, raw=raw)
    cap, bnd = out["capability"], out["boundaries"]
    plain = conf.analyse(cap, bnd, raw=raw)
    assert plain["generations"]["A|1"]["counted_from"] == "first observation after L" and len(plain["generations"]["A|1"]["crossings"]) == 2
    raw["before_lock"] = [old("p", 25), old("q", 50), old("r", 9999, "0")]      # version 0 has no later figure: not comparable, not used
    prep.before_lock(raw)
    res = conf.analyse(cap, bnd, raw=raw)
    g = res["generations"]["A|1"]                                    # from 50: 100, 200 and 400 are passed by 100, 210 and 420
    assert g["counted_from"] == "frontier value at L" and [c["generation"] for c in g["crossings"]] == [1, 2, 3]
    assert {k: v for k, v in res.items() if k != "generations"} == {k: v for k, v in plain.items() if k != "generations"}
    # on a linked chain the version's offset is added
    linked = [dict(o, ln_c_chain=o["ln_c"] + math.log(2)) for o in cap]
    assert len(conf.generations(linked, prep.before_lock(raw))["A|1"]["crossings"]) == 3
    # a record of the same model and version, revised after L, does not replace the saved figure
    later = [dict(cap[0], model_id="q", t=-1.0, eligible=0, ln_c=math.log(400), ln_c_chain=math.log(400))]
    assert conf.generations(cap + later, prep.before_lock(raw)) == {"A|1": g}
    good = raw["before_lock"]
    for bad, words in ((old("q", 60), "two figures"), (old("s", 0), "positive"), (old("s", "nan"), "positive"), (old("s", 5, developer_id="Z"), "not listed"),
                       (old("s", 5, "2"), "no row for this version"), (old("s", 5, release_date=LOCK.isoformat()), "before L")):
        raw["before_lock"] = good + [bad]
        refused(lambda: prep.before_lock(raw), words)


def test_lock_files():
    """The program of the lock day (LOCK_DAY.md): window, joint and renamed developers, names it does not know."""
    import lock_files as lf
    decided, lf.VERSION_UNKNOWN = lf.VERSION_UNKNOWN, {}       # first without the critic's decision, so that TEXT_FIGURES is used
    pairs = lf.PAIRS
    assert pairs["o1_inspect"] is None and pairs["gemini_3_1_pro"] is None and pairs["gpt_4"] is None
    assert sum(v is not None for v in pairs.values()) == 16
    lf.PAIRS = dict(pairs, gemini_3_1_pro="Gemini 3.1 Pro")             # and with one more pair, to have two
    lock = date(2027, 1, 5)
    assert [lf.in_window(date(*d), lock) for d in ((2026, 1, 4), (2026, 1, 5), (2027, 1, 4), (2027, 1, 5))] == [False, True, True, False]
    assert lf.in_window(date(2027, 2, 28), date(2028, 2, 29)) and lf.org_of_epoch("Mistral AI,Nvidia") == "Mistral AI"
    eci = [dict(Model=m, eci=v, date=d, Organization=o) for m, v, d, o in (
        ("GPT-5.6 Sol", "160", "2026-07-09", "OpenAI"), ("Gemini 3.1 Pro", "155", "2026-02-19", "Google DeepMind"),
        ("Small", "120", "2026-08-01", "Google"), ("Joint", "130", "2026-05-01", "Mistral AI,Nvidia"),
        ("Old", "100", "2026-01-04", "Yi"), ("Empty", "", "2026-05-01", "Tencent"))]      # "Yi" has no entry, and no model in the window
    entry = lambda d, h: dict(release_date=d, metrics=dict(p50_horizon_length=dict(estimate=h)))  # noqa: E731
    metr = {"gemini_3_1_pro": entry("2026-02-19", 384.0), "gpt_5_3_codex": entry("2026-02-05", 349.0)}

    def build(rows, m, **other):
        """With a list of public days that agrees with the files, except for `other`: model -> public day."""
        days = [("metr", k, d) for k, d in dict(lf.POOLED, **{k: v["release_date"] for k, v in m.items()}).items()]
        days += [("epoch", r["Model"], r["date"]) for r in rows]
        return lf.build(lock, rows, m, lf.read_dates([dict(file=f, model=k, publisher_date=d, public_date=other.get(k, d),
                                                          source_url="https://x.org", notes="") for f, k, d in days]))

    def stops(words, f):
        try:
            f()
        except SystemExit as e:
            assert words in str(e), e
        else:
            raise AssertionError("accepted: " + words)

    cohort, index, overlap, left_out, before = build(eci, metr)
    full = before
    before, pooled = [r for r in full if r["suite_version"] == lf.SUITE], [r for r in full if r["suite_version"] == lf.POOLED_SUITE]
    assert sorted(r["model_id"] for r in pooled) == sorted(lf.POOLED) and not any(r["horizon_minutes"] for r in pooled) and before + pooled == full
    stops_raw = dict(developers=cohort, suite_versions=[], study=dict(lock_date="2027-01-05"))
    assert len(prep.before_lock(dict(stops_raw, before_lock=[dict(r, horizon_minutes=r["horizon_minutes"] or "9") for r in full]))) == 3 + 15
    try:
        prep.before_lock(dict(stops_raw, before_lock=full))               # a horizon that was not entered stops prepare.py
    except prep.SchemaError as e:
        assert "Time Horizon 1.1 and 2" in str(e)
    else:
        raise AssertionError("accepted an empty horizon")
    assert [(r["developer_id"], r["model_id"], float(r["horizon_minutes"])) for r in before] == [
        ("openai", "gpt_5_3_codex", 349.0), ("google-deepmind", "gemini_3_1_pro", 384.0), ("openai", "gpt_5_6_sol", 678.0)]
    assert set(before[0]) == set(prep.COLUMNS["before_lock"])
    assert [(r["name"], r["basis_date"]) for r in cohort] == [("Anthropic", "2026-09-22"), ("Google DeepMind", "2026-02-19"), ("OpenAI", "2026-09-03")]    # pooled horizons count for the list
    assert [(r["name"], r["basis_date"]) for r in index] == [("Google DeepMind", "2026-08-01"), ("Mistral AI", "2026-05-01"), ("OpenAI", "2026-07-09")]
    assert [(r["model_id"], r["eci"], float(r["horizon_minutes"])) for r in overlap] == [("gemini_3_1_pro", "155", 384.0), ("gpt_5_6_sol", "160", 678.0)]
    assert left_out == ["Empty"]
    # not public (section 3.1): changes nothing, even as the newest model with the highest figure
    mythos = dict(metr, claude_mythos_preview_early_inspect=entry("2026-12-01", 9999.0))
    assert build(eci, mythos) == (cohort, index, overlap, left_out, full)
    assert set(lf.NOT_PUBLIC) == {"claude_mythos_preview_early_inspect"} <= set(lf.PAIRS) and not set(lf.NOT_PUBLIC) & set(lf.POOLED)
    public = build(eci, dict(metr, gpt_5_1_codex_max_inspect=entry("2025-11-19", 160.0)))
    assert "gpt_5_1_codex_max_inspect" in [r["model_id"] for r in public[4]]       # a public model does count
    more = lambda v, org: eci + [dict(Model="X", eci=v, date="2026-09-01", Organization=org)]  # noqa: E731
    assert len(build(more("100", "Microsoft Research"), metr)[1]) == 4
    # first public days (section 5.2): the checked day counts for both lists, the starting points and k
    names = lambda rows: [(r["name"], r["basis_date"]) for r in rows]  # noqa: E731
    c, i, o, _, b = build(eci, metr, gemini_3_1_pro="2026-01-04", Small="")
    assert [n for n, _ in names(c)] == ["Anthropic", "OpenAI"] and [r["model_id"] for r in b if r["horizon_minutes"]] == ["gpt_5_3_codex", "gpt_5_6_sol"]
    assert names(i)[0] == ("Google DeepMind", "2026-02-19") and o[0]["release_date"] == "2026-01-04"      # the next model; k's row stays
    c, _, o, _, b = build(eci, metr, gpt_5_3_codex="2026-02-10", gpt_5_6_sol="2027-01-05")
    assert [(r["model_id"], r["release_date"]) for r in b if r["horizon_minutes"]] == [("gpt_5_3_codex", "2026-02-10"), ("gemini_3_1_pro", "2026-02-19")]
    assert "publisher's date 2026-02-05" in b[0]["notes"] and len(o) == 1
    assert "Yi" not in lf.ORGS and [n for n, _ in names(build(eci[:3], metr, **{"Small": "2025-12-31", "Gemini 3.1 Pro": ""})[1])] == ["OpenAI"]
    late = [dict(r, Organization="Amazon") if r["Model"] == "Old" else r for r in eci]
    assert ("Amazon", "2026-01-05") in names(build(late, metr, Old="2026-01-05")[1]) and "Amazon" not in dict(names(build(late, metr)[1]))
    assert "not settled" in build(eci, metr, gpt_5_3_codex=lf.UNSETTLED)[4][0]["notes"]            # no list depends on it
    stops("depends on gemini_3_1_pro", lambda: build(eci, metr, gemini_3_1_pro=lf.UNSETTLED))
    c, _, _, _, b = build(eci, metr, gpt_6_astra=lf.UNSETTLED)                                 # OpenAI has another model: no stop
    assert dict(names(c))["OpenAI"] == "2026-07-09" and "not settled" in [r for r in b if r["model_id"] == "gpt_6_astra"][0]["notes"]
    two = more("100", "Mistral AI")
    assert dict(names(build(two, metr, X=lf.UNSETTLED)[1]))["Mistral AI"] == "2026-05-01"
    stops("depends on Joint", lambda: build(eci, metr, Joint=lf.UNSETTLED))
    stops("not in NOT_PUBLIC", lambda: build(eci, metr, gpt_5_3_codex=""))
    stops("not in the list of public days", lambda: lf.build(lock, eci, metr, {}))
    # with it: GPT-5.6 Sol and o1 are no starting points, not in k, and give no place on METR's list
    assert set(decided) == {"gpt_5_6_sol", "o1_inspect"}
    lf.VERSION_UNKNOWN = decided
    c, i, o, _, b = build(eci, metr, gpt_6_astra=lf.UNSETTLED)
    assert dict(names(c))["OpenAI"] == "2026-04-23" and i == index and [r["model_id"] for r in o] == ["gemini_3_1_pro"]
    assert not set(decided) & {r["model_id"] for r in b} and len(b) == len(full) - 3
    assert lf.PAIRS["gpt_4_1106_inspect"] is None and "GPT-4 Turbo (Nov 2023)" not in lf.PAIRS.values()
    # a model without a pair keeps its place on METR's list and as a starting point; it only leaves k
    lf.PAIRS = pairs
    c, _, o, _, b = build(eci, metr, gpt_6_astra=lf.UNSETTLED)
    assert o == [] and "Google DeepMind" in dict(names(c)) and "gemini_3_1_pro" in [r["model_id"] for r in b]
    lf.PAIRS = dict(pairs, gemini_3_1_pro="Gemini 3.1 Pro")
    lf.VERSION_UNKNOWN = {}
    row = dict(file="metr", model="m", publisher_date="2026-01-01", public_date="2026-01-01", source_url="https://x.org")
    stops("the file 2026-01-02", lambda: lf.checked(lf.read_dates([row]), "metr", "m", date(2026, 1, 2)))
    for bad in ([row, row], [dict(row, source_url="")], [dict(row, file="x")]):
        stops("list of public days", lambda: lf.read_dates(bad))
    for rows, m, words in (
            (eci, dict(metr, gemini_9=entry("2026-12-01", 1.0)), "without an entry in PAIRS"),
            (eci, dict(metr, gpt_5_4=entry("2026-03-05", 1.0)), "not in Epoch's file"),
            (eci[1:], metr, "not in Epoch's file under this name: GPT-5.6 Sol"),   # check of the corrections: ended in a KeyError
            (more("100", "New Subsidiary"), metr, "New Subsidiary"),                 # review of the final version, A5
            *((more(v, "OpenAI"), metr, "Epoch's value of X") for v in ("NaN", "inf", "n/a")),      # B1
            *((eci, dict(metr, gpt_5_3_codex=entry("2026-02-05", h)), "METR's horizon") for h in (float("nan"), 0, -1, None))):
        stops(words, lambda: build(rows, m))
    lf.VERSION_UNKNOWN, lf.PAIRS = decided, pairs


def test_calibration_needs_different_models():
    """Review of the final version, B1 and B2: two models listed five times each passed as ten."""
    import calibrate_secondary as cal
    line = lambda j, **more: dict(dict(model_id="m%d" % j, developer_id="A", release_date="2026-01-01", eci=str(100 + 10 * j),  # noqa: E731
                                       horizon_minutes=str(2.0 ** j)), **more)
    good = [line(j) for j in range(10)]
    cases = [(good, True)] + [(good[:9] + [line(9, **x)], False) for x in (
        dict(model_id="m0"), dict(model_id=""), dict(eci="NaN"), dict(eci=""), dict(horizon_minutes="0"), dict(horizon_minutes="inf"))]
    with tempfile.TemporaryDirectory() as tmp:
        study, table = Path(tmp) / "study.json", Path(tmp) / "overlap.csv"
        for rows, ok in cases:
            study.write_text("{}", encoding="utf-8")
            prep.write_csv(table, list(good[0]), rows)
            r = subprocess.run([sys.executable, "-B", str(ROOT / "03-data/scripts/calibrate_secondary.py"), str(table), "--study", str(study)],
                               capture_output=True, text=True, encoding="utf-8")
            done = json.loads(study.read_text(encoding="utf-8"))
            assert (r.returncode == 0) == ok == bool(done), r.stderr
            assert not ok or abs(done["secondary_points_per_doubling"] - 10) < 1e-9
    for e, h in (([100.0] * 10, [2.0 ** j for j in range(10)]), ([100.0 + j for j in range(10)], [2.0] * 10)):
        res, ok, why = cal.fit(e, h)
        assert not ok and res["k"] is None and "same value" in why


def test_intervals_show_the_side_of_the_threshold():
    """Review of the final version, C2: 0.1051 was printed as 0.105, next to "supported"."""
    show = lambda lo, hi: conf.fmt_interval(dict(estimate=(lo + hi) / 2, lo=lo, hi=hi))  # noqa: E731
    assert show(.1051, .1057) == "0.1054 [0.1051, 0.1057]"
    assert show(.2, .3) == "0.250 [0.200, 0.300]" and show(.105, .2) == "0.152 [0.105, 0.200]"
    for t in (0, .105, .5):
        for d in (1e-4, -1e-4, 3e-9, -3e-9):
            for lo, hi in ((t + d, 2.0), (-2.0, t + d)):
                a, b = (float(x) for x in show(lo, hi).split("[")[1].rstrip("]").split(","))
                assert (a > t, a < t, b > t, b < t) == (lo > t, lo < t, hi > t, hi < t)


def test_freeze_needs_a_finished_trial_run():
    """GPT-6.2 check of the fixes, D1: with a slope of 0 the freeze succeeded and the analysis stopped.
    Both programs are run as commands. Also: an error in the analysis itself stops the freeze, and no result is shown."""
    raw = index_raw()
    run = lambda tmp, script, *more: subprocess.run([sys.executable, "-I", "-B", str(ROOT / script), "--data", tmp, *more],  # noqa: E731
                                                    capture_output=True, text=True, encoding="utf-8")
    with tempfile.TemporaryDirectory() as tmp:
        (Path(tmp) / "raw").mkdir()
        for kind in prep.COLUMNS:
            prep.write_csv(Path(tmp) / "raw" / prep.RAW_FILES[kind], prep.COLUMNS[kind], raw[kind])
        manifest = Path(tmp) / "processed" / "MANIFEST.json"
        for slope in (0, 5.0):
            raw["study"]["secondary_bend"]["slope"] = slope
            (Path(tmp) / "raw" / "study.json").write_text(json.dumps(raw["study"]), encoding="utf-8")
            r = run(tmp, "03-data/scripts/prepare.py", "--freeze")
            assert (r.returncode == 0) == manifest.exists() == bool(slope), r.stderr
        assert "trial run of the complete analysis finished" in r.stdout and not r.stderr
        assert not any(w in r.stdout for w in ("H1", "Q1", "supported", "identifiable", "threshold"))
        assert sorted(p.name for p in Path(tmp).iterdir()) == ["processed", "raw"] and "confirmatory" not in str(sorted((Path(tmp) / "processed").iterdir()))
        r = run(tmp, "04-analysis/confirmatory.py", "--out", str(Path(tmp) / "out"), "--approved-manifest", prep.manifest_digest(tmp))
        assert r.returncode == 0 and (Path(tmp) / "out" / "confirmatory_results.md").exists(), r.stderr
        # a failed second freeze approves nothing: the old manifest does not fit the changed data (check of the freeze, G3)
        approved = prep.manifest_digest(tmp)
        good = (Path(tmp) / "raw" / "study.json").read_text(encoding="utf-8")
        (Path(tmp) / "raw" / "study.json").write_text(good.replace('"slope": 5.0', '"slope": 0'), encoding="utf-8")
        assert run(tmp, "03-data/scripts/prepare.py", "--freeze").returncode != 0
        r = run(tmp, "04-analysis/confirmatory.py", "--out", str(Path(tmp) / "out2"), "--approved-manifest", approved)
        assert r.returncode != 0 and "differs from the frozen manifest" in r.stderr and not (Path(tmp) / "out2").exists()
        (Path(tmp) / "raw" / "study.json").write_text(good, encoding="utf-8")
        # an error the checks of the records do not know: only its type and place are shown
        manifest.unlink()
        old, argv = conf.report, sys.argv
        conf.report, sys.argv = lambda res, note: {}["Q1 supported"], ["prepare.py", "--data", tmp, "--freeze"]
        try:
            prep.main()
            raise AssertionError("frozen")
        except SystemExit as e:
            assert "NOT FROZEN" in str(e) and "KeyError in test_rules.py" in str(e) and "supported" not in str(e)
        finally:
            conf.report, sys.argv = old, argv
        assert not manifest.exists()


if __name__ == "__main__":
    tests = [v for k, v in sorted(globals().items()) if k.startswith("test_")]
    if len(sys.argv) > 1:
        part, parts = map(int, sys.argv[1].split("/"))
        assert 1 <= part <= parts
        tests = tests[part - 1::parts]
    for t in tests:
        t()
        print("ok", t.__name__)
    print("PASS (%d tests)" % len(tests))
