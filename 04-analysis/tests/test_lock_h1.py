"""Checks 02-model/lock_h1_v081.py, the v0.8.1 lock-grid simulator for H1:

1. its shortcut around the data files (release dates as days, validity check 5,
   processed records) gives the same H1 result as the full pipeline: raw records
   in the 03-data schema, prepare.py, confirmatory.py;
2. its pass rule, including a rate with no runs;
3. a chunk's draws depend only on (seed, row, chunk).

    python 04-analysis/tests/test_lock_h1.py
"""
import os
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

sys.dont_write_bytecode = True
sys.path[:0] = [str(Path(__file__).resolve().parent), str(Path(__file__).resolve().parents[2] / "02-model")]
import lock_h1_v081 as L  # noqa: E402  (first: sets one thread per process)
import numpy as np  # noqa: E402
import test_against_simulation as T  # noqa: E402

ps, prep, conf = L.ps, L.prep, L.conf
assert T.LOCK == L.LOCK_DATE
SAME = ("outcome", "reason", "estimate", "lo", "hi", "condition_number", "windows_with_slope", "dropped", "n_windows")
ALL, WANT, CAP, STEP = 15, 15, 6000, 15


def one_row(item):
    """The first ALL replications of a row, then only those that reach the
    regression, until WANT of them are compared (at most CAP replications)."""
    i, row, scen, noise, devs = item
    lam = 0.0 if "λ = 0" in scen else L.START[L.process(scen)]
    rng = np.random.default_rng(20301101 + i)                   # a development seed
    seen, done, reached = {}, 0, 0
    while done < ALL or (reached < WANT and done < CAP):
        sim = ps.simulate(rng, STEP * devs, lam, ps.SC[scen], groups=STEP)
        obs = ps.measure(rng, sim, *ps.NOISE[noise], ps.SC[scen])
        rel, s_obs = L.as_dates(sim["rel"]), L.check5(obs["s_obs"])
        for k in range(STEP):
            rows = np.arange(k * devs, (k + 1) * devs)
            got = conf.run_h1(*L.records(rel, sim, obs, s_obs, rows))[0]
            gate = "gate" in got["reason"]
            done += 1
            if done > ALL and (gate or reached >= WANT):
                continue
            reached += not gate
            raw, used = T.to_raw(dict(sim, rel=rel), obs, rows, L.BOUND)
            inside = sim["valid"][rows] & (rel[rows] < ps.YEARS)
            assert np.abs(used - rel[rows])[inside].max() < 1e-12, "dates differ"
            p = prep.prepare(None, raw=raw)
            want = conf.run_h1(p["capability"], p["boundaries"])[0]
            for key in SAME:
                a, b = got.get(key), want.get(key)
                assert a == b or (isinstance(a, float) and isinstance(b, float) and abs(a - b) <= 1e-8 * max(1, abs(b))), \
                    (row, done, key, a, b)
            seen[got["outcome"]] = seen.get(got["outcome"], 0) + 1
    return row, reached, seen


def test_pass_rule():
    n = 30000
    lim = ps.pass_count(n)
    assert L.judge(lim, n) == "pass" and L.judge(lim + 1, n) == "FAIL"
    assert L.judge(0, 0) == "not assessable" and L.judge(1, 3000) == "pass (reduced power)"
    assert L.lock_condition(["pass", "pass (reduced power)"])
    for bad in ("FAIL", "not assessable"):
        assert not L.lock_condition(["pass", bad])
    assert not L.lock_condition([])


def test_chunks_are_reproducible_and_distinct():
    i, row, scen, noise, devs = next(r for r in L.ROWS if r[1] == "H1-13")
    job = lambda c: (i, c, scen, noise, devs, 0.9, 5, 40)
    a, b, c = L.chunk(job(0)), L.chunk(job(0)), L.chunk(job(1))
    assert a == b and a[2:] != c[2:] and sum(a[2].values()) == 40


def test_the_grid_covers_every_h1_row():
    assert len(L.ROWS) == 41 and set(L.RUNS) == {r[1] for r in L.ROWS}
    assert all(n % L.CHUNK == 0 and n >= ps.MIN_DENOM for n in L.RUNS.values())


if __name__ == "__main__":
    for name, f in sorted(globals().items()):
        if name.startswith("test_"):
            f()
            print("ok", name)
    total, low = {}, []
    with ProcessPoolExecutor(max_workers=max(1, min(8, (os.cpu_count() or 2) // 2))) as ex:
        for row, reached, seen in ex.map(one_row, reversed(L.ROWS)):
            low.append((reached, row))
            for k, v in seen.items():
                total[k] = total.get(k, 0) + v
    assert set(total) == set(L.OUTCOMES), total
    assert min(low)[0] >= WANT, sorted(low)[:3]
    print("PASS: %d replications of the 41 H1 rows give the same H1 result as the full pipeline: %s; at least %d "
          "in every row reach the regression" % (sum(total.values()), dict(sorted(total.items())), min(low)[0]))
