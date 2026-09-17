#!/usr/bin/env python3
"""L243 attack leg A: filed-evidence reproduction (the earlier batch's blind
reproduction was merged without a verdict; this pins it in the
reviewer's runtime storage). Runs the committed evidence in both modes and
requires exit 0.

Deterministic, stdlib only. Runtime = the filed script's ~0.3 s.
"""

import subprocess
import sys
from pathlib import Path

EV_DIR = Path(__file__).resolve().parents[1]


def main():
    for args, label in ((['--quick'], 'quick'), ([], 'full')):
        r = subprocess.run([sys.executable, 'main.py'] + args,
                           capture_output=True, text=True, cwd=EV_DIR)
        if r.returncode != 0:
            print(f"  [FAIL] filed evidence ({label}) exits nonzero")
            sys.exit(1)
        print(f"  [ok] filed evidence ({label}) exits 0")
    print("L243 leg A: ALL CHECKS PASS (2 checks)")


if __name__ == '__main__':
    main()
