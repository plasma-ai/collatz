"""Literal source-derived power-prefix interpolation and original-rank tests."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product
import json
import math
from pathlib import Path
import sys
from common import HERE, ASSETS, ROOT, need, numerators, load


def primitive(w):
    K = len(w)
    for p in range(1, K + 1):
        if K % p == 0 and all((w[i] == w[i % p] for i in range(K))):
            return tuple(w[:p])
    raise AssertionError


def canon(w):
    w = tuple(w)
    return min((w[i:] + w[:i] for i in range(len(w))))


def prefixes(w, i):
    out = [0]
    for t in range(len(w)):
        out.append(out[-1] + w[(i + t) % len(w)])
    return out


def certify(w, inds, coeffs, den, powers, kind):
    K = len(w)
    need(sum(coeffs) == den, 'sum(coeffs) == den')
    b = tuple((powers[t + 1] - powers[t] for t in range(K)))
    if min(b) < 1:
        return None
    need(sum(b) == sum(w), 'sum(b) == sum(w)')
    D, cs = numerators(w)
    Dt, ct = numerators(b)
    need(D == Dt and D > 0, 'D == Dt and D > 0')
    need(
        den * ct[0] == sum((a * cs[i] for a, i in zip(coeffs, inds))),
        'den * ct[0] == sum((a * cs[i] for a, i in zip(coeffs, inds)))',
    )
    g = math.gcd(D, cs[0])
    forcing = D // g
    admitted = all((c % g == 0 for c in ct))
    if math.gcd(D, den) == 1:
        need(admitted, 'admitted')
    if not admitted:
        return dict(
            kind=kind,
            source=w,
            phases=inds,
            coefficients=coeffs,
            denominator=den,
            target=b,
            admitted=False,
        )
    xs = [c // g for c in cs]
    ys = [c // g for c in ct]
    for t, a in enumerate(b):
        need(
            3 * ys[t] + forcing == (1 << a) * ys[(t + 1) % K],
            '3 * ys[t] + forcing == (1 << a) * ys[(t + 1) % K]',
        )
        need(ys[t] > 0 and ys[t] % 2, 'ys[t] > 0 and ys[t] % 2')
    rank = (len(primitive(w)), max(xs))
    target_rank = (len(primitive(b)), max(ys))
    new = canon(primitive(b)) != canon(primitive(w))
    return dict(
        kind=kind,
        source=w,
        phases=inds,
        coefficients=coeffs,
        denominator=den,
        target=b,
        admitted=True,
        source_rank=rank,
        target_rank=target_rank,
        new_cycle=new,
        strict=target_rank < rank and len(primitive(b)) > 1,
        forcing=forcing,
        source_min=min(xs),
        target_min=min(ys),
    )


def inspect(w):
    K = len(w)
    ps = [prefixes(w, i) for i in range(K)]
    rows = []
    for i in range(K):
        for j in range(K):
            if i == j:
                continue
            ds = [ps[j][t] - ps[i][t] for t in range(K + 1)]
            if set(ds) == {0, 2}:
                powers = [(ps[i][t] + ps[j][t]) // 2 for t in range(K + 1)]
                row = certify(w, [i, j], [2, 1], 3, powers, 'convex_2_1')
                need(
                    row is not None and row['admitted'],
                    "row is not None and row['admitted']",
                )
                need(
                    row['target_rank'][1] < row['source_rank'][1],
                    "row['target_rank'][1] < row['source_rank'][1]",
                )
                rows.append(row)
            if set(ds) == {0, 1}:
                powers = [2 * ps[i][t] - ps[j][t] for t in range(K + 1)]
                row = certify(w, [i, j], [3, -1], 2, powers, 'signed_3_m1')
                if row:
                    need(
                        row['admitted']
                        and row['target_rank'][1] > row['source_rank'][1],
                        "row['admitted'] and row['target_rank'][1] > row['source_rank'][1]",
                    )
                    rows.append(row)
    for i, j in combinations(range(K), 2):
        for k in range(K):
            if k in (i, j):
                continue
            powers = []
            for t in range(K + 1):
                if ps[k][t] == ps[i][t]:
                    powers.append(ps[j][t])
                elif ps[k][t] == ps[j][t]:
                    powers.append(ps[i][t])
                else:
                    break
            else:
                row = certify(w, [i, j, k], [1, 1, -1], 1, powers, 'signed_three')
                if row:
                    rows.append(row)
    return rows


def small():
    counts = Counter()
    words = Counter()
    examples = {}
    tested = 0
    for alphabet, maxK in [((1, 2), 12), ((1, 2, 3), 8)]:
        for K in range(2, maxK + 1):
            for w in product(alphabet, repeat=K):
                if not 3**K < 2 ** sum(w) < 4**K:
                    continue
                if primitive(w) != w or canon(w) != w:
                    continue
                tested += 1
                rows = inspect(w)
                keys = set()
                for row in rows:
                    key = (
                        str(alphabet),
                        row['kind'],
                        row.get('new_cycle', False),
                        row.get('strict', False),
                    )
                    counts[key] += 1
                    keys.add(key)
                    examples.setdefault(str(key), row)
                for key in keys:
                    words[key] += 1
    result = dict(
        source_words=tested,
        counts={str(k): v for k, v in counts.items()},
        words={str(k): v for k, v in words.items()},
        examples=examples,
    )
    (HERE / 'small_mixing.json').write_text(json.dumps(result, indent=2))
    print(json.dumps(result), flush=True)


def mechanical():
    K, A = (15601, 24727)
    p = (A - K) // 2
    w = [1 + 2 * (p * (i + 1) // K - p * i // K) for i in range(K)]
    i = 0
    j = pow(p, -1, K) * (K - 1) % K
    u, v = (prefixes(w, i), prefixes(w, j))
    need(
        set((b - a for a, b in zip(u, v))) == {0, 2},
        'set((b - a for a, b in zip(u, v))) == {0, 2}',
    )
    powers = [(a + b) // 2 for a, b in zip(u, v)]
    row = certify(w, [i, j], [2, 1], 3, powers, 'convex_2_1')
    need(
        row and row['admitted'] and row['strict'],
        "row and row['admitted'] and row['strict']",
    )
    D, cs = numerators(w)
    out = dict(
        K=K,
        A=A,
        phases=[i, j],
        g=math.gcd(D, cs[0]),
        floor_min=min(cs) // D,
        source_max_bits=max(cs).bit_length(),
        max_ratio=row['target_rank'][1] / row['source_rank'][1],
        target_primitive=row['target_rank'][0],
        strict=row['strict'],
    )
    (HERE / 'mechanical_mixing.json').write_text(json.dumps(out, indent=2))
    (HERE / 'mechanical_word.json').write_text(
        json.dumps(dict(word=w, phases=[i, j], target=row['target']))
    )
    print(json.dumps(out), flush=True)


if __name__ == '__main__':
    if sys.argv[1] == 'small':
        small()
    elif sys.argv[1] == 'mechanical':
        mechanical()
