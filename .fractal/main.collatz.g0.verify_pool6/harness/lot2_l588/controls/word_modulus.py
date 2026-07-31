#!/usr/bin/env python3
"""Control: solve word residues modulo 2^c instead of 2^(c+1)."""

from pathlib import Path
import subprocess
import sys


HARNESS = Path(__file__).resolve().parents[1] / "exact_audit.py"
raise SystemExit(
    subprocess.run(
        [sys.executable, str(HARNESS), "--mutant", "word-modulus", *sys.argv[1:]]
    ).returncode
)
