"""Reference implementation of Q1, written from the text of the specification only.

Direct route: for every g on the grid the full design matrix is built and the
least-squares problem is solved by QR. No shortcut formulas.
"""
import numpy as np
from scipy import stats

THRESHOLD = 0.105
STEP = 0.005
GRID = np.arange(-600, 601) / 200.0          # -3 ... 3 in steps of 0.005
MIN_MODELS, MIN_RESIDUAL_DF, MIN_DEVELOPERS = 6, 2, 3
RULE_MODELS, RULE_SPAN = 3, 0.75


def _prepare(rows, with_rule):
    """Indices of the rows used: study window, then the version rule."""
    keep = [i for i, (t, _, _) in enumerate(rows) if 0 < t <= 5]
    if with_rule:
        dates = {}
        for i in keep:
            dates.setdefault(rows[i][2], []).append(rows[i][0])
        good = {v for v, ts in dates.items()
                if len(ts) >= RULE_MODELS and max(ts) - min(ts) >= RULE_SPAN}
        keep = [i for i in keep if rows[i][2] in good]
    return keep


def _arrays(rows, keep):
    t = np.array([rows[i][0] for i in keep], dtype=float)
    y = np.array([rows[i][1] for i in keep], dtype=float)
    v = np.array([rows[i][2] for i in keep], dtype=object)
    return t, y, v


def _distinct_dates(t, v):
    return {name: len(set(t[v == name])) for name in sorted(set(v))}


def _passes_design(t, v):
    """The gate conditions that do not depend on the figures."""
    nd = _distinct_dates(t, v)
    df = len(t) - len(nd) - sum(k >= 2 for k in nd.values()) - 1
    return (len(t) >= MIN_MODELS and df >= MIN_RESIDUAL_DF
            and any(k >= 3 for k in nd.values()))


def _speeds(data):
    """Average speed per version: pooled ratio of sums over the developers.

    None where nobody has two distinct dates on the version (speed undefined).
    """
    num, den = {}, {}
    for t, y, v in data.values():
        for name, k in _distinct_dates(t, v).items():
            num.setdefault(name, 0.0)
            den.setdefault(name, 0.0)
            if k < 2:
                continue
            m = v == name
            dt = t[m] - t[m].mean()
            num[name] += float(np.sum(dt * (y[m] - y[m].mean())))
            den[name] += float(np.sum(dt * dt))
    return {n: (num[n] / den[n] if den[n] > 0 else None) for n in sorted(num)}


def _design(t, v):
    """Design matrices for all g (grid, rows, columns) and the scale columns.

    Each scale column is divided by its largest absolute value (positive, so
    neither the fit nor the sign of a scale changes).
    """
    tau = t - 2.5
    zero = GRID == 0
    curve = np.expm1(np.outer(GRID, tau)) / np.where(zero, 1.0, GRID)[:, None]
    curve[zero] = tau                        # the limit at g = 0
    columns, scale_columns = [], []
    for name, nd in _distinct_dates(t, v).items():
        on = (v == name).astype(float)
        columns.append(np.broadcast_to(on, curve.shape))
        if nd >= 2:
            c = curve * on
            scale_columns.append(len(columns))
            columns.append(c / np.abs(c).max(axis=1, keepdims=True))
    return np.stack(columns, axis=2), scale_columns


def _fit(t, y, v, speeds):
    """Returns (refined g, at edge of grid, all scales positive)."""
    # An undefined speed belongs to an intercept-only version: no effect on g.
    z = y / np.array([speeds[n] if speeds[n] is not None else 1.0 for n in v])
    x, scale_columns = _design(t, v)
    q, r = np.linalg.qr(x)
    qtz = z @ q
    residual = z - (q @ qtz[:, :, None])[:, :, 0]
    rss = np.sum(residual ** 2, axis=1)
    k = int(np.argmin(rss))
    beta = np.linalg.solve(r[k], qtz[k])
    positive = bool(np.all(beta[scale_columns] > 0))
    if k in (0, len(GRID) - 1):
        return float(GRID[k]), True, positive
    left, mid, right = rss[k - 1], rss[k], rss[k + 1]
    bend = left - 2 * mid + right
    shift = 0.5 * STEP * (left - right) / bend if bend > 0 else 0.0
    return float(GRID[k] + shift), False, positive


def _bad(speeds):
    return any(b is not None and not b > 0 for b in speeds.values())


def run(models, with_rule=True):
    """The whole procedure. g is None for a developer that does not qualify."""
    g = {d: None for d in models}
    data = {}
    for d, rows in models.items():
        t, y, v = _arrays(rows, _prepare(rows, with_rule))
        if _passes_design(t, v):
            data[d] = (t, y, v)
    speeds = _speeds(data)
    result = dict(outcome="not identifiable", estimate=None, lo=None, hi=None,
                  g=g, speeds=speeds)
    if _bad(speeds):
        return result
    for d, (t, y, v) in data.items():
        value, edge, positive = _fit(t, y, v, speeds)
        if not edge and positive:
            g[d] = value
    values = np.array([x for x in g.values() if x is not None])
    n = len(values)
    if n < MIN_DEVELOPERS:
        return result
    mean = float(values.mean())
    half = float(stats.t.ppf(0.975, n - 1) * values.std(ddof=1) / np.sqrt(n))
    lo, hi = mean - half, mean + half
    outcome = ("supported" if lo > THRESHOLD else
               "contradicted" if hi < THRESHOLD else "inconclusive")
    result.update(outcome=outcome, estimate=mean, lo=lo, hi=hi)
    return result


def target(models, truth, developers):
    """Mean g of the same calculation on the true values (version rule on).

    Speeds use every developer that passes the figure-independent conditions,
    also those not in `developers`. Edge of grid: the grid value itself.
    NaN if a true speed is not positive or `developers` is empty.
    """
    data = {}
    for d, rows in models.items():
        true_rows = truth[d]
        if len(true_rows) != len(rows) or any(
                a[0] != b[0] or a[2] != b[2] for a, b in zip(rows, true_rows)):
            raise ValueError("truth is not aligned with models")
        t, y, v = _arrays(true_rows, _prepare(rows, True))
        if _passes_design(t, v):
            data[d] = (t, y, v)
    developers = list(developers)
    if any(d not in data for d in developers):
        raise ValueError("a listed developer fails the figure-independent gate")
    speeds = _speeds(data)
    if _bad(speeds) or not developers:
        return float("nan")
    return float(np.mean([_fit(*data[d], speeds)[0] for d in developers]))


def _self_test():
    import time
    rng = np.random.default_rng(1)
    cuts = [("A", 0.0, 1.7, 1.0, 0.0), ("B", 1.7, 3.4, 2.5, 4.0),
            ("C", 3.4, 5.0, 0.6, -3.0)]             # version, from, to, scale, offset

    def make(gs, noise):
        out = {}
        for j, g in enumerate(gs):
            rows = []
            for name, a, b, scale, offset in cuts:
                ts = np.linspace(a + 0.05, b - 0.05, 5) + rng.uniform(-.04, .04, 5)
                for t in ts:
                    tau = t - 2.5
                    f = tau if g == 0 else np.expm1(g * tau) / g
                    y = offset + scale * (1 + 0.1 * j + (1 + 0.05 * j) * f)
                    rows.append((float(t), float(y + noise * rng.normal()), name))
            out[f"d{j}"] = rows
        return out

    def change(ms, name, k, c):
        return {d: [(t, k * y + c if v == name else y, v) for t, y, v in r]
                for d, r in ms.items()}

    # 1. exact growth: every known g comes back, negative and zero included
    gs = [-0.4, 0.0, 0.1, 0.1525, 0.3, 0.8]
    exact = make(gs, 0.0)
    r = run(exact)
    for j, g in enumerate(gs):
        assert abs(r["g"][f"d{j}"] - g) < 1e-4, (g, r["g"])
    assert abs(target(exact, exact, exact) - np.mean(gs)) < 1e-4
    # speeds agree with an independent regression with one intercept per developer
    for name, *_ in cuts:
        rows = [(j, t, y) for j, d in enumerate(exact)
                for t, y, v in exact[d] if v == name]
        x = np.zeros((len(rows), len(gs) + 1))
        for i, (j, t, _) in enumerate(rows):
            x[i, j], x[i, -1] = 1, t
        slope = np.linalg.lstsq(x, np.array([w[2] for w in rows]), rcond=None)[0][-1]
        assert abs(slope - r["speeds"][name]) < 1e-9

    # 2. scaling and shifting a version changes nothing, on noisy data
    noisy = make(np.linspace(0.1, 0.4, 20), 0.03)
    a, b = run(noisy), run(change(noisy, "B", 7.0, -11.0))
    assert a["outcome"] == b["outcome"] != "not identifiable"
    for key in ("estimate", "lo", "hi"):
        assert abs(a[key] - b[key]) < 1e-9
    assert abs(b["speeds"]["B"] / a["speeds"]["B"] - 7) < 1e-9
    tb = target(change(noisy, "B", 7.0, -11.0), change(noisy, "B", 7.0, -11.0), noisy)
    assert abs(target(noisy, noisy, noisy) - tb) < 1e-9

    # 3. refined g and scales against a separate lstsq calculation
    d = "d3"
    t, y, v = _arrays(noisy[d], _prepare(noisy[d], True))
    z = y / np.array([a["speeds"][n] for n in v])

    def rss(g):
        f = t - 2.5 if g == 0 else np.expm1(g * (t - 2.5)) / g
        x = np.column_stack([c for n in "ABC" for c in ((v == n) * 1.0, (v == n) * f)])
        e = z - x @ np.linalg.lstsq(x, z, rcond=None)[0]
        return e @ e
    vals = np.array([rss(g) for g in GRID])
    k = int(vals.argmin())
    p = np.polyfit([-1, 0, 1], vals[k - 1:k + 2], 2)
    assert abs(GRID[k] - STEP * p[1] / (2 * p[0]) - a["g"][d]) < 1e-8

    # 4. decisions and gate
    assert run(make([0.3, 0.31, 0.32, 0.33], 0))["outcome"] == "supported"
    assert run(make([0.0, 0.01, 0.02, 0.03], 0))["outcome"] == "contradicted"
    assert run(make([-0.3, 0.1, 0.5], 0))["outcome"] == "inconclusive"
    assert run(make([0.3, 0.3], 0))["outcome"] == "not identifiable"
    falling = run(change(exact, "C", -1.0, 0.0))
    assert falling["outcome"] == "not identifiable" and falling["speeds"]["C"] < 0
    # one developer with a falling version fails the gate, the others stay
    one = dict(noisy)
    one["d0"] = change({"d0": noisy["d0"]}, "C", -1.0, 0.0)["d0"]
    s = run(one)
    assert s["g"]["d0"] is None and s["g"]["d1"] is not None
    # curvature beyond the grid
    steep = run({**exact, "x": make([4.0], 0)["d0"]})
    assert steep["g"]["x"] is None

    # 5. version rule: a short version and rows outside the window are dropped
    extra = {d: rows + [(5.0 - 0.01 * i, 50.0 * i, "S") for i in range(3)]
             + [(0.0, 99.0, "A"), (5.1, 99.0, "C")] for d, rows in noisy.items()}
    e = run(extra)
    assert "S" not in e["speeds"] and e["estimate"] == a["estimate"]
    assert "S" in run(extra, with_rule=False)["speeds"]
    # without the rule, a version with one release date does not move g
    single = {d: rows + [(4.9, 5.0, "S"), (4.9, 7.0, "S")] for d, rows in noisy.items()}
    w = run(single, with_rule=False)
    assert w["speeds"]["S"] is None and abs(w["estimate"] - a["estimate"]) < 1e-8

    start = time.perf_counter()
    for _ in range(5):
        run(noisy)
    print("all checks pass; run() with 20 developers x 15 models: "
          f"{(time.perf_counter() - start) / 5:.3f} s")


if __name__ == "__main__":
    _self_test()
