"""Checks 02-model/lock_heldout_v084.py, the held-out lock grid v0.8.4:

1. its table is the critic's, read again from HELDOUT_ROWS_v0.8.4.md;
2. on its rows, the two grid programs give the same result as the full pipeline
   (raw records, prepare.py, confirmatory.py), with the checks of test_lock_h1.py
   and test_lock_q1.py. PRINTS ONLY WHETHER THEY AGREE: no outcome and no count of
   outcomes is shown, because the grid's rule forbids seeing one before its run;
3. its pass rule, its report and the formula for the numbers of replications.

    python 04-analysis/tests/test_lock_heldout.py
"""
import ast
import os
import sys
import tempfile
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(Path(__file__).resolve().parent), str(ROOT / "02-model")]
import lock_heldout_v084 as G  # noqa: E402
import test_lock_h1 as TH  # noqa: E402
import test_lock_q1 as TQ  # noqa: E402

for _i, _name, _test, _sc, _noise, _devs in G.ROWS:             # in every worker process
    if _name in G.LAMBDA:
        (G.h1.START if _test == "H1" else {})[G.h1.process(_name)] = G.LAMBDA[_name][0]
        if _test == "Q1":
            G.q1.LAMBDA[G.h1.process(_name)] = G.LAMBDA[_name]


def one_row(row):
    i, name, test, _, noise, devs = row
    try:
        out = (TH if test == "H1" else TQ).one_row((1000 + i, name, name, noise, devs))
    except AssertionError:
        return name, False, 0, 0                                # the values are not shown
    return name, True, sum(out[-1].values()), out[1]


def test_table_is_the_critics():
    lines = (ROOT / "02-model" / "HELDOUT_ROWS_v0.8.4.md").read_text(encoding="utf-8").splitlines()
    want = [[c.strip() for c in x.strip("|").split("|")] for x in lines if x.startswith("| CH-")]
    assert [(r[0], r[1][:2], ast.literal_eval(r[2].strip("`")), r[3], int(r[4])) for r in want] == list(G.TABLE)
    assert {r[0] for r in G.TABLE if "selective" in r[2]} == set(G.REPORTED)


def test_formula():
    f = G.runs_for
    assert f(1, "H1") == f(0.99, "Q1") - 5000 == 30000 and f(0.5, "H1") == 60000 and f(0.3, "H1") == 100000
    assert f(0, "H1") == f(0.005, "H1") == 3500000 and f(0.001, "Q1") == 24000000 and f(0.002, "Q1") == 15000000


def test_report_and_verdict():
    old, no = (G.LAMBDA, G.RUNS), G.conf.NOT_ID
    names = [r[1] for r in G.ROWS]
    G.LAMBDA, G.RUNS = {n: (0.5, 0, 0) for n in names}, dict.fromkeys(names, 30000)
    try:
        def text(h=700, bad=(700, 700, 700, 700), ident=30000, reported=9000):
            got = {}
            for i, name, test, _, _, _ in G.ROWS:
                k = reported if name in G.REPORTED else h
                c = ({"supported": k, "inconclusive": ident - k, no: 30000 - ident} if test == "H1" else
                     {"supported": 0, "contradicted": 0, "inconclusive": ident, no: 30000 - ident})
                got[str(i)] = [[c, {}, 0.0] if test == "H1" else [c, list(bad)]]
            with tempfile.TemporaryDirectory() as t:
                G.write(Path(t) / "x.md", got, "0" * 40)
                return (Path(t) / "x.md").read_text(encoding="utf-8")
        lim = G.ps.pass_count(30000)
        a = text(h=lim, bad=[lim] * 4)
        assert "grid: met.** 24 tested rates; 24 pass, 0 fail, 0 not assessable" in a and a.count("above the limit") == 4
        assert "NOT MET" in text(h=lim + 1) and "H1 rows alone: not met. Q1 rows alone: met" in text(h=lim + 1)
        for r in range(4):
            b = text(bad=[lim + (j == r) for j in range(4)])
            assert "NOT MET" in b and "4 fail" in b and "H1 rows alone: met. Q1 rows alone: not met" in b
        z = text(h=0, bad=[0] * 4, ident=0, reported=0)
        assert "NOT MET" in z and "12 not assessable" in z
    finally:
        G.LAMBDA, G.RUNS = old


if __name__ == "__main__":
    for name, f in sorted(globals().items()):
        if name.startswith("test_"):
            f()
            print("ok", name)
    # since v0.9 (Q1 redesigned) without CH-6 and CH-8, whose suite versions change
    # scale: the grid's Q1 there is the old one (checked until 172fdf1)
    rows = [r for r in G.ROWS if r[1] in G.LAMBDA and not (r[2] == "Q1" and r[3].get("turnover"))]
    assert len(rows) == 8
    with ProcessPoolExecutor(max_workers=max(1, min(10, (os.cpu_count() or 2) - 4))) as ex:
        out = list(ex.map(one_row, rows))
    for name, ok, n, reached in out:
        print("%s: %s (%d replications, %d with an estimate)" % (name, "agrees with the full pipeline" if ok else "DISAGREES", n, reached))
    assert rows and all(o[1] for o in out)
    print("PASS: %d rows" % len(out))
