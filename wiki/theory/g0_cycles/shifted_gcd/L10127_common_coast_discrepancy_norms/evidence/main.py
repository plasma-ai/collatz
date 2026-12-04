"""Replay both exact norm and selected-root legs for L10127.

Run from the repository root with uv run --no-sync python and this path.
Default and --quick run every listed leg, in a few seconds. Failures propagate.
Dependencies: standard library, tools, and each documented local leg.
"""
import subprocess
import sys
from pathlib import Path

from tools import Checker, evidence_parser

evidence_parser('Replay both exact norm and selected-root legs for L10127.').parse_args()
checker = Checker(quiet=True)
base = Path(__file__).resolve().parent
paths = ['util/norms.py', 'util/selected_root.py']
for relative in paths:
    target = (base / relative).resolve()
    command = [sys.executable]
    if not __debug__:
        command.append("-O")
    result = subprocess.run(command + [str(target)], check=False)
    if not checker.check(relative, result.returncode == 0):
        raise SystemExit(checker.finish())
raise SystemExit(checker.finish())
