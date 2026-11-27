"""Source-conditioned cyclotomic inverses and positive averaging products.

All K-1 dyadic monomials Q of positive real degree at most K are tried.
For cyclotomic inverses use (1+Q)/(1+Q^3).  For positive products use
(1+Q)^r, r<=12, divided by the common odd part of its coordinates.
Every accepted word is checked at the full source residual and at its
original maximum; positive coefficients must give strict decrease.
"""

from __future__ import annotations

import json
from collections import Counter
from fractions import Fraction
from functools import cache
from math import gcd
from pathlib import Path

from .common import (
    canon,
    carry,
    comps,
    controls as control_rows,
    literal,
    need,
    primitive,
    rank,
)
from .dyadic import power_sparse
from .quotients import reduced
from .twisted import bases, decode, form, min_weight_set, mul, trace

HERE = Path(__file__).resolve().parents[1] / 'output'


def twoadic(n):
    return (n & -n).bit_length() - 1


@cache
def operators(K, d):
    ops = []
    for r in range(1, K):
        t = (d * r - 1) // K
        u = d * r - t * K
        ell = K // gcd(3 * r, K)
        terms = []
        for s in range(ell):
            for z in (3 * s, 3 * s + 1):
                ex = r * z
                terms.append((ex % K, (-1) ** s, d * (ex // K) - t * z))
        low = min(0, min(ex for _, _, ex in terms))
        num = [0] * K
        for i, sg, ex in terms:
            num[i] += sg * (1 << (ex - low))
        den = (1 - (-1) ** ell * (1 << (3 * u // gcd(3 * r, K)))) * (1 << (-low))
        num, den = reduced(num, den)
        q = [Fraction() for _ in range(K)]
        q[r] = Fraction(1, 1 << t)
        one = (1,) + (0,) * (K - 1)
        q2 = mul(q, q, d)
        phi = tuple(x - y + z for x, y, z in zip(one, q, q2))
        need(
            mul(phi, num, d) == tuple(den * x for x in one),
            'all monomial inverse identity',
        )
        # A scalar multiple of 1+Q, with integer coefficients.
        pos = [0] * K
        pos[0] = 1 << t
        pos[r] = 1
        ops.append((r, t, u, num, den, tuple(pos)))
    return tuple(ops)


def hit(e, m, b, j, h, d, a, den, kind, tag, stats, rows):
    K = len(e)
    A = sum(e)
    D = (1 << A) - m**K
    E = abs(D) // gcd(abs(D), abs(b))
    f, n = form(e, j, h)
    num = mul(a, f, d)
    tw = twoadic(den)
    odd = den >> tw
    if any(x % odd for x in num):
        return False
    g = tuple(x // odd for x in num)
    if not power_sparse(g):
        return False
    stats[kind + '_sparse'] += 1
    v = decode(g, A, j, h)
    if v is None:
        return False
    stats[kind + '_word'] += 1
    near = D > 0 and 2 ** (A * (K - 1)) < (1 << d) * m ** (K * (K - 1))
    c, xs, ys = trace(e, v, j, h, d, a, odd, g, m, b)
    if kind == 'cyclo':
        mf, cf = min_weight_set(f, d)
        mg, cg = min_weight_set(g, d)
        need(
            (mf, cf) == (mg - tw * K, cg),
            'minimum layer preserved for every positive-degree monomial',
        )
    else:
        need(
            all(x >= 0 for x in c) and sum(x > 0 for x in c) > 1,
            'positive trace has at least two shifts',
        )
    integral = all(x.denominator == 1 for x in ys)
    unit = gcd(den, E) == 1
    fullunit = gcd(den, abs(D)) == 1
    need(not unit or integral, 'full denominator transfer')
    lower = max(ys) < max(xs)
    if near or kind == 'positive':
        need(lower, 'certified maximum decrease')
    if integral:
        need(literal(v, m, b) == ys, 'literal target all rows')
    if integral and lower and primitive(e):
        need(rank(v, ys) < rank(e, xs), 'maximum decrease gives lower original rank')
    stats[kind + '_integral'] += integral
    stats[kind + '_unit_lower'] += unit and lower
    stats[kind + '_full_unit_lower'] += fullunit and lower
    stats[kind + '_noncoprime_word'] += d > 1
    stats[kind + '_near_word'] += near
    if len(rows) < 400 or E > 1 or not lower:
        rows.append(
            dict(
                e=e,
                v=v,
                m=m,
                b=b,
                E=E,
                K=K,
                A=A,
                j=j,
                h=h,
                d=d,
                kind=kind,
                tag=tag,
                den=den,
                unit=unit,
                full_D_unit=fullunit,
                integral=integral,
                lower=lower,
                near=near,
                source_max=str(max(xs)),
                target_max=str(max(ys)),
                amplitudes=[str(x) for x in c],
            )
        )
    return unit and lower


def inspect(e, m, b, stats, rows):
    K = len(e)
    A = sum(e)
    j, h, d = bases(K, A)[0]
    f, _ = form(e, j, h)
    anycyclo = anypos = False
    posfirst = False
    newpos = False
    for r, t, u, a, den, pos in operators(K, d):
        stats['cyclo_tests'] += 1
        anycyclo |= hit(
            e, m, b, j, h, d, a, den, 'cyclo', dict(r=r, t=t, u=u), stats, rows
        )
        pol = (1,) + (0,) * (K - 1)
        first = False
        for power in range(1, 13):
            pol = mul(pol, pos, d)
            nums = mul(pol, f, d)
            stats['positive_tests'] += 1
            common = nums[0] >> twoadic(nums[0])
            if not all((x >> twoadic(x)) == common for x in nums):
                continue
            yes = hit(
                e,
                m,
                b,
                j,
                h,
                d,
                pol,
                common,
                'positive',
                dict(r=r, t=t, u=u, power=power),
                stats,
                rows,
            )
            anypos |= yes
            if power == 1:
                first = yes
                posfirst |= yes
            elif yes and not first:
                newpos = True
    stats['sources_with_cyclo'] += anycyclo
    stats['sources_with_positive'] += anypos
    stats['sources_with_positive_first'] += posfirst
    stats['sources_with_later_positive_per_operator'] += newpos
    stats['sources_with_later_positive_only'] += anypos and not posfirst


def main():
    stats = Counter()
    rows = []
    for K in range(2, 10):
        for A in range((3**K).bit_length(), 2 * K):
            for e in comps(A, K):
                if not primitive(e) or canon(e) != e:
                    continue
                D = (1 << A) - 3**K
                b = D // gcd(D, carry(e, 3))
                stats['sources'] += 1
                inspect(e, 3, b, stats, rows)
        print('K', K, dict(stats), flush=True)
    controls = []
    for src in control_rows():
        cs = Counter()
        cr = []
        e = tuple(src['source'])
        inspect(e, src['m'], src['b'], cs, cr)
        controls.append(dict(m=src['m'], b=src['b'], K=len(e), stats=cs, rows=cr))
        print('CONTROL', src['m'], src['b'], len(e), dict(cs), flush=True)
    (HERE / 'families.json').write_text(
        json.dumps(dict(stats=stats, rows=rows, controls=controls), indent=1) + '\n'
    )
    print('FINAL', dict(stats), flush=True)


if __name__ == '__main__':
    main()
