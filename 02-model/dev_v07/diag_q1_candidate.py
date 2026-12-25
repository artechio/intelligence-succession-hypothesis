"""v0.7 development diagnostic (development seed 20251321 + offsets; not a lock run).

Runs against power_simulation.py as frozen for v0.6 (commit 1d95e9a).
Candidate Q1 changes, compared with the v0.6 procedure:
  sel  "record"     v0.6: frontier = record-high measured figure within a version
       "designated" frontier chosen without using the measured figure (in the
                    simulation every release is a frontier-class model)
  tgt  "path"       v0.6: target = the Q1 fit on each developer's true path
                    every four weeks (within-version g)
       "releases"   target = the same fit on the true ln C at the developer's
                    selected release dates (noise-free; same versions)
Reports, over gate-passing runs: one-sided misses against the target, false
supported / contradicted (against target vs 0.105), outcome rates.

Usage: python diag_q1_candidate.py REPS ROW [ROW ...]
"""
import math
import sys
from pathlib import Path
import numpy as np
from scipy import stats
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import power_simulation as ps

DEV_SEED = 20251321
ROWS = {  # name: (scenario, noise, devs, lam)
    "Q1-18": ("industry shocks + suite turnover, scale 0.85–1.15", "today", 20, 0.707),
    "Q1-12": ("suite turnover, scale 0.85–1.15", "today", 20, 0.668),
    "Q1-7":  ("industry shocks", "today", 20, 0.707),
    "Q1-3":  ("main", "today", 20, 0.668),
    "Q1-15": ("suite turnover, scale 0.85–1.15, every 0.5–1 years", "today", 10, 0.668),
    "Q1-21": ("suite turnover, scale 0.5–1.5", "precise", 10, 0.668),
    "Q1-20": ("developer shocks + suite turnover, scale 0.7–1.3, every 0.75–1.5 years", "precise", 20, 0.668),
    # added after the residual diagnostic (second run of this script):
    "Q1-13": ("suite turnover, scale 0.85–1.15", "precise", 20, 0.668),
    "IS+turnover precise 20": ("industry shocks + suite turnover, scale 0.85–1.15", "precise", 20, 0.707),
}
VARIANTS = [("record", "path"), ("designated", "path"), ("record", "releases"), ("designated", "releases")]


def target_fit(tau, y, sg):
    """g of the Q1 fit without the gate (used only for noise-free targets)."""
    tot = np.zeros(len(ps.G_GRID))
    for k in np.unique(sg):
        m = sg == k
        if m.sum() < 2:
            continue
        U = ps.g_basis(tau[m]); U = U - U.mean(0)
        yy = y[m] - y[m].mean()
        suu = (U * U).sum(0); suy = yy @ U
        tot += yy @ yy - suy * suy / suu
    return ps.refine(tot)[0]


def run(row, reps, seed):
    scen, noise, devs, lam = ROWS[row]
    sc = ps.SC[scen]
    sigma_c, sigma_s = ps.NOISE[noise]
    rng = np.random.default_rng(seed)
    res = {v: dict(n=0, lo=0, hi=0, fs=0, fc=0, sup=0, con=0) for v in VARIANTS}
    chunk = max(1, 4000 // devs)
    for start in range(0, reps, chunk):
        m = min(chunk, reps - start)
        sim = ps.simulate(rng, m * devs, lam, sc, groups=m)
        obs = ps.measure(rng, sim, sigma_c, sigma_s, sc)
        for k in range(m):
            rows = np.arange(k * devs, (k + 1) * devs)
            rel, meas, seg = sim["rel"][rows], obs["measured"][rows], sim["seg"][rows]
            truec = sim["true_c_rel"][rows]
            for sel, tgt in VARIANTS:
                use_all = (obs["frontier"][rows] if sel == "record" else sim["valid"][rows]) & (rel > 0)
                gs, ts = [], []
                for d in range(devs):
                    u = use_all[d]
                    g_d, _ = ps.q1_fit(rel[d][u] - 2.5, meas[d][u], seg[d][u])
                    if g_d is None:
                        continue
                    gs.append(g_d)
                    ts.append(sim["g_true"][rows][d] if tgt == "path"
                              else target_fit(rel[d][u] - 2.5, truec[d][u], seg[d][u]))
                D = len(gs)
                if D < ps.MIN_DEVS:
                    continue
                a = float(np.mean(gs)); se = float(np.std(gs, ddof=1) / math.sqrt(D))
                tq = stats.t.ppf(0.975, D - 1)
                lo, hi = a - tq * se, a + tq * se
                real = float(np.mean(ts))
                r = res[(sel, tgt)]
                r["n"] += 1; r["lo"] += lo > real; r["hi"] += hi < real
                sup, con = lo > ps.SESOI_Q1, hi < ps.SESOI_Q1
                r["sup"] += sup; r["con"] += con
                r["fs"] += sup and real < ps.SESOI_Q1
                r["fc"] += con and real >= ps.SESOI_Q1
    return res


if __name__ == "__main__":
    reps = int(sys.argv[1])
    for i, row in enumerate(sys.argv[2:]):
        res = run(row, reps, DEV_SEED + 100 * list(ROWS).index(row))
        for v, r in res.items():
            n = r["n"]
            print(f"{row:6s} sel={v[0]:10s} tgt={v[1]:8s} n={n:6d} P(lo>t)={r['lo']/n:.4f} "
                  f"P(hi<t)={r['hi']/n:.4f} falseSup={r['fs']/n:.4f} falseCon={r['fc']/n:.4f} "
                  f"sup={r['sup']/n:.3f} con={r['con']/n:.3f}", flush=True)
