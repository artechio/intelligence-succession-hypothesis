"""v0.6 development diagnostic (development seed only; not a lock run).

Why did Q1 under offset-only suite turnover (v0.5 lock row Q1-9) exceed the
limit, when per-version intercepts remove offsets exactly? Measures interval
coverage of the realised A and the mean standardised error, which need far
fewer runs than decided-run error rates.
Variants: noise on/off, frontier selection on/off, turnover none/offset/scale.
"""
import sys
from pathlib import Path
import numpy as np
from scipy import stats
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import power_simulation as ps

SEED = 20261220 + 9000

def run(lam, devs, noise, reps, sc, frontier=True, seed=SEED):
    rng = np.random.default_rng(seed)
    sigma_c, sigma_s = ps.NOISE[noise]
    cover = n = fs = fc = dec = 0
    zs = []
    chunk = max(1, 4000 // devs)
    for start in range(0, reps, chunk):
        m = min(chunk, reps - start)
        sim = ps.simulate(rng, m * devs, lam, sc, groups=m)
        obs = ps.measure(rng, sim, sigma_c, sigma_s, sc)
        if not frontier:
            obs["frontier"] = sim["valid"].copy()
        for k in range(m):
            rows = np.arange(k * devs, (k + 1) * devs)
            q = ps.analyse_q1(sim, obs, rows)
            if q["estimate"] is None:
                continue
            n += 1
            r = q["realised"]
            cover += q["lo"] <= r <= q["hi"]
            tq = stats.t.ppf(0.975, devs - 1)
            se = (q["hi"] - q["lo"]) / (2 * tq)
            zs.append((q["estimate"] - r) / se)
            d = q["outcome"] in ("supported", "contradicted")
            dec += d
            fs += q["outcome"] == "supported" and r < ps.SESOI_Q1
            fc += q["outcome"] == "contradicted" and r >= ps.SESOI_Q1
    zs = np.array(zs)
    return n, cover / n, zs.mean(), zs.std(), dec, fs, fc

if __name__ == "__main__":
    lam = 0.665
    reps = int(sys.argv[1]) if len(sys.argv) > 1 else 2000
    cases = [
        ("main, noise, frontier", {}, "today", True),
        ("offset, noise, frontier", {"turnover": "offset"}, "today", True),
        ("offset, NO noise, frontier", {"turnover": "offset"}, "zero", True),
        ("offset, noise, NO frontier", {"turnover": "offset"}, "today", False),
        ("main, noise, NO frontier", {}, "today", False),
        ("scale, noise, frontier", {"turnover": "scale"}, "today", True),
        ("scale, NO noise, frontier", {"turnover": "scale"}, "zero", True),
    ]
    ps.NOISE["zero"] = (1e-9, 0.07)
    for i, (name, sc, noise, fr) in enumerate(cases):
        n, cov, zm, zsd, dec, fs, fc = run(lam, 10, noise, reps, sc, fr, SEED + i)
        print("%-30s n=%5d cover=%.3f z-mean=%+.3f z-sd=%.3f decided=%d falseSup=%d falseCon=%d"
              % (name, n, cov, zm, zsd, dec, fs, fc), flush=True)
