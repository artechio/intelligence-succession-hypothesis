"""Checks 02-model/lock_q1_v09.py and the redesigned Q1 (v0.9):

1. confirmatory.run_q1 and the grid's target give the same outcome, estimate,
   bounds, version speeds, qualifying developers and target as q1_reference.py,
   written from the pre-registration's text alone by an agent that did not see
   this code;
2. they agree with the full pipeline (raw records, prepare.py, confirmatory.py);
3. with one suite version, they agree with the frozen simulator's old Q1;
4. multiplying or shifting one version's figures changes nothing;
5. the pass rule and the report.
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
        out = list(ex.map(one_row, rows))
    for o in out:
        if o[3]:
            print("%s DISAGREES: %s" % (o[0], o[3]))
    assert not any(o[3] for o in out) and min(o[2] for o in out) >= WANT, [o[:3] for o in out if o[2] < WANT]
    print("PASS: %d rows, %d replications compared, at least %d with an estimate in every row" % (len(out), sum(o[1] for o in out), WANT))
