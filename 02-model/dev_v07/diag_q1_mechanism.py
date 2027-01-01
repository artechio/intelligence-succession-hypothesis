"""v0.7 development diagnostic (development seed 20251221 + offsets; not a lock run).

Runs against power_simulation.py as frozen for v0.6 (commit 1d95e9a).
Mechanism of the one-sided Q1 miss (upper bound below the realised g) in
Q1-18-like scenarios: for 5, 10, 20, 40 developers, and with ingredients
switched off, report over gate-passing runs:
  bias = mean(estimate - realised), sd(estimate - realised),
  mean reported SE, ratio sd/SE, and the two one-sided miss rates.
A miss that grows with the number of developers points to an error shared
across developers within a run (bias that does not average out).

Usage: python diag_q1_mechanism.py REPS CASE [CASE ...]
"""
import math
import sys
from pathlib import Path
import numpy as np
from scipy import stats
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import power_simulation as ps

DEV_SEED = 20251221

CASES = {
    # name: (scenario dict, noise, lam, frontier rule on)
    "Q1-18 like":            ({"variant": "industry shocks", "turnover": "scale"}, "today", 0.707, True),
    "no industry shocks":    ({"turnover": "scale"}, "today", 0.668, True),
    "no turnover":           ({"variant": "industry shocks"}, "today", 0.707, True),
    "no noise":              ({"variant": "industry shocks", "turnover": "scale"}, "zero", 0.707, True),
    "no frontier rule":      ({"variant": "industry shocks", "turnover": "scale"}, "today", 0.707, False),
    "offset only + shocks":  ({"variant": "industry shocks", "turnover": "offset"}, "today", 0.707, True),
}
ps.NOISE["zero"] = (1e-9, 0.07)


def run(devs, case, reps, seed):
    sc, noise, lam, frontier = CASES[case]
    sigma_c, sigma_s = ps.NOISE[noise]
    rng = np.random.default_rng(seed)
    diff, ses, lo_m, hi_m = [], [], 0, 0
    chunk = max(1, 4000 // devs)
    for start in range(0, reps, chunk):
        m = min(chunk, reps - start)
        sim = ps.simulate(rng, m * devs, lam, sc, groups=m)
        obs = ps.measure(rng, sim, sigma_c, sigma_s, sc)
        if not frontier:
            obs["frontier"] = sim["valid"].copy()
        for k in range(m):
            rows = np.arange(k * devs, (k + 1) * devs)
            q = ps.analyse_q1(sim, obs, rows)
            if q["estimate"] is None:
                continue
            tq = stats.t.ppf(0.975, 2)  # placeholder, se recovered below
            half = (q["hi"] - q["lo"]) / 2
            diff.append(q["estimate"] - q["realised"])
            ses.append(half)
            lo_m += q["lo"] > q["realised"]
            hi_m += q["hi"] < q["realised"]
    n = len(diff)
    d = np.array(diff)
    return n, d.mean(), d.std(ddof=1), float(np.mean(ses)), lo_m / n, hi_m / n


if __name__ == "__main__":
    reps = int(sys.argv[1])
    cases = sys.argv[2:] or list(CASES)
    for ci, case in enumerate(CASES):
        if case not in cases:
            continue
        for di, devs in enumerate((5, 10, 20, 40)):
            n, b, sd, half, lo, hi = run(devs, case, reps, DEV_SEED + 100 * ci + di)
            print(f"{case:22s} devs={devs:2d} n={n:6d} bias={b:+.4f} sd={sd:.4f} "
                  f"halfwidth={half:.4f} bias/sd={b/sd:+.3f} P(lo>real)={lo:.4f} P(hi<real)={hi:.4f}",
                  flush=True)
