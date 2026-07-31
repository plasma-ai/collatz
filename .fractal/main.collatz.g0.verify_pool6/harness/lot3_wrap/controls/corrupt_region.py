#!/usr/bin/env python3
"""Control: corrupt the fixed-cut H2 region multiplier 596 to 595."""

from pathlib import Path
import subprocess
import sys


HARNESS = Path(__file__).resolve().parents[1] / "exact_audit.py"
raise SystemExit(
    subprocess.run(
        [sys.executable, str(HARNESS), "--mutant", "corrupt-region", *sys.argv[1:]]
    ).returncode
)
