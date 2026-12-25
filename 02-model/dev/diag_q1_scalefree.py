"""v0.6 development diagnostic (development seed only; not a lock run).

Prototype of a Q1 fit that does not assume equal scale across suite versions:
for each developer, ln C_i = a_v + s_v * (cos(th) tau_i + sin(th) tau_i^2),
an intercept a_v and a scale s_v per version v, one shape th shared by all
versions; A_d = 2 tan(th). With one version this is the v0.5 fit
(b = s cos th, c = s sin th). Fitted by profiling th on a grid and refining.
Compares interval coverage of the realised A and decided-run errors with the
v0.5 fit, under: no turnover, offset turnover, scale turnover 0.85-1.15 and
0.7-1.3, and frequent turnover (every 0.5-1 year).
"""
import math
import sys
from pathlib import Path
import numpy as np
from scipy import stats
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import power_simulation as ps

TH = np.linspace(-math.pi / 2, math.pi / 2, 2001)[1:-1]


G = np.linspace(-3, 3, 1201)


def u_quad(tau, th):
    return np.cos(th)[None, :] * tau[:, None] + np.sin(th)[None, :] * tau[:, None] ** 2


def u_exp(tau, g):
    g = np.where(np.abs(g) < 1e-9, 1e-9, g)
    return np.expm1(g[None, :] * tau[:, None]) / g[None, :]


def q1_fit_prof(tau, y, sg, basis):
    """Scale-free fit: intercept and scale per version, shared shape parameter.
    basis "quad": returns 2 tan(th); basis "exp": returns g."""
    n = len(tau)
    if n < ps.MIN_MODELS_Q1:
        return None
    ver = [sg == k for k in np.unique(sg)]
    k_sc = sum(m.sum() >= 2 for m in ver)
    if n - len(ver) - k_sc - 1 < 2:
        return None
    if not any(len(np.unique(tau[m])) >= 3 for m in ver):
        return None
    grid = TH if basis == "quad" else G
    fun = u_quad if basis == "quad" else u_exp
    def rss(par):
        tot = np.zeros(len(par))
        sc = []
        for m in ver:
            if m.sum() < 2:
                continue
            U = fun(tau[m], par)
            U = U - U.mean(0)
            yy = y[m] - y[m].mean()
            suu = (U * U).sum(0)
            suy = (U * yy[:, None]).sum(0)
            ok = suu > 1e-12
            tot += yy @ yy - np.where(ok, suy * suy / np.where(ok, suu, 1), 0)
            sc.append(np.where(ok, suy / np.where(ok, suu, 1), np.nan))
        return tot, np.array(sc)
    r, _ = rss(grid)
    i = int(np.argmin(r))
    if basis == "exp" and i in (0, len(grid) - 1):
        return None
    lo, hi = grid[max(i - 1, 0)], grid[min(i + 1, len(grid) - 1)]
    gr = (math.sqrt(5) - 1) / 2
    for _ in range(40):
        a, b = hi - gr * (hi - lo), lo + gr * (hi - lo)
        if rss(np.array([a]))[0][0] < rss(np.array([b]))[0][0]:
            hi = b
        else:
            lo = a
    par = (lo + hi) / 2
    _, sc = rss(np.array([par]))
    if np.any(~(sc[:, 0] > 0)):
        return None
    return 2 * math.tan(par) if basis == "quad" else par


def true_g(sim, rows):
    """Realised g per developer: exp-rate fit to the true ln C over (0, 5]."""
    t = sim["t"][4::4]
    tau = t - 2.5
    Y = sim["ln_c"][rows][:, 4::4]
    U = u_exp(tau, G)
    U = U - U.mean(0)
    Yc = Y - Y.mean(1, keepdims=True)
    suu = (U * U).sum(0)
    suy = Yc @ U
    r = (Yc * Yc).sum(1)[:, None] - suy ** 2 / suu[None, :]
    return G[np.argmin(r, axis=1)]


def q1_fit_sf(tau, y, sg):
    """A_d (or None) for the scale-free fit."""
    n = len(tau)
    if n < ps.MIN_MODELS_Q1:
        return None
    S = []
    k_int = k_sc = 0
    for k in np.unique(sg):
        m = sg == k
        k_int += 1
        if m.sum() < 2:
            continue
        t, q, yy = tau[m] - tau[m].mean(), tau[m] ** 2 - (tau[m] ** 2).mean(), y[m] - y[m].mean()
        k_sc += 1
        S.append((t @ t, t @ q, q @ q, t @ yy, q @ yy, yy @ yy))
    if not S or n - k_int - k_sc - 1 < 2:
        return None
    S = np.array(S)
    def rss(th):
        c, s = np.cos(th)[None, :], np.sin(th)[None, :]
        suu = c * c * S[:, [0]] + 2 * c * s * S[:, [1]] + s * s * S[:, [2]]
        suy = c * S[:, [3]] + s * S[:, [4]]
        with np.errstate(divide="ignore", invalid="ignore"):
            r = S[:, [5]] - np.where(suu > 1e-12, suy * suy / suu, 0)
        return r.sum(0), suy / np.where(suu > 1e-12, suu, np.nan)
    r, _ = rss(TH)
    i = int(np.argmin(r))
    lo, hi = TH[max(i - 1, 0)], TH[min(i + 1, len(TH) - 1)]
    g = (math.sqrt(5) - 1) / 2
    for _ in range(40):
        a, b = hi - g * (hi - lo), lo + g * (hi - lo)
        if rss(np.array([a]))[0][0] < rss(np.array([b]))[0][0]:
            hi = b
        else:
            lo = a
    th = (lo + hi) / 2
    # identification: curvature needs a version whose (tau, tau^2) are not collinear
    full = any(np.linalg.matrix_rank(np.column_stack([np.ones(m.sum()), tau[m], tau[m] ** 2])) == 3
               for m in (sg == k for k in np.unique(sg)))
    if not full:
        return None
    _, sc = rss(np.array([th]))
    if np.any(~(sc[:, 0] > 0)):
        return None
    return 2 * math.tan(th)


def set_turnover(rng, sim, groups, gap=(1, 2), scale=None):
    n = sim["n"]
    devs = n // groups
    seg = np.zeros((n, ps.MAX_REL), int)
    off = np.zeros((n, 16))
    scl = np.ones((n, 16))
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
    sim.update(seg=seg, seg_off=off, seg_scale=scl)


def run(lam, devs, noise, reps, turn, seed, variant=None):
    rng = np.random.default_rng(seed)
    sigma_c, sigma_s = ps.NOISE[noise]
    res = {}
    FITS = ("v05", "sfq", "sfe")
    for f in FITS:
        res[f] = dict(n=0, cover=0, dec=0, fs=0, fc=0, sup=0)
    chunk = max(1, 4000 // devs)
    for start in range(0, reps, chunk):
        m = min(chunk, reps - start)
        sim = ps.simulate(rng, m * devs, lam, {"variant": variant} if variant else {}, groups=m)
        if turn is not None:
            set_turnover(rng, sim, m, **turn)
        obs = ps.measure(rng, sim, sigma_c, sigma_s, {})
        for k in range(m):
            rows = np.arange(k * devs, (k + 1) * devs)
            rel, meas, fr, seg = sim["rel"][rows], obs["measured"][rows], obs["frontier"][rows], sim["seg"][rows]
            use = fr & (rel > 0)
            gt = true_g(sim, rows)
            for f in FITS:
                acc, who = [], []
                for d in range(devs):
                    u = use[d]
                    if f == "v05":
                        a, _ = ps.q1_fit(rel[d][u] - 2.5, meas[d][u], seg[d][u])
                    else:
                        a = q1_fit_prof(rel[d][u] - 2.5, meas[d][u], seg[d][u], "quad" if f == "sfq" else "exp")
                    if a is not None:
                        acc.append(a); who.append(d)
                if len(acc) < ps.MIN_DEVS:
                    continue
                D = len(acc)
                est = np.mean(acc)
                se = np.std(acc, ddof=1) / math.sqrt(D)
                tq = stats.t.ppf(0.975, D - 1)
                lo, hi = est - tq * se, est + tq * se
                real = float(np.mean((gt if f == "sfe" else sim["a_true"][rows])[who]))
                R = res[f]
                R["n"] += 1
                R["cover"] += lo <= real <= hi
                sup, con = lo > ps.SESOI_Q1, hi < ps.SESOI_Q1
                R["dec"] += sup or con
                R["sup"] += sup
                R["fs"] += sup and real < ps.SESOI_Q1
                R["fc"] += con and real >= ps.SESOI_Q1
    return res


if __name__ == "__main__":
    reps = int(sys.argv[1]) if len(sys.argv) > 1 else 500
    lam = 0.665
    cases = [("none", None, "today", 10),
             ("offset 1-2y", dict(), "today", 10),
             ("scale .85-1.15", dict(scale=(0.85, 1.15)), "today", 10),
             ("scale .85-1.15, 20 devs", dict(scale=(0.85, 1.15)), "today", 20),
             ("scale .85-1.15 precise", dict(scale=(0.85, 1.15)), "precise", 10),
             ("scale .7-1.3", dict(scale=(0.7, 1.3)), "today", 10),
             ("scale .85-1.15 every .5-1y", dict(gap=(0.5, 1), scale=(0.85, 1.15)), "today", 10),
             ("scale .85-1.15 every 2-3y", dict(gap=(2, 3), scale=(0.85, 1.15)), "today", 10)]
    for lam_i, tag in ((lam, "A~SESOI"), (1.2, "lam 1.2")):
        for i, (name, turn, noise, devs) in enumerate(cases):
            r = run(lam_i, devs, noise, reps, turn, 20261220 + 9200 + i)
            print("%-8s %-28s" % (tag, name) + "  ".join(
                "%s: n=%d cover=%.3f decided=%d sup=%d fS=%d fC=%d" % (f, R["n"], R["cover"] / max(R["n"], 1), R["dec"], R["sup"], R["fs"], R["fc"])
                for f, R in r.items()), flush=True)
