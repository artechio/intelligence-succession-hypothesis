"""Shared benchmark drift and Q1 (plan: Q1_DRIFT_PLAN.md). Development only.

    python 02-model/dev_v08/dev_q1_drift.py --check
    python 02-model/dev_v08/dev_q1_drift.py --drift out.json
    python 02-model/dev_v08/dev_q1_drift.py --plain out.json
"""
import json
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import dev_q1_redesign as R  # noqa: E402  (first: sets one thread per process)
import lock_q1_v09 as N  # noqa: E402
import numpy as np  # noqa: E402

q1, ps, conf, TQ = R.q1, R.ps, R.conf, R.TQ
WORKERS = 10
NAMES = ("Q1-1", "Q1-3", "Q1-4", "Q1-7", "Q1-12", "Q1-13", "CN-3", "S1", "S2", "S3", "S7", "CH-8")
SIZES = (.01, .02, .05, .1, .2, .3, .5)
SHAPES = {"steady": lambda u: u, "growing": lambda u: u * u, "step": lambda u: (u > .5) * 1.0}
CASES = [("none", "same", 0.0)] + [(s, p, f) for s in SHAPES for p, fs in (
    ("same", [-x for x in SIZES[::-1]] + list(SIZES)), ("mixed", list(SIZES)), ("first", list(SIZES))) for f in fs]
PLAIN = {"Q1-15": 200000, "Q1-24": 200000, "HO7-4": 200000, "HO7-6": 200000, "CN-5": 20000}     # runs without drift; others 2,000
FITS = ("P", "R")           # v0.9 (divided by the average speed) and v0.8


def speeds(x, S, ver):
    """b_v from the output of R.sums."""
    return {v: x[3][ver == v].sum() / S[ver == v].sum() for v in np.unique(ver)}


def fit(x, S, ver, first, group, b):
    """g per developer (nan if it does not qualify); b None: the v0.8 fit."""
    w = np.ones(len(S)) if b is None else np.array([1 / b[v] ** 2 for v in ver])
    cur = np.add.reduceat(x[0] * w[:, None], first, axis=0)
    g = np.full(len(first), np.nan)
    for d in range(len(first)):
        a, i = conf.refine(cur[d])
        if 0 < i < len(conf.G_GRID) - 1 and (x[1][group[d]:group[d + 1], i] > 0).all():
            g[d] = a
    return g


def target(x, S, ver, first, b):
    w = np.ones(len(S)) if b is None else np.array([1 / b[v] ** 2 for v in ver])
    return np.array([conf.refine(c)[0] for c in np.add.reduceat(x[0] * w[:, None], first, axis=0)])


def errors(t, ver, base, sign):
    """One vector per case; base: true average speed in the units of the figures."""
    out, L, u, b, s = [], np.zeros(len(t)), np.zeros(len(t)), np.zeros(len(t)), np.zeros(len(t))
    for v in np.unique(ver):
        m = ver == v
        L[m], b[m], s[m] = t[m].max() - t[m].min(), base[v], sign[v]
        u[m] = (t[m] - t[m].min()) / L[m]
    part = {"same": 1, "mixed": s, "first": ver == ver.min()}
    for shape, pattern, f in CASES:
        out.append(np.zeros(len(t)) if shape == "none" else f * part[pattern] * b * L * SHAPES[shape](u))
    return out


def fast_errors(t, dev, ver, meas, base, sign):
    """The same as R.sums on meas + each of errors(...), as a generator. An error is
    c_v times its shape within a version, so the sums are linear and quadratic in c_v."""
    unit = []
    for h in SHAPES.values():
        e = np.zeros(len(t))
        for v in base:
            m = ver == v
            e[m] = base[v] * np.ptp(t[m]) * h((t[m] - t[m].min()) / np.ptp(t[m]))
        unit.append(e)
    gdev, gver, _, S, z = R.sums(t, [meas] + unit + [meas + e for e in unit], dev, ver)
    U = conf.g_basis(t - 2.5)
    start = np.flatnonzero(np.r_[True, (dev[1:] != dev[:-1]) | (ver[1:] != ver[:-1])])
    n = np.diff(np.r_[start, len(t)])
    suu = np.add.reduceat((U - np.repeat(np.add.reduceat(U, start, axis=0) / n[:, None], n, axis=0)) ** 2, start, axis=0)
    names, s = list(SHAPES), np.array([sign[v] for v in gver])
    part = {"same": np.ones(len(S)), "mixed": s, "first": (gver == gver.min()) * 1.0}
    for shape, pattern, f in CASES:
        if shape == "none":
            yield z[0]
            continue
        k = names.index(shape)
        c, a, e, both = f * part[pattern], z[0], z[1 + k], z[4 + k]
        suy = a[1] + c[:, None] * e[1]
        tss = a[2] + c * (both[2] - a[2] - e[2]) + c * c * e[2]
        yield tss[:, None] - suy * suy / suu, suy, tss, a[3] + c * e[3]


def replications(i, seed, c, reps):
    """The points of each replication that passes the count gate, else None."""
    _, _, sc, noise, devs, lam = N.BY[i]
    q1.fast()
    rng = np.random.default_rng([seed, i, c])
    step = max(1, 4000 // devs)
    for s in range(0, reps, step):
        m = min(step, reps - s)
        sim, obs, t, use = q1.draw(rng, m, devs, lam, noise, sc)
        scale = np.take_along_axis(sim["seg_scale"], sim["seg"], axis=1)
        enough = q1.can_qualify(t, use, sim["seg"]).reshape(m, devs).sum(1) >= conf.MIN_DEVS
        for k in range(m):
            p = R.points(t, use, sim["seg"], k * devs, devs) if enough[k] else None
            if p is None:
                yield None
                continue
            r = k * devs + p[0]
            yield (t[r, p[1]], obs["measured"][r, p[1]], sim["true_c_rel"][r, p[1]], p[0], sim["seg"][r, p[1]], scale[r, p[1]])


def judged(g, tar):
    """(error, supported, contradicted, false s., false c., above, below, squared error) or None."""
    q = np.isfinite(g)
    D = int(q.sum())
    if D < conf.MIN_DEVS:
        return None
    a, se, goal = g[q].mean(), g[q].std(ddof=1) / np.sqrt(D), tar[q].mean()
    lo, hi = a - TQ[D, 0] * se, a + TQ[D, 0] * se
    o = conf.decide_q1(lo, hi)
    s, k = o == "supported", o == "contradicted"
    return np.array([a - goal, s, k, s and goal <= conf.SESOI_Q1, k and goal >= conf.SESOI_Q1, lo > goal, hi < goal, (a - goal) ** 2], float)


def drift_block(job):
    i, c, seed, reps = job
    tot = np.zeros((len(FITS), len(CASES), 9))          # last column: runs with an estimate
    flips = np.random.default_rng([seed, i, c, 1])
    length = []
    for z in replications(i, seed, c, reps):
        if z is None:
            continue
        t, meas, true, dev, ver, scale = z
        sign = {v: flips.choice((-1, 1)) for v in range(ps.MAX_VERSIONS)}
        gdev, gver, _, S, (tx,) = R.sums(t, [true * scale], dev, ver)
        base = speeds(tx, S, gver)
        length.append(np.mean([np.ptp(t[ver == v]) for v in base]))
        first = np.flatnonzero(np.r_[True, gdev[1:] != gdev[:-1]])
        group = np.r_[first, len(gdev)]
        plain = R.sums(t, [true], dev, ver)[4][0]
        tars = {"P": target(tx, S, gver, first, base), "R": target(plain, S, gver, first, None)}
        for k, x in enumerate(fast_errors(t, dev, ver, meas, base, sign)):
            for a, name in enumerate(FITS):
                b = speeds(x, S, gver) if name == "P" else None
                if b is not None and min(b.values()) <= 0:
                    continue
                r = judged(fit(x, S, gver, first, group, b), tars[name])
                if r is not None:
                    tot[a, k, :8] += r
                    tot[a, k, 8] += 1
    return i, reps, tot.tolist(), sum(length), len(length)


def plain_block(job):
    i, c, seed, reps = job
    out = dict(n=reps, gate=0, veto=0, veto_few=0, ratio=[], dtar=[], side=0, est=0, eb=[], err=[], se2=[])
    for z in replications(i, seed, c, reps):
        if z is None:
            continue
        out["gate"] += 1
        t, meas, true, dev, ver, scale = z
        gdev, gver, _, S, (mx, tx, plain) = R.sums(t, [meas, true * scale, true], dev, ver)
        b, base = speeds(mx, S, gver), speeds(tx, S, gver)
        out["ratio"].append(min(b[v] / base[v] for v in b))
        bad = [v for v in b if b[v] <= 0]
        if bad:
            out["veto"] += 1
            out["veto_few"] += all((gver == v).sum() < 3 for v in bad)
            continue
        first = np.flatnonzero(np.r_[True, gdev[1:] != gdev[:-1]])
        group = np.r_[first, len(gdev)]
        g, gb = fit(mx, S, gver, first, group, b), fit(mx, S, gver, first, group, base)
        q = np.isfinite(g)
        if q.sum() < conf.MIN_DEVS:
            continue
        out["est"] += 1
        new, old = target(tx, S, gver, first, base)[q].mean(), target(plain, S, gver, first, None)[q].mean()
        out["dtar"].append(new - old)
        out["side"] += (new > conf.SESOI_Q1) != (old > conf.SESOI_Q1)
        out["err"].append(g[q].mean() - new)
        out["se2"].append(g[q].var(ddof=1) / q.sum())
        both = q & np.isfinite(gb)
        if both.any():
            out["eb"].append((g[both] - gb[both]).mean())
    return i, {k: v if isinstance(v, int) else [float(x) for x in v] if isinstance(v, list) else int(v) for k, v in out.items()}


def drift(path):
    rows = [r for r in N.ROWS if r[1] in NAMES]
    jobs = sorted([(r[0], c, 20861225, 200) for r in rows for c in range(30)], key=lambda j: -N.BY[j[0]][4])
    tot = {}
    with ProcessPoolExecutor(max_workers=WORKERS) as ex:
        for i, reps, a, ln, k in ex.map(drift_block, jobs):
            z = tot.setdefault(N.BY[i][1], dict(n=0, length=0.0, k=0, t=np.zeros((len(FITS), len(CASES), 9))))
            z["n"] += reps
            z["length"] += ln
            z["k"] += k
            z["t"] += np.array(a)
    Path(path).write_text(json.dumps({n: dict(n=z["n"], length=z["length"] / z["k"], t=z["t"].tolist()) for n, z in sorted(tot.items())}), encoding="utf-8")
    show_drift(path)


def show_drift(path):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    ok = {}
    print("row (mean version length, years); fit; case: mean shift of the estimate against its target, root mean square; false supported / false contradicted (all runs), interval above / below target (runs with an estimate), %; runs with an estimate, %")
    for n in NAMES:
        z = data[n]
        for a, f in enumerate(FITS):
            for c, x in zip(CASES, z["t"][a]):
                e = max(1, x[8])
                within = all(k <= ps.pass_count(int(m)) for k, m in zip(x[3:7], (z["n"], z["n"], e, e)))
                ok[n, f, c] = within
                print("%-5s %.1f %s %-8s %-5s %+4.0f%%  %+.4f %.4f  %5.2f %5.2f %5.2f %5.2f  %5.1f%s" % (
                    n, z["length"], "v0.9" if f == "P" else "v0.8", *c[:2], 100 * c[2], x[0] / e, np.sqrt(x[7] / e), 100 * x[3] / z["n"], 100 * x[4] / z["n"],
                    100 * x[5] / e, 100 * x[6] / e, 100 * x[8] / z["n"], "" if within else "  over"))
    for f in FITS:
        print("\nTOLERANCE %s: largest size with this and every smaller one within the limit; columns: %s" % (
            "v0.9" if f == "P" else "v0.8", ", ".join("%s %s" % (s, w) for s in SHAPES for w in ("+", "-", "mixed", "first"))))
        for n in NAMES:
            cells = []
            for s in SHAPES:
                for p, sg in (("same", 1), ("same", -1), ("mixed", 1), ("first", 1)):
                    best = "none"
                    for x in SIZES:
                        if not (ok[n, f, CASES[0]] and ok[n, f, (s, p, sg * x)]):
                            break
                        best = "%.0f%%" % (100 * x)
                    cells.append(best)
            print("%-5s %s" % (n, "  ".join("%5s" % x for x in cells)))


def plain(path):
    jobs = sorted([(r[0], c, 20871225, 200) for r in N.ROWS for c in range(PLAIN.get(r[1], 2000) // 200)], key=lambda j: -N.BY[j[0]][4])
    tot = {}
    with ProcessPoolExecutor(max_workers=WORKERS) as ex:
        for i, o in ex.map(plain_block, jobs, chunksize=4):
            z = tot.setdefault(N.BY[i][1], {k: type(v)() for k, v in o.items()})
            for k, v in o.items():
                z[k] += v
    Path(path).write_text(json.dumps({n: {k: [round(y, 6) for y in v] if isinstance(v, list) else v for k, v in z.items()} for n, z in tot.items()}), encoding="utf-8")
    show_plain(path)


def show_plain(path):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    print("row: runs, past the count gate, a speed not positive (of these: only on versions used by < 3 developers), smallest speed ratio, runs with ratio < 0.5 | "
          "estimates; |new - old target| mean, max; on different sides of 0.105 % | sd of the error, of its part from b_v; root mean square of the interval's standard error")
    for r in N.ROWS:
        z = data[r[1]]
        e = z["est"]
        s = "%-5s %d %5d %4d (%d)  %s %4d" % (r[1], z["n"], z["gate"], z["veto"], z["veto_few"], "%6.2f" % min(z["ratio"]) if z["ratio"] else "   -  ", sum(x < .5 for x in z["ratio"]))
        if e >= 30:
            s += " | %5d  %.4f %.3f  %5.1f%% | %.4f  %.4f  %.4f" % (e, np.mean(np.abs(z["dtar"])), np.max(np.abs(z["dtar"])), 100 * z["side"] / e,
                                                               np.std(z["err"]), np.std(z["eb"]), np.sqrt(np.mean(z["se2"])))
        else:
            s += " | %5d  too few" % e
        print(s)


def check():
    """Without drift the program must agree with the registered run_q1 and the grid's target; the drift must have the stated size."""
    q1.fast()
    N.fast()
    seen, seen8, same, ok = 0, 0, 0, True
    for name in ("Q1-1", "Q1-12", "S1", "S3", "S4", "CH-8", "CN-5"):
        i, _, sc, noise, devs, lam = next(r for r in N.ROWS if r[1] == name)
        reps = list(replications(i, 5, 0, 60))
        sim, obs, t, use = q1.draw(np.random.default_rng([5, i, 0]), 60, devs, lam, noise, sc)
        for k, z in enumerate(reps):
            rows = np.arange(k * devs, (k + 1) * devs)
            want = conf.run_q1(q1.records(t, use, obs["measured"], sim["seg"], rows))
            got = None
            if z is not None:
                tt, meas, true, dev, ver, scale = z
                gdev, gver, _, S, (mx, tx) = R.sums(tt, [meas, true * scale], dev, ver)
                b, base = speeds(mx, S, gver), speeds(tx, S, gver)
                first = np.flatnonzero(np.r_[True, gdev[1:] != gdev[:-1]])
                if min(b.values()) > 0:
                    g = fit(mx, S, gver, first, np.r_[first, len(gdev)], b)
                    tar = target(tx, S, gver, first, base)
                    got = judged(g, tar)
                for e, (_, p, f) in zip(errors(tt, ver, base, dict.fromkeys(range(ps.MAX_VERSIONS), 1)), CASES):
                    for v in base:
                        m = ver == v
                        ok &= abs(np.ptp(e[m]) - (abs(f) * base[v] * np.ptp(tt[m]) if p != "first" or v == min(base) else 0)) < 1e-9
                if k < 15:
                    sign = {v: (-1) ** v for v in range(ps.MAX_VERSIONS)}
                    slow = R.sums(tt, [meas + e for e in errors(tt, ver, base, sign)], dev, ver)[4]
                    for x, y in zip(slow, fast_errors(tt, dev, ver, meas, base, sign)):
                        ok &= all(np.allclose(p, r, rtol=1e-9, atol=1e-9) for p, r in zip(x, y))
                        same += 1
                old = judged(fit(mx, S, gver, first, np.r_[first, len(gdev)], None), target(R.sums(tt, [true], dev, ver)[4][0], S, gver, first, None))
                kept = {}
                for d in np.unique(dev):
                    kept["dev%02d" % d] = [(float(a), float(y), "v%d" % s) for a, y, s in zip(tt[dev == d], meas[dev == d], ver[dev == d])]
                f8 = {u: g for u, (g, _) in conf.q1_fits(kept, use_speeds=False)[0].items() if g is not None}
                ok &= (old is None) == (len(f8) < conf.MIN_DEVS)
                if old is not None:
                    real8 = q1.realised(t, use, sim["true_c_rel"], sim["seg"], rows, {u: dict(qualifies=True) for u in f8})
                    ok &= abs(old[0] - (np.mean(list(f8.values())) - real8)) < 1e-8
                    seen8 += 1
            if want["outcome"] == conf.NOT_ID:
                ok &= got is None
                continue
            real = N.realised(t, use, sim["true_c_rel"], sim["seg"], rows, want["units"])
            seen += 1
            ok &= got is not None and abs(got[0] - (want["estimate"] - real)) < 1e-8 and \
                (got[1], got[2]) == (want["outcome"] == "supported", want["outcome"] == "contradicted") and \
                (got[5], got[6]) == (want["lo"] > real, want["hi"] < real)
    print("agrees with run_q1 and the grid's target, drift sizes right: %s (%d estimates v0.9, %d v0.8, %d cases by the short way)" % ("pass" if ok and seen and seen8 else "FAIL", seen, seen8, same))


if __name__ == "__main__":
    a = sys.argv
    {"--check": check, "--drift": lambda: drift(a[2]), "--plain": lambda: plain(a[2]),
     "--show": lambda: (show_drift(a[2]), show_plain(a[3]))}[a[1]]()
