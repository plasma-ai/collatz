"""Paid, literal reset-source kernels. Finite diagnostics, no asymptotic claim.

All polynomial coefficients are integral in the reciprocal parameter z=2/3.
The graph lattice contains both B and A=[B Phi]_{<=D}; reduction is in
their weighted coefficient norm, never just in the two evaluated numbers.
"""

from __future__ import annotations
from checks import require
import argparse
import json
from fractions import Fraction
from math import gcd, log2
from pathlib import Path
from flint import fmpz_mat


def check(ok, msg):
    require(ok, msg)


def v2(a):
    a = abs(int(a))
    return (a & -a).bit_length() - 1 if a else 10**9


def conv(a, b, count):
    return [
        sum(
            (a[j] * b[k - j] for j in range(max(0, k - len(b) + 1), min(k + 1, len(a))))
        )
        for k in range(count)
    ]


def orbit_source(seed, cutoff):
    c = [0] * (cutoff + 1)
    x, odd, even = (seed, 0, 0)
    while odd <= cutoff:
        if x % 2:
            x = (3 * x + 1) // 2
            odd += 1
        else:
            c[odd] += 2**even
            x //= 2
            even += 1
    return c


def reset_source(kind, h, d, count):
    """Uncompressed Phi coefficients: (2^g_j-1)2^G_j at S_{j+1}-d."""
    c = [0] * count
    e, s, j = (0, 0, 0)
    while s < count:
        gap = 1
        c[s] = (2**gap - 1) * 2**e
        e += gap
        j += 1
        depth = d + (j + h - 1) // h
        if kind == 'persistent':
            depth += j.bit_count() % 2
        s += depth
    return c


def source_rule(c):
    """The exact dyadic-interval rule, stronger than small sparse entries."""
    G = 0
    for a in c:
        if not a:
            continue
        check(a % 2**G == 0, 'reset coefficient is divisible by previous gap clock')
        z = a // 2**G + 1
        check(z > 1 and z & z - 1 == 0, 'reset coefficient has exact gap shape')
        G += z.bit_length() - 1


def kernel(c, D, L):
    matrix = fmpz_mat([[c[k - j] for j in range(D + 1)] for k in range(D + 1, L)])
    hn, U = matrix.transpose().hnf(transform=True)
    check(U * matrix.transpose() == hn, 'integer HNF identity')
    check(abs(int(U.det())) == 1, 'integer HNF is unimodular')
    rows = [
        [int(U[i, j]) for j in range(D + 1)]
        for i in range(D + 1)
        if not any((hn[i, j] for j in range(hn.ncols())))
    ]
    check(rows, 'nonempty source kernel')
    K = fmpz_mat(rows)
    w = [2**i * 3 ** (D - i) for i in range(D + 1)]
    aa = [conv(b, c, D + 1) for b in rows]
    graph = fmpz_mat(
        [
            [b[i] * w[i] for i in range(D + 1)] + [a[i] * w[i] for i in range(D + 1)]
            for b, a in zip(rows, aa)
        ]
    )
    red, R = graph.lll(transform=True)
    check(
        R * graph == red and abs(int(R.det())) == 1,
        'paid graph reduction is unimodular',
    )
    B = R * K
    check(not any(B * matrix.transpose()), 'all source constraints retained')
    return ([[int(B[i, j]) for j in range(D + 1)] for i in range(B.nrows())], w)


def guaranteed_order(B, c, L):
    return min(
        (
            i + j + v2(c[i]) + v2(b)
            for j, b in enumerate(B)
            if b
            for i in [next((k for k in range(max(0, L - j), len(c)) if c[k]))]
        )
    )


def pair_record(B, c, D, L, d=1, prefix=None):
    A = conv(B, c, D + 1)
    check(not any(conv(B, c, L)[D + 1 :]), 'exact formal contact')
    w = [2**i * 3 ** (D - i) for i in range(D + 1)]
    a, b = (sum((x * y for x, y in zip(A, w))), sum((x * y for x, y in zip(B, w))))
    if prefix is None:
        u, v = (3**d * b, a)
        cost = sum((abs(x) * y for x, y in zip(A, w))) + 3**d * sum(
            (abs(x) * y for x, y in zip(B, w))
        )
        val = guaranteed_order(B, c, L)
    else:
        o, e, ds, Fpre, Y = prefix
        n, N = (D + o + ds, L + o + ds)
        C = conv(B, Fpre, n + 1)
        for i, x in enumerate(A):
            C[o + ds + i] += 2**e * x
        wb = [2**i * 3 ** (n - i) for i in range(n + 1)]
        u = sum((B[i] * wb[i] for i in range(D + 1)))
        v = sum((C[i] * wb[i] for i in range(n + 1)))
        check(u == 3 ** (o + ds) * b, 'full original-prefix slope')
        fpre = sum((Fraction(x * 2**i, 3**i) for i, x in enumerate(Fpre)))
        check(
            v == 3 ** (o + ds) * b * fpre + 2 ** (o + e + ds) * a,
            'full original-prefix intercept',
        )
        cost = sum((abs(B[i]) * wb[i] for i in range(D + 1))) + sum(
            (abs(C[i]) * wb[i] for i in range(n + 1))
        )
        val = guaranteed_order(B, c, L) + o + e + ds
    g = gcd(u, v)
    if not g:
        return dict(zero_image=True, source_bits=cost.bit_length())
    V = val - v2(g)
    result = dict(
        zero_image=False,
        image=[u // g, v // g],
        gcd=str(g),
        V=V,
        cost_bits=(cost // g).bit_length(),
        image_bits=(abs(u // g) + abs(v // g)).bit_length(),
        paid_margin=round(V - log2(cost) + log2(g), 6),
        source_bits=cost.bit_length(),
        raw_cost=str(cost),
        A=A,
        B=B,
    )
    if prefix is not None and prefix[4] is not None:
        result['original_value'] = str((u * Y + v) // g)
        result['actual_value_order'] = v2((u * Y + v) // g)
        check(
            result['actual_value_order'] >= V, 'source bound at same original integer'
        )
    return result


def run(kind, h, D, L, d=1):
    c = reset_source(kind, h, d, L + 2 * D + 100)
    source_rule(c)
    B, w = kernel(c, D, L)
    records = [pair_record(b, c, D, L, d) for b in B]
    nonzero = sorted(
        [r for r in records if not r['zero_image']], key=lambda r: -r['paid_margin']
    )
    selected = []
    for r in nonzero:
        if (
            not selected
            or selected[0]['image'][0] * r['image'][1]
            != selected[0]['image'][1] * r['image'][0]
        ):
            selected.append(r)
        if len(selected) == 2:
            break
    return dict(
        kind=kind,
        h=h,
        d=d,
        D=D,
        L=L,
        source_rank=len(B),
        evaluated_rank=len(selected),
        zero_rows=sum((r['zero_image'] for r in records)),
        guaranteed_pair_margin=min((r['paid_margin'] for r in selected), default=None)
        if len(selected) == 2
        else None,
        rows=selected,
    )


def controls():
    D, L, o, e, d = (8, 14, 2, 1, 5)
    f = orbit_source(27, 100)
    phi = orbit_source(31, 110)[d:]
    source_rule(phi)
    Fpre = [0, 0, 1]
    for k in range(90):
        check(
            f[k]
            == (Fpre[k] if k < len(Fpre) else 0)
            + (2**e * phi[k - o - d] if k >= o + d else 0),
            'complete source decomposition',
        )
    A = [1, 2, 0, 4, -2, -16, -16, -8, -48]
    B = [1, 0, 0, 0, -2, -12, 0, 0, 0]
    check(A == conv(B, phi, D + 1), 'retained A and B are actual coefficient pair')
    rec = pair_record(B, phi, D, L, d, (o, e, d, Fpre, 28))
    check(
        rec['image'] == [-4664871, -3601340] and rec['gcd'] == '3',
        'seed27 image and full gcd',
    )
    check(rec['original_value'] == str(-(2**27)), 'seed27 actual value')
    wb = [2**i * 3 ** (D + o + d - i) for i in range(D + 1)]
    cb = sum((abs(x) * y for x, y in zip(B, wb)))
    check(cb == 42692427 and cb // 3 == 14230809, 'exact B-only coefficient cost')
    for horizon in (1, 2, 5):
        for rho in range(6):
            for cc in (-1, 0, 1):
                for w1 in (3, 9):
                    for w2 in (1, 2, 4, 5):
                        a = w1 + 6 * cc * w2
                        b = -rho * a + 2**horizon * w2
                        check(
                            a % 2 == 1 and a % 3 == 0 and (b % 3 != 0),
                            'joint chart guards',
                        )
    return dict(seed27=rec, B_only_cost=cb, prefix_factor=3**7, guard_cases=432)
