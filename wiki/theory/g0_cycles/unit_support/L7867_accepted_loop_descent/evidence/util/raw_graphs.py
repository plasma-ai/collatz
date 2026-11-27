"""Exact accepted endpoint graphs and all simple loops on the listed finite sources."""

import json
from fractions import Fraction
from math import gcd
from pathlib import Path

from .first_tests import literal, need, odd_part

ROOT = Path(__file__).resolve().parents[1] / 'output'


def cycle_value(es, m, c):
    A = 0
    C = 0
    r = len(es)
    for i, e in enumerate(es):
        C += m ** (r - 1 - i) * 2**A
        A += e
    D = 2**A - m**r
    need(D != 0, 'nonzero conductor')
    x = Fraction(c * C, D)
    xs = [x]
    for e in es[:-1]:
        xs.append((m * xs[-1] + c) / 2**e)
    need((m * xs[-1] + c) / 2 ** es[-1] == x, 'unit closure')
    return D, C, xs


def graph_test(name, states, m=3, c=1):
    ns = sorted(set(states))
    edges = {n: [] for n in ns}
    for n in ns:
        for y in ns:
            if n == y:
                continue
            g = gcd(n, y)
            xx, yy = n // g, y // g
            z, e = odd_part(m * xx + c)
            if z == yy and e > 0:
                need(2**e * y - m * n == c * g, 'raw row')
                edges[n].append(dict(dst=y, g=g, e=e, x=xx, y=yy))
    loops = []

    def walk(start, visited, arc):
        need(len(loops) < 100000, 'loop enumeration cap reached')
        for edge in edges[visited[-1]]:
            nxt = edge['dst']
            if nxt == start:
                es = [z['e'] for z in arc] + [edge['e']]
                gs = [z['g'] for z in arc] + [edge['g']]
                D, C, xs = cycle_value(es, m, c)
                need(c * D > 0 and all(z > 0 for z in xs), 'positive normalization')
                need(all(x <= N for x, N in zip(xs, visited)), 'weak raw comparison')
                if max(gs) > 1:
                    need(all(x < N for x, N in zip(xs, visited)), 'strict raw descent')
                if (m, c) == (3, 1):
                    need(1 in es, 'a distinct-state gcd loop must contain exponent one')
                    need(len(set(xs)) > 1, 'nontrivial rational normalization')
                integral = xs[0].denominator == 1
                need(
                    integral == all(z.denominator == 1 for z in xs),
                    'common denominator',
                )
                loops.append(
                    dict(
                        states=visited,
                        word=es,
                        normalizers=gs,
                        D=D,
                        C=C,
                        unit_states=list(map(str, xs)),
                        integral=integral,
                        proper=max(gs) > 1,
                    )
                )
            elif nxt > start and nxt not in visited:
                walk(start, visited + [nxt], arc + [edge])

    for n in ns:
        walk(n, [n], [])
    result = dict(
        states=ns,
        m=m,
        c=c,
        edges=[dict(src=n, **e) for n in ns for e in edges[n]],
        loops=loops,
        complete=True,
    )
    print(
        name,
        'states',
        len(ns),
        'edges',
        len(result['edges']),
        'loops',
        len(loops),
        'proper',
        sum(loop['proper'] for loop in loops),
        'integral_proper',
        sum(loop['proper'] and loop['integral'] for loop in loops),
        flush=True,
    )
    return result


def main():
    out = {}
    for name, n, m, c in [
        ('T1', 1, 3, 1),
        ('M5', 5, 3, -1),
        ('M17', 17, 3, -1),
        ('F13', 13, 5, 1),
        ('F17', 17, 5, 1),
        ('F1', 1, 5, 1),
    ]:
        rows = literal(n, m, c)
        out[name] = graph_test(name, [n for n, e, y in rows], m, c)
    for n in [7, 31, 55, 95, 143, 2375]:
        rows = literal(n, length=80)
        # A source here is a finite ordinary path (possibly ending at 1), not a cycle.
        out['path' + str(n)] = graph_test(
            'path' + str(n), [n for n, e, y in rows] + [rows[-1][2]]
        )
    # The mandatory clearing example distinguishes arbitrary raw loops from
    # accepted gcd loops without any search or conditional consumer.
    es = [1, 1, 1, 4]
    D, C, xs = cycle_value(es, 3, 1)
    Ns = [int(D * x) for x in xs]
    gs = [gcd(Ns[i], Ns[(i + 1) % len(Ns)]) for i in range(len(Ns))]
    need(D == 47 and Ns == [65, 121, 205, 331] and gs == [1, 1, 1, 1], 'R47 clearing')
    out['R47_clearing'] = dict(
        word=es,
        states=Ns,
        raw_offsets=[47] * 4,
        endpoint_gcds=gs,
        accepted_gcd_loop=False,
    )
    (ROOT / 'raw_graphs.json').write_text(json.dumps(out, indent=2))


if __name__ == '__main__':
    main()
