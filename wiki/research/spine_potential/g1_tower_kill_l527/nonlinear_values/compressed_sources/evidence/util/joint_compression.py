"""Coupled and nonlinear auxiliaries for the compressed full bank series."""

from __future__ import annotations

import json
import sys
import time
from math import gcd
from pathlib import Path

HERE = Path(__file__).resolve().parents[1] / 'output'
from fractions import Fraction as Q

from .heterogeneous_compression import P, cell_data, det, divexact, dp, mono
from .probe import bits, ck, image, norm, poly, w


def polynomial_content(polys):
    g = P([])
    for p in polys:
        g = g.gcd(p)
    return g


def attempt(label, r, m, D=1):
    start = time.monotonic()
    width = D * (m + 1) - 1
    ncols = width + 1
    end = r + width
    C, Ds, hs, bl = cell_data(label, 2 * end + 12)
    cc = [mono(e + d, 2**g) - mono(e + 1, 2**g) for (e, g), d in zip(C, Ds)]
    # H(z)=sum C_s(x)(x^D_s-x) z^s; (1-2x)f=1-x+H(1).
    powers = [[P([1])] + [P([])] * (end + 2)]
    for k in range(1, D + 1):
        powers.append(
            [
                sum((powers[-1][i] * cc[n - i] for i in range(n + 1)), P([]))
                for n in range(end + 3)
            ]
        )
    labels = [(k, j) for k in range(1, D + 1) for j in range(m + 1)]
    original = [
        [powers[k][n - j] if n >= j else P([]) for k, j in labels]
        for n in range(r + 1, end + 1)
    ]
    rowf = [polynomial_content(row) for row in original]
    mat = [[divexact(p, g) for p in row] for row, g in zip(original, rowf)]
    colf = [polynomial_content([row[j] for row in mat]) for j in range(ncols)]
    mat = [[divexact(p, colf[j]) for j, p in enumerate(row)] for row in mat]
    cof = [
        (-1) ** j * det([[row[k] for k in range(ncols) if k != j] for row in mat])
        for j in range(ncols)
    ]
    ck(any(cof), 'nontrivial joint cofactor solution')
    common_col = P([1])
    for g in colf:
        common_col = divexact(common_col * g, common_col.gcd(g))
    cof = [p * divexact(common_col, g) for p, g in zip(cof, colf)]
    common = polynomial_content(cof)
    aa = [divexact(p, common) for p in cof]
    for row in original:
        ck(
            not sum((a * b for a, b in zip(aa, row)), P([])),
            'all joint equations exact',
        )
    B = P([])
    for aj, (k, j) in zip(aa, labels):
        for n in range(r - j + 1):
            B += aj * powers[k][n]
    by_degree = [P([]) for _ in range(D + 1)]
    by_degree[0] = -B
    # H=(1-2x)f-(1-x), so retain this entire polynomial substitution.
    base = [P([-1, 1]), P([1, -2])]
    subpowers = [[P([1])]]
    for k in range(1, D + 1):
        old = subpowers[-1]
        new = [P([]) for _ in range(k + 1)]
        for j, z in enumerate(old):
            new[j] += z * base[0]
            new[j + 1] += z * base[1]
        subpowers.append(new)
    for k in range(1, D + 1):
        ak = sum((a for a, (kk, j) in zip(aa, labels) if k == kk), P([]))
        for j, z in enumerate(subpowers[k]):
            by_degree[j] += ak * z
    sp = polynomial_content(by_degree)
    by_degree = [divexact(z, sp) for z in by_degree]
    L = max(z.degree() for z in by_degree)
    source = [dp(z) for z in by_degree]
    terms, G = w.series_terms(bl)
    precision = terms[-1][1] + G[-1]
    fmod = w.two_adic_value_mod(poly(bl), precision)
    mod = 2**precision
    evaluated = [image(z, L) for z in source]
    residual = sum(a * pow(fmod, k, mod) for k, a in enumerate(evaluated)) % mod
    ck(residual != 0, 'known tail certifies exact original-bank residual order')
    T = w.v2(residual)
    c = [(-1) ** k * a for k, a in enumerate(evaluated)]
    g = gcd(*c)
    U = sum(norm(z, L) for z in source)
    # Exact positive-integer root test for degree <=2.
    if D == 1:
        rootfree = (not c[1] and bool(c[0])) or (
            bool(c[1]) and not (-c[0] % c[1] == 0 and -c[0] // c[1] >= 1)
        )
    elif D == 2:
        from math import isqrt

        if not c[2]:
            rootfree = (not c[1] and bool(c[0])) or (
                bool(c[1]) and not (-c[0] % c[1] == 0 and -c[0] // c[1] >= 1)
            )
        else:
            disc = c[1] * c[1] - 4 * c[0] * c[2]
            rootfree = disc < 0 or isqrt(disc) ** 2 != disc
            if not rootfree:
                rootfree = not any(
                    u % (2 * c[2]) == 0 and u // (2 * c[2]) >= 1
                    for u in (-c[1] + isqrt(disc), -c[1] - isqrt(disc))
                )
    else:
        raise ValueError(D)
    gain = Q(2 ** (T - w.v2(g)) * g, U)
    out = dict(
        label=label,
        r=r,
        m=m,
        D=D,
        window_end=end,
        L=L,
        T=T,
        content=g,
        gain_bits=bits(gain),
        per_degree_bits=bits(gain) / D,
        rootfree=rootfree,
        coefficient_degrees=[a.degree() for a in aa],
        specialized_common_degree=sp.degree(),
        seconds=round(time.monotonic() - start, 3),
    )
    (
        HERE / ('joint_' + label + '_' + str(r) + '_' + str(m) + '_' + str(D) + '.json')
    ).write_text(
        json.dumps(
            out
            | dict(
                source=source,
                source_cost=U,
                evaluated_polynomial=c,
                coefficient_polynomials=[dp(a) for a in aa],
            ),
            indent=2,
        )
    )
    print(json.dumps(out), flush=True)
    return out


if __name__ == '__main__':
    for arg in sys.argv[1:]:
        label, r, m, *degree = arg.split(',')
        attempt(label, int(r), int(m), int(degree[0]) if degree else 1)
