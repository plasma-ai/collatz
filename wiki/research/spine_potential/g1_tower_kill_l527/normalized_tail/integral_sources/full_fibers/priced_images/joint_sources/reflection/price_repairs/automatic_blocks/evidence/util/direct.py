"""Column clearing plus integer determinant interpolation for the full price."""

from .checks import require
from .pade import source_mod
import json
import math
import sys
import time
from flint import fmpz_mat, fmpz_poly, fmpq_poly


def prefix(jmax, kind):
    p = [0]
    numer = [1]
    for j in range(jmax):
        d = 6 + j + ((j.bit_count() & 1) if kind == 'thue' else 0)
        p.append(p[-1] + d)
        numer.append(numer[-1] * 3**d + 2 ** (j + 1 + p[-1]))
    return (p, numer)


def run(n, h, kind='thue'):
    begin = time.monotonic()
    p, numer = prefix((h + 1) * (n - 1), kind)
    entries = []
    for a in range(n):
        row = []
        for b in range(n):
            j, end = (a + h * b, n - 1 + h * b)
            scale = 2 ** (p[end] - p[j])
            row.append((-numer[j] * scale, 3 ** p[j] * scale))
        entries.append(row)
    values = []
    for x in range(n + 1):
        values.append(
            int(fmpz_mat([[u + v * x for u, v in row] for row in entries]).det())
        )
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
    H = sum((abs(c) for c in coeff)).bit_length()
    K = 2 * H + 128
    mod = 1 << K
    rho, tail_order = source_mod(K, kind, 3)
    residual = 0
    for c in reversed(coeff):
        residual = (residual * rho + c) % mod
    require(residual, 'residual')
    V = (residual & -residual).bit_length() - 1
    bank_poly = fmpz_poly([])
    for c in reversed(coeff):
        bank_poly = bank_poly * fmpz_poly([1, -128]) + c
    bank_content = abs(int(bank_poly.content()))
    bank_loss = (bank_content & -bank_content).bit_length() - 1
    require(bank_content == 1 << bank_loss, 'bank_content == 1 << bank_loss')
    bank_coeff = [int(c) // bank_content for c in bank_poly.coeffs()]
    bank_H = sum((abs(c) for c in bank_coeff)).bit_length()
    bank_V = V - bank_loss
    seed_seven = fmpz_poly([-7, 1]) * 9
    seed_seven_bank = fmpz_poly([-72, 72])
    require(
        seed_seven(7) == 0 and seed_seven_bank(1) == 0,
        'seed_seven(7) == 0 and seed_seven_bank(1) == 0',
    )
    return dict(
        n=n,
        h=h,
        H=H,
        V=V,
        margin=V - H,
        degree=poly.degree(),
        bank_H=bank_H,
        bank_V=bank_V,
        bank_margin=bank_V - bank_H,
        bank_content_two_order=bank_loss,
        tail_first_order=tail_order,
        K=K,
        seconds=time.monotonic() - begin,
    )
