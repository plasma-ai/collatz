# evidence: entry
"""Finite scope checks for q-ary bounds, quadratic lowering and real coding.

Domain: two exact q-ary lattices, 66 retained linear rows, 37 retained
quadratic/control rows, all 8190 native words of lengths 1..12, ten length
512 words and 256 integer Mobius maps. Exact integers and rationals;
python-flint and adjacent corpus helpers. Runtime under two minutes,
single-threaded. No quick mode; no infinite-source or density conclusion.
"""

import random
import sys
from fractions import Fraction as F
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'util'))
import scope


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    check = Checker()
    scalar = scope.qary([1, 1, 1], 0, 3)
    check.check(
        'a larger source does not force a smaller q-ary lattice minimum',
        scalar['content'] == 159383551 and scalar['basis'] == [[2097152]],
    )
    rng = random.Random(11242)
    metric = scope.qary([rng.randrange(2) for _ in range(16)], 8, 8)
    ys = scope.alg.native(metric['word'])
    ratio = F(sum(y * y for y in ys[:9]), (ys[0] + 1) ** 2) / F(243, 128) ** 16
    check.check(
        'the Euclidean transverse bound needs its own norm factor',
        metric['content'] == 1 and ratio > F(1384, 1000),
    )
    rows = scope.linear_fixtures()
    check.check(
        '66 linear rows pay source, conductor and ordinary/complementary lifts',
        rows['checked'] == rows['useful'] == 66,
    )
    quadratic = scope.quadratic_fixtures()
    counts = quadratic['counts']
    check.check(
        'all 37 lowered quadratic rows lie outside the linear q-ary window lattice',
        counts['outside_linear_qary'] == 37
        and counts['useful'] == 29
        and counts['zero_at_actual_source'] == 8
        and not counts.get('inside_linear_qary', 0),
    )
    fixture = quadratic['first_nonmembership']
    check.check(
        'the exact native nonmembership witness remains at its unchanged source',
        fixture['linear'] == [-73808, 38976, 1985553, -1045952]
        and fixture['linear_windows'] == [-1006976, 865793, 978577, 1950721]
        and fixture['source'] == '29373335653196416'
        and fixture['value'] == '-7413650458973044736',
    )
    overlap = scope.overlap_tests()
    check.check(
        '8190 complete native histories use intervals for every continuation',
        overlap['short']
        == {'histories': 8190, 'inside': 4517, 'outside': 69424, 'undetermined': 16371},
    )
    check.check(
        'the no-triples real separation has its exact positive margin',
        overlap['no_triples_margin'] == '54636689/3486784401',
    )
    mobius = scope.mobius_tests()
    check.check(
        'all 256 centered Mobius pullbacks pay every place',
        len(mobius['mobius']) == 256,
    )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
