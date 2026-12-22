"""v0.8 check after the lock (POST HOC; after the third GPT-6.2 re-review of
v0.8, finding 6). How whole-day release dates change the primary decisions.

The lock grid's simulator uses continuous release times; the data files, and so
the analysis script, use dates. Every lock row, with its lock seed (SEED_LOCK +
row index) and its frozen lambda, is run through the frozen run_lock_row; each
replication is analysed three times with identical random draws:
  continuous  as frozen (must reproduce the published counts);
  nearest     release times moved to the nearest whole day, the convention of
              the parity test's to_raw, which can move a release into the next
              window;
  date        release times moved to the start of the calendar day they fall in,
              which is what a published release date records; a release cannot
              leave its window.
Study times are recomputed from the days as prepare.study_time does (lock date
of the parity test).

Fixed before the run (one row had been smoke-tested at 5,000 replications): all
78 lock rows; H1 rows, which the finding is about, with the grid's own stopping
rule (decided on the continuous arm), but at most 100,000 replications (this
stops only HO7-3 early); Q1 rows at 5,000 replications each to save time, so
their rates are less precise than the grid's and their pooled transition matrix
is the result; the pass limits of the grid applied to every arm; a row above its
limit is reported as it is. For Q1, each arm is judged against its own registered
estimand (the fit to the true ln C at that arm's release dates).

It changes no rule, row, result file or verdict. Run from the repository root:
    python 02-model/dev_v08/diag_v08_dates.py
"""
import re
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "04-analysis" / "tests"))
sys.dont_write_bytecode = True
import numpy as np  # noqa: E402
import test_against_simulation as T  # noqa: E402

ps, prep = T.ps, T.prep
MAX_H1, MAX_Q1 = 100000, 5000
ARMS = ("continuous", "nearest", "date")
B = prep.boundary_dates(T.LOCK)
LEN = np.array([(B[k + 1] - B[k]).days for k in range(ps.YEARS)], float)
_h1, _q1 = ps.analyse_h1, ps.analyse_q1
REC = []


def to_days(rel, how):
    """Release times moved to whole days and back to study time; times beyond
    the study are left as they are (they are never used)."""
    k = np.clip(np.floor(rel).astype(int), 0, ps.YEARS - 1)
    frac = (rel - k) * LEN[k]
    d = np.round(frac) if how == "nearest" else np.floor(frac + 1e-9)
    return np.where(rel <= ps.YEARS, k + d / LEN[k], rel)


def arms(sim):
    if "_arms" not in sim:
        sim["_arms"] = [dict(sim, rel=to_days(sim["rel"], a)) for a in ("nearest", "date")]
    return [sim] + sim["_arms"]


def h1_three(sim, obs, rows):
    o = [_h1(s, obs, rows) for s in arms(sim)]
    REC.append([(x["outcome"], x["lo"]) for x in o])
    return o[0]


def q1_three(sim, obs, rows):
    o = [_q1(s, obs, rows) for s in arms(sim)]
    REC.append([(x["outcome"], x["lo"], x["hi"], x["realised"]) for x in o])
    return o[0]


def one(job):
    ps.analyse_h1, ps.analyse_q1 = h1_three, q1_three
    REC.clear()
    i, res = ps.run_lock_row(job)
    return i, res, list(REC)


def counts(test, rec, a):
    """The row's tested rates in arm a: (name, count, denominator)."""
    x = [r[a] for r in rec]
    n = len(x)
    if test == "H1":
        k = sum(o[0] == "supported" for o in x)
        return [("all", k, n), ("ident", k, sum(o[0] != "not identifiable" for o in x))]
    est = [o for o in x if o[1] is not None]
    return [("false sup", sum(o[0] == "supported" and o[3] <= ps.SESOI_Q1 for o in est), n),
            ("false con", sum(o[0] == "contradicted" and o[3] >= ps.SESOI_Q1 for o in est), n),
            ("lo miss", sum(o[1] > o[3] for o in est), len(est)),
            ("hi miss", sum(o[2] < o[3] for o in est), len(est))]


def published():
    out = {}
    for line in (ROOT / "02-model" / "power_results_v0.8.md").read_text(encoding="utf-8").splitlines():
        m = re.match(r"\| ((?:H1|Q1|HO7?)-R?\d+) \|", line)
        if m and "pass if" in line:
            out[m.group(1)] = [(int(a), int(b)) for a, b in re.findall(r"(\d+) / (\d+) = [\d.]+% \(pass if", line)]
    return out


def check_conversion():
    """to_days('nearest') against the parity test's to_raw, which goes through dates."""
    rng = np.random.default_rng(ps.SEED + 7)
    sim = ps.simulate(rng, 200, 0.7, {}, groups=10)
    obs = ps.measure(rng, sim, *ps.NOISE["precise"], {})
    _, rel = T.to_raw(sim, obs, np.arange(200), B)
    ok = sim["valid"]
    assert np.allclose(rel[ok], to_days(sim["rel"], "nearest")[ok], atol=1e-12)
    d = to_days(sim["rel"], "date")
    assert np.all(np.floor(d[ok]) == np.floor(sim["rel"][ok]))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    check_conversion()
    pub = published()
    assert len(pub) == len(ps.LOCK_ROWS), len(pub)
    cache, jobs = {}, []
    for i, (row, test, scen, noise, devs) in enumerate(ps.LOCK_ROWS):
        lam = ps.lock_lambda(test, scen, cache)
        jobs.append((i, row, test, scen, noise, devs, lam, ps.SEED_LOCK + i, ps.CHUNK_LOCK, ps.MIN_DENOM,
                     MAX_H1 if test == "H1" else MAX_Q1))
    jobs.sort(key=lambda j: (j[1] != "HO7-3", j[2] == "H1"))         # the longest first
    with ProcessPoolExecutor(max_workers=14) as ex:
        out = sorted(ex.map(one, jobs), key=lambda x: x[0])

    trans = {t: {a: {} for a in (1, 2)} for t in ("H1", "Q1")}
    worst = {(t, a): (0, "", "") for t in ("H1", "Q1") for a in range(3)}
    n_rep = n_cut = 0
    shift = {1: [], 2: []}
    screen = {1: [], 2: []}
    over = []
    print("Lock rows, lock seeds, frozen lambda; tested rates k/n in the three arms (limit: the grid's pass rule)")
    print("row | reps | matches published | rate: continuous / nearest / date (limit) ...")
    for i, res, rec in out:
        row, test = ps.LOCK_ROWS[i][:2]
        c = [counts(test, rec, a) for a in range(3)]
        full = pub[row][0][1] == len(rec)
        if full:
            assert [(k, n) for _, k, n in c[0]] == pub[row], (row, c[0], pub[row])
            n_rep += 1
        else:
            n_cut += 1
        cells = []
        for r in range(len(c[0])):
            cells.append("%s %s (%d)" % (c[0][r][0], " / ".join("%d/%d" % (c[a][r][1], c[a][r][2]) for a in range(3)),
                                         ps.pass_count(c[0][r][2])))
            for a in range(3):
                name, k, n = c[a][r]
                if row in ps.REPORTED_ROWS or not n:
                    continue
                if k > ps.pass_count(n):
                    over.append((row, ARMS[a], name, k, n))
                if n >= (ps.MIN_DENOM if test == "H1" else 4000) and k / n > worst[(test, a)][0]:
                    worst[(test, a)] = (k / n, row, name)
        print("%s%s | %d | %s | %s" % (row, " (reported, not tested)" if row in ps.REPORTED_ROWS else "", len(rec),
                                       "yes" if full else "stopped early", "; ".join(cells)))
        for a in (1, 2):
            for r in rec:
                key = (r[0][0], r[a][0])
                trans[test][a][key] = trans[test][a].get(key, 0) + 1
                if test == "H1" and r[0][1] is not None and r[a][1] is not None:
                    shift[a].append(r[a][1] - r[0][1])
                    if r[a][0] == "supported":
                        screen[a].append(r[0][1])
    print()
    print("Rows reproducing every published count: %d; stopped early (not comparable): %d" % (n_rep, n_cut))
    print("Tested rates above the pass limit, any arm: %s" % (over or "none"))
    for t in ("H1", "Q1"):
        for a in range(3):
            w = worst[(t, a)]
            print("Highest tested %s rate (n >= 25,000 for H1, 4,000 for Q1), %s: %.3f%% (%s, %s)" % (t, ARMS[a], 100 * w[0], w[1], w[2]))
    for t, cats in (("H1", ps.H1_CATS), ("Q1", ps.Q1_CATS)):
        for a in (1, 2):
            print()
            print("%s decisions, all rows: continuous (down) against %s (across)" % (t, ARMS[a]))
            print("| " + " | ".join(cats))
            for x in cats:
                print("%s | %s" % (x, " | ".join(str(trans[t][a].get((x, y), 0)) for y in cats)))
    print()
    print("H1 lower bound, change from continuous (runs identifiable in both): quantiles 0.1%, 2.5%, 50%, 97.5%, 99.9%; "
          "largest absolute change")
    for a in (1, 2):
        d = np.array(shift[a])
        print("%s: %s; %.3f" % (ARMS[a], ", ".join("%+.4f" % q for q in np.quantile(d, [.001, .025, .5, .975, .999])),
                                np.abs(d).max()))
    print("Continuous lower bound among runs 'supported' after the change of dates (the bias diagnostic screened at 0.3): "
          "minimum; number at or below 0.3; number")
    for a in (1, 2):
        s = np.array(screen[a])
        print("%s: %.3f; %d; %d" % (ARMS[a], s.min(), (s <= 0.3).sum(), len(s)))
