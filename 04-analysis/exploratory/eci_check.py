"""Exploratory: could the ECI replace METR's time horizon? Plan: ECI_CHECK_PLAN.md.
Prints no trend over time and no growth rate.

    python -I 04-analysis/exploratory/eci_check.py eci_scores.csv benchmark_results_1_1.yaml
"""
import csv
import hashlib
import sys
from collections import defaultdict
from datetime import date

import numpy as np
import yaml
from scipy import stats

SHA = ("5fbe0234de4145074489f2e4823dee65294bf0154bd82efa8d7f4ac5fc9de208",
       "aae31902b0519a4da73e16643915e5e8aca13cd3315c3aac893ce3d6dfe92ad9")
START, END = date(2025, 12, 27), date(2026, 12, 27)      # a release counts if START < date <= END
MATCH = {                                                # the same model in both files; names only were seen
    "claude_3_opus_inspect": "Claude 3 Opus", "claude_3_5_sonnet_20240620_inspect": "Claude 3.5 Sonnet",
    "claude_3_5_sonnet_20241022_inspect": "Claude 3.5 Sonnet (October 2024)", "claude_3_7_sonnet_inspect": "Claude 3.7 Sonnet",
    "claude_4_opus_inspect": "Claude Opus 4", "claude_4_1_opus_inspect": "Claude Opus 4.1",
    "claude_opus_4_5_inspect": "Claude Opus 4.5", "claude_opus_4_6_inspect": "Claude Opus 4.6",
    "gemini_3_pro": "Gemini 3 Pro", "gemini_3_1_pro": "Gemini 3.1 Pro", "gpt_4": "GPT-4 (Mar 2023)",
    "gpt_4_1106_inspect": "GPT-4 Turbo (Nov 2023)", "gpt_4_turbo_inspect": "GPT-4 Turbo (Apr 2024)",
    "gpt_4o_inspect": "GPT-4o (May 2024)", "gpt_5_2025_08_07_inspect": "GPT-5", "gpt_5_2": "GPT-5.2", "gpt_5_4": "GPT-5.4",
    "o1_preview": "o1-preview", "o1_inspect": "o1", "o3_inspect": "o3"}


def org_of_metr(key):
    return "Anthropic" if key.startswith("claude") else "Google DeepMind" if key.startswith("gemini") else "OpenAI"


def coverage(rows, name):
    """rows: (organisation, release date, value). Returns the frontier models of the 12 months, same form."""
    by = defaultdict(list)
    for o, d, v in rows:
        by[o].append((d, v))
    recent, good, front, spans = {}, [], [], {}
    for o, r in by.items():
        r.sort(key=lambda x: (x[0], -x[1]))
        best, rec = -np.inf, []
        for d, v in r:
            if v > best:
                best = v
                rec.append((d, v))
        n = sum(START < d <= END for d, _ in r)
        top = [(o, d, v) for d, v in rec if START < d <= END]
        f = [d for _, d, _ in top]
        if n:
            recent[o] = n, len(f)
            front += top
        if len(f) >= 3:
            spans[o] = (max(f) - min(f)).days / 365.25
        if len(f) >= 3 and (max(f) - min(f)).days >= 0.75 * 365.25:
            good.append(o)
    print("%s: %d models of %d organisations in the file" % (name, len(rows), len(by)))
    print("  A1: %d organisations with a model in the 12 months" % len(recent))
    print("      models / frontier models: " + "; ".join("%s %d/%d" % (o, *recent[o]) for o in sorted(recent, key=lambda o: (-recent[o][1], -recent[o][0], o))))
    print("  A2: %d organisations with 3 frontier models over 0.75 years: %s" % (len(good), ", ".join(sorted(good)) or "none"))
    print("      after the run: years between first and last, for those with 3 frontier models: "
          + ("; ".join("%s %.2f" % (o, spans[o]) for o in sorted(spans, key=lambda o: -spans[o])) or "none"))
    return set(front)


def fit(x, y, deg):
    X = np.column_stack([x ** i for i in range(deg + 1)])
    b, *_ = np.linalg.lstsq(X, y, rcond=None)
    e = y - X @ b
    df = len(y) - deg - 1
    se = np.sqrt(np.diag(np.linalg.inv(X.T @ X)) * (e @ e) / df)
    h = stats.t.ppf(.975, df) * se
    return b, h, 1 - (e @ e) / ((y - y.mean()) @ (y - y.mean()))


def main(eci_file, metr_file):
    for f, s in zip((eci_file, metr_file), SHA):
        assert hashlib.sha256(open(f, "rb").read()).hexdigest() == s, f
    eci = [r for r in csv.DictReader(open(eci_file, encoding="utf-8"))]
    metr = yaml.safe_load(open(metr_file, encoding="utf-8"))["results"]
    assert len({r["Model"] for r in eci}) == len(eci)
    bad = [r["Model"] for r in eci if not (r["eci"] and r["date"] and r["Organization"])]
    print("ECI rows without value, date or organisation:", bad or "none")
    eci = [r for r in eci if r["Model"] not in bad]
    val = {r["Model"]: float(r["eci"]) for r in eci}
    front = coverage([(r["Organization"], date.fromisoformat(r["date"]), val[r["Model"]]) for r in eci], "ECI")
    p50 = {k: float(v["metrics"]["p50_horizon_length"]["estimate"]) for k, v in metr.items()}
    rel = {k: date.fromisoformat(str(v["release_date"])) for k, v in metr.items()}
    coverage([(org_of_metr(k), rel[k], p50[k]) for k in metr], "METR")
    print("  models in the 12 months: " + ", ".join(sorted(k for k in rel if START < rel[k] <= END)))

    print("D: matched %d; METR models without the same model in the ECI: %s" % (len(MATCH), ", ".join(sorted(set(metr) - set(MATCH)))))
    dates = {r["Model"]: date.fromisoformat(r["date"]) for r in eci}
    print("   release dates that differ: ", [(k, m, (dates[m] - rel[k]).days) for k, m in MATCH.items() if dates[m] != rel[k]] or "none")
    k_used = None
    for name, ms in (("all matches", list(MATCH)), ("16 hours or less", [m for m in MATCH if p50[m] <= 960]),
                     ("after the run: without the match whose dates differ by 80 days", [m for m in MATCH if m != "gpt_4_1106_inspect"])):
        x, y = np.log2([p50[m] for m in ms]), np.array([val[MATCH[m]] for m in ms])
        b, h, r2 = fit(x, y, 1)
        q, hq, r2q = fit(x - x.mean(), y, 2)
        print("  %s: D1 n = %d, k = %.2f +/- %.2f ECI points per doubling, R2 = %.3f" % (name, len(ms), b[1], h[1], r2))
        print("     D2 squared term %.3f, 95%% interval %.3f to %.3f; R2 = %.3f; local slope at the shortest / longest horizon %.1f / %.1f"
              % (q[2], q[2] - hq[2], q[2] + hq[2], r2q, *(q[1] + 2 * q[2] * (v - x.mean()) for v in (x.min(), x.max()))))
        if name == "all matches":
            # added after the first run: what a bent scale would do to Q1, at the simulations' speed of one doubling in 5 months
            print("     a steady doubling every 5 months would look like g = %.2f a year on the ECI, 95%% interval %.2f to %.2f (Q1's threshold: 0.105)"
                  % tuple(2 * v / q[1] * 12 / 5 for v in (q[2], q[2] - hq[2], q[2] + hq[2])))
            k_used = b[1] if len(ms) >= 10 and r2 >= .8 else 5.0

    widths, blank = [], 0
    for r in eci:
        if (r["Organization"], date.fromisoformat(r["date"]), val[r["Model"]]) in front:
            if r["eci_ci_low"]:
                widths.append((float(r["eci_ci_high"]) - float(r["eci_ci_low"])) / 3.29)
            else:
                blank += 1
    w = np.array(widths)
    print("B: %d frontier models of the 12 months (%d without interval): median standard error %.2f ECI points" % (len(w), blank, np.median(w)))
    for n, k in (("k judged", k_used), ("k = 5", 5.0)):
        print("   %s (%.2f): as ln C median %.2f, middle half %.2f to %.2f" % (n, k, *(np.quantile(w, q) * np.log(2) / k for q in (.5, .25, .75))))


if __name__ == "__main__":
    main(*sys.argv[1:])
