"""v0.8 check after the lock (POST HOC; after the sixth GPT-6.2 re-review of
v0.8, finding 6). How often H1 is "supported" when the true beta lies on either
side of the threshold 0.5.

Below 0.5 every "supported" is false; above 0.5 it is true, so there the rate is
power, not error. Four rows of the v0.8.1 grid, chosen before the run: H1-1 (3
developers), H1-13 (industry and developer shocks), HO7-2 (the highest tested
rate; 5 developers) and HO-2 (the critic's). Six true values of beta, set as in
the grid but with 10 populations of 20,000 (seeds 301-310) and linear
interpolation in lambda; 0.5 itself is taken from the grid's committed counts.
REPS replications each, with the same random draws at every beta (seed 20341224).
The analysis is the registered run_h1, through the grid's own program.

Descriptive; it changes no rule, row or verdict, and it covers these models only.
    python 02-model/dev_v08/diag_v08_threshold.py
"""
import json
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE))
import lock_h1_v081 as L  # noqa: E402
import numpy as np  # noqa: E402

SEED, REPS, BLOCK, WORKERS = 20341224, 10000, 1000, 4
ROWS = [r for r in L.ROWS if r[1] in ("H1-1", "H1-13", "HO7-2", "HO-2")]
TARGETS = (0.3, 0.4, 0.45, 0.55, 0.6, 0.7)
FACTORS = (0.5, 0.7, 0.85, 1.0, 1.15, 1.3, 1.5)

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    with ProcessPoolExecutor(max_workers=WORKERS) as ex:
        base = {r[1]: L.LAMBDA[L.process(r[2])][0] for r in ROWS}
        b = np.array(list(ex.map(L.beta, [(L.process(r[2]), f * base[r[1]], s) for r in ROWS for f in FACTORS
                                          for s in range(301, 311)]))).reshape(len(ROWS), len(FACTORS), 10).mean(2)
        assert (np.diff(b, axis=1) > 0).all() and (b[:, 0] < min(TARGETS)).all() and (b[:, -1] > max(TARGETS)).all(), b
        lam = {(r[1], t): float(np.interp(t, b[k], [f * base[r[1]] for f in FACTORS])) for k, r in enumerate(ROWS) for t in TARGETS}
        jobs = [((r[1], t), (r[0], c, r[2], r[3], r[4], lam[r[1], t], SEED, BLOCK))
                for r in ROWS for t in TARGETS for c in range(REPS // BLOCK)]
        res = list(ex.map(L.chunk, [j for _, j in jobs]))
    tot = {}
    for (key, _), out in zip(jobs, res):
        for o, n in out[2].items():
            tot.setdefault(key, dict.fromkeys(L.OUTCOMES, 0))[o] += n
    grid = json.loads((HERE / "lock_h1_v081_counts.json").read_text(encoding="utf-8"))["chunks"]
    for r in ROWS:
        tot[r[1], 0.5] = {o: sum(c[0][o] for c in grid[str(r[0])]) for o in L.OUTCOMES}
    print("H1 \"supported\": share of all runs / of identifiable runs (count of identifiable runs); %d runs per cell, "
          "beta = 0.5 from the v0.8.1 grid" % REPS)
    ts = sorted(TARGETS + (0.5,))
    print("row | " + " | ".join("beta %.2f%s" % (t, " (false)" if t <= 0.5 else " (true)") for t in ts))
    for r in ROWS:
        cells = []
        for t in ts:
            c = tot[r[1], t]
            n = sum(c.values())
            ident = n - c[L.conf.NOT_ID]
            cells.append("%.2f%% / %.2f%% (%d)" % (100 * c["supported"] / n, 100 * c["supported"] / ident, ident))
        print("%s | %s" % (r[1], " | ".join(cells)))
    print("lambda: " + "; ".join("%s %s" % (r[1], ", ".join("%.2f: %.4f" % (t, lam[r[1], t]) for t in TARGETS)) for r in ROWS))
