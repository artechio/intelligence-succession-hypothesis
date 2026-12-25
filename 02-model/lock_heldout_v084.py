"""The held-out lock grid v0.8.4, H1 and Q1 (rules, rows: LOCK_GRID_HELDOUT_v0.8.4.md).

The rows are the critic's (HELDOUT_ROWS_v0.8.4.md). Every replication is made and
judged by the programs of the two other grids, lock_h1_v081.py and
lock_q1_v082.py, unchanged; this file adds the rows, lambda, the numbers of
replications, the seed and the report.

    python 02-model/lock_heldout_v084.py --calibrate            # lambda, before the freeze
    python 02-model/lock_heldout_v084.py --pilot                # numbers of replications; prints no outcome
    python 02-model/lock_heldout_v084.py --smoke                # does every row run? prints no outcome
    python 02-model/lock_heldout_v084.py out.md raw.json        # the grid, once
    python 02-model/lock_heldout_v084.py --row CH-1             # one row again, compared with the committed counts
"""
import hashlib
import json
import math
import subprocess
import sys
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE))
import lock_q1_v082 as q1  # noqa: E402  (imports lock_h1_v081 first: one thread per process)
import numpy as np  # noqa: E402

h1, ps, conf = q1.h1, q1.ps, q1.conf
SEED, CHUNK, WORKERS = 20361224, 5000, 12
PILOT_SEED = 20841224                                    # a development seed
CAPS = {"H1": 3500000, "Q1": 24000000}
COUNTS = HERE / "lock_heldout_v084_counts.json"
FILES = ("02-model/lock_heldout_v084.py",) + q1.FILES

# the critic's table, in its order: (row, test, options, noise, developers)
TABLE = (
    ("CH-1", "H1", {'s_missing': 0.08, 's_missing_slow': 0.3, 'rho_zk_year': 0.65, 'k_sigma': 0.5, 'idio': 0.15}, "very precise", 20),
    ("CH-2", "H1", {'variant': 'industry shocks', 'release_timing': 1.3, 'designation_low': 0.25, 'idio': 0.2}, "precise", 18),
    ("CH-3", "H1", {'s_ar': -0.6, 's_mult': 2.0, 'rho_zk_year': 0.8, 'k_sigma': 0.6}, "very precise", 20),
    ("CH-4", "H1", {'variant': 'heterogeneous', 'turnover': 'scale', 'scale': (0.6, 1.5), 'gap': (1.2, 2.0), 'rho_zk_year': 0.7, 'k_sigma': 0.45}, "very precise", 20),
    ("CH-5", "Q1", {'variant': 'industry shocks', 'release_timing': 1.7, 'designation_low': 0.4, 'idio': 0.2}, "today", 20),
    ("CH-6", "Q1", {'turnover': 'scale', 'gap': (0.85, 1.4), 'scale': (0.4, 1.8), 'designation_miss': 0.15, 'release_timing': 1.2}, "today", 20),
    ("CH-7", "Q1", {'variant': 'smooth', 'idio': 0.3, 'release_timing': 1.5, 'designation_low': 0.35}, "precise", 20),
    ("CH-8", "Q1", {'variant': 'industry shocks', 'turnover': 'scale', 'gap': (1.3, 2.2), 'scale': (0.6, 1.6), 'designation_low': 0.3, 'release_timing': 0.8}, "precise", 20),
    ("CH-R1", "H1", {'selective': 0.15, 's_ar': 0.6, 's_missing_slow': 0.25, 'idio': 0.2}, "very precise", 20),
    ("CH-R2", "H1", {'selective': 0.1, 'release_timing': 1.3, 'rho_zk_year': 0.7, 'k_sigma': 0.5, 'idio': 0.2}, "very precise", 20),
)
REPORTED = ("CH-R1", "CH-R2")
ps.SC.update({r[0]: r[2] for r in TABLE})                # the scenarios are looked up by row name
ROWS = [(i, *r) for i, r in enumerate(TABLE, 1)]
LAMBDA = {         # row: (lambda, mean beta (H1) or population g (Q1) on 60 other populations, standard error)
    "CH-1": (0.4696, 0.4999, 0.0014),   # start 0.4592
    "CH-2": (0.6569, 0.4951, 0.0015),   # start 0.6709
    "CH-3": (0.3508, 0.5013, 0.0007),   # start 0.3514
    "CH-4": (0.4088, 0.4987, 0.0011),   # start 0.4092
    "CH-5": (0.7250, 0.1052, 0.0002),   # start 0.7244
    "CH-6": (0.6701, 0.1050, 0.0001),   # start 0.6682
    "CH-7": (0.4708, 0.1050, 0.0001),   # start 0.4674
    "CH-8": (0.7044, 0.1052, 0.0002),   # start 0.7072
    "CH-R1": (0.7003, 0.4967, 0.0017),   # start 0.6994
    "CH-R2": (0.4362, 0.4998, 0.0018),   # start 0.4217
}
RUNS = {"CH-1": 35000, "CH-2": 35000, "CH-3": 30000, "CH-4": 45000, "CH-5": 30000, "CH-6": 30000, "CH-7": 30000, "CH-8": 30000, "CH-R1": 35000, "CH-R2": 30000}


def block(job):
    """(row index, block, counts as in the grid of the row's test)."""
    i, c, name, test, noise, devs, lam, seed, reps = job
    return (h1 if test == "H1" else q1).chunk((i, c, name, noise, devs, lam, seed, reps))


def estimates(job):
    """How many replications of a block reach an estimate, and nothing else."""
    out = block(job)
    return job[0], job[8] - out[2][conf.NOT_ID]


# ---------------------------------------------------------------- lambda

def estimand(job):
    i, lam, seed = job
    _, _, test, sc, _, _ = ROWS[i - 1]
    return ps.true_estimands(lam, sc, seed=seed)[0 if test == "H1" else 1]


def start(row):
    """Bisection on population 1 between 0 and 1.6, 12 steps; None if the target
    is not between the values at the two ends."""
    i, _, test, sc, _, _ = row
    target = 0.5 if test == "H1" else conf.SESOI_Q1
    if not estimand((i, 0.0, 1)) < target < estimand((i, 1.6, 1)):
        return None
    return ps.solve_lam(target, "beta" if test == "H1" else "a", sc, lo=0.0, hi=1.6, iters=12)


def calibrate():
    """Two evaluations at the starting value -/+ 0.01 on populations 101-160,
    linear in between; the mean on populations 161-220 is a check only."""
    with ProcessPoolExecutor(max_workers=WORKERS) as ex:
        first = dict(zip([r[0] for r in ROWS], ex.map(start, ROWS)))
        rows = [r for r in ROWS if first[r[0]] is not None]

        def means(lams, seeds):
            v = np.array(list(ex.map(estimand, [(r[0], lams[r[0]], s) for r in rows for s in seeds], chunksize=4)))
            return dict(zip([r[0] for r in rows], v.reshape(len(rows), len(seeds))))
        lo = means({i: v - 0.01 for i, v in first.items() if v is not None}, range(101, 161))
        hi = means({i: v + 0.01 for i, v in first.items() if v is not None}, range(101, 161))
        new = {}
        for r in rows:
            i, t = r[0], 0.5 if r[2] == "H1" else conf.SESOI_Q1
            new[i] = round(first[i] - 0.01 + 0.02 * (t - lo[i].mean()) / (hi[i].mean() - lo[i].mean()), 4)
        out = means(new, range(161, 221))
    for r in ROWS:
        i = r[0]
        print('    "%s": %s' % (r[1], "NO LAMBDA IN RANGE" if first[i] is None else "(%.4f, %.4f, %.4f),   # start %.4f" % (
            new[i], out[i].mean(), out[i].std(ddof=1) / np.sqrt(60), first[i])))


# ---------------------------------------------------------------- numbers of replications

def runs_for(share, test):
    """The formula of the grid file."""
    if share <= 0:
        return CAPS[test]
    return min(CAPS[test], max(30000, math.ceil(30000 / share / CHUNK - 1e-9) * CHUNK))


def pilot():
    with ProcessPoolExecutor(max_workers=WORKERS) as ex:
        def count(rows, blocks):
            got = dict.fromkeys([r[0] for r in rows], 0)
            for i, n in ex.map(estimates, [(r[0], c, r[1], r[2], r[4], r[5], LAMBDA[r[1]][0], PILOT_SEED, CHUNK)
                                           for r in rows for c in blocks]):
                got[i] += n
            return got
        rows = [r for r in ROWS if r[1] in LAMBDA]
        a = count(rows, range(4))
        few = [r for r in rows if a[r[0]] < 100]
        b = count(few, range(4, 40)) if few else {}
    for r in rows:
        k, n = (a[r[0]] + b[r[0]], 200000) if r[0] in b else (a[r[0]], 20000)
        print("%s: %d of %d reach an estimate (%.3f%%); replications %d" % (r[1], k, n, 100 * k / n, runs_for(k / n, r[2])))


# ---------------------------------------------------------------- the run

def execute(jobs):
    got = {}
    with ProcessPoolExecutor(max_workers=WORKERS) as ex:
        for n, f in enumerate(as_completed([ex.submit(block, j) for j in jobs]), 1):
            i, c, *rest = f.result()
            got.setdefault(i, {})[c] = rest
            if n % 50 == 0:
                print("%d of %d blocks" % (n, len(jobs)), flush=True)          # no counts are shown
    assert sum(len(v) for v in got.values()) == len(jobs)
    return {str(i): [v[c] for c in sorted(v)] for i, v in sorted(got.items())}


def jobs_of(row):
    i, name, test, _, noise, devs = row
    return [(i, c, name, test, noise, devs, LAMBDA[name][0], SEED, CHUNK) for c in range(RUNS[name] // CHUNK)]


def rates(test, parts):
    """[(tested rate, count, denominator)], runs, runs with an estimate."""
    count = {o: sum(p[0][o] for p in parts) for o in parts[0][0]}
    n = sum(count.values())
    ident = n - count[conf.NOT_ID]
    if test == "H1":
        k = count["supported"]
        return [("false supported, all runs", k, n), ("false supported, runs with an estimate", k, ident)], n, ident
    bad = [sum(p[1][r] for p in parts) for r in range(4)]
    return list(zip(q1.RATES, bad, (n, n, ident, ident))), n, ident


def write(path, got, commit):
    L = ["# Results: held-out lock grid v0.8.4, H1 and Q1", "",
         "Generated by `02-model/lock_heldout_v084.py`. Do not edit by hand. Rules: [`LOCK_GRID_HELDOUT_v0.8.4.md`](LOCK_GRID_HELDOUT_v0.8.4.md).", "",
         "Commit `%s`; seed %d; Python %s; %s." % (commit[:7], SEED, sys.version.split()[0],
                                      ", ".join("%s %s" % (m.__name__, m.__version__) for m in (np, sys.modules["scipy"]))), "",
         "SHA-256 (first 16 characters, line endings as LF): " + ", ".join(
             "`%s` %s" % (f, hashlib.sha256((HERE.parent / f).read_bytes().replace(b"\r\n", b"\n")).hexdigest()[:16])
             for f in FILES) + ".", "",
         "| Row | Test | λ | Runs | With an estimate | Rate | Count / denominator | Limit | Verdict |", "|" + "---|" * 9]
    verdicts, tested = {"H1": [], "Q1": []}, 0
    for i, name, test, _, _, _ in ROWS:
        if name not in RUNS:
            L.append("| %s | %s | — | — | — | — | — | — | dropped before the run |" % (name, test))
            continue
        rs, n, ident = rates(test, got[str(i)])
        for what, k, den in rs:
            v = h1.judge(k, den)
            if name in REPORTED:
                shown = "reported, not tested; %s the limit" % ("above" if v == "FAIL" else "within") if den else "reported, not tested"
            else:
                verdicts[test].append(v)
                tested += 1
                shown = "**%s**" % v if not v.startswith("pass") else v
            L.append("| %s | %s | %.4f | %d | %d | %s | %d / %d = %s | %s | %s |" % (
                name, test, LAMBDA[name][0], n, ident, what, k, den, "%.3f%%" % (100 * k / den) if den else "—",
                ps.pass_count(den) if den else "—", shown))
    every = verdicts["H1"] + verdicts["Q1"]
    L += ["", "**Held-out grid: %s.** %d tested rates; %d pass, %d fail, %d not assessable." % (
              "met" if verdicts["H1"] and verdicts["Q1"] and h1.lock_condition(every) else "NOT MET", tested,
              sum(v.startswith("pass") for v in every), every.count("FAIL"), every.count("not assessable")), "",
          "- H1 rows alone: %s. Q1 rows alone: %s." % tuple(
              "met" if h1.lock_condition(verdicts[t]) else "not met" for t in ("H1", "Q1")),
          "- Tested at reduced power (denominator below %d): %d rates." % (ps.MIN_DENOM, sum("reduced" in v for v in every))]
    Path(path).write_text("\n".join(L) + "\n", encoding="utf-8")


def main():
    git = lambda *a: subprocess.run(["git", "-C", str(HERE.parent), *a], capture_output=True, text=True).stdout.strip()
    if "--row" in sys.argv:
        row = next(r for r in ROWS if r[1] == sys.argv[sys.argv.index("--row") + 1])
        new = json.loads(json.dumps(execute(jobs_of(row))[str(row[0])]))
        old = json.loads(COUNTS.read_text(encoding="utf-8"))["chunks"][str(row[0])]
        same = [p[:2] for p in new] == [p[:2] for p in old]          # H1's largest condition number, a float, is left out
        print("%s: %d blocks; %s" % (row[1], len(new), "every block equals the committed counts" if same else "DIFFERS"))
        return
    if "--smoke" in sys.argv:
        with ProcessPoolExecutor(max_workers=WORKERS) as ex:
            n = sum(1 for _ in ex.map(estimates, [(r[0], 0, r[1], r[2], r[4], r[5], LAMBDA[r[1]][0], 1, 200)
                                                  for r in ROWS if r[1] in LAMBDA]))
        print("%d rows run without a crash; no outcome shown" % n)
        return
    path, raw = sys.argv[1:3]
    commit = git("rev-parse", "HEAD")
    assert not git("status", "--porcelain"), "the working tree is not clean"
    assert set(RUNS) <= set(LAMBDA) and all(n % CHUNK == 0 for n in RUNS.values())
    assert all(sum(r[2] == t and r[1] in RUNS and r[1] not in REPORTED for r in ROWS) >= 3 for t in ("H1", "Q1")), "mapping rule 4"
    print("commit", commit, flush=True)
    got = execute([j for r in ROWS if r[1] in RUNS for j in jobs_of(r)])
    Path(raw).write_text(json.dumps(dict(commit=commit, chunks=got)), encoding="utf-8")
    write(path, got, commit)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    calibrate() if "--calibrate" in sys.argv else pilot() if "--pilot" in sys.argv else main()
