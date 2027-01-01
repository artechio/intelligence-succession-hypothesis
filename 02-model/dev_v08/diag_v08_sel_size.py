"""v0.8 development diagnostic (POST HOC; development seed 20300501). Size of the
selective-attribution error in points of S, per unit of strength (v0.7 strength
= 1), pooled and after removing developer and boundary means (what the
fixed-effects regression sees), in the HO-1 data-generating process
(industry shocks, developer shocks 0.2) at lambda 0.671. Run from the
repository root."""
import sys; sys.path.insert(0, "02-model"); sys.stdout.reconfigure(encoding="utf-8")
import numpy as np, power_simulation as ps
rng = np.random.default_rng(20300501)
sim = ps.simulate(rng, 20000, 0.671, {"variant": "industry shocks", "idio": 0.2}, groups=1000)
g = np.stack([ps.boundary(sim["ln_c"], b) - ps.boundary(sim["ln_c"], b - 1) for b in range(2, ps.YEARS + 1)], 1)
e = 0.05 * (g - ps.R0) / 0.3                     # error at strength 1, boundaries 2..5 (as in measure())
ew = e - e.mean(1, keepdims=True); ew = ew - ew.mean(0, keepdims=True)
s = 1 - np.exp(-sim["z"]); t = sim["t"]
idx = [int(np.argmin(abs(t - b))) for b in range(ps.YEARS + 1)]
ds = np.diff(s[:, idx], axis=1)[:, 1:]
dsw = ds - ds.mean(1, keepdims=True); dsw = dsw - dsw.mean(0, keepdims=True)
print("per unit of strength, in points of S: pooled sd %.2f, mean %.2f; within developer and boundary sd %.2f"
      % (100 * e.std(), 100 * e.mean(), 100 * ew.std()))
print("true yearly change in S, within developer and boundary: sd %.2f points" % (100 * dsw.std()))
print("'very precise' sampling SE of S: %.2f points; 'today': %.2f points" % (100 * ps.NOISE["very precise"][1], 100 * ps.NOISE["today"][1]))
for m in (0.02, 0.05, 0.1, 0.25, 1.0):
    print("strength x%g: within sd %.2f points of S" % (m, 100 * m * ew.std()))
