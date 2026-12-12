#!/usr/bin/env python3
"""Exact checks for L13778, the law of tilted minima.

Run .venv/bin/python -O followed by this path from the repository root.
Both modes use the shared Checker and integer arithmetic. The full check
takes a few seconds or less. The quick mode shortens the word and clock
ranges. These checks concern the finite inverse formulas, their counting
bound and the smoothing of a clock. They do not check limiting estimates.
"""

from __future__ import annotations

from collections import Counter
from itertools import combinations
from math import comb

from tools.core.harness import Checker, evidence_parser


def require(condition: bool, detail: str) -> None:
    """Keep each obligation active under optimized Python."""
    if not condition:
        raise ValueError(detail)


def inverse_words(limit: int) -> str:
    """Use compositions of the time, with no choice of starting integer."""
    count = 0
    for h in range(1, limit + 1):
        for p in range(1, h + 1):
            seen: set[int] = set()
            modulus = 3**p
            for cuts in combinations(range(1, h), p - 1):
                times = (*cuts, h)
                numerator = sum(3**i << (h - t) for i, t in enumerate(times))
                require(numerator not in seen, 'repeated numerator')
                seen.add(numerator)
                count += 1
                residue = numerator * pow(2, -h, modulus) % modulus
                remainder = residue
                previous = 0
                for t in times:
                    value = (remainder << (t - previous)) - 1
                    require(value % 3 == 0, 'nonintegral inverse')
                    remainder = value // 3
                    previous = t
                require(
                    modulus * remainder == (residue << h) - numerator,
                    'iterated inverse disagrees with the affine formula',
                )
                require(
                    numerator * 3 <= sum(3**i << (h - i) for i in range(1, p + 1)),
                    'offset bound at gaps all one',
                )
            require(len(seen) == comb(h - 1, p - 1), 'word count')
            for q in range(4):
                step = 3 ** (p + q)
                buckets = Counter(value % step for value in seen if value <= 2**h)
                require(
                    all((size - 1) * step <= 2**h for size in buckets.values()),
                    'fixed-total packing with offset at most one',
                )
    return f'{count} compositions through time {limit}, 0 to 3 extra digits'


def clock(limit: int) -> str:
    """Compare twice the variation distance with twice the peak times the shift."""
    count = 0
    for s in range(1, limit + 1):
        cutoff = 6 * s
        # All weights have the common denominator 2^cutoff.
        weights = [comb(h - 1, s - 1) << (cutoff - h) for h in range(s, cutoff + 1)]
        peak = max(weights)
        for shift in range(1, s + 1):
            left = weights + [0] * shift
            right = [0] * shift + weights
            error = sum(abs(x - y) for x, y in zip(left, right, strict=True))
            require(error <= 2 * shift * peak, 'translation bound')
            if shift == 1:
                require(error == 2 * peak, 'unit shift')
            count += 1
    return f'{count} shifts at block lengths 1 to {limit}'


def constants() -> str:
    """Check the strict margins by clearing denominators and squaring."""
    require(3**5 < 2**8, 'upper bound on log two of three')
    require(3**2 > 2**3, 'lower bound on log two of three')
    require(3 * 8 * 128 < 5 * 1000, 'packing with three extra digits per thousand')
    require(19 * 127 * 5 * 1000 > 10 * 128 * 8 * 1003, 'growth on reverse prefixes')
    require(6 * 3**10 < 4**10, 'tail after ten times the word length')
    require((8 - 4) ** 2 > 4 * 3, 'half moment of the offset')
    require(5 * (128 + 4 * 20) < 3 * 4 * 128, 'earlier tilted minimum excluded')
    require(4 * 5 * 500 < 8192 * 2, 'maximum block length lost')
    return 'block sizes, tilt, growth, packing and moments'


def main(argv: list[str] | None = None) -> int:
    """Run both finite identities and the exact checks of constants."""
    args = evidence_parser('Check L13778, the law of tilted minima.').parse_args(argv)
    quick = args.quick
    checks = Checker()
    print(f'L13778 {"quick" if quick else "full"} evidence, exact integers')
    for name, run in (
        ('Inverse words', lambda: inverse_words(9 if quick else 15)),
        ('Clock translations', lambda: clock(12 if quick else 64)),
        ('Constants', constants),
    ):
        try:
            detail = run()
        except ValueError as error:
            checks.check(name, False, str(error))
        else:
            checks.check(f'{name} | {detail}', True)
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
