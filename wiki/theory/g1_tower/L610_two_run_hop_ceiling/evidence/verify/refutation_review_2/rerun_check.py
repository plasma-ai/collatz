#!/usr/bin/env python3
"""Rerun leg for the L610 refutation-charge grade.

Part A reruns the reviewer's three legs exactly as report.md instructs, from
review/, and requires each to exit 0 and to print exactly the bytes of the
output file filed beside it.

Part B reruns the author's three evidence programs with their stated lines
(`python3 main.py`, `python3 two_run_sweep.py`, `python3 resolve_recheck.py`)
on a temporary copy of the extracted evidence directory under this folder
(bytecode writing disabled), checks the reproducibility notes the evidence
index makes (17 checks; 100,554 seeds; 695,100 hops with m' <= 31; 36
certificates; least gamma 94000000000000 on the 5e11 grid), deletes the copy,
and confirms that the extracted evidence directory itself is unchanged.

Audited paths (grader examination 2026-11-11 UTC): review/*.py, review/*.out,
subject/wiki/theory/g1_tower/L610_two_run_hop_ceiling/evidence/.
Rerun from this folder:  python3 -I rerun_check.py   (it lowers itself to nice 10)
Expected runtime: about two minutes.  Exits 1 on any failure.
"""

import os
import re
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
REVIEW = os.path.join(ROOT, "review")
EVIDENCE = os.path.join(ROOT, "subject", "wiki", "theory", "g1_tower",
                        "L610_two_run_hop_ceiling", "evidence")
TMP = os.path.join(HERE, "_rerun_tmp")

os.nice(max(0, 10 - os.nice(0)))
failures = 0


def check(name, ok, detail=""):
    """Print a PASS/FAIL line and count failures."""
    global failures
    print(("PASS " if ok else "FAIL ") + name + (": " + detail if detail else ""))
    if not ok:
        failures += 1


def run(args, cwd):
    """Run a program and return (exit code, stdout text)."""
    p = subprocess.run([sys.executable] + args, cwd=cwd, capture_output=True, text=True)
    return p.returncode, p.stdout


# Part A: the reviewer's legs, as report.md's rerun block states them
legs = [
    (["envelope_certificates.py"], "envelope_certificates.out"),
    (["hop_bruteforce.py"], "hop_bruteforce.out"),
    (["-B", "evidence_notes_check.py",
      "../subject/wiki/theory/g1_tower/L610_two_run_hop_ceiling/evidence"],
     "evidence_notes_check.out"),
]
for args, out in legs:
    code, text = run(args, REVIEW)
    with open(os.path.join(REVIEW, out), encoding="utf-8") as fh:
        filed = fh.read()
    check("reviewer leg %s exits 0" % args[-1 if args[0] != "-B" else 1], code == 0)
    check("reviewer leg output equals filed %s" % out, text == filed)

# Part B: the author's programs on a temporary copy
before = sorted(os.listdir(EVIDENCE))
shutil.rmtree(TMP, ignore_errors=True)
shutil.copytree(EVIDENCE, os.path.join(TMP, "evidence"))
work = os.path.join(TMP, "evidence")
try:
    code, text = run(["-B", "main.py"], work)
    passes = re.findall(r"^PASS  \S+$", text, re.M)
    fails = re.findall(r"^FAIL  \S+$", text, re.M)
    check("main.py exits 0", code == 0)
    check("main.py prints 17 checks, all PASS", len(passes) == 17 and not fails,
          "%d PASS, %d FAIL" % (len(passes), len(fails)))
    check("main.py least gamma on the 5e11 grid is 94000000000000",
          "least certified gamma on a 5e11 grid: 94000000000000 " in text)
    check("main.py RESULT PASS", "RESULT PASS" in text)

    code, text = run(["-B", "two_run_sweep.py"], work)
    check("two_run_sweep.py exits 0", code == 0)
    check("two_run_sweep.py counts 100,554 seeds, 1,888,645 hops, 695,100 with m' <= 31",
          "counts: seeds=100554 hops=1888645 mprime<=31=695100 " in text)
    check("two_run_sweep.py RESULT PASS", "RESULT PASS" in text)

    code, text = run(["-B", "resolve_recheck.py"], work)
    check("resolve_recheck.py exits 0", code == 0)
    check("resolve_recheck.py 36/36", "36/36 certificates hold" in text)
finally:
    shutil.rmtree(TMP, ignore_errors=True)

check("extracted evidence directory unchanged", sorted(os.listdir(EVIDENCE)) == before,
      ", ".join(sorted(os.listdir(EVIDENCE))))

print("%d failure(s)" % failures)
sys.exit(1 if failures else 0)
