#!/usr/bin/env python3
"""Control: delete the wrap pair (q-1,0) normal-form case."""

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
            "drop-pair-last-case",
            *sys.argv[1:],
        ]
    ).returncode
)
