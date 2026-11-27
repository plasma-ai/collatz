"""Exact source polynomials and binary obstructions for odd descent classes.

No output is written; all identities and parity reductions remain active under -O.
"""

from __future__ import annotations

from functools import cache

from flint import fmpq, fmpq_poly

from util.asymmetric_windows import expected
from util.polynomial_parameter import WEIGHTS, project, tshift


def require(ok, why):
    if not ok:
        raise ValueError(why)


def v2(x):
    p, q = int(x.p), int(x.q)
    return (p & -p).bit_length() - (q & -q).bit_length()


@cache
def a_source(h, a, delta):
    m = 18 * h // 5
    zs = [fmpq(2) ** 14 / a**11, fmpq(2) ** 13 / a**10]
    es = [fmpq_poly([1])]
    for s, ms in enumerate([m - delta, m + delta]):
        for k in range(ms + 1, m + h + 1):
            es.append(fmpq_poly([]))
            for i in range(len(es) - 1, 0, -1):
                es[i] += es[i - 1].left_shift(k) * zs[s]
    data = [{} for _ in range(20)]
    for i, ep in enumerate(es):
        av = ep.right_shift(i * (i + 1) // 2) * (-1) ** i
        for k, c in enumerate(av):
            if c:
                carry, er = divmod(15 * i + 26 * k, 20)
                data[er][k] = data[er].get(k, fmpq(0)) + c * fmpq(2) ** carry / a**k
    return [
        fmpq_poly([ds.get(k, 0) for k in range(max(ds, default=-1) + 1)]) for ds in data
    ]


@cache
def columns(h, a):
    cols, es = [], []
    for delta in range(-(h // 6), h // 6 + 2):
        A = a_source(h, a, delta)
        den = expected(h, 18 * h // 5, delta)[4]
        e = 20 * ((den + 19) // 20) - den
        es.append(e)
        for j in range(20):
            AA = tshift(A, e + j)
            pa = project(AA)
            cols.append(
                [project(tshift(AA, k)) - w * pa for k, w in list(WEIGHTS.items())[1:]]
            )
    return cols, es


def parity_block(h):
    m, D, k = 18 * h // 5, h // 6, 18 * h // 5 + h + 1
    z = D + 1
    den = 52 * h * m + 26 * h * h + 596 * h + 20 * z - 26 * z * z
    V = (
        26 * (k * (k - 1) // 2 - 2 * h * k)
        + 275 * (k - 2 * h)
        - 200
        + 20 * ((den + 19) // 20)
    )
    r = V % 20

    def pi(e):
        return 2 ** (e // 20) * WEIGHTS.get(e % 20, 0)

    vals = [pi(r + j) - pi(r + j + 6) for j in range(20)]
    w = min((v & -v).bit_length() - 1 for v in vals if v)
    return [j for j, v in enumerate(vals) if (v // 2**w) % 2], V // 20 + w


def reduce_rows(rows, ell):
    piv = {}
    certificates = {}
    for index, row in enumerate(rows):
        cert = 1 << index
        while row:
            p = (row & -row).bit_length() - 1
            if p in piv:
                row ^= piv[p]
                cert ^= certificates[p]
            else:
                piv[p] = row
                certificates[p] = cert
                break
    test = ell
    cert = 0
    while test:
        p = (test & -test).bit_length() - 1
        if p not in piv:
            break
        test ^= piv[p]
        cert ^= certificates[p]
    ids = [i for i in range(len(rows)) if (cert >> i) & 1] if not test else []
    if not test:
        check = 0
        for i in ids:
            check ^= rows[i]
        require(check == ell, 'exact binary obstruction certificate')
    return len(piv), bool(test), ids


def parity_system(h, a, d):
    cs, es = columns(h, a)
    block, w = parity_block(h)
    degrees = [max(c[e].degree() for c in cs) for e in range(5)]
    offsets, total = [], 0
    for L in degrees:
        offsets.append(total)
        total += L + d + 1
    lows, rows = [None] * total, [0] * total
    for j, col in enumerate(cs):
        for e, poly in enumerate(col):
            for k, value in enumerate(poly):
                if not value:
                    continue
                val = v2(value)
                for s in range(d + 1):
                    i = offsets[e] + k + s
                    bit = 1 << (j * (d + 1) + s)
                    if lows[i] is None or val < lows[i]:
                        lows[i], rows[i] = val, bit
                    elif val == lows[i]:
                        rows[i] |= bit
    nonzero = [row for row in rows if row]
    labels = [
        (e, k, lows[offsets[e] + k])
        for e, L in enumerate(degrees)
        for k in range(L + d + 1)
        if rows[offsets[e] + k]
    ]
    ell = sum(
        1 << ((len(cs) - 20 + j) * (d + 1) + s) for j in block for s in range(d + 1)
    )
    rank, odd, cert = reduce_rows(nonzero, ell)
    return dict(
        columns=len(cs) * (d + 1),
        rows=nonzero,
        labels=labels,
        ell=ell,
        rank=rank,
        odd=odd,
        certificate=cert,
        e=es[-1],
        block=block,
        value=w,
    )
