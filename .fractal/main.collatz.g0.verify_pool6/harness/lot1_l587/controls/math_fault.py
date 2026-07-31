#!/usr/bin/env python3
"""Control: replace the j=4 conductor by 1 in the direct census."""

from pathlib import Path
import subprocess
import sys


HARNESS = Path(__file__).resolve().parents[1] / "exact_audit.py"
raise SystemExit(
    subprocess.run([sys.executable, str(HARNESS), "--mutant", "math"]).returncode
)
