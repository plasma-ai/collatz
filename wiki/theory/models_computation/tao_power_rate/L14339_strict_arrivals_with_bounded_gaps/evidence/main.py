"""Check the parameter bounds and the six-gap completion for L14339.

From the repository root run
nice -n 19 uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14339_strict_arrivals_with_bounded_gaps/evidence/main.py

Both modes use the repository tools and standard library, take a few
seconds or less and use only integer and rational comparisons. The tests
cover the cutoff six, bounds valid from seven on, and all six-gap words
over 1 through 6. They do not verify asymptotics or the entropy transfer.
"""

from __future__ import annotations

from fractions import Fraction as F
from itertools import product

from tools import Checker, evidence_parser


def enclose(base: int, exponent: int) -> tuple[F, F]:
    """Bracket base**(-exponent/1000) by neighboring rationals."""
    scale = 10**7
    target = scale**1000
    factor = base**exponent
    low, high = 0, scale
    while high - low > 1:
        mid = (low + high) // 2
        if factor * mid**1000 < target:
            low = mid
        else:
            high = mid
    if not factor * low**1000 < target < factor * high**1000:
        raise ValueError('Failed strict power enclosure')
    return F(low, scale), F(high, scale)


def mass(cap: int, ratio: F) -> F:
    """Sum the unnormalized truncated geometric weights."""
    return sum((ratio**g for g in range(1, cap + 1)), F(0))


def mean(cap: int, ratio: F) -> F:
    """Compute the normalized mean for a finite cutoff."""
    first = sum((g * ratio**g for g in range(1, cap + 1)), F(0))
    return first / mass(cap, ratio)


def check_parameters(chk: Checker) -> None:
    """Check the root brackets and strict inequalities in Section 1."""
    chk.check('logarithm bounds', 2**1584 < 3**1000 < 2**1585)
    for cap, power, above in ((6, 935, True), (6, 936, False), (7, 969, True)):
        low, high = enclose(2, power)
        left, right = enclose(3, 1000 - power)
        chk.check(
            f'root comparison at {cap} gaps and exponent {power}/1000',
            left * mass(cap, low) > 1 if above else right * mass(cap, high) < 1,
        )

    low = enclose(2, 936)[0]
    high = enclose(2, 935)[1]
    chk.check('mean at six', F('1.969') < mean(6, low) < mean(6, high) < F('1.973'))
    high = enclose(2, 969)[1]
    chk.check(
        'means from seven on',
        F('1.944') < mean(7, F(1, 2)) and 1 / (1 - high) < F('2.05'),
    )

    # The endpoints bound t, 1-sigma and D, in that order.
    for name, a, b, c, limit, value in (
        ('six', '1.969', '1.973', '.065', '.0253', '.24'),
        ('seven or more', '1.944', '2.05', '.031', '.0145', '.22'),
    ):
        delta = F(value)
        chk.check(
            f'drift, deficit and induction at {name}',
            (1 + delta) * F('1.585') < F(a)
            and 6 * F('1.585') < 5 * F(a)
            and F(c) * (F(b) - F('1.584')) < F(limit)
            and F('1.56') * F(limit) * (1 + delta) < delta**2,
        )


def check_completions(chk: Checker) -> None:
    """Count every admissible target trit class by duration."""
    modulus = 3**7
    covers = {h: [0] * modulus for h in range(19, 24)}
    count = 0
    for word in product(range(1, 7), repeat=6):
        count += 1
        h = sum(word)
        if h not in covers:
            continue
        numerator = 0
        for i, gap in enumerate(word):
            numerator = (numerator << gap) + 3**i
        inv = pow(2, -h, modulus)
        for trit in (1, 2):
            y = inv * (numerator + trit * 3**6) % modulus
            covers[h][y] += 1

    chk.check('all six-gap words', count == 46656)
    for h, row in covers.items():
        values = [n for y, n in enumerate(row) if y % 3]
        chk.check(
            f'every unit residue has a completion of duration {h}',
            len(values) == 1458 and min(values) == 1 and not any(row[::3]),
        )


def main() -> int:
    """Replay both finite parts in either mode."""
    evidence_parser(__doc__ or 'Check capped gaps.').parse_args()
    chk = Checker()
    check_parameters(chk)
    check_completions(chk)
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
