"""Formal Padé in q for the complete quadratic source, priced at q=2/3."""

from .checks import require
import json
import math
import time
from fractions import Fraction as F
from flint import fmpz_mat, fmpz_poly


def depths(j, kind):
    return 6 + j + (j.bit_count() & 1 if kind == 'thue' else 0)


def series(K, kind):
    cs = [0] * K
    p = 0
    j = 0
    while p < K:
        cs[p] = 2**j
        p += depths(j, kind)
        j += 1
    return cs


def source_mod(K, kind, multiplier):
    p, N, j = (0, 1, 0)
    while True:
        d = depths(j, kind)
        if j + 1 + p + d >= K:
            break
        j += 1
        p += d
        N = N * multiplier**d + 2 ** (j + p)
    return (N * pow(multiplier**p, -1, 1 << K) % (1 << K), j + 1 + p + d)


def evaluate(poly, multiplier):
    out = F(0)
    for c in reversed(poly.coeffs()):
        out = out * F(2, multiplier) + int(c)
    return out


def val2(x):
    require(x, 'x')
    return (abs(x) & -abs(x)).bit_length() - 1


def run(n, kind, multiplier=3):
    begin = time.monotonic()
    cs = series(4 * n + 128, kind)
    matrix = fmpz_mat(
        [[cs[k - j] for j in range(n + 1)] for k in range(n + 1, 2 * n + 1)]
    )
    basis, nullity = matrix.nullspace()
    require(nullity > 0, 'nullity > 0')
    candidates = []
    for i in range(nullity):
        b = [int(basis[j, i]) for j in range(n + 1)]
        if not any(b):
            continue
        c = math.gcd(*b)
        b = [v // c for v in b]
        B = fmpz_poly(b)
        product = B * fmpz_poly(cs)
        A = fmpz_poly([int(product[j]) for j in range(n + 1)])
        require(
            all((product[j] == 0 for j in range(n + 1, 2 * n + 1))),
            'all((product[j] == 0 for j in range(n + 1, 2 * n + 1)))',
        )
        gcd = A.gcd(B)
        A, ra = divmod(A, gcd)
        B, rb = divmod(B, gcd)
        require(not ra and (not rb), 'not ra and (not rb)')
        residual = B * fmpz_poly(cs) - A
        order = next((j for j in range(len(cs)) if residual[j]))
        a, bval = (evaluate(A, multiplier), evaluate(B, multiplier))
        if not bval:
            continue
        U, Z = (-128 * bval, bval - a)
        den = math.lcm(U.denominator, Z.denominator)
        U, Z = (int(U * den), int(Z * den))
        content = math.gcd(U, Z)
        U //= content
        Z //= content
        if U < 0:
            U, Z = (-U, -Z)
        H = (abs(U) + abs(Z)).bit_length()
        K = 2 * H + 2 * order + 128
        S, tail = source_mod(K + 7, kind, multiplier)
        require((1 - S) % 128 == 0, '(1 - S) % 128 == 0')
        M = (1 - S) // 128 % (1 << K)
        res = (U * M + Z) % (1 << K)
        require(res, 'res')
        V = val2(res)
        require((-U * -M + Z) % (1 << K) == res, '(-U * -M + Z) % (1 << K) == res')
        candidates.append(
            dict(
                n=n,
                kind=kind,
                multiplier=multiplier,
                nullity=nullity,
                basis_column=i,
                degree_A=A.degree(),
                degree_B=B.degree(),
                formal_order=order,
                V=V,
                H=H,
                margin=V - H,
                same_sign=U * Z > 0,
                u=U,
                v=Z,
                K=K,
                source_tail=tail,
            )
        )
    require(candidates, 'candidates')
    best = max(candidates, key=lambda r: r['margin'])
    best['seconds'] = time.monotonic() - begin
    best['candidate_count'] = len(candidates)
    return best
