"""Exact finite seam evidence; general implications use the written proofs."""

from __future__ import annotations

from fractions import Fraction
from math import gcd, lcm

from util.arithmetic import require
from util.pair_graph import evaluate, seam_graph
from util.seam_words import cycles, data, embedding, fixed_q, sccs, trace


def transfer_check(bound=16):
    tested = 0
    for base in (3, 5):
        pairs = [
            (p, k, 2**p - base**k)
            for p in range(bound + 1)
            for k in range(bound + 1)
            if 2**p != base**k
        ]
        for p, k, d in pairs:
            for pp, kk, dd in pairs:
                delta = abs(p * kk - pp * k)
                if not delta:
                    continue
                g = gcd(d, dd)
                require(
                    gcd(g, 2 * base) == 1, 'Failed obligation: gcd(g, 2 * base) == 1'
                )
                require(
                    (2**delta - 1) % g == 0,
                    'Failed obligation: (2 ** delta - 1) % g == 0',
                )
                require(
                    (base**delta - 1) % g == 0,
                    'Failed obligation: (base ** delta - 1) % g == 0',
                )
                tested += 1

    if bound == 16:
        require(tested == 163200, 'Full signed and zero-exponent type coverage')


def coprime_transfer_control():
    source = next((c for c in cycles(300, 5, 1) if min(c) == 13))
    w = [n % 2 for n in source]
    a, b, q = data(w, 5)
    target_word = [1, 1, 0, 0, 0]
    aa, bb, qq = data(target_word, 5)
    require(
        gcd(q - a, qq - aa) == 1 and (q - a, qq - aa) == (3, 7),
        'Failed obligation: gcd(q - a, qq - aa) == 1 and (q - a, qq - aa) == (3, 7)',
    )
    x, y = (33, 26)
    require(aa * x + bb == qq * y, 'Literal proper-arc affine identity')
    z = Fraction(x) + Fraction(qq * (y - x), qq - aa)
    require(
        z == 1 and all((v.denominator == 1 for v in trace(target_word, 5))),
        'Failed obligation: z == 1 and all((v.denominator == 1 for v in trace(target_word, 5)))',
    )


def repeated_fixture():
    w = list(map(int, '0110110101101'))
    v = list(map(int, '011010011101'))
    hit = embedding(w, v, True)
    require(
        hit and (hit['q'], hit['r'], hit['R']) == (2, 3, 5),
        "Failed obligation: hit and (hit['q'], hit['r'], hit['R']) == (2, 3, 5)",
    )
    require(not fixed_q(w, v, 1, True), 'Failed obligation: not fixed_q(w, v, 1, True)')
    require(fixed_q(w, v, 2, True), 'Failed obligation: fixed_q(w, v, 2, True)')
    require(
        (2 * sum(w) - len(w), 2 * sum(v) - len(v)) == (3, 2),
        'Failed obligation: (2 * sum(w) - len(w), 2 * sum(v) - len(v)) == (3, 2)',
    )
    src, tgt = (trace(w), trace(v))
    require(
        min(src) > 2 and max(tgt) < max(src),
        'Failed obligation: min(src) > 2 and max(tgt) < max(src)',
    )
    ds, dt = (src[0].denominator, tgt[0].denominator)
    require(
        (ds, dt) == (1631, 1909) and gcd(ds, dt) == 1,
        'Failed obligation: (ds, dt) == (1631, 1909) and gcd(ds, dt) == 1',
    )
    common = lcm(ds, dt)
    require(
        all((x.denominator == 1 for x in trace(w, s=common) + trace(v, s=common))),
        'Failed obligation: all((x.denominator == 1 for x in trace(w, s=common) + trace(v, s=common)))',
    )
    require(
        all((x.denominator == 1909 for x in trace(v, s=ds))),
        'Failed obligation: all((x.denominator == 1909 for x in trace(v, s=ds)))',
    )


def graph_dual(source, s):
    vertices, g = seam_graph(source, s, True)
    comps, owner = sccs(g)
    arcs = [{} for _ in comps]
    for u, edges in enumerate(g):
        for v, label in edges:
            a, b = (owner[u], owner[v])
            cost = int(label != 'I')
            if a == b:
                require(cost == 0, 'Failed obligation: cost == 0')
            else:
                arcs[a][b] = max(arcs[a].get(b, 0), cost)
    indeg = [0] * len(comps)
    for edges in arcs:
        for v in edges:
            indeg[v] += 1
    queue = [i for i, d in enumerate(indeg) if not d]
    order = []
    while queue:
        u = queue.pop()
        order.append(u)
        for v in arcs[u]:
            indeg[v] -= 1
            if not indeg[v]:
                queue.append(v)
    require(len(order) == len(comps), 'Failed obligation: len(order) == len(comps)')
    rank = [0] * len(comps)
    for u in reversed(order):
        rank[u] = max((rank[v] + c for v, c in arcs[u].items()), default=0)
    for u, edges in enumerate(g):
        for v, label in edges:
            require(
                rank[owner[u]] >= rank[owner[v]] + int(label != 'I'),
                "Failed obligation: rank[owner[u]] >= rank[owner[v]] + int(label != 'I')",
            )


def graph_fixtures():
    cs = cycles(6000, 3, 5)
    for minimum in (187, 347, 19, 23):
        source = next((c for c in cs if min(c) == minimum))
        pure = evaluate(source, 5, False)
        mixed = evaluate(source, 5, True)
        require(
            not pure['positive_winding'],
            "Failed obligation: not pure['positive_winding']",
        )
        require(
            mixed['positive_winding'] == (minimum != 23),
            "Failed obligation: mixed['positive_winding'] == (minimum != 23)",
        )
        if mixed['positive_winding']:
            require(
                mixed['target_max'] in (58, 76),
                "Failed obligation: mixed['target_max'] in (58, 76)",
            )
        if minimum == 23:
            require(
                (mixed['states'], mixed['edges'], mixed['dead']) == (188, 311, 20),
                "Failed obligation: (mixed['states'], mixed['edges'], mixed['dead']) == (188, 311, 20)",
            )
            graph_dual(source, 5)
    for m, s, starts, terminal in [
        (3, -1, [5, 17], (1,)),
        (5, 1, [13, 17], (1, 1, 0, 0, 0)),
    ]:
        for source in cycles(1000, m, s):
            if min(source) not in starts:
                continue
            result = evaluate(source, s, True, m, terminal)
            expected = min(source) == (17 if m == 3 else 13)
            require(
                result['positive_winding'] == expected, 'Native pair control direction'
            )


def local_and_height_checks():
    source_prefix = [7, 11, 17]
    require(
        all(
            (
                (3 * n + 1) // 2 == source_prefix[i + 1]
                for i, n in enumerate(source_prefix[:-1])
            )
        ),
        'Failed obligation: all(((3 * n + 1) // 2 == source_prefix[i + 1] for i, n in enumerate(source_prefix[:-1])))',
    )
    x = 4
    require(
        x < 7 and x % 2 != 7 % 2 and ((x % 2, x // 2 % 2) == (0, 0)),
        'Failed obligation: x < 7 and x % 2 != 7 % 2 and ((x % 2, x // 2 % 2) == (0, 0))',
    )
    require((7 % 2, 11 % 2) == (1, 1), 'Failed obligation: (7 % 2, 11 % 2) == (1, 1)')
    checks = 0
    for s in (1, 5, 59):
        for n in range(2, 120):
            for x in range(1, n):
                a, b = (n, x)
                for length in range(1, 9):
                    if a % 2 != b % 2:
                        break
                    a = (3 * a + s) // 2 if a % 2 else a // 2
                    b = (3 * b + s) // 2 if b % 2 else b // 2
                    require(
                        (n - x) % 2**length == 0 and 2**length < n,
                        'Failed obligation: (n - x) % 2 ** length == 0 and 2 ** length < n',
                    )
                    checks += 1
