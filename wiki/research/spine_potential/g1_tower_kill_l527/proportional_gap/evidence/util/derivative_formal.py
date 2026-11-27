"""Bounded source-polynomial reductions of varying-order derivatives.

Every multiplier is integral at two; every resulting evaluation character
and complete specialized coefficient norm is checked. No writes or inputs.
"""

from __future__ import annotations

import itertools
import math
import time

from flint import fmpq, fmpq_poly

from .affine_norm import require
from .core import bank
from .formal import lead, mul_bank
from .valued import v2q


def vp(x):
    require(x, 'Exact finite obligation: x')
    x = abs(int(x))
    return (x & -x).bit_length() - 1


def inspect(row, rho, precision, a=3):
    vals = [p(a) for p in row]
    if not any(vals):
        return dict(zero=True)
    den = math.lcm(*(int(v.denominator) for v in vals))
    ints = [int(v * den) for v in vals]
    g = math.gcd(*ints)
    p = [c // g for c in ints]
    mod = 1 << precision
    val = 0
    for c in reversed(p):
        val = (val * rho + c) % mod
    require(
        val and vp(val) < precision - 40,
        'Exact finite obligation: val and vp(val) < precision - 40',
    )
    H = sum(map(abs, p)).bit_length()
    return dict(
        zero=False,
        V=vp(val),
        H=H,
        margin=vp(val) - H,
        rawV=vp(val) - vp(den) + vp(g),
        denominator_bits=den.bit_length(),
        content_bits=g.bit_length(),
        degrees=[int(p.degree()) for p in row],
    )


def generate(l, maxr=1):
    a = fmpq_poly([0, 1])
    limit = 10 * (2 * l + maxr) + l + maxr + 10
    A, B = ([fmpq_poly([1024])], [fmpq_poly()])
    for t in range(limit):
        g = (3 * (11 + t) + 9) // 10
        fac = a ** (10 + t) * fmpq(1, 2 ** (10 + t + g))
        A.append(fac * A[-1])
        B.append(fac * B[-1] + fmpq(2**g - 1, 2**g))
    rows = []
    for r in range(maxr + 1):
        n = l + r
        for s in range(l + 1):
            p = [fmpq_poly() for _ in range(n + 1)]
            for perm in itertools.permutations(range(n)):
                sign = (-1) ** sum(
                    (perm[i] > perm[j] for i in range(n) for j in range(i + 1, n))
                )
                term = [fmpq_poly([sign])]
                for i in range(n):
                    t = i + 10 * (s + perm[i])
                    term = mul_bank(term, [B[t], A[t]])
                p = [x + y for x, y in zip(p, term)]
            p = [math.comb(j + r, r) * p[j + r] for j in range(l + 1)]
            common = fmpq_poly()
            for c in p:
                common = common.gcd(c)
            p = [c // common for c in p]
            rows.append(p)
    return rows


def run(l, maxr=1):
    start = time.monotonic()
    rows = generate(l, maxr)
    precision = 100000
    rho = bank(3, 1, 10, precision)
    first = [inspect(r, rho, precision) for r in rows]
    K = max((x['rawV'] for x in first))
    for i in range(len(rows)):
        e = K - first[i]['rawV']
        rows[i] = [x * 2**e for x in rows[i]]
    labels = [1] * len(rows)
    steps = 0
    best = None
    a = fmpq_poly([0, 1])
    history = []
    while steps < 30000:
        signatures = []
        for r in rows:
            d, p = lead(r)
            signatures.append((d, p, v2q(r[p][d]) if d >= 0 else 0))
        found = None
        for i, (d, p, v) in enumerate(signatures):
            if d < 0:
                continue
            for j, (e, q, w) in enumerate(signatures[:i]):
                if e < 0 or p != q:
                    continue
                if d >= e and v >= w:
                    found = (i, j, d, e, p)
                    break
                if e >= d and w >= v:
                    found = (j, i, e, d, p)
                    break
            if found:
                break
        if found is None:
            break
        i, j, d, e, p = found
        ratio = rows[i][p][d] / rows[j][p][e]
        require(v2q(ratio) >= 0, 'Exact finite obligation: v2q(ratio) >= 0')
        factor = ratio * a ** (d - e)
        old = lead(rows[i])
        rows[i] = [x - factor * y for x, y in zip(rows[i], rows[j])]
        labels[i] ^= (v2q(ratio) == 0) * labels[j]
        require(lead(rows[i]) < old, 'Exact finite obligation: lead(rows[i]) < old')
        steps += 1
        if steps <= 20 or steps % 100 == 0:
            item = inspect(rows[i], rho, precision)
            if not item['zero']:
                require(item['rawV'] >= K, "Exact finite obligation: item['rawV'] >= K")
                require(
                    (item['rawV'] == K) == bool(labels[i]),
                    "Exact finite obligation: (item['rawV'] == K) == bool(labels[i])",
                )
                if best is None or item['margin'] > best['margin']:
                    best = dict(item, steps=steps, label=labels[i])
            history.append(dict(steps=steps, label=labels[i], row=i, result=item))
    final = []
    for i, row in enumerate(rows):
        item = inspect(row, rho, precision)
        if not item['zero']:
            require(item['rawV'] >= K, "Exact finite obligation: item['rawV'] >= K")
            require(
                (item['rawV'] == K) == bool(labels[i]),
                "Exact finite obligation: (item['rawV'] == K) == bool(labels[i])",
            )
        final.append(dict(label=labels[i], result=item))
    ans = dict(
        l=l,
        maxr=maxr,
        K=K,
        steps=steps,
        complete=found is None,
        seconds=round(time.monotonic() - start, 3),
        initial=first,
        best=best,
        final=final,
        history=history,
    )
    return ans
