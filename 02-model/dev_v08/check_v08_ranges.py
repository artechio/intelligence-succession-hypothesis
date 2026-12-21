"""v0.8 structure check of the simulator options at the ends of the ranges
allowed in HELDOUT_BRIEF_v0.8.md (development seed 20300701). Checks only that
runs complete and reports structure (releases per developer, releases cut off
before year 5, suite versions, share of S figures missing, share of models not
designated). No error rate is computed. Run from the repository root."""
import sys; sys.path.insert(0, "02-model"); sys.stdout.reconfigure(encoding="utf-8")
import numpy as np, power_simulation as ps
CASES = [
    {"release_timing": 0.0}, {"release_timing": 2.0}, {"release_timing": 2.0, "variant": "industry shocks", "idio": 0.5},
    {"turnover": "scale", "gap": (0.25, 0.25), "scale": (0.3, 2.0)}, {"turnover": "offset", "gap": (0.25, 0.3)},
    {"designation_miss": 0.5}, {"designation_low": 0.5, "turnover": "scale", "gap": (0.25, 0.5)},
    {"s_mult": 4.0, "s_ar": 0.9}, {"s_ar": -0.9}, {"s_missing": 0.5, "s_missing_slow": 0.8},
    {"k_sigma": 1.0, "k_sigma": 0.0}, {"rho_zk": 0.9, "rho_zk_year": -0.9, "idio": 0.5},
    {"variant": "heterogeneous", "idio": 0.5}, {"variant": "smooth", "release_timing": 2.0, "turnover": "scale", "gap": (0.25, 0.25)},
]
for i, sc in enumerate(CASES):
    rng = np.random.default_rng(20300701 + i)
    sim = ps.simulate(rng, 200, 0.7, sc, groups=10)
    obs = ps.measure(rng, sim, 0.3, 0.07, sc)
    last = np.where(sim["valid"], sim["rel"], 0).max(1)
    cut = float(np.mean(sim["valid"][:, -1]))             # last slot still inside the period
    r = ps.run(10, 0.7, "today", 40, sc, seed=20300701 + i)
    print(sc, "| releases/dev %.1f | share of devs whose last slot is within 5 years %.3f | versions max %d"
          " | S missing %.3f | not designated %.3f | ran: H1 %s Q1 %s" % (
          sim["valid"].sum(1).mean(), cut, sim["seg"].max() + 1, float(np.isnan(obs["s_obs"][:, 1:]).mean()),
          1 - obs["frontier"][sim["valid"]].mean(), sum(r["h1"].values()), sum(r["q1"].values())))
