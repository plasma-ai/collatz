"""Check exact real-separation witnesses and finite arithmetic of the proofs.

From the repository root: uv run --no-sync python -O <this path>.
Only integer and Fraction arithmetic is used; no search and no file writes.
The fixed source's unbounded conclusion is proved on construction.md, not
inferred from these finite witnesses. No positive infinite realizer is assumed.
"""

from __future__ import annotations

import json
from collections.abc import Sequence
from fractions import Fraction as F
from functools import reduce
from math import gcd, isqrt, lcm
from pathlib import Path
from typing import TypedDict

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
X = F(512, 729)
T = F(2, 3)
PRIMES = (65537, 1000003)


class Witness(TypedDict):
    """Exact vector and expected mathematical properties from the retained asset."""

    label: str
    kind: str
    word: str
    r: int
    s: int
    u: list[int]
    q: list[int]
    p: list[int]
    D: int
    height: str
    paid: bool
    M: int
    h: int
    exact_order: int


def degree(coefficients: Sequence[int | F]) -> int:
    """Return the actual polynomial degree, with minus one for zero."""
    return max((j for j, value in enumerate(coefficients) if value), default=-1)


def trim(coefficients: list[int]) -> list[int]:
    """Remove only trailing zero coefficients."""
    return coefficients[: degree(coefficients) + 1]


def evaluate(coefficients: Sequence[int | F]) -> F:
    """Evaluate a polynomial at the exact real rational x."""
    value = F(0)
    for coefficient in reversed(coefficients):
        value = value * X + coefficient
    return value


def product_coefficient(q: Sequence[int], b: Sequence[F], j: int) -> F:
    """Compute one coefficient of the denominator times the source series."""
    return sum((q[k] * b[j - k] for k in range(min(j + 1, len(q)))), F(0))


def primitive(coordinates: Sequence[F]) -> list[int]:
    """Clear the whole rational vector and remove its complete integer gcd."""
    denominator = lcm(*(value.denominator for value in coordinates))
    integers = [int(value * denominator) for value in coordinates]
    divisor = reduce(gcd, integers)
    integers = [value // divisor for value in integers]
    if next(value for value in integers if value) < 0:
        integers = [-value for value in integers]
    return integers


def valuation_two(value: int | F) -> int:
    """Compute the two-adic valuation of a nonzero rational exactly."""
    value = F(value)
    if value == 0:
        raise ValueError('valuation of zero is not used')
    numerator, denominator = abs(value.numerator), value.denominator
    return (numerator & -numerator).bit_length() - (
        denominator & -denominator
    ).bit_length()


def normal_residue(counts: list[int], s: int, prime: int) -> int:
    """A nonzero determinant modulo a checked prime proves normality over Q."""
    base = 2 * pow(3, -1, prime) % prime
    matrix = [[pow(base, counts[i + j + 1], prime) for j in range(s)] for i in range(s)]
    determinant = 1
    for j in range(s):
        pivot = next((i for i in range(j, s) if matrix[i][j]), None)
        if pivot is None:
            return 0
        if pivot != j:
            matrix[j], matrix[pivot] = matrix[pivot], matrix[j]
            determinant = -determinant
        determinant = determinant * matrix[j][j] % prime
        inverse = pow(matrix[j][j], -1, prime)
        pivot_row = matrix[j]
        for i in range(j + 1, s):
            row = matrix[i]
            factor = row[j] * inverse % prime
            if factor:
                for k in range(j + 1, s):
                    row[k] = (row[k] - factor * pivot_row[k]) % prime
            row[j] = 0
    return determinant % prime


def power_of_three(j: int) -> int:
    """Return the bit defining the fixed lacunary source."""
    if j < 1:
        return 0
    while j % 3 == 0:
        j //= 3
    return int(j == 1)


def periodic_numerator(h: int) -> list[F]:
    """Construct the full rational numerator of the periodic completion."""
    p = [F(0)] * (2 * h + 4)
    p[0] = p[1] = F(1)
    for j in range(h + 1):
        if power_of_three(j):
            p[2 * j + 1] -= T**j / 3
            p[2 * j + 3] += T ** (j + 1) / 3
    return p


def check_witness(checker: Checker, witness: Witness) -> None:
    """Reconstruct one pair and check all claimed interfaces and certificates."""
    label = witness['label']
    word, r, s, u = witness['word'], witness['r'], witness['s'], witness['u']
    d, n, a = 2 * r, 2 * r + 1, 2 * r + (r + 1) // 2
    valid = (
        r > 0
        and r == (2 * s + 1) // 3
        and len(word) >= max(3 * r, 2 * s - 1)
        and set(word) <= {'0', '1'}
        and len(u) == n
        and all(type(value) is int for value in u)
        and any(u)
    )
    if not checker.check(f'{label}: complete aligned inputs', valid):
        return
    bits = [int(value) for value in word]
    counts = [0]
    for bit in bits:
        counts.append(counts[-1] + bit)
    b = [T**count for count in counts]
    m = min(counts[a - k] - counts[d - k] for k in range(n))
    lift = [
        2 ** (counts[a] - counts[a - k]) * 3 ** (counts[a - k] - m) for k in range(n)
    ]
    q = [lift[k] * u[k] for k in range(n)]
    p = [product_coefficient(q, b, j) for j in range(n)]
    if not checker.check(
        f'{label}: integral numerator', all(value.denominator == 1 for value in p)
    ):
        return
    p = [int(value) for value in p]
    checker.check(
        f'{label}: retained coefficients reconstructed',
        trim(q) == witness['q'] and trim(p) == witness['p'],
    )
    checker.check(
        f'{label}: primitive original centered coordinates', reduce(gcd, u) == 1
    )
    checker.check(
        f'{label}: all contact coefficients vanish',
        all(product_coefficient(q, b, j) == 0 for j in range(d + 1, 3 * r + 1)),
    )
    actual_degree = max(degree(q), degree(p))
    height = max(map(abs, u))
    allowance = n**16 * 3 ** (4 * r) * 729 ** (d - actual_degree)
    checker.check(
        f'{label}: actual degree and centered height',
        actual_degree == witness['D']
        and height == int(witness['height'])
        and actual_degree <= d,
    )
    checker.check(
        f'{label}: actual-degree allowance', (height <= allowance) == witness['paid']
    )
    normal = any(normal_residue(counts, s, prime) != 0 for prime in PRIMES)
    checker.check(f'{label}: nonzero normal Hankel determinant', normal)
    qx, px = evaluate(q), evaluate(p)
    last = len(b) - 1
    partial = evaluate(b)
    low = partial + b[-1] * X ** (last + 1) * T / (1 - T * X)
    high = partial + b[-1] * X ** (last + 1) / (1 - X)
    certificate = qx != 0 and max(abs(qx * low - px), abs(qx * high - px)) < low * abs(
        qx
    )
    checker.check(
        f'{label}: strict real interval for every continuation',
        0 < low <= high and certificate,
    )
    expected_mixed = label != 'multiterm_positive_control'
    checker.check(f'{label}: numerator signs', (min(p) < 0 < max(p)) == expected_mixed)
    if qx == 0:
        return

    if witness['kind'] == 'taylor':
        order = witness['M']
        target = evaluate(b[: order + 1])
        checker.check(
            f'{label}: prescribed rational interpolation and full clearing',
            px == target * qx and primitive([F(value, 1) / qx for value in u]) == u,
        )
        denominator = 3 ** (6 * order + counts[order])
        nu = 9 * (order + 1) + counts[order + 1]
        checker.check(
            f'{label}: exact Taylor denominator and first tail valuation',
            target.denominator == denominator
            and valuation_two(b[order + 1] * X ** (order + 1)) == nu
            and all(valuation_two(b[j] * X**j) > nu for j in range(order + 2, len(b))),
        )
        cleared = 729**actual_degree * qx
        checker.check(
            f'{label}: simultaneous two-prime divisibility',
            cleared.denominator == 1
            and cleared.numerator % denominator == 0
            and valuation_two(cleared)
            >= 9 * (3 * r - order) + counts[a] - counts[order + 1],
        )
        lower_bound = (
            F(2**29, 3**18) ** r
            / n**17
            * F(729, 512) ** order
            * F(3, 2) ** counts[order]
            / 2 ** bits[order]
        )
        checker.check(
            f'{label}: whole-family lower bound on this witness',
            F(height, allowance) >= lower_bound,
        )

    if witness['kind'] == 'periodic':
        h, exact_order = witness['h'], witness['exact_order']
        expected_word = ''.join(
            str(power_of_three(j // 2) if j % 2 == 0 else 1 - power_of_three(j // 2))
            for j in range(len(word))
        )
        checker.check(
            f'{label}: one fixed infinite source and aligned formula',
            word == expected_word
            and power_of_three(h)
            and h >= 3
            and s == 2 * h + 3
            and 3 * r == 4 * h + 6
            and exact_order == 6 * h + 1,
        )
        checker.check(
            f'{label}: model degree and original norm one',
            u == [1, 0, -1] + [0] * (d - 2)
            and lift[2] == T * lift[0]
            and trim(p) == [lift[0] * value for value in periodic_numerator(h)]
            and actual_degree == s
            and height == 1,
        )
        checker.check(
            f'{label}: exact first discrepancy',
            all(product_coefficient(q, b, j) == 0 for j in range(d + 1, exact_order))
            and product_coefficient(q, b, exact_order) == -lift[0] * T ** (3 * h) / 3,
        )
        y = T * X**2
        checker.check(
            f'{label}: positive denominator and analytic tail bound',
            qx == lift[0] * (1 - y)
            and qx > 0
            and X * y ** (3 * h) / (3 * (1 - y)) < X / (3 * (1 - y)) < 1,
        )

    if witness['kind'] == 'multiterm':
        # Positive columns are proportional exactly when these rational tuples coincide.
        columns = [
            tuple(b[j - k] / b[d + 1 - k] for j in range(d + 1, 3 * r + 1))
            for k in range(n)
        ]
        checker.check(
            f'{label}: full absence of any two-term denominator', len(set(columns)) == n
        )
        checker.check(
            f'{label}: multi-term original norm one',
            height == 1 and sum(value != 0 for value in u) > 2,
        )
        checker.check(
            f'{label}: paired finite source',
            all(bits[j] + bits[j + 1] == 1 for j in range(0, len(bits) - 1, 2)),
        )
        if label == 'multiterm_mixed':
            entries = {
                2: 1,
                6: 1,
                10: 1,
                14: 1,
                36: 1,
                50: 1,
                54: 1,
                4: -1,
                24: -1,
                28: -1,
                32: -1,
                38: -1,
                52: -1,
                62: -1,
            }
            checker.check(
                'displayed mixed multi-term vector',
                u == [entries.get(j, 0) for j in range(n)],
            )


def check_proof_arithmetic(checker: Checker) -> None:
    """Check the exact constants in the unbounded proof comparisons."""
    checker.check(
        'normality moduli are primes different from three',
        all(
            prime != 3
            and all(prime % divisor for divisor in range(2, isqrt(prime) + 1))
            for prime in PRIMES
        ),
    )
    checker.check(
        'consumer exponential base is strictly less than one',
        3**18 == 387420489 < 536870912 == 2**29,
    )
    cutoff = 512
    checker.check(
        'Taylor obstruction exceeds K=1,c=0 at r=512',
        2 ** (29 * cutoff - 1) > (2 * cutoff + 1) ** 17 * 3 ** (18 * cutoff),
    )
    checker.check(
        'Taylor obstruction increases for every r at least 512',
        2**29 * 1025**17 > 3**18 * 1027**17,
    )
    first, last = 64, 128
    tail = lambda start: F(3 * (16 * start**2 + 56 * start + 81), 2 ** (start - 1))
    finite = sum((F(3 * (4 * j + 3) ** 2, 2**j) for j in range(first, last)), F(0))
    checker.check(
        'exact countable-union tail arithmetic',
        tail(first) == finite + tail(last) == F(207603, 2**63) < 1,
    )


def main() -> int:
    """Run the full declared check without discovery search or file writes."""
    parser = evidence_parser(__doc__, quick=False)
    parser.parse_args()
    checker = Checker()
    check_proof_arithmetic(checker)
    witnesses = json.loads((HERE / 'assets' / 'witnesses.json').read_text())
    expected = {
        f'taylor_r{r}_{method}' for r in (3, 4, 8) for method in ('one', 'prefix')
    }
    expected |= {f'periodic_h{h}' for h in (3, 9, 27, 81)}
    expected |= {'multiterm_mixed', 'multiterm_positive_control'}
    checker.check(
        'complete retained witness set',
        len(witnesses) == 12
        and {witness['label'] for witness in witnesses} == expected,
    )
    for witness in witnesses:
        check_witness(checker, witness)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
