"""First test: quotient only identities valid for a free initial value.

Retains both affine coefficients and does not substitute the closing rational
value or divide by the cycle denominator. No universal minor theorem is claimed.
"""

from fractions import Fraction as F
from itertools import combinations
from math import gcd, lcm
from .cross_block import (
    data,
    value,
    need,
    norm,
    strip,
    QUADS,
    zero_vector,
    combine,
    canonical,
    controls,
)


def solve(cols, rhs):
    n = len(cols)
    mat = [[cols[j][i] for j in range(n)] + [F(rhs[i])] for i in range(n)]
    det = F(1)
    for j in range(n):
        pivot = next((i for i in range(j, n) if mat[i][j]), None)
        if pivot is None:
            return (None, F(0))
        if pivot != j:
            mat[j], mat[pivot] = (mat[pivot], mat[j])
            det = -det
        v = mat[j][j]
        det *= v
        mat[j] = [x / v for x in mat[j]]
        for i in range(n):
            if i == j:
                continue
            v = mat[i][j]
            mat[i] = [x - v * y for x, y in zip(mat[i], mat[j])]
    return ([mat[i][-1] for i in range(n)], det)


def matrix(w, ls, q=3, c=1):
    A, B = (F(1), F(0))
    columns = []
    for a, l in zip(w, ls):
        columns.append((F(1), F(l), l * A, l * B))
        A, B = (q * A / (1 << a), (q * B + c) / (1 << a))
    return (columns, (A, B))


def image(c, columns):
    return [sum((v * columns[j][i] for j, v in c.items())) for i in range(4)]


def prepare(w, ls, q=3, c=1):
    columns, seam = matrix(w, ls, q, c)
    for ids in combinations(range(min(24, len(w))), 4):
        v, det = solve([columns[i] for i in ids], [0] * 4)
        if det and norm(det) == 1:
            return (columns, seam, ids, det)
    return (columns, seam, None, None)


def normalized(v):
    scale = lcm(*(z.denominator for z in v))
    need(strip(scale) == 1, 'normal form only clears unit denominators')
    v = [int(z * scale) for z in v]
    g = gcd(*v)
    return [F(z // g) for z in v] if g else v


def short_escape(c, columns, ids, ls, un, d):
    """A first successful bounded move after formal normalization, if found."""
    vectors = [solve([columns[i] for i in ids], col)[0] for col in columns]
    current = normalized(solve([columns[i] for i in ids], image(c, columns))[0])
    support = {i for i, v in zip(ids, current) if v}
    seen = set()
    attempts = 0
    for anchors in combinations(sorted(support), 2):
        for k in range(len(ls)):
            if k in anchors:
                continue
            triple = tuple(sorted((*anchors, k)))
            if triple in seen:
                continue
            seen.add(triple)
            R = canonical(triple, ls, un)
            r = [sum((v * vectors[j][t] for j, v in R.items())) for t in range(4)]
            for p in (1, 2, 3):
                for q in (-3, -2, -1, 1, 2, 3):
                    if gcd(p, q) != 1:
                        continue
                    out = normalized([p * a + q * b for a, b in zip(current, r)])
                    z = sum((v * un[i] for i, v in zip(ids, out)))
                    attempts += 1
                    if z and norm(F(z, d)) < 1:
                        return {
                            'input_rep': {
                                str(i): str(v) for i, v in zip(ids, current) if v
                            },
                            'triangle': triple,
                            'p': p,
                            'q': q,
                            'output_rep': {
                                str(i): str(v) for i, v in zip(ids, out) if v
                            },
                            'norm': str(norm(F(z, d))),
                            'presentations_before_hit': attempts,
                        }
    return {'presentations': attempts, 'strict_escape': False}


def run():
    out = []
    for name in ('W1', 'W2'):
        w, d, ns, ts, ls, un = data(name)
        columns, seam, ids, det = prepare(w, ls)
        need(ids is not None, 'tested word has a four-column unit minor')
        x = F(ns[0], d)
        need(seam[0] * x + seam[1] == x, 'formal seam recovers exact closure')
        need(
            all((col[2] * x + col[3] == F(U, d) for col, U in zip(columns, un))),
            'every formal state equals the held state after evaluation',
        )
        tests = {}
        if name == 'W1':
            base = {1: 3, 2: 1, 3: -4}
            zeros = [zero_vector(quad, ls, un) for quad in QUADS]
            need(
                all((image(z, columns) == [0] * 4 for z in zeros)),
                'all seven padding zeros vanish before imposing closure',
            )
            padded = {i: 6**747 * v for i, v in base.items()}
            for z in zeros:
                padded = combine(padded, z)
            tests = {
                'base_unit': base,
                'padded': padded,
                'strict_four_point': {0: 3, 1: -7, 2: -2, 5: 6},
            }
        else:
            tests = {
                'strict_four_point': {0: -14, 4: 31, 1: -1, 10: -16},
                'C2': {1: -3, 7: 29, 9: 1, 12: -61, 16: 34},
                'D': {1: 3, 7: -29, 9: 4, 12: 40, 16: -34, 25: 16},
                'E': {1: 9, 7: -94, 9: 27, 12: 120, 16: -110, 25: 48},
            }
        reps = {}
        for label, c in tests.items():
            rhs = image(c, columns)
            v, _ = solve([columns[i] for i in ids], rhs)
            scale = lcm(*(z.denominator for z in v))
            need(strip(scale) == 1, 'normal form clears only two-prime units')
            R = {i: int(z * scale) for i, z in zip(ids, v) if z}
            need(
                image(R, columns) == [scale * z for z in rhs],
                'all four formal coordinates retained',
            )
            need(
                value(R, un) == scale * value(c, un),
                'actual value retained by an identity',
            )
            need(norm(F(value(R, un), d)) == norm(F(value(c, un), d)), 'norm retained')
            common = gcd(*R.values())
            primitive = {i: z // common for i, z in R.items()}
            need(
                norm(F(value(primitive, un), d)) <= norm(F(value(c, un), d)),
                'primitive norm cannot rise',
            )
            reps[label] = {
                'formal_affine': [str(z) for z in rhs[2:]],
                'integer_rep': {str(i): str(z) for i, z in R.items()},
                'scale': str(scale),
                'primitive_divisor': str(common),
                'primitive_rep': {str(i): str(z) for i, z in primitive.items()},
                'primitive_norm': str(norm(F(value(primitive, un), d))),
            }
        if name == 'W1':
            need(
                reps['base_unit']['primitive_rep'] == reps['padded']['primitive_rep'],
                'formal zero quotient and primitive unit normalization remove padding',
            )
        escape = short_escape(
            tests['base_unit'] if name == 'W1' else tests['C2'], columns, ids, ls, un, d
        )
        out.append(
            {
                'word': name,
                'pivots': ids,
                'unit_minor': str(det),
                'rank': 4,
                'seam': [str(z) for z in seam],
                'representatives': reps,
                'short_escape': escape,
            }
        )
    control_tests = []
    for row in controls():
        ns = row['states']
        w = row['word']
        q = row['q']
        c = row['c']
        H = max((n.bit_length() - 1 for n in ns))
        ls = [1 << H - (n.bit_length() - 1) for n in ns]
        un = [l * n for l, n in zip(ls, ns)]
        columns, seam, ids, det = prepare(w, ls, q, c)
        checked = 0
        if ids is not None:
            for triple in combinations(range(len(w)), 3):
                C = canonical(triple, ls, un)
                v = normalized(solve([columns[i] for i in ids], image(C, columns))[0])
                z = sum((x * un[i] for i, x in zip(ids, v)))
                need(
                    not z or norm(z) >= 1,
                    'formal normalization preserves the integer control',
                )
                checked += 1
        else:
            for i, j in combinations(range(len(ns)), 2):
                need(
                    norm(F(ns[i] - ns[j])) >= 1,
                    'short control keeps every integer pair',
                )
                checked += 1
        control_tests.append(
            {'q': q, 'c': c, 'seed': row['seed'], 'unit_pivots': ids, 'checks': checked}
        )
    return {'words': out, 'controls': control_tests}
