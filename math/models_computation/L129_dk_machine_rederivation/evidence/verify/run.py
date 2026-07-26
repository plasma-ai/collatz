#!/usr/bin/env python3
"""Entry point for the second-route check: runs the frozen L129
third-construction checker (l129_dfa.py) in a scratch cwd and gates
on its printed output — the frozen script prints MATCH/MISMATCH
diffs and leg lines but does not gate its own summary. Requirements:
all nine even-k DP diffs MATCH at (3, +1), the (3, -1) and (5, +1)
minimal-size tables equal the statement's rows exactly, the
trichotomy leg reproduces the first-witness piece, and the
mutation's sabotaged build differs on a positive number of inputs.
Exit 0 = green (~5 s)."""

import ast
import os
import re
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))

# the statement's minimal complete DFA size rows
T3M = {k + 1: v for k, v in enumerate(
    [4, 5, 5, 7, 10, 10, 14, 24, 24, 40, 40, 77])}
T5P = {k + 1: v for k, v in enumerate(
    [4, 4, 6, 6, 11, 11, 21, 21, 21, 51, 51, 109])}

if __name__ == "__main__":
    scratch = tempfile.mkdtemp(prefix="l129_verify_")
    proc = subprocess.run(
        [sys.executable, os.path.join(HERE, "l129_dfa.py")],
        cwd=scratch, capture_output=True, text=True)
    sys.stdout.write(proc.stdout)
    if proc.returncode != 0:
        sys.stderr.write(proc.stderr)
        sys.exit(proc.returncode)
    out = proc.stdout
    bad = []
    if len(re.findall(r"— MATCH$", out, re.M)) != 9 or "MISMATCH" in out:
        bad.append("even-k DP diffs not all MATCH")
    for label, expect in (("(3,-1)", T3M), ("(5,+1)", T5P)):
        m = re.search(re.escape(label) + r" (\{[^}]*\})", out)
        if not m or ast.literal_eval(m.group(1)) != expect:
            bad.append(f"{label} table mismatch")
    if "first inhabited piece: (3, 2, [2])" not in out:
        bad.append("trichotomy first-witness piece missing")
    m = re.search(r"differs on (\d+) of \d+ inputs", out)
    if not m or int(m.group(1)) <= 0:
        bad.append("mutation not caught")
    print(f"l129 second route: {len(bad)} failures")
    for b in bad:
        print(f"   FAIL: {b}")
    sys.exit(1 if bad else 0)
