"""Every rate of dev_large_error.json against its limit, now with H1's false "supported" as a
share of the runs with an estimate too, as H1's lock grid counts it (GPT-6.2 check of the
fixes, T3). A recount of the stored numbers, not a new run.

    python 02-model/dev_metr/recount_rates.py > 02-model/dev_metr/recount_rates.log
"""
import json
import math
import sys
from pathlib import Path

import dev_large_error as d

sys.stdout.reconfigure(encoding="utf-8")
data = json.loads((Path(__file__).resolve().parent / "dev_large_error.json").read_text(encoding="utf-8"))
rates = {"Q1": [], "H1, all runs": [], "H1, runs with an estimate": []}
for name, x in data.items():
    n, est = sum(x[:4]), sum(x[:3])
    if name.startswith("Q1"):       # wrong supported, wrong contradicted; interval above, below its target
        rates["Q1"] += [(k, m, name) for k, m in zip(x[4:], (n, n, est, est))]
    else:                           # the last three numbers of an H1 cell are zeros that were never measured
        rates["H1, all runs"].append((x[4], n, name))
        rates["H1, runs with an estimate"].append((x[4], est, name))
for what, rs in rates.items():
    over = [r for r in rs if r[1] and r[0] > d.ps.pass_count(r[1])]
    k, m, name = max((r for r in rs if r[1]), key=lambda r: r[0] / r[1])
    print("%s: %d rates, %d over the limit; highest %d of %d = %.3f%% (its limit %.3f%%; %s)" % (
        what, len(rs), len(over), k, m, 100 * k / m, 100 * d.ps.pass_count(m) / m, name))
    for k, m, name in over:
        print("    over: %.3f%%, limit %.3f%%: %s" % (100 * k / m, 100 * d.ps.pass_count(m) / m, name))
print("all: %d rates" % sum(map(len, rates.values())))
print("H1 cells without any run with an estimate: %d" % sum(not r[1] for r in rates["H1, runs with an estimate"]))
print("mean of the skewed error: the figure lies %.2f below the truth in ln C (a factor of %.1f)" % (
    math.sqrt(2 / math.pi) * (d.UP - d.LOW), math.exp(math.sqrt(2 / math.pi) * (d.UP - d.LOW))))
