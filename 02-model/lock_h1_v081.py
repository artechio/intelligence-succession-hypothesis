"""The v0.8.1 lock grid for H1 (rules and rows: LOCK_GRID_H1_v0.8.1.md).

The true growth and its measurement are drawn by the generator of the frozen
v0.8 simulator (power_simulation.simulate and .measure). The analysis is the
registered code itself: confirmatory.run_h1 (windows, gate, solver, conditioning
limit, interval, decision). In between, this file does what prepare.py does to
real records: release dates are calendar days, and an S series without four
consecutive yearly figures is dropped. 04-analysis/tests/test_lock_h1.py checks
it against the full pipeline.

    python 02-model/lock_h1_v081.py --calibrate        # lambda (written to the grid file by hand)
    python 02-model/lock_h1_v081.py out.md raw.json    # the grid, once; raw.json: counts per chunk
    python 02-model/lock_h1_v081.py --smoke out.md     # other seeds, a few runs a row
"""
import hashlib
import json
import os
import subprocess
import sys
from concurrent.futures import ProcessPoolExecutor, as_completed
from datetime import date
from pathlib import Path

for _v in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[_v] = "1"
sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent / "04-analysis")]
import numpy as np  # noqa: E402
import confirmatory as conf  # noqa: E402
import power_simulation as ps  # noqa: E402

prep = conf.prep
SEED, CHUNK, WORKERS = 20311223, 5000, 12
LOCK_DATE = date(2027, 3, 1)             # any date; only the calendar matters (as in the parity test)
BOUND = prep.boundary_dates(LOCK_DATE)
DAYS = np.array([(BOUND[k + 1] - BOUND[k]).days for k in range(ps.YEARS)], float)
KEYS = ("variant", "idio", "rho_zk", "rho_zk_year")
OUTCOMES = ("supported", "inconclusive", conf.NOT_ID)
TARGET = 0.5
FILES = ("02-model/lock_h1_v081.py", "02-model/power_simulation.py", "04-analysis/confirmatory.py",
         "03-data/scripts/prepare.py")


def process(scen):
    return tuple(sorted((k, v) for k, v in ps.SC[scen].items() if k in KEYS))


ROWS = [(i, r[0], r[2], r[3], r[4]) for i, r in enumerate(ps.LOCK_ROWS) if r[1] == "H1"]
START = {          # lambda of diag_v08_recalibration.log, the starting points of the calibration
    (): 0.6991,
    (('variant', 'industry shocks'),): 0.6557,
    (('idio', 0.15),): 0.7028,
    (('idio', 0.15), ('variant', 'industry shocks')): 0.6571,
    (('rho_zk', 0.5),): 0.7132,
    (('rho_zk', 0.8),): 0.6945,
    (('rho_zk_year', 0.5),): 0.5479,
    (('rho_zk_year', 0.8),): 0.3505,
    (('idio', 0.2), ('variant', 'industry shocks')): 0.6582,
    (('idio', 0.15), ('rho_zk_year', 0.4), ('variant', 'heterogeneous')): 0.5447,
    (('rho_zk_year', 0.6),): 0.4990,
    (('idio', 0.2),): 0.7048,
    (('idio', 0.1), ('rho_zk', 0.8), ('rho_zk_year', 0.85)): 0.2449,
    (('idio', 0.15), ('rho_zk_year', 0.6), ('variant', 'industry shocks')): 0.4719,
    (('idio', 0.3),): 0.7096,
}
LAMBDA = {         # process: (lambda, mean beta on 60 other populations, standard error)
    (('idio', 0.1), ('rho_zk', 0.8), ('rho_zk_year', 0.85)): (0.2473, 0.5028, 0.0011),
    (('idio', 0.15), ('rho_zk_year', 0.4), ('variant', 'heterogeneous')): (0.5400, 0.4977, 0.0014),
    (('idio', 0.15), ('rho_zk_year', 0.6), ('variant', 'industry shocks')): (0.4690, 0.5028, 0.0012),
    (('idio', 0.15), ('variant', 'industry shocks')): (0.6562, 0.4958, 0.0013),
    (('idio', 0.15),): (0.6996, 0.4973, 0.0014),
    (('idio', 0.2), ('variant', 'industry shocks')): (0.6568, 0.4950, 0.0015),
    (('idio', 0.2),): (0.7003, 0.4967, 0.0017),
    (('idio', 0.3),): (0.7026, 0.4954, 0.0024),
    (('rho_zk', 0.5),): (0.7155, 0.5006, 0.0006),
    (('rho_zk', 0.8),): (0.6967, 0.5006, 0.0006),
    (('rho_zk_year', 0.5),): (0.5474, 0.5003, 0.0007),
    (('rho_zk_year', 0.6),): (0.4986, 0.5005, 0.0007),
    (('rho_zk_year', 0.8),): (0.3508, 0.5013, 0.0007),
    (('variant', 'industry shocks'),): (0.6563, 0.4981, 0.0007),
    (): (0.6994, 0.4993, 0.0006),
}
RUNS = dict.fromkeys((r[1] for r in ROWS), 30000)
RUNS.update({"H1-1": 85000, "H1-10": 75000, "H1-11": 45000, "H1-14": 35000, "H1-16": 45000, "HO7-1": 35000, "HO7-2": 35000, "HO7-3": 3500000, "H1-31": 40000, "H1-32": 45000})


# ---------------------------------------------------------------- one replication

def as_dates(rel):
    """Release times moved to the start of the calendar day they fall in."""
    k = np.clip(np.floor(rel).astype(int), 0, ps.YEARS - 1)
    day = np.floor((rel - k) * DAYS[k] + 1e-9)
    return np.where(rel < ps.YEARS, k + day / DAYS[k], rel)


def check5(s_obs):
    """Validity check 5 (section 3.4): S needs four consecutive yearly figures."""
    s = s_obs.copy()
    run = best = np.zeros(len(s), int)
    for b in range(1, ps.YEARS + 1):
        run = np.where(np.isfinite(s[:, b]), run + 1, 0)
        best = np.maximum(best, run)
    s[best < prep.CONSECUTIVE_MIN, 1:] = np.nan
    return s


def records(rel, sim, obs, s_obs, rows):
    """The processed records of one replication, as confirmatory.py reads them."""
    cap, bnd = [], []
    for d, row in enumerate(rows):
        dev = "dev%02d" % d
        for j in np.nonzero(obs["frontier"][row] & (rel[row] >= 1) & (rel[row] < ps.YEARS))[0]:
            cap.append(dict(developer_id=dev, frontier=1, eligible=1, t=float(rel[row, j]),
                            ln_c=float(obs["measured"][row, j]), suite_version="v%d" % sim["seg"][row, j]))
        for b in range(1, ps.YEARS + 1):
            s = float(s_obs[row, b])
            known = np.isfinite(s)
            bnd.append(dict(developer_id=dev, boundary=b, s=s if known else None,
                            se_s=obs["sigma_s"] if known else None, ln_k=float(obs["k_obs"][row, b]), ln_h=None))
    return cap, bnd


def chunk(job):
    """Counts of one chunk; its random stream depends only on (seed, row, chunk)."""
    i, c, scen, noise, devs, lam, seed, reps = job
    conf.reliability = lambda recs, Mz: None         # descriptive only (section 6.1), and slow
    rng = np.random.default_rng([seed, i, c])
    count = dict.fromkeys(OUTCOMES, 0)
    why = dict(gate=0, freedom=0, limit=0)
    worst = 0.0
    step = max(1, 4000 // devs)
    for start in range(0, reps, step):
        m = min(step, reps - start)
        sim = ps.simulate(rng, m * devs, lam, ps.SC[scen], groups=m)
        obs = ps.measure(rng, sim, *ps.NOISE[noise], ps.SC[scen])
        rel, s_obs = as_dates(sim["rel"]), check5(obs["s_obs"])
        for k in range(m):
            h = conf.run_h1(*records(rel, sim, obs, s_obs, np.arange(k * devs, (k + 1) * devs)))[0]
            count[h["outcome"]] += 1
            if h["outcome"] == conf.NOT_ID:
                why["gate" if "gate" in h["reason"] else "freedom" if "degrees" in h["reason"] else "limit"] += 1
            else:
                worst = max(worst, h["condition_number"])
    return i, c, count, why, worst


# ---------------------------------------------------------------- the pass rule

def judge(count, n):
    """Pass rule of the grid file. A rate with no runs is not assessable."""
    if n == 0:
        return "not assessable"
    if count > ps.pass_count(n):
        return "FAIL"
    return "pass" if n >= ps.MIN_DENOM else "pass (reduced power)"


def lock_condition(verdicts):
    """Met only if every tested rate passes; a rate that is not assessable blocks it."""
    return bool(verdicts) and all(v.startswith("pass") for v in verdicts)


# ---------------------------------------------------------------- calibration

def beta(job):
    key, lam, seed = job
    return ps.true_estimands(lam, dict(key), seed=seed)[0]


def calibrate():
    """lambda per process: two evaluations on populations 101-160, linear in
    between, then the mean beta on populations 161-220, which it did not use."""
    keys = sorted({process(s) for _, _, s, _, _ in ROWS if "λ = 0" not in s}, key=str)
    with ProcessPoolExecutor(max_workers=WORKERS) as ex:
        def means(lams, seeds):
            jobs = [(k, lams[k], s) for k in keys for s in seeds]
            v = np.array(list(ex.map(beta, jobs, chunksize=4))).reshape(len(keys), len(seeds))
            return dict(zip(keys, v))
        old = {process(s): START[process(s)] for _, _, s, _, _ in ROWS if "λ = 0" not in s}
        lo = means({k: v - 0.01 for k, v in old.items()}, range(101, 161))
        hi = means({k: v + 0.01 for k, v in old.items()}, range(101, 161))
        new = {k: round(old[k] - 0.01 + 0.02 * (TARGET - lo[k].mean()) / (hi[k].mean() - lo[k].mean()), 4) for k in keys}
        out = means(new, range(161, 221))
    for k in keys:
        print("%r: (%.4f, %.4f, %.4f)," % (k, new[k], out[k].mean(), out[k].std(ddof=1) / np.sqrt(60)))


# ---------------------------------------------------------------- the run

def main():
    smoke = "--smoke" in sys.argv
    path, raw = [a for a in sys.argv[1:] if not a.startswith("--")][:2]
    git = lambda *a: subprocess.run(["git", "-C", str(HERE.parent), *a], capture_output=True, text=True).stdout.strip()
    commit = git("rev-parse", "HEAD")
    assert smoke or not git("status", "--porcelain"), "the working tree is not clean"
    print("commit", commit, flush=True)
    jobs = []
    for i, row, scen, noise, devs in ROWS:
        lam = 0.0 if "λ = 0" in scen else LAMBDA[process(scen)][0]
        if smoke:
            jobs.append((i, 0, scen, noise, devs, lam, 1, 60))
        else:
            jobs += [(i, c, scen, noise, devs, lam, SEED, CHUNK) for c in range(RUNS[row] // CHUNK)]
    jobs.sort(key=lambda j: -j[4])
    got = {}
    with ProcessPoolExecutor(max_workers=WORKERS) as ex:
        for n, f in enumerate(as_completed([ex.submit(chunk, j) for j in jobs]), 1):
            i, c, *rest = f.result()
            got.setdefault(i, {})[c] = rest
            if n % 25 == 0:
                print("%d of %d chunks" % (n, len(jobs)), flush=True)          # no counts are shown
    assert sum(len(v) for v in got.values()) == len(jobs)
    Path(raw).write_text(json.dumps(dict(commit=commit, chunks={i: [v[c] for c in sorted(v)] for i, v in sorted(got.items())})),
                         encoding="utf-8")
    L = ["# Results: v0.8.1 lock grid for H1", "",
         "Generated by `02-model/lock_h1_v081.py`. Do not edit by hand. Rules: [`LOCK_GRID_H1_v0.8.1.md`](LOCK_GRID_H1_v0.8.1.md)."
         + (" **SMOKE RUN: other seeds, not a result.**" if smoke else ""), "",
         "Commit `%s`; seed %s; Python %s; %s." % (commit[:7], "1" if smoke else SEED, sys.version.split()[0],
                                      ", ".join("%s %s" % (m.__name__, m.__version__) for m in (np, sys.modules["scipy"]))), "",
         "SHA-256 (first 16 characters, line endings as LF): " + ", ".join(
             "`%s` %s" % (f, hashlib.sha256((HERE.parent / f).read_bytes().replace(b"\r\n", b"\n")).hexdigest()[:16])
             for f in FILES) + ".", "",
         "| Row | Scenario | Noise | Developers | λ | Runs | Identifiable | False \"supported\", all runs | False \"supported\", identifiable runs | Verdict |",
         "|---|---|---|---|---|---|---|---|---|---|"]
    verdicts, top, why, worst, weak = [], (0.0, ""), dict(gate=0, freedom=0, limit=0), 0.0, []
    for i, row, scen, noise, devs in ROWS:
        parts = got[i].values()
        cnt = {o: sum(p[0][o] for p in parts) for o in OUTCOMES}
        for p in got[i].values():
            why = {k: why[k] + p[1][k] for k in why}
            worst = max(worst, p[2])
        k, n = cnt["supported"], sum(cnt.values())
        ident, cells, vs = n - cnt[conf.NOT_ID], [], []
        for den in (n, ident):
            v = judge(k, den)
            vs.append(v)
            cells.append("%d / %d = %s (limit %s)%s" % (
                k, den, "%.3f%%" % (100 * k / den) if den else "—", ps.pass_count(den) if den else "—",
                "" if v.startswith("pass") else " **%s**" % ("above" if v == "FAIL" else v)))
        if row in ps.REPORTED_ROWS:
            verdict = "reported, not tested"
        else:
            verdicts += vs
            verdict = "pass" if vs == ["pass", "pass"] else "; ".join(vs)
            top = max([top] + [(k / den, row) for den in (n, ident) if den >= ps.MIN_DENOM])
            weak += ["%s (n = %d, power against 3%%: %.0f%%)" % (row, den, 100 * ps.power_at(den))
                     for den in (n, ident) if 0 < den < ps.MIN_DENOM and not smoke]
        lam = 0.0 if "λ = 0" in scen else LAMBDA[process(scen)][0]
        L.append("| %s | %s | %s | %d | %.4f | %d | %d | %s | %s | %s |" % (row, scen, noise, devs, lam, n, ident, *cells, verdict))
    L += ["", "**Lock condition for H1: %s.** %d tested rates in %d rows; %d pass, %d fail, %d not assessable." % (
              "met" if lock_condition(verdicts) else "NOT MET", len(verdicts), len(verdicts) // 2,
              sum(v.startswith("pass") for v in verdicts), verdicts.count("FAIL"), verdicts.count("not assessable")), "",
          "- Highest tested full-size rate: %.3f%% (%s)." % (100 * top[0], top[1]),
          "- Tested at reduced power: %s." % ("; ".join(weak) or "none"),
          "- Not identifiable, all rows: %d by the gate, %d by degrees of freedom, %d by the conditioning limit. Largest scaled "
          "condition number among identifiable runs: %.3g (limit %.0e)." % (why["gate"], why["freedom"], why["limit"], worst, conf.COND_MAX)]
    Path(path).write_text("\n".join(L) + "\n", encoding="utf-8")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    calibrate() if "--calibrate" in sys.argv else main()
