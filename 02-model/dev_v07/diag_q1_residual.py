"""v0.7 development diagnostic (development seed 20251421 + offsets; not a lock run).

Runs against power_simulation.py as frozen for v0.6 (commit 1d95e9a).
Target: the v0.6 within-version g on the true path (sim["g_true"]); interval as
registered (mean of g_d, t interval across developers).
For each case and frontier selection ("record" = v0.6 rule; "designated" =
every release, chosen without the measured figure), over gate-passing runs:
  z = (estimate - target) / SE, SE = sd(g_d)/sqrt(D):
  mean, sd and skewness of z; the two one-sided misses; and the misses split
  by the number of qualifying developers D (to see whether the gate, which
  conditions on fitted values, matters).

Usage: python diag_q1_residual.py REPS CASE
"""
import math
import sys
from pathlib import Path
import numpy as np
from scipy import stats
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import power_simulation as ps

DEV_SEED = 20251421
CASES = {  # name: (scenario dict, noise, devs, lam)
    "Q1-12": (ps.SC["suite turnover, scale 0.85–1.15"], "today", 20, 0.668),
    "Q1-15": (ps.SC["suite turnover, scale 0.85–1.15, every 0.5–1 years"], "today", 10, 0.668),
    "Q1-18": (ps.SC["industry shocks + suite turnover, scale 0.85–1.15"], "today", 20, 0.707),
    "IS+turnover precise 10": (ps.SC["industry shocks + suite turnover, scale 0.85–1.15"], "precise", 10, 0.707),
    "IS+turnover precise 20": (ps.SC["industry shocks + suite turnover, scale 0.85–1.15"], "precise", 20, 0.707),
}


def run(case, reps, seed):
    sc, noise, devs, lam = CASES[case]
    sigma_c, sigma_s = ps.NOISE[noise]
    rng = np.random.default_rng(seed)
    out = {s: dict(z=[], D=[], lo=[], hi=[]) for s in ("record", "designated")}
    chunk = max(1, 4000 // devs)
    for start in range(0, reps, chunk):
        m = min(chunk, reps - start)
        sim = ps.simulate(rng, m * devs, lam, sc, groups=m)
        obs = ps.measure(rng, sim, sigma_c, sigma_s, sc)
        for k in range(m):
            rows = np.arange(k * devs, (k + 1) * devs)
            rel, meas, seg = sim["rel"][rows], obs["measured"][rows], sim["seg"][rows]
            for sel in out:
                use = (obs["frontier"][rows] if sel == "record" else sim["valid"][rows]) & (rel > 0)
                gs, ts = [], []
                for d in range(devs):
                    g_d, _ = ps.q1_fit(rel[d][use[d]] - 2.5, meas[d][use[d]], seg[d][use[d]])
                    if g_d is not None:
                        gs.append(g_d); ts.append(sim["g_true"][rows][d])
                D = len(gs)
                if D < ps.MIN_DEVS:
                    continue
                a = float(np.mean(gs)); se = float(np.std(gs, ddof=1) / math.sqrt(D))
                tq = stats.t.ppf(0.975, D - 1)
                real = float(np.mean(ts))
                o = out[sel]
                o["z"].append((a - real) / se); o["D"].append(D)
                o["lo"].append(a - tq * se > real); o["hi"].append(a + tq * se < real)
    return out


if __name__ == "__main__":
    reps, case = int(sys.argv[1]), sys.argv[2]
    res = run(case, reps, DEV_SEED + 100 * list(CASES).index(case))
    for sel, o in res.items():
        z, D = np.array(o["z"]), np.array(o["D"])
        lo, hi = np.array(o["lo"]), np.array(o["hi"])
        print(f"{case:24s} {sel:10s} n={len(z):6d} z: mean={z.mean():+.3f} sd={z.std(ddof=1):.3f} "
              f"skew={stats.skew(z):+.3f} P(lo>t)={lo.mean():.4f} P(hi<t)={hi.mean():.4f}", flush=True)
        for dv in np.unique(D):
            s = D == dv
            if s.sum() >= 500:
                print(f"{'':24s} {'':10s}   D={dv:2d} n={s.sum():6d} P(lo>t)={lo[s].mean():.4f} "
                      f"P(hi<t)={hi[s].mean():.4f} z mean={z[s].mean():+.3f} sd={z[s].std(ddof=1):.3f}", flush=True)
