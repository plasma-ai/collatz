#!/usr/bin/env python3
"""Run all four independent wave-1 verifier legs."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path


HERE = Path(__file__).resolve().parent
LEGS = (
    "leg_c0chain.py",
    "leg_propw.py",
    "leg_psilock.py",
    "leg_thmq.py",
)


def main() -> int:
    failures = 0
    for leg in LEGS:
        print(f"=== {leg} ===", flush=True)
        completed = subprocess.run([sys.executable, str(HERE / leg)], check=False)
        if completed.returncode:
            failures += 1
            print(f"LEG_FAILURE {leg} returncode={completed.returncode}", flush=True)
    print(f"LEGS={len(LEGS)} FAILURES={failures}", flush=True)
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
