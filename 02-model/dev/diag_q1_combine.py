"""v0.6 development diagnostic (development seed only; not a lock run).

With an intercept and a scale per suite version, each developer's g comes only
from curvature within versions, and its estimate is heavy-tailed. Compare ways
to combine developers (realised estimand: mean true g of the developers used):
  mean   simple mean, t interval across developers (v0.5 style)
  pool   one g for all developers (sum of profile RSS curves), jackknife over
         developers, t interval with D - 1 df
  hk     random-effects mean with per-developer profile SE, Hartung-Knapp t interval
  gate   developers with profile SE <= 0.25 only, simple mean, t interval
"""
import math
import sys
import numpy as np
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from scipy import stats
import power_simulation as ps
from diag_q1_scalefree import set_turnover
from diag_q1_g import G, basis, true_g, CASES

STEP = G[1] - G[0]


def curve(tau, y, sg):
    """(profile RSS curve over G, residual df) or None if the developer does not qualify."""
    n = len(tau)
    if n < ps.MIN_MODELS_Q1:
        return None
    ver = [sg == k for k in np.unique(sg)]
    k_sc = sum(m.sum() >= 2 for m in ver)
    df = n - len(ver) - k_sc - 1
    if df < 2 or not any(len(np.unique(tau[m])) >= 3 for m in ver):
        return None
    tot = np.zeros(len(G))
    parts = []
    for m in ver:
        if m.sum() < 2:
            continue
        U = basis(tau[m]); U = U - U.mean(0)
        yy = y[m] - y[m].mean()
        suu = (U * U).sum(0); suy = yy @ U
        tot += yy @ yy - suy * suy / suu
        parts.append(suy / suu)
    i = int(np.argmin(tot))
    if i in (0, len(G) - 1) or np.any(np.array(parts)[:, i] <= 0):
        return None
    return tot, df


def argmin_refined(tot):
    i = int(np.argmin(tot))
    if i in (0, len(G) - 1):
        return float(G[i]), i
    y0, y1, y2 = tot[i - 1], tot[i], tot[i + 1]
    den = y0 - 2 * y1 + y2
    return float(G[i] + (0.5 * (y0 - y2) / den if den > 0 else 0) * STEP), i


def prof_se(tot, df):
    g, i = argmin_refined(tot)
    s2 = tot[i] / df
    # 95 % profile interval: RSS(g) <= RSS_min * (1 + F(1, df) / df); se = half-width / t
    lim = tot[i] * (1 + stats.f.ppf(0.95, 1, df) / df)
    inside = np.nonzero(tot <= lim)[0]
    lo, hi = G[inside.min()], G[inside.max()]
    return g, max((hi - lo) / 2 / stats.t.ppf(0.975, df), STEP)


def combine(curves, kind):
    """(estimate, lo, hi, used indices) or None."""
    D = len(curves)
    if kind == "pool":
        if D < ps.MIN_DEVS:
            return None
        tot = sum(c[0] for c in curves)
        est = argmin_refined(tot)[0]
        jk = np.array([argmin_refined(tot - c[0])[0] for c in curves])
        se = math.sqrt((D - 1) / D * ((jk - jk.mean()) ** 2).sum())
        tq = stats.t.ppf(0.975, D - 1)
        return est, est - tq * se, est + tq * se, list(range(D))
    gs = [prof_se(*c) for c in curves]
    idx = list(range(D))
    if kind == "gate":
        idx = [i for i in idx if gs[i][1] <= 0.25]
    if len(idx) < ps.MIN_DEVS:
        return None
    g = np.array([gs[i][0] for i in idx]); v = np.array([gs[i][1] ** 2 for i in idx])
    D = len(idx)
    tq = stats.t.ppf(0.975, D - 1)
    if kind in ("mean", "gate"):
        est = g.mean(); se = g.std(ddof=1) / math.sqrt(D)
    else:   # hk
        w0 = 1 / v
        m0 = (w0 * g).sum() / w0.sum()
        Q = (w0 * (g - m0) ** 2).sum()
        tau2 = max(0.0, (Q - (D - 1)) / (w0.sum() - (w0 ** 2).sum() / w0.sum()))
        w = 1 / (v + tau2)
        est = (w * g).sum() / w.sum()
        se = math.sqrt((w * (g - est) ** 2).sum() / ((D - 1) * w.sum()))
    return est, est - tq * se, est + tq * se, idx


KINDS = ("mean", "pool", "hk", "gate")


def run(lam, devs, noise, reps, turn, seed, sc=None):
    rng = np.random.default_rng(seed)
    sigma_c, sigma_s = ps.NOISE[noise]
    out = {f: dict(n=0, cover=0, sup=0, con=0, fs=0, fc=0) for f in KINDS}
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
            use = fr & (rel > 0)
            gt = true_g(sim, rows)
            cs, who = [], []
            for d in range(devs):
                u = use[d]
                c = curve(rel[d][u] - 2.5, meas[d][u], seg[d][u])
                if c is not None:
                    cs.append(c); who.append(d)
            for f in KINDS:
                r = combine(cs, f)
                if r is None:
                    continue
                est, lo, hi, idx = r
                real = float(np.mean(gt[[who[i] for i in idx]]))
                R = out[f]
                R["n"] += 1; R["cover"] += lo <= real <= hi
                sup, con = lo > ps.SESOI_Q1, hi < ps.SESOI_Q1
                R["sup"] += sup; R["con"] += con
                R["fs"] += sup and real < ps.SESOI_Q1
                R["fc"] += con and real >= ps.SESOI_Q1
    return out


if __name__ == "__main__":
    reps = int(sys.argv[1]) if len(sys.argv) > 1 else 200
    lams = [float(x) for x in sys.argv[2:]] or [0.665]
    for lam in lams:
        for i, (name, turn, noise, devs, sc) in enumerate(CASES):
            r = run(lam, devs, noise, reps, turn, 20261220 + 9400 + i, sc)
            print("lam %.3f %-26s" % (lam, name) + " | ".join(
                "%s n=%d cov=%.3f sup=%d con=%d fS=%d fC=%d" % (
                    f, R["n"], R["cover"] / max(R["n"], 1), R["sup"], R["con"], R["fs"], R["fc"])
                for f, R in r.items()), flush=True)
