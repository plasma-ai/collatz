"""Test whether known strict quotient classes are accessible by unit scaling."""

from fractions import Fraction as F
from itertools import combinations
from .formal_quotient import (
    data,
    prepare,
    solve,
    image,
    normalized,
    canonical,
    norm,
    need,
    strip,
)


def unit_exponents(x):
    if not x or norm(x) != 1:
        return None

    def vp(n, p):
        k = 0
        while n % p == 0:
            n //= p
            k += 1
        return k

    return [
        vp(abs(x.numerator), 2) - vp(x.denominator, 2),
        vp(abs(x.numerator), 3) - vp(x.denominator, 3),
    ]


def run():
    out = []
    for name in ('W1', 'W2'):
        w, d, ns, ts, ls, un = data(name)
        columns, seam, ids, det = prepare(w, ls)
        base = (
            {1: 3, 2: 1, 3: -4}
            if name == 'W1'
            else {1: -3, 7: 29, 9: 1, 12: -61, 16: 34}
        )
        target = (
            {0: 3, 1: -7, 2: -2, 5: 6}
            if name == 'W1'
            else {1: 3, 7: -29, 9: 4, 12: 40, 16: -34, 25: 16}
        )
        current = normalized(solve([columns[i] for i in ids], image(base, columns))[0])
        desired = normalized(
            solve([columns[i] for i in ids], image(target, columns))[0]
        )
        values = [solve([columns[i] for i in ids], col)[0] for col in columns]
        support = {i for i, v in zip(ids, current) if v}
        seen = set()
        hits = []
        triples = {
            tuple(sorted((*ij, k)))
            for ij in combinations(support, 2)
            for k in range(len(w))
            if k not in ij
        }
        triples.update(combinations(range(12), 3))
        if name == 'W2':
            triples.add(tuple(sorted((12, 9, 25))))
        for triple in sorted(triples):
            R = canonical(triple, ls, un)
            r = [sum((v * values[j][t] for j, v in R.items())) for t in range(4)]
            axes = next(
                (
                    (i, j)
                    for i, j in combinations(range(4), 2)
                    if current[i] * r[j] != current[j] * r[i]
                ),
                None,
            )
            if axes is None:
                continue
            i, j = axes
            D = current[i] * r[j] - current[j] * r[i]
            p = (desired[i] * r[j] - desired[j] * r[i]) / D
            q = (current[i] * desired[j] - current[j] * desired[i]) / D
            need(
                all((p * a + q * b == v for a, b, v in zip(current, r, desired))),
                'two-dimensional identity',
            )
            if not p or not q:
                continue
            exps = unit_exponents(p / q)
            if exps is not None:
                ratio = p / q
                actual = normalized(
                    [
                        ratio.numerator * a + ratio.denominator * b
                        for a, b in zip(current, r)
                    ]
                )
                need(
                    actual == desired or actual == [-z for z in desired],
                    'integer unit multipliers realize the claimed primitive representative',
                )
                actual_value = sum((v * un[i] for i, v in zip(ids, actual)))
                need(
                    actual_value and norm(F(actual_value, d)) < 1,
                    'the actual integer output is a strict certificate',
                )
                hits.append(
                    {
                        'triangle': triple,
                        'current_over_increment': str(p / q),
                        'unit_exponents': exps,
                        'overlap': len(set(triple) & support),
                        'desired_rep': {
                            str(k): str(v) for k, v in zip(ids, desired) if v
                        },
                    }
                )
        out.append(
            {
                'word': name,
                'target_norm': str(
                    norm(F(sum((v * un[i] for i, v in zip(ids, desired))), d))
                ),
                'directions_tested': len(triples),
                'unit_direction_hits': hits,
            }
        )
    return out
