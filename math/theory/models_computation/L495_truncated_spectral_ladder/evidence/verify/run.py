#!/usr/bin/env python3
"""Entry point for the second-route check: runs the frozen L495
checker's `p1` phase -- the full statement grid (all 44 rungs:
squarefree chi, Sturm-isolated dominant root, primitivity at every
rung, strict envelope in two forms, strict rung monotonicity, the
per-rung gap at all 12 shared flagship rungs, slope-1/2
m-independence) -- in a scratch cwd and gates on its violations
list, which the frozen script prints but never exits on. The `orig`
phase (interpolating rungs E = 11..15 and the 53/84 spot ladder)
and the `mut` phase (see the harness-bug disclosure on the index)
remain runnable by hand. Exit 0 = zero violations."""

import json
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))

if __name__ == "__main__":
    scratch = tempfile.mkdtemp(prefix="l495_verify_")
    proc = subprocess.run(
        [sys.executable, os.path.join(HERE, "l435.py"), "p1"],
        cwd=scratch, capture_output=True, text=True)
    if proc.returncode != 0:
        sys.stdout.write(proc.stdout)
        sys.stderr.write(proc.stderr)
        sys.exit(proc.returncode)
    out = json.loads(proc.stdout)
    viol = out.get("violations", ["missing violations key"])
    print(f"l435 second route (p1): {len(viol)} violations")
    for v in viol:
        print(f"   FAIL: {v}")
    sys.exit(1 if viol else 0)
