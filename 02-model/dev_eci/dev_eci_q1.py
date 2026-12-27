"""Tests of a draft design with Epoch's index (ECI) as the main measure.
Rules: ECI_TEST_PLAN.md. Development only: not a lock grid; the registered
design and its programs are not changed.

    python 02-model/dev_eci/dev_eci_q1.py --calibrate          # lambda, written below by hand
    python 02-model/dev_eci/dev_eci_q1.py --check              # prints pass or fail only
    python 02-model/dev_eci/dev_eci_q1.py --run out.json       # once
    python 02-model/dev_eci/dev_eci_q1.py --show out.json
"""
import json
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import lock_q1_v09 as N  # noqa: E402  (first: sets one thread per process)
import numpy as np  # noqa: E402
from scipy import stats  # noqa: E402

q1, h1, ps, conf = N.q1, N.h1, N.ps, N.conf
SEED, WORKERS = 20881227, 6
TRUE_G = ps.true_g                              # the drawing code switches it off; the calibration needs it
MAIN, ISH = (), (("variant", "industry shocks"),)
LINE = conf.SESOI_Q1
BENDS = (-.10, -.05, 0.0, .05, .09, .15, .28)   # d: the g that steady growth at the starting speed R0 would show
LOW, HIGH = -.10, .28                           # the 95% interval of the measured bend (ECI_CHECK_RESULTS.md)
LEVELS = (0.0, .05, .105, .2, .25)              # population mean g of true ln C
NOISE = .20                                     # median standard error as ln C (ECI_CHECK_RESULTS.md, B)
# frontier models a year, by developer, 12 months to 2026-12-27 (eci_check.log; Google with Google DeepMind,
# the joint Mistral AI/Nvidia model with Mistral AI)
COUNTED = (9, 6, 6, 6, 5, 5, 5, 4, 4, 3, 2, 2, 1, 1, 1, 1, 1)
CASES = {                                       # releases a year by developer (None: the simulator's 2-6 months), yearly chance to stop
    "4 developers": ((None,) * 4, 0.0), "6 developers": ((None,) * 6, 0.0), "10 developers": ((None,) * 10, 0.0),
    "as counted": (COUNTED, 0.0), "cautious": (tuple(x / 2 for x in COUNTED), .15)}
A_BENDS = (-.05, 0.0, .09, .28)                 # part A; at -0.10 no simulated process reaches the threshold on the index's scale
LAMBDA = {         # (lambda, mean g on 20 other populations, standard error)
    ('at line', 0.0, MAIN): (0.6705, 0.1048, 0.0002), ('at line', 0.0, ISH): (0.7021, 0.1038, 0.0004),
    ('at line', 0.09, MAIN): (0.0719, 0.1051, 0.0001), ('at line', 0.09, ISH): (0.0775, 0.1044, 0.0003),
    ('at line', 0.28, MAIN): (-0.5333, 0.1056, 0.0003), ('at line', 0.28, ISH): (-0.5246, 0.1053, 0.0005),
    ('level', 0.0, MAIN): (0.0100, 0.0002, 0.0001), ('level', 0.0, ISH): (0.0202, -0.0005, 0.0003),
    ('level', 0.05, MAIN): (0.2937, 0.0500, 0.0001), ('level', 0.05, ISH): (0.3088, 0.0492, 0.0003),
    ('level', 0.105, MAIN): (0.6705, 0.1048, 0.0002), ('level', 0.105, ISH): (0.7021, 0.1038, 0.0004),
    ('at line', -0.05, MAIN): (1.8878, 0.1047, 0.0002),
    ('at line', -0.05, ISH): (2.5, 0.0936, 0.0010),               # the highest reachable; set by hand, one population
    ('level', 0.25, MAIN): (2.9751, 0.2496, 0.0003), ('level', 0.25, ISH): (3.5007, 0.2467, 0.0006),
    ('level', 0.2, MAIN): (1.7149, 0.1996, 0.0003), ('level', 0.2, ISH): (1.8710, 0.1979, 0.0005),
}
TQ = {D: stats.t.ppf(.5 + conf.LEVEL / 2, D - 1) for D in range(2, 41)}

# every release date is a day of the study calendar, so the basis of the Q1 fit is a table
DAYS = np.array([k + d / h1.DAYS[k] for k in range(ps.YEARS) for d in range(int(h1.DAYS[k]))])
BASIS = conf.g_basis(DAYS - 2.5)
FIRST_DAY = np.r_[0, np.cumsum(h1.DAYS)].astype(int)


def bend(x, d):
    """A scale whose slope is 1 at x = 0 (the level at the lock) and changes by the factor exp(k x), k = d / R0."""
    k = d / ps.R0
    return x if d == 0 else np.expm1(k * x) / k


def unbend(y, d):
    k = d / ps.R0
    if d == 0:
        return y
    z = 1 + k * y
    return np.where(z > 1e-9, np.log(np.maximum(z, 1e-9)) / k, np.nan)


def releases(rng, m, case):
    """Release times (m industries x developers, slots); > 5 or after the developer stops: not used."""
    rates, stop = CASES[case]
    out = np.full((m, len(rates), 96), 99.0)
    for d, r in enumerate(rates):
        if r is None:
            gaps = rng.uniform(2, 6, (m, 96)) / 12
        else:
            gaps = rng.uniform(.5, 1.5, (m, 96)) / r
            gaps[:, 0] *= rng.random(m)
        out[:, d] = np.cumsum(gaps, axis=1)
    if stop:
        out = np.where(out <= rng.exponential(-1 / np.log(1 - stop), (m, len(rates), 1)), out, 99.0)
    return out.reshape(m * len(rates), 96)


def draw(rng, m, case, process, lam, opts):
    """Per industry: list of (day index, true ln C, noise) by developer that can qualify."""
    devs = len(CASES[case][0])
    sim = ps.simulate(rng, m * devs, lam, dict(process), groups=m)
    t = h1.as_dates(releases(rng, m, case))
    end = opts.get("end", conf.T_END)
    use = (t > 0) & (t <= end) & (t < ps.YEARS)
    e = rng.normal(0, NOISE, t.shape)
    if opts.get("late"):
        e = np.where(t > end - 1, e * opts["late"], e)
    if opts.get("shared"):                      # an error shared by all developers, drawn at 0, 1, ... 5 years
        knots = rng.normal(0, opts["shared"], (m, ps.YEARS + 1))
    out = []
    for k in range(m):
        ind = []
        for r in range(k * devs, (k + 1) * devs):
            j = np.flatnonzero(use[r])
            x = t[r, j]
            if len(j) < conf.MIN_MODELS_Q1 or np.ptp(x) < conf.Q1_MIN_VERSION_SPAN or len(np.unique(x)) < 3:
                continue
            y = np.floor(x).astype(int)
            day = FIRST_DAY[y] + np.rint((x - y) * h1.DAYS[y]).astype(int)
            err = e[r, j] + (np.interp(x, np.arange(ps.YEARS + 1), knots[k]) if opts.get("shared") else 0)
            ind.append((day, np.interp(x, sim["t"], sim["ln_c"][r]), err))
        out.append(ind)
    return out


def fits(day, Y):
    """(g, usable?, slope numerator, spread of the dates) of the registered one-version fit; Y: points x series."""
    U = BASIS[day]
    U = U - U.mean(0)
    bad = ~np.isfinite(Y).all(0)
    Y = np.where(bad, 0.0, Y)
    Y = Y - Y.mean(0)
    suy = Y.T @ U
    rss = (Y * Y).sum(0)[:, None] - suy * suy / (U * U).sum(0)
    x = DAYS[day] - DAYS[day].mean()
    g, ok = np.zeros(Y.shape[1]), np.zeros(Y.shape[1], bool)
    for s in range(Y.shape[1]):
        g[s], i = conf.refine(rss[s])
        ok[s] = not bad[s] and 0 < i < len(conf.G_GRID) - 1 and suy[s, i] > 0
    return g, ok, np.where(bad, np.nan, x @ Y), x @ x


def judge(g, ok, sxy, sxx):
    """run_q1's answer for one series: (outcome, estimate, lower, upper)."""
    D = int(ok.sum())
    if D < conf.MIN_DEVS or not sxy.sum() / sxx.sum() > 0:
        return conf.NOT_ID, np.nan, np.nan, np.nan
    a, h = g[ok].mean(), TQ[D] * g[ok].std(ddof=1) / np.sqrt(D)
    return conf.decide_q1(a - h, a + h), a, a - h, a + h


def analyse(ind, bends, proof):
    """For each bend: (plain answer, answer with both ends of the bend removed or None, target on the index's
    scale, target in true ln C), the targets over the developers that qualify in the plain answer."""
    if len(ind) < conf.MIN_DEVS:
        return None
    nb = len(bends)
    G = []
    for day, x, e in ind:
        cols = [bend(x, d) + e for d in bends] + [bend(x, d) for d in bends] + [x]
        if proof:
            cols += [unbend(bend(x, d) + e, z) for z in (LOW, HIGH) for d in bends]
        G.append(fits(day, np.column_stack(cols)))
    g, ok, sxy = (np.array([a[i] for a in G]) for i in range(3))
    sxx = np.array([a[3] for a in G])
    out = []
    for b in range(nb):
        plain = judge(g[:, b], ok[:, b], sxy[:, b], sxx)
        both = None
        if proof:
            ends = [judge(g[:, c], ok[:, c], sxy[:, c], sxx)[0] for c in (2 * nb + 1 + b, 3 * nb + 1 + b)]
            both = plain[0] if ends[0] == ends[1] == plain[0] else "inconclusive" if plain[0] != conf.NOT_ID else conf.NOT_ID
        q = ok[:, b]
        out.append((plain, both, g[q, nb + b].mean() if q.any() else np.nan, g[q, 2 * nb].mean() if q.any() else np.nan))
    return out


# ---------------------------------------------------------------- rows

def rows():
    """(part, name, case, process, lambda, options, bends, with the bend-proof answer, runs)"""
    R = []
    for d in A_BENDS:
        for p, pn in ((MAIN, "main"), (ISH, "industry shocks")):
            for case in CASES:
                R.append(("A", "%s, %s" % (case, pn), case, p, ("at line", d, p), {}, (d,), False, 20000))
    for case in ("10 developers", "as counted", "cautious"):
        for name, o in (("newest year twice as noisy", dict(late=2.0)), ("index ends after 4 years", dict(end=4.0)),
                        ("index ends after 3 years", dict(end=3.0))):
            for d in (0.0, .09):
                R.append(("A", "%s, %s" % (case, name), case, MAIN, ("at line", d, MAIN), o, (d,), False, 20000))
        for w in (.05, .1, .2):
            R.append(("S", "%s, shared error %.2f" % (case, w), case, MAIN, ("at line", 0.0, MAIN), dict(shared=w), (0.0,), False, 20000))
    for case, p, o in ([(c, MAIN, {}) for c in ("10 developers", "as counted", "cautious")]
                       + [("cautious", ISH, {}), ("cautious", MAIN, dict(end=3.0))]):
        for g in LEVELS:
            R.append(("B", "%s%s%s" % (case, ", industry shocks" if p else "", ", index ends after 3 years" if o else ""),
                      case, p, ("level", g, p), o, BENDS, True, 10000))
    return R


def block(job):
    """Counts per bend: outcomes, the four rates on the index's scale, wrong and right decisions in true ln C."""
    i, c, seed, reps = job
    _, _, case, p, key, o, bends, proof, _ = rows()[i]
    q1.fast()
    rng = np.random.default_rng([seed, i, c])
    n = np.zeros((len(bends), 13))
    for s in range(0, reps, 100):
        for ind in draw(rng, min(100, reps - s), case, p, LAMBDA[key][0], o):
            res = analyse(ind, bends, proof)
            if res is None:
                continue
            for b, ((out, a, lo, hi), both, eci, true) in enumerate(res):
                if out == conf.NOT_ID:
                    continue
                S, C = out == "supported", out == "contradicted"
                PS, PC = both == "supported", both == "contradicted"
                n[b] += (1, S, C, S and eci <= LINE, C and eci >= LINE, lo > eci, hi < eci,
                         (S and true <= LINE), (C and true >= LINE), PS, PC, PS and true <= LINE, PC and true >= LINE)
    return i, reps, n.tolist()


# ---------------------------------------------------------------- H1

H1_K = (.93, 1.0, 1.075)                        # converted figures / right ones (the interval of the constant k)
H1_BENDS = (LOW, 0.0, .09, HIGH)
H1_ROWS = tuple((p, lam, s) for p, lam in ((MAIN, .6994), (ISH, .6563)) for s in (.005, .015))     # lambda: beta = 0.5 (lock_h1_v081.py)


def h1_block(job):
    i, c, seed, reps, noise, ks, bends = job
    p, lam, sigma_s = H1_ROWS[i]
    conf.reliability = lambda recs, Mz: None
    q1.fast()
    rng, devs = np.random.default_rng([seed, 100 + i, c]), 20
    n = np.zeros((len(ks), len(bends), 2), int)
    for s in range(0, reps, 200):
        m = min(200, reps - s)
        sim = ps.simulate(rng, m * devs, lam, dict(p), groups=m)
        obs = ps.measure(rng, sim, noise, sigma_s, {})
        e, t, s_obs = obs["measured"] - sim["true_c_rel"], h1.as_dates(sim["rel"]), h1.check5(obs["s_obs"])
        e = e - np.take_along_axis(sim["seg_off"], sim["seg"], axis=1)
        for a, k in enumerate(ks):
            for b, d in enumerate(bends):
                obs["measured"] = k * (bend(sim["true_c_rel"], d) + e)
                for z in range(m):
                    out = conf.run_h1(*h1.records(t, sim, obs, s_obs, np.arange(z * devs, (z + 1) * devs)))[0]["outcome"]
                    n[a, b] += (out == "supported", out == conf.NOT_ID)
    return i, reps, n.tolist()


# ---------------------------------------------------------------- calibration

def population(job):
    """Mean g on the bent scale over a population's whole paths (four-weekly, as in the lock grids)."""
    p, lam, d, seed = job
    q1.fast()
    pop = 10000
    sim = ps.simulate(np.random.default_rng(seed), pop, lam, dict(p), groups=pop // 10 if p else 1)
    return float(TRUE_G(sim["t"], bend(sim["ln_c"], d)).mean())


def calibrate():
    keys = [(("at line", d, p), LINE, d, p) for d in A_BENDS for p in (MAIN, ISH)] + [
        (("level", g, p), g, 0.0, p) for g in LEVELS for p in (MAIN, ISH)]
    keys = [k for k in keys if k[0] not in LAMBDA]                  # those still missing
    with ProcessPoolExecutor(max_workers=WORKERS) as ex:
        def mean(lams, seeds):
            v = list(ex.map(population, [(k[3], x, k[2], s) for k, x in zip(keys, lams) for s in seeds]))
            return np.array(v).reshape(len(keys), len(seeds))
        lo, hi = np.zeros(len(keys)), np.array([2.4 if k[2] < 0 else 5.0 for k in keys])     # g rises with lambda in between
        for _ in range(9):
            mid = (lo + hi) / 2
            up = mean(mid, (1,))[:, 0] < [k[1] for k in keys]
            lo, hi = np.where(up, mid, lo), np.where(up, hi, mid)
        a, w = (lo + hi) / 2, .05
        y0, y1 = mean(a - w, range(101, 131)).mean(1), mean(a + w, range(101, 131)).mean(1)
        lam = np.round(a - w + 2 * w * (np.array([k[1] for k in keys]) - y0) / (y1 - y0), 4)
        out = mean(lam, range(161, 181))
    for k, x, v in zip(keys, lam, out):
        print("    %r: (%.4f, %.4f, %.4f)," % (k[0], x, v.mean(), v.std(ddof=1) / np.sqrt(len(v))))


# ---------------------------------------------------------------- checks

def check():
    q1.fast()
    N.fast()
    bad, seen, decided = [], 0, 0
    for case, lam in [(c, x) for c in CASES for x in (-1.5, .9, 2.0)]:     # against the registered code, on ordinary, bent and unbent figures
        rng = np.random.default_rng([3, len(case)])
        for ind in draw(rng, 15, case, MAIN, lam, {}):
            res = analyse(ind, BENDS, True)
            for b, d in enumerate(BENDS):
                def reg(f):
                    cap = [dict(developer_id="d%02d" % r, frontier=1, eligible=1, t=float(DAYS[i]), ln_c=float(y), suite_version="v0")
                           for r, (day, x, e) in enumerate(ind) for i, y in zip(day, f(x, e))]
                    return conf.run_q1(cap)
                want = reg(lambda x, e: bend(x, d) + e)
                if res is None:
                    bad += [] if want["outcome"] == conf.NOT_ID else ["gate"]
                    continue
                (out, a, lo, hi), both, eci, true = res[b]
                seen += 1
                if out != want["outcome"] or (out != conf.NOT_ID and max(abs(a - want["estimate"]), abs(lo - want["lo"]), abs(hi - want["hi"])) > 1e-8):
                    bad.append("run_q1")
                    continue
                if out == conf.NOT_ID:
                    continue
                q = [r for r in range(len(ind)) if want["units"]["d%02d" % r]["qualifies"]]
                for tar, f in ((eci, lambda x: bend(x, d)), (true, lambda x: x)):
                    fit = [conf.refine(conf.q1_curve([(DAYS[i], y, "v0") for i, y in zip(ind[r][0], f(ind[r][1]))])[0])[0] for r in q]
                    if abs(np.mean(fit) - tar) > 1e-8:
                        bad.append("target")
                ends = [want["outcome"]]
                for z in (LOW, HIGH):
                    ys = [unbend(bend(x, d) + e, z) for _, x, e in ind]
                    ends.append(reg(lambda x, e: unbend(bend(x, d) + e, z))["outcome"] if np.isfinite(np.concatenate(ys)).all() else None)
                if None not in ends:
                    decided += len(set(ends)) == 1 and ends[0] in ("supported", "contradicted")
                    if both != (ends[0] if len(set(ends)) == 1 else "inconclusive"):
                        bad.append("bend-proof")
    print("agrees with run_q1, its target and the bend-proof answer: %s (%d answers, %d bend-proof decisions)" % (set(bad) or "pass", seen, decided))
    day = np.arange(30, 1800, 90)
    x = DAYS[day] * ps.R0
    err = max(abs(fits(day, bend(x, d)[:, None])[0][0] - d) for d in BENDS)
    print("steady growth on a bent scale shows g = d: %s" % ("pass" if err < 1e-3 else "FAIL %g" % err))
    print("unbending undoes bending: %s" % ("pass" if all(np.allclose(unbend(bend(x, d), d), x) for d in BENDS) else "FAIL"))
    y = bend(x, .09) + np.random.default_rng(1).normal(0, .2, len(x))
    a = fits(day, np.column_stack([y, 7 + y, 4.54 * y]))[0]
    print("a common shift or stretch changes nothing: %s" % ("pass" if np.ptp(a) < 1e-9 else "FAIL"))
    one = h1_block((0, 0, 9, 200, .1, (1.0,), (0.0,)))[2][0][0]
    rng, devs = np.random.default_rng([9, 100, 0]), 20
    sim = ps.simulate(rng, 200 * devs, .6994, {}, groups=200)
    obs = ps.measure(rng, sim, .1, .005, {})
    t, s_obs = h1.as_dates(sim["rel"]), h1.check5(obs["s_obs"])
    want = [conf.run_h1(*h1.records(t, sim, obs, s_obs, np.arange(z * devs, (z + 1) * devs)))[0]["outcome"] for z in range(200)]
    print("H1 without bend equals the lock grid's way: %s" % ("pass" if one == [want.count("supported"), want.count(conf.NOT_ID)] else "FAIL"))
    r = rows()
    print("%d rows, lambda for all: %s" % (len(r), all(x[4] in LAMBDA for x in r)))


# ---------------------------------------------------------------- the run

def run(path):
    R = rows()
    jobs = [(i, c, SEED, 1000) for i, r in enumerate(R) for c in range(r[8] // 1000)]
    hjobs = [(i, c, SEED, 500, NOISE, H1_K, H1_BENDS) for i in range(len(H1_ROWS)) for c in range(20)]
    tot, h = {}, {}
    with ProcessPoolExecutor(max_workers=WORKERS) as ex:
        for i, reps, n in ex.map(block, jobs):
            z = tot.setdefault(i, [0, np.zeros(np.shape(n))])
            z[0] += reps
            z[1] += np.array(n)
        for i, reps, n in ex.map(h1_block, hjobs):
            z = h.setdefault(i, [0, np.zeros(np.shape(n), int)])
            z[0] += reps
            z[1] += np.array(n)
    Path(path).write_text(json.dumps(dict(seed=SEED, q1={i: [z[0], z[1].tolist()] for i, z in tot.items()},
                                          h1={i: [z[0], z[1].tolist()] for i, z in h.items()})), encoding="utf-8")
    show(path)


def show(path):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    pc = lambda k, n: "%5.2f" % (100 * k / n) if n else "  -  "  # noqa: E731
    print("PARTS A AND S: true g on the index's scale near the threshold. % of all runs; lower/upper: % of runs with an estimate")
    print("part row | bend | with an estimate | supported, contradicted | false supported, false contradicted, lower bound above, upper bound below | over the limit?")
    over = []
    for i, r in enumerate(rows()):
        if r[0] == "B":
            continue
        n, z = data["q1"][str(i)][0], data["q1"][str(i)][1][0]
        lim = [k > ps.pass_count(int(m)) for k, m in zip(z[3:7], (n, n, z[0], z[0]))]
        over += [r[1]] if any(lim) and r[0] == "A" else []
        print("%s %-46s | %+.2f | %5.1f | %s %s | %s %s %s %s | %s" % (r[0], r[1], r[6][0], 100 * z[0] / n, pc(z[1], n), pc(z[2], n),
              pc(z[3], n), pc(z[4], n), pc(z[5], z[0]), pc(z[6], z[0]), "OVER" if any(lim) else ""))
    print("MARK 1 (part A rows over the limit): %s" % (over or "none"))
    print("\nPART B: g of true ln C as given. % of all runs. Wrong: on the other side of the threshold than the realised g of true ln C")
    print("row | g | bend | with an estimate | PLAIN supported, contradicted, wrong | BEND-PROOF supported, contradicted, wrong")
    worst, worst2, right, right0 = (0, ""), (0, ""), [], []
    for i, r in enumerate(rows()):
        if r[0] != "B":
            continue
        n, zs = data["q1"][str(i)]
        for d, z in zip(r[6], zs):
            tag = "%s, g %.3f, bend %+.2f" % (r[1], r[4][1], d)
            for w in (7, 8):
                worst = max(worst, (z[w] / n, tag))
            for w in (11, 12):
                worst2 = max(worst2, (z[w] / n, tag))
            if r[1] == "cautious" and d == 0 and r[4][1] != LINE:
                right.append((z[9] + z[10] - z[11] - z[12]) / n)
                right0.append((z[1] + z[2] - z[7] - z[8]) / n)
            print("%-42s | %.3f | %+.2f | %5.1f | %s %s %s | %s %s %s" % (r[1], r[4][1], d, 100 * z[0] / n, pc(z[1], n), pc(z[2], n), pc(z[7] + z[8], n),
                  pc(z[9], n), pc(z[10], n), pc(z[11] + z[12], n)))
    lim = ps.pass_count(10000) / 100
    print("MARK 2, plain, highest one-sided wrong share: %.2f%% (%s); limit %.2f%%" % (100 * worst[0], worst[1], lim))
    print("MARK 3, bend-proof, highest one-sided wrong share: %.2f%% (%s); limit %.2f%%" % (100 * worst2[0], worst2[1], lim))
    print("MARK 4, cautious case, straight scale, right decisions, mean of g = 0, 0.05, 0.2, 0.25: bend-proof %.1f%% (each: %s); plain %.1f%% (each: %s)" % (
        100 * np.mean(right), ", ".join("%.1f" % (100 * x) for x in right), 100 * np.mean(right0), ", ".join("%.1f" % (100 * x) for x in right0)))
    print("\nH1, 20 developers, true beta 0.5: false supported, % of all runs (columns: bend " + ", ".join("%+.2f" % d for d in H1_BENDS) + ")")
    for i, (p, lam, s) in enumerate(H1_ROWS):
        n, z = data["h1"][str(i)]
        for a, k in enumerate(H1_K):
            print("%-16s S error %.3f, conversion x %.3f | %s" % ("industry shocks" if p else "main", s, k, " ".join(pc(x[0], n) for x in z[a])))


if __name__ == "__main__":
    a = sys.argv
    {"--check": check, "--calibrate": calibrate, "--run": lambda: run(a[2]), "--show": lambda: show(a[2])}[a[1]]()
