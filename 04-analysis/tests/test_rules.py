"""Unit tests for the data rules (pre-registration sections 3.1, 3.4, 4, 5.1, 5.2)
and for parts of the analysis the simulation does not exercise (segments, the
Q1 gate, sensitivity analyses, generations).

    python 04-analysis/tests/test_rules.py
"""

import math
import sys
from datetime import date, timedelta
from pathlib import Path

import numpy as np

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
               suite_versions=[], series=[], measurements=[])
    for d in devs:
        raw["developers"].append(row("developers", developer_id=d, name=d))
    return raw


def add_series(raw, sid, q, dev, tag="D", values=None, se=0.01, boundaries=range(1, 6), **kw):
    info = dict(series_id=sid, quantity=q, developer_id=dev, source_tag=tag,
                sampling_design="design" if q == "S" else "", check_public="pass",
                check_defined="pass", check_scope="pass", author_exposure="no")
    info.update(kw)
    raw["series"].append(row("series", **info))
    for b in boundaries:
        v = values[b] if values else (0.2 + 0.1 * b if q == "S" else 10.0 ** b)
        raw["measurements"].append(row(
            "measurements", record_id="%s_%d" % (sid, b), series_id=sid,
            period_start=prep.add_months(B[b], -3).isoformat(), period_end=B[b].isoformat(),
            value=v, se_reported=se if q == "S" else "", published_date=(B[b] + timedelta(days=20)).isoformat()))


def add_model(raw, dev, mid, day, minutes, version="1", series="primary", published=None, **kw):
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
    add_series(raw, "S_B_1", "S", "Bsub", tag="D", se=0.02)          # subsidiary counted with B
    add_series(raw, "S_B_2", "S", "B", tag="D", se=0.01)             # same tag: smaller SE wins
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


def test_capability_cutoffs_and_frontier():
    raw = base_raw()
    t0 = LOCK - timedelta(days=100)
    add_model(raw, "A", "pre", t0, 100)                                      # before L: frontier baseline
    add_model(raw, "A", "low", LOCK + timedelta(days=30), 90)                # below baseline: not frontier
    add_model(raw, "A", "ann", LOCK + timedelta(days=60), 120, announced_date=(LOCK - timedelta(days=5)).isoformat())
    add_model(raw, "A", "old_pub", LOCK + timedelta(days=90), 130,
              published=LOCK + timedelta(days=95))
    add_model(raw, "A", "tie", LOCK + timedelta(days=120), 130)              # equal to best: frontier
    add_model(raw, "Z", "x", LOCK + timedelta(days=30), 100)                 # developer not listed
    p = prep.prepare(None, raw=raw)
    get = {o["model_id"]: o for o in p["capability"]}
    assert get["pre"]["eligible"] == 0 and get["pre"]["frontier"] == 1
    assert get["low"]["eligible"] == 1 and get["low"]["frontier"] == 0
    assert get["ann"]["eligible"] == 0 and get["ann"]["frontier"] == 1      # still raises the frontier
    assert get["old_pub"]["eligible"] == 1 and get["tie"]["frontier"] == 1
    assert "x" not in get and logged(p, "Z_x_1_", "5.2")
    # first-published figure, first publication date for rule 5.1.3
    raw2 = base_raw()
    add_model(raw2, "A", "m", LOCK + timedelta(days=30), 100, published=LOCK - timedelta(days=1))
    add_model(raw2, "A", "m", LOCK + timedelta(days=30), 200, published=LOCK + timedelta(days=40))
    p2 = prep.prepare(None, raw=raw2, vintage="latest")
    o = p2["capability"][0]
    assert abs(o["ln_c"] - math.log(200)) < 1e-12 and o["eligible"] == 0   # first published before L


def test_linking_and_segments():
    rng = np.random.default_rng(3)
    raw = base_raw()
    raw["suite_versions"] = [row("suite_versions", series="primary", suite_version=v, order=i)
                             for i, v in enumerate(("1", "2", "3"))]
    day = LOCK + timedelta(days=10)
    for i in range(6):                                   # v1 -> v2: 6 models over ~2.6 doublings, b = 1
        m = 20 * 1.4 ** i
        add_model(raw, "A", "o%d" % i, day + timedelta(days=i), m, version="1")
        add_model(raw, "A", "o%d" % i, day + timedelta(days=i), 2 * m * math.exp(rng.normal(0, 0.01)), version="2")
    for i in range(4):                                   # v2 -> v3: only 4 overlap models
        add_model(raw, "B", "p%d" % i, day + timedelta(days=i), 50 * 2 ** i, version="2")
        add_model(raw, "B", "p%d" % i, day + timedelta(days=i), 60 * 2 ** i, version="3")
    p = prep.prepare(None, raw=raw)
    l12, l23 = p["linking"]
    assert l12["decision"] == "link" and abs(l12["b"] - 1) < 0.05
    assert l23["decision"] == "segment" and "fewer than 5" in l23["reason"]
    a_models = [o for o in p["capability"] if o["developer_id"] == "A"]
    assert {o["segment"] for o in a_models} == {"1"} and all(o["suite_version"] == "2" for o in a_models)
    b_units = {o["unit_id"] for o in p["capability"] if o["developer_id"] == "B"}
    assert b_units == {"B|1", "B|3"}                     # the same models in two segments
    # a slope far from 1 is not linked
    x = np.log([10, 20, 40, 80, 160, 320])
    res, ok, why = prep.link_fit(x, 1.5 * x)
    assert not ok and "excludes 1" in why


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
    p = prep.prepare(None, raw=raw)
    cap, bnd = p["capability"], p["boundaries"]
    res = conf.analyse(cap, bnd, raw=raw)
    h1, s = res["h1"], res["sensitivity"]
    assert h1["n_units"] == 4 and h1["estimate"] is not None and h1["reliability"] is not None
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
    assert gens["counted_from"] == "first frontier model after L" and len(gens["crossings"]) >= 8
    assert conf.report(res, "test").startswith("# Confirmatory results")
    # gates count developers: one developer, or one developer split into two segments, fails
    one = [o for o in cap if o["developer_id"] == "A"]
    split = one + [dict(o, unit_id="A|2", segment="2") for o in one]
    for data in (one, split):
        assert conf.run_q1(data)["outcome"] == conf.NOT_ID
        assert conf.run_h1(data, bnd)[0]["outcome"] == conf.NOT_ID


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
    assert conf.decide(0.8, 0.6, 1.0, 0.5) == "supported"
    assert conf.decide(0.2, 0.0, 0.45, 0.5, contra=0.4) == "inconclusive"
    assert conf.decide(0.2, 0.1, 0.35, 0.5, contra=0.4) == "contradicted"
    assert conf.decide(0.5, 0.1, 0.9, 0.5) == "inconclusive: positive, size unresolved"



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



def test_uncalibrated_eci_versions_not_linked():
    raw = base_raw()
    raw["suite_versions"] = [row("suite_versions", series="secondary", suite_version=v, order=i)
                             for i, v in enumerate(("2026-05-04", "2026-11-04"))]
    for i in range(8):
        for v, shift in (("2026-05-04", 0), ("2026-11-04", 1)):
            add_model(raw, "A", "e%d" % i, LOCK + timedelta(days=10 + i), "", version=v,
                      series="secondary", index_value=120 + 5 * i + shift)
    p = prep.prepare(None, raw=raw, series="secondary")
    assert p["linking"][0]["decision"] == "segment" and "not calibrated" in p["linking"][0]["reason"]
    raw["study"]["secondary_points_per_doubling"] = 5.0
    assert prep.prepare(None, raw=raw, series="secondary")["linking"][0]["decision"] == "link"


if __name__ == "__main__":
    tests = [v for k, v in sorted(globals().items()) if k.startswith("test_")]
    for t in tests:
        t()
        print("ok", t.__name__)
    print("PASS (%d tests)" % len(tests))
