#!/usr/bin/env python3
"""Control: replace the unsupported closure sentence by prospective language."""

from pathlib import Path
import subprocess
import sys


HARNESS = Path(__file__).resolve().parents[1] / "exact_audit.py"
raise SystemExit(
    subprocess.run(
        [
            sys.executable,
            str(HARNESS),
            "--mutant",
            "qualify-l328",
            *sys.argv[1:],
        ]
    ).returncode
)
