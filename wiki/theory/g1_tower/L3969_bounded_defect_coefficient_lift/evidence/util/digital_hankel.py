# ruff: noqa: E402
"""Nonlinear repair using disjoint binary row and column indices.

If L is a power of two and a,b have disjoint binary supports, then for
0 <= h < L the sign at L(a+b)+h factors as sigma_a*sigma_b*sigma_h.
Thus the first L tail layers have separated noise. The test prices the
actual original-source determinant, never just that finite-rank identity.
"""

from __future__ import annotations

import math

from flint import fmpq_mat, fmpq_poly as Poly
from guards import require
from morphic import csk, fast_setup

Q = csk.Q


def interpolate(values):
    row = values[:]
    result = Poly([])
    basis = Poly([1])
    for j in range(len(values)):
        result += basis * row[0]
        row = [row[i + 1] - row[i] for i in range(len(row) - 1)]
        basis = basis * Poly([-j, 1]) / Q(j + 1)
    return result


def primitive(poly):
    den = math.lcm(*(int(x.q) for x in poly))
    raw = [int(x * den) for x in poly]
    gcd = math.gcd(*raw)
    require(gcd, 'gcd')
    return (Poly([x // gcd for x in raw]), den, gcd)


def evalmod(poly, x, modulus):
    value = 0
    for c in reversed(list(poly)):
        require(c.q == 1, 'c.q == 1')
        value = (value * x + int(c)) % modulus
    return value


def construct(N, L):
    require(L & L - 1 == 0, 'L & L - 1 == 0')
    block = 1 << (N - 1).bit_length()
    aa = list(range(N))
    bb = [block * j for j in range(N)]
    kk = [[2 * L * (a + b) for b in bb] for a in aa]
    maxk = kk[-1][-1]
    for a in aa:
        for b in bb:
            require(a & b == 0, 'a & b == 0')
            for h in range(L):
                require(
                    csk.tm(L * (a + b) + h) == csk.tm(a) ^ csk.tm(b) ^ csk.tm(h),
                    'csk.tm(L * (a + b) + h) == csk.tm(a) ^ csk.tm(b) ^ csk.tm(h)',
                )
    target_bits = (
        sum((10 * (kk[i][i] * (kk[i][i] - 1) // 2) + 80 * kk[i][i] for i in range(N)))
        + 1000
    )
    count = maxk + 10
    while 5 * (count - 1) ** 2 + 33 * (count - 1) + 7 < target_bits:
        count += 1
    f, comps, s, bits = fast_setup(count)
    heads = [Q(0)]
    for v in f:
        heads.append(heads[-1] + v)
    scales = {
        k: csk.q ** (-k * (k - 1) // 2) * csk.R ** (-(k // 2))
        for row in kk
        for k in row
    }

    def determinant(X):
        return fmpq_mat(
            N, N, [scales[k] * (X - heads[k]) for row in kk for k in row]
        ).det()

    p = interpolate([determinant(Q(j)) for j in range(N + 1)])
    require(
        p(Q(N + 2)) == determinant(Q(N + 2)), 'p(Q(N + 2)) == determinant(Q(N + 2))'
    )
    require(p.degree() == N, 'p.degree() == N')
    source_poly = p(Poly([-Q(35, 16) / csk.C7, -Q(27, 16) / csk.C7]))
    primitive_poly, den, gcd = primitive(source_poly)
    mod = 1 << bits
    M = (16 * s - 19) * pow(27, -1, mod) % mod
    value = evalmod(primitive_poly, M, mod)
    require(value, 'value')
    H = csk.v2i(value)
    require(H < bits - 100, 'H < bits - 100')
    ints = [int(x) for x in primitive_poly]
    norm = sum((abs(x) for x in ints))
    return dict(
        N=N,
        L=L,
        block=block,
        max_index=maxk,
        H=H,
        norm_bits=math.log2(norm),
        gain=H - math.log2(norm),
        gain_per_degree=(H - math.log2(norm)) / N,
        denominator_bits=math.log2(den),
        full_gcd_bits=math.log2(gcd),
        coefficients_one_sign=all((x >= 0 for x in ints))
        or all((x <= 0 for x in ints)),
        exact_gain_negative=norm > 1 << H,
        primitive_norm_bit_length=norm.bit_length(),
    )
