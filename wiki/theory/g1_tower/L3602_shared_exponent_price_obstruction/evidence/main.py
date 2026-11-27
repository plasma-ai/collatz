"""Finite checks of the periodic input to the shared-exponent-price obstruction."""

from collections import Counter
from fractions import Fraction

from tools import Checker, evidence_parser


def main() -> int:
    evidence_parser(__doc__ or '', quick=False).parse_args()
    checker = Checker()
    for multiplier in (3, 5):
        for bits in range(3, 13):
            modulus, period = 1 << bits, 1 << (bits - 2)
            for bank in (1, 7):
                value = bank % modulus
                seen: set[int] = set()
                upper: Counter[int] = Counter()
                for _ in range(period):
                    seen.add(value)
                    upper[(value - 1) >> 3] += 1
                    value = multiplier * value % modulus
                coset = {bank % 8, multiplier * bank % 8}
                valid = (value == bank % modulus and len(seen) == period
                         and {x % 8 for x in seen} == coset
                         and len(upper) == 1 << (bits - 3)
                         and set(upper.values()) == {2})
                checker.check(f'{multiplier}, bank {bank}, modulus 2^{bits}', valid)

    bits, period = 20, 1 << 18
    modulus = 1 << bits
    for bank in (1, 7):
        sums = {8: 0, 12: 0}
        value = bank
        for _ in range(period):
            z = (value - 1) % modulus
            for threshold in sums:
                window = (1 << (threshold + 1)) - 1
                sums[threshold] += sum((z >> low) & window == window
                                       for low in range(3, bits - threshold))
            value = 3 * value % modulus
        checker.check(f'bank {bank}: full period closes', value == bank)
        checker.check(f'bank {bank}: both exact long-window counts', sums == {8: 4608, 12: 160})
        checker.check(f'bank {bank}: the shared price is exceeded',
                      Fraction(sums[8], period) == Fraction(9, 512)
                      and 100 * sums[8] > period)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
