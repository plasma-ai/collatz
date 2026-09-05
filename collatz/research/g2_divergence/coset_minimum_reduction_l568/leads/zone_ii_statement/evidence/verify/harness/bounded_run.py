#!/usr/bin/env python3
"""Hard wall-clock wrapper for run_all.py."""

from __future__ import annotations

import argparse
import os
import subprocess
import sys
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--seconds", type=int, required=True)
    args = parser.parse_args()
    if args.seconds <= 0:
        parser.error("--seconds must be positive")
    here = Path(__file__).resolve().parent
    try:
        completed = subprocess.run(
            ["nice", "-n", "15", sys.executable, "run_all.py"],
            cwd=here,
            timeout=args.seconds,
            env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1"},
        )
    except subprocess.TimeoutExpired:
        print(f"ZONE-II VERIFIER HARNESS: TIMEOUT after {args.seconds} seconds")
        return 124
    return completed.returncode


if __name__ == "__main__":
    raise SystemExit(main())
