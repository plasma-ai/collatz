"""Recompute the finite evidence for L1111.

Run from the repository root using uv run --no-sync python and this path.
Complete windows at (8,5), (16,10), (21,13), (27,17), (46,29); all 6300 equal-displacement pairs in the last window; four complete word domains; literal sign and multiplier controls.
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
    command = [sys.executable, *flags, str(target), '--section', 'transport']
    if args.quick:
        command.append('--quick')
    result = subprocess.run(command, check=False)
    checker = Checker()
    checker.check('L1111 finite evidence re-executed', result.returncode == 0)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
