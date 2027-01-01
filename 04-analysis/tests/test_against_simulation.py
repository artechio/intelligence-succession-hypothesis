"""Check that the registered pipeline gives the same results as the simulation.

Pre-registration section 10 requires the analysis script to be "tested on
simulated data only, and checked to give the same results as the simulation's
procedure". This test:

1. generates data with 02-model/power_simulation.py (several scenarios);
2. writes it as raw records in the 03-data schema (dates, horizons in minutes,
   S as a fraction with its standard error, K as a positive rate);
3. runs 03-data/scripts/prepare.py and 04-analysis/confirmatory.py on them;
4. runs the simulation's own analyse_h1 and analyse_q1 on the same data (for Q1
   with several suite versions, since v0.9: the independent q1_reference.py), with
   release times replaced by the study times the pipeline computes from the
   dates (so both see identical inputs);
5. requires the same outcome in every replication, and the same estimate to
   within 1e-8.

Scenarios include suite turnover (unlinked versions with their own offsets and
scales, including frequent versions with a wide scale range), so the
intercept-per-version slopes, the Q1 fit with an intercept and a scale per
version, the designated frontier (every simulated release, unless a v0.8 designation option drops some), the H1 interval (the wider of the
classical and the developer-clustered one) and the gate of three developers
are exercised.

It also runs the full file-based route once (CSV files, freeze, manifest check,
command-line analysis) and checks it matches the in-memory route.

    python 04-analysis/tests/test_against_simulation.py
"""

import json
import os
import math
import shutil
import subprocess
import sys
import tempfile
from datetime import date, timedelta
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(ROOT / "02-model"))
sys.path.insert(0, str(ROOT / "03-data" / "scripts"))
sys.path.insert(0, str(ROOT / "04-analysis"))
sys.dont_write_bytecode = True

import power_simulation as ps  # noqa: E402
import q1_reference as REF  # noqa: E402
import prepare as prep  # noqa: E402
import confirmatory as conf  # noqa: E402

LOCK = date(2027, 3, 1)          # any date; only the calendar arithmetic matters
SCENARIOS = [                    # (noise, developers, lambda, scenario options, replications)
    ("very precise", 10, 0.703, {}, 120),
    ("very precise", 20, 0.0, {}, 60),
    ("very precise", 6, 0.9, {"variant": "industry shocks"}, 120),
    ("precise", 10, 0.9, {"turnover": "offset"}, 150),
    ("precise", 6, 0.703, {"turnover": "scale", "idio": 0.15}, 150),
    ("precise", 3, 0.3, {"selective": True}, 150),
    ("today", 10, 0.0, {"turnover": "offset"}, 100),
    ("today", 3, 0.0, {"variant": "reverse"}, 150),   # reverse only with lambda = 0, as in the simulation
    ("today", 4, 0.6, {"s_mult": 3.0, "k_sigma": 0.4}, 150),
    ("today", 3, 0.3, {"turnover": "scale"}, 150),    # few developers: Q1 gate failures
    ("today", 10, 0.9, {"turnover": "scale", "scale": (0.7, 1.3), "gap": (0.5, 1)}, 100),   # v0.6
    ("precise", 20, 0.668, {"turnover": "scale", "variant": "industry shocks"}, 60),       # v0.6
    # v0.8 (GPT-6.2 re-review of v0.7, findings 3 and 7): options that change the files
    ("precise", 10, 0.703, {"s_missing": 0.2, "s_missing_slow": 0.4}, 100),   # S figures not published
    ("today", 10, 0.668, {"designation_miss": 0.2, "turnover": "scale", "gap": (0.5, 1)}, 80),
    ("today", 10, 0.668, {"designation_low": 0.5, "turnover": "scale"}, 80),
    ("precise", 10, 0.703, {"release_timing": 1.0, "s_ar": 0.7}, 80),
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
    nseg = int(sim["seg"][rows].max()) + 1
    raw["suite_versions"] = [blank("suite_versions", series="primary", suite_version="v%d" % k, order=k, combined=0)
                             for k in range(nseg)]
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
                model_id="m%d_%d" % (d, j), release_date=day.isoformat(), suite_version="v%d" % sim["seg"][row, j],
                designated_frontier="1" if obs["frontier"][row, j] else "0", designation_source_url="simulated",
                designation_date=day.isoformat(),
                horizon_minutes=repr(math.exp(obs["measured"][row, j])),
                published_date=(day + timedelta(days=1)).isoformat()))
        for q, tag in (("S", "D"), ("K", "I")):
            sid = "%s_%s" % (q, dev)
            raw["series"].append(blank("series", series_id=sid, quantity=q, developer_id=dev,
                                       source_tag=tag, sampling_design="simulated" if q == "S" else "",
                                       check_public="pass", check_defined="pass", check_scope="pass",
                                       author_exposure="no",
                                       attribution_method_url="simulated" if q == "S" else "",
                                       attribution_method_published=(LOCK - timedelta(days=1)).isoformat() if q == "S" else ""))
            for b in range(1, ps.YEARS + 1):
                start, end = prep.target_quarter(B[b])
                v = obs["s_obs"][row, b] if q == "S" else math.exp(obs["k_obs"][row, b])
                if not np.isfinite(v):
                    continue                     # v0.8: a figure that was not published
                raw["measurements"].append(blank(
                    "measurements", record_id="%s_%d" % (sid, b), series_id=sid,
                    period_start=start.isoformat(), period_end=end.isoformat(),
                    value=repr(float(v)), se_reported=repr(obs["sigma_s"]) if q == "S" else "",
                    published_date=(end + timedelta(days=30)).isoformat()))
    return raw, rel


def same(a, b):
    if a is None or b is None:
        return a is None and b is None
    return abs(a - b) <= 1e-8 * max(1.0, abs(b))


def run_scenario(scenario):
    """One scenario; its random stream does not depend on the other scenarios."""
    B = prep.boundary_dates(LOCK)
    totals = dict(reps=0, skipped=0, h1_mismatch=0, q1_mismatch=0, excl_mismatch=0, missing_s=0, s_cap=0,
                  sim_only=0)
    outcomes = {}
    first_raw = None
    causes = {}
    for noise, devs, lam, sc, reps in (scenario,):
        sigma_c, sigma_s = ps.NOISE[noise]
        rng = np.random.default_rng(ps.SEED + 99)
        sim = ps.simulate(rng, reps * devs, lam, sc, groups=reps)
        obs = ps.measure(rng, sim, sigma_c, sigma_s, sc)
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
            h = ps.analyse_h1(sim2, obs, rows)
            if sc.get("turnover"):          # v0.9: the frozen simulator has the old Q1, equal only for one suite version
                fr = obs["frontier"][rows] & sim["valid"][rows]
                q = REF.run({"d%02d" % d: [(float(rel[d, j]), float(obs["measured"][r, j]), "v%d" % sim["seg"][r, j])
                                           for j in np.nonzero(fr[d])[0]] for d, r in enumerate(rows)})
            else:
                q = ps.analyse_q1(sim2, obs, rows)
            ref_h1, ref_b, ref_q1, ref_a = h["outcome"], h["estimate"], q["outcome"], q["estimate"]
            got_h1, got_q1 = res["h1"]["outcome"], res["q1"]["outcome"]
            if h["cause"]:
                causes[h["cause"]] = causes.get(h["cause"], 0) + 1
                want = "gate" if h["cause"] == "gate" else "not estimable"
                if want not in res["h1"].get("reason", ""):
                    totals["h1_mismatch"] += 1
                    print("H1 cause mismatch", h["cause"], res["h1"].get("reason"))
            totals["reps"] += 1
            # exclusion counts (second GPT-6.2 re-review of v0.8, simulation section 5),
            # computed here from the simulated figures. The analysis script drops a window
            # as "S or K missing" if an S figure at either end is unpublished or the
            # developer's S series fails validity check 5 (fewer than 4 consecutive
            # yearly figures, section 3.4), and as "S cap" otherwise if a figure is above
            # 0.95. The frozen simulator counts an unpublished figure as "capped" and does
            # not apply check 5: windows of a series that fails it stay in its sample
            # (counted as "kept by the simulator only"; a known discrepancy, section 6.1).
            relr, s_ = sim2["rel"][rows], obs["s_obs"][rows]
            ok_s = np.isfinite(s_[:, 1:ps.YEARS + 1])
            best = run_ = np.zeros(len(rows), int)
            for b in range(ok_s.shape[1]):
                run_ = np.where(ok_s[:, b], run_ + 1, 0)
                best = np.maximum(best, run_)
            fails5 = best < prep.CONSECUTIVE_MIN
            want = dict(slope=0, missing=0, cap=0, sim_capped=0, sim_only=0)
            for w in range(1, ps.YEARS):
                m = obs["frontier"][rows] & (relr >= w) & (relr < w + 1)
                has = ~np.isnan(ps.seg_slopes(relr, obs["measured"][rows], m, sim["seg"][rows]))
                nan_ = np.isnan(s_[:, w]) | np.isnan(s_[:, w + 1])
                with np.errstate(invalid="ignore"):
                    over = (s_[:, w] > ps.S_CAP) | (s_[:, w + 1] > ps.S_CAP)
                miss = nan_ | fails5
                want["slope"] += int(has.sum())
                want["missing"] += int((has & miss).sum())
                want["cap"] += int((has & ~miss & over).sum())
                want["sim_capped"] += int((has & (nan_ | over)).sum())
                want["sim_only"] += int((has & fails5 & ~nan_ & ~over).sum())
            d = res["h1"]["dropped"]
            totals["missing_s"] += d["missing_s_or_k"]
            totals["s_cap"] += d["s_cap"]
            totals["sim_only"] += want["sim_only"]
            if (res["h1"]["windows_with_slope"] != want["slope"] or h["with_models"] != want["slope"]
                    or d["missing_s_or_k"] != want["missing"] or d["s_cap"] != want["cap"]
                    or h["capped"] != want["sim_capped"] or d["no_lag"] or d["missing_h"]):
                totals["excl_mismatch"] += 1
                print("exclusion-count mismatch", noise, devs, lam, sc, k, d, want, h["capped"], h["with_models"])
            if got_h1 != ref_h1 or not same(res["h1"]["estimate"], ref_b):
                totals["h1_mismatch"] += 1
                print("H1 mismatch", noise, devs, lam, sc, k, got_h1, ref_h1,
                      res["h1"]["estimate"], ref_b)
            if got_q1 != ref_q1 or not same(res["q1"]["estimate"], ref_a):
                totals["q1_mismatch"] += 1
                print("Q1 mismatch", noise, devs, lam, sc, k, got_q1, ref_q1,
                      res["q1"]["estimate"], ref_a)
            for q, o in (("H1", ref_h1), ("Q1", ref_q1)):
                outcomes[(q, o)] = outcomes.get((q, o), 0) + 1
    return totals, outcomes, causes, first_raw


def main():
    totals, outcomes, causes, first_raw = {}, {}, {}, None
    with ProcessPoolExecutor(max_workers=max(1, min(8, (os.cpu_count() or 2) // 2))) as ex:
        for part in ex.map(run_scenario, SCENARIOS):           # in the order of SCENARIOS
            for total, new in zip((totals, outcomes, causes), part):
                for k, v in new.items():
                    total[k] = total.get(k, 0) + v
            first_raw = first_raw or part[3]
    print("replications:", totals["reps"], "| skipped (non-finite simulated values):",
          totals["skipped"], "| H1 mismatches:", totals["h1_mismatch"],
          "| Q1 mismatches:", totals["q1_mismatch"])
    print("outcomes covered:", dict(sorted(outcomes.items())), "| H1 not-identifiable causes:", causes)
    print("H1 exclusion counts: mismatches:", totals["excl_mismatch"], "| windows dropped for missing S or K:",
          totals["missing_s"], "| for the S cap:", totals["s_cap"],
          "| windows kept by the simulator only (validity check 5 not simulated):", totals["sim_only"])
    for need in (("H1", "supported"), ("H1", "inconclusive"), ("H1", conf.NOT_ID), ("Q1", "supported"),
                 ("Q1", "contradicted"), ("Q1", "inconclusive")):   # Q1 gate failure: test_rules.py
        assert outcomes.get(need), "outcome not covered: %s" % (need,)
    assert totals["h1_mismatch"] == 0 and totals["q1_mismatch"] == 0 and totals["skipped"] == 0
    assert totals["excl_mismatch"] == 0 and totals["missing_s"] > 0 and totals["s_cap"] > 0

    # file-based route: CSV files, freeze, manifest check, command line
    tmp = Path(tempfile.mkdtemp(prefix="ish-test-"))
    try:
        rawdir = tmp / "data" / "raw"
        rawdir.mkdir(parents=True)
        (rawdir / "study.json").write_text(json.dumps(first_raw["study"]), encoding="utf-8")
        for kind in prep.COLUMNS:
            if kind.startswith("index_"):                   # optional files (section 4.2), absent here
                continue
            prep.write_csv(rawdir / prep.RAW_FILES[kind], prep.COLUMNS[kind], first_raw.get(kind, []))
        py = [sys.executable, "-I", "-B"]
        subprocess.run(py + [str(ROOT / "03-data/scripts/prepare.py"), "--data", str(tmp / "data"),
                             "--freeze"], check=True, capture_output=True)
        approved = prep.manifest_digest(tmp / "data")
        subprocess.run(py + [str(ROOT / "04-analysis/confirmatory.py"), "--approved-manifest", approved, "--data", str(tmp / "data"),
                             "--out", str(tmp / "out")], check=True, capture_output=True)
        got = json.loads((tmp / "out" / "confirmatory_results.json").read_text(encoding="utf-8"))
        mem = prep.prepare(None, raw=first_raw)
        want = conf.analyse(mem["capability"], mem["boundaries"], sensitivity=False)
        assert got["h1"]["outcome"] == want["h1"]["outcome"]
        assert got["q1"]["outcome"] == want["q1"]["outcome"]
        assert same(got["h1"].get("estimate"), want["h1"]["estimate"])
        assert same(got["q1"].get("estimate"), want["q1"]["estimate"])
        # everything the command line reports equals the analysis in memory, not only H1 and Q1
        # (code audit of v0.9, part H, defect 2: the descriptive report lost S when read from CSV)
        full = json.loads(json.dumps(conf.analyse(mem["capability"], mem["boundaries"], raw=first_raw), default=str))
        assert any(b["n"] for b in full["descriptive"]["s"])
        assert {k: got[k] for k in full} == full, [k for k in full if got[k] != full[k]]
        if "condition_number" in want["h1"]:
            text = (tmp / "out" / "confirmatory_results.md").read_text(encoding="utf-8")
            assert "scaled condition number %.3g; above 1e+08" % want["h1"]["condition_number"] in text
        assert "sensitivity" in got and "9_revised_figures" in got["sensitivity"]
        # the manifest must catch a changed data file
        original = (rawdir / "capability.csv").read_bytes()
        (rawdir / "capability.csv").write_bytes(original + b"\n")
        r = subprocess.run(py + [str(ROOT / "04-analysis/confirmatory.py"), "--approved-manifest", approved, "--data", str(tmp / "data"),
                                 "--out", str(tmp / "out2")], capture_output=True, text=True)
        assert r.returncode != 0 and "frozen manifest" in r.stderr + r.stdout
        # ... and a changed code file (section 5.3: the manifest binds the code)
        (rawdir / "capability.csv").write_bytes(original)
        r = subprocess.run(py + [str(ROOT / "04-analysis/confirmatory.py"), "--approved-manifest", approved, "--data", str(tmp / "data"),
                                 "--out", str(tmp / "out3")], capture_output=True, text=True)
        assert r.returncode == 0, r.stderr
        man = json.loads((tmp / "data" / "processed" / "MANIFEST.json").read_text(encoding="utf-8"))
        assert "code/04-analysis/confirmatory.py" in man["files"] and "git_commit" in man["info"]
        # versions that differ from the freeze are reported, not refused (fifth GPT-6.2
        # re-review of v0.8, finding 6)
        assert got["environment_changes"] == {} and got["environment"] == prep.environment()
        mp = tmp / "data" / "processed" / "MANIFEST.json"
        other = json.loads(mp.read_text(encoding="utf-8"))
        original_man, other["info"]["numpy"] = mp.read_bytes(), "0.0"
        mp.write_text(json.dumps(other), encoding="utf-8")
        r = subprocess.run(py + [str(ROOT / "04-analysis/confirmatory.py"), "--approved-manifest",
                                 prep.manifest_digest(tmp / "data"), "--data", str(tmp / "data"),
                                 "--out", str(tmp / "out6")], capture_output=True, text=True)
        assert r.returncode == 0, r.stderr
        assert "numpy was 0.0" in (tmp / "out6" / "confirmatory_results.md").read_text(encoding="utf-8")
        mp.write_bytes(original_man)
        # ... and a manifest that is consistent but not the approved one (fourth GPT-6.2
        # re-review of v0.8, finding 12)
        r = subprocess.run(py + [str(ROOT / "04-analysis/confirmatory.py"), "--approved-manifest", "0" * 64,
                                 "--data", str(tmp / "data"), "--out", str(tmp / "out5")], capture_output=True, text=True)
        assert r.returncode != 0 and "not the approved one" in r.stderr + r.stdout and not (tmp / "out5").exists()
        man["files"]["code/04-analysis/confirmatory.py"] = "0" * 64     # as if the code had changed
        (tmp / "data" / "processed" / "MANIFEST.json").write_text(json.dumps(man), encoding="utf-8")
        r = subprocess.run(py + [str(ROOT / "04-analysis/confirmatory.py"), "--approved-manifest", approved, "--data", str(tmp / "data"),
                                 "--out", str(tmp / "out4")], capture_output=True, text=True)
        assert r.returncode != 0 and "confirmatory.py" in r.stderr + r.stdout
        print("file-based route: matches; manifest check rejects changed data, changed code and an unapproved manifest")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    print("PASS")


if __name__ == "__main__":
    main()
