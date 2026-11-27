"""Exact native content, coordinate precision, and finite odd-gcd controls."""

import math
from flint import fmpz_poly as P, fmpz_mat, nmod_mat
from core import require, mono, degree
from periodic import construct, original_columns, phi


def v2(v):
    require(v, "v")
    x = abs(v)
    return (x & -x).bit_length() - 1


def evaluate(R, base):
    D = degree(R)
    return [
        sum((int(f[j]) * 8**j * base ** (2 * (D - j)) for j in range(f.degree() + 1)))
        for f in R
    ]


def profile(n, p, base=3, period=None):
    period = period if period is not None else (0,) * (p - 1) + (1,)
    require(len(period) == p, "len(period) == p")
    M = 18 * n
    d = p * n
    require(M >= d, "M >= d")
    bits, c, rows = construct(n, period, M)
    for R in rows:
        for i in range(1, n + 1):
            require(
                not sum((mono(phi(c, M, i - k)) * R[k] for k in range(d + 1)), P([])),
                "not sum((mono(phi(c, M, i - k)) * R[k] for k in range(d + 1)), P([]))",
            )
    vals = [evaluate(R, base) for R in rows]
    prime = 2**61 - 1
    require(
        nmod_mat([[v % prime for v in r] for r in vals], prime).rank() == len(rows),
        "nmod_mat([[v % prime for v in r] for r in vals], prime).rank() == len(rows)",
    )
    E, V, Ac, Bc = original_columns(n, M, d, bits, base)
    L = p * (p - 1) // 2 * n * n
    K = (p - 1) * n
    J = 2 * p * n + (p - 1) * (p - 2)
    Vlo = V + (3 * (p - 1) ** 2 * n * n - 9 * (p - 1) * n) // 2
    height_bound = 5 * 2**n * 8 ** (L - K) * base ** (E + J - 2 * (L - K))
    uniform_margin = Vlo - height_bound.bit_length()
    data = []
    newpairs = []
    for R, rv in zip(rows, vals):
        D = degree(R)
        rawA = sum((rv[k] * Ac[k] for k in range(d + 1)))
        rawB = sum((rv[k] * Bc[k] for k in range(d + 1)))
        Er = max(
            (
                (2 * M + 5) * k
                + (M - k) * (M - k - 1)
                + 2 * c[M - k]
                + 5 * (M - k)
                - 2 * (D - R[k].degree())
                for k in range(d + 1)
                if R[k]
            )
        )
        require(Er <= E - 2 * D + J, "Er <= E - 2 * D + J")
        removed = E - Er
        if removed >= 0:
            factor = base**removed
            require(
                rawA % factor == rawB % factor == 0,
                "rawA % factor == rawB % factor == 0",
            )
            A, B = (rawA // factor, rawB // factor)
        else:
            A, B = (rawA * base ** (-removed), rawB * base ** (-removed))
        H = max(abs(A), abs(B))
        require(0 < H <= height_bound, "0 < H <= height_bound")
        ell = M + n + 1
        W = min(
            (
                v2(rv[k])
                + 3 * M * k
                + 3 * ((ell - k) * (ell - k - 1) // 2 + c[ell - k])
                + 7 * ell
                for k in range(d + 1)
                if rv[k]
            )
        )
        require(W >= Vlo, "W >= Vlo")
        margin = W - H.bit_length()
        g = math.gcd(abs(A), abs(B))
        vg = v2(g)
        odd = g >> vg
        primitive_margin = W - vg - (H // g).bit_length()
        require(primitive_margin >= margin, "primitive_margin >= margin")
        data.append(
            dict(
                D=D,
                Er=Er,
                removed_native_exponent=removed,
                precision=W,
                strict_surplus=margin,
                after_full_gcd_strict_surplus=primitive_margin,
                extra_odd_gcd_bits=odd.bit_length(),
                gcd_v2=vg,
            )
        )
        newpairs.append([A, B])
    require(fmpz_mat(newpairs).rank() == 2, "fmpz_mat(newpairs).rank() == 2")
    return dict(
        n=n,
        p=p,
        period=period,
        base=base,
        M=M,
        d=d,
        E=E,
        V=V,
        L=L,
        K=K,
        J=J,
        uniform_precision=Vlo,
        uniform_strict_surplus=uniform_margin,
        original_pair_rank=2,
        min_strict_surplus=min((r["strict_surplus"] for r in data)),
        min_after_full_gcd=min((r["after_full_gcd_strict_surplus"] for r in data)),
        rows=data,
    )
