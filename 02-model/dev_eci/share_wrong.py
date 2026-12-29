"""Of the answers that were the same at both tested ends of the bend: what share was wrong?
From the stored counts of dev_eci_q1.json; no new runs (critic's review of 2026-12-29, W2).
Post hoc. Rows at the threshold are left out: there about half are wrong by construction."""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import dev_eci_q1 as E  # noqa: E402

data, total, few = json.loads((HERE / "dev_eci_q1.json").read_text(encoding="utf-8"))["q1"], [], 0
for i, r in enumerate(E.rows()):
    if r[0] != "B" or r[4][1] == E.LINE:
        continue
    n, zs = data[str(i)]
    for d, z in zip(r[6], zs):
        k, bad = z[9] + z[10], z[11] + z[12]
        few += k < 50
        if k >= 50:
            total.append((bad / k, bad, k, "%s, g %.2f, bend %+.2f" % (r[1], r[4][1], d)))
total.sort(reverse=True)
print("cells with at least 50 such answers: %d; with fewer: %d" % (len(total), few))
print("wrong among them, all together: %d of %d (%.2f%%)" % (sum(x[1] for x in total), sum(x[2] for x in total),
                                                          100 * sum(x[1] for x in total) / sum(x[2] for x in total)))
for x in total[:3]:
    print("highest: %.2f%% (%d of %d) %s" % (100 * x[0], *x[1:]))
