"""Binomial quotients, full odd-denominator check, exact rank.

Use at most two factors pi^j +/-1 or their inverses, including repeated
factors. Every inverse is an exact geometric sum in Q[pi], pi^K=2.
Only multipliers whose reduced scalar denominator is coprime to the full
source residual E give an automatic integrality supplier.
"""

from __future__ import annotations

import json
from collections import Counter
from itertools import combinations_with_replacement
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
from .dyadic import decode, form, mul, power_sparse

HERE = Path(__file__).resolve().parents[1] / 'output'


def reduced(a, d):
    g = gcd(d, gcd(*a))
    if d < 0:
        g = -g
    return tuple(x // g for x in a), d // g


def rational_factors(K):
    fs = []
    identity = (1,) + (0,) * (K - 1)
    for j in range(1, K):
        for s in (-1, 1):
            f = [0] * K
            f[0] = s
            f[j] = 1
            name = f'(pi^{j}{s:+d})'
            fs.append((name, tuple(f), 1))
            L = K // gcd(j, K)
            g = [0] * K
            # Inverse of X-1: sum X^r/(X^L-1).
            # Inverse of X+1: sum (-X)^r/(1-(-X)^L).
            for r in range(L):
                ex = j * r
                g[ex % K] += (1 if s == -1 else (-1) ** r) * (1 << (ex // K))
            d = (
                (1 << (j // gcd(j, K))) - 1
                if s == -1
                else 1 - (-1) ** L * (1 << (j // gcd(j, K)))
            )
            g, d = reduced(g, d)
            need(mul(f, g) == tuple(d * x for x in identity), 'exact binomial inverse')
            fs.append((name + '^-1', g, d))
    seen = {}
    for name, a, d in fs:
        seen.setdefault((a, d), name)
    for (an, a, ad), (bn, b, bd) in combinations_with_replacement(fs, 2):
        c, d = reduced(mul(a, b), ad * bd)
        seen.setdefault((c, d), an + ' * ' + bn)
    return [(name, a, d) for (a, d), name in seen.items() if sum(x != 0 for x in a) > 1]


def inspect(e, m, b):
    K = len(e)
    A = sum(e)
    D = (1 << A) - m**K
    if gcd(K, A) > 1:
        return None
    E = abs(D) // gcd(abs(D), abs(b))
    f = form(e)
    xs = literal(e, m, b)
    stats = Counter()
    hits = []
    for name, a, d in rational_factors(K):
        stats['tests'] += 1
        c = mul(a, f)
        if any(x % d for x in c):
            continue
        c = tuple(x // d for x in c)
        if not power_sparse(c):
            continue
        stats['sparse'] += 1
        v = decode(c, A)
        if v is None:
            continue
        stats['word'] += 1
        automatic = gcd(d, E) == 1
        ys = literal(v, m, b)
        if automatic:
            need(ys is not None, 'unit-denominator ideal transfer')
        if ys is None:
            stats['denominator_failure'] += 1
            continue
        need(carry(v, m) % E == 0, 'all prime-power target closure')
        lower = rank(v, ys) < rank(e, xs)
        stats['integral'] += 1
        stats['automatic'] += automatic
        stats['lower'] += lower
        stats['automatic_lower'] += automatic and lower
        stats['E>1_lower'] += E > 1 and lower
        hits.append(
            dict(
                name=name,
                coefficients=a,
                denominator=d,
                v=v,
                ys=ys,
                lower=lower,
                automatic=automatic,
                rank=rank(v, ys),
            )
        )
    return dict(
        e=e, m=m, b=b, E=E, xs=xs, source_rank=rank(e, xs), stats=stats, hits=hits
    )


def main():
    # Cache the fixed exact multiplier list for each K.
    global rational_factors
    from functools import cache

    rational_factors = cache(rational_factors)
    stats = Counter()
    examples = []
    all_lower = []
    for K in range(2, 10):
        for A in range(K + 1, 2 * K):
            D = (1 << A) - 3**K
            if D <= 0 or gcd(K, A) > 1:
                continue
            for e in comps(A, K):
                if not primitive(e) or canon(e) != e:
                    continue
                b = D // gcd(D, carry(e, 3))
                result = inspect(e, 3, b)
                stats.update(result['stats'])
                stats['sources'] += 1
                stats['ordinary_sources'] += b == 1
                if result['stats']['lower']:
                    all_lower.append(result)
                if result['E'] > 1 and result['hits']:
                    examples.append(result)
        print('K', K, dict(stats), flush=True)
    controls = []
    for c in control_rows():
        # The general quotient census is bounded at period eighteen; longer controls are tested
        # in the full-dimensional family. All control types are retained there.
        if len(c['source']) > 18:
            continue
        result = inspect(tuple(c['source']), c['m'], c['b'])
        if result:
            controls.append(result)
    (HERE / 'quotients.json').write_text(
        json.dumps(
            dict(
                stats=stats, examples=examples, all_lower=all_lower, controls=controls
            ),
            indent=1,
        )
        + '\n'
    )
    print('FINAL', dict(stats), flush=True)
    print(
        'CONTROLS', [(c['m'], c['b'], dict(c['stats'])) for c in controls], flush=True
    )


if __name__ == '__main__':
    main()
