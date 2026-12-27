"""Applies the two rules of Q1_LINK_PLAN.md ("helps enough") to dev_q1_link.json."""
import json
from pathlib import Path

rows = json.loads((Path(__file__).resolve().parent / "dev_q1_link.json").read_text(encoding="utf-8"))["rows"]
NAMES = ("false supported", "false contradicted", "lower bound above target", "upper bound below target")


def share(r, method, key):
    return 100 * r["counts"][method][key] / r["cell"][-1]


def pick(**want):
    keys = ("noise", "devs", "gap", "m", "span", "broken", "shocks", "lam", "runs")
    return [r for r in rows if all(dict(zip(keys, r["cell"]))[k] in (v if isinstance(v, tuple) else (v,)) for k, v in want.items())]


LAMS = (0.0, 0.3, 0.9, 1.2)
for r in rows:                               # a difference of equal shares must not print as -0.0
    assert all(c["right"] <= c["supported"] + c["contradicted"] for c in r["counts"].values())
print("Rule 1: right decisions, mean over four lambda; 10 developers")
for noise in ("today", "precise"):
    for gap in ("2–3", "1–2", "0.5–1"):
        for m, span, broken in ((8, "recent", 0), (8, "wide", 0), (14, "recent", 0), (14, "wide", 0), (30, "wide", 0), (14, "wide", .1), (14, "wide", .2)):
            rs = pick(noise=noise, devs=10, gap=gap, m=m, span=span, broken=broken, shocks=False, lam=LAMS)
            assert len(rs) == 4
            print("  %-8s every %-6s %2d %-6s off by %2.0f%%: " % (noise, gap, m, span, 100 * broken) + "; ".join(
                "%s %.1f%% right, %.1f%% wrong (%s)" % (k, sum(share(r, k, "right") for r in rs) / 4,
                abs(sum(share(r, k, "supported") + share(r, k, "contradicted") - share(r, k, "right") for r in rs) / 4),
                "/".join("%.0f" % share(r, k, "right") for r in rs)) for k in ("registered", "L1", "L2")))
print("Rule 2: largest of the four rates, 14 or 30 shared models, wide, unbroken link, threshold")
for k in ("registered", "L1", "L2"):
    rs = pick(m=(14, 30), span="wide", broken=0.0, lam=(0.6701, 0.7044))
    all_ = sorted(((100 * b / r["cell"][-1], n, r["cell"][:7]) for r in rs for n, b in zip(NAMES, r["counts"][k]["bad"])), key=lambda x: -x[0])
    print("  %s: %d rows; above 3.5%%: %d of %d rates; highest %s" % (k, len(rs), sum(a[0] > 3.5 for a in all_), len(all_), all_[:4]))
print("Broken link at the threshold: false supported / false contradicted / the two misses")
for r in pick(broken=(.1, .2), lam=0.6701):
    print("  %s every %s, off by %.0f%%: " % (r["cell"][0], r["cell"][2], 100 * r["cell"][5]) + "; ".join(
        "%s %s" % (k, " / ".join("%.1f%%" % (100 * b / r["cell"][-1]) for b in r["counts"][k]["bad"])) for k in ("L1", "L2")))
import numpy as np  # noqa: E402
import dev_q1_link as d  # noqa: E402
old, new = np.log([5.4, 8.5, 56, 86, 94, 138, 289]), np.log([3.5, 3.6, 60, 101, 121, 214, 320])      # METR, see the results page
print("Scale on METR's seven models: %.2f; on the five newest: %.2f" % (d.tls(old, new)[1], d.tls(old[2:], new[2:])[1]))
print("No target:", {k: sum(r["counts"][k]["no_target"] for r in rows) for k in ("registered", "L1", "L2")})
