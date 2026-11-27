"""Exact off-diagonal repairs, using one modular inverse per seed residue."""

from pathlib import Path
from math import gcd
import json
import sys

from flint import fmpq, fmpq_mat

import forms as tests

OUT = Path(__file__).resolve().parents[1] / 'output'
q = fmpq(2, 3)


def fast_residue(k, g, precision):
    modulus = 1 << precision
    numerator = 1
    previous = 0
    for j in range(1, len(k)):
        exponent = k[j] + g * j
        if exponent >= precision:
            denominator = pow(3, previous, modulus)
            return numerator * pow(denominator, -1, modulus) % modulus
        numerator = (pow(3, k[j] - previous, modulus) * numerator + (1 << exponent)) % modulus
        previous = k[j]
    raise RuntimeError('insufficient suffix')


def primitive(u, v):
    du, dv = int(u.denominator), int(v.denominator)
    den = du * dv // gcd(du, dv)
    U = int(u.numerator) * (den // du)
    V = int(v.numerator) * (den // dv)
    content = gcd(U, V)
    return U // content, V // content, den, content


def coefficients(d, n, p, count):
    k = tests.clocks(d, n, p * count + 1)
    e = [sum((2 ** j * q ** k[j] for j in range(p * l, p * (l + 1))), fmpq(0))
         for l in range(count)]
    return e


def off_diagonal(d, n, p, N, L):
    e = coefficients(d, n, p, L + N + 1)
    a = [[e[k - i] if k >= i else fmpq(0) for i in range(1, N + 1)]
         for k in range(L + 1, L + N + 1)]
    rhs = fmpq_mat([[-e[k]] for k in range(L + 1, L + N + 1)])
    solution = fmpq_mat(a).solve(rhs)
    b = [fmpq(1)] + [solution[i, 0] for i in range(N)]
    for k in range(L + 1, L + N + 1):
        if sum((b[i] * e[k - i] for i in range(min(N, k) + 1)), fmpq(0)):
            raise RuntimeError('off-diagonal row failed exact cancellation')
    A = [sum((b[i] * e[k - i] for i in range(min(N, k) + 1)), fmpq(0)) for k in range(L + 1)]
    U, V, den, content = primitive(sum(b, fmpq(0)), -sum(A, fmpq(0)))
    k = tests.clocks(d, n, p * (L + N + 12) + 1)
    row = tests.record(d, n, 1, U, V, k, f'offdiag_p{p}_N{N}_L{L}', k[-2] + len(k) - 2)
    row.update(block=p, N=N, L=L, local_content_bits=content.bit_length(),
               denominator_bits=den.bit_length(), U_hex=hex(U), V_hex=hex(V))
    return row


def fast_coupled(d, n, B, N, separate):
    degree = B * N
    stop = degree + (N if separate else degree)
    e = coefficients(d, n, 4, B * (stop + 1))
    channels = [[e[B * l + j] for l in range(stop + 1)] for j in range(B)]
    if not separate:
        channels = [[sum((ee[l] for ee in channels), fmpq(0)) for l in range(stop + 1)]]
    a = [[ee[k - i] for i in range(1, degree + 1)]
         for ee in channels for k in range(degree + 1, stop + 1)]
    rhs = fmpq_mat([[-ee[k]] for ee in channels for k in range(degree + 1, stop + 1)])
    solution = fmpq_mat(a).solve(rhs)
    b = [fmpq(1)] + [solution[i, 0] for i in range(degree)]
    for ee in channels:
        for k in range(degree + 1, stop + 1):
            if sum((b[i] * ee[k - i] for i in range(degree + 1)), fmpq(0)):
                raise RuntimeError('coupled row failed exact cancellation')
    v = -sum((b[i] * ee[k - i] for ee in channels for k in range(degree + 1)
              for i in range(k + 1)), fmpq(0))
    U, V, den, content = primitive(sum(b, fmpq(0)), v)
    k = tests.clocks(d, n, 4 * B * (stop + 8) + 1)
    construction = 'separate' if separate else 'sum'
    row = tests.record(d, n, 1, U, V, k, f'tm_dyadic_B{B}_N{N}_{construction}', k[-2] + len(k) - 2)
    row.update(blocks=B, order_per_channel=N, degree=degree, separate=separate,
               denominator_bits=den.bit_length(), local_content_bits=content.bit_length(),
               coefficient_u_hex=hex(U), coefficient_v_hex=hex(V))
    return row


def main():
    mode = sys.argv[1]
    # Compare the different residue algorithms before replacing the slower
    # one; this is independent of any interpolation output.
    d = tests.depths('tm', 12000)
    for n in (0, 12, 20, 40):
        k = tests.clocks(d, n, 100)
        for precision in (100, 400, 1200):
            if tests.residue(k, 1, precision) != fast_residue(k, 1, precision):
                raise RuntimeError('residue implementations disagree')
    tests.residue = fast_residue
    rows = []
    if mode == 'offdiag':
        for n in (12, 20, 40):
            for N in (1, 2, 4, 6):
                for multiplier in (2, 3):
                    rows.append(off_diagonal(d, n, 4, N, multiplier * N))
                    (OUT / 'offdiag.json').write_text(json.dumps(rows, indent=2) + '\n')
    elif mode in ('small', 'large'):
        BNs = [(2, 1), (2, 2), (4, 1), (4, 2)] if mode == 'small' else [(2, 4), (4, 3), (8, 1), (8, 2)]
        for n in (12, 20, 40):
            for B, N in BNs:
                for separate in (True, False):
                    rows.append(fast_coupled(d, n, B, N, separate))
                    (OUT / f'fast_{mode}.json').write_text(json.dumps(rows, indent=2) + '\n')
    else:
        raise ValueError(mode)


if __name__ == '__main__':
    main()
