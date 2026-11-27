"""Complete source-31 207-price exclusion for the linear-growth envelope."""

import sys
from fractions import Fraction as F
from pathlib import Path

from tools import Checker, evidence_parser

ROOT = next(
    p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').is_file()
)
sys.path.insert(
    0,
    str(
        ROOT / 'wiki/theory/g2_divergence/L11328_literal_joint_potential/evidence/util'
    ),
)
from potential_envelope import exclude
from potential_initial import initial


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    first = initial(31)
    checker.check(
        'literal first bank and original floor',
        first['first'] == 8 and first['R'] == F(65, 512) and first['floor_exit'] == 56,
    )
    z = exclude(31, 12, F(775, 3584))
    checker.check(
        'complete necessary local domain',
        (
            z['X'],
            z['depth'],
            z['price_bound'],
            z['primitive_rows'],
            z['source_zero_rows'],
        )
        == (155, 2, 207, 52358, 1),
    )
    checker.check(
        'exact minimum refutes linear credit',
        z['excluded'] and z['box_min_product'] == F(344775739, 1073741824),
    )
    checker.check(
        'two original minimizers',
        {r['ray'] for r in z['box_first_two']} == {(32805, 31621), (2187, -2261)},
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
