#!/usr/bin/env python3
"""Grade check g7 -- rerun evidence/main.py against the whole pinned `tools` package.

Purpose
-------
The evidence index's rerun line is
`uv run --no-sync python wiki/theory/g2_divergence/div/L329_inblock_dwell_rigidity/evidence/main.py --quick`
from the repository root. Neither the reviewer nor this grader may check
out the pinned revision, and the extraction supplies only the three
`tools` modules main.py uses, through a preparer's shim. This leg rebuilds,
from `git show <rev>:<path>` alone, the pinned revision's whole `tools/`
tree and the main.py file at their repository paths in a scratch folder,
then runs main.py from that folder's root with the folder on PYTHONPATH --
the verbatim line's import closure, without `uv run --no-sync` (the
project environment wrapper) and with the system interpreter.

What this checks
----------------
1. `from tools import Checker, evidence_parser, syr_step` through the
   whole pinned package resolves to tools/core/harness.py and
   tools/core/maps.py (the files the extraction supplies verbatim).
2. main.py exits 0 with "ALL CHECKS PASS (21 checks)" in --quick mode
   and "ALL CHECKS PASS (22 checks)" in full mode, and both transcripts
   equal the shim runs' transcripts line for line.
If the pinned package imports a third-party module that the system
interpreter lacks, the leg reports that and fails (the verbatim line's
`uv` environment would then be needed).

Which input would make it fail
------------------------------
A pinned `tools` package whose exported names come from other modules, a
main.py run that fails or prints a different transcript than the shim
run, or an import error.

Rerun
-----
    python3 g7_pinned_tools_rerun.py --repo <clone> --rev <pinned revision> \
        --shim <dir holding the shim's tools/> --scratch <empty scratch dir>

Standard library only. Exit 0 iff every check passes. Runtime about 2 s.
"""

import argparse
import os
import subprocess
import sys

parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
parser.add_argument("--repo", required=True)
parser.add_argument("--rev", required=True)
parser.add_argument("--shim", required=True)
parser.add_argument("--scratch", required=True)
args = parser.parse_args()

FAILURES = []
MAIN = "wiki/theory/g2_divergence/div/L329_inblock_dwell_rigidity/evidence/main.py"


def check(name, ok):
    """Record and print one named check."""
    print(f"  [{'ok' if ok else 'FAIL'}] {name}")
    if not ok:
        FAILURES.append(name)


def git_show(spec):
    return subprocess.run(["git", "-C", args.repo, "show", spec],
                          capture_output=True, check=True).stdout


def rebuild(path, root):
    """Write the pinned tree at `path` (a directory, trailing slash) under root."""
    listing = git_show(f"{args.rev}:{path}").decode("utf-8").splitlines()[2:]
    files = 0
    for name in listing:
        if not name:
            continue
        if name.endswith("/"):
            files += rebuild(path + name, root)
        else:
            target = os.path.join(root, path + name)
            os.makedirs(os.path.dirname(target), exist_ok=True)
            with open(target, "wb") as handle:
                handle.write(git_show(f"{args.rev}:{path}{name}"))
            files += 1
    return files


root = os.path.abspath(args.scratch)
os.makedirs(root, exist_ok=True)
count = rebuild("tools/", root)
target = os.path.join(root, MAIN)
os.makedirs(os.path.dirname(target), exist_ok=True)
with open(target, "wb") as handle:
    handle.write(git_show(f"{args.rev}:{MAIN}"))
print(f"     rebuilt {count} files of the pinned tools/ tree and main.py")

env = dict(os.environ, PYTHONPATH=root)
probe = subprocess.run(
    [sys.executable, "-s", "-B", "-c",
     "import inspect, tools; "
     "print(inspect.getsourcefile(tools.Checker)); "
     "print(inspect.getsourcefile(tools.evidence_parser)); "
     "print(inspect.getsourcefile(tools.syr_step))"],
    capture_output=True, text=True, cwd=root, env=env)
print(f"     import probe exit {probe.returncode}")
if probe.returncode:
    print("     " + probe.stderr.strip().splitlines()[-1])
sources = [os.path.relpath(p, root) for p in probe.stdout.split()]
print(f"     sources: {sources}")
check("whole pinned tools package exports the names from harness.py and maps.py",
      probe.returncode == 0 and sources == ["tools/core/harness.py", "tools/core/harness.py",
                                            "tools/core/maps.py"])

shim_env = dict(os.environ, PYTHONPATH=os.path.abspath(args.shim))
for quick, count_expected in ((True, 21), (False, 22)):
    flag = ["--quick"] if quick else []
    pinned = subprocess.run([sys.executable, "-s", "-B", MAIN, *flag],
                            capture_output=True, text=True, cwd=root, env=env)
    shim = subprocess.run([sys.executable, "-s", "-B", target, *flag],
                          capture_output=True, text=True, cwd=root, env=shim_env)
    label = "--quick" if quick else "full"
    print(f"     {label}: pinned-package run exit {pinned.returncode}, shim run exit {shim.returncode}")
    check(f"{label}: exit 0, ALL CHECKS PASS ({count_expected} checks) with the whole pinned package",
          pinned.returncode == 0
          and pinned.stdout.rstrip().endswith(f"ALL CHECKS PASS ({count_expected} checks)"))
    check(f"{label}: transcript equals the shim run's transcript",
          pinned.stdout == shim.stdout and shim.returncode == 0)

if FAILURES:
    print(f"FAILURES: {', '.join(FAILURES)}")
    sys.exit(1)
print("ALL CHECKS PASS")
sys.exit(0)
