#!/usr/bin/env python3
"""Control: exchange the two transport multipliers."""

from pathlib import Path
import subprocess
import sys


HARNESS = Path(__file__).resolve().parents[1] / "exact_audit.py"
raise SystemExit(
    subprocess.run(
        [sys.executable, str(HARNESS), "--mutant", "swap-transport", *sys.argv[1:]]
    ).returncode
)
