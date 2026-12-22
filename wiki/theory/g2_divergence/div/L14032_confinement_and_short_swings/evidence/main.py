"""Check the strip rate enclosures at C = 39/4, 10, 41 and 42.

Run from the claim directory with
uv run --no-sync python evidence/main.py

Allow a few seconds. The only dependencies are the standard library and
the repository evidence harness. The --quick run checks only C = 39/4.

Both modes count paths at depths 59 and 60 and enclose the integrals of
the extreme log count ratios by integer and rational arithmetic. The
passage from those integrals to the limiting rate and the transfer to
integer orbits are separate mathematical arguments.
"""

from __future__ import annotations

from collections.abc import Iterator
from fractions import Fraction
from itertools import pairwise
from math import ceil, floor

from tools import Checker, evidence_parser

DEPTH = 60
BITS = 48
SCALE = 1 << 220

# Each row gives C, the outward bounds in billionths, the threshold and
# whether the entire enclosure must lie below that threshold.
ROWS = (
    (Fraction(39, 4), (666_665_436, 666_665_437), Fraction(2, 3), True),
    (Fraction(10), (672_398_319, 672_398_320), Fraction(2, 3), False),
    (Fraction(41), (832_207_186, 832_207_218), Fraction(5, 6), True),
    (Fraction(42), (833_580_633, 833_580_673), Fraction(5, 6), False),
)


def log_floor(x: Fraction, base: int) -> int:
    """Return the floor of 2**BITS times the logarithm of x in this base."""
    if not 1 <= x <= base:
        raise ValueError(f'{x} lies outside [1, {base}]')
    if x == base:
        return 1 << BITS

    # Squaring doubles the remaining logarithm. Divide by the base
    # exactly when the next bit is one, rounding both endpoints outwards.
    low, high = floor(x * SCALE), ceil(x * SCALE)
    result = 0
    for bit in range(1, BITS + 1):
        low = low * low // SCALE
        high = -((-high * high) // SCALE)
        result *= 2
        if low >= base * SCALE:
            result += 1
            low //= base
            high = -((-high) // base)
        elif high >= base * SCALE:
            raise ArithmeticError(f'Undecided bit {bit} of log base {base} of {x}')
    return result


def cuts(limit: Fraction) -> list[Fraction]:
    """Partition z = 3**u at every change of allowed levels through DEPTH."""
    edges = {Fraction(1), Fraction(3)}
    for i in range(DEPTH + 1):
        # At date i the possible heights are z * 3**j / 2**i.
        for wall in (Fraction(1), limit):
            z = wall * (1 << i)
            while z >= 3:
                z /= 3
            edges.add(z)
    return sorted(edges)


def growth(z: Fraction, limit: Fraction) -> Iterator[Fraction]:
    """Give the depth 60 to depth 59 count ratio for each starting level."""
    start = z.numerator
    while start * limit.denominator <= z.denominator * limit.numerator:
        paths = {start: 1}
        for i in range(1, DEPTH + 1):
            # The heights at date i share denominator z.denominator * 2**i.
            # The two steps multiply the numerator by one or three.
            denominator = z.denominator << i
            upper = denominator * limit.numerator // limit.denominator
            children: dict[int, int] = {}
            for height, count in paths.items():
                for child in (height, 3 * height):
                    if denominator <= child <= upper:
                        children[child] = children.get(child, 0) + count
            if i == DEPTH:
                yield Fraction(sum(children.values()), sum(paths.values()))
            paths = children
        start *= 3


def enclose(limit: Fraction) -> tuple[Fraction, Fraction]:
    """Integrate the lower and upper log increments over the phase u."""
    low, high = 0, 0
    for left, right in pairwise(cuts(limit)):
        # All counts are constant inside the cell. Its width in u is
        # log base three of right / left. Both factors are nonnegative.
        ratios = list(growth((left + right) / 2, limit))
        width = log_floor(right / left, 3)
        low += width * log_floor(min(ratios), 2)
        high += (width + 1) * (log_floor(max(ratios), 2) + 1)
    scale = 1 << (2 * BITS)
    return Fraction(low, scale), Fraction(high, scale)


def main() -> int:
    """Check the outward rounding and the strict threshold comparisons."""
    args = evidence_parser(__doc__).parse_args()
    rows = ROWS[:1] if args.quick else ROWS
    chk = Checker()
    for limit, expected, threshold, below in rows:
        low, high = enclose(limit)
        bounds = floor(low * 10**9), ceil(high * 10**9)
        chk.check(
            f'The bounds for C = {limit} are {expected} in billionths',
            low <= high and bounds == expected,
            f'Computed {bounds}',
        )
        side = 'below' if below else 'above'
        chk.check(
            f'The rate for C = {limit} is strictly {side} {threshold}',
            high < threshold if below else low > threshold,
        )
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
