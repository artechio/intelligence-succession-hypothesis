"""v0.8 development diagnostic (POST HOC; development seeds 20300401 + i only).
Follow-up to diag_v08_q1, in its cells closest to failing (suite versions every
0.5-1 years, today's noise): median Q1 estimate minus median realised g, and
the one-sided misses, with enough replications that about 25,000 runs pass the
gate (10 developers: 60,000 runs; 20 developers: 36,000).
Run from the repository root."""
import sys; sys.path.insert(0, "02-model"); sys.stdout.reconfigure(encoding="utf-8")
from concurrent.futures import ProcessPoolExecutor
import numpy as np, power_simulation as ps

SEED0 = 20300401
ROWS = []
for scale in [(0.85, 1.15), (0.7, 1.3)]:
    for devs, reps in [(10, 60000), (20, 36000)]:
        ROWS.append(({"turnover": "scale", "scale": scale, "gap": (0.5, 1.0)}, "today", devs, reps))
ROWS.append(({"turnover": "scale", "scale": (0.85, 1.15), "gap": (0.5, 1.0)}, "precise", 20, 30000))

def one(args):
    i, sc, noise, devs, reps = args
    lam = ps.solve_lam(ps.SESOI_Q1, "q1", {})
    r = ps.run(devs, lam, noise, reps, sc, seed=SEED0 + i, tests=("Q1",))
    est, real = np.array(r["raw"]["est_q1"]), np.array(r["raw"]["realised"])
    n = r["q1_n_est"]
    return (i, sc, noise, devs, reps, n, float(np.median(est - real)), float(np.mean(est - real)),
            r["q1_miss_lo"] / n, r["q1_miss_hi"] / n)

if __name__ == "__main__":
    out = []
    with ProcessPoolExecutor(max_workers=5) as ex:
        for x in ex.map(one, [(i,) + r for i, r in enumerate(ROWS)]):
            out.append(x); print("done row", x[0], flush=True)
    print("options | noise | devs | runs | gate-passing | median (estimate - realised g) | mean | lower above g | upper below g")
    for i, sc, noise, devs, reps, n, med, mean, lo, hi in out:
        print("%s | %s | %d | %d | %d | %+.4f | %+.4f | %.3f%% | %.3f%%" % (sc, noise, devs, reps, n, med, mean, 100 * lo, 100 * hi))
