"""Recompute phase confinement and sparse-return source tests.

Domain: four declared (P,Q,c0,c1) families; 108 rational phase windows
through word length 32; all 64 periodic six-gap choices per family;
one fixed ordinary source per complete native fixture; exact source-bound
cylinders through 2^30, with direct small-source cross-checks; fixed 27/31
through 400 and translated all-odd H=22,55,100. Coherent basis fixtures
use K=2,10,20,40,44 and twelve returns each. Sixteen complete-content
tests and 48 source exchanges use K=2,10,20,40 and (u,v)=(0,0),(1,3),(4,2).
Arithmetic: integers and Fraction; a floating source-ratio display is never
used to decide a mathematical predicate. Dependencies: Python and tools.
Run from repository root: uv run --no-sync python <this file>.
Expected full runtime: under a minute, single-threaded and below 1 GiB.
Default runs the full grid; no network, private data or cached input.
All finite sources and words are constructed from the exact parameters
in util/; compatible formal terminal phases are explicitly marked.
Finite tests establish neither an infinite positive native history nor
the universal confinement proof nor the missing fixed-cut supplier.
"""

import json
import sys
from pathlib import Path

from util import basis, phase
from util.checks import CHECKER

from tools import evidence_parser

HERE = Path(__file__).resolve().parent


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    results = dict(phase=phase.run(), basis=basis.run())
    output = HERE / 'output'
    output.mkdir(exist_ok=True)
    (output / 'finite_checks.json').write_text(json.dumps(results, indent=2) + '\n')
    print('Recomputed phase, return, ordinary-source and boundary checks.')
    return CHECKER.finish()


if __name__ == '__main__':
    sys.exit(main())
