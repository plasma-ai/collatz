"""Check periodic approximant planes, primitive source transitions and controls.

Domain: fixed starts 27/31 at H=22,55,100,200,400 and source 121's
three-block transition; the declared mechanical and high-drift prefixes;
three native families, periods 3..45, all 73-point triples, and one fixed
ordinary realizer per family through H=138; constant-prefix H=22,55,100;
Mahler's fixed source one; minus-cycle and translated all-odd controls;
fair-survival counts through 400 and the formal positive-drift tail witness.
Arithmetic: integers/Fraction, with log/float summaries never deciding an
identity or strict rational bound. Dependencies: Python standard library,
tools, and the retained ordered_cones/evidence/assets source-pair fixtures.
Run from repository root: uv run --no-sync python <this file>.
Expected full runtime: under two minutes, single-threaded and below 1 GiB.
The default runs all declared checks; no network, solver or private input.
Finite tests prove no unbounded plane supply, algebraicity, native infinite
integer realization, current estimate, or independent verification tier.
"""

import json
import sys
from pathlib import Path

from util import native, periodic
from util.checks import CHECKER

from tools import evidence_parser

HERE = Path(__file__).resolve().parent


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    results = dict(periodic=periodic.run(), native=native.run())
    output = HERE / "output"
    output.mkdir(exist_ok=True)
    (output / "finite_checks.json").write_text(json.dumps(results, indent=2) + "\n")
    print("Recomputed periodic, native, ordinary-source, and control checks.")
    return CHECKER.finish()


if __name__ == "__main__":
    sys.exit(main())
