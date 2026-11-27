"""Check the finite prefix-monotonicity obstruction witness exactly."""

from __future__ import annotations

from itertools import pairwise

from tools import Checker, evidence_parser


def main() -> int:
    """Replay the numerical witness and the incompatible prefix chain."""
    evidence_parser(__doc__ or '', quick=False).parse_args()
    checker = Checker(quiet=True)
    path = [
        27,
        41,
        62,
        31,
        47,
        71,
        107,
        161,
        242,
        121,
        182,
        91,
        137,
        206,
        103,
        155,
        233,
        350,
        175,
        263,
        395,
        593,
        890,
    ]
    for n, m in pairwise(path):
        checker.check(
            f'Collatz edge {n} to {m}',
            n >= 2 and m == (n // 2 if n % 2 == 0 else (3 * n + 1) // 2),
        )
    checker.check('five even inputs', sum(n % 2 == 0 for n in path[:-1]) == 5)
    checker.check('seventeen odd inputs', sum(n % 2 for n in path[:-1]) == 17)
    checker.check(
        'exact five-bit extension', bin(path[-1])[2:] == bin(path[0])[2:] + '11010'
    )
    n = path[0]
    appended = [n]
    for bit in '11010':
        n = 2 * n + int(bit)
        appended.append(n)
    checker.check('prefix chain', appended == [27, 55, 111, 222, 445, 890])
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
