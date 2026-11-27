"""Full-dimensional Phi_6 transport for every pair of totals.

Work in Q[Y]/(Y^K-2^A), not in a field quotient.  For d=gcd(K,A),
choose Aj-hK=d with gcd(j,K)=1.  T=Y^j/2^h is a monomial basis
permutation and T^K=2^d.  No signed mode is discarded.
"""

from __future__ import annotations

import json
from collections import Counter
from fractions import Fraction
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

HERE = Path(__file__).resolve().parents[1] / 'output'


def bases(K, A):
    d = gcd(K, A)
    return [
        (j, (A * j - d) // K, d)
        for j in range(1, K)
        if gcd(j, K) == 1 and (A * j - d) % K == 0
    ]


def mul(a, b, d):
    K = len(a)
    c = [0] * K
    for i, x in enumerate(a):
        if not x:
            continue
        for j, y in enumerate(b):
            if y:
                c[(i + j) % K] += x * y * ((1 << d) if i + j >= K else 1)
    return tuple(c)


def monomial(K, d, n):
    c = [0] * K
    c[n % K] = 1 << (d * (n // K))
    return tuple(c)


def phi_inverse(K, d):
    L = K // gcd(K, 3)
    num = [0] * K
    for r in range(L):
        ex = 3 * r
        num[ex % K] += (-1) ** r * (1 << (d * (ex // K)))
    plus = tuple(x + y for x, y in zip(monomial(K, d, 0), monomial(K, d, 1)))
    num = mul(num, plus, d)
    den = 1 - (-1) ** L * (1 << (3 * d // gcd(K, 3)))
    num, den = reduced(num, den)
    phi = tuple(
        x - y + z
        for x, y, z in zip(monomial(K, d, 0), monomial(K, d, 1), monomial(K, d, 2))
    )
    need(
        mul(phi, num, d) == (den,) + (0,) * (K - 1), 'inverse in full reducible algebra'
    )
    return num, den, phi


def form(e, j, h):
    K = len(e)
    A = sum(e)
    ss = [0]
    for v in e:
        ss.append(ss[-1] + v)
    ex = [ss[K - 1 - (j * i % K)] + h * i - A * (j * i // K) for i in range(K)]
    n = min(ex)
    return tuple(1 << (x - n) for x in ex), n


def decode(c, A, j, h):
    K = len(c)
    ss = [0] * K
    for i, x in enumerate(c):
        ex = x.bit_length() - 1
        ss[K - 1 - j * i % K] = ex + A * (j * i // K) - h * i
    e = tuple(ss[i + 1] - ss[i] for i in range(K - 1)) + (A - ss[-1] + ss[0],)
    if min(e) < 1:
        return None
    f, _ = form(e, j, h)
    shift = min(x.bit_length() - 1 for x in c)
    need(f == tuple(x >> shift for x in c), 'basis decoding recomposes exactly')
    return e


def local_rule(g, d):
    K = len(g)

    def lift(i):
        q, r = divmod(i, K)
        return Fraction(g[r]) * Fraction(2) ** (-d * q)

    return all(lift(i - 1) in (lift(i), lift(i - 2)) for i in range(K))


def min_weight_set(f, d):
    K = len(f)
    ex = [K * (x.bit_length() - 1) + d * i for i, x in enumerate(f)]
    return min(ex), tuple(i for i, x in enumerate(ex) if x == min(ex))


def trace(e, v, j, h, d, a, den, g, m, b):
    K = len(e)
    A = sum(e)
    D = (1 << A) - m**K
    f, n = form(e, j, h)
    _, nv = form(v, j, h)
    shift = min(x.bit_length() - 1 for x in g)
    q = nv - shift - n
    S = [0]
    V = [0]
    for x in e:
        S.append(S[-1] + x)
    for x in v:
        V.append(V[-1] + x)
    c = [Fraction() for _ in e]
    for i, x in enumerate(a):
        s = j * i % K
        c[s] = Fraction(x, den) * Fraction(2) ** (S[s] + A * (j * i // K) - h * i + q)
    need(sum(c) == 1, 'mass one')
    xs = [Fraction(b * carry(e[i:] + e[:i], m), D) for i in range(K)]
    ys = [Fraction(b * carry(v[i:] + v[:i], m), D) for i in range(K)]
    for i in range(K):
        cc = [
            c[s] * Fraction(2) ** (sum(e[(s + t) % K] for t in range(i)) - V[i])
            for s in range(K)
        ]
        need(sum(cc) == 1, 'all shift mass equations')
        need(
            sum(z * xs[(s + i) % K] for s, z in enumerate(cc)) == ys[i],
            'all signed literal trace rows',
        )
    return c, xs, ys


def inspect(e, m, b, stats, rows):
    K = len(e)
    A = sum(e)
    D = (1 << A) - m**K
    E = abs(D) // gcd(abs(D), abs(b))
    bs = bases(K, A)
    need(bs, 'unit monomial basis exists')
    xs = literal(e, m, b)
    need(xs is not None, 'source literal')
    for j, h, d in bs:
        stats['bases'] += 1
        f, n = form(e, j, h)
        need(decode(f, A, j, h) == e, 'full source basis bijection')
        a, den, phi = phi_inverse(K, d)
        direct = mul(phi, f, d)
        need(power_sparse(direct) == local_rule(f, d), 'full twisted binary local law')
        numer = mul(a, f, d)
        if any(x % den for x in numer):
            continue
        g = tuple(x // den for x in numer)
        if not power_sparse(g):
            continue
        need(local_rule(g, d), 'inverse image obeys twisted local law')
        need(
            min_weight_set(f, d) == min_weight_set(g, d),
            'entire minimum layer preserved',
        )
        stats['sparse'] += 1
        v = decode(g, A, j, h)
        if v is None:
            continue
        stats['words'] += 1
        c, xx, yy = trace(e, v, j, h, d, a, den, g, m, b)
        need(xx == xs, 'trace source agrees')
        integral = all(x.denominator == 1 for x in yy)
        fullunit = gcd(den, abs(D)) == 1
        unit = gcd(den, E) == 1
        need(not unit or integral, 'full-prime-power transfer for all gcds')
        if integral:
            ys = literal(v, m, b)
            need(yy == ys, 'target literal')
        near = D > 0 and 2 ** (A * (K - 1)) < (1 << d) * m ** (K * (K - 1))
        lower = max(yy) < max(xx)
        if near:
            stats['near_words'] += 1
            need(lower, 'generalized near-cell maximum decrease')
        stats['integral'] += integral
        stats['full_D_unit'] += fullunit
        stats['lower'] += lower
        stats['unit_lower'] += unit and lower
        stats['noncoprime_words'] += d > 1
        stats['noncoprime_unit_lower'] += d > 1 and unit and lower
        stats['denominator_failures'] += not integral
        rows.append(
            dict(
                e=e,
                v=v,
                K=K,
                A=A,
                j=j,
                h=h,
                d=d,
                den=den,
                b=b,
                m=m,
                E=E,
                full_D_unit=fullunit,
                unit=unit,
                integral=integral,
                source_rank=rank(e, xs),
                target_max=str(max(yy)),
                lower=lower,
                near=near,
                amplitudes=[str(x) for x in c],
            )
        )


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
    for source in control_rows():
        cs = Counter()
        cr = []
        inspect(tuple(source['source']), source['m'], source['b'], cs, cr)
        controls.append(
            dict(
                m=source['m'], b=source['b'], K=len(source['source']), stats=cs, rows=cr
            )
        )
    (HERE / 'twisted.json').write_text(
        json.dumps(dict(stats=stats, rows=rows, controls=controls), indent=1) + '\n'
    )
    print('FINAL', dict(stats), flush=True)
    print(
        'CONTROLS',
        [(c['m'], c['b'], c['K'], dict(c['stats'])) for c in controls],
        flush=True,
    )
    for row in rows:
        if row['d'] > 1 and row['unit'] and row['lower']:
            print('NONCOPRIME', row, flush=True)


if __name__ == '__main__':
    main()
