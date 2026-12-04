"""Replay the shared full-gcd carry checks and both compressed sign controls for L10125.

Run from the repository root with uv run --no-sync python and this path.
Default and --quick run every listed leg, in a few seconds. Failures propagate.
Dependencies: standard library, tools, and each documented local leg.
"""
import subprocess
import sys
from pathlib import Path

from tools import Checker, evidence_parser

evidence_parser('Replay the shared full-gcd carry checks and both compressed sign controls for L10125.').parse_args()
checker = Checker(quiet=True)
base = Path(__file__).resolve().parent
paths = ['../../L10124_common_coast_phase_packing/evidence/main.py', 'util/sign_controls.py']
for relative in paths:
    target = (base / relative).resolve()
    command = [sys.executable]
    if not __debug__:
        command.append("-O")
    result = subprocess.run(command + [str(target)], check=False)
    if not checker.check(relative, result.returncode == 0):
        raise SystemExit(checker.finish())
raise SystemExit(checker.finish())
