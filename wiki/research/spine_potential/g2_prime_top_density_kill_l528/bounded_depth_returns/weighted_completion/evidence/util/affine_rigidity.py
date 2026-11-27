"""Exact first tests of digit-set affine rigidity and companion interiors."""

from __future__ import annotations

from collections import deque
from fractions import Fraction
from math import gcd


def need(test, message):
    if not test:
        raise ArithmeticError(message)


def v2(n):
    return (abs(n) & -abs(n)).bit_length() - 1


def digits(p, q, n):
    r = [Fraction(0)]
    unit = Fraction(p - q, p)
    for j in range(n):
        r += [x + unit * Fraction(q, p) ** j for x in r]
    return r


def finite_affine(p, q, n):
    mod = q**n
    rs = digits(p, q, n)
    ss = {r.numerator * pow(r.denominator, -1, mod) % mod for r in rs}
    r1 = (p - q) * pow(p, -1, mod) % mod
    inv = pow(r1, -1, mod)
    ans = []
    for b in sorted(ss):
        for t in sorted(ss):
            a = (t - b) * inv % mod
            if a % 2 and {(a * z + b) % mod for z in ss} == ss:
                ans.append((a, b))
    return {
        'P': p,
        'Q': q,
        'n': n,
        'modulus': mod,
        'digit_count': len(ss),
        'affine_automorphisms': ans,
    }


def carry_graph(p, q, a, b):
    d = p - q
    edges = {}
    for c in range(-b, a + 1):
        pair = []
        for s in (0, 1):
            succ = []
            for t in (0, 1):
                u = p * c - d * (a * s - b * t)
                if u % q == 0 and -b <= u // q <= a:
                    succ.append(u // q)
            pair.append(frozenset(succ))
        edges[c] = pair
    return edges


def subset_interior(p, q, a, b):
    edges = carry_graph(p, q, a, b)
    nodes = {frozenset([c]) for c in edges}
    nodes.add(frozenset())
    queue = deque(nodes)
    graph = {}
    while queue:
        z = queue.popleft()
        outs = []
        for s in (0, 1):
            out = frozenset().union(*(edges[c][s] for c in z))
            outs.append(out)
            if out not in nodes:
                nodes.add(out)
                queue.append(out)
        graph[z] = outs
        need(len(nodes) < 100000, 'subset graph resource bound')
    reverse = {z: set() for z in nodes}
    for z, outs in graph.items():
        for out in outs:
            reverse[out].add(z)
    # Nonfull subsets are exactly those from which some word reaches empty.
    nonfull = {frozenset()}
    todo = deque(nonfull)
    while todo:
        z = todo.popleft()
        for old in reverse[z]:
            if old not in nonfull:
                nonfull.add(old)
                todo.append(old)
    full = nodes - nonfull
    interior = set(full)
    todo = deque(full)
    while todo:
        z = todo.popleft()
        for old in reverse[z]:
            if old not in interior:
                interior.add(old)
                todo.append(old)
    initial = [c for c in edges if frozenset([c]) in interior]
    singles_full = [c for c in edges if frozenset([c]) in full]
    return {
        'P': p,
        'Q': q,
        'a': a,
        'b': b,
        'interior_states': initial,
        'full_states': singles_full,
        'full_subsets': [sorted(z) for z in full],
        'subset_count': len(nodes),
    }


def power_of_rho(p, q, a, b):
    z = Fraction(a, b)
    rho = Fraction(q, p)
    for k in range(-15, 16):
        if z == rho**k:
            return k
    return None


def run():
    output = {'finite_affine': [], 'moments': [], 'companion_interiors': []}
    for p, q in ((3, 2), (5, 4), (7, 4), (243, 128), (3125, 128)):
        rho = Fraction(q, p)
        for n in range(1, 7):
            rs = digits(p, q, n)
            mean = sum(rs) / len(rs)
            variance = sum((r - mean) ** 2 for r in rs) / len(rs)
            need(mean == (1 - rho**n) / 2, 'exact mean')
            need(
                variance == (1 - rho) * (1 - rho ** (2 * n)) / (4 * (1 + rho)),
                'exact variance',
            )
        for n in range(1, 5):
            row = finite_affine(p, q, n)
            if q >= 4:
                need(
                    len(row['affine_automorphisms']) == 2,
                    'only finite identity and complement in this test',
                )
            output['finite_affine'].append(row)
        output['moments'].append(
            {
                'P': p,
                'Q': q,
                'limit_mean': '1/2',
                'limit_variance': str((1 - rho) / (4 * (1 + rho))),
                'averaging_error_valuation_rate': v2(q) - 1,
            }
        )
    count = 0
    exceptional = []
    for p, q, cap in ((3, 2, 24), (5, 4, 24), (243, 128, 30)):
        for b in range(1, cap + 1):
            for a in range(1, cap + 1):
                if gcd(a, b) != 1:
                    continue
                row = subset_interior(p, q, a, b)
                count += 1
                if row['interior_states']:
                    need(
                        power_of_rho(p, q, a, b) is not None,
                        'non-predecessor companion with interior',
                    )
                    exceptional.append(row)
    for p, q, a, b in (
        (243, 128, 128, 243),
        (243, 128, 243, 128),
        (243, 128, 243, 256),
        (243, 128, 128, 371),
        (3125, 128, 128, 3125),
        (3125, 128, 3125, 128),
    ):
        row = subset_interior(p, q, a, b)
        need(
            not row['interior_states'] or power_of_rho(p, q, a, b) is not None,
            'large-ratio companion with unexpected interior',
        )
        output['companion_interiors'].append(row)
    output['small_ratio_scan'] = {'ratios': count, 'with_interior': exceptional}
    # Q=2 is the exact negative control: C=Z_2 and multiplication by 3 is
    # a padic affine automorphism, but not a simultaneous-real companion.
    need(
        all(
            len(x['affine_automorphisms']) == (2 ** x['n']) * (2 ** (x['n'] - 1))
            for x in output['finite_affine']
            if x['Q'] == 2
        ),
        'full digit control',
    )
    return output
