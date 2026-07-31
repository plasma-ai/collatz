#!/usr/bin/env python3
"""Control: synthesize a committed-engine manifest in the audit model."""

from pathlib import Path
import subprocess
import sys


HARNESS = Path(__file__).resolve().parents[1] / "exact_audit.py"
raise SystemExit(
    subprocess.run(
        [sys.executable, str(HARNESS), "--mutant", "repair-manifest", *sys.argv[1:]]
    ).returncode
)
