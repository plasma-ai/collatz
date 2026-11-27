"""A local binary window defeats a purely cyclotomic pivot repair.

This checks a single actual allowed minor, not the maximal-minor gcd of
the whole terminal matrix and not the parity-coset lower bound.
"""

from __future__ import annotations

import itertools
import json
import math

import flint


def determinant(rows):
    n = len(rows)
    out = flint.fmpz_poly()
    for p in itertools.permutations(range(n)):
        inversions = sum(p[i] > p[j] for i in range(n) for j in range(i + 1, n))
        term = flint.fmpz_poly([(-1) ** inversions])
        for i in range(n):
            term *= rows[i][p[i]]
        out += term
    return out


def monomial_determinant(U):
    n = len(U)
    terms = {}
    for p in itertools.permutations(range(n)):
        inversions = sum(p[i] > p[j] for i in range(n) for j in range(i + 1, n))
        e = sum(U[i][p[i]] for i in range(n))
        terms[e] = terms.get(e, 0) + (-1) ** inversions
    coefficients = [0] * (max(terms) + 1)
    for e, a in terms.items():
        coefficients[e] = a
    return flint.fmpz_poly(coefficients)


def run():
    n, M, c = (6, 108, 4)
    bits = [0] * (M + n + 1)
    bits[M - 3] = bits[M - 2] = 1
    C = [0]
    for b in bits:
        C.append(C[-1] + b)
    u = lambda h: h * (h - 1) // 2 + C[M + h] - C[M]
    require(bits[M - 5 : M - 1] == [0, 0, 1, 1], 'bits[M - 5:M - 1] == [0, 0, 1, 1]')
    require(
        (bits[M - c], bits[M + 1 - c]) != (1, 0),
        '(bits[M - c], bits[M + 1 - c]) != (1, 0)',
    )
    x = flint.fmpz_poly([0, 1])
    exponents = [[u(i - k) for k in range(c, c + 3)] for i in range(1, 4)]
    A = [[x**e for e in row] for row in exponents]
    d = determinant(A)
    normalized = flint.fmpz_poly([1, 0, -2, 0, 0, 2, -1])
    expected = (1 - x) ** 2 * (1 + x + x * x) * (1 + x - x * x)
    require(normalized == expected, 'normalized == expected')
    require(
        d == x ** (3 * u(1 - c)) * normalized, 'd == x ** (3 * u(1 - c)) * normalized'
    )
    require(
        determinant([r[:2] for r in A[:2]]) == x**8 * (1 - x * x),
        'determinant([r[:2] for r in A[:2]]) == x ** 8 * (1 - x * x)',
    )
    second = [u(h + 1) - 2 * u(h) + u(h - 1) for h in range(2 - 2 * n, n - 1)]
    require(set(second) <= {0, 1, 2}, 'set(second) <= {0, 1, 2}')
    factor = 1 + x - x * x
    cancellation = []
    for order in (3, 6):
        common = flint.fmpz_poly()
        counts = [0, 0]
        first = None
        for cc in itertools.combinations(range(c, 2 * n + 1), order):
            dd = monomial_determinant(
                [[u(i - k) for k in cc] for i in range(1, order + 1)]
            )
            if not dd:
                continue
            counts[0] += 1
            if not dd % factor:
                counts[1] += 1
            elif first is None:
                first = (cc, dd)
            common = common.gcd(dd)
        require(
            first is not None and common % factor,
            'first is not None and common % factor',
        )
        cc, dd = first
        gcd, s, t = flint.fmpq_poly(factor).xgcd(flint.fmpq_poly(dd))
        require(
            gcd == 1 and s * flint.fmpq_poly(factor) + t * flint.fmpq_poly(dd) == 1,
            'gcd == 1 and s * flint.fmpq_poly(factor) + t * flint.fmpq_poly(dd) == 1',
        )
        denominator = math.lcm(*(int(a.q) for p in (s, t) for a in p.coeffs()))
        height = max(abs(int(a * denominator)) for p in (s, t) for a in p.coeffs())
        si = flint.fmpz_poly([int(a * denominator) for a in s.coeffs()])
        ti = flint.fmpz_poly([int(a * denominator) for a in t.coeffs()])
        require(
            si * factor + ti * dd == denominator, 'si * factor + ti * dd == denominator'
        )
        valuation = next((i for i, a in enumerate(common.coeffs()) if a))
        normalized_common = common // x**valuation
        cancellation.append(
            dict(
                order=order,
                nonzero_maximal_minors=counts[0],
                minors_containing_factor=counts[1],
                first_bypassing_columns=cc,
                common_Y_valuation=valuation,
                normalized_common_minor_factor=[
                    int(a) for a in normalized_common.coeffs()
                ],
                exact_bezout_rhs=str(denominator),
                bezout_degree=max(s.degree(), t.degree()),
                bezout_integer_height_bits=height.bit_length(),
                bezout_s=[int(a * denominator) for a in s.coeffs()],
                bezout_t=[int(a * denominator) for a in t.coeffs()],
            )
        )
    print(
        json.dumps(
            dict(
                n=n,
                M=M,
                c=c,
                local_bits='0011',
                exponents=exponents,
                determinant_monomial_exponent=3 * u(1 - c),
                normalized_determinant=[int(a) for a in normalized.coeffs()],
                noncyclotomic_factor=[1, 1, -1],
                factor_has_real_root_greater_than_one=True,
                adjacent_second_differences=sorted(set(second)),
                cancellation_repair=cancellation,
                full_matrix_rank_drop_claimed=False,
            )
        ),
        flush=True,
    )


def require(condition, message):
    if not condition:
        raise AssertionError(message)
