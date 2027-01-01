"""Targeted test of the period fix in prepare.py (rules: BRIDGE_H1_PERIODS.md).

    python 02-model/bridge_h1_periods.py out.md
"""
import itertools
import subprocess
import sys
import types
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from datetime import date, timedelta
from pathlib import Path

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "04-analysis" / "tests"), str(ROOT / "02-model")]
import lock_h1_v081 as L  # noqa: E402  (first: one thread per process)
import numpy as np  # noqa: E402
import test_against_simulation as T  # noqa: E402

ps, prep, conf = L.ps, L.prep, L.conf
SEED, REPS, REACH, CAP, STEP = 20371227, 4, 2, 3000, 10
NEW = 'groups.setdefault((m["period_end"], "" if q == "H" else m["period_start"]), []).append(m)'
OLD = 'groups.setdefault(m["period_end"], []).append(m)'
PUBLISHED = ("before", "after", "same day, id first", "same day, id last")
CASES = list(itertools.product(("inside", "earlier"), PUBLISHED, ("ahead", "behind")))
REVISIONS = list(itertools.product(("same",), PUBLISHED, ("ahead", "behind")))
SAME = ("outcome", "reason", "estimate", "lo", "hi", "condition_number", "windows_with_slope", "dropped", "n_windows")


def reverted():
    path = ROOT / "03-data" / "scripts" / "prepare.py"
    text = path.read_text(encoding="utf-8")
    assert text.count(NEW) == 1 and text.count(OLD) == 0
    mod = types.ModuleType("prepare_reverted")
    mod.__file__ = str(path)
    exec(compile(text.replace(NEW, OLD), "prepare_reverted", "exec"), mod.__dict__)
    return mod


REV = reverted()


def add(raw, case):
    """The raw records with one more figure next to each S and K figure."""
    start, published, place = case
    out = []
    for m in raw["measurements"]:
        a, pub = date.fromisoformat(m["period_start"]), date.fromisoformat(m["published_date"])
        a += timedelta(days={"inside": 30, "earlier": -60, "same": 0}[start])
        pub += timedelta(days={"before": -10, "after": 10}.get(published, 0))
        v = float(m["value"])
        v = (0.9 if v < 0.5 else 0.02) if m["series_id"].startswith("S_") else 1000 * v
        x = dict(m, record_id=("zz" if published.endswith("last") else "00") + m["record_id"],
                 period_start=a.isoformat(), published_date=pub.isoformat(), value=repr(v))
        out += [x, m] if place == "ahead" else [m, x]
    return dict(raw, measurements=out)


def boundaries(module, raw, vintage):
    log = []
    lock = L.LOCK_DATE
    roots = {d["developer_id"]: d["developer_id"] for d in raw["developers"]}
    return module.prepare_measurements(raw, lock, L.BOUND, roots, vintage, set(prep.TAGS), log), log


def h1(cap, bnd):
    r = conf.run_h1(cap, bnd)[0]
    return {k: r.get(k) for k in SAME}


def wins(case, vintage):
    """Does the extra figure win if both are taken for one period?"""
    return (case[1] in ("before", "same day, id first")) == (vintage == "first")


def one_row(item):
    i, row, scen, noise, devs = item
    conf.reliability = lambda recs, Mz: None          # descriptive only, and slow
    lam = 0.0 if "λ = 0" in scen else L.LAMBDA[L.process(scen)][0]
    rng = np.random.default_rng([SEED, i])
    n, looked, reached = Counter(), 0, 0
    while n["replications"] < REPS or (reached < REACH and looked < CAP):
        sim = ps.simulate(rng, STEP * devs, lam, ps.SC[scen], groups=STEP)
        obs = ps.measure(rng, sim, *ps.NOISE[noise], ps.SC[scen])
        rel, s_obs = L.as_dates(sim["rel"]), L.check5(obs["s_obs"])
        for k in range(STEP):
            rows = np.arange(k * devs, (k + 1) * devs)
            looked += 1
            gate = "gate" in L.conf.run_h1(*L.records(rel, sim, obs, s_obs, rows))[0]["reason"]
            if n["replications"] >= REPS and (gate or reached >= REACH):
                continue
            if n["replications"] >= REPS - REACH and gate and reached < REACH and looked < CAP:
                continue                              # keep places for replications that reach the regression
            n["replications"] += 1
            reached += not gate
            raw = T.to_raw(dict(sim, rel=rel), obs, rows, L.BOUND)[0]
            cap = prep.prepare(None, raw=raw)["capability"]
            for vintage in ("first", "latest"):
                clean, _ = boundaries(prep, raw, vintage)
                base = h1(cap, clean)
                n["c1 compared"] += 1
                n["c1 different"] += boundaries(REV, raw, vintage)[0] != clean
                for case in CASES:
                    more = add(raw, case)
                    extra = {m["record_id"] for m in more["measurements"]} - {m["record_id"] for m in raw["measurements"]}
                    got, log = boundaries(prep, more, vintage)
                    logged = {x["record_id"] for x in log if x["rule"] == "3.4" and x["decision"] == "exclude" and "aligned" in x["reason"]}
                    n["c2 compared"] += 1
                    n["c2 extra figures"] += len(extra)
                    n["c2 boundaries different"] += got != clean
                    n["c2 H1 different"] += h1(cap, got) != base
                    n["c2 log different"] += logged != extra
                    old, _ = boundaries(REV, more, vintage)
                    if wins(case, vintage):
                        n["c4 wins"] += 1
                        n["c4 wins, not seen"] += old == clean
                        o = h1(cap, old)["outcome"]
                        n["c4 outcome changed"] += o != base["outcome"]
                        n["c4 had an estimate"] += base["outcome"] != conf.NOT_ID
                        n["c4 estimate lost"] += base["outcome"] != conf.NOT_ID and o == conf.NOT_ID
                    else:
                        n["c4 loses"] += 1
                        n["c4 loses, different"] += old != clean
                for case in REVISIONS:
                    more = add(raw, case)
                    got = boundaries(prep, more, vintage)[0]
                    n["c3 compared"] += 1
                    n["c3 different"] += got != boundaries(REV, more, vintage)[0]
                    n["c3 revision used"] += got != clean
                    n["c3 wrong one used"] += (got != clean) != wins(case, vintage)
    return row, n, reached


def main():
    git = lambda *a: subprocess.run(["git", "-C", str(ROOT), *a], capture_output=True, text=True).stdout.strip()  # noqa: E731
    assert not git("status", "--porcelain"), "the working tree is not clean"
    with ProcessPoolExecutor(max_workers=6) as ex:
        res = list(ex.map(one_row, reversed(L.ROWS)))
    t = sum((r[1] for r in res), Counter())
    ok = {1: t["c1 different"] == 0, 2: t["c2 boundaries different"] + t["c2 H1 different"] + t["c2 log different"] == 0,
          3: t["c3 different"] == 0, 4: t["c4 wins"] > 0 and t["c4 wins, not seen"] + t["c4 loses, different"] == 0}
    word = lambda k: "**met**" if ok[k] else "**NOT MET**"  # noqa: E731
    text = ["# Results: targeted test of the period fix", "",
            "Generated by `02-model/bridge_h1_periods.py` at commit `%s`; seed %d. Rules: [`BRIDGE_H1_PERIODS.md`](BRIDGE_H1_PERIODS.md)." % (git("rev-parse", "--short", "HEAD"), SEED), "",
            "%d rows, %d replications; fewest per row that reach the regression: %d." % (len(res), t["replications"], min(r[2] for r in res)), "",
            "| Criterion | Compared | Differences | |", "|---|---|---|---|",
            "| 1. Grid's data, current and reverted code | %d | %d | %s |" % (t["c1 compared"], t["c1 different"], word(1)),
            "| 2. Extra figures for other periods: boundary records / H1 result / log | %d (%d extra figures) | %d / %d / %d | %s |" % (
                t["c2 compared"], t["c2 extra figures"], t["c2 boundaries different"], t["c2 H1 different"], t["c2 log different"], word(2)),
            "| 3. Real revisions, current and reverted code | %d | %d | %s |" % (t["c3 compared"], t["c3 different"], word(3)),
            "| 4. Reverted code: extra figure wins, defect not seen / does not win, but differs | %d / %d | %d / %d | %s |" % (
                t["c4 wins"], t["c4 loses"], t["c4 wins, not seen"], t["c4 loses, different"], word(4)), "",
            "With the reverted code, where the extra figure wins, H1's outcome changed in %d of %d comparisons. H1 had an estimate in %d of them and lost it in %d." % (
                t["c4 outcome changed"], t["c4 wins"], t["c4 had an estimate"], t["c4 estimate lost"]), "",
            "Real revisions: the extra figure was used in %d of %d comparisons; the wrong one of the two in %d." % (
                t["c3 revision used"], t["c3 compared"], t["c3 wrong one used"])]
    Path(sys.argv[1]).write_text("\n".join(text) + "\n", encoding="utf-8", newline="\n")
    print("\n".join(text))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
