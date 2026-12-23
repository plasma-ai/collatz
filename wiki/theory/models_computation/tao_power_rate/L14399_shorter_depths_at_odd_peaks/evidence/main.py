"""Check the occupation and cycle bounds for the shorter odd depth.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14399_shorter_depths_at_odd_peaks/evidence/main.py

Allow about ten seconds with Python and the repository tools. Full mode
uses integers and fractions for the grid from 2^71 to 2^512, the tail
comparisons and every placement of the minimum in a block of 306 sites.
With --quick the grid subtotal is an input. Neither mode tests orbits
below 2^71 or the reduction of the peak criterion to these estimates.
"""

from __future__ import annotations

from bisect import bisect_left
from fractions import Fraction

from tools import Checker, evidence_parser

BASE = 2**71
HORIZON = 512
SCALE = 10**10
SUBTOTAL = 622296008
BLOCK = 306


def multiplicity(span: int, length: int) -> int:
    """Bound the units in one residue modulo 2^length in this interval."""
    count = (span + (1 << length) - 1) >> length
    return (2 * count + 2) // 3


def grid(chk: Checker) -> int:
    """Integrate upper counts, rounding each interval up in units of 1/SCALE."""
    # Row t at index j counts words starting odd with more than j odd bits.
    rows = [[], [1, 0]]
    for t in range(2, HORIZON + 2):
        previous = rows[-1]
        inner = [a + b for a, b in zip(previous, previous[1:])]
        rows.append([1 << (t - 1), *inner, 0])

    points = [k << m for m in range(66, HORIZON - 5) for k in range(32, 64)]
    points.append(1 << HORIZON)
    chk.check(
        'Ordered grid including both endpoints',
        len(points) == 14113
        and points[0] == BASE
        and points[-1] == 2**512
        and all(x < y for x, y in zip(points, points[1:])),
    )
    powers = [3**j for j in range(HORIZON + 2)]
    bounds = [0]
    subtotal = 0
    for i, x in enumerate(points[1:], 1):
        best = (x + 2) // 3 - (BASE + 2) // 3
        m = x.bit_length() - 1
        for t in range(m - 7, m + 2):
            full = multiplicity(x - BASE, t)
            short = multiplicity(x - BASE, t - 6)
            split = [
                (t - k, multiplicity(x - max(BASE, x >> k), t - k + 1))
                for k in range(1, 7)
            ]
            for j in range(bisect_left(powers, 1 << t) - 1, 0, -1):
                coarse = rows[t][j] * full
                if coarse >= 4 * best:
                    break
                limit = powers[j] * x * (BASE + 1024) // (BASE << t)
                index = bisect_left(points, limit)
                if index >= i:
                    continue
                refined = rows[t - 6][j] * short
                for h, count in split:
                    refined += (rows[h][j - 1] - rows[h][j]) * count
                best = min(best, j + bounds[index] + min(coarse, refined))
        bounds.append(best)
        left = points[i - 1]
        denominator = 3 * x * left
        subtotal += (SCALE * best * (x - left) + denominator - 1) // denominator
    return subtotal


def block_minimum() -> int:
    """Round the least dyadic rescaling of each power of three down."""
    terms = []
    for r in range(1 - BLOCK, BLOCK):
        power = 3 ** abs(r)
        bits = power.bit_length()
        if r < 0:
            value = (10**6 << bits) // power
        else:
            value = (10**6 * power) >> (bits - 1)
        terms.append(value)
    return min(sum(terms[k : k + BLOCK]) for k in range(BLOCK))


def main() -> int:
    """Compare the distinct segment and repeated cycle bounds exactly."""
    args = evidence_parser(__doc__).parse_args()
    chk = Checker()
    factor = 1 + Fraction(1, 3 * BASE)
    chk.check('Initial unit count is exact', BASE % 6 == 2)
    chk.check('Grid image factor', factor**513 <= 1 + Fraction(1024, BASE))
    if args.quick:
        print('Partial check. Assuming the grid subtotal.')
        subtotal = SUBTOTAL
    else:
        subtotal = grid(chk)
        chk.check('Grid subtotal', subtotal == SUBTOTAL, str(subtotal))

    rho = Fraction(42, 43)
    chk.check('Binary word tail', Fraction(5, 4) ** 64 < rho**64 * Fraction(3, 2) ** 39)
    chk.check('Small images', (3 + Fraction(1, BASE)) ** 39 < (2 * rho) ** 64)
    chk.check('Final sites in the tail', Fraction(514, 2**512) < rho**512)
    upper = Fraction(subtotal, SCALE) + 29 * rho**512 + Fraction(1, 3 * BASE)
    chk.check('Distinct odd departures', upper < Fraction(624, 10000))

    minimum = block_minimum()
    chk.check('Least rounded block sum', minimum == 440739522, str(minimum))
    mean = Fraction(minimum, BLOCK * 10**6) / factor**BLOCK
    lower = (Fraction(13, 100) - Fraction(BLOCK, BASE)) * mean / (3 + Fraction(1, BASE))
    chk.check('Cycle departures', lower > Fraction(62414, 10**6))
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
