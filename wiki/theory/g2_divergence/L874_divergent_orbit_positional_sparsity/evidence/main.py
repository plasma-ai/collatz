"""Exact finite controls for L874; default and --quick agree.

Run from the repository root with uv run --no-sync python and this path.
Uses stdlib integers/fractions and tools.Checker; writes no files and
runs in a few seconds. Covers odd x<2^16, leading words of length <=16,
and four 40-step odd-point prefixes. These finite checks support the
algebra and language covers, not the infinite distribution theorem.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import pairwise
from math import comb

from tools import Checker, evidence_parser


def valuation(x: int) -> int:
    """Return v_2(x) for a positive integer."""
    return (x & -x).bit_length() - 1


def odd_step(x: int) -> tuple[int, int]:
    """Return the next odd point and the number of divisions by two."""
    y = 3 * x + 1
    v = valuation(y)
    return y >> v, v


def carry_columns(a: int, b: int) -> set[int]:
    """Compute outgoing carries directly by binary column addition."""
    result: set[int] = set()
    incoming = 0
    column = 0
    while a or b or incoming:
        outgoing = ((a & 1) + (b & 1) + incoming) // 2
        if outgoing:
            result.add(column)
        incoming = outgoing
        a >>= 1
        b >>= 1
        column += 1
    return result


def double_zeros(word: str) -> int:
    """Count overlapping occurrences, so 000 contains two."""
    return sum(a == b == '0' for a, b in pairwise(word))


def main() -> int:
    """Report every obligation and return a nonzero exit on failure."""
    evidence_parser(__doc__).parse_args()
    checks = Checker()
    geometry = kummer = cover = zero_equivalence = cylinders = True
    positive_defects = zero_defects = endpoints = tested = 0
    for x in range(1, 2**16, 2):
        tested += 1
        word = bin(x)[2:]
        length = x.bit_length()
        depth = valuation(x + 1)
        columns = carry_columns(2 * x, x + 1)
        defect = length - depth + 1 - len(columns)
        next_x, _ = odd_step(x)
        geometry &= (
            depth in columns
            and columns <= set(range(depth, length + 1))
            and defect == sum(k not in columns for k in range(depth + 1, length + 1))
        )
        kummer &= len(columns) == 2 * x.bit_count() + 1 - depth - next_x.bit_count()
        cover &= defect >= double_zeros(word)
        zero_equivalence &= (defect == 0) == ('00' not in word)
        positive_defects += defect > 0
        zero_defects += defect == 0
        for k in range(1, min(length, 8) + 1):
            a = x >> (length - k)
            mantissa = Fraction(x, 2 ** (length - 1))
            low = Fraction(a, 2 ** (k - 1))
            high = Fraction(a + 1, 2 ** (k - 1))
            cylinders &= low <= mantissa < high and a == int(word[:k], 2)
            endpoints += mantissa == low
    checks.check('all 32768 odd values below 2^16 were tested', tested == 32768)
    checks.check(
        'direct carries lie in t..L and realize E as noncarry columns', geometry
    )
    checks.check('direct carries agree with the digit-sum Kummer identity', kummer)
    checks.check('E dominates the overlapping 00 count', cover)
    checks.check('E=0 exactly for the canonical 00-free word', zero_equivalence)
    checks.check(
        'both zero and positive defects occur',
        positive_defects > 0 and zero_defects > 0,
    )
    checks.check(
        'leading cylinders include the left and exclude the right endpoint',
        cylinders and endpoints > 0,
    )
    checks.check(
        'overlapping zeros and the top carry are retained',
        double_zeros('10001') == 2 and carry_columns(6, 4) == {2},
    )

    zero_counts = pair_bounds = True
    excluded = False
    for k in range(1, 17):
        words = [bin(a)[2:] for a in range(2 ** (k - 1), 2**k)]
        m, leftover = divmod(k - 1, 2)
        for cap in range(4):
            bounded_zeros = sum(word.count('0') <= cap for word in words)
            exact_zeros = sum(comb(k - 1, j) for j in range(min(cap, k - 1) + 1))
            bounded_pairs = sum(double_zeros(word) <= cap for word in words)
            pair_cover = 2**leftover * sum(
                comb(m, j) * 3 ** (m - j) for j in range(min(cap, m) + 1)
            )
            zero_counts &= bounded_zeros == exact_zeros
            pair_bounds &= bounded_pairs <= pair_cover <= 2 ** (k - 1)
            excluded |= bounded_pairs < pair_cover < 2 ** (k - 1)
    checks.check('bounded-zero prefix count is the stated binomial sum', zero_counts)
    checks.check(
        'disjoint-pair cover bounds overlapping 00 for k<=16, K<=3', pair_bounds
    )
    checks.check(
        'pair cover is a strict, nonvacuous cover in the checked range', excluded
    )

    products = positive_error = True
    for seed in (1, 27, 703, 6171):
        x = seed
        product = Fraction(1)
        exponent = 0
        for count in range(1, 41):
            product *= 1 + Fraction(1, 3 * x)
            x, v = odd_step(x)
            exponent += v
            products &= Fraction(x, seed) == Fraction(3**count, 2**exponent) * product
            positive_error &= product > 1
    checks.check('exact finite product underlying the logarithmic recurrence', products)
    checks.check(
        'dropping the positive logarithmic correction changes the identity',
        positive_error,
    )
    checks.check(
        'the fixed point one has nonvanishing correction 1+1/(3x)=4/3',
        odd_step(1) == (1, 2) and 1 + Fraction(1, 3) == Fraction(4, 3),
    )
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
