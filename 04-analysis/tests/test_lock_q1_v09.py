"""Checks 02-model/lock_q1_v09.py and the redesigned Q1 (v0.9):

1. confirmatory.run_q1 and the grid's target give the same outcome, estimate,
   bounds, version speeds, qualifying developers and target as q1_reference.py,
   written from the pre-registration's text alone by an agent that did not see
   this code;
2. they agree with the full pipeline (raw records, prepare.py, confirmatory.py);
3. with one suite version, they agree with the frozen simulator's old Q1;
4. multiplying or shifting one version's figures changes nothing;
5. hand-made cases: an average speed that is not positive, a developer that adds to
   the speed and then drops out, one that has too few models and adds nothing;
6. the grid program's counts of a block equal a recount with q1_reference.py that
   fits every replication, without the program's shortcuts;
7. the pass rule and the report.
PRINTS ONLY WHETHER THEY AGREE: the grid's rule forbids seeing an outcome or an
error count before its run.

    python 04-analysis/tests/test_lock_q1_v09.py
"""
import os
import sys
import tempfile
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(Path(__file__).resolve().parent), str(ROOT / "02-model")]
import lock_q1_v09 as N  # noqa: E402  (first: sets one thread per process)
import numpy as np  # noqa: E402
import q1_reference as REF  # noqa: E402
import test_against_simulation as T  # noqa: E402

ps, conf, prep, q1 = N.ps, N.conf, N.conf.prep, N.q1
WANT, CAP, STEP, PIPE = 12, 40000, 100, 3


def near(a, b):
    return (a is None and b is None) or (a is not None and b is not None and abs(a - b) <= 1e-6 * max(1, abs(b)))


def models(t, use, y, seg, rows):
    return {"dev%02d" % d: [(float(t[r, j]), float(y[r, j]), "v%d" % seg[r, j]) for j in np.nonzero(use[r])[0]]
            for d, r in enumerate(rows)}


def one_row(row):
    """(row, compared, reached an estimate, first difference or "")"""
    i, name, sc, noise, devs, lam = row
    keep = conf.q1_exclusion, conf.q1_exclusion_summary, conf.q1_without_rule
    rng = np.random.default_rng([20851225, i])                  # a development seed
    done = passed = compared = 0
    while passed < WANT and done < CAP:
        N.fast()
        sim, obs, t, use = q1.draw(rng, STEP, devs, lam, noise, sc)
        enough = q1.can_qualify(t, use, sim["seg"]).reshape(STEP, devs).sum(1) >= conf.MIN_DEVS
        for k in range(STEP):
            done += 1
            if passed >= WANT or (done > 5 and not enough[k]):
                continue
            rows = np.arange(k * devs, (k + 1) * devs)
            meas, true = obs["measured"], sim["true_c_rel"]
            got = conf.run_q1(q1.records(t, use, meas, sim["seg"], rows))
            m = models(t, use, meas, sim["seg"], rows)
            ref = REF.run(m)
            compared += 1
            if got["outcome"] != ref["outcome"] or not all(near(got[f], ref[f]) for f in ("estimate", "lo", "hi")):
                return name, compared, passed, "outcome, estimate or bounds"
            if any((ref["g"].get(u) is not None) != v["qualifies"] for u, v in got["units"].items()):
                return name, compared, passed, "qualifying developers"
            if got["outcome"] == conf.NOT_ID:
                continue
            passed += 1
            if set(got["version_speeds"]) != set(ref["speeds"]) or not all(near(b, ref["speeds"][v]) for v, b in got["version_speeds"].items()):
                return name, compared, passed, "speeds"
            g = N.realised(t, use, true, sim["seg"], rows, got["units"])
            if not near(g, REF.target(m, models(t, use, true, sim["seg"], rows), [u for u, v in got["units"].items() if v["qualifies"]])):
                return name, compared, passed, "target"
            f = np.where(sim["seg"] == sim["seg"][rows][use[rows]].max(), 2.3, 1.0)
            moved = conf.run_q1(q1.records(t, use, meas * f + 4 * (f > 1), sim["seg"], rows))
            if moved["outcome"] != got["outcome"] or not near(moved["estimate"], got["estimate"]):
                return name, compared, passed, "scaling a version"
            if not sc.get("turnover"):
                old = ps.analyse_q1(dict(sim, rel=t), obs, rows)
                if old["outcome"] != got["outcome"] or not all(near(got[a], old[a]) for a in ("estimate", "lo", "hi")) or not near(g, old["realised"]):
                    return name, compared, passed, "frozen simulator, one version"
            if passed <= PIPE:
                conf.q1_exclusion, conf.q1_exclusion_summary, conf.q1_without_rule = keep
                raw, _ = T.to_raw(dict(sim, rel=t), obs, rows, N.h1.BOUND)
                full = conf.run_q1(prep.prepare(None, raw=raw)["capability"])
                N.fast()
                if full["outcome"] != got["outcome"] or not all(near(full[a], got[a]) for a in ("estimate", "lo", "hi")):
                    return name, compared, passed, "full pipeline"
    conf.q1_exclusion, conf.q1_exclusion_summary, conf.q1_without_rule = keep
    return name, compared, passed, ""


def recount(row):
    """The counts of N.chunk for one small block, again, with REF alone."""
    i, name, sc, noise, devs, lam = row
    reps = 100
    _, _, count, bad = N.chunk((i, 0, 20851226, reps))
    rng = np.random.default_rng([20851226, i, 0])
    want, wrong, done = dict.fromkeys(N.OUTCOMES, 0), [0] * 4, 0
    while done < reps:
        m = min(max(1, 4000 // devs), reps - done)
        sim, obs, t, use = q1.draw(rng, m, devs, lam, noise, sc)
        done += m
        for k in range(m):
            rows = np.arange(k * devs, (k + 1) * devs)
            y = models(t, use, obs["measured"], sim["seg"], rows)
            r = REF.run(y)
            want[r["outcome"]] += 1
            if r["outcome"] != conf.NOT_ID:
                g = REF.target(y, models(t, use, sim["true_c_rel"], sim["seg"], rows), [u for u, v in r["g"].items() if v is not None])
                for j, x in enumerate((r["outcome"] == "supported" and g <= 0.105, r["outcome"] == "contradicted" and g >= 0.105,
                                       r["lo"] > g, r["hi"] < g)):
                    wrong[j] += int(x)
    return name, count == want and bad == wrong, wrong


def both(devs):
    """run_q1 and REF.run on {developer: [(t, figure, version number)]}, checked to agree."""
    n = max(len(p) for p in devs.values())
    t, y, seg, use = np.zeros((len(devs), n)), np.zeros((len(devs), n)), np.zeros((len(devs), n), int), np.zeros((len(devs), n), bool)
    for d, p in enumerate(devs.values()):
        for j, (a, b, v) in enumerate(p):
            t[d, j], y[d, j], seg[d, j], use[d, j] = a, b, v, True
    rows = np.arange(len(devs))
    a, b = conf.run_q1(q1.records(t, use, y, seg, rows)), REF.run(models(t, use, y, seg, rows))
    assert a["outcome"] == b["outcome"] and all(near(a[f], b[f]) for f in ("estimate", "lo", "hi"))
    assert set(a["version_speeds"]) == set(b["speeds"]) and all(near(x, b["speeds"][v]) for v, x in a["version_speeds"].items())
    return a


def test_average_speed_by_hand():
    def path(g, slope, n=10, v=0):
        return [(x, slope * float(np.exp(g * (x - 2.5)) - 1) / g + 0.02 * (-1) ** j, v) for j, x in enumerate(np.linspace(0.3, 2.4, n) + 2.2 * v)]
    up = {"dev%02d" % d: path(0.1 + 0.05 * d, 2.0 + 0.1 * d) for d in range(4)}
    a = both(up)
    assert a["outcome"] != conf.NOT_ID and a["n_units"] == 4
    # the second version falls on average: not identifiable, although the first is fine
    down = {u: p + path(0.2, -1.0, v=1) for u, p in up.items()}
    b = both(down)
    assert b["outcome"] == conf.NOT_ID and b["reason"] == conf.NO_SPEED and b["version_speeds"]["v1"] < 0 < b["version_speeds"]["v0"]
    # one falling developer lowers the speed, drops out, and the speed is not computed again
    c = both(dict(up, dev04=path(0.2, -1.0)))
    x = [np.array(p) for p in list(up.values()) + [path(0.2, -1.0)]]
    s = [((p[:, 0] - p[:, 0].mean()) @ p[:, 1], ((p[:, 0] - p[:, 0].mean()) ** 2).sum()) for p in x]
    assert c["n_units"] == 4 and not c["units"]["dev04"]["qualifies"]
    assert abs(c["version_speeds"]["v0"] - sum(q[0] for q in s) / sum(q[1] for q in s)) < 1e-9
    assert abs(c["version_speeds"]["v0"] - a["version_speeds"]["v0"]) > 0.1
    # five models are too few: the developer adds nothing
    e = both(dict(up, dev04=path(0.2, -9.0, n=5)))
    assert e["version_speeds"] == a["version_speeds"] and near(e["estimate"], a["estimate"])


def test_rows():
    assert len(N.KNOWN) == 53 and len({r[1] for r in N.ROWS}) == len(N.ROWS)
    text = (ROOT / "02-model" / "LOCK_GRID_Q1_v0.9.md").read_text(encoding="utf-8")
    for i, name, sc, noise, devs, lam in N.ROWS[:53]:
        assert "| %d | %s | `%r` | %s | %d | %.4f |" % (i, name, sc, noise, devs, lam) in text, name


def test_report_and_verdict():
    old, no = N.RUNS, conf.NOT_ID
    N.RUNS = {r[1]: 30000 for r in N.ROWS}
    rows, N.ROWS = N.ROWS, [r[:5] + (r[5] or 0.5,) for r in N.ROWS]
    try:
        def text(bad, ident=30000, row="S5"):
            got = {}
            for r in N.ROWS:
                hit = r[1] == row
                n = ident if hit else 30000
                got[str(r[0])] = [[{"supported": 0, "contradicted": 0, "inconclusive": n, no: 30000 - n}, bad if hit else [0] * 4]]
            with tempfile.TemporaryDirectory() as d:
                N.write(Path(d) / "x.md", got, "0" * 40)
                return (Path(d) / "x.md").read_text(encoding="utf-8")
        lim = ps.pass_count(30000)
        assert "Q1: met.**" in text([lim] * 4)
        for j in range(4):
            a = text([lim + (j == x) for x in range(4)])
            assert "Q1: NOT MET.**" in a and "1 fail" in a and "Rows not passed: S5." in a
        assert "Q1: NOT MET.**" in text([0] * 4, ident=0) and "2 not assessable" in text([0] * 4, ident=0)
    finally:
        N.RUNS, N.ROWS = old, rows


if __name__ == "__main__":
    for name, f in sorted(globals().items()):
        if name.startswith("test_"):
            f()
            print("ok", name)
    rows = [r for r in N.ROWS if r[5] is not None]
    rows.sort(key=lambda r: r[1] not in ("Q1-15", "Q1-24", "HO7-4", "HO7-6"))
    with ProcessPoolExecutor(max_workers=max(1, min(12, (os.cpu_count() or 2) - 4))) as ex:
        again = ex.map(recount, rows)
        out = list(ex.map(one_row, rows))
        again = list(again)
    for o in out:
        if o[3]:
            print("%s DISAGREES: %s" % (o[0], o[3]))
    assert not any(o[3] for o in out) and min(o[2] for o in out) >= WANT, [o[:3] for o in out if o[2] < WANT]
    assert all(o[1] for o in again), ["%s: counts differ" % o[0] for o in again if not o[1]]
    assert all(sum(o[2][j] for o in again) for j in range(4)), "a kind of error never occurs in the recount"
    print("grid program: the counts of 100 replications in each of %d rows equal the recount" % len(again))
    print("PASS: %d rows, %d replications compared, at least %d with an estimate in every row" % (len(out), sum(o[1] for o in out), WANT))
