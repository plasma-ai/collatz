"""Check the moving grid, the reciprocal tail and the strict predecessor loss.

Run from the claim directory with
uv run --no-sync python evidence/main.py

Use exact integers and fractions, the Python standard library and the
repository tools. Expect a few seconds for the full check. Compare all
grid jumps for n from 5 through 12 and all tail sources for n from 1
through 8 at s in {1, 3, 9, 27/2, 27}. Test both predecessors at every
positive z prime to three through 64 with zero through six earlier steps.
With --quick use grid dates 5, 6 and 12, tail dates through 4, heads
through 12 and at most two earlier steps. These finite checks give no
limiting estimate and test no escaping orbit or additional cycle.
"""

from __future__ import annotations

from bisect import bisect_right
from fractions import Fraction
from itertools import pairwise
from math import ceil

from tools import Checker, evidence_parser

SCALES = (Fraction(1), Fraction(3), Fraction(9), Fraction(27, 2), Fraction(27))
Entry = tuple[int, int, Fraction]


def grid(n: int) -> tuple[bool, bool, bool]:
    """Compare signed endpoint weights in each cell with adjacent crossing sums."""
    cap = 2**n
    size = cap << (n // 6)
    points = [Fraction(i, size) for i in range(cap, size)]
    values = [Fraction()] * len(points)
    jumps = [Fraction()] * size
    lower_tie = upper_tie = False
    for x in range(1, cap + 1, 2):
        y, power = x, 1
        upper = Fraction(1)
        for _ in range(n):
            if y % 2:
                upper *= Fraction(3 * y, 3 * y + 1)
                power *= 3
                y = (3 * y + 1) // 2
            else:
                y //= 2
        if y % 2 == 0:
            continue
        lower = upper * Fraction(3 * y, 3 * y + 1)
        weight = Fraction(1, x)
        # Count exactly the grid points in (lower, upper].
        left = bisect_right(points, lower)
        right = bisect_right(points, upper)
        lower_tie |= left > 0 and points[left - 1] == lower
        upper_tie |= right > 0 and points[right - 1] == upper
        for i in range(left, right):
            values[i] += weight
        # Each endpoint belongs to the cell closed on its left.
        jumps[size * x * power // (cap * y)] += weight
        jumps[size * x * 3 * power // (cap * (3 * y + 1))] -= weight
    direct = [a - b for a, b in pairwise(values)]
    return direct == jumps[cap:-1], lower_tie, upper_tie


def direct_tail(n: int, s: Fraction) -> list[Entry]:
    """Find each source, its parity word and its reciprocal by forward iteration."""
    cap = 2**n
    threshold = s / (1 + s)
    rows = []
    # A crossing requires x < s times the sum of the odd corrections
    # 2**i / 3**(J_i + 1) through i=n. Their sum is less than cap.
    for x in range(cap + 1, ceil(cap * s)):
        y, word = x, 0
        upper = Fraction(1)
        for i in range(n):
            if y % 2:
                word += 1 << i
                upper *= Fraction(3 * y, 3 * y + 1)
                y = (3 * y + 1) // 2
            else:
                y //= 2
        if y % 2 and upper * Fraction(3 * y, 3 * y + 1) < threshold <= upper:
            rows.append((x, word, Fraction(1, x)))
    return rows


def lattice_tail(n: int, s: Fraction) -> list[Entry]:
    """Average reciprocal lattice weights over all words with an odd next step."""
    cap = 2**n
    rows = []
    for word in range(cap):
        power, offset = 1, 0
        for i in range(n):
            if word & (1 << i):
                power *= 3
                offset = 3 * offset + (1 << i)
        # The terminal numerator power*x + offset equals cap modulo 2*cap.
        residue = (cap - offset) * pow(power, -1, 2 * cap) % (2 * cap)
        scale = s / power
        correction = Fraction(offset, cap)
        first = max(cap + 1, ceil(cap * scale * correction))
        stop = ceil(cap * scale * (correction + Fraction(1, 3)))
        first += (residue - first) % (2 * cap)
        for x in range(first, stop, 2 * cap):
            u = Fraction(x, cap)
            rows.append((x, word, (1 / u) / cap))
    return sorted(rows)


def strict(z: int, steps: int) -> dict[int, int]:
    """Index powers of three by strict incoming sources at tilt 1/128."""
    row = {z: 1}
    for j in range(1, steps + 1):
        bound = z**128 << j
        previous = {}
        for y, power in row.items():
            if (2 * y) ** 128 > bound:
                previous[2 * y] = power
            odd, rem = divmod(2 * y - 1, 3)
            if rem == 0 and odd**128 > bound:
                previous[odd] = 3 * power
        row = previous
    return row


def predecessors(z: int, limit: int) -> bool:
    """Check both extensions of each strict row and the resulting loss bound."""
    choices = [b for b in range(3, 9) if (z << b) % 9 in (4, 7)]
    if len(choices) != 2:
        return False
    for b in choices:
        w = ((z << b) - 1) // 3
        if w % 2 == 0 or w % 3 == 0:
            return False
        for j in range(limit + 1):
            row = strict(z, b + j)
            sources = strict(w, j)
            if any(row.get(x) != 3 * power for x, power in sources.items()):
                return False
            loss = sum(
                Fraction(1, x) - Fraction(power, z << (b + j))
                for x, power in row.items()
            )
            if loss < sum(Fraction(1, x * (3 * w + 1)) for x in sources):
                return False
    return True


def main() -> int:
    """Compare the two crossing counts and test the strict row injection."""
    args = evidence_parser(__doc__).parse_args()
    dates = (5, 6, 12) if args.quick else range(5, 13)
    tails, heads, steps = (4, 12, 2) if args.quick else (8, 64, 6)
    if args.quick:
        print(
            f'Quick mode checks grid dates {dates}, tails through {tails}, '
            f'heads through {heads} and up to {steps} earlier steps.'
        )
    chk = Checker()
    lower_tie = upper_tie = False
    for n in dates:
        matches, lower, upper = grid(n)
        chk.check(f'All signed grid jumps at n={n}', matches)
        lower_tie |= lower
        upper_tie |= upper
    chk.check('Both endpoint types occur on the grid', lower_tie and upper_tie)
    for n in range(1, tails + 1):
        for s in SCALES:
            chk.check(
                f'Tail sources, words and reciprocal weights at n={n}, s={s}',
                direct_tail(n, s) == lattice_tail(n, s),
            )
    failures = [z for z in range(1, heads + 1) if z % 3 and not predecessors(z, steps)]
    chk.check(
        f'Both strict predecessor injections and losses through z={heads}',
        not failures,
        f'First differing heads {failures[:5]}',
    )
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
