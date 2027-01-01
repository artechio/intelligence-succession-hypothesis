"""v0.6 development diagnostic (development seed only; not a lock run).

Under suite turnover the candidate Q1 fit uses curvature within versions only,
and misses the whole-period realised g from above more often than 2.5 % even
without measurement noise (diag_q1_sides.log). Two questions:
1. How large is the gap between the whole-period g and the "noise-free target":
   the same fit applied to the same frontier models, at the same versions,
   with true ln C instead of measured ln C?
2. How often does the interval miss the noise-free target, on each side?
"""
import math
import sys
from pathlib import Path
import numpy as np
from scipy import stats
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import power_simulation as ps
from diag_q1_scalefree import set_turnover
from diag_q1_combine import curve, argmin_refined


def run(lam, devs, noise, reps, turn, seed, sc=None):
    rng = np.random.default_rng(seed)
    sigma_c, sigma_s = ps.NOISE[noise]
    n = nofit = 0
    gap, miss = [], np.zeros(4)
    chunk = max(1, 4000 // devs)
    for start in range(0, reps, chunk):
        m = min(chunk, reps - start)
        sim = ps.simulate(rng, m * devs, lam, sc or {}, groups=m)
        if turn is not None:
            set_turnover(rng, sim, m, **turn)
        obs = ps.measure(rng, sim, sigma_c, sigma_s, {})
        for k in range(m):
            rows = np.arange(k * devs, (k + 1) * devs)
            rel, meas, fr, seg = sim["rel"][rows], obs["measured"][rows], obs["frontier"][rows], sim["seg"][rows]
            tc = sim["true_c_rel"][rows]
            use = fr & (rel > 0)
            gs, tg, whole = [], [], []
            for d in range(devs):
                u = use[d]
                c = curve(rel[d][u] - 2.5, meas[d][u], seg[d][u])
                if c is None:
                    continue
                c0 = curve(rel[d][u] - 2.5, tc[d][u], seg[d][u])
                if c0 is None:
                    nofit += 1
                    continue
                gs.append(argmin_refined(c[0])[0])
                tg.append(argmin_refined(c0[0])[0])
                whole.append(sim["g_true"][rows][d])
            if len(gs) < ps.MIN_DEVS:
                continue
            D = len(gs)
            est = float(np.mean(gs)); se = float(np.std(gs, ddof=1) / math.sqrt(D))
            tq = stats.t.ppf(0.975, D - 1)
            lo, hi = est - tq * se, est + tq * se
            t_nf, t_wh = float(np.mean(tg)), float(np.mean(whole))
            n += 1
            gap.append(t_nf - t_wh)
            miss += [lo > t_wh, hi < t_wh, lo > t_nf, hi < t_nf]
    gap = np.array(gap)
    return n, nofit, gap, miss / n


CASES = [("none", None, "today", 10),
         ("offset", dict(), "today", 10),
         ("scale .85-1.15", dict(scale=(0.85, 1.15)), "today", 10),
         ("scale .85-1.15 20 devs", dict(scale=(0.85, 1.15)), "today", 20),
         ("scale .85-1.15 precise 20", dict(scale=(0.85, 1.15)), "precise", 20),
         ("scale every .5-1y", dict(gap=(0.5, 1), scale=(0.85, 1.15)), "today", 10)]

if __name__ == "__main__":
    reps = int(sys.argv[1]) if len(sys.argv) > 1 else 200
    lams = [float(x) for x in sys.argv[2:]] or [0.665]
    for lam in lams:
        for i, (name, turn, noise, devs) in enumerate(CASES):
            n, nofit, gap, mr = run(lam, devs, noise, reps, turn, 20261220 + 9600 + i)
            print("lam %.3f %-26s n=%5d noise-free fit failed for %d developers | target minus whole-period g: "
                  "mean %+.4f, median %+.4f, 5-95%% %+.4f..%+.4f | misses vs whole-period lo>%.4f hi<%.4f | "
                  "vs noise-free target lo>%.4f hi<%.4f"
                  % (lam, name, n, nofit, gap.mean(), np.median(gap), *np.percentile(gap, [5, 95]), *mr), flush=True)
