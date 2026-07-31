#!/usr/bin/env python3
"""Run every independent verifier; stdout is suitable for a transcript."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path


SCRIPTS = (
    "algebraic_decoder_intrinsics.py",
    "spread_natkr.py",
    "positional_predicates.py",
    "finite_reading_impossibility.py",
)


def main() -> int:
    root = Path(__file__).resolve().parent
    ok = True
    for script in SCRIPTS:
        print(f"=== {script} ===", flush=True)
        proc = subprocess.run([sys.executable, str(root / script)], check=False)
        print(f"exit_code={proc.returncode}", flush=True)
        ok &= proc.returncode == 0
    print(("PASS" if ok else "FAIL"), "independent harness battery")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
