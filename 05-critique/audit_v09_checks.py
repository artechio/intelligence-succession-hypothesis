"""The author's checks of the code audit of v0.9 (parts G and H): reproduces the findings
that are left as they are, and asks from which size on they matter. Writes nothing.

    python 05-critique/audit_v09_checks.py
"""
import math
import sys
import warnings
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.dont_write_bytecode = True
sys.path[:0] = [str(ROOT / "02-model"), str(ROOT / "04-analysis" / "tests")]
import bridge_h1_periods as b  # noqa: E402
import numpy as np  # noqa: E402

c, L, T = b.conf, b.L, b.T
warnings.simplefilter("ignore")


def case(eps):
    """Part H, defects 4 and 5: two developers cancel exactly, three grow eps times as fast."""
    a = [(t, math.expm1(.2 * (t - 2.5)) / .2, "v") for t in (.25, .5, 1, 2, 3, 4)]
    return dict(A=a, B=[(t, -y, v) for t, y, v in a], **{d: [(t, y * eps, v) for t, y, v in a] for d in "CDE"})


print("Part H, defects 4 and 5: speeds in two orders of developers; g of developer A (true value 0.2)")
for eps in (1e-160, 1e-155, 1e-153, 1e-100, 1e-20, 1e-16, 1e-15, 1e-12, 1e-6, 1e-2):
    u = case(eps)
    one, two = c.q1_speeds(list(u.values()))["v"], c.q1_speeds(list(u.values())[::-1])["v"]
    print("  others %.0e as fast: speed %.4g / %.4g; A: %s" % (eps, one, two, c.q1_fits(u)[0]["A"]))

x = np.array([np.nextafter(1.0, 0.0)])
print("Part G, defect 1, the critic's input: as_dates gives %r; the day before the boundary is %r" % (float(L.as_dates(x)[0]), 365 / 366))
import lock_q1_v09 as N  # noqa: E402
t = np.tile([.25, .25, 1, 1.25, 1.5, 2], (3, 1))
g = N.realised(t, np.ones_like(t, bool), np.zeros_like(t), np.zeros_like(t, int), [0, 1, 2], {"dev%02d" % d: dict(qualifies=True) for d in range(3)})
print("Part G, defect 2, true speed zero: the target should be undefined; realised gives", g)
print("Part G, defect 1: release times moved to the next day by as_dates")
rng, n, moved = np.random.default_rng(1), 0, 0
for _ in range(20):
    x = rng.uniform(0, 5, 10 ** 6)
    k = np.floor(x).astype(int)
    exact = k + np.floor((x - k) * L.DAYS[k]) / L.DAYS[k]
    n, moved = n + len(x), moved + int((np.abs(L.as_dates(x) - exact) > 1e-6).sum())
print("  %d of %d random times; expected share: 1e-9 of all" % (moved, n))

print("Bridge test, cases part H could not run (row H1-13, S and K figures of 3 replications)")
i, row, scen, noise, devs = next(r for r in L.ROWS if r[1] == "H1-13")
c.reliability = lambda recs, Mz: None
rng, got = np.random.default_rng([20391227, i]), Counter()
lam = L.LAMBDA[L.process(scen)][0]
for _ in range(3):
    sim = b.ps.simulate(rng, devs, lam, b.ps.SC[scen], groups=1)
    obs = b.ps.measure(rng, sim, *b.ps.NOISE[noise], b.ps.SC[scen])
    raw = T.to_raw(dict(sim, rel=L.as_dates(sim["rel"])), obs, np.arange(devs), L.BOUND)[0]
    cap = b.prep.prepare(None, raw=raw)["capability"]
    ms, ids = raw["measurements"], {m["record_id"] for m in raw["measurements"]}
    for vintage in ("first", "latest"):
        clean = b.boundaries(b.prep, raw, vintage)[0]
        base = b.h1(cap, clean)
        tries = {}
        # several wrong-period figures at once, all 16 kinds; some are revisions of one another
        many = list(ms)
        for j, k in enumerate(b.CASES):
            many += [dict(m, record_id="%s%d" % (m["record_id"], j)) for m in b.add(raw, k)["measurements"] if m["record_id"] not in ids]
        tries["16 competing figures for every figure"] = many
        for k in b.CASES:       # one wrong-period figure in the whole data set, at each boundary in turn
            extra = [m for m in b.add(raw, k)["measurements"] if m["record_id"] not in ids]
            for q in "SK":
                for w in range(1, 6):
                    one = [m for m in extra if "%s_dev00_%d" % (q, w) in m["record_id"]]
                    if one:
                        tries["one competing figure %s %s %d" % (k, q, w)] = one + ms
        for name, new in tries.items():
            key = "16 competing figures" if name.startswith("16") else "one competing figure"
            now, log = b.boundaries(b.prep, dict(raw, measurements=new), vintage)
            out = {x["record_id"] for x in log if x["file"] == "measurements.csv" and x["decision"] == "exclude"}
            got[key + ": compared"] += 1
            got[key + ": differences"] += now != clean or b.h1(cap, now) != base or out != {m["record_id"] for m in new} - ids
for k, v in sorted(got.items()):
    print("  %s: %d" % (k, v))
