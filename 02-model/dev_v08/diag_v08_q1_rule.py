"""v0.8 development diagnostic (POST HOC; development seeds 20300601 + i only).
One test of the observer-approved Q1 rule (a suite version counts only with at
least 3 frontier models of the developer spanning at least 0.75 years; values
fixed before this run), in the cells of diag_v08_q1 / diag_v08_q1_bias.
Reports the share of runs passing the gate, the bias, the one-sided misses and
the false decisions over all runs. Run from the repository root."""
import sys; sys.path.insert(0, "02-model"); sys.stdout.reconfigure(encoding="utf-8")
from concurrent.futures import ProcessPoolExecutor
import numpy as np, power_simulation as ps

SEED0 = 20300601
ROWS = []
for gap in [(0.5, 1.0), (0.75, 1.5), (1.0, 2.0)]:
    for noise, devs in [("today", 10), ("today", 20), ("precise", 20)]:
        ROWS.append(({"turnover": "scale", "scale": (0.7, 1.3), "gap": gap}, noise, devs, 40000))
ROWS.append(({"variant": "smooth", "turnover": "scale", "scale": (0.7, 1.3), "gap": (0.5, 1.0)}, "today", 20, 40000))
ROWS.append(({}, "today", 10, 30000))

def one(args):
    i, sc, noise, devs, reps = args
    dgp = {k: v for k, v in sc.items() if k in ("variant", "idio", "rho_zk", "rho_zk_year")}
    lam = ps.solve_lam(ps.SESOI_Q1, "q1", dgp)
    r = ps.run(devs, lam, noise, reps, sc, seed=SEED0 + i, tests=("Q1",))
    est, real = np.array(r["raw"]["est_q1"]), np.array(r["raw"]["realised"])
    n = r["q1_n_est"]
    return (i, sc, noise, devs, reps, n, float(np.median(est - real)) if n else float("nan"),
            r["q1_miss_lo"] / max(n, 1), r["q1_miss_hi"] / max(n, 1), r["q1_false_sup"] / reps, r["q1_false_con"] / reps)

if __name__ == "__main__":
    out = []
    with ProcessPoolExecutor(max_workers=5) as ex:
        for x in ex.map(one, [(i,) + r for i, r in enumerate(ROWS)]):
            out.append(x); print("done row", x[0], flush=True)
    print("options | noise | devs | runs | gate-passing | median (estimate - realised g) | lower above g | upper below g | false sup / con (all runs)")
    for i, sc, noise, devs, reps, n, med, lo, hi, fs, fc in out:
        print("%s | %s | %d | %d | %d | %+.4f | %.3f%% | %.3f%% | %.3f%% / %.3f%%" % (sc, noise, devs, reps, n, med, 100 * lo, 100 * hi, 100 * fs, 100 * fc))
