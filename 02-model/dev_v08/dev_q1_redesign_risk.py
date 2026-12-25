"""How likely is a new Q1 grid to fail for each design? Rough, from the counts of
the screening and the confirmation together; the critic's new rows are not known
and not included. Each rate's posterior (flat prior) predicts its count in a row
of 30,000, against the limit of 835; rates and sides are treated as independent.
Rare-gate rows have few gate-passing runs here, so their part is given apart, also
with the registered fit's full-size rate (v0.8.2) plus the paired difference seen here.

    python 02-model/dev_v08/dev_q1_redesign_risk.py
"""
import json
import re
import sys
from pathlib import Path

import numpy as np
sys.dont_write_bytecode = True
H = Path(__file__).resolve().parent
D = [json.loads((H / ("dev_q1_redesign_%s.json" % x)).read_text(encoding="utf-8")) for x in ("screen", "confirm")]
RARE = ("Q1-15", "Q1-24", "HO7-4", "HO7-6")
HARD = tuple("S%d" % i for i in range(1, 13))
rng = np.random.default_rng(1)
old = {}
for line in (H.parent / "lock_q1_v082_results.md").read_text(encoding="utf-8").splitlines():
    if line.startswith("| ") and line.split("|")[1].strip() in RARE:
        old[line.split("|")[1].strip()] = [int(a) / int(b) for a, b in re.findall(r"(\d+) / (\d+) =", line)][-2:]


def both(row, d, L):
    k, n = np.zeros(4), np.zeros(4)
    for t in D:
        if row in t:
            z = t[row]
            k += z["cnt"][d][L][:4]
            n += [z["n"], z["n"], z["ident"][d], z["ident"][d]]
    return k, n


if __name__ == "__main__":
    for d, L, name in (("R", 0, "R 95%"), ("P", 0, "P 95%"), ("B", 0, "B 95%"), ("P", 1, "P 96%"), ("P", 2, "P 97%")):
        ok, risky = 1.0, []
        for row in D[0]:
            if row in RARE or (row in HARD and d == "R"):      # the registered fit is not proposed; its hard rows fail anyway
                continue
            k, n = both(row, d, L)
            for j in range(4):
                p = rng.beta(k[j] + 1, n[j] - k[j] + 1, 200000)
                q = (rng.binomial(30000, p) <= 835).mean()
                ok *= q
                if q < 0.97:
                    risky.append("%s %.2f%% (%.0f%% to fail)" % (row, 100 * k[j] / n[j], 100 - 100 * q))
        rare, alt, txt = 1.0, 1.0, []
        for row in RARE:
            k, n = both(row, d, L)
            kr, nr = both(row, "R", 0)
            for j in (2, 3):
                rare *= (rng.binomial(30000, rng.beta(k[j] + 1, n[j] - k[j] + 1, 200000)) <= 835).mean()
                p = max(0, old[row][j - 2] + k[j] / n[j] - kr[j] / nr[j])
                alt *= (rng.binomial(30000, p, 200000) <= 835).mean()
                txt.append("%.2f/%.2f" % (100 * k[j] / n[j], 100 * p))
        print("%s: the other rows, with the 12 hard ones, all pass %.0f%%; the 4 rare rows: %.0f%% from these counts alone, %.0f%% using v0.8.2 plus the paired difference" % (d + name[1:], 100 * ok, 100 * rare, 100 * alt))
        print("    single rates with more than 3%% risk: %s\n    rare rows, %% (counts alone / with v0.8.2): %s" % (", ".join(risky) or "none", " ".join(txt)))
