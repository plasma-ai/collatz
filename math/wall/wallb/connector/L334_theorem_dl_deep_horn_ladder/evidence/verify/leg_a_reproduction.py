#!/usr/bin/env python3
"""L334 attack leg A: filed-evidence reproduction. Runs the committed
evidence and requires exit 0 with ALL CHECKS PASS; pins the check
count so a silent shrink of the filed suite re-opens adjudication.

Deterministic, stdlib only. Runtime = the filed script's ~3 s.
"""

import re
import subprocess
import sys
from pathlib import Path

EV = Path(__file__).resolve().parents[1] / 'main.py'


def main():
    r = subprocess.run([sys.executable, str(EV)],
                       capture_output=True, text=True)
    if r.returncode != 0:
        print("  [FAIL] filed evidence exits nonzero")
        sys.exit(1)
    print("  [ok] filed evidence exits 0")
    m = re.search(r'ALL CHECKS PASS \((\d+) checks\)', r.stdout)
    if not m:
        print("  [FAIL] filed evidence does not print ALL CHECKS PASS")
        sys.exit(1)
    print("  [ok] filed evidence prints ALL CHECKS PASS")
    if int(m.group(1)) < 31:
        print(f"  [FAIL] filed check count shrank to {m.group(1)} "
              "(was 31) -- re-adjudicate")
        sys.exit(1)
    print(f"  [ok] filed check count {m.group(1)} >= 31 (pinned)")
    print("L334 leg A: ALL CHECKS PASS (3 checks)")


if __name__ == '__main__':
    main()
