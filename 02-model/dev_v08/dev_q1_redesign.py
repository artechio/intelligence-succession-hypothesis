"""Compares candidate designs of Q1 (rules: Q1_REDESIGN_RULES.md). Development
only: confirmatory.py is not changed and nothing here is a lock grid.

    python 02-model/dev_v08/dev_q1_redesign.py --check
    python 02-model/dev_v08/dev_q1_redesign.py --screen out.json
    python 02-model/dev_v08/dev_q1_redesign.py --confirm screen.json out.json
"""
import json
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import lock_heldout_v084 as G  # noqa: E402
import numpy as np  # noqa: E402
from scipy import stats  # noqa: E402

q1, ps, conf = G.q1, G.ps, G.conf
DESIGNS, LEVELS = ("R", "B", "P"), (0.95, 0.96, 0.97)
ORDER = [("P", 0), ("B", 0), ("P", 1), ("B", 1), ("P", 2), ("B", 2)]
RARE = {"Q1-15": 4000000, "Q1-24": 600000, "HO7-4": 600000, "HO7-6": 600000}
ISH = "industry shocks"


def turn(gap, scale, **k):
    return dict(turnover="scale", gap=gap, scale=scale, **k)


HARD = [
    ("S1", turn((1, 2), (.4, 1.8), variant=ISH), "precise", 20, 0.7044),
    ("S2", turn((1, 2), (.4, 1.8), variant=ISH), "today", 20, 0.7044),
    ("S3", turn((1, 2), (.4, 1.8), variant=ISH), "today", 3, 0.7044),
    ("S4", turn((.85, 1.4), (.5, 1.6), variant=ISH), "today", 5, 0.7044),
    ("S5", turn((1.3, 2.2), (.6, 1.6), variant=ISH), "precise", 5, 0.7044),
    ("S6", turn((2, 3), (.4, 1.8), variant=ISH), "precise", 10, 0.7044),
    ("S7", turn((1, 2), (.4, 1.8), variant="smooth"), "precise", 20, 0.4417),
    ("S8", turn((1, 1.6), (.4, 1.8), variant="heterogeneous", idio=.25, rho_zk=.6), "today", 10, 0.7741),
    ("S9", turn((1, 2), (.4, 1.8), variant=ISH, idio=.2, rho_zk_year=.7, release_timing=1.5), "today", 20, 0.7363),
    ("S10", turn((1, 1.6), (.5, 1.7), variant=ISH, designation_miss=.15, designation_low=.4), "today", 10, 0.7044),
    ("S11", turn((.85, 1.4), (.4, 1.8)), "today", 4, 0.6701),
    ("S12", dict(turnover="offset", gap=(1, 2), variant=ISH), "precise", 20, 0.7044),
]
ROWS = ([(r[1], ps.SC[r[2]], r[3], r[4], q1.LAMBDA[q1.h1.process(r[2])][0]) for r in q1.ROWS]
        + [(r[1], r[3], r[4], r[5], G.LAMBDA[r[1]][0]) for r in G.ROWS if r[2] == "Q1"] + HARD)
TQ = {(D, k): stats.t.ppf(0.5 + lv / 2, D - 1) for D in range(2, 41) for k, lv in enumerate(LEVELS)}


def sums(t, y2, dev, ver):
    """Per developer-version group: rss[y][group, g], slope sign, tss, S, slope numerator.
    y2: list of figure vectors. Points sorted by (dev, ver)."""
    key = dev * 1000 + ver
    start = np.flatnonzero(np.r_[True, key[1:] != key[:-1]])
    n = np.diff(np.r_[start, len(key)])
    c = lambda a: a - np.repeat(np.add.reduceat(a, start, axis=0) / (n[:, None] if a.ndim == 2 else n), n, axis=0)  # noqa: E731
    U = c(conf.g_basis(t - 2.5))
    tc = c(t)
    S = np.add.reduceat(tc * tc, start)
    suu = np.add.reduceat(U * U, start, axis=0)
    out = []
    for y in y2:
        yc = c(y)
        tss = np.add.reduceat(yc * yc, start)
        suy = np.add.reduceat(U * yc[:, None], start, axis=0)
        out.append((tss[:, None] - suy * suy / suu, suy, tss, np.add.reduceat(tc * yc, start)))
    return dev[start], ver[start], n, S, out


def design_weights(name, S, tss, sty, ver):
    if name == "R":
        return np.ones(len(S))
    if name == "B":
        return S / tss
    b = {v: sty[ver == v].sum() / S[ver == v].sum() for v in np.unique(ver)}
    if min(b.values()) <= 0:
        return None
    return np.array([1 / b[v] ** 2 for v in ver])


def analyse(t, meas, true, dev, ver):
    """{design: (g by developer or nan, target by developer)}; the points are
    those of developers that qualify by count."""
    gdev, gver, _, S, (m, r) = sums(t, [meas, true], dev, ver)
    first = np.flatnonzero(np.r_[True, gdev[1:] != gdev[:-1]])
    group = np.r_[first, len(gdev)]
    out = {}
    for name in DESIGNS:
        ws = [design_weights(name, S, x[2], x[3], gver) for x in (m, r)]
        if ws[0] is None or ws[1] is None:
            out[name] = None
            continue
        curves = [np.add.reduceat(x[0] * w[:, None], first, axis=0) for x, w in zip((m, r), ws)]
        g, target = np.full(len(first), np.nan), np.zeros(len(first))
        for d in range(len(first)):
            a, i = conf.refine(curves[0][d])
            if 0 < i < len(conf.G_GRID) - 1 and (m[1][group[d]:group[d + 1], i] > 0).all():
                g[d] = a
            target[d] = conf.refine(curves[1][d])[0]
        out[name] = (g, target)
    return out


def points(t, use, seg, r0, devs):
    """(row, column) of the points of developers that qualify by count, sorted."""
    out = []
    for d in range(devs):
        r = r0 + d
        j = np.flatnonzero(use[r])
        if not len(j):
            continue
        j = j[conf.q1_keep(t[r, j], seg[r, j])]
        v = seg[r, j]
        k = len(np.unique(v))
        if len(j) < conf.MIN_MODELS_Q1 or len(j) - 2 * k - 1 < 2:
            continue
        if not any(len(np.unique(t[r, j[v == x]])) >= 3 for x in np.unique(v)):
            continue
        j = j[np.argsort(v, kind="stable")]
        out.append((np.full(len(j), d), j))
    if len(out) < conf.MIN_DEVS:
        return None
    return np.concatenate([a for a, _ in out]), np.concatenate([b for _, b in out])


def block(job):
    """counts[design][level] = [false supported, false contradicted, above, below, decided]; passes; widths."""
    i, c, seed, reps = job
    name, sc, noise, devs, lam = ROWS[i]
    q1.fast()
    rng = np.random.default_rng([seed, i, c])
    cnt = {d: [[0] * 5 for _ in LEVELS] for d in DESIGNS}
    ident, width, shift = dict.fromkeys(DESIGNS, 0), dict.fromkeys(DESIGNS, 0.0), dict.fromkeys(DESIGNS, 0.0)
    step = max(1, 4000 // devs)
    for s in range(0, reps, step):
        m = min(step, reps - s)
        sim, obs, t, use = q1.draw(rng, m, devs, lam, noise, sc)
        ok = q1.can_qualify(t, use, sim["seg"]).reshape(m, devs).sum(1) >= conf.MIN_DEVS
        for k in np.flatnonzero(ok):
            p = points(t, use, sim["seg"], k * devs, devs)
            if p is None:
                continue
            r = k * devs + p[0]
            res = analyse(t[r, p[1]], obs["measured"][r, p[1]], sim["true_c_rel"][r, p[1]], p[0], sim["seg"][r, p[1]])
            base = None
            for d in DESIGNS:
                if res[d] is None:
                    continue
                q = np.isfinite(res[d][0])
                D = int(q.sum())
                if D < conf.MIN_DEVS:
                    continue
                g, target = res[d][0][q], float(res[d][1][q].mean())
                base = target if d == "R" else base
                a, se = g.mean(), g.std(ddof=1) / np.sqrt(D)
                ident[d] += 1
                width[d] += TQ[D, 0] * se
                shift[d] += abs(target - base) if base is not None else 0.0
                for L in range(len(LEVELS)):
                    lo, hi = a - TQ[D, L] * se, a + TQ[D, L] * se
                    o = conf.decide_q1(lo, hi)
                    x = cnt[d][L]
                    x[0] += o == "supported" and target <= conf.SESOI_Q1
                    x[1] += o == "contradicted" and target >= conf.SESOI_Q1
                    x[2] += bool(lo > target)
                    x[3] += bool(hi < target)
                    x[4] += o in ("supported", "contradicted")
    return i, reps, cnt, ident, width, shift


def run(jobs, path):
    tot = {}
    with ProcessPoolExecutor(max_workers=12) as ex:
        for i, reps, cnt, ident, width, shift in ex.map(block, jobs):
            z = tot.setdefault(ROWS[i][0], dict(n=0, cnt={d: [[0] * 5 for _ in LEVELS] for d in DESIGNS},
                                               ident=dict.fromkeys(DESIGNS, 0), width=dict.fromkeys(DESIGNS, 0.0),
                                               shift=dict.fromkeys(DESIGNS, 0.0)))
            z["n"] += reps
            for d in DESIGNS:
                z["ident"][d] += ident[d]
                z["width"][d] += width[d]
                z["shift"][d] += shift[d]
                for L in range(len(LEVELS)):
                    z["cnt"][d][L] = [int(a + b) for a, b in zip(z["cnt"][d][L], cnt[d][L])]
    Path(path).write_text(json.dumps(tot), encoding="utf-8")
    return tot


def rates(z, d, L):
    n = (z["n"], z["n"], z["ident"][d], z["ident"][d])
    return [(k, m) for k, m in zip(z["cnt"][d][L], n)]


def report(tot):
    print("row, runs, gate; each design at 95%: false supported / false contradicted / interval above / below its target (%), decided %, half-width, |target - registered target|")
    for name, z in tot.items():
        for d in DESIGNS:
            n = max(1, z["ident"][d])
            print("%-6s %8d %7d  %s  %5.2f %5.2f %5.2f %5.2f   %5.1f  %.3f  %.4f" % (
                name if d == "R" else "", z["n"], z["ident"][d], d, *(100 * k / max(1, m) for k, m in rates(z, d, 0)),
                100 * z["cnt"][d][0][4] / z["n"], z["width"][d] / n, z["shift"][d] / n))


def jobs_for(sizes, seed):
    out = []
    for i, r in enumerate(ROWS):
        n = sizes.get(r[0], 0)
        size = 20000 if r[0] in RARE else 1000
        out += [(i, c, seed, size) for c in range(n // size)]
    return sorted(out, key=lambda j: -ROWS[j[0]][3])


def screen(path):
    tot = run(jobs_for({r[0]: 300000 if r[0] in RARE else 6000 for r in ROWS}, 20841227), path)
    tot = {r[0]: tot[r[0]] for r in ROWS}
    report(tot)
    for d, L in [("R", 0)] + ORDER:
        over = [n for n, z in tot.items() if any(k > ps.pass_count(m) for k, m in rates(z, d, L) if m)]
        print("%s %.0f%%: above the lock grid's limit in %s" % (d, 100 * LEVELS[L], over or "no row"))
    print("to confirm:", flagged(tot))


def flagged(tot):
    return [n for n, z in tot.items() if any(m and k / m >= 0.022 for d, L in ORDER for k, m in rates(z, d, L))]


def confirm(first, path):
    old = json.loads(Path(first).read_text(encoding="utf-8"))
    old = {r[0]: old[r[0]] for r in ROWS}
    names = flagged(old)
    tot = run(jobs_for({n: RARE.get(n, 30000) for n in names}, 20841228), path)
    tot = {n: tot[n] for n in names}
    report(tot)
    chosen = None
    for d, L in ORDER:
        bad = ["%s (screening)" % n for n, z in old.items() if any(k > ps.pass_count(m) for k, m in rates(z, d, L) if m)]
        for n, z in tot.items():
            for j, (k, m) in enumerate(rates(z, d, L)):
                if m and (k > ps.pass_count(m) if n in RARE and j >= 2 else k / m > 0.0265):
                    bad.append("%s %.2f%%" % (n, 100 * k / m))
        top = max((k / m, n) for n, z in tot.items() for k, m in rates(z, d, L) if m and n not in RARE)
        print("%s %.0f%%: highest %.2f%% (%s); %s" % (d, 100 * LEVELS[L], 100 * top[0], top[1], "NOT eligible: " + ", ".join(bad) if bad else "eligible"))
        chosen = chosen or (None if bad else (d, LEVELS[L]))
    print("chosen by the rule:", chosen)


def check():
    q1.fast()
    ok = dict.fromkeys(("scaling a version", "one version = registered", "no noise = target", "R = run_q1"), True)
    seen = dict.fromkeys(ok, 0)
    for name in ("CH-8", "Q1-9", "S3", "S11", "Q1-1", "HO-5"):
        i = next(i for i, r in enumerate(ROWS) if r[0] == name)
        _, sc, noise, devs, lam = ROWS[i]
        rng = np.random.default_rng([7, i])
        sim, obs, t, use = q1.draw(rng, 60, devs, lam, noise, sc)
        for k in range(60):
            rows = np.arange(k * devs, (k + 1) * devs)
            want = conf.run_q1(q1.records(t, use, obs["measured"], sim["seg"], rows))
            p = points(t, use, sim["seg"], k * devs, devs)
            if p is None:
                ok["R = run_q1"] &= want["outcome"] == conf.NOT_ID
                continue
            r = k * devs + p[0]
            a = (t[r, p[1]], obs["measured"][r, p[1]], sim["true_c_rel"][r, p[1]], p[0], sim["seg"][r, p[1]])
            res = analyse(*a)
            q = np.isfinite(res["R"][0])
            if want["outcome"] != conf.NOT_ID:
                real = q1.realised(t, use, sim["true_c_rel"], sim["seg"], rows, want["units"])
                ok["R = run_q1"] &= q.sum() == want["n_units"] and abs(res["R"][0][q].mean() - want["estimate"]) < 1e-8 \
                    and abs(res["R"][1][q].mean() - real) < 1e-8
                seen["R = run_q1"] += 1
            v = np.unique(a[4])
            f = np.where(a[4] == v[-1], 3.7, 1.0)
            moved = analyse(a[0], a[1] * f + 5 * (f > 1), a[2] * f - 2 * (f > 1), a[3], a[4])
            clean = analyse(a[0], a[2] * f, a[2], a[3], a[4])
            for d in ("B", "P"):
                if res[d] is None or moved[d] is None:
                    ok["scaling a version"] &= res[d] is None and moved[d] is None
                    continue
                ok["scaling a version"] &= all(np.allclose(x, y, atol=1e-7, equal_nan=True) for x, y in zip(res[d], moved[d]))
                g, target = clean[d]
                e = np.isfinite(g)
                ok["no noise = target"] &= np.allclose(g[e], target[e], atol=1e-7)
                seen["scaling a version"] += 1
                seen["no noise = target"] += int(e.sum())
                if len(v) == 1:
                    ok["one version = registered"] &= all(np.allclose(x, y, atol=1e-7, equal_nan=True) for x, y in zip(res[d], res["R"]))
                    seen["one version = registered"] += 1
    for k in ok:
        print("%s: %s (%d comparisons)" % (k, "pass" if ok[k] and seen[k] else "FAIL", seen[k]))


if __name__ == "__main__":
    if "--check" in sys.argv:
        check()
    elif "--screen" in sys.argv:
        screen(sys.argv[2])
    else:
        confirm(sys.argv[2], sys.argv[3])
