#!/usr/bin/env python3
"""Control: synthesize a tier-1 L618 filing-time ledger row."""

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
            "promote-l618",
            *sys.argv[1:],
        ]
    ).returncode
)
