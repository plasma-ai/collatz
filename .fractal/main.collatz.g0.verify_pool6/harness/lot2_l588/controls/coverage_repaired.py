#!/usr/bin/env python3
"""Control: repair the keeper index's advertised control count."""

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
            "coverage-repaired",
            *sys.argv[1:],
        ]
    ).returncode
)
