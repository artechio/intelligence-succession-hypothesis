"""Development check: a Q1 fit that a suite version's scale cannot move. NOT the
registered analysis; confirmatory.py is unchanged, and no lock-grid verdict changes.

The registered fit minimises the sum over versions of RSS_v(g), so a version whose
figures are multiplied by s counts s^2 times as much (diag_v084_ch8.py). Here

    sum over versions of  w_v RSS_v(g) / TSS_v,   w_v = sum of (t - mean t)^2,

TSS_v being the version's total sum of squares about its mean. Multiplying one
version's figures by a constant changes nothing. With one version it is the
registered fit. The target is the same calculation on the true ln C at the same
release dates. Everything else (version rule, gate, interval) is as registered.

    python 02-model/dev_v08/diag_v084_q1_weights.py
"""
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import lock_heldout_v084 as G  # noqa: E402
import numpy as np  # noqa: E402

q1, ps, conf = G.q1, G.ps, G.conf
SEED, STEP = 20841226, 200
OLD_FIT = conf.q1_fit
GRID = {r[1]: r for r in q1.ROWS}
CASES = ["CH-8", "CH-6", "Q1-1", "Q1-9", "Q1-11", "Q1-17", "HO-5", "HO7-3", "wide+shocks"]
CASES = [c for c in CASES if c in GRID or c in ps.SC or c == "wide+shocks"]


def setting(name):
    """scenario, noise, developers, lambda"""
    if name == "wide+shocks":                              # harder than CH-8 on purpose
        return dict(variant="industry shocks", turnover="scale", gap=(1.0, 2.0), scale=(0.4, 1.8)), "precise", 20, 0.7044
    if name.startswith("CH"):
        r = next(r for r in G.ROWS if r[1] == name)
        return r[3], r[4], r[5], G.LAMBDA[name][0]
    _, _, scen, noise, devs = GRID[name]
    return ps.SC[scen], noise, devs, q1.LAMBDA[q1.h1.process(scen)][0]


def fit(tau, y, v):
    tot = np.zeros(len(conf.G_GRID))
    for k in set(v):
        m = np.array([x == k for x in v])
        if len(np.unique(tau[m])) < 2:
            continue
        U = conf.g_basis(tau[m])
        U = U - U.mean(0)
        yy = y[m] - y[m].mean()
        tss, suy = yy @ yy, yy @ U
        w = ((tau[m] - tau[m].mean()) ** 2).sum()
        tot += w * (1 - suy * suy / (U * U).sum(0) / tss)
    return conf.refine(tot)[0]


def new_fit(pts, equal_scale=False):
    g, reason = OLD_FIT(pts, equal_scale)                  # the registered conditions decide who qualifies
    if g is None:
        return g, reason
    return fit(np.array([p[0] for p in pts]) - 2.5, np.array([p[1] for p in pts]), [str(p[2]) for p in pts]), ""


def run(job):
    name, c = job
    sc, noise, devs, lam = setting(name)
    q1.fast()
    rng = np.random.default_rng([SEED, CASES.index(name), c])
    sim, obs, t, use = q1.draw(rng, STEP, devs, lam, noise, sc)
    out = []
    for k in range(STEP):
        rows = np.arange(k * devs, (k + 1) * devs)
        recs = q1.records(t, use, obs["measured"], sim["seg"], rows)
        conf.q1_fit = OLD_FIT
        a = conf.run_q1(recs)
        if a["outcome"] == conf.NOT_ID:
            continue
        conf.q1_fit = new_fit
        b = conf.run_q1(recs)
        ga = q1.realised(t, use, sim["true_c_rel"], sim["seg"], rows, a["units"])
        gb = []
        for d, r in enumerate(rows):
            if b["units"].get("dev%02d" % d, {}).get("qualifies"):
                j = np.nonzero(use[r])[0]
                j = j[conf.q1_keep(t[r, j], sim["seg"][r, j])]
                gb.append(fit(t[r, j] - 2.5, sim["true_c_rel"][r, j], sim["seg"][r, j].tolist()))
        gb = float(np.mean(gb))
        row = []
        for q, g in ((a, ga), (b, gb)):
            row += [q["lo"] > g, q["hi"] < g, q["outcome"] == "supported" and g <= conf.SESOI_Q1,
                    q["outcome"] == "contradicted" and g >= conf.SESOI_Q1, q["outcome"] in ("supported", "contradicted"),
                    (q["hi"] - q["lo"]) / 2, q["estimate"] - g]
        out.append(row + [abs(ga - gb)])
    return name, out


if __name__ == "__main__":
    rng = np.random.default_rng(3)                         # invariance, and one version = the registered fit
    tau = np.sort(rng.uniform(-2, 2, 12))
    y, v = 1.2 * tau + 0.2 * tau ** 2 + rng.normal(0, .1, 12), [0] * 6 + [1] * 6
    s = np.array([1] * 6 + [1.7] * 6)
    print("one version multiplied by 1.7 moves g by %.1e (registered fit: %.3f); one version: differs from the registered fit by %.1e" % (
        abs(fit(tau, y, v) - fit(tau, y * s, v)),
        abs(OLD_FIT(list(zip(tau + 2.5, y, v)))[0] - OLD_FIT(list(zip(tau + 2.5, y * s, v)))[0]),
        abs(fit(tau, y, [0] * 12) - OLD_FIT(list(zip(tau + 2.5, y, [0] * 12)))[0])))
    got = {n: [] for n in CASES}
    with ProcessPoolExecutor(max_workers=12) as ex:
        for n, o in ex.map(run, [(n, c) for n in CASES for c in range(30 if n == "CH-8" else 15)]):
            got[n] += o
    print("each fit against its own target: misses below / above; false supported / false contradicted; decided; mean half-width; mean error")
    for n, o in got.items():
        x = np.array(o, float).mean(0)
        for lab, z in (("registered", x[:7]), ("new", x[7:14])):
            print("%-12s %-10s n=%d  %5.2f%% / %5.2f%%   %4.2f%% / %4.2f%%   %5.1f%%   %.4f   %+.4f%s" % (
                n, lab, len(o), *(100 * z[:5]), z[5], z[6], "   mean |difference of targets| %.4f" % x[14] if lab == "new" else ""))
