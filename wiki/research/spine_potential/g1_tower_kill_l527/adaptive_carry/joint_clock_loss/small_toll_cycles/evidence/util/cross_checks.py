"""Small exhaustive cross-checks for the closure and graph search algorithms."""

from contextlib import redirect_stdout
from io import StringIO
from itertools import product
from math import gcd
from core import canonical, compare, log2_bounds, log2_floor, require, check_cycle
from two_edge import search as search_two
from graph_search import make_edges, summarize


def brute_two(q, sign, E, T, modulus):
    values = [c for c in range(1, T + 1) if gcd(c, modulus) == 1]
    keys = set()
    for d0, k0, d1, k1 in product(range(1, E + 1), repeat=4):
        det = (1 << (k0 + k1)) - q ** (d0 + d1)
        if sign * det <= 0:
            continue
        for c0, c1 in product(values, repeat=2):
            num = sign * (q**d1 * c0 + (c1 << k0))
            if num % det:
                continue
            m0 = num // det
            val = q**d0 * m0 + sign * c0
            if val % (1 << k0):
                continue
            m1 = val >> k0
            if any(m <= 0 or gcd(m, modulus) != 1 for m in (m0, m1)):
                continue
            if (m0 << k1) != q**d1 * m1 + sign * c1:
                continue
            edges = [
                dict(m=m0, n=m1, D=d0, K=k0, C=c0),
                dict(m=m1, n=m0, D=d1, K=k1, C=c1),
            ]
            keys.add(canonical(edges))
    return keys


def brute_graph(q, sign, M, E, T, modulus):
    banks = [m for m in range(1, M + 1) if gcd(m, modulus) == 1]
    edges = []
    for m, n, d, k in product(banks, banks, range(1, E + 1), range(1, E + 1)):
        c = sign * ((n << k) - q**d * m)
        if 1 <= c <= T and gcd(c, modulus) == 1:
            edges.append(dict(m=m, n=n, D=d, K=k, C=c))
    return edges


def brute_walks(edges, h):
    adjacency = {e['m']: [] for e in edges}
    for e in edges:
        if min(e['D'], e['K']) >= h:
            adjacency[e['m']].append(e)
    best = {t: None for t in range(2, 7)}
    nonconstant = {t: None for t in range(2, 7)}
    counts = {t: 0 for t in range(2, 7)}
    for start in adjacency:

        def visit(m, k, p, t, changed):
            if t >= 2 and m == start:
                counts[t] += 1
                old = best[t]
                if old is None or compare(k, p, *old) > 0:
                    best[t] = (k, p)
                old = nonconstant[t]
                if changed and (old is None or compare(k, p, *old) > 0):
                    nonconstant[t] = (k, p)
            if t == 6:
                return
            for e in adjacency.get(m, []):
                visit(e['n'], k + e['K'], p * e['C'], t + 1, changed or e['n'] != m)

        visit(start, 0, 1, 0, False)
    return counts, best, nonconstant


def run():
    for q, sign, modulus in [(3, 1, 6), (3, -1, 6), (5, 1, 10), (5, 1, 6)]:
        _, keys = search_two(q, sign, 4, 11, modulus)
        require(
            set(keys) == brute_two(q, sign, 4, 11, modulus),
            'two-edge search versus independent coefficient enumeration',
        )
        edges, _ = make_edges(q, sign, 25, 4, 7, modulus)
        other = brute_graph(q, sign, 25, 4, 7, modulus)
        key = lambda e: tuple(e[x] for x in ('m', 'n', 'D', 'K', 'C'))
        require(
            sorted(map(key, edges)) == sorted(map(key, other)),
            'graph generation versus bank-pair enumeration',
        )
        with redirect_stdout(StringIO()):
            rows = summarize(edges, q, sign, 25, [4], modulus=modulus)
        for h in range(1, 5):
            counts, best, nonconstant = brute_walks(other, h)
            for row in [r for r in rows if r['h'] == h]:
                t = row['t']
                require(
                    row['rooted_closed_walks'] == counts[t],
                    'dynamic-programming closed-walk count',
                )
                for label, source in [
                    ('maximum', best),
                    ('nonconstant_maximum', nonconstant),
                ]:
                    recorded = row.get(label)
                    score = (
                        None
                        if recorded is None
                        else (recorded['sum_K'], recorded['product_C'])
                    )
                    require(
                        score == source[t],
                        'dynamic-programming exact optimum versus depth-first enumeration',
                    )
    for n in list(range(1, 128)) + [3**192 + 5]:
        f = log2_floor(n)
        lo, hi = log2_bounds(n)
        require(
            lo * (1 << 40) >= f and hi * (1 << 40) < f + 1,
            'two independent log enclosures',
        )
    require(
        log2_floor((1 << 257) - 1) == (257 << 40) - 1,
        'log immediately below a power of two',
    )
    require(
        log2_floor((1 << 257) + 1) == 257 << 40, 'log immediately above a power of two'
    )
    good = [dict(m=1, n=7, D=3, K=2, C=1), dict(m=7, n=1, D=2, K=6, C=1)]
    check_cycle(good)
    changed = [dict(e) for e in good]
    changed[0]['C'] = 5
    try:
        check_cycle(changed)
    except ValueError:
        pass
    else:
        raise ValueError('mutated toll was accepted')
    return True
