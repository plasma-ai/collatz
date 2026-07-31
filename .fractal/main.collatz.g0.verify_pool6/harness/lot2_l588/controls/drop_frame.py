#!/usr/bin/env python3
"""Control: remove the repaired x>X_w first-descent scope."""

from pathlib import Path
import subprocess
import sys


HARNESS = Path(__file__).resolve().parents[1] / "exact_audit.py"
raise SystemExit(
    subprocess.run(
        [sys.executable, str(HARNESS), "--mutant", "drop-frame", *sys.argv[1:]]
    ).returncode
)
