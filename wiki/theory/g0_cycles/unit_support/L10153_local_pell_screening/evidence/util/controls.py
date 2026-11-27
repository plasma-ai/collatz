"""Global mirror mean bounds from finite integer-minimum classifications."""

from fractions import Fraction as Q
from math import gcd, isqrt
from pathlib import Path
import json

OUT = Path(__file__).resolve().parent.parent / 'output'


def check(c, m):
    if not c:
        raise ArithmeticError(m)


def cyc(m, q, n):
    seen = {}
    path = []
    while n not in seen:
        check(len(path) < 10000 and n < 10**80, 'unresolved bounded-minimum orbit')
        seen[n] = len(path)
        path.append(n)
        y = m * n + q
        a = 0
        check(y > 0, 'positive')
        while y % 2 == 0:
            y //= 2
            a += 1
        n = y
    c = path[seen[n] :]
    i = c.index(min(c))
    c = c[i:] + c[:i]
    w = []
    for i, x in enumerate(c):
        y = m * x + q
        a = 0
        while y % 2 == 0:
            y //= 2
            a += 1
        check(y == c[(i + 1) % len(c)], 'literal row')
        w.append(a)
    return c, w


def fac(n):
    n = abs(n)
    f = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            f[p] = f.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


def wv(x, j):
    prev = 0
    cur = 1
    for _ in range((j - 1) // 2):
        prev, cur = cur, 2 * x * cur - prev
    return cur + prev, cur - prev


def least_x(x):
    f = fac(x * x - 1)
    d = 1
    for p, e in f.items():
        if e % 2:
            d *= p
    check(d > 1, 'nonsquare')
    for z in range(2, x):
        t = z * z - 1
        if t % d == 0:
            y = isqrt(t // d)
            check(y * y != t // d, 'base not fundamental')
    return d


def run():
    out = {}
    for q, powr, powk, cut in [(5, 5, 3, 29), (13, 8, 5, 415)]:
        threshold = Q(powr, powk)
        check(Q(3 * cut + q, cut) ** powk < 2**powr, 'minimum bound')
        records = {}
        cycles = {}
        for n in range(1, cut, 2):
            c, w = cyc(3, q, n)
            mean = Q(sum(w), len(w))
            records[n] = c[0]
            cycles[c[0]] = {
                'states': c,
                'word': w,
                'mean': str(mean),
                'primitive': gcd(*c, q) == 1,
            }
            check(mean >= 2 or mean <= threshold, 'unexpected higher mean below two')
        check(any(Q(v['mean']) == threshold for v in cycles.values()), 'attained')
        out[f'q{q}_maximal_mean_below_two'] = {
            'threshold': str(threshold),
            'min_less_than': cut,
            'all_starts': records,
            'cycles': cycles,
        }
    # Explicit full-index primitive overlap on the same fundamental bases as the
    # retained g7 control, with different indices.
    g = 7
    s = 3
    r = 1
    j = 13
    J = 91
    a = 4
    u = g**s
    v = g**r
    prev = (2**a * v - 1) // 3
    X = 6 * u + 1
    Y = 6 * prev + 1
    Dout = least_x(X)
    Din = least_x(Y)
    W, _ = wv(X, j)
    _, V = wv(Y, J)
    check(W % 181 == V % 181 == 0, 'common prime')
    check(all(wv(X, h)[0] % 181 for h in range(1, j, 2)), 'W primitive')
    check(all(wv(Y, h)[1] % 181 for h in range(1, J, 2)), 'V primitive')

    def vp(n, p):
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        return e

    check(vp(W, 7) == 0 and vp(V, 7) == 1, 'retained-prime law')
    check(7 * W % 11 == 9 and V % 11 == 7, 'exact mismatch')
    # Every lifted row is an actual ordinary positive unit row.
    wo, vo = wv(X, j)
    wi, vi = wv(Y, J)
    base_next = 3 * u + 1
    ao = 0
    while base_next % 2 == 0:
        base_next //= 2
        ao += 1
    incoming = [prev * wi**2, v * vi**2]
    outgoing = [u * wo**2, base_next * vo**2]
    check(3 * incoming[0] + 1 == 2**a * incoming[1], 'literal incoming')
    check(3 * outgoing[0] + 1 == 2**ao * outgoing[1], 'literal outgoing')
    check(incoming[1] != outgoing[0], 'unmatched junction')
    check(all(n % 2 and n % 3 for n in incoming + outgoing), 'ordinary eligibility')
    out['full_index_primitive_overlap'] = {
        'g': g,
        'r': r,
        's': s,
        'j': j,
        'J': J,
        'a_incoming': a,
        'a_outgoing': ao,
        'base_incoming': [prev, v],
        'base_outgoing': [u, base_next],
        'fundamental_radicands': [Din, Dout],
        'W': str(W),
        'V': str(V),
        'common_primitive_prime': 181,
        'valuations_at_181': [vp(W, 181), vp(V, 181)],
        'retained_7_valuations': [vp(W, 7), vp(V, 7)],
        'mismatch_mod11': [7 * W % 11, V % 11],
        'lifted_incoming': list(map(str, incoming)),
        'lifted_outgoing': list(map(str, outgoing)),
    }
    # Exact literal source supports including every specified sign/multiplier control.
    controls = []
    for m, q, start in [
        (3, -1, 5),
        (3, -1, 17),
        (5, 1, 13),
        (5, 1, 17),
        (3, 5, 19),
        (3, 13, 211),
        (5, 3, 3),
        (5, 3, 43),
        (5, 3, 53),
        (5, 3, 61),
        (7, 1, 1),
    ]:
        c, w = cyc(m, q, start)
        support = {2}
        for n in c:
            support.update(fac(m * n))
            support.update(fac(m * n + q))
        controls.append(
            {
                'm': m,
                'q': q,
                'states': c,
                'word': w,
                'support': sorted(support),
                'rows': [
                    [m * n, q, 2**a, c[(i + 1) % len(c)]]
                    for i, (n, a) in enumerate(zip(c, w))
                ],
            }
        )
    # The rational unit and ordinary offset47 words share their exponent word,
    # but their literal equations and normalized support are recorded separately.
    w = (1, 1, 1, 4)
    n = [65, 121, 205, 331]
    for q, scale in [(1, 47), (47, 1)]:
        rows = []
        support = {2, 3}
        for i, (x, a) in enumerate(zip(n, w)):
            x = Q(x, scale)
            y = Q(n[(i + 1) % 4], scale)
            check(3 * x + q == 2**a * y, 'offset47 literal control')
            for z in (3 * x, 3 * x + q):
                support.update(fac(z.numerator))
                support.update(fac(z.denominator))
            rows.append([str(3 * x), q, a, str(y)])
        controls.append(
            {
                'm': 3,
                'q': q,
                'states': [str(Q(x, scale)) for x in n],
                'word': w,
                'support': sorted(support),
                'rows': rows,
            }
        )
    out['literal_controls'] = controls
    (OUT / 'controls.json').write_text(json.dumps(out, indent=2))
    print(
        'q5 maximal below2',
        out['q5_maximal_mean_below_two']['threshold'],
        'checked',
        len(out['q5_maximal_mean_below_two']['all_starts']),
        'starts',
    )
    print(
        'q13 maximal below2',
        out['q13_maximal_mean_below_two']['threshold'],
        'checked',
        len(out['q13_maximal_mean_below_two']['all_starts']),
        'starts',
    )
    print(
        'full-index primitive overlap',
        {
            k: v
            for k, v in out['full_index_primitive_overlap'].items()
            if not k.startswith('lifted')
        },
    )
    print('literal control count', len(controls))

    return out
