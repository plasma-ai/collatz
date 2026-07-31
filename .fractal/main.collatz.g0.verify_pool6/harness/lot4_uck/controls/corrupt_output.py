#!/usr/bin/env python3
"""Control: corrupt one committed uck result in the audit model."""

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
            "corrupt-output",
            *sys.argv[1:],
        ]
    ).returncode
)
