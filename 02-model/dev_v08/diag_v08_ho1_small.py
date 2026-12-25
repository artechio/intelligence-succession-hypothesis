"""v0.8 development diagnostic (POST HOC; development seeds 20300121 + i only).
Follow-up to diag_v08_ho1: false "supported" at small strengths of selective
attribution (multiples of the v0.7 strength 0.05), H1 only, very precise noise,
20 developers, true beta = 0.5. 25,000 replications per row.
Run from the repository root."""
import sys; sys.path.insert(0, "02-model"); sys.stdout.reconfigure(encoding="utf-8")
from concurrent.futures import ProcessPoolExecutor
import power_simulation as ps

SEED0, REPS, DEVS, NOISE = 20300121, 25000, 20, "very precise"
ROWS = []
for base_name, base in [("HO-1 form (industry + dev 0.2)", {"variant": "industry shocks", "idio": 0.2}),
                        ("developer shocks 0.2", {"idio": 0.2}),
                        ("developer shocks 0.15", {"idio": 0.15})]:
    for m in [0.02, 0.05, 0.1, 0.15]:
        ROWS.append(("%s, selective x%g" % (base_name, m), dict(base, selective=m)))

def one(args):
    i, name, sc = args
    dgp = {k: v for k, v in sc.items() if k in ("variant", "idio", "rho_zk", "rho_zk_year")}
    lam = ps.solve_lam(ps.SESOI_BETA, "beta", dgp)
    r = ps.run(DEVS, lam, NOISE, REPS, sc, seed=SEED0 + i, tests=("H1",))
    k = r["h1"]["supported"]; ident = REPS - r["h1"]["not identifiable"]
    return i, name, lam, k, ident, r["est_h1"]

if __name__ == "__main__":
    with ProcessPoolExecutor(max_workers=6) as ex:
        out = []
        for x in ex.map(one, [(i, n, sc) for i, (n, sc) in enumerate(ROWS)]):
            out.append(x); print('done row', x[0], flush=True)
    print("row | lambda | false supported, all runs | identifiable runs | median beta-hat")
    for i, name, lam, k, ident, est in out:
        print("%s | %.3f | %d / %d = %.3f%% | %.3f%% | %.3f" % (name, lam, k, REPS, 100 * k / REPS, 100 * k / max(ident, 1), est))
