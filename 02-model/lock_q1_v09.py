"""The v0.9 lock grid for Q1 (rules and rows: LOCK_GRID_Q1_v0.9.md).

Data, calendar dates and the pass rule come unchanged from the programs of the
earlier grids (lock_q1_v082.py, lock_h1_v081.py, lock_heldout_v084.py). New here:
the rows, the seed, and the target, which follows the redesigned Q1. The analysis
is the registered confirmatory.run_q1 at the freeze commit.

    python 02-model/lock_q1_v09.py --calibrate          # lambda of the critic's rows, before the freeze
    python 02-model/lock_q1_v09.py --pilot              # numbers of replications; prints no outcome
    python 02-model/lock_q1_v09.py --smoke              # does every row run? prints no outcome
    python 02-model/lock_q1_v09.py out.md raw.json      # the grid, once
    python 02-model/lock_q1_v09.py --row Q1-1           # one row again, compared with the committed counts
"""
import hashlib
import json
import subprocess
import sys
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE))
import lock_heldout_v084 as held  # noqa: E402  (first: sets one thread per process)
import numpy as np  # noqa: E402

q1, h1, ps, conf = held.q1, held.h1, held.ps, held.conf
SEED, PILOT_SEED, CHUNK, WORKERS = 20371224, 20851224, 5000, 12
COUNTS = HERE / "lock_q1_v09_counts.json"
FILES = ("02-model/lock_q1_v09.py",) + held.FILES
OUTCOMES, RATES = q1.OUTCOMES, q1.RATES
ISH = "industry shocks"


def turn(gap, scale, **k):
    return dict(turnover="scale", gap=gap, scale=scale, **k)


HARD = (            # the author's rows of dev_v08/Q1_REDESIGN_RULES.md
    ("S1", turn((1, 2), (.4, 1.8), variant=ISH), "precise", 20, 0.7044),
    ("S2", turn((1, 2), (.4, 1.8), variant=ISH), "today", 20, 0.7044),
    ("S3", turn((1, 2), (.4, 1.8), variant=ISH), "today", 3, 0.7044),
    ("S4", turn((.85, 1.4), (.5, 1.6), variant=ISH), "today", 5, 0.7044),
    ("S5", turn((1.3, 2.2), (.6, 1.6), variant=ISH), "precise", 5, 0.7044),
    ("S6", turn((2, 3), (.4, 1.8), variant=ISH), "precise", 10, 0.7044),
    ("S7", turn((1, 2), (.4, 1.8), variant="smooth"), "precise", 20, 0.4417),
    ("S8", turn((1, 1.6), (.4, 1.8), variant="heterogeneous", idio=.25, rho_zk=.6), "today", 10, 0.7741),
    ("S9", turn((1, 2), (.4, 1.8), variant=ISH, idio=.2, rho_zk_year=.7, release_timing=1.5), "today", 20, 0.7363),
    ("S10", turn((1, 1.6), (.5, 1.7), variant=ISH, designation_miss=.15, designation_low=.4), "today", 10, 0.7044),
    ("S11", turn((.85, 1.4), (.4, 1.8)), "today", 4, 0.6701),
    ("S12", dict(turnover="offset", gap=(1, 2), variant=ISH), "precise", 20, 0.7044),
)
KNOWN = (tuple((r[1], ps.SC[r[2]], r[3], r[4], q1.LAMBDA[h1.process(r[2])][0]) for r in q1.ROWS)
         + tuple((r[1], r[3], r[4], r[5], held.LAMBDA[r[1]][0]) for r in held.ROWS if r[2] == "Q1") + HARD)
CRITIC = (          # (row, options, noise, developers): all six, in the critic's order
    ("CN-1", {'designation_low': 0.5}, 'today', 20),
    ("CN-2", {'variant': 'heterogeneous', 'rho_zk': -0.85, 'idio': 0.05, 'release_timing': 1.8}, 'precise', 5),
    ("CN-3", {'turnover': 'scale', 'gap': (2.0, 3.0), 'scale': (0.3, 0.8)}, 'today', 20),
    ("CN-4", {'variant': 'industry shocks', 'rho_zk_year': 0.9, 'idio': 0.05, 'release_timing': 2.0}, 'today', 20),
    ("CN-5", {'variant': 'smooth', 'turnover': 'offset', 'gap': (0.75, 1.25), 'designation_miss': 0.25}, 'today', 12),
    ("CN-6", {'variant': 'heterogeneous', 'rho_zk': 0.85, 'rho_zk_year': 0.8, 'idio': 0.4}, 'precise', 3),
)
DROPPED = ()        # names dropped under mapping rule 2; the other rows keep their index
LAMBDA = {
    "CN-1": (0.6701, 0.1050, 0.0001),
    "CN-2": (0.6992, 0.1050, 0.0001),
    "CN-3": (0.6701, 0.1050, 0.0001),
    "CN-4": (0.7196, 0.1049, 0.0002),
    "CN-5": (0.4417, 0.1051, 0.0000),
    "CN-6": (0.8639, 0.1050, 0.0001),
}         # critic's row: (lambda, mean population g on 60 other populations, standard error)
# from the pilot (lock_q1_v09_pilot.log); every other row 30,000
LARGER = {"Q1-9": 35000, "Q1-10": 35000, "Q1-12": 35000, "Q1-13": 35000, "Q1-14": 35000, "Q1-15": 24000000, "Q1-17": 35000, "Q1-18": 35000, "Q1-19": 35000, "Q1-20": 35000, "Q1-22": 35000, "HO7-4": 3720000, "HO7-6": 3255000, "Q1-24": 4010000, "Q1-25": 35000, "Q1-26": 35000, "Q1-28": 35000, "Q1-30": 35000, "Q1-31": 35000, "HO-5": 35000, "CH-6": 35000, "S1": 35000, "S2": 35000, "S3": 35000, "S4": 50000, "S8": 35000, "S9": 35000, "S10": 35000, "S11": 60000, "CN-3": 35000, "CN-5": 430000}
RUNS = {}
ROWS = [(i, *r) for i, r in enumerate(KNOWN + tuple(r + (LAMBDA.get(r[0], (None,))[0],) for r in CRITIC)) if r[0] not in DROPPED]
BY = {r[0]: r for r in ROWS}
RUNS.update({r[1]: LARGER.get(r[1], 30000) for r in ROWS})


if "--calibrate" in sys.argv:           # at import, so that the worker processes have the same rows
    held.ROWS = [(i, r[0], "Q1", r[1], r[2], r[3]) for i, r in enumerate(CRITIC, 1)]


def fast():
    """Switches off descriptive parts that are slow and decide nothing."""
    q1.fast()
    conf.q1_without_rule = lambda every, *a: {u: (None, "") for u in every}


def realised(t, use, truec, seg, rows, units):
    """The registered target (section 2, v0.9): the Q1 calculation on the true
    ln C at the release dates used, averaged over the qualifying developers."""
    pts = {}
    for d, r in enumerate(rows):
        j = np.nonzero(use[r])[0]
        j = j[conf.q1_keep(t[r, j], seg[r, j])]
        if len(j):
            pts["dev%02d" % d] = [(float(t[r, x]), float(truec[r, x]), "v%d" % seg[r, x]) for x in j]
    speeds = conf.q1_speeds([p for p in pts.values() if not conf.q1_count_reason(p)])
    return float(np.mean([conf.refine(conf.q1_curve(p, speeds)[0])[0] for u, p in pts.items() if units[u]["qualifies"]]))


def chunk(job):
    """Counts of one block; its random stream depends only on (seed, row, block)."""
    i, c, seed, reps = job
    _, _, sc, noise, devs, lam = BY[i]
    fast()
    rng = np.random.default_rng([seed, i, c])
    count, bad = dict.fromkeys(OUTCOMES, 0), [0, 0, 0, 0]
    step = max(1, 4000 // devs)
    for start in range(0, reps, step):
        m = min(step, reps - start)
        sim, obs, t, use = q1.draw(rng, m, devs, lam, noise, sc)
        enough = q1.can_qualify(t, use, sim["seg"]).reshape(m, devs).sum(1) >= conf.MIN_DEVS
        count[conf.NOT_ID] += int((~enough).sum())
        for k in np.nonzero(enough)[0]:
            rows = np.arange(k * devs, (k + 1) * devs)
            q = conf.run_q1(q1.records(t, use, obs["measured"], sim["seg"], rows))
            count[q["outcome"]] += 1
            if q["outcome"] == conf.NOT_ID:
                continue
            g = realised(t, use, sim["true_c_rel"], sim["seg"], rows, q["units"])
            for r, x in enumerate((q["outcome"] == "supported" and g <= conf.SESOI_Q1,
                                   q["outcome"] == "contradicted" and g >= conf.SESOI_Q1,
                                   q["lo"] > g, q["hi"] < g)):
                bad[r] += int(x)
    return i, c, count, bad


def passes(job):
    """How many replications of a block pass the gate, and nothing else."""
    out = chunk(job)
    return job[0], job[3] - out[2][conf.NOT_ID]


def calibrate():
    """As in the held-out grid v0.8.4, for the critic's rows (set below)."""
    held.calibrate()


def pilot():
    with ProcessPoolExecutor(max_workers=WORKERS) as ex:
        def count(rows, blocks):
            got = dict.fromkeys([r[0] for r in rows], 0)
            for i, n in ex.map(passes, [(r[0], c, PILOT_SEED, 1000) for r in rows for c in blocks]):
                got[i] += n
            return got
        a = count(ROWS, range(20))
        few = [r for r in ROWS if a[r[0]] < 200]
        b = count(few, range(20, 400)) if few else {}
    for r in ROWS:
        k, n = (a[r[0]] + b[r[0]], 400000) if r[0] in b else (a[r[0]], 20000)
        print("%s: %d of %d pass the gate (%.3f%%); replications %d" % (r[1], k, n, 100 * k / n, held.runs_for(k / n, "Q1")))


def execute(jobs):
    got = {}
    with ProcessPoolExecutor(max_workers=WORKERS) as ex:
        for n, f in enumerate(as_completed([ex.submit(chunk, j) for j in jobs]), 1):
            i, c, *rest = f.result()
            got.setdefault(i, {})[c] = rest
            if n % 500 == 0:
                print("%d of %d blocks" % (n, len(jobs)), flush=True)          # no counts are shown
    assert sum(len(v) for v in got.values()) == len(jobs)
    return {str(i): [v[c] for c in sorted(v)] for i, v in sorted(got.items())}


def jobs_of(row):
    return [(row[0], c, SEED, CHUNK) for c in range(RUNS[row[1]] // CHUNK)]


def write(path, got, commit):
    L = ["# Results: v0.9 lock grid for Q1", "",
         "Generated by `02-model/lock_q1_v09.py`. Do not edit by hand. Rules: [`LOCK_GRID_Q1_v0.9.md`](LOCK_GRID_Q1_v0.9.md).", "",
         "Commit `%s`; seed %d; Python %s; %s." % (commit[:7], SEED, sys.version.split()[0],
                                      ", ".join("%s %s" % (m.__name__, m.__version__) for m in (np, sys.modules["scipy"]))), "",
         "SHA-256 (first 16 characters, line endings as LF): " + ", ".join(
             "`%s` %s" % (f, hashlib.sha256((HERE.parent / f).read_bytes().replace(b"\r\n", b"\n")).hexdigest()[:16])
             for f in FILES) + ".", "",
         "| Row | Noise | Developers | λ | Runs | Pass the gate | \"Supported\" / \"contradicted\", all runs | "
         "False \"supported\", all runs | False \"contradicted\", all runs | Lower bound above realised g | "
         "Upper bound below realised g | Verdict |", "|" + "---|" * 12]
    verdicts, top, weak, failed = [], (0.0, "", ""), [], []
    for i, name, _, noise, devs, lam in ROWS:
        count, bad = q1.total(got[str(i)])
        cells, vs, n = [], [], sum(count.values())
        for what, k, den in q1.rates(count, bad):
            v = h1.judge(k, den)
            vs.append(v)
            cells.append("%d / %d = %s (limit %s)%s" % (
                k, den, "%.3f%%" % (100 * k / den) if den else "—", ps.pass_count(den) if den else "—",
                "" if v.startswith("pass") else " **%s**" % ("above" if v == "FAIL" else v)))
            if den >= ps.MIN_DENOM:
                top = max(top, (k / den, name, what))
        ident = n - count[conf.NOT_ID]
        if 0 < ident < ps.MIN_DENOM:
            weak.append("%s (n = %d, power against 3%%: %.0f%%)" % (name, ident, 100 * ps.power_at(ident)))
        if not h1.lock_condition(vs):
            failed.append(name)
        verdicts += vs
        L.append("| %s | %s | %d | %.4f | %d | %d | %.2f%% / %.2f%% | %s | %s |" % (
            name, noise, devs, lam, n, ident, 100 * count["supported"] / n, 100 * count["contradicted"] / n, " | ".join(cells),
            "pass" if set(vs) == {"pass"} else "; ".join("%s: %s" % (r.split(",")[0], v) for r, v in zip(RATES, vs) if v != "pass")))
    L += ["", "**Lock condition for Q1: %s.** %d tested rates in %d rows; %d pass, %d fail, %d not assessable." % (
              "met" if h1.lock_condition(verdicts) else "NOT MET", len(verdicts), len(ROWS),
              sum(v.startswith("pass") for v in verdicts), verdicts.count("FAIL"), verdicts.count("not assessable")), "",
          "- Rows not passed: %s." % (", ".join(failed) or "none"),
          "- Highest tested full-size rate: %.3f%% (%s, %s)." % (100 * top[0], top[1], top[2]),
          "- Conditional rates tested at reduced power: %s." % ("; ".join(weak) or "none")]
    Path(path).write_text("\n".join(L) + "\n", encoding="utf-8")


def main():
    if "--row" in sys.argv:
        row = next(r for r in ROWS if r[1] == sys.argv[sys.argv.index("--row") + 1])
        new = json.loads(json.dumps(execute(jobs_of(row))[str(row[0])]))
        old = json.loads(COUNTS.read_text(encoding="utf-8"))["chunks"][str(row[0])]
        print("%s: %d blocks; %s" % (row[1], len(new), "every block equals the committed counts" if new == old else "DIFFERS"))
        return
    if "--smoke" in sys.argv:
        with ProcessPoolExecutor(max_workers=WORKERS) as ex:
            n = sum(1 for _ in ex.map(passes, [(r[0], 0, 1, 200) for r in ROWS]))
        print("%d rows run without a crash; no outcome shown" % n)
        return
    path, raw = sys.argv[1:3]
    git = lambda *a: subprocess.run(["git", "-C", str(HERE.parent), *a], capture_output=True, text=True).stdout.strip()  # noqa: E731
    commit = git("rev-parse", "HEAD")
    assert not git("status", "--porcelain"), "the working tree is not clean"
    assert len(KNOWN) == 53 and len(CRITIC) == 6 and len(ROWS) >= 57 and set(RUNS) == {r[1] for r in ROWS}, "rows or numbers missing"
    assert all(n % CHUNK == 0 and n >= 30000 for n in RUNS.values())
    print("commit", commit, flush=True)
    got = execute([j for r in ROWS for j in jobs_of(r)])
    Path(raw).write_text(json.dumps(dict(commit=commit, chunks=got)), encoding="utf-8")
    write(path, got, commit)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    calibrate() if "--calibrate" in sys.argv else pilot() if "--pilot" in sys.argv else main()
