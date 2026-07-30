#!/usr/bin/env python3
"""Aggregating entry point for L592's two evidence legs.

The claim's evidence is composed of two runnable legs, each under the same
contract (deterministic, exit 0 = green):

  endpoint_law/main.py         the W-uniform endpoint bridge law: bridge
                               identities, telescope brackets, the u = 1
                               face, the multi-pd coefficient cap, budget
                               countermodels, schedules, mutations.
  height_recursion_law/main.py (H-REC)/(H-DROP), the derived caps
                               (2.5)/(2.6), the certified K_M / H_0^M / K_1
                               threshold collisions, five mutations.

This driver's only job is to run every leg and fail if any fails.
Expected runtime: a few minutes, dominated by the saturation skeletons.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

LEGS = ("endpoint_law", "height_recursion_law")


def main() -> int:
    here = Path(__file__).resolve().parent
    failures = []
    for leg in LEGS:
        print(f"=== leg: {leg} ===", flush=True)
        proc = subprocess.run(
            [sys.executable, "main.py"], cwd=here / leg)
        print(f"=== leg: {leg} exit {proc.returncode} ===", flush=True)
        if proc.returncode != 0:
            failures.append(leg)
    if failures:
        print("RESULT RED  failing legs:", ", ".join(failures))
        return 1
    print("RESULT GREEN  both legs passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
