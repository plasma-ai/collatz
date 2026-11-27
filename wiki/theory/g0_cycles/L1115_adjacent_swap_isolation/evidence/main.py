"""Recompute the finite evidence for L1115.

Run from the repository root using uv run --no-sync python and this path.
Checks all cyclic adjacent swaps of the named long path and six controls, all canonical interval lifts, and absence of every swap edge in the complete 192-start (35,20) family.
Exact integer/Fraction arithmetic, with checked int64 bounds where used.
Dependencies: the repository tools and retained phase-sensitive driver.
Normally under one minute, below 1 GiB. No network, private input or cached
success output is consumed. This is finite author evidence, not review.
"""
from pathlib import Path
import subprocess
import sys

from tools import Checker, evidence_parser


def main():
    args = evidence_parser(__doc__).parse_args()
    wiki = Path(__file__).resolve().parents[4]
    target = wiki/'research/g0_cycles/phase_sensitive_cycle_counting/evidence/main.py'
    flags = ['-' + 'O'*sys.flags.optimize] if sys.flags.optimize else []
    command = [sys.executable, *flags, str(target), '--section', 'swaps']
    if args.quick:
        command.append('--quick')
    result = subprocess.run(command, check=False)
    checker = Checker()
    checker.check('L1115 finite evidence re-executed', result.returncode == 0)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
