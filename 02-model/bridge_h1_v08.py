"""Bridging check of the current H1 procedure (rules: BRIDGE_H1_v0.8.md, committed
before the run; fifth GPT-6.2 re-review of v0.8, finding 1).

Every H1 row of the v0.8 lock grid is simulated again by the frozen simulator,
with the lock seed, lambda and stopping rule of the grid. Each replication is
analysed three times on the same draws:
  frozen   power_simulation.analyse_h1, as in the grid;
  solver   the same data, with the solver, conditioning limit, interval and
           decision rule of 04-analysis/confirmatory.py;
  current  as "solver", with the release dates as calendar days and validity
           check 5 applied, as in the data files.
The first CHECK runs of every row are also passed to confirmatory.h1_estimate,
which must give the same outcome and lower bound.

The longest row is split: every process draws the row's whole random stream but
analyses only its share of the chunks, so the draws are those of the grid.

    python 02-model/bridge_h1_v08.py out.md [folder for the raw outcomes]
    python 02-model/bridge_h1_v08.py --smoke out.md   # other seeds, 200 runs a row
"""
import os
import re
import sys
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path

sys.dont_write_bytecode = True
for _v in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[_v] = "1"
HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE / "dev_v08"), str(HERE.parent / "04-analysis")]
import numpy as np  # noqa: E402
import diag_v08_dates as dates  # noqa: E402

ps, prep = dates.ps, dates.prep
import confirmatory as conf  # noqa: E402

ARMS = ("frozen", "solver", "current")
OUT = ("supported", "inconclusive", "not identifiable")
CHECK, NEAR, SHARES = 200, 1e-9, {"HO7-3": 4}
NONE = dict(outcome="not identifiable", estimate=None, lo=None, hi=None, cause="gate", capped=0, with_models=0)
frozen_h1 = ps.analyse_h1
REC, POS = [], [0, 0, 1, 5000]          # POS: run number, share, shares, chunk size


def h1_design(sim, obs, rows):
    """(M, y, developer) of the H1 regression, or None if the gate fails: the
    windows and gate of section 6.1, written again from analyse_h1."""
    rel, meas, fr, seg = sim["rel"][rows], obs["measured"][rows], obs["frontier"][rows], sim["seg"][rows]
    s, k = obs["s_obs"][rows], obs["k_obs"][rows]
    recs = []
    for w in range(1, ps.YEARS):
        r = ps.seg_slopes(rel, meas, fr & (rel >= w) & (rel < w + 1), seg)
        ok = ~np.isnan(r) & (s[:, w] <= conf.S_CAP) & (s[:, w + 1] <= conf.S_CAP)
        dz = np.log(1 - s[:, w]) - np.log(1 - s[:, w + 1])
        recs += [(d, w, r[d], dz[d], k[d, w + 1] - k[d, w]) for d in np.nonzero(ok)[0]]
    if not recs:
        return None
    a = np.array(recs)
    dev, n = np.unique(a[:, 0], return_counts=True)
    qual = dev[n >= conf.MIN_WINDOWS]
    if len(qual) < conf.MIN_DEVS:
        return None
    a = a[np.isin(a[:, 0], qual)]
    wins = np.unique(a[:, 1])
    M = np.column_stack([a[:, 3], a[:, 4], a[:, [0]] == qual[None, :], a[:, [1]] == wins[None, 1:]]).astype(float)
    return M, a[:, 2], a[:, 0]


def same_as_script(design, out):
    """The analysis script's own H1 function on the same windows."""
    if design is None:
        return
    M, y, g = design
    qual = sorted(set(g))
    wdum = M[:, 2 + len(qual):]
    w = np.where(wdum.any(1), wdum.argmax(1) + 1, 0) if wdum.shape[1] else np.zeros(len(y), int)
    recs = [dict(unit=a, dev=a, w=int(b), r=r, dz=m[0], dk=m[1], b0=int(b), b1=int(b) + 1, v0=1e-4, v1=1e-4)
            for a, b, r, m in zip(g, w, y, M)]
    h = conf.h1_estimate(recs, qual)
    assert h["outcome"] == out[0] and (out[1] is None or abs(h["lo"] - out[1]) < 1e-9), (h, out)


def new_outcome(sim, obs, rows):
    """(outcome, lower bound, scaled condition number or None)."""
    d = h1_design(sim, obs, rows)
    if d is None or d[0].shape[0] - d[0].shape[1] < 2:
        return "not identifiable", None, None
    M, y, g = d
    c = conf.condition(M)
    if not conf.estimable(M):
        return "not identifiable", None, c
    coef, half, _ = conf.wider_interval(M, y, g)
    lo = float(coef[0] - half[0])
    return conf.decide_h1(lo), lo, c


def with_check5(obs):
    """S figures with validity check 5: a series without 4 consecutive yearly figures is dropped."""
    if "_check5" not in obs:
        s = obs["s_obs"].copy()
        run = best = np.zeros(len(s), int)
        for b in range(1, ps.YEARS + 1):
            run = np.where(np.isfinite(s[:, b]), run + 1, 0)
            best = np.maximum(best, run)
        s[best < prep.CONSECUTIVE_MIN, 1:] = np.nan
        obs["_check5"] = dict(obs, s_obs=s)
    return obs["_check5"]


def three(sim, obs, rows):
    n, share, shares, chunk = POS
    POS[0] += 1
    if n // chunk % shares != share:
        return NONE
    if "_date" not in sim:
        sim["_date"] = dict(sim, rel=dates.to_days(sim["rel"], "date"))
    a = frozen_h1(sim, obs, rows)
    b = new_outcome(sim, obs, rows)
    c = new_outcome(sim["_date"], with_check5(obs), rows)
    if n < CHECK:
        same_as_script(h1_design(sim["_date"], with_check5(obs), rows), c)
    REC.append((n, OUT.index(a["outcome"]), OUT.index(b[0]), OUT.index(c[0]),
                abs(b[1] - a["lo"]) if b[1] is not None and a["lo"] is not None else 0.0,
                max(b[2] or 0.0, c[2] or 0.0),
                a["lo"] if a["lo"] is not None else np.nan, b[2] if b[2] is not None else np.nan))
    return a


def one(job):
    i, devs, lam, noise, scen, seed, chunk, reps, share, shares = job
    ps.analyse_h1 = three
    REC.clear()
    POS[:] = [0, share, shares, chunk]
    rng = np.random.default_rng(seed)
    for _ in range(reps // chunk):
        ps.run(devs, lam, noise, chunk, ps.SC[scen], tests=("H1",), rng=rng)
    return i, share, np.array(REC)


def published():
    out = {}
    for line in (HERE / "power_results_v0.8.md").read_text(encoding="utf-8").splitlines():
        c = [x.strip() for x in line.split("|")]
        m = re.findall(r"(\d+) / (\d+) = [\d.]+% \(pass if", line)
        if len(c) > 10 and m:
            out[c[1]] = [(int(a), int(b)) for a, b in m]
    return out


def main():
    smoke = "--smoke" in sys.argv
    args = [a for a in sys.argv[1:] if a != "--smoke"]
    path, keep = args[0], Path(args[1]) if len(args) > 1 else None
    pub, jobs = published(), []
    keys = {}
    for i, (row, test, scen, noise, devs) in enumerate(ps.LOCK_ROWS):
        if test == "H1":
            keys.setdefault(tuple(sorted((k, v) for k, v in ps.SC[scen].items()
                                         if k in ("variant", "idio", "rho_zk", "rho_zk_year"))) + (("zero", "λ = 0" in scen),), []).append(i)
    with ProcessPoolExecutor(max_workers=12) as ex:
        lam = {}
        fut = {ex.submit(ps.lock_lambda, "H1", ps.LOCK_ROWS[v[0]][2], {}): v for v in keys.values()}
        for f in as_completed(fut):
            lam.update({i: f.result() for i in fut[f]})
        print("lambda ready for", len(lam), "rows", flush=True)
        for i, l in lam.items():
            row, test, scen, noise, devs = ps.LOCK_ROWS[i]
            seed, chunk, reps = (777000 + i, 50, 200) if smoke else (ps.SEED_LOCK + i, ps.CHUNK_LOCK, pub[row][0][1])
            k = SHARES.get(row, 1)
            jobs += [(i, devs, l, noise, scen, seed, chunk, reps, s, k) for s in range(k)]
        jobs.sort(key=lambda j: (-j[9], -j[7] * j[1]))         # the longest first
        res = {}
        for f in as_completed([ex.submit(one, j) for j in jobs]):
            i, share, rec = f.result()
            if keep:
                np.save(keep / ("%s_%d.npy" % (ps.LOCK_ROWS[i][0], share)), rec)
            res.setdefault(i, []).append(rec)
            print("done", ps.LOCK_ROWS[i][0], share, len(rec), flush=True)
    for i, parts in res.items():
        rec = np.concatenate(parts)
        rec = rec[rec[:, 0].argsort()]
        assert np.array_equal(rec[:, 0], np.arange(len(rec))), "runs missing"
        res[i] = rec[:, 1:]
    write_report(res, pub, smoke, path)


def stops_where_the_grid_did(o):
    """The grid's stopping rule, on the frozen arm: the last chunk was needed."""
    before = o[:-ps.CHUNK_LOCK]
    return len(o) == ps.MAX_REPS_LOCK or (o != 2).sum() >= ps.MIN_DENOM > (before != 2).sum()


def write_report(res, pub, smoke, path):
    L = ["# Bridging check of the current H1 procedure against the v0.8 lock grid", "",
         "Generated by `02-model/bridge_h1_v08.py`. Do not edit by hand. Rules: [`BRIDGE_H1_v0.8.md`](BRIDGE_H1_v0.8.md)."
         + (" **SMOKE RUN: other seeds, not a result.**" if smoke else ""), "",
         "| Row | Runs | Tested | Frozen: all runs; identifiable | Solver: all runs; identifiable | Current: all runs; identifiable | Outcomes changed: solver, current |",
         "|---|---|---|---|---|---|---|"]
    ok_repro, ok_rate, ok_same = True, True, True
    trans = np.zeros((2, 3, 3), int)
    worst, dmax, cmax, short = {a: (0, "") for a in ARMS}, 0.0, 0.0, []
    for i in sorted(res):
        row, rec = ps.LOCK_ROWS[i][0], res[i]
        o, cells = rec[:, :3].astype(int), []
        tested = row not in ps.REPORTED_ROWS
        for a, arm in enumerate(ARMS):
            k, n, m = int((o[:, a] == 0).sum()), len(o), int((o[:, a] != 2).sum())
            if a == 0:
                ok_repro &= [(k, n), (k, m)] == pub[row] and stops_where_the_grid_did(o[:, 0])
            txt = []
            for den in (n, m):
                good = den > 0 and k <= ps.pass_count(den)
                txt.append("%d / %d = %.3f%% (limit %d)%s" % (k, den, 100 * k / den if den else float("nan"),
                                                               ps.pass_count(den) if den else 0, "" if good else " **above**"))
                if tested:
                    ok_rate &= good or a == 0
                    if smoke:
                        continue
                    if den < ps.MIN_DENOM:
                        short.append("%s (%s, n = %d)" % (row, arm, den))
                    elif k / den > worst[arm][0]:
                        worst[arm] = (k / den, row)
            cells.append("; ".join(txt))
        ch = [int((o[:, 0] != o[:, a]).sum()) for a in (1, 2)]
        # criterion 3: a difference is allowed only as a refusal by the conditioning
        # limit, or with the frozen lower bound within NEAR of 0.5
        diff = o[:, 0] != o[:, 1]
        fine = ((o[:, 1] == 2) & (rec[:, 6] > conf.COND_MAX)) | ((o[:, 1] != 2) & (abs(rec[:, 5] - ps.SESOI_BETA) < NEAR))
        ok_same &= not (diff & ~fine).any()
        for a in (1, 2):
            np.add.at(trans[a - 1], (o[:, 0], o[:, a]), 1)
        dmax, cmax = max(dmax, rec[:, 3].max()), max(cmax, rec[:, 4].max())
        L.append("| %s | %d | %s | %s | %d, %d |" % (row, len(o), "yes" if tested else "reported", " | ".join(cells), *ch))
    L += ["", "- **Criterion 1**, the frozen arm reproduces every published H1 count: %s" % ("met" if ok_repro else "NOT MET"),
          "- **Criterion 2**, every tested rate passes in the solver and the current arm: %s" % ("met" if ok_rate else "NOT MET"),
          "- **Criterion 3**, no unexplained difference between the frozen and the solver arm: %s" % ("met" if ok_same else "NOT MET"),
          "", "Runs: %d. Largest difference in the lower bound, solver against frozen: %.2g. Largest scaled condition number: %.3g (limit %.0e)."
          % (sum(len(r) for r in res.values()), dmax, cmax, conf.COND_MAX),
          "Highest tested full-size rate: %s." % "; ".join("%s %.3f%% (%s)" % (a, 100 * w[0], w[1]) for a, w in worst.items()),
          "Tested rates with a denominator below %d: %s." % (ps.MIN_DENOM, ", ".join(short) or "none")]
    for a in (0, 1):
        L += ["", "Frozen (down) against %s (across), all rows:" % ARMS[a + 1], "", "| | " + " | ".join(OUT) + " |", "|---|---|---|---|"]
        L += ["| %s | %s |" % (OUT[x], " | ".join(map(str, trans[a][x]))) for x in range(3)]
    Path(path).write_text("\n".join(L) + "\n", encoding="utf-8")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
