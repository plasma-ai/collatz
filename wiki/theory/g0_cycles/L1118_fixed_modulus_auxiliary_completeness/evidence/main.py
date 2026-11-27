"""Recompute L1118's exact finite certificates and parameter reduction.

Run from the repository root with uv run --no-sync python and this path.
Checks the 10,348 cells below length 400, all 66 indexed exceptional words,
tail base/ratio comparisons, seven long words, two decorated instances,
the two required coefficient fixtures, and six signed/multiplier controls.
Integer/Fraction arithmetic; dependencies are tools and the retained research
driver. Normally seconds, below 1 GiB. Universal clauses rest on the proof;
the L328 tail retains its published-source qualification. No cached output,
network, private input, random search, or Lean is consumed. --quick has the
same finite coverage. Explicit checks also run under Python optimization.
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
    result = subprocess.run([sys.executable, *flags, str(driver), '--section', 'fixed_modulus'], check=False)
    checker = Checker()
    checker.check('L1118 finite evidence re-executed', result.returncode == 0)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
