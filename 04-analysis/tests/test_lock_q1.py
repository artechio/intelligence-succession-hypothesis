"""Checks 02-model/lock_q1_v082.py, the v0.8.2 lock-grid simulator for Q1.
Since v0.9 only in its rows with ONE suite version: Q1 was redesigned, and with
several versions the current confirmatory.py differs from that grid's on purpose
(all 37 rows were checked until 172fdf1; the new Q1: test_lock_q1_v09.py):

1. on calendar-day dates it gives the same outcome, estimate, bounds and realised
   g as the frozen simulator's own Q1 (power_simulation.analyse_q1) given the
   same dates, in every replication, including those its first check sets aside;
2. it gives the same Q1 result as the full pipeline: raw records in the 03-data
   schema, prepare.py, confirmatory.py;
3. switching off the slow figures changes no simulated draw;
4. a block's draws depend only on (seed, row, block), and the row list is complete.

    python 04-analysis/tests/test_lock_q1.py
"""
import os
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

sys.dont_write_bytecode = True
sys.path[:0] = [str(Path(__file__).resolve().parent), str(Path(__file__).resolve().parents[2] / "02-model")]
import lock_q1_v082 as L  # noqa: E402  (first: sets one thread per process)
import numpy as np  # noqa: E402
import test_against_simulation as T  # noqa: E402

ps, conf, prep = L.ps, L.conf, L.conf.prep
assert T.LOCK == L.h1.LOCK_DATE
ALL, WANT, PIPE, CAP = 30, 15, 6, 40000        # replications a row: all of the first 30; then until 15 pass the gate


def near(a, b):
    return a is None and b is None or (a is not None and b is not None and abs(a - b) <= 1e-8 * max(1, abs(b)))


def one_row(item):
    i, row, scen, noise, devs = item
    lam, sc = L.LAMBDA[L.h1.process(scen)][0], ps.SC[scen]
    rng = np.random.default_rng(20311201 + i)                  # a development seed
    exclusion = conf.q1_exclusion, conf.q1_exclusion_summary, ps.true_g
    seen, done, passed, piped, step = {}, 0, 0, 0, 100
    while done < ALL or (passed < WANT and done < CAP):
        L.fast()
        sim, obs, t, use = L.draw(rng, step, devs, lam, noise, sc)
        enough = L.can_qualify(t, use, sim["seg"]).reshape(step, devs).sum(1) >= conf.MIN_DEVS
        for k in range(step):
            done += 1
            if done > ALL and (passed >= WANT or not enough[k]):
                continue
            rows = np.arange(k * devs, (k + 1) * devs)
            recs = L.records(t, use, obs["measured"], sim["seg"], rows)
            got = conf.run_q1(recs)
            want = ps.analyse_q1(dict(sim, rel=t), obs, rows)
            assert enough[k] or want["outcome"] == got["outcome"] == conf.NOT_ID, (row, done)
            assert got["outcome"] == want["outcome"] and all(near(got[f], want[f]) for f in ("estimate", "lo", "hi")), (row, done)
            if got["outcome"] != conf.NOT_ID:
                g = L.realised(t, use, sim["true_c_rel"], sim["seg"], rows, got["units"])
                assert near(g, want["realised"]), (row, done, g, want["realised"])
                passed += 1
            seen[got["outcome"]] = seen.get(got["outcome"], 0) + 1
            if piped < PIPE and (got["outcome"] != conf.NOT_ID or done <= 2):
                conf.q1_exclusion, conf.q1_exclusion_summary = exclusion[:2]
                raw, used = T.to_raw(dict(sim, rel=t), obs, rows, L.h1.BOUND)
                inside = sim["valid"][rows] & (t[rows] < ps.YEARS)
                assert np.abs(used - t[rows])[inside].max() < 1e-12, "dates differ"
                full = conf.run_q1(prep.prepare(None, raw=raw)["capability"])
                assert full["outcome"] == got["outcome"] and all(near(full[f], got[f]) for f in ("estimate", "lo", "hi")), (row, done)
                piped += 1
                L.fast()
    conf.q1_exclusion, conf.q1_exclusion_summary, ps.true_g = exclusion
    return row, passed, piped, seen


def test_switching_off_slow_figures_changes_no_draw():
    sc, old = ps.SC[next(r for r in L.ROWS if r[1] == "Q1-14")[2]], ps.true_g
    a = ps.simulate(np.random.default_rng(4), 200, 0.67, sc, groups=20)
    keep = conf.q1_exclusion, conf.q1_exclusion_summary
    L.fast()
    b = ps.simulate(np.random.default_rng(4), 200, 0.67, sc, groups=20)
    conf.q1_exclusion, conf.q1_exclusion_summary = keep
    ps.true_g = old
    assert all(np.array_equal(a[k], b[k]) for k in a if k not in ("n", "g_true", "g_whole")) and a["g_true"].any()


def test_blocks_and_rows():
    assert len(L.ROWS) == 37 and set(L.RUNS) == {r[1] for r in L.ROWS}
    assert all(n % L.CHUNK == 0 and n >= ps.MIN_DENOM for n in L.RUNS.values())
    i, row, scen, noise, devs = next(r for r in L.ROWS if r[1] == "Q1-1")
    keep = conf.q1_exclusion, conf.q1_exclusion_summary, ps.true_g
    a, b, c = (L.chunk((i, x, scen, noise, devs, 0.67, 5, 60)) for x in (0, 0, 1))
    conf.q1_exclusion, conf.q1_exclusion_summary, ps.true_g = keep
    assert a == b and a[2:] != c[2:] and sum(a[2].values()) == 60


if __name__ == "__main__":
    for name, f in sorted(globals().items()):
        if name.startswith("test_"):
            f()
            print("ok", name)
    total, low, pipes = {}, [], 0
    with ProcessPoolExecutor(max_workers=max(1, min(8, (os.cpu_count() or 2) // 2))) as ex:
        for row, passed, piped, seen in ex.map(one_row, [r for r in L.ROWS if not ps.SC[r[2]].get("turnover")]):
            low.append((passed, row))
            pipes += piped
            for k, v in seen.items():
                total[k] = total.get(k, 0) + v
    assert len(low) == 13 and set(total) >= set(L.OUTCOMES) - {conf.NOT_ID}, total
    assert min(low)[0] >= WANT, sorted(low)[:3]
    print("PASS: %d replications of the 13 Q1 rows with one suite version equal the frozen simulator's Q1 on calendar dates: %s; at least %d in "
          "every row pass the gate; %d also equal the full pipeline" % (sum(total.values()), dict(sorted(total.items())), min(low)[0], pipes))
