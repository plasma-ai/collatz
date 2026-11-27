"""Exact determinant and parameter checks for signed Gaussian sources."""

from __future__ import annotations

import json
from math import gcd
from pathlib import Path

import flint

HERE = Path(__file__).resolve().parents[1] / 'output'
from fractions import Fraction as Q

from .probe import bits, ck, image, norm, profile, w


def fp(P):
    return flint.fmpz_poly([P.get(i, 0) for i in range(max(P, default=0) + 1)])


def dp(P):
    return {i: int(a) for i, a in enumerate(P) if a}


def sc(P, c):
    return {i: a * c for i, a in P.items() if a * c}


def sample(r, m, offset=2, prefix=None):
    # Pair (r,m),(r+1,m-2); parameters are those of the surviving witness.
    bl = [(j + offset, 1) for j in range(2 * r + 2 * m + 10)]
    if prefix is not None:
        ck(len(prefix) <= r - m, 'prefix stays before both active windows')
        bl[: len(prefix)] = prefix
    o1, A1, B1 = w.certificate(bl, r, m, 1, verify_identity=False)
    o2, A2, B2 = w.certificate(bl, r + 1, m - 2, 1, verify_identity=False)
    L = max(o1['L'], o2['L'])
    a1, b1 = image(A1, L), image(B1, L)
    a2, b2 = image(A2, L), image(B2, L)
    g1, g2 = gcd(a1, b1), gcd(a2, b2)
    determinant = a1 * b2 - a2 * b1
    D = (a1 // g1) * (b2 // g2) - (a2 // g2) * (b1 // g1)
    A = w.padd(sc(A1, 3), A2, -2)
    B = w.padd(sc(B1, 3), B2, -2)
    prof, gain = profile(A, B, bl)
    C = gcd(3 * g1, 2 * g2)
    lam, mu = 3 * g1 // C, -2 * g2 // C
    h = gcd(lam * (a1 // g1) + mu * (a2 // g2), lam * (b1 // g1) + mu * (b2 // g2))
    ck(
        gcd(lam, mu) == 1 and D % h == 0,
        'combination content divides primitive determinant',
    )
    ck(prof['content'] == C * h, 'exact primitive determinant content law')
    return dict(
        r=r,
        m=m,
        offset=offset,
        L=L,
        T1=o1['T_claim'],
        T2=o2['T_claim'],
        T=prof['order'],
        g1=g1,
        g2=g2,
        determinant=determinant,
        primitive_determinant=D,
        base_content=C,
        new_content=h,
        total_content=prof['content'],
        gain_bits=prof['gain_bits'],
        gain1=bits(Q(2 ** o1['T_claim'] * g1, norm(A1, L) + norm(B1, L))),
        gain2=bits(Q(2 ** o2['T_claim'] * g2, norm(A2, L) + norm(B2, L))),
    ), (A1, B1, A2, B2)


def main():
    row, polys = sample(11, 8)
    A1, B1, A2, B2 = polys
    W = fp(A1) * fp(B2) - fp(A2) * fp(B1)
    content, factors = W.factor()
    row['polynomial_determinant'] = dict(
        content=int(content),
        factors=[
            dict(coefficients=[int(x) for x in fac], power=int(e)) for fac, e in factors
        ],
    )
    print(
        json.dumps(
            {
                'witness': {
                    k: v
                    for k, v in row.items()
                    if k
                    not in (
                        'determinant',
                        'primitive_determinant',
                        'polynomial_determinant',
                    )
                },
                'factors': [(str(f), int(e)) for f, e in factors],
            }
        ),
        flush=True,
    )
    rows = []
    for m in range(4, 13):
        for r in (m + 1, m + 3, m + 7):
            rr, _ = sample(r, m)
            rows.append(rr)
    variants = []
    for prefix in (
        [(1, 1)],
        [(1, 1)] * 3,
        [(8, 1), (1, 1), (1, 1)],
        [(1, 2)] * 3,
        [(3, 4)] * 3,
    ):
        rr, _ = sample(11, 8, prefix=prefix)
        variants.append(dict(prefix=prefix, result=rr))
    (HERE / 'determinant.json').write_text(
        json.dumps(dict(witness=row, grid=rows, prefix_variants=variants), indent=2)
    )
    print(
        json.dumps(
            {
                'grid': [
                    {
                        k: z[k]
                        for k in (
                            'r',
                            'm',
                            'new_content',
                            'gain_bits',
                            'gain1',
                            'gain2',
                        )
                    }
                    for z in rows
                ],
                'prefix_variants': [
                    {
                        **z,
                        'result': {
                            k: z['result'][k]
                            for k in ('new_content', 'total_content', 'gain_bits')
                        },
                    }
                    for z in variants
                ],
            },
            indent=2,
        )
    )


if __name__ == '__main__':
    main()
