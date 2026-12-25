"""v0.8 development diagnostic (POST HOC; development seeds 20300601 + i only;
after the second GPT-6.2 re-review of v0.8, finding 1). How the registered H1
bias analysis (section 6.1, a residual-direction perturbation) behaves when
selective attribution is present and when it is not.

For each row, replications are simulated as in the lock grid (very precise
noise, 20 developers). The simulator's own H1 procedure screens the runs: those
whose lower bound is above SCREEN (0.3, below the 0.5 that "supported" needs)
are written to raw records, prepared and analysed by the analysis script, and
the runs it calls "supported", up to CAP_FULL per row, have their bias analysis
summarised. The screen is looser than the decision because the files round
release dates to whole days, which can move a release across a window
boundary; the simulator, given the same rounded dates, agrees with the analysis
script exactly (parity test). So "supported / runs" counts the analysis
script's "supported" among screened runs; a run below the screen that the
rounding would lift above 0.5 is missed (rare). Descriptive; it changes no rule, row or verdict.

Rows at the H1 threshold (true beta = 0.5 under the row's data-generating
process), where every "supported" is false, and rows with a true effect
(true beta = 0.7), where every "supported" is right.

Run from the repository root:
    python 02-model/dev_v08/diag_v08_bias_analysis.py
"""
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "04-analysis" / "tests"))
sys.dont_write_bytecode = True
import numpy as np  # noqa: E402
import test_against_simulation as T  # noqa: E402  (to_raw, and the three scripts)

ps, prep, conf = T.ps, T.prep, T.conf
SEED0, DEVS, NOISE, CAP_FULL, SCREEN = 20300601, 20, "very precise", 400, 0.3
DEV02 = {"idio": 0.2}
IND02 = {"variant": "industry shocks", "idio": 0.2}
ROWS = [  # (name, scenario, target true beta, replications)
    ("no selective attribution: developer shocks 0.2", DEV02, 0.5, 25000),
    ("H1-R1 form: selective x0.02 + developer shocks 0.2", dict(DEV02, selective=0.02), 0.5, 25000),
    ("H1-R2 form: selective x0.05 + developer shocks 0.2", dict(DEV02, selective=0.05), 0.5, 25000),
    ("no selective attribution: industry + developer shocks 0.2", IND02, 0.5, 25000),
    ("H1-R3 form: selective x0.25 + industry + developer shocks 0.2", dict(IND02, selective=0.25), 0.5, 25000),
    ("HO7-1 form: selective x1 + industry + developer shocks 0.2", dict(IND02, selective=True), 0.5, 25000),
    ("true effect, no selective attribution: developer shocks 0.2", DEV02, 0.7, 2000),
    ("true effect + selective x0.05 + developer shocks 0.2", dict(DEV02, selective=0.05), 0.7, 2000),
]


def one(args):
    i, name, sc, target, reps = args
    dgp = {k: v for k, v in sc.items() if k in ("variant", "idio", "rho_zk", "rho_zk_year")}
    lam = ps.solve_lam(target, "beta", dgp)
    rng = np.random.default_rng(SEED0 + i)
    sigma_c, sigma_s = ps.NOISE[NOISE]
    B = prep.boundary_dates(T.LOCK)
    n_sup = n_ident = 0
    out = []
    chunk = max(1, 4000 // DEVS)
    for start in range(0, reps, chunk):
        m = min(chunk, reps - start)
        sim = ps.simulate(rng, m * DEVS, lam, sc, groups=m)
        obs = ps.measure(rng, sim, sigma_c, sigma_s, sc)
        for k in range(m):
            rows = np.arange(k * DEVS, (k + 1) * DEVS)
            h = ps.analyse_h1(sim, obs, rows)
            n_ident += h["outcome"] != "not identifiable"
            if h["lo"] is None or h["lo"] <= SCREEN:
                continue
            raw, rel = T.to_raw(sim, obs, rows, B)
            p = prep.prepare(None, raw=raw)
            r = conf.run_h1(p["capability"], p["boundaries"], bias=len(out) < CAP_FULL)[0]
            if r["outcome"] != "supported":
                continue
            n_sup += 1
            if len(out) < CAP_FULL:
                out.append(r["bias_analysis"])
    return i, name, lam, target, reps, n_ident, n_sup, out


def q(a, p):
    return float(np.quantile(a, p)) if len(a) else float("nan")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    with ProcessPoolExecutor(max_workers=6) as ex:
        res = sorted(ex.map(one, [(i,) + r for i, r in enumerate(ROWS)]))
    print("Bias analysis (section 6.1) in runs giving 'supported'; development seeds %d + i; %s noise, %d developers."
          % (SEED0, NOISE, DEVS))
    print("ratio = sd of the tipping error in Z / median reported SE of dZ; 'none' = no tipping point for k up to %g."
          % conf.BIAS_K_MAX)
    print()
    print("row | lambda | true beta | supported / runs | analysed | none | ratio: q10 / median / q90 | "
          "share ratio < 1 / < 2 / < 5 | sd error Z: median | S points (first-order): median")
    for i, name, lam, target, reps, n_ident, n_sup, out in res:
        found = [b for b in out if b.get("k") is not None]
        ratio = np.array([b["ratio_to_reported_se"] for b in found if b.get("ratio_to_reported_se") is not None])
        sdz = np.array([b["sd_error_z"] for b in found])
        spt = np.array([b["sd_error_s_points"] for b in found])
        print("%s | %.4f | %.1f | %d / %d (%.2f%%) | %d | %d | %.2f / %.2f / %.2f | %.2f / %.2f / %.2f | %.4f | %.2f"
              % (name, lam, target, n_sup, reps, 100 * n_sup / reps, len(out), len(out) - len(found),
                 q(ratio, 0.1), q(ratio, 0.5), q(ratio, 0.9),
                 (ratio < 1).mean() if len(ratio) else float("nan"),
                 (ratio < 2).mean() if len(ratio) else float("nan"),
                 (ratio < 5).mean() if len(ratio) else float("nan"),
                 q(sdz, 0.5), q(spt, 0.5)))
