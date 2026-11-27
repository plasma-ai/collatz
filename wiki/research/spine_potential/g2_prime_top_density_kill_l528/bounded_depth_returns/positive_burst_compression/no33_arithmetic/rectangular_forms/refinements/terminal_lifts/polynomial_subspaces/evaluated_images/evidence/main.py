"""Exact finite evidence for evaluated polynomial images.

Checks all retained polynomial rows, entire evaluations, native image indices,
degree-45 coefficient saturation, derivative restrictions, paid odd characters,
local counterprofiles, declared multiplier prices and signed/quinary controls.
Uses Python integers and python-flint; printed logarithms are descriptive only.
Full and --quick coverage coincide. No files are written. See the adjacent index
for the command, inputs and limitations; no cofinal supplier is certified.
"""

from __future__ import annotations

import sys

from util.finite_checks import main as finite_checks
from util.images import run as image_checks
from util.local_gluing import run as local_check
from util.multiplier_price import run as multiplier_check

from tools import Checker, evidence_parser


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    image_checks()
    checker.check(
        'native polynomial images, integral preimages and odd characters', True
    )
    finite_checks()
    local_check('tm', 24)
    local_check('tm', 36)
    checker.check(
        'exact local counterprofiles, Gaussian construction and controls', True
    )
    for n in [6, 12, 24, 36]:
        multiplier_check(n)
    checker.check('complete declared odd graph-multiplier prices', True)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
