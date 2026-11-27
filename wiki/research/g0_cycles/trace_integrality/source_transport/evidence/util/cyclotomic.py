"""Structural test of the odd-K multiplier 1/(pi^2-pi+1).

For pi^K=2 and K odd, (pi^2-pi+1) is invertible over Z[1/3][pi].
Its inverse preserves every full 3x+b cycle integrality ideal.
If g has power-of-two coordinates, f=(1-pi+pi^2)g is also positive
power-of-two coordinatewise iff in each lifted adjacent triple the
middle term equals an endpoint. This is an exact binary-sum identity.
"""

from __future__ import annotations

import json
from collections import Counter
from fractions import Fraction
from math import gcd
from pathlib import Path

from .common import canon, carry, comps, literal, need, primitive, rank
from .dyadic import decode, form, mul, power_sparse
from .quotients import reduced

HERE = Path(__file__).resolve().parents[1] / 'output'


def gamma(K):
    # (1+pi)/(1+pi^3), using the geometric sum even when 3=K.
    L = K // gcd(3, K)
    a = [0] * K
    for r in range(L):
        ex = 3 * r
        a[ex % K] += (-1) ** r * (1 << (ex // K))
    a = mul(a, (1, 1) + (0,) * (K - 2))
    d = 1 - (-1) ** L * 2 ** (3 // gcd(3, K))
    a, d = reduced(a, d)
    need(d in (3, 9), 'odd-K inverse has only prime three downstairs')
    Phi = (1, -1, 1) + (0,) * (K - 3)
    need(mul(Phi, a) == (d,) + (0,) * (K - 1), 'exact inverse of Phi6')
    return a, d, Phi


def local_rule(g):
    K = len(g)

    def lifted(i):
        q, r = divmod(i, K)
        return Fraction(g[r]) * Fraction(2) ** (-q)

    return all(lifted(i - 1) in (lifted(i), lifted(i - 2)) for i in range(K))


def main():
    stats = Counter()
    hits = []
    for K in (3, 5, 7, 9):
        a, d, Phi = gamma(K)
        for A in range(K + 1, 2 * K):
            D = 2**A - 3**K
            if D <= 0 or gcd(K, A) > 1:
                continue
            for e in comps(A, K):
                if not primitive(e) or canon(e) != e:
                    continue
                f = form(e)
                stats['sources'] += 1
                # Test the proved local condition in its direct direction on
                # every source vector, not just on successful inverse images.
                direct = mul(Phi, f)
                need(
                    power_sparse(direct) == local_rule(f),
                    'binary-sum local characterization',
                )
                nums = mul(a, f)
                if any(x % d for x in nums):
                    continue
                g = tuple(x // d for x in nums)
                if not power_sparse(g):
                    continue
                need(
                    local_rule(g) and mul(Phi, g) == f,
                    'every inverse image satisfies local law',
                )
                stats['sparse'] += 1
                v = decode(g, A)
                if v is None:
                    continue
                stats['words'] += 1
                b = D // gcd(D, carry(e, 3))
                xs = literal(e, 3, b)
                ys = literal(v, 3, b)
                need(ys is not None, 'full integer target at same forcing')
                down = rank(v, ys) < rank(e, xs)
                stats['lower'] += down
                hits.append(
                    dict(
                        e=e,
                        v=v,
                        b=b,
                        E=gcd(D, carry(e, 3)),
                        f=f,
                        g=g,
                        lower=down,
                        source_rank=rank(e, xs),
                        target_rank=rank(v, ys),
                    )
                )
    (HERE / 'cyclotomic.json').write_text(
        json.dumps(dict(stats=stats, hits=hits), indent=1) + '\n'
    )
    print(dict(stats), flush=True)
    for h in hits:
        print(json.dumps(h), flush=True)


if __name__ == '__main__':
    main()
