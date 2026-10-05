#!/usr/bin/env python3
"""Machine evidence for the walk_survival_reformulation lead.

Two legs, exact integer arithmetic, no third-party dependencies, pure
stdout:

* the reverse-reading mechanism, by full enumeration of every word at
  every tau <= 12 (util/mechanism_check.py);
* the census re-derivation, scanning integer walk-survival records and
  comparing them against L564's committed min-off-stem column, with the
  identity's y < 3^tau side condition implemented in the comparison
  (util/check_walk_reformulation.py).
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

UTIL = Path(__file__).resolve().parent / "util"

LEGS = ("mechanism_check.py", "check_walk_reformulation.py")


def main() -> int:
    failed = 0
    for leg in LEGS:
        proc = subprocess.run(
            [sys.executable, str(UTIL / leg)], text=True, capture_output=True
        )
        sys.stdout.write(proc.stdout)
        if proc.stderr:
            sys.stderr.write(proc.stderr)
        failed += proc.returncode != 0
        print()
    print(f"ALL CHECKS {'PASS' if not failed else 'FAIL'} (2 legs)")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
