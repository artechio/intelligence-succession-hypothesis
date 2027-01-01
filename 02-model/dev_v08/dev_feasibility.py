"""How often would the study give an answer? Rules: FEASIBILITY_PLAN.md.

    python 02-model/dev_v08/dev_feasibility.py --check     # against the full calculation; prints no rate
    python 02-model/dev_v08/dev_feasibility.py             # writes dev_feasibility.json and the .md table
"""
import json
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE.parent))
import lock_q1_v09 as g9  # noqa: E402  (first: sets one thread per process)
import numpy as np  # noqa: E402

q1, h1, ps, conf = g9.q1, g9.h1, g9.ps, g9.conf
SEED, RUNS, WORKERS = 20271227, 1000, 6
LAMBDAS = (0.0, 0.3, 0.9, 1.2)
VERSIONS = (("one version", {}),) + tuple(
    ("new version every %s" % name, dict(turnover="scale", gap=gap, scale=(.7, 1.3)))
    for name, gap in (("2–3 years", (2, 3)), ("1–2 years", (1, 2)), ("0.5–1 year", (.5, 1))))
CELLS = [(noise, devs, v, lam, 0.0) for noise in ("today", "precise", "very precise") for devs in (5, 10, 20)
         for v in range(len(VERSIONS)) for lam in LAMBDAS]
CELLS += [("today", devs, v, lam, 0.5) for devs in (5, 10) for v in range(len(VERSIONS)) for lam in LAMBDAS]
H1_OUT, Q1_OUT = ("supported", "inconclusive", conf.NOT_ID), q1.OUTCOMES


def data(rng, m, cell):
    noise, devs, v, lam, miss = cell
    sc = dict(VERSIONS[v][1], **({"designation_miss": miss} if miss else {}))
    sim, obs, t, use = q1.draw(rng, m, devs, lam, noise, sc)
    return sim, obs, t, use, h1.check5(obs["s_obs"])


def cell_counts(i):
    """{"H1 outcome|Q1 outcome": runs} of one combination, and how many Q1 decisions are
    wrong: on the other side of the threshold than the realised g (section 2)."""
    g9.fast()
    conf.reliability = lambda recs, Mz: None          # descriptive only, and slow
    devs, out, wrong, rng = CELLS[i][1], {}, 0, np.random.default_rng([SEED, i])
    step = 4000 // devs                               # bounds the memory
    for start in range(0, RUNS, step):
        m = min(step, RUNS - start)
        sim, obs, t, use, s_obs = data(rng, m, CELLS[i])
        enough = q1.can_qualify(t, use, sim["seg"]).reshape(m, devs).sum(1) >= conf.MIN_DEVS
        for k in range(m):
            rows = np.arange(k * devs, (k + 1) * devs)
            a, b = conf.run_h1(*h1.records(t, sim, obs, s_obs, rows))[0]["outcome"], conf.NOT_ID
            if enough[k]:
                q = conf.run_q1(q1.records(t, use, obs["measured"], sim["seg"], rows))
                b = q["outcome"]
                if b in ("supported", "contradicted"):
                    g = g9.realised(t, use, sim["true_c_rel"], sim["seg"], rows, q["units"])
                    wrong += (g <= conf.SESOI_Q1) if b == "supported" else (g >= conf.SESOI_Q1)
            out["%s|%s" % (a, b)] = out.get("%s|%s" % (a, b), 0) + 1
    return i, (out, int(wrong))


def check(i):
    """Both outcomes against confirmatory.analyse on one set of records, without shortcuts."""
    devs = CELLS[i][1]
    sim, obs, t, use, s_obs = data(np.random.default_rng([1, i]), 3, CELLS[i])
    bad = 0
    for k in range(3):
        rows = np.arange(k * devs, (k + 1) * devs)
        cap = [dict(o, unit_id=o["developer_id"], model_id=str(n), release_date=str(n), ln_c_chain=0.0)
               for n, o in enumerate(q1.records(t, use, obs["measured"], sim["seg"], rows))]
        caph, bnd = h1.records(t, sim, obs, s_obs, rows)
        res = conf.analyse(cap, [dict(b, s_tag="I") for b in bnd], sensitivity=False)
        short = q1.can_qualify(t, use, sim["seg"])[rows].sum() >= conf.MIN_DEVS
        bad += (res["h1"]["outcome"] != conf.run_h1(caph, bnd)[0]["outcome"]
                or (not short and res["q1"]["outcome"] != conf.NOT_ID))
    return bad


def share(c, h=None, q=None):
    return 100 * sum(n for k, n in c.items() if (h is None or k.split("|")[0] in h) and (q is None or k.split("|")[1] in q)) / RUNS


def table(got):
    none, dec = ("inconclusive", conf.NOT_ID), ("supported", "contradicted")
    L = ["| Data | Developers | Benchmark | λ | H1 decides | H1 not identifiable | Q1 \"supported\" | Q1 \"contradicted\" | "
         "Wrong Q1 decisions | Q1 not identifiable | Neither decides | Neither, without S data |", "|" + "---|" * 12]
    for i, (noise, devs, v, lam, miss) in enumerate(CELLS):
        c, wrong = got[i]
        L.append("| %s%s | %d | %s | %.1f | %.1f%% | %.1f%% | %.1f%% | %.1f%% | %.1f%% | %.1f%% | %.1f%% | %.1f%% |" % (
            noise, ", half the models missing" if miss else "", devs, VERSIONS[v][0], lam, share(c, h=("supported",)),
            share(c, h=(conf.NOT_ID,)), share(c, q=("supported",)), share(c, q=("contradicted",)), 100 * wrong / RUNS, share(c, q=(conf.NOT_ID,)),
            share(c, none, none), 100 - share(c, q=dec)))
    return L


def main():
    with ProcessPoolExecutor(max_workers=WORKERS) as ex:
        if "--check" in sys.argv:
            bad = list(ex.map(check, range(len(CELLS))))
            print("%d combinations, %d runs, %d differences" % (len(bad), 3 * len(bad), sum(bad)))
            assert not sum(bad)
            return
        truth = list(ex.map(ps.true_estimands, LAMBDAS))
        got = dict(ex.map(cell_counts, range(len(CELLS))))
    assert all(sum(c.values()) == RUNS for c, _ in got.values())
    (HERE / "dev_feasibility.json").write_text(json.dumps(dict(seed=SEED, runs=RUNS, truth=dict(zip(map(str, LAMBDAS), truth)),
        cells=[dict(cell=CELLS[i], counts=got[i][0], wrong_q1=got[i][1]) for i in got]), indent=1, default=float), encoding="utf-8")
    text = ["# Output of dev_feasibility.py", "", "Generated; do not edit. Rules: [`FEASIBILITY_PLAN.md`](FEASIBILITY_PLAN.md). "
            "Seed %d, %d runs per row." % (SEED, RUNS), "",
            "True values: " + "; ".join("λ = %.1f: β = %.2f, mean g = %.3f" % (a, b[0], b[1]) for a, b in zip(LAMBDAS, truth)) + ".", ""]
    (HERE / "dev_feasibility_table.md").write_text("\n".join(text + table(got)) + "\n", encoding="utf-8")
    print("done")


if __name__ == "__main__":
    main()
