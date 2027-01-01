"""H1 and Q1 when METR's figures are as uncertain as its combined-suite horizons.
Rules: LARGE_ERROR_PLAN.md. Development only: not a lock grid. The frozen grid
programs are used unchanged; only the error of the capability figures is made larger.

    python 02-model/dev_metr/dev_large_error.py --check          # prints pass or fail only
    python 02-model/dev_metr/dev_large_error.py --run out.json   # once
    python 02-model/dev_metr/dev_large_error.py --show out.json
"""
import json
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE.parent))
import lock_q1_v09 as N  # noqa: E402  (first: sets one thread per process)
import numpy as np  # noqa: E402

h1, ps, conf = N.h1, N.ps, N.conf
SEED, WORKERS, BLOCK, BLOCKS = 20901229, 5, 1000, 4
LOW, UP = np.log(40 / 13) / 1.96, np.log(2645 / 40) / 1.96      # GPT-6 Astra: 40 hours, 95% interval 13 to 2645
ERRORS = {          # name: (which figures, sd at the lock, sd after five years, or "skew")
    "none": None,
    "0.6": ("all", .6, .6), "1.4": ("all", 1.4, 1.4), "2.1": ("all", 2.1, 2.1), "skew": ("all", "skew", 1.0),
    "newest 1.4": ("newest", 1.4, 1.4), "newest skew": ("newest", "skew", 1.0),
    "growing": ("all", 0.0, 2.1), "growing skew": ("all", "skew", None)}
TURN = "suite turnover, scale 0.85–1.15"
S3 = next(r for r in N.HARD if r[0] == "S3")
LEVELS = {"none": 0.0100, "at the line": 0.6701, "0.2": 1.7149}       # lambda; true g about 0, 0.105, 0.2 (grid; dev_eci_q1.py)
Q1_ROWS = [("%d dev., %s, g %s" % (d, w, g), ps.SC[s], "today", d, lam)
           for d in (3, 10) for w, s in (("one version", "main"), ("versions", TURN)) for g, lam in LEVELS.items()]
Q1_ROWS += [("3 dev., S3 (shocks, uneven versions), g at the line", S3[1], S3[2], S3[3], S3[4])]
for _k, _r in enumerate(Q1_ROWS):
    N.BY[1000 + _k] = (1000 + _k, *_r)
H1_ROWS = [(n, *next(r for r in h1.ROWS if r[1] == n)[2:]) for n in ("H1-1", "H1-2", "H1-10", "H1-11")]
MEASURE = ps.measure


def extra(rng, sim, sigma, kind, devs):
    """The additional error of the figures, on top of the simulator's own (sigma)."""
    where, a, b = ERRORS[kind]
    t, seg = sim["rel"], sim["seg"]
    z = rng.normal(size=t.shape)
    u = np.clip(t, 0, ps.YEARS) / ps.YEARS
    if a == "skew":         # the truth lies above the figure by more than below it, as in METR's interval
        up = rng.random(t.shape) < UP / (UP + LOW)
        e = -np.where(up, np.abs(z) * UP, -np.abs(z) * LOW) * (u if b is None else b)
    else:
        e = z * np.sqrt(np.maximum((a + (b - a) * u) ** 2 - sigma ** 2, 0))
    if where == "newest":
        used = np.where((t > 0) & (t <= ps.YEARS), seg, -1).reshape(-1, devs * t.shape[1]).max(1)
        e = np.where(seg == np.repeat(used, devs)[:, None], e, 0.0)
    return e


def chunk(job):
    test, k, c, kind, seed, reps = job
    devs = Q1_ROWS[k][3] if test == "Q1" else H1_ROWS[k][3]
    more = np.random.default_rng([seed, 7, k, c])

    def measure(rng, sim, sigma_c, sigma_s, sc=None):
        obs = MEASURE(rng, sim, sigma_c, sigma_s, sc)
        if ERRORS[kind]:
            obs["measured"] = obs["measured"] + extra(more, sim, sigma_c, kind, devs)
        return obs
    ps.measure = measure
    if test == "Q1":
        _, _, count, bad = N.chunk((1000 + k, c, seed, reps))
        return test, k, kind, [count[o] for o in ("supported", "contradicted", "inconclusive", conf.NOT_ID)] + bad
    _, scen, noise, d = H1_ROWS[k]
    _, _, count, _, _ = h1.chunk((2000 + k, c, scen, noise, d, h1.LAMBDA[h1.process(scen)][0], seed, reps))
    return test, k, kind, [count["supported"], 0, count["inconclusive"], count[conf.NOT_ID], count["supported"], 0, 0, 0]


def same_as_grid(job):
    """One published block again, through the changed ps.measure without added error."""
    test, name = job
    ps.measure = lambda rng, sim, a, b, sc=None: MEASURE(rng, sim, a, b, sc)
    if test == "Q1":
        i = next(r[0] for r in N.ROWS if r[1] == name)
        old = json.loads(N.COUNTS.read_text(encoding="utf-8"))
        old = old.get("blocks", old.get("chunks", old))[str(i)][0]
        new = N.chunk((i, 0, N.SEED, N.CHUNK))[2:]
        return json.loads(json.dumps(list(new))) == old
    i, _, scen, noise, devs = next(r for r in h1.ROWS if r[1] == name)
    old = json.loads((HERE.parent / "lock_h1_v083_counts.json").read_text(encoding="utf-8"))["chunks"][str(i)][0]
    new = h1.chunk((i, 0, scen, noise, devs, h1.LAMBDA[h1.process(scen)][0], 20351224, h1.CHUNK))
    return json.loads(json.dumps(list(new[2:4]))) == old[:2]


def check():
    with ProcessPoolExecutor(max_workers=WORKERS) as ex:
        names = [("Q1", "Q1-1"), ("Q1", "Q1-10"), ("Q1", "S3"), ("H1", "H1-1"), ("H1", "H1-11")]
        for n, ok in zip(names, ex.map(same_as_grid, names)):
            print("%s %s: first published block repeated exactly: %s" % (*n, "pass" if ok else "FAIL"))
    rng = np.random.default_rng(1)
    t = np.tile(np.linspace(.01, 5.4, 60), (3000, 1))
    sim = dict(rel=t, seg=np.minimum((t / 1.5).astype(int), 3))
    ok = True
    for kind, v in ERRORS.items():
        if v is None:
            continue
        e = extra(rng, sim, .3, kind, 3)
        last = (sim["seg"] == 3)[0]
        if v[0] == "newest":
            ok &= (e[:, ~last] == 0).all() and (e[:, last] != 0).all()
        end = e[:, 52:55]                               # between 4.7 and 5 years
        if v[1] == "skew":
            at = u = t[0, 52:55].mean() / 5 if v[2] is None else 1.0
            q = np.quantile(-end, (.025, .975))         # truth minus figure: METR's interval, for a split normal
            ok &= 1.0 < q[1] / (1.96 * UP * at) < 1.2 and .6 < -q[0] / (1.96 * LOW * at) < 1.0 and u > 0
        else:
            want = v[1] + (v[2] - v[1]) * t[0, 52:55].mean() / 5
            ok &= abs(np.sqrt(end.var() + .09) / want - 1) < .03
    print("size, place and direction of the added errors: %s" % ("pass" if ok else "FAIL"))


def run(path):
    jobs = [(test, k, c, kind, SEED, BLOCK) for test, rows in (("Q1", Q1_ROWS), ("H1", H1_ROWS)) for k, r in enumerate(rows)
            for kind in ERRORS for c in range(BLOCKS) if not (kind.startswith("newest") and
                                                              ("one version" in r[0] or r[0] in ("H1-1", "H1-2")))]
    got = {}
    with ProcessPoolExecutor(max_workers=WORKERS) as ex:
        for test, k, kind, x in ex.map(chunk, jobs):
            name = "%s | %s | %s" % (test, (Q1_ROWS if test == "Q1" else H1_ROWS)[k][0], kind)
            got[name] = [a + b for a, b in zip(got.get(name, [0] * 8), x)]
    Path(path).write_text(json.dumps(got, indent=0, ensure_ascii=False) + "\n", encoding="utf-8")
    show(path)


def show(path):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    print("% of runs: supported, contradicted, no estimate | wrong supported, wrong contradicted | "
          "% of runs with an estimate: interval above, below its target | % of decisions that are wrong (decisions)")
    for name, x in data.items():
        n, est = sum(x[:4]), sum(x[:3])
        dec = x[0] + x[1]
        over = [k > ps.pass_count(m) for k, m in zip(x[4:], (n, n, max(est, 1), max(est, 1)))]
        print("%-70s %5.1f %5.1f %5.1f | %5.2f %5.2f | %5.2f %5.2f | %s%s" % (
            name, 100 * x[0] / n, 100 * x[1] / n, 100 * x[3] / n, 100 * x[4] / n, 100 * x[5] / n,
            100 * x[6] / max(est, 1), 100 * x[7] / max(est, 1),
            "%5.1f (%d)" % (100 * (x[4] + x[5]) / dec, dec) if dec >= 20 else "too few (%d)" % dec, "  OVER" if any(over) else ""))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    a = sys.argv
    {"--check": check, "--run": lambda: run(a[2]), "--show": lambda: show(a[2])}[a[1]]()
