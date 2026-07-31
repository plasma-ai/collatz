#!/usr/bin/env python3
"""Control: make the two homes map D(C) to different conductors."""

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
            "diverge-conductor",
            *sys.argv[1:],
        ]
    ).returncode
)
