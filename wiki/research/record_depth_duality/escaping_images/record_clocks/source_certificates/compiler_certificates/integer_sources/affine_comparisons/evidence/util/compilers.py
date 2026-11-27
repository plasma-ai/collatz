"""Exact finite local-code equations and bounded carry graphs."""
from fractions import Fraction as F
from itertools import product
from math import gcd
import sympy as sp
def local_codes(length):
    states = list(product((0, 1), repeat=length - 1))
    words = list(product((0, 1), repeat=length))
    number = {s: i for i, s in enumerate(states)}
    rows = []
    for w in words:
        row = [w[0]] + [0] * len(states)
        row[1 + number[w[:-1]]] -= 9
        row[1 + number[w[1:]]] += 8
        rows.append(row)
    mat = sp.Matrix(rows)
    if not mat.rank() == len(states) + 1:
        raise ArithmeticError('Certificate obligation failed: mat.rank() == len(states) + 1')
    annihilator = mat.T.nullspace()
    relations = []
    for rr in annihilator:
        denom = sp.ilcm(*(v.q for v in rr)) if len(rr) > 1 else rr[0].q
        relations.append([int(denom * v) for v in rr])
    accepted = []
    for mask in range(1 << len(words)):
        phi = [mask >> i & 1 for i in range(len(words))]
        if any((sum((a * b for a, b in zip(rr, phi))) for rr in relations)):
            continue
        sol, parameters = mat.gauss_jordan_solve(sp.Matrix(phi))
        if not len(parameters) == 0:
            raise ArithmeticError('Certificate obligation failed: len(parameters) == 0')
        expected = []
        if len(set(phi)) == 1:
            expected.append(('constant', phi[0], F(0)))
        for j in range(length):
            if phi == [w[j] for w in words]:
                expected.append(('shift', j, F(9, 8) ** j))
            if phi == [1 - w[j] for w in words]:
                expected.append(('complement', j, -F(9, 8) ** j))
        if not len(expected) == 1:
            raise ArithmeticError('Certificate obligation failed: len(expected) == 1')
        kind, j, slope = expected[0]
        if not sp.Rational(slope.numerator, slope.denominator) == sol[0]:
            raise ArithmeticError('Certificate obligation failed: sp.Rational(slope.numerator, slope.denominator) == sol[0]')
        if not mat * sol == sp.Matrix(phi):
            raise ArithmeticError('Certificate obligation failed: mat * sol == sp.Matrix(phi)')
        accepted.append({'kind': kind, 'index': j, 'slope': str(slope), 'offsets': [str(x) for x in sol[1:]]})
    if not len(accepted) == 2 * length + 2:
        raise ArithmeticError('Certificate obligation failed: len(accepted) == 2 * length + 2')
    return {'length': length, 'truth_tables': 1 << len(words), 'accepted': accepted}

def carry_graph(u, v):
    if not (0 < u < v and gcd(u, v) == 1):
        raise ArithmeticError('Certificate obligation failed: 0 < u < v and gcd(u, v) == 1')
    graph = {c: [] for c in range(-v, u + 1)}
    for c in graph:
        for e, eta in product((0, 1), repeat=2):
            num = 9 * c + v * eta - u * e
            if num % 8 == 0 and -v <= num // 8 <= u:
                graph[c].append((num // 8, e, eta))
    return graph

def components(graph):
    visited, finish = (set(), [])

    def dfs(c):
        if c in visited:
            return
        visited.add(c)
        for nxt, _, _ in graph[c]:
            dfs(nxt)
        finish.append(c)
    for c in graph:
        dfs(c)
    rev = {c: [] for c in graph}
    for c, edges in graph.items():
        for nxt, _, _ in edges:
            rev[nxt].append(c)
    visited = set()
    result = []

    def gather(c, found):
        if c in visited:
            return
        visited.add(c)
        found.append(c)
        for prev in rev[c]:
            gather(prev, found)
    for c in reversed(finish):
        if c not in visited:
            found = []
            gather(c, found)
            result.append(sorted(found))
    return result

def analyze_carries(limit):
    count = 0
    branching = []
    tests = []
    for v in range(2, limit + 1):
        for u in range(1, v):
            if gcd(u, v) > 1:
                continue
            count += 1
            graph = carry_graph(u, v)
            nontrivial = []
            for component in components(graph):
                inside = set(component)
                edges = [(c, nxt, e, eta) for c in component for nxt, e, eta in graph[c] if nxt in inside]
                if len(edges) > len(component):
                    nontrivial.append({'states': component, 'edges': edges})
            if nontrivial:
                branching.append({'u': u, 'v': v, 'components': nontrivial})
            if (u, v) in ((1, 2), (7, 8), (8, 9), (1, 9), (15, 16)):
                tests.append({'u': u, 'v': v, 'cyclic_components': [c for c in components(graph) if len(c) > 1 or any((nxt == c[0] for nxt, _, _ in graph[c[0]]))], 'edges': [(c, nxt, e, eta) for c, rows in graph.items() for nxt, e, eta in rows]})
    finite_checks = 0
    rejected_edges = []
    for g0 in range(1, 501):
        for u, v in ((1, 2), (7, 8), (8, 9), (1, 9), (15, 16)):
            graph = carry_graph(u, v)
            for c0 in graph:
                if (u * g0 + c0) % v:
                    continue
                h0 = (u * g0 + c0) // v
                for c1, e, eta in graph[c0]:
                    if (9 * g0 + e) % 8:
                        continue
                    g1 = (9 * g0 + e) // 8
                    if (9 * h0 + eta) % 8:
                        if len(rejected_edges) < 8:
                            rejected_edges.append(dict(u=u, v=v, g0=g0, h0=h0, c0=c0, c1=c1, e=e, eta=eta))
                        if not v % 2 == 0:
                            raise ArithmeticError('Certificate obligation failed: v % 2 == 0')
                        continue
                    h1 = (9 * h0 + eta) // 8
                    if not v * h1 - u * g1 == c1:
                        raise ArithmeticError('Certificate obligation failed: v * h1 - u * g1 == c1')
                    finite_checks += 1
    return {'denominator_limit': limit, 'ratios': count, 'branching_ratio_count': len(branching), 'branching': branching, 'fixtures': tests, 'ordinary_edge_checks': finite_checks, 'missing_output_guard_examples': rejected_edges}
