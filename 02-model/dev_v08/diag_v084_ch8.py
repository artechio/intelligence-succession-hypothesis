"""Why held-out row CH-8 (Q1) fails. Post hoc, development seeds; changes no verdict.

Hypothesis, written before this ran: the simulated benchmark multiplies ln C by a
scale of its own in every suite version. The Q1 fit has a scale per version, but
least squares then weights a version by its scale squared. The registered target
is the same fit to the TRUE ln C, where every version has scale 1. When the true
path is not exactly of the Q1 form (industry shocks) the two weightings give a
different g, and the difference is shared by all developers, so the interval
between developers does not see it.

If so: (a) the misses stay when measurement noise is removed; (b) they fall to
about 2.5% or less when the target is the fit to scale x true ln C; (c) they fall
when every scale is 1; (d) they fall without industry shocks.

    python 02-model/dev_v08/diag_v084_ch8.py
"""
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import lock_heldout_v084 as G  # noqa: E402
import numpy as np  # noqa: E402

q1, ps, conf = G.q1, G.ps, G.conf
SEED, DEVS, STEP, BLOCKS = 20841225, 20, 200, 15
BASE = dict(G.TABLE[7][2])
LAM = {"industry shocks": 0.7044, None: 0.6701}
CASES = {
    "CH-8 as written": {},
    "no measurement noise": {"_noise": 1e-6},
    "every scale 1": {"scale": (1.0, 1.0)},
    "scale 0.85-1.15": {"scale": (0.85, 1.15)},
    "scale 0.7-1.3": {"scale": (0.7, 1.3)},
    "no industry shocks": {"variant": None},
    "no designation or timing options": {"designation_low": None, "release_timing": None},
}


def run(job):
    name, c = job
    sc = {k: v for k, v in dict(BASE, **CASES[name]).items() if v is not None}
    sig = sc.pop("_noise", ps.NOISE["precise"][0])
    q1.fast()
    rng = np.random.default_rng([SEED, list(CASES).index(name), c])
    sim = ps.simulate(rng, STEP * DEVS, LAM[sc.get("variant")], sc, groups=STEP)
    obs = ps.measure(rng, sim, sig, 0.015, sc)
    t = q1.h1.as_dates(sim["rel"])
    use = obs["frontier"] & (t > 0) & (t <= conf.T_END)
    scaled = np.take_along_axis(sim["seg_scale"], sim["seg"], axis=1) * sim["true_c_rel"]
    out = []
    for k in range(STEP):
        rows = np.arange(k * DEVS, (k + 1) * DEVS)
        q = conf.run_q1(q1.records(t, use, obs["measured"], sim["seg"], rows))
        if q["outcome"] == conf.NOT_ID:
            continue
        g = [q1.realised(t, use, y, sim["seg"], rows, q["units"]) for y in (sim["true_c_rel"], scaled)]
        out.append((q["lo"], q["hi"], q["estimate"], *g))
    return name, out


if __name__ == "__main__":
    got = {n: [] for n in CASES}
    with ProcessPoolExecutor(max_workers=12) as ex:
        for n, o in ex.map(run, [(n, c) for n in CASES for c in range(BLOCKS)]):
            got[n] += o
    print("target: g of the fit to the true ln C (registered) | to scale x true ln C (diagnostic)")
    print("%-34s %5s  %-29s %-29s %s" % ("case", "runs", "lower above / upper below", "lower above / upper below", "mean |registered - diagnostic target|, mean half-width"))
    for n, o in got.items():
        lo, hi, est, a, b = np.array(o).T
        print("%-34s %5d  %5.2f%% / %5.2f%%               %5.2f%% / %5.2f%%               %.4f, %.4f" % (
            n, len(lo), *(100 * x.mean() for x in (lo > a, hi < a, lo > b, hi < b)), np.abs(a - b).mean(), (hi - lo).mean() / 2))
