#!/usr/bin/env python3
"""Grade check: rerun the L335 reviewer's legs and the subject's evidence program.

Grader's check for the refutation review of
wiki/theory/g2_divergence/div/L335_circle_pinning_run_count_law/ (statement
field, _proof.md, evidence/main.py), as frozen at 2026-11-11T00:28:46Z; graded
2026-11-11 (UTC) by a fresh-context grader.

Checks (exit 1 on any failure):
  R1. each reviewer leg, run in full mode from the review folder, exits 0,
      ends with ALL CHECKS PASS, and prints exactly its filed output;
  R2. legs 1 and 2 in --quick mode exit 0 with ALL CHECKS PASS;
  R3. the subject's evidence/main.py, run through the assignment's substitute
      command (PYTHONPATH=run, from the commission folder), exits 0 in
      --quick and full modes with "ALL CHECKS PASS (20 checks)", the count
      the report quotes, and the two modes print the same 20 check lines
      apart from the ranges named in them.

Each program runs in a fresh interpreter at nice 10. Runtimes are printed as
data. Run:  python3 -I -B rerun_reviewer.py <commission_folder>
"""

import os
import re
import subprocess
import sys
import time
from pathlib import Path

folder = Path(sys.argv[1]).resolve()
review = folder / "review"
failures = []


def check(name, ok):
    print(f"  [{'ok' if ok else 'FAIL'}] {name}")
    if not ok:
        failures.append(name)


def run(args, cwd, env_extra=None):
    env = {k: v for k, v in os.environ.items() if not k.startswith("PYTHON")}
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    env.update(env_extra or {})
    started = time.perf_counter()
    done = subprocess.run(["nice", "-n", "10", sys.executable] + args, cwd=cwd,
                          env=env, capture_output=True, text=True)
    return done.returncode, done.stdout + done.stderr, time.perf_counter() - started


for leg in ("leg1_circle_complexity", "leg2_block_census", "leg3_counts_certificates"):
    code, out, seconds = run([f"{leg}.py"], review)
    filed = (review / f"{leg}.out").read_text(encoding="utf-8")
    check(f"R1. {leg}.py full: exit 0, ALL CHECKS PASS, output == filed output "
          f"({seconds:.1f} s)",
          code == 0 and out.rstrip("\n").endswith("ALL CHECKS PASS") and out == filed)
for leg in ("leg1_circle_complexity", "leg2_block_census"):
    code, out, seconds = run([f"{leg}.py", "--quick"], review)
    check(f"R2. {leg}.py --quick: exit 0, ALL CHECKS PASS ({seconds:.1f} s)",
          code == 0 and out.rstrip("\n").endswith("ALL CHECKS PASS"))

main = ("subject/wiki/theory/g2_divergence/div/"
        "L335_circle_pinning_run_count_law/evidence/main.py")
lines = {}
for mode in ("--quick", None):
    args = [main] + ([mode] if mode else [])
    code, out, seconds = run(args, folder, {"PYTHONPATH": "run"})
    label = mode or "full"
    check(f"R3. subject main.py {label}: exit 0, ALL CHECKS PASS (20 checks) "
          f"({seconds:.2f} s)",
          code == 0 and out.rstrip("\n").endswith("ALL CHECKS PASS (20 checks)"))
    lines[label] = [re.sub(r"\d+", "#", line) for line in out.splitlines()
                    if line.startswith("  [")]
check("R3. --quick and full print the same 20 checks up to the ranges",
      len(lines["--quick"]) == len(lines["full"]) == 20
      and lines["--quick"] == lines["full"])

print("FAILURES: " + ", ".join(failures) if failures else "ALL CHECKS PASS")
sys.exit(1 if failures else 0)
