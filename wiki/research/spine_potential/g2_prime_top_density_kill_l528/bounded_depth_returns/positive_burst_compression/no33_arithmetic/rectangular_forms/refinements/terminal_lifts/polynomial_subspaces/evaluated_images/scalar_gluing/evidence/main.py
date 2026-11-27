"""Exact finite evidence for complete scalar gluing and real selection.

Checks retained original words, gap rows, complete scalars and Bezout identities,
degree certificates, polynomial divisors, specified odd characters, actual image
prices, small expanded lifts, cancellation witnesses and all local words at
orders 3 through 5. Uses integers, rational numbers and python-flint. Floating
logarithms are descriptive only. No files are written. Full and --quick runs
have identical coverage. See the adjacent index for the command and limitations;
neither a cofinal odd-image supplier nor L528 is certified.
"""

import sys

from util.gluing import small_degrees
from util.replay import constant_division, native_images, polynomial_replays
from util.selection import (
    block_controls,
    cancellation_checks,
    controls,
    elementary,
    local_census,
    replays,
    value_groups,
)

from tools import Checker, evidence_parser


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    native_images()
    checker.check('complete native scalar images and specified odd characters', True)
    polynomial_replays()
    small_degrees()
    checker.check(
        'expanded integral lifts, every 0011 stage and all order-three degree bounds',
        True,
    )
    constant_division()
    checker.check('raw scalar obstruction and paid exact polynomial division', True)
    elementary()
    cancellation_checks()
    replays()
    local_census()
    checker.check(
        'real interval, original cancellation inputs and finite selectors', True
    )
    groups = value_groups()
    checker.check(
        'value-group quantum fails the proposed slab comparison',
        len(groups) == 3
        and all(x['rules_out_discreteness'] for x in groups)
        and [x['numerator_v3'] for x in groups] == [60, 136, 264],
    )
    controls()
    block_controls()
    checker.check(
        'signed-three cycles, native-five controls and the three literal languages',
        True,
    )
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
