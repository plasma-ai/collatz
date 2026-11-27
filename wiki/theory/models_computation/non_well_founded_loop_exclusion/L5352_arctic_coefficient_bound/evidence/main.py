"""Recompute the exact finite trajectory used in the coefficient bound.

Run from the repository root with uv run --no-sync python. Runtime is
below one second. This verifies the finite input and counts, while the
general max-plus path estimate is the written proof.
"""

from __future__ import annotations

from tools import Checker, evidence_parser


def main() -> int:
    """Check the endpoint and both strict-step counts exactly."""
    evidence_parser(__doc__ or '', quick=False).parse_args()
    checker = Checker(quiet=True)
    start = 63728127
    n = start
    even = odd = 0
    seen: set[int] = set()
    for _ in range(1000):
        if n == 1:
            break
        if not checker.check(
            'positive unrepeated trajectory source', n > 1 and n not in seen
        ):
            return checker.finish()
        seen.add(n)
        if n % 2:
            odd += 1
            n = (3 * n + 1) // 2
        else:
            even += 1
            n //= 2
    checker.check('trajectory reaches 1 within the guard', n == 1)
    checker.check('stated parity counts', (even, odd) == (235, 357))
    checker.check('stated binary length', start.bit_length() - 1 == 25)
    checker.check(
        'integer coefficient bounds',
        ((even + odd + 28) // 29, (even + 28) // 29, (odd + 28) // 29) == (21, 9, 13),
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
