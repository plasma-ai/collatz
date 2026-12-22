"""Bound the two first-meeting probabilities on successive rises.

Run from the claim directory with
uv run --no-sync python evidence/main.py

Both modes reconstruct the two witness classes, the conditional costs
on each, the two family costs and the numerical image cutoffs. They use
integers and fractions and take a few seconds or less. The signed cut,
the control of long visits and the limit argument are on the proof page.
"""

from __future__ import annotations

from collections import Counter
from collections.abc import Iterator
from fractions import Fraction

from tools import Checker, evidence_parser

LEVEL = 11
DEPTH = 36


def signed_offsets() -> Iterator[tuple[int, int]]:
    """Enumerate first arrivals at minus one with at most LEVEL even steps."""
    yield 0, -1
    for c in range(1, 1 << LEVEL, 2):
        v = -c
        if v == -1:
            continue
        evens = 0
        while evens <= LEVEL and v != -1 and (-v << evens) <= (1 << LEVEL):
            if v % 2:
                v = (3 * v + 1) // 2
            else:
                evens += 1
                v //= 2
        if v == -1 and evens <= LEVEL:
            yield evens, -c


def bound(d: int, precision: int, extra: int = 0) -> Fraction:
    """Bound one family on one input class, charging the unresolved prefixes."""
    total = Fraction()
    for h, c in signed_offsets():
        h += extra
        z = ((1 << h) * (d + 1) + c) % (3**precision)
        states = Counter({(0, z): 1})
        for b in range(DEPTH + 1):
            next_states: Counter[tuple[int, int]] = Counter()
            for (j, u), count in states.items():
                modulus = 3 ** max(precision - j, 0)
                if modulus > 1 and u % 3 == 0:
                    continue
                if 3**j > 1 << (b + h):
                    if j < precision:
                        return Fraction(1)
                    total += Fraction(2 * count, 3 ** (j - precision + 1))
                elif b == DEPTH:
                    total += Fraction(
                        2 * 3 ** (precision - 1 + j) * count, 4 ** (b + h)
                    )
                else:
                    next_states[j, 2 * u % modulus] += count
                    if modulus == 1:
                        next_states[j + 1, 0] += count
                    elif u % 3 == 2:
                        next_states[j + 1, (2 * u - 1) // 3] += count
            states = next_states
    tail = Fraction(1, 3 * (1 << LEVEL)) + Fraction(
        2 * 3 ** (precision - 1), 3 * 4**LEVEL
    )
    return total + tail / (4**extra)


def main() -> int:
    """Check the witness classes and all four rational bounds."""
    evidence_parser(__doc__).parse_args()
    chk = Checker()
    chk.check('Binary tail exponent', 100**1000 < 2**967 * 61**610 * 39**390)
    chk.check('Small image exponent', 3**610 < 2**967)
    chk.check('Height exponent', 3**200 < 2**317)
    chk.check(
        'Long visit margin',
        Fraction(967, 1000) * (1 + Fraction(117, 10000))
        < Fraction(98, 100) - Fraction(1, 700),
    )
    chk.check('Tail requires all ten inversions', 2 ** (10 + LEVEL) > 3**10)
    gaps = [2, 2] + [1] * 7
    power = 3 ** (len(gaps) + 1)
    numerator = 0
    for i, gap in enumerate(gaps):
        numerator = (numerator << gap) + 3**i
    chk.check('Witness numerator', numerator == 19427)
    witnesses = {}
    for d in range(4, power, 27):
        z = 8 * d + 5
        y, rem = divmod((z << sum(gaps)) - numerator, 3 ** len(gaps))
        if rem == 0 and y % 3:
            witnesses[d] = y
    chk.check('Two classes and sources', witnesses == {922: 767, 40288: 33535})
    chk.check('First conditional cost', bound(922, 10) < Fraction(75, 1000))
    chk.check('Second conditional cost', bound(40288, 10) < Fraction(22, 1000))
    chk.check(
        'Lower bound at the extra date',
        Fraction(2000 - 75 - 22, 1000 * 2187) > Fraction(87, 100000),
    )
    primary = bound(4, 3)
    secondary = bound(4, 3, 1)
    chk.check('Initial rise', primary < Fraction(144062, 1000000))
    chk.check('Parallel list', secondary < Fraction(8005, 1000000))
    chk.check('Avoidance', 1 - primary - secondary > Fraction(84793, 100000))
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
