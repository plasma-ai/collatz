"""Check the two finite product bounds for the cycle-site criterion.

From the claim directory run
uv run --no-sync python evidence/main.py

Full mode checks all 8388608 positive odd inputs below 2^24, the
integral grid through 2^512 and the remaining rational inequalities.
Each search for a smaller odd input must finish in 4096 odd returns.
Exhausting this bound without a descent fails the check.

With --quick only odd inputs below 2^16 and the grid through 2^64
are checked. Both modes check the scalar inequalities using the
stated full bounds. Only full mode verifies both complete ranges.
All arithmetic uses integers and fractions. Use Python and the
repository tools package. Allow about a minute for the full run.
The path count and the passage to an integral are paper arguments.
"""

from __future__ import annotations

from array import array
from bisect import bisect_left
from fractions import Fraction
from math import factorial

from tools import Checker, evidence_parser

BASE = 2**24
HORIZON = 512
RETURN_LIMIT = 4096
PRODUCT_SCALE = 2**30
INTEGRAL_SCALE = 10**10
SUBTOTAL = 4368996255


def small_products(chk: Checker, limit: int) -> None:
    """Bound products through the first hit of one by increasing odd input."""
    upper = array('I', [PRODUCT_SCALE])
    longest = 0
    for x in range(3, limit, 2):
        v = x
        h = 0
        for n in range(1, RETURN_LIMIT + 1):
            w = 3 * v + 1
            g = (w & -w).bit_length() - 1
            v = w >> g
            h += g
            if v < x:
                break
        else:
            chk.check(f'First odd descent from {x} within {RETURN_LIMIT} returns', False)
            return

        if not (0 < v < x and v % 2 == 1 and v // 2 < len(upper)):
            chk.check(f'Previously bounded odd site {v} below {x}', False)
            return
        if n > longest:
            longest = n

        # The product to v is v * 2^h / (x * 3^n), including excursions above the cutoff.
        num = (upper[v // 2] * v) << h
        den = 3**n * x
        bound = (num + den - 1) // den
        if not ((bound - 1) * den < num <= bound * den and 1000 * bound < 1254 * PRODUCT_SCALE):
            chk.check(f'Rounded product bound at {x} with numerator {bound}', False)
            return
        upper.append(bound)

    chk.check(
        f'{len(upper)} odd inputs below {limit}, longest descent {longest} odd returns',
        len(upper) == limit // 2 and 0 < longest <= RETURN_LIMIT,
    )
    peak = max(upper)
    site = 2 * upper.index(peak) + 1
    chk.check(f'Product bound below {limit}', 1000 * peak < 1254 * PRODUCT_SCALE)
    if limit == BASE:
        chk.check(f'Maximum numerator {peak} at {site}', (peak, site) == (1345551137, 993))


def multiplicity(span: int, t: int) -> int:
    """Bound units modulo three in one binary class over the given span."""
    count = (span + (1 << t) - 1) >> t
    return (2 * count + 2) // 3


def odd_units(x: int) -> int:
    """Count positive integers at most x in the two unit classes modulo six."""
    return (x + 5) // 6 + (x + 1) // 6


def integral_grid(chk: Checker, horizon: int) -> None:
    """Bound the integral on the grid by rounding each interval upward."""
    grid = [u << a for a in range(19, horizon - 5) for u in range(32, 64)]
    grid.append(1 << horizon)
    chk.check(
        f'Grid from 2^24 through 2^{horizon} with {len(grid) - 1} intervals',
        grid[0] == BASE
        and len(grid) == 32 * (horizon - 24) + 1
        and all(grid[i - 1] < grid[i] for i in range(1, len(grid))),
    )

    # tails[t][j] counts length t words starting with one and having more than j ones.
    tails = [[], [1, 0]]
    for t in range(2, horizon + 2):
        row = tails[-1]
        tails.append([1 << (t - 1)] + [row[j - 1] + row[j] for j in range(1, t)] + [0])
    powers = [3**j for j in range(horizon + 2)]
    counts: list[int] = []
    initial = odd_units(BASE)
    subtotal = 0
    for i, x in enumerate(grid):
        w = odd_units(x) - initial
        m = x.bit_length() - 1
        for t in range(m - 7, m + 2):
            full = multiplicity(x - BASE, t)
            early = multiplicity(x - BASE, t - 6)
            # A return at time h can already be covered by the image count
            # for starts at most floor(x * 2^(h-t)).
            spans = [
                (h, multiplicity(x - max(BASE, x >> (t - h)), h + 1))
                for h in range(t - 6, t)
            ]
            for j in range(2 * t // 3, 6, -1):
                if powers[j] >= 1 << t:
                    continue
                coarse = tails[t][j] * full
                # Every candidate is an independent upper bound. Skipping
                # the rest of this row can only forgo improvements.
                if coarse >= 4 * w:
                    break
                refined = tails[t - 6][j] * early
                for h, count in spans:
                    refined += (tails[h][j - 1] - tails[h][j]) * count
                limit = powers[j] * x * (BASE + 1024) // (BASE << t)
                index = bisect_left(grid, limit)
                if index < i:
                    w = min(w, j + counts[index] + min(coarse, refined))
        counts.append(w)

        if i:
            left = grid[i - 1]
            num = INTEGRAL_SCALE * w * (x - left)
            den = 3 * left * x
            subtotal += (num + den - 1) // den

    chk.check(
        f'Upper counts through 2^{horizon}',
        len(counts) == len(grid) and counts[0] == 0 and min(counts) >= 0,
    )
    if horizon == HORIZON:
        chk.check(f'Integral subtotal numerator {subtotal}', subtotal == SUBTOTAL)
    else:
        chk.check(f'Partial integral numerator {subtotal}', 0 < subtotal <= SUBTOTAL)


def scalar_bounds(chk: Checker) -> None:
    """Check the image correction, the infinite integral and the exponential bound."""
    chk.check(
        'Image correction through odd depth 513',
        (1 + Fraction(1, 3 * BASE)) ** 513 <= 1 + Fraction(1024, BASE),
    )
    rho = Fraction(42, 43)
    chk.check('Small odd count image bound', (3 + Fraction(1, BASE)) ** 39 < (2 * rho) ** 64)
    chk.check('Large odd count word bound', Fraction(5, 4) ** 64 < rho**64 * Fraction(3, 2) ** 39)

    # The first sum comes from k discarded odd inputs and the second from
    # the two exponential counts, starting at k = 513.
    discarded = Fraction(HORIZON + 2, 3 * 2**HORIZON)
    geometric = Fraction(2, 3) * rho ** (HORIZON + 1) / (1 - rho)
    tail = 29 * rho**HORIZON
    chk.check(
        'Integral above the grid',
        geometric == 28 * rho**HORIZON and discarded + geometric < tail,
    )
    u = Fraction(438, 1000)
    chk.check(
        'Log product including one possible initial multiple of three',
        Fraction(1, 3 * BASE) + Fraction(SUBTOTAL, INTEGRAL_SCALE) + tail < u,
    )

    # After the seventh term the successive ratios are at most u/8.
    polynomial = sum(u**j / factorial(j) for j in range(7))
    remainder = u**7 / (factorial(7) * (1 - u / 8))
    high = Fraction(155, 100)
    chk.check('Exponential upper bound', 0 < u < 8 and polynomial + remainder < high)
    chk.check('Full product below two', high * Fraction(1254, 1000) < Fraction(39, 20) < 2)


def main() -> int:
    """Check both finite ranges and the rational comparisons."""
    args = evidence_parser(__doc__).parse_args()
    chk = Checker()
    if args.quick:
        print('Partial check only. Odd inputs below 2^16 and grid through 2^64.', flush=True)
    small_products(chk, 2**16 if args.quick else BASE)
    integral_grid(chk, 64 if args.quick else HORIZON)
    scalar_bounds(chk)
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
