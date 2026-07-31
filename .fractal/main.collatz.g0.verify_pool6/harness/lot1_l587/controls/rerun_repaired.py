#!/usr/bin/env python3
"""Control: model a tree-preserving, honestly labelled evidence rerun."""

from pathlib import Path
import subprocess
import sys


HARNESS = Path(__file__).resolve().parents[1] / "exact_audit.py"
raise SystemExit(
    subprocess.run([sys.executable, str(HARNESS), "--mutant", "rerun"]).returncode
)
