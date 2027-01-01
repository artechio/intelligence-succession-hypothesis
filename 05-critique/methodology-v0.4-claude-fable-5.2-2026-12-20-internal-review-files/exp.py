"""Reviewer's scratch experiments (not part of the repository)."""
import math, sys, types
from pathlib import Path
import numpy as np
from scipy import stats

REPO = Path(sys.argv[1])
SRC = (REPO / "02-model" / "power_simulation.py").read_text(encoding="utf-8")


def load(src, name):
    m = types.ModuleType(name)
    m.__file__ = str(REPO / "02-model" / "power_simulation.py")
    exec(compile(src, name, "exec"), m.__dict__)
    return m


ps = load(SRC, "ps")
# variant of the simulation with developer-specific yearly shocks to progress (sd IDIO in ln r)
SRC2 = SRC.replace("shock_r = np.zeros((n, YEARS))", "shock_r = IDIO * rng.normal(0, 1, (n, YEARS))")
assert SRC2 != SRC
ps2 = load(SRC2, "ps2")
ps2.IDIO = 0.15


def h1(mod, sim, obs, rows):
    """Copy of analyse_h1 that also returns why a run is not identifiable, R and the interval."""
    np_ = np
    YEARS, S_CAP = mod.YEARS, mod.S_CAP
    rel, meas, fr = sim["rel"][rows], obs["measured"][rows], obs["frontier"][rows]
    s_obs, k_obs = obs["s_obs"][rows], obs["k_obs"][rows]
    sig = obs["sigma_s"]
    recs = []
    for w in range(1, YEARS):
        m = fr & (rel >= w) & (rel < w + 1)
        r = mod.window_slopes(rel, meas, m)
        s0, s1 = s_obs[:, w], s_obs[:, w + 1]
        cap_ok = (s0 <= S_CAP) & (s1 <= S_CAP)
        dz = np.log(1 / (1 - s1)) - np.log(1 / (1 - s0))
        v0, v1 = (sig / (1 - s0)) ** 2, (sig / (1 - s1)) ** 2
        for d in range(len(rows)):
            if not np.isnan(r[d]) and cap_ok[d]:
                recs.append((d, r[d], dz[d], k_obs[d, w + 1] - k_obs[d, w], v0[d], v1[d], w))
    if not recs:
        return "not identifiable", None, "gate", None, None
    arr = np.array(recs)
    devs, counts = np.unique(arr[:, 0], return_counts=True)
    qual = devs[counts >= 3]
    if len(qual) < 2:
        return "not identifiable", None, "gate", None, None
    arr = arr[np.isin(arr[:, 0], qual)]
    g, y, dz, dk, v0, v1, wi = (arr[:, i] for i in range(7))
    n = len(y)
    dummies = (g[:, None] == qual[None, :]).astype(float)
    wins = np.unique(wi)
    dummies = np.column_stack([dummies, (wi[:, None] == wins[None, 1:]).astype(float)])
    Mz = np.column_stack([dk, dummies])
    pz = Mz.shape[1]
    if n - pz < 1 or np.linalg.matrix_rank(Mz) < pz:
        return "not identifiable", None, "df/rank", None, None
    res_z = dz - Mz @ np.linalg.lstsq(Mz, dz, rcond=None)[0]
    var_z = res_z @ res_z / (n - pz)
    omega = np.diag(v0 + v1)
    for i in range(n):
        for j in range(n):
            if g[i] == g[j] and wi[j] == wi[i] + 1:
                omega[i, j] = omega[j, i] = -v1[i]
    annih = np.eye(n) - Mz @ np.linalg.pinv(Mz)
    noise_var = np.trace(annih @ omega) / (n - pz)
    R = 1 - noise_var / var_z if var_z > 0 else -np.inf
    M = np.column_stack([dz, dk, dummies])
    p = M.shape[1]
    if n - p < 2 or np.linalg.matrix_rank(M) < p:
        return "not identifiable", None, "df/rank", R, (len(qual), n - p)
    beta, *_ = np.linalg.lstsq(M, y, rcond=None)
    resid = y - M @ beta
    cov = (resid @ resid / (n - p)) * np.linalg.inv(M.T @ M)
    est, se = beta[0], math.sqrt(cov[0, 0])
    if R < mod.REL_MIN:
        return "not identifiable", est, "reliability", R, (len(qual), n - p)
    tq = stats.t.ppf(0.975, n - p)
    lo, hi = est - tq * se, est + tq * se
    if lo > 0.5:
        return "supported", est, "", R, (len(qual), n - p)
    if hi < R * 0.5:
        return "contradicted", est, "", R, (len(qual), n - p)
    return "inconclusive", est, "", R, (len(qual), n - p)


def realised_A(sim, rows):
    tau = sim["t"][1:] - 2.5
    X = np.column_stack([np.ones_like(tau), tau, tau ** 2])
    co = np.linalg.lstsq(X, sim["ln_c"][rows, 1:].T, rcond=None)[0]
    return float(np.mean(2 * co[2] / co[1]))


def runx(mod, devs, lam, noise, reps, variant=None, seed_offset=0, se_mult=1.0, do_h1=True, do_q1=True):
    sigma_c, sigma_s = mod.NOISE[noise]
    rng = np.random.default_rng(mod.SEED + seed_offset)
    H, Q = [], []
    chunk = max(1, 4000 // devs)
    for start in range(0, reps, chunk):
        m = min(chunk, reps - start)
        sim = mod.simulate(rng, m * devs, lam, variant, groups=m)
        obs = mod.measure(rng, sim, sigma_c, sigma_s * se_mult, variant)   # true error
        obs["sigma_s"] = sigma_s                                            # reported standard error
        for k in range(m):
            rows = np.arange(k * devs, (k + 1) * devs)
            if do_h1:
                H.append(h1(mod, sim, obs, rows))
            if do_q1:
                o, e = mod.analyse_q1(sim, obs, rows)
                Q.append((o, e, realised_A(sim, rows)))
    return H, Q


def h1_summary(tag, H):
    n = len(H)
    c = lambda f: sum(1 for x in H if f(x))
    sup, con, inc = (c(lambda x, o=o: x[0] == o) for o in ("supported", "contradicted", "inconclusive"))
    ni = n - sup - con - inc
    why = {k: c(lambda x, k=k: x[2] == k) for k in ("gate", "df/rank", "reliability")}
    dec = sup + con + inc
    ests = [x[1] for x in H if x[0] != "not identifiable"]
    all_est = [x[1] for x in H if x[1] is not None]
    dfs = [x[4][1] for x in H if x[0] != "not identifiable"]
    print("%s | n=%d | sup %.1f con %.1f inc %.1f NI %.1f | NI by cause: gate %.1f, df/rank %.1f, reliability %.1f"
          " | of identifiable runs (%.1f%%): sup %.1f%% con %.1f%% | median est: all %.2f, identifiable %.2f | median df %s"
          % (tag, n, 100 * sup / n, 100 * con / n, 100 * inc / n, 100 * ni / n,
             100 * why["gate"] / n, 100 * why["df/rank"] / n, 100 * why["reliability"] / n,
             100 * dec / n, 100 * sup / dec if dec else float("nan"), 100 * con / dec if dec else float("nan"),
             np.median(all_est) if all_est else float("nan"), np.median(ests) if ests else float("nan"),
             np.median(dfs) if dfs else "-"), flush=True)


def q1_summary(tag, Q, truth):
    n = len(Q)
    sup = [x for x in Q if x[0] == "supported"]
    con = [x for x in Q if x[0] == "contradicted"]
    real = np.array([x[2] for x in Q])
    est = np.array([x[1] for x in Q if x[1] is not None])
    print("%s | n=%d | population A %.3f | sup %.1f con %.1f | realised A: mean %.3f sd %.3f | median estimate %.3f"
          " | supported while realised A < 0.105: %.1f%% of runs | contradicted while realised A >= 0.105: %.1f%% of runs"
          % (tag, n, truth, 100 * len(sup) / n, 100 * len(con) / n, real.mean(), real.std(), np.median(est),
             100 * sum(1 for x in sup if x[2] < 0.105) / n, 100 * sum(1 for x in con if x[2] >= 0.105) / n), flush=True)


which = sys.argv[2:]
LB, LQ = 0.7029541015625, 0.6650146484375001      # lam at the thresholds, from the committed run's stdout

if "E1" in which:
    print("## E1: what 'not identifiable' is made of; rates among identifiable runs (lam = 0.703, beta = 0.5)")
    for noise, devs, reps in (("precise", 2, 1000), ("very precise", 2, 1000), ("today", 10, 1000),
                              ("precise", 3, 5000), ("precise", 10, 5000), ("precise", 20, 5000),
                              ("very precise", 3, 5000), ("very precise", 6, 5000), ("very precise", 10, 5000),
                              ("very precise", 20, 5000)):
        H, _ = runx(ps, devs, LB, noise, reps, seed_offset=7, do_q1=False)
        h1_summary("main %s D=%d" % (noise, devs), H)
    lam_bs = ps.solve_lam(0.5, "beta", variant="industry shocks")
    H, _ = runx(ps, 10, lam_bs, "precise", 5000, variant="industry shocks", seed_offset=7, do_q1=False)
    h1_summary("industry shocks precise D=10 lam=%.3f" % lam_bs, H)
    H, _ = runx(ps, 10, 0.9, "precise", 5000, seed_offset=7, do_q1=False)
    h1_summary("main precise D=10 lam=0.9 (beta 0.72)", H)

if "E2" in which:
    print("## E2: Q1 at its threshold")
    for noise, devs in (("today", 10), ("today", 20), ("precise", 20)):
        _, Q = runx(ps, devs, LQ, noise, 5000, seed_offset=11, do_h1=False)
        q1_summary("main %s D=%d" % (noise, devs), Q, ps.true_estimands(LQ)[1])
    lam_qs = ps.solve_lam(0.105, "q1", variant="industry shocks")
    tr = ps.true_estimands(lam_qs, "industry shocks")[1]
    print("industry shocks: lam at A = 0.105 is %.3f (population A %.4f)" % (lam_qs, tr))
    for noise, devs in (("today", 3), ("today", 10), ("precise", 10), ("today", 20)):
        _, Q = runx(ps, devs, lam_qs, noise, 5000, variant="industry shocks", seed_offset=11, do_h1=False)
        q1_summary("industry shocks %s D=%d" % (noise, devs), Q, tr)
    for lam in (0.0, 0.3):
        tr0 = ps.true_estimands(lam, "industry shocks")[1]
        _, Q = runx(ps, 10, lam, "today", 5000, variant="industry shocks", seed_offset=11, do_h1=False)
        q1_summary("industry shocks today D=10 lam=%.1f" % lam, Q, tr0)

if "E3" in which:
    print("## E3: numbers quoted but not in power_results.md (true beta WITHOUT window fixed effects)")

    def beta_no_wfe(lam, variant=None, pop=ps.POP):
        rng = np.random.default_rng(1)
        groups = pop // 10 if variant == "industry shocks" else 1
        sim = ps.simulate(rng, pop, lam, variant, groups=groups)
        ys, dzs, dks, gs = [], [], [], []
        for w in range(1, ps.YEARS):
            s0, s1 = ps.boundary(sim["s"], w), ps.boundary(sim["s"], w + 1)
            ok = (s0 <= ps.S_CAP) & (s1 <= ps.S_CAP)
            ys.append(np.where(ok, ps.boundary(sim["ln_c"], w + 1) - ps.boundary(sim["ln_c"], w), np.nan))
            dzs.append(ps.boundary(sim["z"], w + 1) - ps.boundary(sim["z"], w))
            dks.append(ps.boundary(sim["ln_k"], w + 1) - ps.boundary(sim["ln_k"], w))
            gs.append(np.arange(pop))
        y, dz, dk, g = (np.concatenate(a) for a in (ys, dzs, dks, gs))
        keep = ~np.isnan(y)
        return ps.fe_coef(y[keep], np.column_stack([dz[keep], dk[keep]]), g[keep])[0]

    print("main, lam 0.3, no window FE: beta = %.3f (response quotes 0.35)" % beta_no_wfe(0.3))
    print("industry shocks, lam 0, no window FE: beta = %.3f (quoted 0.33)" % beta_no_wfe(0.0, "industry shocks"))
    lo, hi = 0.2, 1.6
    for _ in range(12):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if beta_no_wfe(mid) < 0.5 else (lo, mid)
    print("main, no window FE: beta = 0.5 at lam = %.3f (quoted 0.41)" % ((lo + hi) / 2))

if "E4" in which:
    print("## E4: true S error larger than the reported standard error (lam = 0.703, beta = 0.5)")
    for noise, devs, mult in (("precise", 10, 1.5), ("precise", 10, 2.0), ("very precise", 10, 2.0),
                              ("very precise", 20, 2.0), ("very precise", 20, 3.0)):
        H, _ = runx(ps, devs, LB, noise, 5000, seed_offset=7, se_mult=mult, do_q1=False)
        h1_summary("%s D=%d true error = %.1f x reported" % (noise, devs, mult), H)

if "E5" in which:
    print("## E5: selective attribution and developer-specific shocks to progress (sd 0.15 in ln r), lam = 0")
    b0 = ps2.true_estimands(0.0)[0]
    print("true beta with developer-specific shocks, lam 0: %.3f" % b0)
    for noise, devs in (("precise", 10), ("very precise", 10), ("very precise", 20)):
        H, _ = runx(ps2, devs, 0.0, noise, 2000, variant="selective", seed_offset=13, do_q1=False)
        h1_summary("selective + dev shocks %s D=%d" % (noise, devs), H)
        H, _ = runx(ps2, devs, 0.0, noise, 2000, variant=None, seed_offset=13, do_q1=False)
        h1_summary("dev shocks only      %s D=%d" % (noise, devs), H)
    lam_b2 = ps2.solve_lam(0.5, "beta")
    print("with developer-specific shocks beta = 0.5 at lam = %.3f" % lam_b2)
    for noise, devs in (("precise", 10), ("very precise", 20)):
        H, _ = runx(ps2, devs, lam_b2, noise, 5000, seed_offset=7, do_q1=False)
        h1_summary("dev shocks at threshold %s D=%d" % (noise, devs), H)

if "E9" in which:
    print("## E9: how often the linking rule links two versions that measure the same thing (true b = 1)")
    sys.path.insert(0, str(REPO / "03-data" / "scripts"))
    import prepare as prep
    rng = np.random.default_rng(5)
    for sigma in (0.3, 0.1):
        for n in (5, 10, 30):
            for span in (1, 2, 4, 8):
                ok = 0
                bs = []
                for _ in range(4000):
                    true = np.linspace(0, span * math.log(2), n)
                    x = true + rng.normal(0, sigma, n)
                    y = 0.2 + true + rng.normal(0, sigma, n)
                    if x.max() - x.min() < math.log(2):
                        continue
                    res, linked, why = prep.link_fit(x, y)
                    ok += linked
                    bs.append(res["b"])
                print("noise %.1f per measurement, %2d overlap models, true span %d doublings: linked %.0f%%, median b %.2f"
                      % (sigma, n, span, 100 * ok / 4000, np.median(bs)))
