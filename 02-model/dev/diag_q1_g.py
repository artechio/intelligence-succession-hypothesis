"""v0.6 development diagnostic (development seed only; not a lock run).

Candidate v0.6 Q1 fit, fast version: for each developer,
ln C_i = a_v + s_v * (exp(g tau_i) - 1) / g, an intercept and a scale per
suite version, one g shared. g is the yearly growth rate of the growth rate
(d ln r / dt), which is what the SESOI 0.105 = ln(1/0.9) describes. Realised
estimand: the same model fitted to the developer's true ln C over (0, 5].
Compares with the v0.5 quadratic fit (equal scale) on coverage and errors.
"""
import math
import sys
from pathlib import Path
import numpy as np
from scipy import stats
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import power_simulation as ps
from diag_q1_scalefree import set_turnover

G = np.linspace(-3, 3, 1201)
GS = np.where(np.abs(G) < 1e-9, 1e-9, G)


def basis(tau):
    return np.expm1(GS[None, :] * tau[:, None]) / GS[None, :]


def fit_g(tau, y, sg):
    n = len(tau)
    if n < ps.MIN_MODELS_Q1:
        return None
    ver = [sg == k for k in np.unique(sg)]
    k_sc = sum(m.sum() >= 2 for m in ver)
    if n - len(ver) - k_sc - 1 < 2 or not any(len(np.unique(tau[m])) >= 3 for m in ver):
        return None
    tot = np.zeros(len(G))
    parts = []
    for m in ver:
        if m.sum() < 2:
            continue
        U = basis(tau[m])
        U = U - U.mean(0)
        yy = y[m] - y[m].mean()
        suu = (U * U).sum(0)
        suy = yy @ U
        tot += yy @ yy - suy * suy / suu
        parts.append(suy / suu)
    i = int(np.argmin(tot))
    if i in (0, len(G) - 1):
        return None
    if np.any(np.array(parts)[:, i] <= 0):
        return None
    y0, y1, y2 = tot[i - 1], tot[i], tot[i + 1]
    den = y0 - 2 * y1 + y2
    off = 0.5 * (y0 - y2) / den if den > 0 else 0.0
    return float(G[i] + off * (G[1] - G[0]))


def true_g(sim, rows):
    t = sim["t"][4::4]
    tau = t - 2.5
    Y = sim["ln_c"][rows][:, 4::4]
    U = basis(tau)
    U = U - U.mean(0)
    Yc = Y - Y.mean(1, keepdims=True)
    suu = (U * U).sum(0)
    suy = Yc @ U
    r = (Yc * Yc).sum(1)[:, None] - suy ** 2 / suu[None, :]
    return G[np.argmin(r, axis=1)]


def run(lam, devs, noise, reps, turn, seed, sc=None):
    rng = np.random.default_rng(seed)
    sigma_c, sigma_s = ps.NOISE[noise]
    out = {f: dict(n=0, cover=0, dec=0, sup=0, con=0, fs=0, fc=0, real=[]) for f in ("v05", "g")}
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
            for f in out:
                acc, who = [], []
                for d in range(devs):
                    u = use[d]
                    if f == "v05":
                        a, _ = ps.q1_fit(rel[d][u] - 2.5, meas[d][u], seg[d][u])
                    else:
                        a = fit_g(rel[d][u] - 2.5, meas[d][u], seg[d][u])
                    if a is not None:
                        acc.append(a); who.append(d)
                if len(acc) < ps.MIN_DEVS:
                    continue
                D = len(acc)
                est = np.mean(acc)
                se = np.std(acc, ddof=1) / math.sqrt(D)
                tq = stats.t.ppf(0.975, D - 1)
                lo, hi = est - tq * se, est + tq * se
                real = float(np.mean((gt if f == "g" else sim["a_true"][rows])[who]))
                R = out[f]
                R["n"] += 1; R["cover"] += lo <= real <= hi; R["real"].append(real)
                sup, con = lo > ps.SESOI_Q1, hi < ps.SESOI_Q1
                R["dec"] += sup or con; R["sup"] += sup; R["con"] += con
                R["fs"] += sup and real < ps.SESOI_Q1
                R["fc"] += con and real >= ps.SESOI_Q1
    return out


CASES = [("none", None, "today", 10, None),
         ("none 3 devs", None, "today", 3, None),
         ("none 20 devs", None, "today", 20, None),
         ("industry shocks", None, "today", 10, {"variant": "industry shocks"}),
         ("industry shocks 20", None, "today", 20, {"variant": "industry shocks"}),
         ("developer shocks", None, "today", 10, {"idio": 0.15}),
         ("offset 1-2y", dict(), "today", 10, None),
         ("scale .85-1.15", dict(scale=(0.85, 1.15)), "today", 10, None),
         ("scale .85-1.15, 20 devs", dict(scale=(0.85, 1.15)), "today", 20, None),
         ("scale .85-1.15 precise 20", dict(scale=(0.85, 1.15)), "precise", 20, None),
         ("scale .7-1.3", dict(scale=(0.7, 1.3)), "today", 10, None),
         ("scale every .5-1y", dict(gap=(0.5, 1), scale=(0.85, 1.15)), "today", 10, None),
         ("scale every 2-3y", dict(gap=(2, 3), scale=(0.85, 1.15)), "today", 10, None)]

if __name__ == "__main__":
    reps = int(sys.argv[1]) if len(sys.argv) > 1 else 200
    lams = [float(x) for x in sys.argv[2:]] or [0.665]
    for lam in lams:
        for i, (name, turn, noise, devs, sc) in enumerate(CASES):
            r = run(lam, devs, noise, reps, turn, 20261220 + 9300 + i, sc)
            print("lam %.3f %-26s" % (lam, name) + "  ".join(
                "%s: n=%d cover=%.3f sup=%d con=%d fS=%d fC=%d medReal=%.3f" % (
                    f, R["n"], R["cover"] / max(R["n"], 1), R["sup"], R["con"], R["fs"], R["fc"],
                    float(np.median(R["real"])) if R["real"] else float("nan"))
                for f, R in r.items()), flush=True)
