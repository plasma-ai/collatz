"""Exact all-phase linear cofactor repair, retaining the original integer bank."""

from __future__ import annotations

from fractions import Fraction as F
from math import gcd, lcm, prod

from .core import data, det, v2
from .harness import check


def fdet(matrix):
    denominators = [lcm(*(entry.denominator for entry in row)) for row in matrix]
    return F(
        det(
            [[int(entry * d) for entry in row] for row, d in zip(matrix, denominators)]
        ),
        prod(denominators),
    )


def run():
    depths = [1 + (j + 2) // 3 for j in range(1000)]
    S, T, E = data(depths, [1] * (len(depths) - 1))
    rows = []
    kernel = [1]
    for m in range(1, 81):
        i = m - 1
        update = [0] * (len(kernel) + 1)
        for j, coefficient in enumerate(kernel):
            update[j] -= 2**i * coefficient
            update[j + 1] += 3**i * coefficient
        kernel = update
        if m not in list(range(1, 21)) + [24, 30, 40, 50, 60, 80]:
            continue
        A = sum(
            kernel[j] * 2 ** (T[3 * m] - T[3 * j]) * 3 ** (S[3 * j] + j)
            for j in range(m + 1)
        )
        B = sum(
            kernel[j] * 2 ** (T[3 * m] - T[3 * j]) * 3**j * E[3 * j]
            for j in range(m + 1)
        )
        content = gcd(A, B)
        check(content % 2 == 1 and content % 3 != 0, 'content coprime to 6')
        check(
            A % 2 == B % 2 == 1 and A % 3 != 0 and B % 3 == 0,
            'coefficient prime separation',
        )
        rawV = T[3 * m] + T[m] + m * (m - 1) // 2
        aa, bb = A // content, B // content
        precision = rawV + 2
        end = next(j for j in range(len(T)) if T[j] >= precision + 1)
        modulus = 2**precision
        rho = (-E[end] * pow(3 ** S[end], -1, modulus)) % modulus
        check(v2(aa * rho + bb) == rawV, 'exact compatible-tail valuation')
        if m <= 6:
            for i in range(m):
                value = sum(
                    F(kernel[j], 3 ** (m * (m - 1) // 2)) * F(2, 3) ** (i * j)
                    for j in range(m + 1)
                )
                check(value == 0, 'cofactor roots at q^(-i)')
            n = m + 1
            matrix0 = [
                [F(E[i + 3 * j], 3 ** S[i + 3 * j]) for j in range(n)] for i in range(n)
            ]
            bdet = fdet(matrix0)
            adet = fdet([[1 + entry for entry in row] for row in matrix0]) - bdet
            check(
                adet * B == bdet * A and adet != 0,
                'mixed-grid determinant matches explicit kernel',
            )
            direct = fdet([[rho + entry for entry in row] for row in matrix0])
            val = v2(direct.numerator) - v2(direct.denominator)
            tropical = sum(T[i + 3 * (n - 1 - i)] for i in range(n))
            check(val == tropical, 'independent mixed-grid seed valuation')
        if m >= 5:
            Y = F(8, 9) ** 3 * F(2, 3) ** (2 * (m - 1))
            eta = 16 * Y / (1 - Y)
            lead = 3 ** (2 * m * m + 4 * m)
            check(eta < 1, 'positive ordinary-size lower factor')
            check(
                1 - eta <= F(abs(A), lead) <= 1 + eta,
                'explicit leading-coefficient domination',
            )
            check(
                1 - eta <= F(abs(A) + abs(B), lead) <= 4 * (1 + eta),
                'quadratic raw norm bound',
            )
        rows.append(
            {
                'm': m,
                'V': rawV,
                'H': (abs(aa) + abs(bb)).bit_length(),
                'margin': rawV - (abs(aa) + abs(bb)).bit_length(),
                'odd_content_bits': content.bit_length(),
            }
        )
    return rows
