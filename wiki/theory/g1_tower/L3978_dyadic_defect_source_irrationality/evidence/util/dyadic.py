"""Exact finite checks for complete-head cyclotomic content and dyadic defects."""

# ruff: noqa: E402
from __future__ import annotations

import math
import sys
from fractions import Fraction
from pathlib import Path

ROOT = next(
    p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').is_file()
)
sys.path.insert(
    0,
    str(
        ROOT
        / 'wiki/theory/g1_tower/L3975_period_two_source_irrationality/evidence/util'
    ),
)
import certificates as prior
from flint import fmpq_mat, nmod_mat, nmod_poly

sh = prior.sh
require = prior.require
PRIME = 1000000007


def choose2(n: int) -> int:
    """Return the integer binomial coefficient."""
    return n * (n - 1) // 2


def is_dyadic(n: int) -> bool:
    """Recognize the positive powers of two, including one."""
    return n > 0 and (n & (n - 1)) == 0


def modq(x: object) -> int:
    """Reduce a rational whose denominator is prime to the test prime."""
    return int(x.p) % PRIME * pow(int(x.q) % PRIME, -1, PRIME) % PRIME


def order(poly: nmod_poly) -> int:
    """Return the order of a nonzero modular polynomial."""
    require(bool(poly), 'nonzero modular determinant')
    return next(i for i, x in enumerate(poly) if x)


def small_moment(p: int, c: int) -> int:
    """Return the lower formal-Q order of a two-mode moment minor."""
    return sum(
        -choose2(j // 2 + 2) + (c + 2 * (p - 1 - j)) * (j // 2 + 1) for j in range(p)
    )


def q_bound(n: int, c: int) -> int:
    """Minimize the proved mixed-minor coefficient bound."""
    t = 2 * n - 1
    return min(
        small_moment(n - j, c + 2 * j) + j * (choose2(c + j - 1) - choose2(t))
        for j in range(n + 1)
    )


def bareiss(matrix: list[list[nmod_poly]]) -> nmod_poly:
    """Take an exact polynomial determinant, checking every division."""
    matrix = [row[:] for row in matrix]
    n = len(matrix)
    previous = nmod_poly([1], PRIME)
    sign = 1
    for k in range(n - 1):
        if not matrix[k][k]:
            nxt = next(i for i in range(k + 1, n) if matrix[i][k])
            matrix[k], matrix[nxt] = matrix[nxt], matrix[k]
            sign = -sign
        pivot = matrix[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                numerator = pivot * matrix[i][j] - matrix[i][k] * matrix[k][j]
                quotient, remainder = divmod(numerator, previous)
                require(not remainder, 'exact polynomial Bareiss division')
                matrix[i][j] = quotient
        previous = pivot
    return sign * matrix[-1][-1]


def cyclotomics(limit: int) -> dict[int, nmod_poly]:
    """Build cyclotomic polynomials by exact division of Q^d-1."""
    q = nmod_poly([0, 1], PRIME)
    polynomials = {}
    for d in range(1, limit + 1):
        polynomial = q**d - 1
        for e in range(1, d):
            if d % e == 0:
                polynomial, remainder = divmod(polynomial, polynomials[e])
                require(not remainder, 'exact cyclotomic construction')
        polynomials[d] = polynomial
    return polynomials


def formal_divisors(n: int, c: int) -> dict[str, object]:
    """Check the claimed divisors on actual-parameter modular polynomials."""
    require(is_dyadic(n), 'dyadic order')
    last = c + 2 * n - 2
    q = nmod_poly([0, 1], PRIME)
    r, z0, z1, d0, d1 = map(modq, (sh.csk.R, *sh.csk.zs, *sh.csk.cs))
    slopes, intercepts = [nmod_poly([1], PRIME)], [nmod_poly([], PRIME)]
    e = 0
    for k in range(last):
        e += int(is_dyadic(k))
        g = pow(r, e, PRIME) * (d0 * pow(z0, k, PRIME) + d1 * pow(z1, k, PRIME)) % PRIME
        slopes.append(q**k * slopes[-1])
        intercepts.append(q**k * (intercepts[-1] - g))
    b = q_bound(n, c)
    divisor = q**b
    for d, polynomial in cyclotomics((n - 1) // 3).items():
        divisor *= polynomial ** (n - 3 * d)
    samples = list(range(n + 1)) if n <= 8 else [0, 1]
    orders = []
    for x in samples:
        matrix = [
            [x * slopes[c + i + j] + intercepts[c + i + j] for j in range(n)]
            for i in range(n)
        ]
        determinant = bareiss(matrix)
        quotient, remainder = divmod(determinant, divisor)
        require(not remainder and bool(quotient), 'both formal coefficient divisors')
        orders.append(order(determinant))
    return {
        'N': n,
        'c': c,
        'prime': PRIME,
        'Q_bound': b,
        'cyclotomic_degree': divisor.degree() - b,
        'samples': samples,
        'modular_orders': orders,
        'all_modular_X_coefficients_tested': len(samples) == n + 1,
    }


def source_price(n: int, c: int) -> dict[str, object]:
    """Rebuild the original polynomial, source valuation and every Taylor order."""
    m, e = 4 * n, (2 * n).bit_length()
    last = c + 2 * n - 2
    original_defect = sh.defect

    def defect(k: int, name: str) -> int:
        if name == 'pow2':
            return int(is_dyadic(k))
        if name == 'pow2reference':
            return int(is_dyadic(k) and k <= 2 * n)
        return original_defect(k, name)

    sh.defect = defect
    try:
        heads, count = [sh.Q(0)], 0
        for k in range(last + 1):
            count += defect(k, 'pow2')
            f = (
                sh.csk.R**count
                * sh.csk.q ** choose2(k)
                * sum(d * a**k for d, a in zip(sh.csk.cs, sh.csk.zs))
            )
            heads.append(heads[-1] + f)

        def determinant(x: object) -> object:
            return fmpq_mat(
                n,
                n,
                [
                    sh.csk.q ** (-choose2(c + i + j))
                    * (27 * x + 35 + 16 * sh.csk.C7 * heads[c + i + j])
                    for i in range(n)
                    for j in range(n)
                ],
            ).det()

        raw_coefficients = [
            (n - j) * e
            + prior.moment_order(n - j, c)
            - 10 * sum(choose2(c + 2 * i) for i in range(n - j, n))
            for j in range(n + 1)
        ]
        terms = [
            v + j * (e + 5 * m * m + 33 * m) for j, v in enumerate(raw_coefficients)
        ]
        require(
            terms.count(min(terms)) == 1, 'finite case has unique actual Taylor minimum'
        )
        row = prior.price(determinant, n, 11 * n + min(terms), 'pow2')
        coefficients = [int(x) for x in row['coefficients']]
        require(
            all(x > 0 for x in coefficients), 'positive finite original coefficients'
        )
        common = sh.valuation(int(row['least_denominator']), 2) - sh.valuation(
            int(row['full_gcd']), 2
        )
        predicted = [common + 11 * (n - j) + v for j, v in enumerate(raw_coefficients)]
        bits = max(8192, max(predicted) + 1024)
        modulus = 1 << bits
        source = sh.source(bits, 'pow2reference')
        actual = []
        for j in range(n + 1):
            value = (
                sum(
                    coefficients[k] * math.comb(k, j) * pow(source, k - j, modulus)
                    for k in range(j, n + 1)
                )
                % modulus
            )
            require(value != 0, 'Taylor coefficient resolved')
            actual.append(sh.valuation(value, 2))
        require(actual == predicted, 'every complete original Taylor order')
        row.update(
            N=n,
            c=c,
            m=m,
            E=e,
            Taylor_minimizer=terms.index(min(terms)),
            Taylor_orders=actual,
        )
        return row
    finally:
        sh.defect = original_defect


def rational_budget() -> dict[str, str]:
    """Certify the rational lower bound, independently of decimal diagnostics."""
    f = Fraction
    u = f(5, 6)
    h = 80 - 60 * u + 25 * u * u + f(35, 4) * u**3
    derivative = -60 + 50 * u + f(105, 4) * u * u
    h_bound = h - derivative**2 / 100
    b_bound = f(133, 250) - f(1, 50) ** 2 / f(15, 2)
    require(h_bound > f(2621, 50), 'precision cubic lower bound')
    require(b_bound > f(5319, 10000), 'formal divisor cubic lower bound')
    require(3**200 < 2**317 and 5537 > 2**12, 'rational logarithm bounds')
    gain = f(2621, 50) - 8 * f(317, 200) * (f(14, 3) - f(5319, 10000)) + f(1, 48)
    require(gain == f(1499, 125000) and gain > 0, 'positive paid cubic gain')
    for n in range(2, 33):
        t = 2 * n - 1
        for c in (2 * n, 2 * n + 1):
            for k in range(c, c + 2 * n - 1):
                difference = (t + 1) * k - choose2(t + 2) - choose2(k) + choose2(t)
                require(difference >= 0, 'finite truncation remainder bound')
            for p in range(2, n + 1):

                def threshold(rank: int, shift: int) -> int:
                    return (
                        10 * choose2(shift + 2 * rank - 2)
                        + prior.moment_order(rank, shift)
                        - prior.moment_order(rank - 1, shift)
                    )

                require(
                    threshold(p - 1, c + 1) < threshold(p, c) < threshold(p, c + 1),
                    'neighboring offset thresholds interlace',
                )
    return {'h_bound': str(h_bound), 'b_bound': str(b_bound), 'gain': str(gain)}


def tm_boundary(prices: bool) -> dict[str, object]:
    """Test failure of dense finite-forcing rank and the carry-free repair."""
    r, z0, z1, d0, d1 = map(modq, (sh.csk.R, *sh.csk.zs, *sh.csk.cs))
    heads, e = [0], 0
    for k in range(2 * (32 * 23 + 24)):
        e += k.bit_count() % 2
        g = pow(r, e, PRIME) * (d0 * pow(z0, k, PRIME) + d1 * pow(z1, k, PRIME)) % PRIME
        heads.append((heads[-1] + g) % PRIME)
    ranks = []
    for n in (4, 6, 8, 12, 16, 24):
        length = 1 << (n - 1).bit_length()
        dense = nmod_mat(
            n, n, [1 - heads[1 + i + j] for i in range(n) for j in range(n)], PRIME
        )
        sampled = nmod_mat(
            n,
            n,
            [1 - heads[2 * (length * i + j)] for i in range(n) for j in range(n)],
            PRIME,
        )
        require(dense.rank() == n, 'TM dense rank is full in the declared finite grid')
        require(
            sampled.rank() == min(n, 5),
            'TM carry-free rank in the declared finite grid',
        )
        ranks.append(
            {
                'N': n,
                'L': length,
                'dense_rank': dense.rank(),
                'carry_free_rank': sampled.rank(),
            }
        )
    price_rows = []
    if prices:
        for n in (2, 4, 6):
            length = 1 << (n - 1).bit_length()
            row = sh.construct(
                n, 2 * length, name='tm', offset=0, col_stride=2, normalization='none'
            )
            require(
                row['gain_negative'], 'finite carry-free complete price is negative'
            )
            price_rows.append(row)
    return {'ranks': ranks, 'carry_free_prices': price_rows}


def tm_formal_content() -> list[dict[str, int]]:
    """Certify exact rational formal content in the declared finite dense grid."""
    rows = []
    q = nmod_poly([0, 1], PRIME)
    r, z0, z1, d0, d1 = map(modq, (sh.csk.R, *sh.csk.zs, *sh.csk.cs))
    for n in (2, 4, 6, 8, 12, 16):
        sequence, e = [nmod_poly([], PRIME)], 0
        for k in range(2 * n - 1):
            e += k.bit_count() % 2
            g = (
                pow(r, e, PRIME)
                * (d0 * pow(z0, k, PRIME) + d1 * pow(z1, k, PRIME))
                % PRIME
            )
            sequence.append(q**k * (sequence[-1] - g))
        exponent = sum(
            choose2(1 + i) + choose2(i) + i + i * (n - 1 - i) for i in range(n)
        )
        leading = q**exponent
        for h in range(1, n):
            leading *= (q**h - 1) ** (n - h)
        constant = bareiss([[sequence[1 + i + j] for j in range(n)] for i in range(n)])
        common = leading.gcd(constant)
        require(
            common == q ** (n * (n - 1)),
            'dense TM content equals the mandatory monomial',
        )
        rows.append({'N': n, 'exact_rational_content_exponent': n * (n - 1)})
    return rows


def tm_composed_divisor(quick: bool) -> list[dict[str, int]]:
    """Test composed cyclotomic factors exposed by sampling without carries."""
    rows = []
    q = nmod_poly([0, 1], PRIME)
    r, z0, z1, d0, d1 = map(modq, (sh.csk.R, *sh.csk.zs, *sh.csk.cs))
    for n in (6,) if quick else (6, 8, 12):
        length = 1 << (n - 1).bit_length()
        last = 2 * (length + 1) * (n - 1)
        slopes, intercepts, e = [nmod_poly([1], PRIME)], [nmod_poly([], PRIME)], 0
        for k in range(last):
            e += k.bit_count() % 2
            g = (
                pow(r, e, PRIME)
                * (d0 * pow(z0, k, PRIME) + d1 * pow(z1, k, PRIME))
                % PRIME
            )
            slopes.append(q**k * slopes[-1])
            intercepts.append(q**k * (intercepts[-1] - g))
        divisor = nmod_poly([1], PRIME)
        for d, polynomial in cyclotomics((n - 1) // 5).items():
            lifted = nmod_poly(
                [
                    int(polynomial[i // (2 * length)]) if i % (2 * length) == 0 else 0
                    for i in range(2 * length * polynomial.degree() + 1)
                ],
                PRIME,
            )
            divisor *= lifted ** (n - 5 * d)
        for x in (0, 1):
            determinant = bareiss(
                [
                    [
                        x * slopes[2 * (length * i + j)]
                        + intercepts[2 * (length * i + j)]
                        for j in range(n)
                    ]
                    for i in range(n)
                ]
            )
            quotient, remainder = divmod(determinant, divisor)
            require(not remainder and bool(quotient), 'composed TM cyclotomic divisor')
            rows.append(
                {
                    'N': n,
                    'L': length,
                    'sample': x,
                    'cyclotomic_degree': divisor.degree(),
                    'determinant_degree': determinant.degree(),
                    'Q_order': order(determinant),
                }
            )
    return rows
