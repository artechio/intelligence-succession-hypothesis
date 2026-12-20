"""Check that the registered pipeline gives the same results as the simulation.

Pre-registration section 10 requires the analysis script to be "tested on
simulated data only, and checked to give the same results as the simulation's
procedure". This test:

1. generates data with 02-model/power_simulation.py (several scenarios);
2. writes it as raw records in the 03-data schema (dates, horizons in minutes,
   S as a fraction with its standard error, K as a positive rate);
3. runs 03-data/scripts/prepare.py and 04-analysis/confirmatory.py on them;
4. runs the simulation's own analyse_h1 and analyse_q1 on the same data, with
   release times replaced by the study times the pipeline computes from the
   dates (so both see identical inputs);
5. requires the same outcome in every replication, and the same estimate to
   within 1e-8.

It also runs the full file-based route once (CSV files, freeze, manifest check,
command-line analysis) and checks it matches the in-memory route.

    python 04-analysis/tests/test_against_simulation.py
"""

import json
import math
import shutil
import subprocess
import sys
import tempfile
from datetime import date, timedelta
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "02-model"))
sys.path.insert(0, str(ROOT / "03-data" / "scripts"))
sys.path.insert(0, str(ROOT / "04-analysis"))
sys.dont_write_bytecode = True

import power_simulation as ps  # noqa: E402
import prepare as prep  # noqa: E402
import confirmatory as conf  # noqa: E402

LOCK = date(2027, 3, 1)          # any date; only the calendar arithmetic matters
SCENARIOS = [                    # (noise, developers, lambda, variant, replications)
    ("very precise", 10, 0.703, None, 150),
    ("very precise", 20, 0.0, None, 100),
    ("very precise", 6, 0.9, "industry shocks", 150),
    ("precise", 10, 0.9, None, 150),
    ("precise", 3, 0.3, "selective", 150),
    ("today", 10, 0.0, None, 100),
    ("today", 2, 0.0, "reverse", 100),       # reverse only with lambda = 0, as in the simulation
]


def blank(kind, **kw):
    row = {c: "" for c in prep.COLUMNS[kind]}
    row.update({k: str(v) for k, v in kw.items()})
    return row


def to_raw(sim, obs, rows, B):
    """Raw records for one replication; also returns the study times used."""
    raw = dict(study=dict(lock_date=LOCK.isoformat()), developers=[], capability=[],
               suite_versions=[], series=[], measurements=[])
    rel = sim["rel"][rows].copy()
    for d, row in enumerate(rows):
        dev = "dev%02d" % d
        raw["developers"].append(blank("developers", developer_id=dev, name=dev,
                                       inclusion_basis="simulated"))
        for j in range(rel.shape[1]):
            if not sim["valid"][row, j]:
                continue
            x = rel[d, j]
            k = min(int(x), ps.YEARS - 1)
            day = B[k] + timedelta(days=round((x - k) * (B[k + 1] - B[k]).days))
            rel[d, j] = prep.study_time(day, B)
            raw["capability"].append(blank(
                "capability", record_id="c%d_%d" % (d, j), series="primary", developer_id=dev,
                model_id="m%d_%d" % (d, j), release_date=day.isoformat(), suite_version="1.1",
                horizon_minutes=repr(math.exp(obs["measured"][row, j])),
                published_date=(day + timedelta(days=1)).isoformat()))
        for q, tag in (("S", "D"), ("K", "I")):
            sid = "%s_%s" % (q, dev)
            raw["series"].append(blank("series", series_id=sid, quantity=q, developer_id=dev,
                                       source_tag=tag, sampling_design="simulated" if q == "S" else "",
                                       check_public="pass", check_defined="pass", check_scope="pass",
                                       author_exposure="no"))
            for b in range(1, ps.YEARS + 1):
                end = B[b]
                v = obs["s_obs"][row, b] if q == "S" else math.exp(obs["k_obs"][row, b])
                raw["measurements"].append(blank(
                    "measurements", record_id="%s_%d" % (sid, b), series_id=sid,
                    period_start=prep.add_months(end, -3).isoformat(), period_end=end.isoformat(),
                    value=repr(float(v)), se_reported=repr(obs["sigma_s"]) if q == "S" else "",
                    published_date=(end + timedelta(days=30)).isoformat()))
    return raw, rel


def same(a, b):
    if a is None or b is None:
        return a is None and b is None
    return abs(a - b) <= 1e-8 * max(1.0, abs(b))


def main():
    B = prep.boundary_dates(LOCK)
    totals = dict(reps=0, skipped=0, h1_mismatch=0, q1_mismatch=0)
    outcomes = {}
    first_raw = None
    for noise, devs, lam, variant, reps in SCENARIOS:
        sigma_c, sigma_s = ps.NOISE[noise]
        rng = np.random.default_rng(ps.SEED + 99)
        sim = ps.simulate(rng, reps * devs, lam, variant, groups=reps)
        obs = ps.measure(rng, sim, sigma_c, sigma_s, variant)
        for k in range(reps):
            rows = np.arange(k * devs, (k + 1) * devs)
            vals = obs["measured"][rows][sim["valid"][rows]]
            if not np.all(np.isfinite(vals)) or not np.all(np.isfinite(obs["k_obs"][rows])):
                totals["skipped"] += 1      # the model ran away (C infinite); not real data
                continue
            raw, rel = to_raw(sim, obs, rows, B)
            first_raw = first_raw or raw
            prepared = prep.prepare(None, raw=raw)
            res = conf.analyse(prepared["capability"], prepared["boundaries"], sensitivity=False)
            sim2 = dict(sim)
            sim2["rel"] = sim["rel"].copy()
            sim2["rel"][rows] = rel
            ref_h1, ref_b, _ = ps.analyse_h1(sim2, obs, rows)
            ref_q1, ref_a = ps.analyse_q1(sim2, obs, rows)
            got_h1, got_q1 = conf.category(res["h1"]["outcome"]), conf.category(res["q1"]["outcome"])
            totals["reps"] += 1
            if got_h1 != ref_h1 or not same(res["h1"]["estimate"], ref_b):
                totals["h1_mismatch"] += 1
                print("H1 mismatch", noise, devs, lam, variant, k, got_h1, ref_h1,
                      res["h1"]["estimate"], ref_b)
            if got_q1 != ref_q1 or not same(res["q1"]["estimate"], ref_a):
                totals["q1_mismatch"] += 1
                print("Q1 mismatch", noise, devs, lam, variant, k, got_q1, ref_q1,
                      res["q1"]["estimate"], ref_a)
            for q, o in (("H1", ref_h1), ("Q1", ref_q1)):
                outcomes[(q, o)] = outcomes.get((q, o), 0) + 1
    print("replications:", totals["reps"], "| skipped (non-finite simulated values):",
          totals["skipped"], "| H1 mismatches:", totals["h1_mismatch"],
          "| Q1 mismatches:", totals["q1_mismatch"])
    print("outcomes covered:", dict(sorted(outcomes.items())))
    assert totals["h1_mismatch"] == 0 and totals["q1_mismatch"] == 0 and totals["skipped"] == 0

    # file-based route: CSV files, freeze, manifest check, command line
    tmp = Path(tempfile.mkdtemp(prefix="ish-test-"))
    try:
        rawdir = tmp / "data" / "raw"
        rawdir.mkdir(parents=True)
        (rawdir / "study.json").write_text(json.dumps(first_raw["study"]), encoding="utf-8")
        for kind in prep.COLUMNS:
            prep.write_csv(rawdir / prep.RAW_FILES[kind], prep.COLUMNS[kind], first_raw[kind])
        py = [sys.executable, "-I", "-B"]
        subprocess.run(py + [str(ROOT / "03-data/scripts/prepare.py"), "--data", str(tmp / "data"),
                             "--freeze"], check=True, capture_output=True)
        subprocess.run(py + [str(ROOT / "04-analysis/confirmatory.py"), "--data", str(tmp / "data"),
                             "--out", str(tmp / "out")], check=True, capture_output=True)
        got = json.loads((tmp / "out" / "confirmatory_results.json").read_text(encoding="utf-8"))
        mem = prep.prepare(None, raw=first_raw)
        want = conf.analyse(mem["capability"], mem["boundaries"], sensitivity=False)
        assert got["h1"]["outcome"] == want["h1"]["outcome"]
        assert got["q1"]["outcome"] == want["q1"]["outcome"]
        assert same(got["h1"].get("estimate"), want["h1"]["estimate"])
        assert same(got["q1"].get("estimate"), want["q1"]["estimate"])
        assert "sensitivity" in got and "9_revised_figures" in got["sensitivity"]
        # the manifest must catch a changed data file
        with open(rawdir / "capability.csv", "a", encoding="utf-8") as f:
            f.write("\n")
        r = subprocess.run(py + [str(ROOT / "04-analysis/confirmatory.py"), "--data", str(tmp / "data"),
                                 "--out", str(tmp / "out2")], capture_output=True, text=True)
        assert r.returncode != 0 and "frozen manifest" in r.stderr + r.stdout
        print("file-based route: matches; manifest check rejects changed data")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    print("PASS")


if __name__ == "__main__":
    main()
