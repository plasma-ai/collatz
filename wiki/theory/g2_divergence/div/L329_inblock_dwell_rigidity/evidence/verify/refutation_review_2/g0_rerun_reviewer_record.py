#!/usr/bin/env python3
"""Grade check g0 -- rerun every leg of the reviewer's record and the author's evidence.

What this checks
----------------
A. Each of the reviewer's seven legs exits 0 and prints ALL CHECKS PASS:
   legs 1, 2, 4, 6, 7 as filed; leg 3 at its default range (j <= 80,
   compared with the filed asset) and at --top 200 (the report's
   exploratory claim: no hover start for j <= 200, maximum dwell 126
   against L*(200) = 135); leg 5 against the author's main.py given by
   path, with its scratch copies kept in --scratch.
B. The author's evidence/main.py, unmodified, exits 0 with
   "ALL CHECKS PASS (21 checks)" in --quick mode and
   "ALL CHECKS PASS (22 checks)" in full mode, and the wall time of each
   run is recorded against the docstring's "~0.1 s (--quick), ~0.2 s
   (full)".
C. The report's quoted figures that the leg outputs print: the worst
   N_j(L)/cap ratio (0.0833), the worst block-mass ratio (0.0663), 165
   prefix classes with two or more entries, 37 same-word classes and the
   worst law ratio 1/40 on the reference orbits, and the delta ratios
   0.894, 0.969 and 0.740.

Which input would make it fail
------------------------------
Any leg exiting nonzero, a check count other than 21/22 for main.py, or a
leg output that does not carry the figure the report quotes.

Rerun
-----
    python3 g0_rerun_reviewer_record.py --review <review folder> \
        --main <author's evidence/main.py> [--pythonpath <dir holding tools/>] \
        --scratch <dir for leg 5 copies> --out <dir for outputs>

Standard library only. Exit 0 iff every check passes. Runtime about 40 s,
most of it leg 3 at --top 200.
"""

import argparse
import os
import re
import subprocess
import sys
import time

parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
parser.add_argument("--review", required=True)
parser.add_argument("--main", required=True)
parser.add_argument("--pythonpath", default="")
parser.add_argument("--scratch", required=True)
parser.add_argument("--out", required=True)
args = parser.parse_args()

FAILURES = []
review = os.path.abspath(args.review)
out_dir = os.path.abspath(args.out)
os.makedirs(out_dir, exist_ok=True)
os.makedirs(os.path.abspath(args.scratch), exist_ok=True)


def check(name, ok):
    """Record and print one named check."""
    print(f"  [{'ok' if ok else 'FAIL'}] {name}")
    if not ok:
        FAILURES.append(name)


def run(label, command, env=None):
    started = time.monotonic()
    done = subprocess.run(command, capture_output=True, text=True, cwd=review,
                          env=env, timeout=3600)
    seconds = time.monotonic() - started
    with open(os.path.join(out_dir, f"{label}.out.txt"), "w") as handle:
        handle.write(done.stdout + done.stderr)
    return done.returncode, done.stdout, seconds


LEGS = [
    ("leg1", ["leg1_block_arithmetic.py"]),
    ("leg2", ["leg2_lemma_t_and_pinning.py"]),
    ("leg3", ["leg3_word_route_counts.py"]),
    ("leg3_top200", ["leg3_word_route_counts.py", "--top", "200"]),
    ("leg4", ["leg4_fence_and_guard.py"]),
    ("leg5", ["leg5_rerun_and_mutate_author_evidence.py", "--main",
              os.path.abspath(args.main), "--scratch", os.path.abspath(args.scratch)]
     + (["--pythonpath", os.path.abspath(args.pythonpath)] if args.pythonpath else [])),
    ("leg6", ["leg6_reference_orbit_coverage.py"]),
    ("leg7", ["leg7_certificates.py"]),
]
outputs = {}
for label, argv in LEGS:
    code, out, seconds = run(label, [sys.executable, "-B", *argv])
    outputs[label] = out
    print(f"     {label}: exit {code}, {seconds:.1f} s")
    check(f"{label} exits 0 with ALL CHECKS PASS",
          code == 0 and out.rstrip().endswith("ALL CHECKS PASS"))

# --- B. the author's main.py, unmodified -------------------------------------
env = dict(os.environ)
if args.pythonpath:
    env["PYTHONPATH"] = os.path.abspath(args.pythonpath)
for quick, count in ((True, 21), (False, 22)):
    label = "author_main_quick" if quick else "author_main_full"
    command = [sys.executable, "-s", "-B", os.path.abspath(args.main)]
    command += ["--quick"] if quick else []
    best = None
    for _ in range(3):
        code, out, seconds = run(label, command, env)
        best = seconds if best is None else min(best, seconds)
    print(f"     {label}: exit {code}, best of 3 wall time {best:.2f} s")
    check(f"{label}: exit 0, ALL CHECKS PASS ({count} checks)",
          code == 0 and f"ALL CHECKS PASS ({count} checks)" in out)

# --- C. quoted figures ------------------------------------------------------------
leg3 = outputs["leg3"]
ratios_c = [float(m) for m in re.findall(r"^\s+\d+\s+\d+\s+\d+\s+\d+\s+(\S+)\s+\S+$", leg3, re.M)]
ratios_d = [float(m) for m in re.findall(r"^\s+\d+\s+\d+\s+\d+\s+\d+\s+\S+\s+(\S+)$", leg3, re.M)]
print(f"     leg 3 printed rows: worst N/cap {max(ratios_c):.4g}, worst mass/delta {max(ratios_d):.4g}")
check("report figure: worst N_j(L)/cap 0.0833 (printed rows)", f"{max(ratios_c):.3g}" == "0.0833")
check("report figure: worst mass/delta 0.0663 (printed rows)", f"{max(ratios_d):.3g}" == "0.0663")
top = re.search(r"^\s+200\s+(\d+)\s+(\d+)\s+(\d+)\s", outputs["leg3_top200"], re.M)
print(f"     leg 3 --top 200, row j = 200: L* {top.group(1)}, max dwell {top.group(2)}, hovers {top.group(3)}")
check("report figure: j = 200 has L* 135, max dwell 126, no hover",
      top.groups() == ("135", "126", "0"))
check("report figure: 165 prefix classes with >= 2 entries (leg 2)",
      "with >= 2 entries: 165" in outputs["leg2"])
check("report figure: 37 same-word classes, none with modulus >= 4 (leg 6)",
      "with >= 2 entries: 37; with modulus >= 4: 0" in outputs["leg6"])
check("report figure: worst reference-orbit law ratio 1/40 (leg 6)",
      "worst R_j(L)/cap = 1/40 " in outputs["leg6"])
printed = [float(v) for v in re.findall(r"\) = (\d\.\d+)$", outputs["leg7"], re.M)]
print(f"     leg 7 printed delta ratios: {printed}")
check("report figures: delta ratios 0.894, 0.969, 0.740 (leg 7, to 3 places)",
      [round(v, 3) for v in printed] == [0.894, 0.969, 0.740])

if FAILURES:
    print(f"FAILURES: {', '.join(FAILURES)}")
    sys.exit(1)
print("ALL CHECKS PASS")
sys.exit(0)
