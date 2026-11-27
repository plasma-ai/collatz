"""Exact author evidence and finite proof remainder for L1064.

Checks every admissible interior carry in every coprime first-positive
cell with 2<=K<500, using full-conductor divisibility. Also checks the
effective tail inequalities, sparse-polynomial identities, sample exact
norms and all sign/multiplier controls. The infinite tail is proved in
the companion proof using L328's qualified published-source input.

Inputs are generated below; no data assets or optional dependencies.
Uses exact integers, Fraction arithmetic, fraction-free determinants,
and tools.Checker. Expected runtime is a few seconds; full mode only.
From the repository root:
uv run --no-sync python wiki/theory/g0_cycles/L1064_one_carry_mechanical_cycle_exclusion/evidence/main.py
"""

from __future__ import annotations

from fractions import Fraction as F
from math import gcd

from tools import Checker, evidence_parser

checker = Checker(quiet=True)


def require(condition: bool, label: str) -> None:
    """Keep all obligations active under optimized Python."""
    if not checker.check(label, bool(condition)):
        raise ValueError(label)


def mechanical(k: int, a: int) -> list[int]:
    """Construct the lower mechanical exponent word."""
    return [((i + 1) * a) // k - (i * a) // k for i in range(k)]


def rotations(
    word: list[int], multiplier: int = 3, offset: int = 1
) -> tuple[int, list[int]]:
    """Compute the full conductor and all exact rotated numerators."""
    numerator = exponent_sum = 0
    for exponent in word:
        numerator = multiplier * numerator + offset * (1 << exponent_sum)
        exponent_sum += exponent
    delta = (1 << exponent_sum) - multiplier ** len(word)
    require(delta != 0, 'nonzero conductor')
    values = [numerator]
    for exponent in word[:-1]:
        nxt = multiplier * values[-1] + offset * delta
        require(nxt % (1 << exponent) == 0, 'exact rotation division')
        values.append(nxt >> exponent)
    require(
        multiplier * values[-1] + offset * delta == values[0] << word[-1],
        'cyclic recurrence closes',
    )
    require(all(n % 2 for n in values), 'rotation numerators odd')
    return delta, values


def shift(coefficients: list[F], exponent: int) -> list[F]:
    """Multiply by a power of alpha modulo alpha^K=2."""
    k = len(coefficients)
    result = [F(0)] * k
    for i, value in enumerate(coefficients):
        q, r = divmod(i + exponent, k)
        result[r] += value * F(2) ** q
    return result


def normalized_shell(word: list[int]) -> list[F]:
    """Use the mechanical normalization alpha^(K-1), without changing it."""
    k, a = len(word), sum(word)
    coefficients = [F(0)] * k
    prefix = 0
    for i, exponent in enumerate(word):
        q, r = divmod(k * prefix - a * i + k - 1, k)
        coefficients[r] += F(2) ** q
        prefix += exponent
    return coefficients


def norm(coefficients: list[F]) -> int:
    """Exact multiplication-matrix determinant by Bareiss elimination."""
    k = len(coefficients)
    columns = [shift(coefficients, i) for i in range(k)]
    require(
        all(c.denominator == 1 for col in columns for c in col), 'integer norm matrix'
    )
    matrix = [[int(columns[j][i]) for j in range(k)] for i in range(k)]
    sign, previous = 1, 1
    for i in range(k - 1):
        if matrix[i][i] == 0:
            target = next((j for j in range(i + 1, k) if matrix[j][i]), None)
            if target is None:
                return 0
            matrix[i], matrix[target] = matrix[target], matrix[i]
            sign = -sign
        pivot = matrix[i][i]
        for row in range(i + 1, k):
            for col in range(i + 1, k):
                value = matrix[row][col] * pivot - matrix[row][i] * matrix[i][col]
                require(value % previous == 0, 'fraction-free division exact')
                matrix[row][col] = value // previous
            matrix[row][i] = 0
        previous = pivot
    return sign * matrix[-1][-1]


def finite_remainder() -> None:
    """Exhaust every word remaining after the symbolic tail and cell bounds."""
    require(7**9 > 4 * 6**9, 'energy constant valid from K=9')
    require(6**5000 > 1080**10 * 5**5000 * 500**133, 'tail starts at K=500')
    require(6**10 * 500**133 > 5**10 * 501**133, 'tail quotient increases')
    counts = {1: 0, -1: 0}
    cells = 0
    for k in range(2, 500):
        a = (3**k).bit_length()
        if gcd(k, a) != 1:
            continue
        cells += 1
        base = mechanical(k, a)
        delta, ns = rotations(base)
        require(0 < delta < 3**k and k < a < 2 * k, 'coprime first-positive cell')
        require(base[0] == 1 and base[-1] == 2, 'boundary carry classification')
        require(
            (2 * ns[0] - 3 ** (k - 1)) % delta != 0, 'boundary unit certificate check'
        )
        prefix = 0
        for p in range(1, k):
            prefix += base[p - 1]
            term = 3 ** (k - 1 - p) * 2**prefix
            j = k - 1 - (a * p % k)
            require(term % 2 == 0, 'negative carry numerator integral')
            for direction in (1, -1):
                if (base[p] if direction == 1 else base[p - 1]) < 2:
                    continue
                numerator = ns[0] + term if direction == 1 else ns[0] - term // 2
                require(
                    numerator % delta != 0,
                    'full conductor fails to divide changed numerator',
                )
                if direction == 1:
                    require(0 <= j <= a - k - 1, 'positive carry support bound')
                else:
                    require(1 <= k - j <= a - k, 'negative carry support bound')
                if k <= 15:
                    changed = base.copy()
                    changed[p - 1] += direction
                    changed[p] -= direction
                    direct_delta, direct_ns = rotations(changed)
                    require(min(changed) >= 1, 'literal changed word admissible')
                    require(
                        direct_delta == delta and direct_ns[0] == numerator,
                        'direct numerator identity',
                    )
                counts[direction] += 1
    require(cells == 305, 'complete cell count')
    require(counts == {1: 44864, -1: 44559}, 'complete admissible carry counts')
    print(
        'finite remainder:',
        cells,
        'cells,',
        sum(counts.values()),
        'words, no integral survivor',
    )


def sparse_examples() -> None:
    """Compare literal word polynomials with their claimed sparse multiples."""
    cases = [
        (5, 8, 1, 1),
        (5, 8, 4, 1),
        (5, 8, 2, -1),
        (41, 65, 17, 1),
        (41, 65, 32, 1),
    ]
    for k, a, p, direction in cases:
        base = mechanical(k, a)
        word = base.copy()
        word[p - 1] += direction
        word[p] -= direction
        require(min(word) >= 1, 'sample carry admissible')
        delta, ns = rotations(word)
        j = k - 1 - (a * p % k)
        coefficients = normalized_shell(word)
        expected = [F(1)] * k
        expected[j] += 1 if direction == 1 else F(-1, 2)
        require(coefficients == expected, 'literal shell has one changed coefficient')
        f = [x - y for x, y in zip(shift(coefficients, 1), coefficients)]
        if direction == -1:
            f = [2 * x for x in shift(f, -j)]
        target = [F(0)] * k
        target[0] = 1
        if direction == 1:
            target[j] -= 1
            target[j + 1] += 1
        else:
            target[1] -= 1
            target[k - j] += 1
        require(f == target, 'exact sparse compression')
        nf = abs(norm(f))
        require(
            nf > 0 and nf % gcd(ns[0], delta) == 0, 'sample norm retains conductor gcd'
        )
        if (k, a, p, direction) == (5, 8, 1, 1):
            require(
                delta == 13 and ns[0] == 373 and nf == 3,
                'coprime first-test certificate',
            )
            require(min(ns) > delta, 'first-test rotations exceed one')
        if (k, a, p, direction) == (5, 8, 4, 1):
            require(nf == 35 and nf > delta, 'small norm bound needs finite exceptions')
    base = mechanical(41, 65)
    base[0] += 1
    base[-1] -= 1
    coefficients = normalized_shell(base)
    f = [x - y for x, y in zip(shift(coefficients, 1), coefficients)]
    require(f == [0] * 40 + [1], 'boundary monomial collapse')
    print('sparse compression and sample norms checked')


def controls() -> None:
    """Preserve the sign controls and the exact 5x+1 norm comparison."""
    cases = [
        (3, -1, [1, 2], 5),
        (3, -1, [1, 1, 1, 2, 1, 1, 4], 17),
        (3, 1, [1], -1),
        (3, 1, [1, 2], -5),
        (3, 1, [1, 1, 1, 2, 1, 1, 4], -17),
        (5, 1, [1, 1, 5], 13),
        (5, 1, [1, 3, 3], 17),
    ]
    for multiplier, offset, word, start in cases:
        delta, ns = rotations(word, multiplier, offset)
        values = [F(n, delta) for n in ns]
        require(values[0] == start, 'control start')
        require(
            all(x.denominator == 1 and x.numerator % 2 for x in values),
            'integer control orbit',
        )
        if multiplier == 3:
            require(delta < 0, 'sign control fails positive conductor')
        if multiplier == 5 and start == 17:
            base = mechanical(3, 7)
            base[0] -= 1
            base[1] += 1
            require(base == word, '5x+1 control is a single mechanical carry')
            require(
                norm([F(1), F(-1), F(1)]) == 9 and delta == 3,
                'control norm exceeds full conductor',
            )
    print('all sign and multiplier controls retained')


def main() -> int:
    """Run the finite proof remainder and its indexing and control checks."""
    evidence_parser('Exact author evidence for L1064.', quick=False).parse_args()
    finite_remainder()
    sparse_examples()
    controls()
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
