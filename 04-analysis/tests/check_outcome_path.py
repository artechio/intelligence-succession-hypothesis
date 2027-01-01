"""Has the code that decides H1 or Q1 changed since their lock grids ran?

Compares, between a grid's freeze commit and the working copy, every function and
constant of 04-analysis/confirmatory.py that run_h1 or run_q1 can reach, and the
calendar functions of 03-data/scripts/prepare.py that the lock programs use.
Comments and docstrings are ignored. Every other statement of the module that runs on
import (imports, expressions, assignments that call something) must be unchanged too, and
no function or constant may be defined twice (code audit of v0.9, part H, defect 1: a line
that replaces a function passed). It does not follow what a changed function outside the
path does when it is called; such functions are listed as "changed elsewhere". Run: python 04-analysis/tests/check_outcome_path.py
"""
import ast
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CONF, PREP = "04-analysis/confirmatory.py", "03-data/scripts/prepare.py"
CASES = (("21e3650", CONF, ("run_h1",)),                    # H1 grid v0.8.3
         ("3606553", CONF, ("run_q1",)),                    # Q1 grid v0.9
         ("21e3650", PREP, ("target_quarter", "boundary_dates", "study_time")))
REVIEWED = ("added: " + ast.dump(ast.parse("import re").body[0]),)      # prepare.py, code audit of v0.8: strict dates


def parts(source):
    """{name: dump without docstring} of the module's functions and constants."""
    out = {}
    for node in ast.parse(source).body:
        for f in ast.walk(node):
            if isinstance(f, ast.FunctionDef) and ast.get_docstring(f) is not None:
                f.body = f.body[1:] or [ast.Pass()]
        if isinstance(node, ast.FunctionDef):
            out[node.name] = node
        elif isinstance(node, ast.Assign):
            for t in node.targets:
                for n in ast.walk(t):
                    if isinstance(n, ast.Name):
                        out[n.id] = node
    return out


def loose(source):
    """The module's statements that act on import, other than functions and assignments of
    plain values, and the names defined more than once."""
    acts, names = [], []
    for k, node in enumerate(ast.parse(source).body):
        if k == 0 and isinstance(node, ast.Expr) and isinstance(node.value, ast.Constant):
            continue
        if isinstance(node, ast.FunctionDef):
            names.append(node.name)
            if not node.decorator_list and not any(isinstance(n, ast.Call) for d in node.args.defaults + node.args.kw_defaults if d for n in ast.walk(d)):
                continue
        elif isinstance(node, ast.Assign) and all(isinstance(n, (ast.Name, ast.Tuple, ast.expr_context)) for t in node.targets for n in ast.walk(t)):
            names += [n.id for t in node.targets for n in ast.walk(t) if isinstance(n, ast.Name)]
            if not any(isinstance(n, ast.Call) for n in ast.walk(node.value)):
                continue
        acts.append(ast.dump(node))
    return acts, sorted({n for n in names if names.count(n) > 1})


def reach(defs, start):
    seen, todo = set(), list(start)
    while todo:
        name = todo.pop()
        if name in seen or name not in defs:
            continue
        seen.add(name)
        todo += [n.id for n in ast.walk(defs[name]) if isinstance(n, ast.Name)]
    return seen


def compare(was, now, start, reviewed=()):
    """(names reached, changed ones, changed elsewhere, changed statements that act on
    import, names defined twice) between two versions of a module's source."""
    old, new = parts(was), parts(now)
    names = reach(old, start) | reach(new, start)
    differ = {n for n in set(old) | set(new) if n not in old or n not in new or ast.dump(old[n]) != ast.dump(new[n])}
    (acts0, _), (acts1, twice) = loose(was), loose(now)
    acts = ["removed: " + a for a in acts0 if a not in acts1] + ["added: " + a for a in acts1 if a not in acts0]
    if not acts and acts0 != acts1:
        acts = ["the same statements in another order or number"]
    return names, sorted(differ & names), sorted(differ - names), [a for a in acts if a not in reviewed], twice


if __name__ == "__main__":
    bad = 0
    for commit, path, start in CASES:
        was = subprocess.run(["git", "-C", str(ROOT), "show", "%s:%s" % (commit, path)], check=True,
                             capture_output=True).stdout.decode("utf-8")
        names, diff, others, acts, twice = compare(was, (ROOT / path).read_text(encoding="utf-8"), start, REVIEWED)
        bad += len(diff) + len(acts) + len(twice)
        print("%s against %s, reached from %s: %d functions and constants, %s; changed elsewhere: %s" % (
            path, commit, ", ".join(start), len(names), "CHANGED: %s" % diff if diff else "all identical", others or "none"))
        for a in acts:
            print("  CHANGED on import,", a[:300])
        if twice:
            print("  DEFINED TWICE:", ", ".join(twice))
    print("PASS" if not bad else "FAIL")
    sys.exit(bool(bad))
