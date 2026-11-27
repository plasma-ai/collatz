"""Complete 305-case integer remainder for L1070, with no logarithm estimates.

For each proper arc length tau of (K,A)=(306,485), compute the least c
with 2^c>3^tau and reject its complementary conductor. Larger c only
worsen the complement. Runtime below one second. From repository root:
uv run --no-sync python wiki/theory/g0_cycles/L1070_positive_conductor_split_crossing_obstruction/evidence/main.py
"""

from __future__ import annotations

from tools import Checker, evidence_parser


def main() -> int:
    """Run the full declared evidence and propagate every failure."""
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker(quiet=True)
    k, a = 306, 485
    checker.check('positive conductor', 2**a > 3**k)
    checker.check('half-step correction threshold', 2**a < 2 * 3**k)
    count = 0
    for tau in range(1, k):
        value = 3**tau
        c = value.bit_length()
        checker.check(
            f'least positive-conductor exponent at {tau}', 2 ** (c - 1) < value < 2**c
        )
        checker.check(
            f'complement fails at {tau}', a - c >= 0 and 2 ** (a - c) < 3 ** (k - tau)
        )
        count += 1
    checker.check('every proper arc tested', count == 305)
    print(
        'Complete exact remainder:', count, 'proper arc lengths; all integer c covered.'
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
