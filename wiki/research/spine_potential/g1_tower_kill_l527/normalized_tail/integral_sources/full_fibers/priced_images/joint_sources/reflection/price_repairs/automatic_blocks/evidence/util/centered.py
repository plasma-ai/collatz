"""Centered formal extensions, with the literal original bank retained."""

from .checks import require
import json
import math
import time
from fractions import Fraction as F
from flint import fmpz_mat, fmpz_poly, fmpq_poly
from .affine import source, val2


def depth(j):
    r = j if j >= 0 else -j - 1
    return 6 + j + (r.bit_count() & 1)


def run(n, L, offset):
    begin = time.monotonic()
    lo, hi = (min(0, offset), max(0, offset + (L + 1) * (n - 1)))
    w = {0: (F(-1), F(1))}
    for j in range(hi):
        B, A = w[j]
        qd = F(3, 2) ** depth(j)
        w[j + 1] = (qd * B - 2 ** (j + 1), qd * A)
    for j in range(-1, lo - 1, -1):
        B, A = w[j + 1]
        qd = F(3, 2) ** depth(j)
        w[j] = ((B + F(2) ** (j + 1)) / qd, A / qd)
    for j in range(lo, hi):
        require(
            w[j + 1]
            == (
                F(3, 2) ** depth(j) * w[j][0] - F(2) ** (j + 1),
                F(3, 2) ** depth(j) * w[j][1],
            ),
            'w[j + 1] == (F(3, 2) ** depth(j) * w[j][0] - F(2) ** (j + 1), F(3, 2) ** depth(j) * w[j][1])',
        )
    entries = [
        [
            (
                w[offset + a + L * b][0] + w[offset + a + L * b][1],
                -128 * w[offset + a + L * b][1],
            )
            for b in range(n)
        ]
        for a in range(n)
    ]
    scales = [
        math.lcm(*(c.denominator for row in entries for c in row[b])) for b in range(n)
    ]
    integer = [
        [(int(B * scales[b]), int(A * scales[b])) for b, (B, A) in enumerate(row)]
        for row in entries
    ]

    def determinant(x):
        return int(fmpz_mat([[B + A * x for B, A in row] for row in integer]).det())

    values = [determinant(x) for x in range(n + 1)]
    common = math.gcd(*values)
    require(common, 'common')
    differences = [v // common for v in values]
    result, falling = (fmpq_poly([]), fmpq_poly([1]))
    for k in range(n + 1):
        result += falling * differences[0] / math.factorial(k)
        falling *= fmpq_poly([-k, 1])
        differences = [v - u for u, v in zip(differences, differences[1:])]
    den = math.lcm(*(int(c.denominator) for c in result.coeffs()))
    coeff = [int(c * den) for c in result.coeffs()]
    gcd = math.gcd(*coeff)
    coeff = [c // gcd for c in coeff]
    poly = fmpz_poly(coeff)
    base = next((x for x in range(n + 1) if poly(x)))
    require(
        all(
            (
                int(poly(x)) * values[base] == int(poly(base)) * values[x]
                for x in range(n + 1)
            )
        ),
        'all((int(poly(x)) * values[base] == int(poly(base)) * values[x] for x in range(n + 1)))',
    )
    require(
        int(poly(n + 2)) * values[base] == int(poly(base)) * determinant(n + 2),
        'int(poly(n + 2)) * values[base] == int(poly(base)) * determinant(n + 2)',
    )
    H = sum((abs(c) for c in coeff)).bit_length()
    K = 2 * H + 128
    S, tail = source(K + 7)
    require((1 - S) % 128 == 0, '(1 - S) % 128 == 0')
    M = (1 - S) // 128 % (1 << K)
    residual = 0
    for c in reversed(coeff):
        residual = (residual * M + c) % (1 << K)
    require(residual, 'residual')
    V = val2(residual)
    return dict(
        n=n,
        L=L,
        offset=offset,
        V=V,
        H=H,
        margin=V - H,
        degree=poly.degree(),
        K=K,
        source_tail=tail,
        seconds=time.monotonic() - begin,
    )
