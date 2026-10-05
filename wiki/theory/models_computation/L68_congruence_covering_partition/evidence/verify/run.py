#!/usr/bin/env python3
"""Entry point for the second-route check: re-runs the frozen L68
verification pipeline (l68.py main/layer2/mutation and l68d.py) in
a scratch cwd and diffs each leg's JSON output against the pinned
verification record (expected_*.json). Exact equality is the gate —
the pinned records embody the repaired statement's content,
including the intentionally-FALSE set-system identity flags
(G_partition_map_equal, X_map_equal_k16) whose witnesses the
statement pins. Exit 0 = green."""

import json
import os
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))

LEGS = [
    ("l68.py", ["main"], "expected_main.json"),
    ("l68.py", ["layer2"], "expected_layer2.json"),
    ("l68.py", ["mutation"], "expected_mutation.json"),
    ("l68d.py", [], "expected_l68d.json"),
]


def main():
    scratch = tempfile.mkdtemp(prefix="l68_verify_")
    for script in ("aut.py", "l68.py", "l68d.py"):
        shutil.copy(os.path.join(HERE, script), scratch)
    failures = []
    for script, args, expected in LEGS:
        label = " ".join([script] + args)
        proc = subprocess.run(
            [sys.executable, script] + args,
            cwd=scratch, capture_output=True, text=True)
        if proc.returncode != 0:
            failures.append(f"{label}: exit {proc.returncode}")
            sys.stderr.write(proc.stderr)
            continue
        got = json.loads(proc.stdout)
        with open(os.path.join(HERE, expected)) as f:
            want = json.load(f)
        if got == want:
            print(f"[ok] {label}: output matches the pinned record")
        else:
            failures.append(f"{label}: output differs from the "
                            "pinned record")
    print(f"l68 second route: {len(LEGS)} legs, "
          f"{len(failures)} failed")
    for msg in failures:
        print(f"   FAIL: {msg}")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
