"""Can models scored on two benchmark versions help Q1? Rules: Q1_LINK_PLAN.md.

    python 02-model/dev_v08/dev_q1_link.py --check    # against confirmatory.py; prints no rate
    python 02-model/dev_v08/dev_q1_link.py            # writes dev_q1_link.json and dev_q1_link_table.md
"""
import json
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE.parent))
import lock_q1_v09 as g9  # noqa: E402  (first: sets one thread per process)
import numpy as np  # noqa: E402
from scipy import stats  # noqa: E402

q1, ps, conf = g9.q1, g9.ps, g9.conf
SEED, WORKERS = 20281227, 6
GAPS = {"2–3": (2, 3), "1–2": (1, 2), "0.5–1": (.5, 1)}
LAMS, THRESHOLD, SHOCKS = (0.0, .3, .9, 1.2), .6701, .7044
SPAN = {"recent": 1.5, "wide": 5.0}
RATES = ("false supported", "false contradicted", "lower bound above target", "upper bound below target")
METHODS = ("registered", "L1", "L2")


def cells():
    """(noise, developers, gap, shared models, span, broken link, shocks, lambda, runs)"""
    out = []
    for gap in GAPS:
        for noise in ("today", "precise"):
            for lam in LAMS + (THRESHOLD,):
                runs = 2000 if lam == THRESHOLD else 500
                for m, span in ((8, "recent"), (8, "wide"), (14, "recent"), (14, "wide"), (30, "wide")):
                    out.append((noise, 10, gap, m, span, 0.0, False, lam, runs))
                out += [(noise, 10, gap, 14, "wide", broken, False, lam, runs) for broken in (0.1, 0.2)]
                if noise == "today":
                    out.append((noise, 20, gap, 14, "wide", 0.0, False, lam, runs))
            for devs in (10, 20):
                for m in (14, 30):
                    out.append((noise, devs, gap, m, "wide", 0.0, True, SHOCKS, 2000))
    return out


CELLS = cells()


def tls(x, y):
    """(a, b) of y = a + b x with equal error variances on both sides; rows are data sets."""
    mx, my = x.mean(-1, keepdims=True), y.mean(-1, keepdims=True)
    sxx, syy, sxy = ((x - mx) ** 2).sum(-1), ((y - my) ** 2).sum(-1), ((x - mx) * (y - my)).sum(-1)
    d = syy - sxx
    b = (d + np.sqrt(d * d + 4 * sxy * sxy)) / (2 * sxy)
    return my[..., 0] - b * mx[..., 0], b


def link(rng, sim, row, breaks_n, cell, sigma):
    """The fitted links between consecutive versions of one industry: [(a, b, cov)], or None."""
    m, span, broken = cell[3], SPAN[cell[4]], cell[5]
    out = []
    for v in range(breaks_n):
        off, sc = sim["seg_off"][row], sim["seg_scale"][row]
        top = sim["_level"][v]
        true = top - span * np.linspace(0, 1, m)
        seen = sc[v + 1] * (1 + broken * rng.normal()) if broken else sc[v + 1]
        # a broken link pivots at the newest shared model
        old = off[v] + sc[v] * true + rng.normal(0, sigma, m)
        new = off[v + 1] + sc[v + 1] * top + seen * (true - top) + rng.normal(0, sigma, m)
        a, b = tls(old, new)
        keep = ~np.eye(m, dtype=bool)
        ja, jb = tls(np.broadcast_to(old, (m, m))[keep].reshape(m, m - 1), np.broadcast_to(new, (m, m))[keep].reshape(m, m - 1))
        if not (b > 0 and np.all(jb > 0)):
            return None
        out.append((a, b, (m - 1) ** 2 / m * np.cov(ja, jb)))
    return out


def convert(y, seg, links):
    """Figures on version seg, converted to the newest version."""
    y = y.copy()
    for v, (a, b) in enumerate(links):
        old = seg <= v
        y[..., old] = a + b * y[..., old]
    return y


def fit(tau, seg, Y, levels):
    """g for each row of Y: one scale, and one level (levels=False) or one per version.
    None if the developer does not qualify, judged on the first row."""
    n_lev = len(np.unique(seg)) if levels else 1
    if len(tau) < conf.MIN_MODELS_Q1 or len(tau) - n_lev - 2 < 2 or len(np.unique(tau)) < 3:
        return None
    U, Y = ps.g_basis(tau), Y.copy()
    for v in np.unique(seg) if levels else (None,):
        s = seg == v if levels else np.ones(len(tau), bool)
        U[s] -= U[s].mean(0)
        Y[:, s] -= Y[:, s].mean(1, keepdims=True)
    suy, suu = Y @ U, (U * U).sum(0)
    if np.any(suu <= 0):
        return None
    out = []
    for r, tot in enumerate((Y * Y).sum(1)[:, None] - suy ** 2 / suu):
        g, i = ps.refine(tot)
        if r == 0 and (i in (0, len(ps.G_GRID) - 1) or suy[0, i] <= 0):
            return None
        out.append(g)
    return np.array(out)


def linked(models, links, levels):
    """(estimate, lower, upper, target, standard error of the link) of one variant. models: [(tau, version, figures, true ln C)]"""
    base = [(a, b) for a, b, _ in links]
    sets, eps = [base], []
    for k, (a, b, cov) in enumerate(links):
        for j in (0, 1):
            h = max(1e-3, np.sqrt(cov[j, j]))
            for s in (1, -1):
                p = [list(x) for x in base]
                p[k][j] += s * h
                sets.append([tuple(x) for x in p])
            eps.append(h)
    gs, true = [], []
    for tau, seg, y, c in models:
        g = fit(tau, seg, np.array([convert(y, seg, s) for s in sets]), levels)
        if g is None:
            continue
        t = fit(tau, seg, c[None], levels)
        gs.append(g)
        true.append(t[0] if t is not None else np.nan)
    if len(gs) < conf.MIN_DEVS:
        return None
    G = np.array(gs).mean(0)
    grad = np.array([(G[1 + 2 * i] - G[2 + 2 * i]) / (2 * h) for i, h in enumerate(eps)]).reshape(-1, 2)
    var = sum(float(d @ l[2] @ d) for d, l in zip(grad, links))
    half = stats.t.ppf(0.975, len(gs) - 1) * np.sqrt(np.var([g[0] for g in gs], ddof=1) / len(gs) + var)
    return G[0], G[0] - half, G[0] + half, float(np.mean(true)), np.sqrt(var)


def runs_of(i, reps, rng):
    """For each run: the study's data of one industry and its links."""
    noise, devs, gap, m, span, broken, shocks, lam, _ = CELLS[i]
    sc = dict(turnover="scale", gap=GAPS[gap], scale=(.7, 1.3), **(dict(variant="industry shocks") if shocks else {}))
    sigma = ps.NOISE[noise][0]
    for start in range(0, reps, 200):
        n = min(200, reps - start)
        sim, obs, t, use = q1.draw(rng, n, devs, lam, noise, sc)
        for k in range(n):
            rows = np.arange(k * devs, (k + 1) * devs)
            last = max((int(sim["seg"][r][use[r]].max()) for r in rows if use[r].any()), default=0)
            # level at a change: the industry's average true ln C just before the first model of the next version
            sim["_level"] = []
            for v in range(last):
                before = [sim["true_c_rel"][r][use[r] & (sim["seg"][r] <= v)] for r in rows]
                before = [b.max() for b in before if len(b)]
                sim["_level"].append(float(np.mean(before)) if before else 0.0)
            links = link(rng, sim, rows[0], last, CELLS[i], sigma)
            models = []
            for r in rows:
                j = np.nonzero(use[r])[0]
                models.append((t[r, j] - 2.5, sim["seg"][r, j], obs["measured"][r, j], sim["true_c_rel"][r, j]))
            yield sim, obs, t, use, rows, links, models


def block(job):
    i, b, reps = job
    g9.fast()
    count = {m: dict(supported=0, contradicted=0, inconclusive=0, none=0, no_target=0, right=0, bad=[0, 0, 0, 0], est=0.0, width=0.0) for m in METHODS}
    for sim, obs, t, use, rows, links, models in runs_of(i, reps, np.random.default_rng([SEED, i, b])):
        q = conf.run_q1(q1.records(t, use, obs["measured"], sim["seg"], rows))
        res = {"registered": None if q["outcome"] == conf.NOT_ID else (q["estimate"], q["lo"], q["hi"],
               g9.realised(t, use, sim["true_c_rel"], sim["seg"], rows, q["units"]))}
        for name, levels in (("L1", False), ("L2", True)):
            r = linked(models, links, levels) if links is not None else None
            res[name] = r and r[:4]
        for name, r in res.items():
            c = count[name]
            if r is None:
                c["none"] += 1
                continue
            if not np.isfinite(r[3]):               # an estimate, but no target to compare with
                c["none"] += 1
                c["no_target"] += 1
                continue
            est, lo, hi, g = r
            out = conf.decide_q1(lo, hi)
            c[out] += 1
            c["right"] += int((out == "supported" and g > conf.SESOI_Q1) or (out == "contradicted" and g < conf.SESOI_Q1))
            c["est"] += est - g
            c["width"] += hi - lo
            for k, x in enumerate((out == "supported" and g <= conf.SESOI_Q1, out == "contradicted" and g >= conf.SESOI_Q1,
                                   lo > g, hi < g)):
                c["bad"][k] += int(x)
    return i, count


def check(i):
    """The fast fits against confirmatory.q1_fit; the links recover known scales without error."""
    bad = n = chains = 0
    for sim, obs, t, use, rows, links, models in runs_of(i, 2, np.random.default_rng([2, i])):
        for tau, seg, y, _ in models:
            for levels in (False, True):
                mine = fit(tau, seg, y[None], levels)
                pts = [(a + 2.5, b, "v%02d" % (s if levels else 0)) for a, b, s in zip(tau, y, seg)]
                ref = conf.q1_fit(pts, equal_scale=True)[0]
                n += 1
                bad += (mine is None) != (ref is None) or (ref is not None and abs(mine[0] - ref) > 1e-9)
        exact = link(np.random.default_rng(0), sim, rows[0], len(sim["_level"]), CELLS[i][:5] + (0.0,), 1e-9)
        for v, (a, b, _) in enumerate(exact):
            bad += abs(b - sim["seg_scale"][rows[0], v + 1] / sim["seg_scale"][rows[0], v]) > 1e-6
        # the whole chain without any error: the estimate is the target, and the link adds nothing
        y0 = [(tau, seg, sim["seg_off"][rows[0]][seg] + sim["seg_scale"][rows[0]][seg] * c, c) for tau, seg, _, c in models]
        for levels in (False, True):
            r = linked(y0, exact, levels)
            bad += r is not None and np.isfinite(r[3]) and (abs(r[0] - r[3]) > 1e-6 or r[4] > 1e-6)
            chains += r is not None
    return n, int(bad), chains


def main():
    with ProcessPoolExecutor(max_workers=WORKERS) as ex:
        if "--check" in sys.argv:
            out = list(ex.map(check, range(len(CELLS))))
            print("%d rows, %d fits and %d error-free chains compared, %d differences" % (len(out), *(sum(o[k] for o in out) for k in (0, 2, 1))))
            assert not sum(o[1] for o in out)
            return
        got = {}
        for i, c in ex.map(block, [(i, b, 250) for i, cell in enumerate(CELLS) for b in range(cell[-1] // 250)]):
            for m in METHODS:
                old = got.setdefault(i, {}).setdefault(m, None)
                if old is None:
                    got[i][m] = c[m]
                else:
                    for k, v in c[m].items():
                        old[k] = [a + b for a, b in zip(old[k], v)] if k == "bad" else old[k] + v
    L = ["# Output of dev_q1_link.py", "", "Generated; do not edit. Rules: [`Q1_LINK_PLAN.md`](Q1_LINK_PLAN.md). Seed %d." % SEED, "",
         "| Data | Developers | New version every … years | Shared models | λ | Runs | Method | \"Supported\" | \"Contradicted\" | Right decisions | No estimate | "
         "False \"supported\" | False \"contradicted\" | Lower bound above target | Upper bound below target | Mean error | Mean width |",
         "|" + "---|" * 17]
    for i, (noise, devs, gap, m, span, broken, shocks, lam, runs) in enumerate(CELLS):
        for name in METHODS:
            c = got[i][name]
            est = runs - c["none"]
            assert est == c["supported"] + c["contradicted"] + c["inconclusive"]
            L.append("| %s%s | %d | %s | %d %s%s | %.4g | %d | %s | %s | %s | %s |" % (
                noise, ", industry shocks" if shocks else "", devs, gap, m, span, ", link off by %.0f%%" % (100 * broken) if broken else "", lam, runs, name,
                " | ".join("%.1f%%" % (100 * c[k] / runs) for k in ("supported", "contradicted", "right", "none")),
                " | ".join("%.2f%%" % (100 * b / runs) for b in c["bad"]),
                "%+.3f | %.3f" % (c["est"] / est, c["width"] / est) if est else "— | —"))
    (HERE / "dev_q1_link.json").write_text(json.dumps(dict(seed=SEED, rows=[dict(cell=c, counts=got[i]) for i, c in enumerate(CELLS)]),
                                                      indent=1), encoding="utf-8")
    (HERE / "dev_q1_link_table.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("done")


if __name__ == "__main__":
    main()
