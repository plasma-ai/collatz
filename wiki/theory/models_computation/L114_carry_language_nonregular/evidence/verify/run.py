#!/usr/bin/env python3
"""Entry point for the second-route check: runs the frozen L114
sweep (l114_sweep.py on carry.py) in a scratch cwd and gates on the
printed summary — the frozen driver asserts per-certificate but
does not gate its own summary. Requirements: every (rig, C) cell
certifies at least the floor its verification round recorded
(27/720/974 at m = 3, 25/214/738 at m = 5, both signs), the
class-growth curve is non-decreasing with real growth (it
saturates at the driver's candidate cap at deep depths), zero
strict-equality
events, and the mutation probes all caught. Exit 0 = green."""

import ast
import os
import re
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))

FLOORS = {}
for m, floors in ((3, (27, 720, 974)), (5, (25, 214, 738))):
    for b in (1, -1):
        for C, f in zip((1, 2, 4), floors):
            FLOORS[(m, b, C)] = f

if __name__ == "__main__":
    scratch = tempfile.mkdtemp(prefix="l114_verify_")
    proc = subprocess.run(
        [sys.executable, os.path.join(HERE, "l114_sweep.py")],
        cwd=scratch, capture_output=True, text=True)
    sys.stdout.write(proc.stdout)
    if proc.returncode != 0:
        sys.stderr.write(proc.stderr)
        sys.exit(proc.returncode)
    def grab(name):
        m = re.search(r"^  " + name + r": (.*)$", proc.stdout, re.M)
        return ast.literal_eval(m.group(1)) if m else None
    sweep = grab("sweep")
    growth = grab("growth")
    events = grab("equality events")
    caught = grab("mutations caught")
    bad = []
    if not sweep or any(sweep.get(cell, 0) < floor
                        for cell, floor in FLOORS.items()):
        bad.append(f"sweep floors not met: {sweep}")
    if (not growth or growth[-1] <= growth[0]
            or any(a > b for a, b in zip(growth, growth[1:]))):
        bad.append(f"growth curve not corroborating: {growth}")
    if events != 0:
        bad.append(f"equality events: {events}")
    if caught is not True:
        bad.append("mutations not caught")
    print(f"l114 second route: {len(bad)} failures")
    for b in bad:
        print(f"   FAIL: {b}")
    sys.exit(1 if bad else 0)
