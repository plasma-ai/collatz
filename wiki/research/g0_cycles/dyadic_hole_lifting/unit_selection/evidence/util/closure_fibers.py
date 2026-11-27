"""First tests for escaping an entire closing-value fiber.

The finite unit search seeks a raw strict value, before division by any
nonunit content. Such a move survives every addition of an evaluated zero.
No failure in this finite search asserts absence at unbounded unit scales.
"""

from fractions import Fraction as F
from itertools import combinations
from math import gcd, lcm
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
from .cross_block import combine, value


def primitive(c):
    g = gcd(*c.values()) if c else 0
    return ({i: z // g for i, z in c.items() if z} if g else {}, g)


def raw_escape(C, ls, un, d):
    A = value(C, un)
    ua = abs(A) // strip(A)
    aa = A // ua
    p0, q0 = (ls.index(1), ls.index(2))
    triples = set(combinations(range(12), 3))
    triples.update(
        (tuple(sorted((p0, q0, k))) for k in range(len(ls)) if k not in (p0, q0))
    )
    triangles = []
    for ids in sorted(triples):
        R = canonical(ids, ls, un)
        B = value(R, un)
        if B:
            ub = abs(B) // strip(B)
            triangles.append((F(strip(B), d), ids, R, B // ub, ub))
    triangles.sort(key=lambda z: z[0])
    units = []
    for a in range(-6, 7):
        for b in range(-6, 7):
            p = 2 ** max(a, 0) * 3 ** max(b, 0)
            q = 2 ** max(-a, 0) * 3 ** max(-b, 0)
            units.append((abs(a) + abs(b), a, b, p, q))
    units.sort()
    checked = 0
    best = None
    for _, ids, R, bb, ub in triangles:
        for _, a, b, p, q in units:
            for sign in (-1, 1):
                v = p * aa + sign * q * bb
                checked += 1
                if not v:
                    continue
                N = F(strip(v), d)
                if best is None or N < best[0]:
                    P, Q = (p * ub, sign * q * ua)
                    g = gcd(P, Q)
                    P, Q = (P // g, Q // g)
                    raw = combine({i: P * z for i, z in C.items()}, R, Q)
                    need(
                        norm(F(value(raw, un), d)) == N,
                        'unit-scaled raw value is realized',
                    )
                    best = (
                        N,
                        {
                            'triangle': ids,
                            'p': str(P),
                            'q': str(Q),
                            'normalized_unit_exponents': [a, b],
                            'raw_norm': str(N),
                            'presentations_through_hit': checked,
                        },
                    )
                if N < 1:
                    return best[1]
    return {
        'strict_raw_escape': False,
        'presentations': checked,
        'best': best[1] if best else None,
    }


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
        strict = (
            {0: 3, 1: -7, 2: -2, 5: 6}
            if name == 'W1'
            else {0: -14, 4: 31, 1: -1, 10: -16}
        )
        v = normalized(solve([columns[i] for i in ids], image(base, columns))[0])
        C = {i: int(x) for i, x in zip(ids, v) if x}
        r = normalized(solve([columns[i] for i in ids], image(strict, columns))[0])
        R = {i: int(x) for i, x in zip(ids, r) if x}
        Z, gz = primitive(
            combine({i: value(R, un) * z for i, z in C.items()}, R, -value(C, un))
        )
        need(
            value(Z, un) == 0 and image(Z, columns) != [0] * 4,
            'closing zero is not a free-initial-value identity',
        )
        old_tri = (1, 5, 9) if name == 'W1' else (9, 12, 25)
        old_p, old_q = (-9, 8) if name == 'W1' else (9, 2**20)
        old_R = canonical(old_tri, ls, un)
        raw = combine({i: old_p * z for i, z in C.items()}, old_R, old_q)
        rec = {
            'word': name,
            'closing_zero': {str(i): str(z) for i, z in Z.items()},
            'original_raw_norm': str(norm(F(value(raw, un), d))),
            'padding_tests': [],
        }
        rec['raw_escape'] = raw_escape(C, ls, un, d)
        escape = rec['raw_escape']
        new_R = canonical(escape['triangle'], ls, un)
        for t in (1, 6, 6**10, 6**100):
            CT = combine(C, Z, t)
            cn = normalized(solve([columns[i] for i in ids], image(CT, columns))[0])
            CTn = {i: int(x) for i, x in zip(ids, cn) if x}
            ratio = F(value(CTn, un), value(C, un))
            need(norm(ratio) == 1, 'tested starting states have unit-associated values')
            pp = F(old_p) / ratio
            qq = F(old_q)
            scale = lcm(pp.denominator, qq.denominator)
            need(
                strip(scale) == 1,
                'adjusting to the new primitive state clears units only',
            )
            raw = combine(
                {i: int(pp * scale) * z for i, z in CTn.items()}, old_R, int(qq * scale)
            )
            rr = normalized(solve([columns[i] for i in ids], image(raw, columns))[0])
            new_p = F(int(escape['p'])) / ratio
            new_q = F(int(escape['q']))
            new_scale = lcm(new_p.denominator, new_q.denominator)
            new_raw = combine(
                {i: int(new_p * new_scale) * z for i, z in CTn.items()},
                new_R,
                int(new_q * new_scale),
            )
            need(
                norm(F(value(new_raw, un), d)) == F(escape['raw_norm']),
                'new raw escape is constant over the complete evaluated fiber',
            )
            new_rep = normalized(
                solve([columns[i] for i in ids], image(new_raw, columns))[0]
            )
            new_norm = norm(F(sum((v * un[i] for i, v in zip(ids, new_rep))), d))
            need(new_norm <= F(escape['raw_norm']) < 1, 'primitive output stays strict')
            rec['padding_tests'].append(
                {
                    't': str(t),
                    'state_norm': str(norm(F(value(CTn, un), d))),
                    'old_move_norm': str(
                        norm(F(sum((v * un[i] for i, v in zip(ids, rr))), d))
                    ),
                    'raw_escape_norm': str(new_norm),
                }
            )
        out.append(rec)
    return out
