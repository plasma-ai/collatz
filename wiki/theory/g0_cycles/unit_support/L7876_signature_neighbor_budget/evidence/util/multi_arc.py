"""Bounded exact tests of disconnected square selectors and proper chords."""

from __future__ import annotations

import json
from fractions import Fraction
from itertools import combinations
from math import comb, gcd, prod
from pathlib import Path
from random import Random

from .checks import literal, need, step

ROOT = Path(__file__).resolve().parents[1] / 'output'


def jump_product(ns, aa, h, cyclic, m=3):
    k = len(h)
    need(len(ns) == k if cyclic else len(ns) == k + 1, 'domain')
    E, beta = sum(x * y for x, y in zip(aa, h)), sum(h)
    if cyclic:
        delta = [h[j - 1] - h[j] for j in range(k)]
    else:
        delta = [-h[0]] + [h[j - 1] - h[j] for j in range(1, k)] + [h[-1]]
    P = prod(n**d for n, d in zip(ns, delta) if d > 0)
    Q = prod(n ** (-d) for n, d in zip(ns, delta) if d < 0)
    if E >= 0:
        P *= 2**E
    else:
        Q *= 2 ** (-E)
    if beta >= 0:
        Q *= m**beta
    else:
        P *= m ** (-beta)
    g = gcd(P, Q)
    return P // g, Q // g, E, delta


def path_test():
    ns, aa, endpoint = literal(19529, length=23)
    ns.append(endpoint)
    need(
        len(ns) == 24 and all(gcd(x, y) == 1 for x, y in combinations(ns, 2)), 'pc path'
    )
    rs = [Fraction(3 * x + 1, 3 * x) for x in ns[:-1]]
    hits, tested, maxj = [], 0, 0
    for plus in combinations(range(23), 12):
        h = [-1] * 23
        for j in plus:
            h[j] = 1
        P, Q, E, delta = jump_product(ns, aa, h, False)
        tested += 1
        maxj = max(maxj, sum(x != 0 for x in delta))
        if tested <= 5:
            need(
                Fraction(P, Q)
                == prod((r**z for r, z in zip(rs, h)), start=Fraction(1)),
                'path identity',
            )
        if abs(P - Q) == 1:
            hits.append(
                dict(
                    h=h,
                    numerator=P,
                    denominator=Q,
                    E=E,
                    jumps=sum(x != 0 for x in delta),
                    positive_eligible=(P - Q == 1 and E > 0),
                )
            )
    need(tested == comb(23, 12), 'complete selector domain')
    # A genuine positive-unit output from a completely coprime ordinary path.
    small_ns, small_aa, small_end = literal(7, length=3)
    small_ns.append(small_end)
    P, Q, E, delta = jump_product(small_ns, small_aa, [-1, 1, 1], False)
    need((P, Q, E) == (364, 363, 2), 'pc positive output')
    return dict(
        states=ns,
        exponents=aa,
        tested=tested,
        max_jump_count=maxj,
        accepted=hits,
        small_pc_witness=dict(
            states=small_ns,
            h=[-1, 1, 1],
            pair=[Q, P],
            ordinary_row=[121, 2, 91],
            delta=delta,
        ),
    )


def cleared_cycle(word):
    k, A = len(word), sum(word)
    D = 2**A - 3**k
    need(D > 0, 'positive word')
    ns = []
    for start in range(k):
        C, B = 0, 0
        for j in range(k):
            C = 3 * C + 2**B
            B += word[(start + j) % k]
        ns.append(C)
    g = gcd(D, *ns)
    ns = [x // g for x in ns]
    c = D // g
    for j, a in enumerate(word):
        need(3 * ns[j] + c == 2**a * ns[(j + 1) % k], 'literal offset cycle')
    return ns, c


def cyclic_test():
    rng = Random(7850)
    out = []
    for k, A in [(5, 8), (7, 12), (9, 16), (11, 18), (13, 22), (15, 24)]:
        seen = set()
        for _ in range(200):
            word = [2] * (A - k) + [1] * (2 * k - A)
            rng.shuffle(word)
            key = min(tuple(word[j:] + word[:j]) for j in range(k))
            if key in seen:
                continue
            ns, c = cleared_cycle(word)
            if len(set(ns)) != k:
                continue
            seen.add(key)
            candidates, hits, seen_labels, maxj = 0, [], {}, 0
            for plus in combinations(range(k), (k + 1) // 2):
                if 2 * sum(word[j] for j in plus) - A != 2:
                    continue
                h = [-1] * k
                for j in plus:
                    h[j] = 1
                P, Q, E, delta = jump_product(ns, word, h, True)
                candidates += 1
                J = tuple(j for j, d in enumerate(delta) if d)
                maxj = max(maxj, len(J))
                # Combinatorial jump set fixes the orientation at weight one.
                need(
                    J not in seen_labels or seen_labels[J] == h,
                    'no same-jump collision',
                )
                seen_labels[J] = h
                if candidates == 1:
                    rs = [Fraction(3 * x + c, 3 * x) for x in ns]
                    need(
                        Fraction(P, Q)
                        == prod((r**z for r, z in zip(rs, h)), start=Fraction(1)),
                        'cycle identity',
                    )
                if P - Q == 1:
                    need(E == 2 and Q % 3 == 0, 'square acceptance')
                    hits.append(dict(h=h, input=Q // 3, successor=P // 4, jumps=len(J)))
            out.append(
                dict(
                    k=k,
                    A=A,
                    word=word,
                    offset=c,
                    states=ns,
                    candidates=candidates,
                    max_jump_count=maxj,
                    accepted=hits,
                )
            )
            if len(seen) == 10:
                break
    return out


def shared_chords():
    counts = {j: dict(shared=0, accepted=0, examples=[]) for j in range(2, 13)}
    for n in range(5, 100001, 2):
        if n % 3 == 0:
            continue
        x, aa = n, []
        for length in range(1, 13):
            x, a = step(x)
            aa.append(a)
            if x == n:
                break
            g = gcd(n, x)
            if length < 2 or g == 1:
                continue
            counts[length]['shared'] += 1
            y, e = step(n // g)
            if y == x // g:
                counts[length]['accepted'] += 1
                counts[length]['examples'].append(
                    dict(
                        source=n,
                        endpoint=x,
                        gcd=g,
                        word=list(aa),
                        row=[n // g, e, x // g],
                    )
                )
    return counts


def main():
    out = {
        'cyclic_disconnected': cyclic_test(),
        'shared_chords': shared_chords(),
        'long_path': path_test(),
    }
    (ROOT / 'multi_arc.json').write_text(json.dumps(out, indent=2))
    print(
        json.dumps(
            {
                'cyclic_sources': len(out['cyclic_disconnected']),
                'cyclic_candidates': sum(
                    x['candidates'] for x in out['cyclic_disconnected']
                ),
                'cyclic_max_jumps': max(
                    x['max_jump_count'] for x in out['cyclic_disconnected']
                ),
                'cyclic_hits': [x for x in out['cyclic_disconnected'] if x['accepted']],
                'shared_chords': out['shared_chords'],
                'long_path': out['long_path'],
            },
            indent=2,
        )
    )


if __name__ == '__main__':
    main()
