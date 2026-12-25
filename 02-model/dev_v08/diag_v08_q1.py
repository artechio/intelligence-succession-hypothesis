"""v0.8 development diagnostic (POST HOC, after the v0.7 lock run; development
seeds 20300201 + i only). Q1's one-sided miss (upper bound below the realised g)
under scale turnover, by gap between suite versions, noise and developers, at
population g = 0.105. 25,000 replications per row (first attempt at 40,000 with
14 processes ran out of memory and printed nothing). Reports the number of runs
passing the gate and the one-sided misses.
Run from the repository root."""
import sys; sys.path.insert(0, "02-model"); sys.stdout.reconfigure(encoding="utf-8")
from concurrent.futures import ProcessPoolExecutor
import power_simulation as ps

SEED0, REPS = 20300201, 25000
ROWS = []
for gap in [(0.5, 1.0), (0.75, 1.5), (1.0, 2.0)]:
    for scale in [(0.85, 1.15), (0.7, 1.3)]:
        for noise, devs in [("today", 10), ("today", 20), ("precise", 20)]:
            ROWS.append(({"turnover": "scale", "scale": scale, "gap": gap}, noise, devs))
ROWS.append(({"variant": "smooth", "turnover": "scale", "scale": (0.7, 1.3), "gap": (0.5, 1.0)}, "today", 20))  # HO-4 form
ROWS.append(({"turnover": "offset", "gap": (0.5, 1.0)}, "today", 10))

def one(args):
    i, sc, noise, devs = args
    dgp = {k: v for k, v in sc.items() if k in ("variant", "idio", "rho_zk", "rho_zk_year")}
    lam = ps.solve_lam(ps.SESOI_Q1, "q1", dgp)
    r = ps.run(devs, lam, noise, REPS, sc, seed=SEED0 + i, tests=("Q1",))
    n = r["q1_n_est"]
    return i, sc, noise, devs, lam, n, r["q1_miss_lo"], r["q1_miss_hi"], r["q1_false_sup"], r["q1_false_con"]

if __name__ == "__main__":
    args = [(i, sc, noise, devs) for i, (sc, noise, devs) in enumerate(ROWS)]
    with ProcessPoolExecutor(max_workers=6) as ex:
        out = []
        for x in ex.map(one, args):
            out.append(x); print('done row', x[0], flush=True)
    print("options | noise | devs | lambda | gate-passing | lower above g | upper below g | false sup / con (all runs)")
    for i, sc, noise, devs, lam, n, lo, hi, fs, fc in out:
        print("%s | %s | %d | %.3f | %d | %.3f%% | %.3f%% | %.3f%% / %.3f%%" % (
            sc, noise, devs, lam, n, 100 * lo / max(n, 1), 100 * hi / max(n, 1), 100 * fs / REPS, 100 * fc / REPS))
