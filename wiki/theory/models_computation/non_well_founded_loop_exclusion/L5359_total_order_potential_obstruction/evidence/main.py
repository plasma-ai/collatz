"""Check the finite witnesses for the total-order interpretation obstruction."""

from __future__ import annotations

from itertools import pairwise

from tools import Checker, evidence_parser


def main() -> int:
    """Check both trajectories and the exact insertion after the leading unit."""
    evidence_parser(__doc__ or '', quick=False).parse_args()
    checker = Checker(quiet=True)
    for path, even, odd in [
        ([6, 3, 5, 8, 4, 2, 1], 4, 2),
        ([27, 41, 62, 31, 47, 71, 107], 1, 5),
    ]:
        for n, m in pairwise(path):
            checker.check(
                f'Collatz edge {n} to {m}',
                n >= 2 and m == (n // 2 if n % 2 == 0 else (3 * n + 1) // 2),
            )
        checker.check(
            'even inputs on segment', sum(n % 2 == 0 for n in path[:-1]) == even
        )
        checker.check('odd inputs on segment', sum(n % 2 for n in path[:-1]) == odd)
    checker.check('word for 6', bin(6)[3:] == '10')
    checker.check('word for 27', bin(27)[3:] == '1011')
    checker.check(
        'leading insertion identity', bin(107)[3:] == bin(6)[3:] + bin(27)[3:]
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
