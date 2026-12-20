"""v0.6 development diagnostic (development seed only; not a lock run).

Candidate v0.6 Q1 (exponential-rate fit with an intercept and a scale per
version, simple mean across developers, t interval) under suite turnover: the
two one-sided miss rates of the interval for the realised g, P(lo > realised)
and P(hi < realised), over runs that pass the gate, separately; with
measurement noise on/off and the frontier rule on/off.

Runs against the v0.6 working version of power_simulation.py (simulate and
measure as in v0.5; the true g is stored as sim["g_true"]).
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

ps.NOISE["zero"] = (1e-9, 0.07)


def run(lam, devs, noise, reps, turn, seed, frontier=True, sc=None):
    rng = np.random.default_rng(seed)
    sigma_c, sigma_s = ps.NOISE[noise]
    n = lo_miss = hi_miss = fs = fc = 0
    chunk = max(1, 4000 // devs)
    for start in range(0, reps, chunk):
        m = min(chunk, reps - start)
        sim = ps.simulate(rng, m * devs, lam, sc or {}, groups=m)
        if turn is not None:
            set_turnover(rng, sim, m, **turn)
        obs = ps.measure(rng, sim, sigma_c, sigma_s, {})
        if not frontier:
            obs["frontier"] = sim["valid"].copy()
        for k in range(m):
            rows = np.arange(k * devs, (k + 1) * devs)
            rel, meas, fr, seg = sim["rel"][rows], obs["measured"][rows], obs["frontier"][rows], sim["seg"][rows]
            use = fr & (rel > 0)
            gs, who = [], []
            for d in range(devs):
                u = use[d]
                c = curve(rel[d][u] - 2.5, meas[d][u], seg[d][u])
                if c is not None:
                    gs.append(argmin_refined(c[0])[0]); who.append(d)
            if len(gs) < ps.MIN_DEVS:
                continue
            D = len(gs)
            est = float(np.mean(gs)); se = float(np.std(gs, ddof=1) / math.sqrt(D))
            tq = stats.t.ppf(0.975, D - 1)
            lo, hi = est - tq * se, est + tq * se
            real = float(np.mean(sim["g_true"][rows][who]))
            n += 1
            lo_miss += lo > real
            hi_miss += hi < real
            fs += lo > ps.SESOI_Q1 and real < ps.SESOI_Q1
            fc += hi < ps.SESOI_Q1 and real >= ps.SESOI_Q1
    return n, lo_miss / n, hi_miss / n, fs / n, fc / n


CASES = [("offset", dict(), "today", 10, True),
         ("offset, no noise", dict(), "zero", 10, True),
         ("offset, no frontier", dict(), "today", 10, False),
         ("scale .85-1.15", dict(scale=(0.85, 1.15)), "today", 10, True),
         ("scale, no noise", dict(scale=(0.85, 1.15)), "zero", 10, True),
         ("scale, no frontier", dict(scale=(0.85, 1.15)), "today", 10, False),
         ("scale 20 devs", dict(scale=(0.85, 1.15)), "today", 20, True),
         ("scale every .5-1y", dict(gap=(0.5, 1), scale=(0.85, 1.15)), "today", 10, True),
         ("none", None, "today", 10, True)]

if __name__ == "__main__":
    reps = int(sys.argv[1]) if len(sys.argv) > 1 else 200
    lams = [float(x) for x in sys.argv[2:]] or [0.665]
    for lam in lams:
        for i, (name, turn, noise, devs, fr) in enumerate(CASES):
            n, lm, hm, fs, fc = run(lam, devs, noise, reps, turn, 20261220 + 9500 + i, fr)
            print("lam %.3f %-22s n=%5d P(lo>real)=%.4f P(hi<real)=%.4f falseSup=%.4f falseCon=%.4f (over gate-passing runs)"
                  % (lam, name, n, lm, hm, fs, fc), flush=True)
