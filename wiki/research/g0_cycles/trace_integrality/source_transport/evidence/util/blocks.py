"""Exact shared-determinant windows from complete integer sources.

Count cells alone do not specify a source word. Regenerate the 196 shared
count pairs through target period forty and source period eighty, then test every applicable cell on all primitive coprime
changed-forcing sources through K=9 and on all retained controls.
"""

from __future__ import annotations

import json
from collections import Counter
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

HERE = Path(__file__).resolve().parents[1] / 'output'


def inspect(e, m, b, xs):
    K, A = len(e), sum(e)
    D = (1 << A) - m**K
    E = abs(D) // gcd(abs(D), abs(b))
    S = [0]
    for v in e + e:
        S.append(S[-1] + v)
    cases = []
    for t in range(2, K):
        # n<2t is the ordinary nonfixed target range. Controls also use
        # their full sign-compatible range up to the literal positivity cap.
        top = (
            2 * t if m == 3 and b > 0 else (m**t).bit_length() + abs(b).bit_length() + A
        )
        for n in range(t, top):
            delta = (1 << n) - m**t
            if delta == 0 or delta * b <= 0:
                continue
            d = abs(delta)
            if E % d:
                continue
            a = [pow(2, S[j], d) * pow(m, -j - 1, d) % d for j in range(2 * K)]
            need(a[:K] == a[K:], 'shared modulus makes units periodic')
            need(sum(a[:K]) % d == 0, 'source supplies whole-period zero')
            bs = [sum(a[u : u + t]) % d for u in range(K)]
            need(sum(bs) % d == 0, 'sum of block sums')
            per = next(
                p
                for p in range(1, K + 1)
                if K % p == 0 and all(a[j] == a[(j + p) % K] for j in range(K))
            )
            admissible = []
            for u in range(K):
                rot = e[u:] + e[:u]
                k = n - sum(rot[: t - 1])
                if k < 1:
                    continue
                target = rot[: t - 1] + (k,)
                r = carry(target, m)
                need((bs[u] == 0) == (r % d == 0), 'unit block equals word carry')
                y = literal(target, m, b)
                if y is not None:
                    need((b * r) % delta == 0, 'literal closure')
                admissible.append(
                    dict(
                        u=u,
                        k=k,
                        B=bs[u],
                        word=target,
                        ordinary_carry_zero=r % d == 0,
                        target=y,
                        rank=rank(target, y) if y else None,
                    )
                )
            if not admissible:
                continue
            cases.append(
                dict(
                    t=t,
                    n=n,
                    delta=delta,
                    period_a=per,
                    a=a[:K],
                    B=bs,
                    admissible=admissible,
                )
            )
    return dict(e=e, m=m, b=b, xs=xs, K=K, A=A, D=D, E=E, cells=cases)


def main():
    orders = [
        dict(t=t, a=a, delta=(1 << a) - 3**t)
        for t in range(2, 41)
        for a in range(t + 1, 2 * t)
        if (1 << a) - 3**t > 1
    ]
    count_pairs = []
    for r in orders:
        t, n, d = r['t'], r['a'], r['delta']
        for K in range(t + 1, 81):
            for A in range(K + 1, 2 * K):
                D = 2**A - 3**K
                if D > 0 and gcd(K, A) == 1 and D % d == 0:
                    count_pairs.append(dict(K=K, A=A, t=t, n=n, delta=d))
    need(len(count_pairs) == 196, 'regenerate all shared count pairs')
    stats = Counter()
    cases = []
    for K in range(2, 10):
        for A in range(K + 1, 2 * K):
            D = (1 << A) - 3**K
            if D <= 0 or gcd(K, A) > 1:
                continue
            for e in comps(A, K):
                if not primitive(e) or canon(e) != e:
                    continue
                b = D // gcd(D, carry(e, 3))
                xs = literal(e, 3, b)
                stats['sources'] += 1
                stats['ordinary_sources'] += b == 1
                result = inspect(e, 3, b, xs)
                if result['cells']:
                    cases.append(result)
                for c in result['cells']:
                    stats['source_cells'] += 1
                    stats['phases'] += len(c['admissible'])
                    stats['zero_blocks'] += sum(
                        p['ordinary_carry_zero'] for p in c['admissible']
                    )
                    stats['literal_closures'] += sum(
                        p['target'] is not None for p in c['admissible']
                    )
                    stats['period_a_divides_t'] += c['t'] % c['period_a'] == 0
                    stats['cells_without_zero'] += not any(
                        p['ordinary_carry_zero'] for p in c['admissible']
                    )
        print('K', K, dict(stats), flush=True)
    controls = []
    for c in control_rows():
        result = inspect(tuple(c['source']), c['m'], c['b'], c['source_values'])
        controls.append(result)
        if c['m'] == 3 and c['b'] == -1:
            # Negation preserves the unit sequence and the word carries.
            ys = [-x for x in c['source_values']]
            need(
                all(
                    3 * y + 1 == 2**a * z
                    for y, a, z in zip(ys, c['source'], ys[1:] + ys[:1])
                ),
                'negative ordinary mirror literal rows',
            )
    out = dict(count_pairs=count_pairs, stats=stats, cases=cases, controls=controls)
    (HERE / 'blocks.json').write_text(json.dumps(out, indent=1) + '\n')
    print('FINAL', dict(stats), flush=True)
    if cases:
        print('FIRST WITNESS', json.dumps(cases[0]), flush=True)


if __name__ == '__main__':
    main()
