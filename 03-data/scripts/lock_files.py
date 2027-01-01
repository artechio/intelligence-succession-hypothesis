"""Write the raw files that belong to the lock (pre-registration, sections 3.1, 4.2 and
5.2; steps in 00-preregistration/LOCK_DAY.md). It chooses nothing: names that are not
in the tables below stop it, and so does a value that is not a number.

    python 03-data/scripts/lock_files.py --lock 2027-01-05 --eci eci_scores.csv \\
        --eci-date 2027-01-04 --metr benchmark_results_1_1.yaml --dates 03-data/public_dates.csv --out 03-data

--eci:   Epoch's file (https://epoch.ai/data/eci_scores.csv), the last copy before L
--metr:  METR's data file for Time Horizon 1.1 (https://metr.org/assets/benchmark_results_1_1.yaml)
--dates: the first public day of each model, checked by hand before this program runs (section 5.2)

It needs PyYAML to read METR's file; the frozen analysis does not. It writes OUT/raw/:
study.json with the lock date, the two lists of developers, the models with both
measures for calibrate_secondary.py, the figures on Time Horizon 1.1 of the listed
developers as starting points (capability_before_L.csv; the pooled ones have a line
without a horizon, which is entered by hand, LOCK_DAY.md), copies of the three files, and the other raw files with their header only. It refuses to write into a raw folder that exists.
"""

import argparse
import csv
import json
import math
import shutil
from datetime import date
from pathlib import Path

TEMPLATES = Path(__file__).resolve().parents[1] / "templates"
ECI_URL = "https://epoch.ai/data/eci_scores.csv"
METR_URL = "https://metr.org/assets/benchmark_results_1_1.yaml"
MIN_DEVELOPERS = 3
SUITE = "Time Horizon 1.1"                    # the names of these versions in every raw file
POOLED_SUITE = "Time Horizon 1.1 and 2"

# METR's name -> the same model in Epoch's file; None if Epoch's file does not have it.
# Never the nearest variant. Fixed from the names alone (04-analysis/exploratory/eci_check.py).
PAIRS = {
    "claude_3_opus_inspect": "Claude 3 Opus", "claude_3_5_sonnet_20240620_inspect": "Claude 3.5 Sonnet",
    "claude_3_5_sonnet_20241022_inspect": "Claude 3.5 Sonnet (October 2024)", "claude_3_7_sonnet_inspect": "Claude 3.7 Sonnet",
    "claude_4_opus_inspect": "Claude Opus 4", "claude_4_1_opus_inspect": "Claude Opus 4.1",
    "claude_opus_4_5_inspect": "Claude Opus 4.5", "claude_opus_4_6_inspect": "Claude Opus 4.6",
    "gemini_3_pro": "Gemini 3 Pro",
    "gpt_4_turbo_inspect": "GPT-4 Turbo (Apr 2024)",
    "gpt_4o_inspect": "GPT-4o (May 2024)", "gpt_5_2025_08_07_inspect": "GPT-5", "gpt_5_2": "GPT-5.2", "gpt_5_4": "GPT-5.4",
    "o1_preview": "o1-preview", "o3_inspect": "o3",
    # Epoch's "GPT-4 Turbo (Nov 2023)" is the version of January 2024 by its own page (GPT-6.2, check of 2026-12-31, task 3)
    "gpt_4_1106_inspect": None,
    # the critic cannot tell whether both files mean the same version (GPT-6.2, check of the pairs, 2026-12-31, task 3):
    # OpenAI had two versions of o1 in December 2024, Google has two endpoints of Gemini 3.1 Pro
    "o1_inspect": None, "gemini_3_1_pro": None,
    # METR ran "GPT-4-32k-0314" (footnote of its post on Time Horizon 1.1); Epoch does not say which one (observer, 2026-12-31)
    "gpt_4": None,
    "claude_mythos_preview_early_inspect": None, "davinci_002": None, "gpt2": None, "gpt_3_5_turbo_instruct": None,
    "gpt_5_1_codex_max_inspect": None, "gpt_5_3_codex": None}

# models in METR's file that are not public (section 3.1, "What public means"): no figure of theirs counts
NOT_PUBLIC = {"claude_mythos_preview_early_inspect": "chosen partners only (https://www.anthropic.com/glasswing)"}

# figures that do not count because METR does not say which version of the model they belong to (section 3.1,
# "Early versions"); decided by the critic from METR's words, without figures: the report of 2026-06-26 (check of
# the dates, task 2) and the pooled horizon of the November update (check of the pairs, task 2).
# o1: removed as a starting point by the observer, "Approve all four", 2026-12-31. gemini_3_1_pro is not here: both of its
# endpoints were public under that name, so it keeps its place on METR's list (same decision)
VERSION_UNKNOWN = {"o1_inspect": "METR had a pre-deployment version and does not say which one this figure is from (observer, 2026-12-31)",
                   "gpt_5_6_sol": "METR had two versions and does not say which one it ran (GPT-6.2, two checks of 2026-12-31, for the figures of June and November)"}

# main results on Time Horizon 1.1 that METR published only in a text (section 3.1)
TEXT_FIGURES = [dict(key="gpt_5_6_sol", eci="GPT-5.6 Sol", minutes=11.3 * 60,
                     url="https://metr.org/blog/2026-06-26-gpt-5-6-sol/")]

# models with a pooled horizon on Time Horizon 1.1 and 2 (section 3.1): they count for the list of
# developers and as starting points, not for k. All 15 of METR's data file of Figure 10 (names and release dates).
POOLED_URL = "https://metr.org/blog/2026-11-20-q4-2026-capability-update/"
POOLED = {"gpt_4o_inspect": "2024-05-13", "o1_inspect": "2024-12-05", "gpt_5_2025_08_07_inspect": "2025-08-07", "claude_opus_4_5_inspect": "2025-11-24",
          "claude_opus_4_6_inspect": "2026-02-05", "gpt_5_4": "2026-03-05", "gpt_5_6_sol": "2026-07-09", "claude_opus_4_7": "2026-04-16", "gpt_5_5": "2026-04-23", "claude_opus_4_8": "2026-05-28", "claude_fable_5": "2026-06-09",
          "claude_opus_5": "2026-07-24", "claude_fable_5_1": "2026-09-01", "gpt_6_astra": "2026-09-03", "claude_opus_5_5": "2026-09-22"}

# Epoch's name of an organisation -> the developer it counts for: itself, or its parent (section 4.2).
# Every organisation with a model in the 12 months before L must be here (GPT-6.2 review of the final
# version, A5: an unknown one counted as a developer of its own). Names as in the copy of 2026-12-27.
ORGS = dict({n: n for n in (
    "Alibaba", "Amazon", "Anthropic", "ByteDance", "DeepSeek", "Google DeepMind", "Meta AI", "Microsoft", "MiniMax", "Mistral AI",
    "Moonshot", "Nvidia", "OpenAI", "Reflection", "Tencent", "Thinking Machines", "Z.ai (Zhipu AI)", "xAI")},
    **{"Google": "Google DeepMind", "Microsoft Research": "Microsoft"})


# columns of the list of public days. `file` is metr or epoch; `public_date` is the first public day
# (section 3.1), empty if the model is not public, or UNSETTLED if the sources do not settle it.
DATE_COLUMNS = ["file", "model", "publisher_date", "public_date", "source_url", "notes"]
UNSETTLED = "unsettled"


def slug(name):
    return "-".join("".join(c.lower() if c.isalnum() else " " for c in name).split())


def org_of_metr(key):
    for start, org in (("claude", "Anthropic"), ("gemini", "Google DeepMind"), ("gpt", "OpenAI"), ("o1", "OpenAI"),
                       ("o3", "OpenAI"), ("davinci", "OpenAI")):
        if key.startswith(start):
            return org
    raise SystemExit("no developer known for METR's model %s" % key)


def org_of_epoch(name):
    first = name.split(",")[0].strip()                 # a joint model counts for the first named (section 4.2)
    if first not in ORGS:
        raise SystemExit("no entry in ORGS for Epoch's organisation %s: a developer of its own, or part of another?" % first)
    return ORGS[first]


def number(text, what, positive=False):
    """A finite number, or stop (GPT-6.2 review of the final version, B1: NaN counted as a measurement)."""
    try:
        x = float(text)
    except (TypeError, ValueError):
        x = math.nan
    if not math.isfinite(x) or positive and x <= 0:
        raise SystemExit("%s is not a %snumber: %r" % (what, "positive " if positive else "", text))
    return x


def in_window(day, lock):
    """The 12 months before L: from the same day a year earlier up to the day before L."""
    try:
        start = lock.replace(year=lock.year - 1)
    except ValueError:                                 # 29 February
        start = date(lock.year - 1, 2, 28)
    return start <= day < lock


def read_dates(rows):
    out = {}
    for r in rows:
        key = r["file"], r["model"]
        if key in out or r["file"] not in ("metr", "epoch"):
            raise SystemExit("list of public days: %s is there twice or for no known file" % (key,))
        if r["public_date"] not in ("", UNSETTLED):
            date.fromisoformat(r["public_date"])
        if not r["source_url"].startswith("https://"):
            raise SystemExit("list of public days: no source for %s" % r["model"])
        out[key] = r
    return out


def checked(dates, file, model, day):
    """The row of a model. Stops if it was not checked, or if the publisher's date changed since."""
    r = dates.get((file, model))
    if r is None:
        raise SystemExit("not in the list of public days: %s (%s, %s)" % (model, file, day))
    if r["publisher_date"] != day.isoformat():
        raise SystemExit("list of public days: %s has the publisher's date %s, the file %s" % (model, r["publisher_date"], day))
    return r


def newest(models, lock):
    """models: (organisation, release date, model). The last release in the window, per organisation."""
    out = {}
    for org, day, model in models:
        if in_window(day, lock) and (org not in out or (day, model) > out[org]):
            out[org] = day, model
    return out


def indexed_list(lock, eci, dates):
    """Epoch's list: per developer its newest model that was public in the window. Only models down to that one need a row."""
    models = {}
    for m, r in eci.items():
        day, row = date.fromisoformat(r["date"]), dates.get(("epoch", m))
        late = row and row["public_date"] not in ("", UNSETTLED) and in_window(date.fromisoformat(row["public_date"]), lock)
        if in_window(day, lock) or late:
            models.setdefault(org_of_epoch(r["Organization"]), []).append((day, m))
    out = {}
    for org, found in models.items():
        open_day = None
        for day, m in sorted(found, key=lambda f: (-f[0].toordinal(), f[1])):       # of several on one day the first by name
            public = checked(dates, "epoch", m, day)["public_date"]
            if public == UNSETTLED:
                open_day = m                           # it gives no place; does another model?
            elif public and in_window(date.fromisoformat(public), lock):
                out[org] = date.fromisoformat(public), m
                break
        if org not in out and open_day:
            raise SystemExit("the place of %s on Epoch's list depends on %s, whose public day is not settled" % (org, open_day))
    return out


def build(lock, eci_rows, metr, dates):
    eci = {r["Model"]: r for r in eci_rows if r["eci"] and r["date"] and r["Organization"]}
    left_out = [r["Model"] for r in eci_rows if r["Model"] not in eci]
    if len(eci) + len(left_out) != len(eci_rows):
        raise SystemExit("a model occurs twice in Epoch's file")
    for m, r in eci.items():
        number(r["eci"], "Epoch's value of " + m)
    unknown = sorted(set(metr) - set(PAIRS))
    if unknown:
        raise SystemExit("METR's file has models without an entry in PAIRS: %s" % ", ".join(unknown))
    figures = [(k, date.fromisoformat(str(v["release_date"])), number(v["metrics"]["p50_horizon_length"]["estimate"], "METR's horizon of " + k, positive=True),
                PAIRS[k], METR_URL)
               for k, v in metr.items() if k not in NOT_PUBLIC and k not in VERSION_UNKNOWN]
    for f in TEXT_FIGURES:
        if f["key"] in VERSION_UNKNOWN:
            continue
        if f["key"] in metr:
            raise SystemExit("%s is now in METR's file too" % f["key"])
        if f["eci"] not in eci:                             # its release date is read there
            raise SystemExit("not in Epoch's file under this name: %s" % f["eci"])
        figures.append((f["key"], date.fromisoformat(eci[f["eci"]]["date"]), f["minutes"], f["eci"], f["url"]))
    missing = [name for *_, name, _ in figures if name and name not in eci]
    if missing:
        raise SystemExit("not in Epoch's file under this name: %s" % ", ".join(missing))
    pooled = [(k, date.fromisoformat(d)) for k, d in POOLED.items() if k not in VERSION_UNKNOWN]
    rows_of = {k: checked(dates, "metr", k, d) for k, d in [f[:2] for f in figures] + pooled}
    for k, r in rows_of.items():
        if not r["public_date"]:
            raise SystemExit("%s is not public by the list of public days, but not in NOT_PUBLIC" % k)
    # an unsettled day does not remove a figure: the publisher's date is used, unless a list depends on it (below)
    public = lambda k, d: d if rows_of[k]["public_date"] == UNSETTLED else date.fromisoformat(rows_of[k]["public_date"])  # noqa: E731
    figures = [(k, public(k, d), *rest) for k, d, *rest in figures]
    pooled = [(k, public(k, d)) for k, d in pooled]
    settled = [(org_of_metr(k), d, k) for k, d in [f[:2] for f in figures] + pooled if rows_of[k]["public_date"] != UNSETTLED]
    cohort = newest(settled, lock)
    for k, r in rows_of.items():
        if r["public_date"] == UNSETTLED and org_of_metr(k) not in cohort:
            raise SystemExit("the place of %s on METR's list depends on %s, whose public day is not settled" % (org_of_metr(k), k))
    recent = {m: r for m, r in eci.items() if in_window(date.fromisoformat(r["date"]), lock)}
    indexed = indexed_list(lock, eci, dates)
    url = dict({k: u for k, *_, u in figures}, **{k: POOLED_URL for k in POOLED})

    def rows(found, basis, source):
        return [dict(developer_id=slug(org), name=org, parent_id="", inclusion_basis=basis, basis_date=day.isoformat(),
                     basis_source_url=source(model), notes="last model released in the 12 months before L: %s" % model)
                for org, (day, model) in sorted(found.items())]

    aliases = {}
    for r in recent.values():
        aliases.setdefault(org_of_epoch(r["Organization"]), set()).add(r["Organization"])
    for _, m in indexed.values():
        aliases.setdefault(org_of_epoch(eci[m]["Organization"]), set()).add(eci[m]["Organization"])
    index = rows(indexed, "indexed_12m_before_L", lambda m: ECI_URL)
    for r in index:
        r["notes"] += "; names in Epoch's file: %s" % " / ".join(sorted(aliases[r["name"]]))
    overlap = [dict(model_id=k, developer_id=slug(org_of_metr(k)), release_date=d.isoformat(), eci=eci[name]["eci"],
                    horizon_minutes=repr(minutes), source_url=u)
               for k, d, minutes, name, u in sorted(figures, key=lambda f: (f[1], f[0])) if name and d < lock]
    before = [dict(developer_id=slug(org_of_metr(k)), model_id=k, suite_version=SUITE, release_date=d.isoformat(),
                   horizon_minutes=repr(minutes), source_url=u, notes=public_note(rows_of[k]))
              for k, d, minutes, _, u in sorted(figures, key=lambda f: (f[1], f[0])) if org_of_metr(k) in cohort and d < lock]
    before += [dict(developer_id=slug(org_of_metr(k)), model_id=k, suite_version=POOLED_SUITE, release_date=d.isoformat(),
                    horizon_minutes="", source_url=POOLED_URL, notes=public_note(rows_of[k]))
               for k, d in sorted(pooled, key=lambda f: (f[1], f[0])) if org_of_metr(k) in cohort and d < lock]
    return rows(cohort, "measured_12m_before_L", lambda m: url[m]), index, overlap, left_out, before


def public_note(r):
    what = "public day not settled, publisher's date used" if r["public_date"] == UNSETTLED else "public day"
    return "%s: %s" % (what, r["source_url"]) + ("" if r["public_date"] in (UNSETTLED, r["publisher_date"]) else "; publisher's date %s" % r["publisher_date"])


def write(path, columns, rows):
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        w = csv.DictWriter(f, columns, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    for a in ("--lock", "--eci", "--eci-date", "--metr", "--dates", "--out"):
        ap.add_argument(a, required=True)
    a = ap.parse_args()
    lock, copied = date.fromisoformat(a.lock), date.fromisoformat(a.eci_date)
    if not copied < lock:
        raise SystemExit("the copy of the ECI must be from before L")
    raw = Path(a.out) / "raw"
    if raw.exists():
        raise SystemExit("%s exists; nothing was written" % raw)
    import yaml
    with open(a.eci, encoding="utf-8", newline="") as f:
        eci_rows = list(csv.DictReader(f))
    metr = yaml.safe_load(Path(a.metr).read_text(encoding="utf-8"))["results"]
    with open(a.dates, encoding="utf-8", newline="") as f:
        dates = read_dates(csv.DictReader(f))
    cohort, index, overlap, left_out, before = build(lock, eci_rows, metr, dates)
    if len(cohort) < MIN_DEVELOPERS:
        raise SystemExit("only %d developers in METR's list: H1 and Q1 need %d. Nothing was written; the observer decides"
                         % (len(cohort), MIN_DEVELOPERS))
    (raw / "eci_snapshots").mkdir(parents=True)
    (raw / "metr").mkdir()
    shutil.copyfile(a.eci, raw / "eci_snapshots" / ("eci-%s.csv" % copied.isoformat()))
    shutil.copyfile(a.metr, raw / "metr" / Path(a.metr).name)
    shutil.copyfile(a.dates, raw / "public_dates.csv")
    for t in sorted(TEMPLATES.glob("*.csv")):
        shutil.copyfile(t, raw / t.name)
    columns = (TEMPLATES / "developers.csv").read_text(encoding="utf-8").strip().split(",")
    write(raw / "developers.csv", columns, cohort)
    write(raw / "index_developers.csv", columns, index)
    write(raw / "capability_before_L.csv", (TEMPLATES / "capability_before_L.csv").read_text(encoding="utf-8").strip().split(","), before)
    write(raw / "secondary_calibration_overlap.csv",
          ["model_id", "developer_id", "release_date", "eci", "horizon_minutes", "source_url"], overlap)
    (raw / "study.json").write_bytes((json.dumps(dict(lock_date=lock.isoformat()), indent=2) + "\n").encode())
    print("METR's list: %s" % "; ".join("%s (%s)" % (r["name"], r["basis_date"]) for r in cohort))
    print("Epoch's list, %d: %s" % (len(index), "; ".join(r["name"] for r in index)))
    print("METR's developers that the ECI does not cover: %s"
          % (", ".join(sorted({r["name"] for r in cohort} - {r["name"] for r in index})) or "none"))
    print("models with both measures: %d" % len(overlap))
    empty = [r["model_id"] for r in before if not r["horizon_minutes"]]
    print("figures from before L on %s: %d; horizon to enter by hand, on %s: %s" % (SUITE, len(before) - len(empty), POOLED_SUITE, ", ".join(empty)))
    print("in METR's file, left out as not public: %s" % ("; ".join("%s: %s" % (k, NOT_PUBLIC[k]) for k in sorted(set(metr) & set(NOT_PUBLIC))) or "none"))
    print("left out, version not known: %s" % ("; ".join("%s: %s" % kv for kv in sorted(VERSION_UNKNOWN.items())) or "none"))
    print("public day other than the publisher's: %s" % ("; ".join("%s: %s, not %s" % (m, r["public_date"] or "not public", r["publisher_date"])
          for (_, m), r in dates.items() if r["public_date"] != r["publisher_date"]) or "none"))
    print("rows of Epoch's file without value, date or organisation: %s" % (", ".join(left_out) or "none"))


if __name__ == "__main__":
    main()
