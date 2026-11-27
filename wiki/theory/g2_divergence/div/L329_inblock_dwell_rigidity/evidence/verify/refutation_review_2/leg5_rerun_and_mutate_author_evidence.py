#!/usr/bin/env python3
"""Leg 5 -- rerun the author's evidence/main.py and plant mutations in copies.

What this leg checks
--------------------
A. The author's main.py, given by path, exits 0 in --quick mode with
   21 named checks and in full mode with 22, prints
   "ALL CHECKS PASS" in both, and finishes well inside the docstring's
   runtime statement (~0.1 s quick, ~0.2 s full; the leg allows 10 s
   per run so that machine load cannot fail it).
B. Mutation controls. Each control copies main.py into a scratch
   directory, applies one textual edit, runs the copy in full mode, and
   records whether a named check fails (exit 1 with a FAILURES
   summary; a crash counts as neither outcome). The expectation for
   each control is stated before the run:
     - census values 8,8,9,10,11 -> 8,8,9,10,12 ............. must FAIL
     - 2^79 < 3^50 -> 2^80 < 3^50 ............................ must FAIL
     - delta(10) certificate 8 3^9 -> 7 3^9 .................. must FAIL
     - delta(15) certificate 400^2 -> 500^2 .................. must FAIL
     - W bound 2 4^m -> 4^m .................................. must FAIL
     - b_j shifted down by one ............................... must FAIL
     - pin modulus 2^{E_min} -> 2^{E_min + 30} on every class . must FAIL
       (this raises the modulus on dwell-1 and dwell-2 classes too,
       whose entries differ; it shows the check runs, not what it can
       detect at its stated modulus)
     - pin modulus + 30 only on words of length >= 2 ........ PASSES
       (expected: on the four reference orbits every same-block,
       same-word class with two or more entries has dwell 1 or 2, where
       the stated modulus is 1 or 2 and any odd entries pass, so the
       "same-word entries pinned" check has no failing input there;
       leg 6 measures this directly)
     - run-count cap divided by 4 ............................ PASSES
       (expected: the reference orbits sit far below the cap, so the
       reference-orbit law check cannot tell the claimed cap from one
       four times smaller; leg 6 gives the exact worst ratio)
   The leg fails if any control does not behave as stated.

Which input would make it fail
------------------------------
A main.py that exits nonzero, prints a different check count, runs
far slower than stated, or a mutation that does not change the
outcome as expected (for example, a census check that still passes
with a wrong value).

Rerun
-----
From the repository root, after filing (the shared tools package is
importable there):
    python3 <this leg> --main wiki/theory/g2_divergence/div/L329_inblock_dwell_rigidity/evidence/main.py
From the review workspace, through the preparer's import shim:
    python3 leg5_rerun_and_mutate_author_evidence.py \
        --main ../subject/wiki/theory/g2_divergence/div/L329_inblock_dwell_rigidity/evidence/main.py \
        --pythonpath ../runner

Copies and mutants are written to a fresh temporary directory (or to
--scratch). Standard library only; deterministic. Exit 0 iff every
check passes. Runtime about 1 s.
"""

import argparse
import os
import shutil
import subprocess
import sys
import tempfile
import time

parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
parser.add_argument("--main", required=True, help="path to the author's main.py")
parser.add_argument("--pythonpath", default="", help="extra PYTHONPATH for `tools`")
parser.add_argument("--scratch", default="", help="directory for copies")
args = parser.parse_args()

FAILURES = []


def check(name, ok):
    """Record and print one named check."""
    print(f"  [{'ok' if ok else 'FAIL'}] {name}")
    if not ok:
        FAILURES.append(name)


main_path = os.path.abspath(args.main)
source = open(main_path).read()
scratch = os.path.abspath(args.scratch) if args.scratch else tempfile.mkdtemp(prefix="l329_leg5_")
os.makedirs(scratch, exist_ok=True)
env = dict(os.environ)
if args.pythonpath:
    env["PYTHONPATH"] = os.path.abspath(args.pythonpath)


def run(path, quick):
    command = [sys.executable, "-s", "-B", path] + (["--quick"] if quick else [])
    started = time.monotonic()
    done = subprocess.run(command, capture_output=True, text=True, env=env,
                          cwd=scratch, timeout=600)
    return done.returncode, done.stdout, time.monotonic() - started


# --- A. verbatim reruns ------------------------------------------------
copy_path = os.path.join(scratch, "main_copy.py")
shutil.copyfile(main_path, copy_path)
for quick, expected in ((True, 21), (False, 22)):
    code, out, seconds = run(copy_path, quick)
    label = "--quick" if quick else "full"
    lines = [line for line in out.splitlines() if line.strip().startswith("[")]
    print(f"     {label}: exit {code}, {len(lines)} checks, {seconds:.2f} s")
    check(f"author main.py {label}: exit 0, {expected} checks, ALL CHECKS PASS",
          code == 0 and len(lines) == expected
          and f"ALL CHECKS PASS ({expected} checks)" in out)
    check(f"author main.py {label}: runtime under 10 s", seconds < 10)

# --- B. mutation controls ----------------------------------------------
MUTANTS = [
    ("census 11 -> 12", "== [8, 8, 9, 10, 11]", "== [8, 8, 9, 10, 12]", True),
    ("2^79 -> 2^80", "2**79 < 3**50)", "2**80 < 3**50)", True),
    ("delta(10) 8 3^9 -> 7 3^9", "1408 * 100 < 8 * 3**9", "1408 * 100 < 7 * 3**9", True),
    ("delta(15) 400^2 -> 500^2", "2048**2 * 32 * 400**2", "2048**2 * 32 * 500**2", True),
    ("W bound 2 4^m -> 4^m", "3**m * W[m] <= 2 * 4**m", "3**m * W[m] <= 4**m", True),
    ("b_j - 1", "return (2 ** (j + 2) - 2) // 3", "return (2 ** (j + 2) - 2) // 3 - 1", True),
    ("pin modulus + 30 on every class", "modulus = 2 ** e_min(len(word) + 1)",
     "modulus = 2 ** (e_min(len(word) + 1) + 30)", True),
    ("pin modulus + 30 on words of length >= 2", "modulus = 2 ** e_min(len(word) + 1)",
     "modulus = 2 ** (e_min(len(word) + 1) + 30 * (len(word) >= 2))", False),
    ("law cap / 4", "law_ok &= r_j_level <= cap", "law_ok &= 4 * r_j_level <= cap", False),
]
for index, (label, old, new, must_fail) in enumerate(MUTANTS):
    if source.count(old) != 1:
        check(f"mutant '{label}': anchor text found exactly once", False)
        continue
    path = os.path.join(scratch, f"mutant_{index}.py")
    with open(path, "w") as handle:
        handle.write(source.replace(old, new))
    code, out, _ = run(path, False)
    # a check failure is exit 1 with a FAILURES summary; a crash is not
    failed = code == 1 and "FAILURES (" in out
    passed = code == 0 and "ALL CHECKS PASS" in out
    print(f"     mutant '{label}': exit {code} "
          f"({'check fails' if failed else 'passes' if passed else 'CRASH'})")
    check(f"mutant '{label}' {'fails' if must_fail else 'passes'} as stated",
          failed if must_fail else passed)

if not args.scratch:
    shutil.rmtree(scratch, ignore_errors=True)
if FAILURES:
    print(f"FAILURES: {', '.join(FAILURES)}")
    sys.exit(1)
print("ALL CHECKS PASS")
sys.exit(0)
