from .support import require
'Exact two-sided bounded-language checks and control witnesses.'
from collections import defaultdict
from fractions import Fraction
import json
from pathlib import Path
import z3
from .radix import product, structure, problem, solve, coefficients, digits
from .cegis import separate, constrain_halving

def accepted_pairs(dt, mult, offset, units, width):
    states, edges, terminals, good = product(dt, 6, mult, offset, units)
    forward = defaultdict(list)
    for i, j, terms, b, d in edges:
        forward[i].append((j, b, d))
    terminal = {i for i, *_ in terminals}
    todo = [(0, 0, 0, 1, 0)]
    pairs = set()
    while todo:
        q, x, y, power, length = todo.pop()
        if q in terminal:
            require((x, y) not in pairs, 'Failed obligation: (x, y) not in pairs')
            pairs.add((x, y))
            require(x > 1 and (not units or x % 3), 'Failed obligation: x > 1 and (not units or x % 3)')
            require(y == ((mult * x + offset) // 2 if x & 1 else x // 2), 'Failed obligation: y == ((mult * x + offset) // 2 if x & 1 else x // 2)')
        if length == width:
            continue
        for nq, b, d in forward[q]:
            todo.append((nq, x + (0 if b == 6 else b * power), y + (0 if d == 6 else d * power), 6 * power, length + 1))
    expected = set()
    for x in range(2, 6 ** width):
        if units and x % 3 == 0:
            continue
        y = (mult * x + offset) // 2 if x & 1 else x // 2
        if y < 6 ** width:
            expected.add((x, y))
    require(pairs == expected, 'Failed obligation: pairs == expected')
    return dict(multiplier=mult, offset=offset, units=units, width=width, pairs=len(pairs))

def trace_pair(dt, source, mult=3, offset=1, units=True):
    states, edges, terminals, good = product(dt, 6, mult, offset, units)
    ts = {(i, b, d): (j, terms) for i, j, terms, b, d in edges}
    ending = {i: (terms, strict) for i, terms, strict in terminals}
    target = (mult * source + offset) // 2 if source & 1 else source // 2
    x, y = (digits(source, 6), digits(target, 6))
    width = max(len(x), len(y))
    x += [6] * (width - len(x))
    y += [6] * (width - len(y))
    q = 0
    actual = defaultdict(int)
    for b, d in zip(x, y):
        q, terms = ts[q, b, d]
        for j, c in terms:
            actual[j] += c
    terms, strict = ending[q]
    for j, c in terms:
        actual[j] += c
    direct = coefficients(dt, source, 6)
    direct.subtract(coefficients(dt, target, 6))
    require({j: v for j, v in actual.items() if v} == {j: v for j, v in direct.items() if v}, 'Failed obligation: {j: v for j, v in actual.items() if v} == {j: v for j, v in direct.items() if v}')
    require(strict == source & 1, 'Failed obligation: strict == source & 1')
    return target

def run_checks():
    dt = structure('context', 6, 1)
    bounded = [accepted_pairs(dt, a, b, u, 4) for a, b, u in [(3, 1, False), (3, 1, True), (3, -1, False), (5, 1, False)]]
    n = 51978239
    path = [n]
    for _ in range(8):
        n = trace_pair(dt, n)
        path.append(n)
    require(n == 1332145439, 'Failed obligation: n == 1332145439')
    require(trace_pair(dt, 9, units=False) == 14, 'Failed obligation: trace_pair(dt, 9, units=False) == 14')
    require(trace_pair(dt, 41) == 62, 'Failed obligation: trace_pair(dt, 41) == 62')
    cycles = []
    for a, b, seed in [(3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 17)]:
        n, cycle = (seed, [])
        while n not in cycle:
            cycle.append(n)
            n = trace_pair(dt, n, a, b, False)
        require(n == seed, 'Failed obligation: n == seed')
        total = defaultdict(int)
        for x in cycle:
            y = (a * x + b) // 2 if x & 1 else x // 2
            cx, cy = (coefficients(dt, x, 6), coefficients(dt, y, 6))
            for j in set(cx) | set(cy):
                total[j] += cx[j] - cy[j]
        require(not any(total.values()), 'Failed obligation: not any(total.values())')
        odd_edges = sum((x & 1 for x in cycle))
        require(odd_edges, 'Failed obligation: odd_edges')
        cycles.append(dict(multiplier=a, offset=b, values=cycle, strict_edges=odd_edges))
    one = [[0] * 6]
    states, edges, terminals, good = product(one, units=True)
    rows, rhs, nv = problem(1, 6, edges, terminals, good)
    singleton = solve(rows, rhs, nv, 10)
    require(singleton['verdict'] == 'UNSAT_CERTIFIED', "Failed obligation: singleton['verdict'] == 'UNSAT_CERTIFIED'")
    r0, b0, v0 = problem(1, 6, edges, [(i, t, 0) for i, t, _ in terminals], good)
    zero = [Fraction(0)] * v0
    require(all((sum((zero[j] * c for j, c in row.items())) <= b for row, b in zip(r0, b0))), 'Failed obligation: all((sum((zero[j] * c for j, c in row.items())) <= b for row, b in zip(r0, b0)))')
    separation = [separate(one, list(map(Fraction, weights))) for weights in ([0] * 7, [1] * 6 + [0], [0, 1, 2, 3, 4, 5, 0])]
    require(all((r['verdict'] == 'COUNTEREXAMPLE' for r in separation)), "Failed obligation: all((r['verdict'] == 'COUNTEREXAMPLE' for r in separation))")
    half_edges = [e for e in edges if states[e[1]][3] == 1]
    half_terms = [t for t in terminals if states[t[0]][3] == 1]
    half_good = {0} | {q for e in half_edges for q in e[:2]}
    hr, hb, hn = problem(1, 6, half_edges, half_terms, half_good)
    for q, weight in enumerate([1] * 6 + [0]):
        hr.extend([{q: 1}, {q: -1}])
        hb.extend([weight, -weight])
    length_control = solve(hr, hb, hn, 10)
    require(length_control['verdict'] == 'SAT_CERTIFIED', "Failed obligation: length_control['verdict'] == 'SAT_CERTIFIED'")
    ss = z3.Solver()
    D = [z3.Array('check_d%d' % b, z3.IntSort(), z3.IntSort()) for b in range(6)]
    W = [z3.Array('check_w%d' % b, z3.IntSort(), z3.RealSort()) for b in range(6)]
    F = z3.Array('check_f', z3.IntSort(), z3.RealSort())
    constrain_halving(ss, D, W, F, 1)
    for b in range(6):
        ss.add(D[b][0] == 0, W[b][0] == 1)
    ss.add(F[0] == 0)
    require(ss.check() == z3.sat, 'Failed obligation: ss.check() == z3.sat')
    result = dict(two_sided_language_checks=bounded, path=path, controls=cycles, one_state_unit_cost=singleton, zero_margin_control=True, literal_separations=separation, halving_length_control=length_control, symbolic_halving_length_control=True)
    return result
