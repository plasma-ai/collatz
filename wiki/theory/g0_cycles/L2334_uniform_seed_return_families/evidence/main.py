"""Uniform seed-return families: exact finite bases for L2334.

Default and --quick both run the full finite bases: 1052 fixed cores with
2700296 proof-derived cylinders, 1435 reference-prefix cylinders, actual
small-height seed closures, and two direct high-return examples. Python
integer arithmetic; no cached files or nonstandard dependencies. Runtime is
normally seconds. The noncomputational reductions are in L2333 and L2334.
Run from the repository root: uv run --no-sync python -O <this path>.
"""
from pathlib import Path
import runpy
import sys
from tools import Checker, evidence_parser

def main() -> int:
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    here = Path(__file__).resolve().parent
    tails = runpy.run_path(str(here / 'util/tails.py'))['RESULT']
    checker.check('all 1052 fixed-core families', tails['families_checked'] == 1052 and not tails['failures'])
    refs = runpy.run_path(str(here / 'util/references.py'))['RESULT']
    checker.check('all reference-prefix finite bases', refs['short_prefix_tests'] == 1435 and not refs['failures'])
    return checker.finish()

if __name__ == '__main__':
    sys.exit(main())
