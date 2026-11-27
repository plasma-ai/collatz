"""Recompute L1119's literal eight-run nonseparation witness.

Run from the repository root with uv run --no-sync python and this path.
Checks primitivity, the cell and reduced denominator, all 351 unordered
phase pairs, and the exact attaining minimum from assets/word.json.
Integer/Fraction arithmetic; dependencies are tools and the retained research
driver. Normally seconds, below 1 GiB. No cached output, private input,
network, Lean, or discovery search. --quick has the same complete coverage.
Explicit checks remain active under Python optimization.
"""
from pathlib import Path
import subprocess
import sys

from tools import Checker, evidence_parser


def main():
    evidence_parser(__doc__).parse_args()
    wiki = Path(__file__).resolve().parents[4]
    driver = wiki/'research/g0_cycles/phase_sensitive_cycle_counting/evidence/main.py'
    flags = ['-'+'O'*sys.flags.optimize] if sys.flags.optimize else []
    result = subprocess.run([sys.executable, *flags, str(driver), '--section', 'nonseparation'], check=False)
    checker = Checker()
    checker.check('L1119 witness re-executed', result.returncode == 0)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
