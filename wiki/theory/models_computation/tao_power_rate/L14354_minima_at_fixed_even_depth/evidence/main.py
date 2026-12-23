"""Check the finite comparisons for minima at fixed even depth.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14354_minima_at_fixed_even_depth/evidence/main.py
Both modes take a few seconds or less. Use Python integers, rational prices
and the repository harness. Replay four adjacent minima, the 499 odd targets
from 3 to 999 at depths 1 to 10, five competing words and the 4926 possible
small off-cycle numerators. The proof gives the reduction for arbitrary
lengths and the transfer to positive records.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import product

from tools import Checker, evidence_parser


def advance(record: int, denominator: int = 1) -> tuple[int, int]:
    """Advance record/denominator, returning the next numerator and exponent."""
    value = (record + denominator) // 2
    k = 0
    while value % 2 == 0:
        value = 3 * (value // 2)
        k += 1
    return value, k


def histories(target: int, h: int) -> list[tuple[int, int]]:
    """Enumerate the complete inverse level with each source's odd count."""
    level = [(target, 0)]
    for _ in range(h):
        parents = []
        for z, count in level:
            value = 2 * z
            while True:
                parents.append((value - 1, count))
                if value % 3:
                    break
                value = 2 * (value // 3)
                count += 1
        level = parents
    return level


def winner(target: int, h: int) -> tuple[int, int, int]:
    """Replay the entire level by shortcut steps, then minimize its prices."""
    prices = {}
    for y, j in histories(target, h):
        x, count = y - 1, 0
        for _ in range(h):
            if x <= 0 or x % 2:
                raise ValueError('Invalid even departure')
            x //= 2
            while x % 2:
                x = (3 * x + 1) // 2
                count += 1
        price = Fraction(y * 3**j, 2**j)
        if (x + 1, count) != (target, j) or price in prices:
            raise ValueError('Incorrect inverse history or duplicate price')
        prices[price] = (y, j)
    return *prices[min(prices)], len(prices)


def adjacent(target: int, h: int) -> tuple[int, ...]:
    """Compare winners at h and h-1, checking the bounds and switch cases."""
    y, a, longer = winner(target, h)
    z, b, shorter = winner(target, h - 1)
    m, unit = 0, z
    while unit % 3 == 0:
        m += 1
        unit //= 3
    d = a - b
    if d < m:
        raise ValueError('Odd count difference below the ternary valuation')
    r = 2 ** (d + 1) * z - 3**d * y
    image, k = advance(y)
    if not 2 ** (d - m) * 3**m <= r <= 3**d:
        raise ValueError('Failed adjacent comparison')
    if image == z:
        if not (k == d == m and r == 3**d):
            raise ValueError('Failed direct comparison')
    elif d < 3 or r == 3**d or (d == 3 and r not in (13, 15, 21)):
        raise ValueError('Failed switch restriction')
    return longer, shorter, y, z, a, b, d, m, k, r


def minima(check: Checker) -> None:
    """Test the witness rows and all small odd targets."""
    for target, h, expected in [
        (23, 8, (38, 25, 313, 529, 7, 4, 3, 0, 0, 13)),
        (278175, 8, (87, 56, 108415, 411639, 16, 11, 5, 1, 6, 51)),
        (33501, 9, (107, 69, 17407, 99139, 17, 11, 6, 0, 9, 89)),
        (47, 10, (70, 44, 1213, 10369, 9, 2, 7, 0, 0, 1633)),
    ]:
        result = adjacent(target, h)
        check.check(f'target {target} at depth {h}', result == expected, str(result))
    count = 0
    for target in range(3, 1000, 2):
        for h in range(1, 11):
            adjacent(target, h)
            count += 1
    check.check('499 targets at ten depths', count == 4990)


def offset(word: tuple[int, ...]) -> Fraction:
    """Compose the affine word at zero."""
    value = Fraction(0)
    for k in word:
        value = (value + 1) * Fraction(3**k, 2 ** (k + 1))
    return value


def competitors(check: Checker) -> None:
    """Check all five substitutions on the affine maps."""
    pairs = [
        (
            (2,) * 5 + (1, 1, 1, 2, 2, a, b),
            (0, 0, 15, 1, 2, 0, 0, 1, 0, a, 0, b - 1),
        )
        for a, b in product((1, 2), repeat=2)
    ]
    pairs.append(
        ((2,) * 5 + (1, 1, 2, 2, 1, 1, 2), (0, 0, 15, 1, 1, 2, 1, 1, 0, 0, 0, 0))
    )
    for word, rival in pairs:
        j = sum(rival)
        check.check(
            f'offset gain for {word}',
            len(word) == len(rival) == 12
            and j == sum(word) + 1
            and offset(rival) - offset(word) == Fraction(3**j, 2 ** (12 + j)),
        )


def cycle(check: Checker) -> None:
    """Follow every small odd numerator until it leaves or repeats."""
    points = (7395, 8163, 9027, 9999)
    for w, z, k in zip(points, points[1:] + points[:1], (2, 2, 2, 1), strict=True):
        check.check(f'cycle step at {w}', advance(w, -139) == (z, k))

    count, longest = 0, 0
    for start in range(141, 9999, 2):
        if start in points:
            continue
        w, seen = start, set()
        while w > 139 and w not in seen:
            if w in points or len(seen) == 45:
                raise ValueError(f'Cycle entry or unfinished check from {start}')
            seen.add(w)
            w, _ = advance(w, -139)
        count += 1
        longest = max(longest, len(seen))
    check.check(
        'complete off-cycle count and maximum length', (count, longest) == (4926, 45)
    )


def main() -> int:
    """Run the complete calculation in either mode."""
    evidence_parser(__doc__ or 'Check fixed even depths.').parse_args()
    check = Checker()
    minima(check)
    competitors(check)
    cycle(check)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
