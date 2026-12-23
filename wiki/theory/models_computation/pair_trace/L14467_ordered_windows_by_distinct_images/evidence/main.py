"""Check the image count and ordered windows of L14467.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/pair_trace/L14467_ordered_windows_by_distinct_images/evidence/main.py

Both modes check every finite case using integers and exact fractions.
The proof gives the covering argument and the extension to all dates.
"""

from __future__ import annotations

from fractions import Fraction

from tools import Checker, evidence_parser

WIDTH = 16
STRIPS = 29
LIMIT = STRIPS * 3**9 - 1
CUTOFF = 300
SLOPE = Fraction(197, 1000)
ERROR = 33000


def image_bound(checker: Checker) -> None:
    """Count progressions within one block, then find their closest lower levels."""
    levels: list[set[int]] = [set() for _ in range(WIDTH + 1)]
    for m in range(1, (1 << WIDTH) + 1):
        x = m
        odds = 0
        for _ in range(WIDTH):
            if x % 2:
                x = (3 * x + 1) // 2
                odds += 1
            else:
                x //= 2
        levels[odds].add(x)

    count = sum(map(len, levels))
    checker.check('progressions', count == 19275)
    coefficient = Fraction(count)
    for k, row in enumerate(levels):
        checker.check(
            f'first representatives at level {k}', all(1 <= y <= 3**k for y in row)
        )
        for y in row:
            for i in reversed(range(k)):
                if 1 + (y - 1) % 3**i in levels[i]:
                    coefficient -= Fraction(1, 3 ** (k - i))
                    break
    checker.check('block coefficient', coefficient == Fraction(38551, 3))
    checker.check('image slope', coefficient <= SLOPE * (1 << WIDTH))
    checker.check('rounding allowance', count + coefficient <= ERROR)


def advance(row: dict[int, int]) -> dict[int, int]:
    """Keep the greatest odd count at each new endpoint."""
    result = {}
    for x, odds in row.items():
        if x % 2:
            x = (3 * x + 1) // 2
            odds += 1
        else:
            x //= 2
        if odds > result.get(x, -1):
            result[x] = odds
    return result


def tail(j: int) -> Fraction:
    """Sum the cumulative image bound at deficits from ten onwards."""
    return 3 * SLOPE * j * Fraction(3, 4) ** 10 + Fraction(ERROR, 4**10)


def main() -> int:
    """Check every short window, then the cutoff for both parities."""
    evidence_parser('Check the distinct image bound and 29 strips.').parse_args()
    checker = Checker()
    image_bound(checker)
    profile = dict.fromkeys(range(1, LIMIT + 1), 0)
    windows = 0
    largest = (Fraction(0), 0, 0)
    for n in range(1, CUTOFF):
        profile = advance(profile)
        active = []
        for h in range(1, n + 1):
            power = 3**h
            if power <= 1 << n:
                continue
            j = power.bit_length() - n
            if j <= STRIPS:
                active.append(((j * power - 1) >> n, h, j))

        # Increasing h gives increasing right endpoints.
        upper = active[-1][0]
        rows = sorted((x, o) for x, o in profile.items() if x <= upper)
        total = 0
        pos = 0
        for bound, h, j in active:
            while pos < len(rows) and rows[pos][0] <= bound:
                total += 4 ** rows[pos][1]
                pos += 1
            extra = Fraction(bound, 4**10)
            if n >= WIDTH:
                extra = min(extra, tail(j))
            largest = max(largest, (Fraction(total, 4**h) + extra, n, h))
            windows += 1

    checker.check('window count', windows == 5051)
    checker.check(
        'largest bound', largest[0] < 1 and largest[1:] == (48, 48), str(largest)
    )
    for n, expected in [(300, {1: 175, 2: 177}), (301, {1: 177, 2: 176})]:
        profile = advance(profile)
        checker.check(f'profile at {n}', profile == expected)
        checker.check(
            f'odd count margin at {n}', 3 ** (max(profile.values()) + 8) <= 2**n
        )
    checker.check('late windows', tail(STRIPS) + Fraction(2, 4**8) < 1)
    checker.check('last complete length', (3**49).bit_length() - 49 == STRIPS)
    checker.check('next length', (3**50).bit_length() - 50 > STRIPS)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
