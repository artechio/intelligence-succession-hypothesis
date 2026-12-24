"""Has the code that decides H1 changed since its lock grid ran? (Q1: until 172fdf1
its code was that of the v0.8.2 grid; it was redesigned in v0.9 and has a new one.)

Compares, between a grid's freeze commit and the working copy, every function and
constant of 04-analysis/confirmatory.py that run_h1 can reach, and the
calendar functions of 03-data/scripts/prepare.py that the lock programs use.
Comments and docstrings are ignored. Run: python 04-analysis/tests/check_outcome_path.py
"""
import ast
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CONF, PREP = "04-analysis/confirmatory.py", "03-data/scripts/prepare.py"
CASES = (("21e3650", CONF, ("run_h1",)),                    # H1 grid v0.8.3; Q1 was redesigned in v0.9
         ("21e3650", PREP, ("target_quarter", "boundary_dates", "study_time")))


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


def reach(defs, start):
    seen, todo = set(), list(start)
    while todo:
        name = todo.pop()
        if name in seen or name not in defs:
            continue
        seen.add(name)
        todo += [n.id for n in ast.walk(defs[name]) if isinstance(n, ast.Name)]
    return seen


if __name__ == "__main__":
    bad = 0
    for commit, path, start in CASES:
        old = parts(subprocess.run(["git", "-C", str(ROOT), "show", "%s:%s" % (commit, path)], check=True,
                                   capture_output=True).stdout.decode("utf-8"))
        new = parts((ROOT / path).read_text(encoding="utf-8"))
        names = reach(old, start) | reach(new, start)
        diff = sorted(n for n in names if n not in old or n not in new or ast.dump(old[n]) != ast.dump(new[n]))
        others = sorted(n for n in set(old) | set(new) if n not in names
                        and (n not in old or n not in new or ast.dump(old[n]) != ast.dump(new[n])))
        bad += len(diff)
        print("%s against %s, reached from %s: %d functions and constants, %s; changed elsewhere: %s" % (
            path, commit, ", ".join(start), len(names), "CHANGED: %s" % diff if diff else "all identical", others or "none"))
    print("PASS" if not bad else "FAIL")
    sys.exit(bool(bad))
