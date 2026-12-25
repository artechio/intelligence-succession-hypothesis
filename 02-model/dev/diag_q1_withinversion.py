"""v0.6 development diagnostic (development seed only; not a lock run).

Non-circular check of the scale-free Q1 fit. Target: "within-version g" of a
developer = the same fit (intercept and scale per version, one g) applied to
the developer's FULL true ln C path on a four-weekly grid over (0, 5], with
each grid point assigned to the suite version current at that time. It does
not use the selected models or measurement noise; it depends only on the true
path and the version break times. Reports the one-sided misses of the
interval against it, and its gap to the whole-period g.
Scenarios already seen in development only (no held-out rows).
"""
import math
import sys
from pathlib import Path
import numpy as np
from scipy import stats
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import power_simulation as ps
from diag_q1_combine import curve, argmin_refined


def set_turnover_b(rng, sim, groups, gap=(1, 2), scale=None):
    """As diag_q1_scalefree.set_turnover, and also returns the break times per group."""
    n = sim["n"]
    devs = n // groups
    seg = np.zeros((n, ps.MAX_REL), int)
    off = np.zeros((n, 16))
    scl = np.ones((n, 16))
    brs = []
    for gi in range(groups):
        rows = slice(gi * devs, (gi + 1) * devs)
        br, tb = [], 0.0
        while True:
            tb += rng.uniform(*gap)
            if tb >= ps.YEARS:
                break
            br.append(tb)
        seg[rows] = np.searchsorted(np.array(br), sim["rel"][rows], side="right")
        k = len(br) + 1
        off[rows, :k] = rng.normal(0, 0.5, k)
        if scale:
            scl[rows, :k] = rng.uniform(*scale, k)
        brs.append(np.array(br))
    sim.update(seg=seg, seg_off=off, seg_scale=scl)
    return brs


def run(lam, devs, noise, reps, turn, seed):
    rng = np.random.default_rng(seed)
    sigma_c, sigma_s = ps.NOISE[noise]
    n = nofit = 0
    gap, miss = [], np.zeros(4)
    tg_grid = ps.DT * np.arange(ps.STEPS + 1)
    sel = slice(4, None, 4)
    tgrid = tg_grid[sel]
    chunk = max(1, 4000 // devs)
    for start in range(0, reps, chunk):
        m = min(chunk, reps - start)
        sim = ps.simulate(rng, m * devs, lam, {}, groups=m)
        brs = set_turnover_b(rng, sim, m, **turn)
        obs = ps.measure(rng, sim, sigma_c, sigma_s, {})
        for k in range(m):
            rows = np.arange(k * devs, (k + 1) * devs)
            rel, meas, fr, seg = sim["rel"][rows], obs["measured"][rows], obs["frontier"][rows], sim["seg"][rows]
            vgrid = np.searchsorted(brs[k], tgrid, side="right")
            use = fr & (rel > 0)
            gs, tw, whole = [], [], []
            for d in range(devs):
                u = use[d]
                c = curve(rel[d][u] - 2.5, meas[d][u], seg[d][u])
                if c is None:
                    continue
                c0 = curve(tgrid - 2.5, sim["ln_c"][rows[d], sel], vgrid)
                if c0 is None:
                    nofit += 1
                    continue
                gs.append(argmin_refined(c[0])[0])
                tw.append(argmin_refined(c0[0])[0])
                whole.append(sim["g_true"][rows[d]])
            if len(gs) < ps.MIN_DEVS:
                continue
            D = len(gs)
            est = float(np.mean(gs)); se = float(np.std(gs, ddof=1) / math.sqrt(D))
            tq = stats.t.ppf(0.975, D - 1)
            lo, hi = est - tq * se, est + tq * se
            t_wv, t_wh = float(np.mean(tw)), float(np.mean(whole))
            n += 1
            gap.append(t_wv - t_wh)
            miss += [lo > t_wh, hi < t_wh, lo > t_wv, hi < t_wv]
    return n, nofit, np.array(gap), miss / n


CASES = [("offset", dict(), "today", 10),
         ("scale .85-1.15", dict(scale=(0.85, 1.15)), "today", 10),
         ("scale .85-1.15 20 devs", dict(scale=(0.85, 1.15)), "today", 20),
         ("scale .85-1.15 precise 20", dict(scale=(0.85, 1.15)), "precise", 20),
         ("scale .7-1.3", dict(scale=(0.7, 1.3)), "today", 10),
         ("scale every .5-1y", dict(gap=(0.5, 1), scale=(0.85, 1.15)), "today", 10),
         ("scale every 2-3y", dict(gap=(2, 3), scale=(0.85, 1.15)), "today", 10)]

if __name__ == "__main__":
    reps = int(sys.argv[1]) if len(sys.argv) > 1 else 200
    lams = [float(x) for x in sys.argv[2:]] or [0.665]
    for lam in lams:
        for i, (name, turn, noise, devs) in enumerate(CASES):
            n, nofit, gap, mr = run(lam, devs, noise, reps, turn, 20261220 + 9700 + i)
            print("lam %.3f %-26s n=%5d target fit failed %d | within-version minus whole-period g: mean %+.4f, "
                  "5-95%% %+.4f..%+.4f | misses vs whole-period lo>%.4f hi<%.4f | vs within-version lo>%.4f hi<%.4f"
                  % (lam, name, n, nofit, gap.mean(), *np.percentile(gap, [5, 95]), *mr), flush=True)
