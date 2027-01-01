"""The v0.8.2 lock grid for Q1 (rules and rows: LOCK_GRID_Q1_v0.8.2.md).

The true growth and its measurement are drawn by the generator of the frozen
v0.8 simulator (power_simulation.simulate and .measure). The analysis is the
registered code itself: confirmatory.run_q1 (version rule, fit, gate, interval,
decision). Release dates are calendar days, as in the v0.8.1 grid for H1. The
target is the registered estimand: the Q1 fit to the true ln C at the release
dates used. 04-analysis/tests/test_lock_q1.py checks this file against the
frozen simulator's Q1 and against the full pipeline.

    python 02-model/lock_q1_v082.py --calibrate        # lambda (written below by hand)
    python 02-model/lock_q1_v082.py out.md raw.json    # the grid, once; raw.json: counts per block
    python 02-model/lock_q1_v082.py --smoke out.md raw.json     # other seeds, a few runs a row
    python 02-model/lock_q1_v082.py --row Q1-9         # one row again, compared with the committed counts
"""
import hashlib
import json
import subprocess
import sys
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path[:0] = [str(HERE), str(HERE.parent / "04-analysis")]
import lock_h1_v081 as h1  # noqa: E402  (first: sets one thread per process)
import numpy as np  # noqa: E402

ps, conf = h1.ps, h1.conf
SEED, CHUNK, WORKERS = 20321224, 5000, 12
OUTCOMES = ("supported", "contradicted", "inconclusive", conf.NOT_ID)
RATES = ("false supported, all runs", "false contradicted, all runs",
         "lower bound above realised g, gate-passing runs", "upper bound below realised g, gate-passing runs")
FILES = ("02-model/lock_q1_v082.py", "02-model/lock_h1_v081.py", "02-model/power_simulation.py",
         "04-analysis/confirmatory.py", "03-data/scripts/prepare.py")
COUNTS = HERE / "lock_q1_v082_counts.json"
ROWS = [(i, r[0], r[2], r[3], r[4]) for i, r in enumerate(ps.LOCK_ROWS) if r[1] == "Q1"]
LAMBDA = {         # process: (lambda, mean population g on 60 other populations, standard error)
    (('idio', 0.1), ('variant', 'industry shocks')): (0.7096, 0.1052, 0.0002),
    (('idio', 0.1),): (0.6750, 0.1050, 0.0001),
    (('idio', 0.15),): (0.6811, 0.1050, 0.0001),
    (('idio', 0.2), ('rho_zk_year', 0.7), ('variant', 'industry shocks')): (0.7363, 0.1049, 0.0002),
    (('idio', 0.25), ('rho_zk', 0.6), ('variant', 'heterogeneous')): (0.7741, 0.1051, 0.0001),
    (('idio', 0.25),): (0.7007, 0.1051, 0.0001),
    (('variant', 'industry shocks'),): (0.7044, 0.1052, 0.0002),
    (('variant', 'smooth'),): (0.4417, 0.1051, 0.0000),
    (): (0.6701, 0.1050, 0.0001),
}
RUNS = dict.fromkeys((r[1] for r in ROWS), 30000)
RUNS.update({"Q1-15": 24000000, "Q1-24": 3600000, "Q1-25": 35000, "HO7-4": 3600000, "HO7-6": 3200000})


# ---------------------------------------------------------------- one replication

def can_qualify(t, use, seg):
    """Developers (rows) that meet the necessary conditions of run_q1 before any
    fit: at least 6 models on versions the version rule keeps, and at least 2
    residual degrees of freedom. The others cannot qualify, whatever the figures."""
    n_kept, v_kept = np.zeros(len(t), int), np.zeros(len(t), int)
    for v in np.unique(seg[use]):
        m = use & (seg == v)
        n = m.sum(1)
        span = np.where(m, t, -np.inf).max(1) - np.where(m, t, np.inf).min(1)
        keep = (n >= conf.Q1_MIN_VERSION_MODELS) & (span >= conf.Q1_MIN_VERSION_SPAN)
        n_kept += n * keep
        v_kept += keep
    return (n_kept >= conf.MIN_MODELS_Q1) & (n_kept - 2 * v_kept - 1 >= 2)


def records(t, use, meas, seg, rows):
    """The processed capability records of one replication, as confirmatory.py reads them."""
    return [dict(developer_id="dev%02d" % d, frontier=1, eligible=1, t=float(t[r, j]), ln_c=float(meas[r, j]),
                 suite_version="v%d" % seg[r, j])
            for d, r in enumerate(rows) for j in np.nonzero(use[r])[0]]


def realised(t, use, truec, seg, rows, units):
    """The registered estimand: mean, over the qualifying developers, of the Q1
    fit to the true ln C at the release dates used."""
    out = []
    for d, r in enumerate(rows):
        if units.get("dev%02d" % d, {}).get("qualifies"):
            j = np.nonzero(use[r])[0]
            j = j[conf.q1_keep(t[r, j], seg[r, j])]
            out.append(ps.target_g(t[r, j] - 2.5, truec[r, j], seg[r, j]))
    return float(np.mean(out))


def fast():
    """Switches off what decides nothing here and is slow: the exclusion report
    of run_q1 (descriptive, section 6.2), and the simulator's fit to the whole
    true path (an older target). Neither uses the random stream."""
    conf.q1_exclusion = lambda *a, **k: {}
    conf.q1_exclusion_summary = lambda per: None
    ps.true_g = lambda t, ln_c, breaks=None: np.zeros(len(ln_c))


def draw(rng, m, devs, lam, noise, sc):
    """m replications: study times of the release days, models used, figures, versions, true ln C."""
    sim = ps.simulate(rng, m * devs, lam, sc, groups=m)
    obs = ps.measure(rng, sim, *ps.NOISE[noise], sc)
    t = h1.as_dates(sim["rel"])
    return sim, obs, t, obs["frontier"] & (t > 0) & (t <= conf.T_END)


def chunk(job):
    """Counts of one block; its random stream depends only on (seed, row, block)."""
    i, c, scen, noise, devs, lam, seed, reps = job
    fast()
    rng = np.random.default_rng([seed, i, c])
    count, bad = dict.fromkeys(OUTCOMES, 0), [0, 0, 0, 0]
    step = max(1, 4000 // devs)
    for start in range(0, reps, step):
        m = min(step, reps - start)
        sim, obs, t, use = draw(rng, m, devs, lam, noise, ps.SC[scen])
        enough = can_qualify(t, use, sim["seg"]).reshape(m, devs).sum(1) >= conf.MIN_DEVS
        count[conf.NOT_ID] += int((~enough).sum())
        for k in np.nonzero(enough)[0]:
            rows = np.arange(k * devs, (k + 1) * devs)
            q = conf.run_q1(records(t, use, obs["measured"], sim["seg"], rows))
            count[q["outcome"]] += 1
            if q["outcome"] == conf.NOT_ID:
                continue
            g = realised(t, use, sim["true_c_rel"], sim["seg"], rows, q["units"])
            for r, x in enumerate((q["outcome"] == "supported" and g <= conf.SESOI_Q1,
                                   q["outcome"] == "contradicted" and g >= conf.SESOI_Q1,
                                   q["lo"] > g, q["hi"] < g)):
                bad[r] += int(x)
    return i, c, count, bad


# ---------------------------------------------------------------- calibration

def mean_g(job):
    key, lam, seed = job
    return ps.true_estimands(lam, dict(key), seed=seed)[1]


def calibrate():
    """lambda per process, where the mean population g is 0.105: two evaluations on
    populations 101-160, linear in between; then the mean on populations 161-220."""
    old = {h1.process(s): ps.lock_lambda("Q1", s, {}) for s in {h1.process(r[2]): r[2] for r in ROWS}.values()}
    keys = sorted(old, key=str)
    with ProcessPoolExecutor(max_workers=WORKERS) as ex:
        def means(lams, seeds):
            v = np.array(list(ex.map(mean_g, [(k, lams[k], s) for k in keys for s in seeds], chunksize=4)))
            return dict(zip(keys, v.reshape(len(keys), len(seeds))))
        lo = means({k: v - 0.01 for k, v in old.items()}, range(101, 161))
        hi = means({k: v + 0.01 for k, v in old.items()}, range(101, 161))
        new = {k: round(old[k] - 0.01 + 0.02 * (conf.SESOI_Q1 - lo[k].mean()) / (hi[k].mean() - lo[k].mean()), 4)
               for k in keys}
        out = means(new, range(161, 221))
    for k in keys:
        print("    %r: (%.4f, %.4f, %.4f),   # v0.8 grid: %.4f" % (
            k, new[k], out[k].mean(), out[k].std(ddof=1) / np.sqrt(60), old[k]))


# ---------------------------------------------------------------- the run

def rates(count, bad):
    """The four tested rates of a row: (name, count, denominator)."""
    n = sum(count.values())
    ident = n - count[conf.NOT_ID]
    return list(zip(RATES, bad, (n, n, ident, ident)))


def total(parts):
    return ({o: sum(p[0][o] for p in parts) for o in OUTCOMES}, [sum(p[1][r] for p in parts) for r in range(4)])


def jobs_of(row, smoke=False):
    i, name, scen, noise, devs = row
    lam = LAMBDA[h1.process(scen)][0]
    if smoke:
        return [(i, 0, scen, noise, devs, lam, 1, 60)]
    return [(i, c, scen, noise, devs, lam, SEED, CHUNK) for c in range(RUNS[name] // CHUNK)]


def execute(jobs):
    got = {}
    with ProcessPoolExecutor(max_workers=WORKERS) as ex:
        for n, f in enumerate(as_completed([ex.submit(chunk, j) for j in jobs]), 1):
            i, c, *rest = f.result()
            got.setdefault(i, {})[c] = rest
            if n % 100 == 0:
                print("%d of %d blocks" % (n, len(jobs)), flush=True)          # no counts are shown
    assert sum(len(v) for v in got.values()) == len(jobs)
    return {i: [v[c] for c in sorted(v)] for i, v in sorted(got.items())}


def write(path, got, commit, smoke):
    L = ["# Results: v0.8.2 lock grid for Q1", "",
         "Generated by `02-model/lock_q1_v082.py`. Do not edit by hand. Rules: [`LOCK_GRID_Q1_v0.8.2.md`](LOCK_GRID_Q1_v0.8.2.md)."
         + (" **SMOKE RUN: other seeds, not a result.**" if smoke else ""), "",
         "Commit `%s`; seed %s; Python %s; %s." % (commit[:7], "1" if smoke else SEED, sys.version.split()[0],
                                      ", ".join("%s %s" % (m.__name__, m.__version__) for m in (np, sys.modules["scipy"]))), "",
         "SHA-256 (first 16 characters, line endings as LF): " + ", ".join(
             "`%s` %s" % (f, hashlib.sha256((HERE.parent / f).read_bytes().replace(b"\r\n", b"\n")).hexdigest()[:16])
             for f in FILES) + ".", "",
         "| Row | Scenario | Noise | Developers | λ | Runs | Pass the gate | \"Supported\" / \"contradicted\", all runs | "
         "False \"supported\", all runs | False \"contradicted\", all runs | Lower bound above realised g | "
         "Upper bound below realised g | Verdict |", "|" + "---|" * 13]
    verdicts, top, weak = [], (0.0, "", ""), []
    for i, row, scen, noise, devs in ROWS:
        count, bad = total(got[i])
        cells, vs, n = [], [], sum(count.values())
        for name, k, den in rates(count, bad):
            v = h1.judge(k, den)
            vs.append(v)
            cells.append("%d / %d = %s (limit %s)%s" % (
                k, den, "%.3f%%" % (100 * k / den) if den else "—", ps.pass_count(den) if den else "—",
                "" if v.startswith("pass") else " **%s**" % ("above" if v == "FAIL" else v)))
            if den >= ps.MIN_DENOM:
                top = max(top, (k / den, row, name))
        ident = n - count[conf.NOT_ID]
        if 0 < ident < ps.MIN_DENOM and not smoke:
            weak.append("%s (n = %d, power against 3%%: %.0f%%)" % (row, ident, 100 * ps.power_at(ident)))
        verdicts += vs
        L.append("| %s | %s | %s | %d | %.4f | %d | %d | %.2f%% / %.2f%% | %s | %s |" % (
            row, scen, noise, devs, LAMBDA[h1.process(scen)][0], n, ident, 100 * count["supported"] / n,
            100 * count["contradicted"] / n, " | ".join(cells),
            "pass" if set(vs) == {"pass"} else "; ".join("%s: %s" % (r.split(",")[0], v) for r, v in zip(RATES, vs) if v != "pass")))
    L += ["", "**Lock condition for Q1: %s.** %d tested rates in %d rows; %d pass, %d fail, %d not assessable." % (
              "met" if h1.lock_condition(verdicts) else "NOT MET", len(verdicts), len(ROWS),
              sum(v.startswith("pass") for v in verdicts), verdicts.count("FAIL"), verdicts.count("not assessable")), "",
          "- Highest tested full-size rate: %.3f%% (%s, %s)." % (100 * top[0], top[1], top[2]),
          "- Conditional rates tested at reduced power: %s." % ("; ".join(weak) or "none")]
    Path(path).write_text("\n".join(L) + "\n", encoding="utf-8")


def main():
    if "--row" in sys.argv:                             # reproduction of one row
        row = next(r for r in ROWS if r[1] == sys.argv[sys.argv.index("--row") + 1])
        new = json.loads(json.dumps(execute(jobs_of(row))[row[0]]))
        old = json.loads(COUNTS.read_text(encoding="utf-8"))["chunks"][str(row[0])]
        print("%s: %d blocks, %s; %s" % (row[1], len(new), rates(*total(new)),
                                         "every block equals the committed counts" if new == old else "DIFFERS"))
        return
    smoke = "--smoke" in sys.argv
    path, raw = [a for a in sys.argv[1:] if not a.startswith("--")][:2]
    git = lambda *a: subprocess.run(["git", "-C", str(HERE.parent), *a], capture_output=True, text=True).stdout.strip()
    commit = git("rev-parse", "HEAD")
    assert smoke or not git("status", "--porcelain"), "the working tree is not clean"
    print("commit", commit, flush=True)
    jobs = [j for r in ROWS for j in jobs_of(r, smoke)]
    got = execute(jobs)
    Path(raw).write_text(json.dumps(dict(commit=commit, chunks=got)), encoding="utf-8")
    write(path, got, commit, smoke)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    calibrate() if "--calibrate" in sys.argv else main()
