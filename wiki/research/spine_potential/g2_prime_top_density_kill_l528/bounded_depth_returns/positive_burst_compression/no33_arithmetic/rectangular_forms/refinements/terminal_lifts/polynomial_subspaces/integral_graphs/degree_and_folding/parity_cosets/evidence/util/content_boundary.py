"""Exact test of cancellation of an integral minimal basis's Pluecker content.

The small full-word Thue--Morse window n=6 has both rational indices 45.
The two saturated coefficient vectors at degree 45 are consequently a
Q[Y]-basis.  Their maximal polynomial minors have constant gcd.  We
also verify saturation directly by that gcd, without using cached indices.
"""

from __future__ import annotations

import itertools
import json
import math

import flint

from .gelfond import sat_kernel, setup


def main():
    n, L = (6, 45)
    c, cols, U = setup(n, 'tm')
    B, k = sat_kernel(U, L)
    B = B.lll()
    require(k == 2, 'k == 2')
    pol = [
        [
            flint.fmpz_poly([B[i, a * (L + 1) + e] for e in range(L + 1)])
            for a in range(len(cols))
        ]
        for i in range(k)
    ]
    minors = [
        pol[0][a] * pol[1][b] - pol[0][b] * pol[1][a]
        for a, b in itertools.combinations(range(len(cols)), 2)
    ]
    common = flint.fmpz_poly()
    for p in minors:
        common = common.gcd(p)
    require(
        common.degree() == 0 and common[0] != 0,
        'common.degree() == 0 and common[0] != 0',
    )
    content = abs(int(common[0]))
    primitive = [p // flint.fmpz_poly([content]) for p in minors]
    require(
        all((content * q == p for p, q in zip(minors, primitive))),
        'all((content * q == p for p, q in zip(minors, primitive)))',
    )
    require(
        math.gcd(*(int(x) for p in primitive for x in p.coeffs())) == 1,
        'math.gcd(*(int(x) for p in primitive for x in p.coeffs())) == 1',
    )
    primitive_at_zero_sq = sum(int(p[0]) ** 2 for p in primitive)
    basis_at_zero_sq = sum(int(p[0]) ** 2 for p in minors)
    require(primitive_at_zero_sq > 0, 'primitive_at_zero_sq > 0')
    require(
        basis_at_zero_sq == content**2 * primitive_at_zero_sq,
        'basis_at_zero_sq == content ** 2 * primitive_at_zero_sq',
    )
    scale = 2**80 + 7
    scaled = [scale * p for p in minors]
    gs = flint.fmpz_poly()
    for p in scaled:
        gs = gs.gcd(p)
    require(
        abs(int(gs[0])) == scale * content and gs.degree() == 0,
        'abs(int(gs[0])) == scale * content and gs.degree() == 0',
    )
    require(
        sum(int(p[0]) ** 2 for p in scaled) == scale**2 * basis_at_zero_sq,
        'sum((int(p[0]) ** 2 for p in scaled)) == scale ** 2 * basis_at_zero_sq',
    )
    require(
        all(pol[i][a][0] == 0 for i in range(k) for a in range(n)),
        'all((pol[i][a][0] == 0 for i in range(k) for a in range(n)))',
    )
    print(
        json.dumps(
            dict(
                n=n,
                word='tm',
                L=L,
                m=len(cols),
                rational_kernel_rank=k,
                content=str(content),
                content_bits=content.bit_length(),
                primitive_at_zero_squared=str(primitive_at_zero_sq),
                basis_at_zero_squared=str(basis_at_zero_sq),
                scaled_content_cancelled=True,
                primitive_minor_max_degree=max(p.degree() for p in primitive),
            )
        ),
        flush=True,
    )


def require(condition, message):
    if not condition:
        raise AssertionError(message)
