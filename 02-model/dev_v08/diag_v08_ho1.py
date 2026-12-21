"""v0.8 development diagnostic (POST HOC, after the v0.7 lock run; development
seeds 20300101 + i only). Which part of held-out row HO-1 drives its false
"supported" rate, and at what strength of selective attribution H1 still holds.
H1 only, very precise noise, 20 developers, lambda at true beta = 0.5 for each
row's data-generating process. 25,000 replications per row.
Run from the repository root."""
import sys; sys.path.insert(0, "02-model"); sys.stdout.reconfigure(encoding="utf-8")
from concurrent.futures import ProcessPoolExecutor
import numpy as np, power_simulation as ps

SEED0, REPS, DEVS, NOISE = 20300101, 25000, 20, "very precise"
ROWS = [
    ("industry + developer shocks 0.2 (no selective)", {"variant": "industry shocks", "idio": 0.2}),
    ("selective alone", {"selective": True}),
    ("selective + developer shocks 0.2", {"idio": 0.2, "selective": True}),
    ("selective + industry shocks", {"variant": "industry shocks", "selective": True}),
    ("HO-1 full (industry + dev 0.2 + selective)", {"variant": "industry shocks", "idio": 0.2, "selective": True}),
    ("HO-1 with selective x0.25", {"variant": "industry shocks", "idio": 0.2, "selective": 0.25}),
    ("HO-1 with selective x0.5", {"variant": "industry shocks", "idio": 0.2, "selective": 0.5}),
    ("HO-1 with selective x0.75", {"variant": "industry shocks", "idio": 0.2, "selective": 0.75}),
    ("selective + dev 0.2, x0.5", {"idio": 0.2, "selective": 0.5}),
]

def lam_for(sc):
    dgp = {k: v for k, v in sc.items() if k in ("variant", "idio", "rho_zk", "rho_zk_year")}
    return ps.solve_lam(ps.SESOI_BETA, "beta", dgp)

def one(args):
    i, name, sc = args
    lam = lam_for(sc)
    r = ps.run(DEVS, lam, NOISE, REPS, sc, seed=SEED0 + i, tests=("H1",))
    k = r["h1"]["supported"]; ident = REPS - r["h1"]["not identifiable"]
    return i, name, lam, k, ident, r["est_h1"]

if __name__ == "__main__":
    with ProcessPoolExecutor(max_workers=9) as ex:
        out = sorted(ex.map(one, [(i, n, sc) for i, (n, sc) in enumerate(ROWS)]))
    print("row | lambda | false supported, all runs | identifiable runs | limit (all) | median beta-hat")
    for i, name, lam, k, ident, est in out:
        print("%s | %.3f | %d / %d = %.3f%% | %d / %d = %.3f%% | %.2f%% | %.3f" % (
            name, lam, k, REPS, 100 * k / REPS, k, ident, 100 * k / max(ident, 1),
            100 * ps.pass_count(REPS) / REPS, est))
