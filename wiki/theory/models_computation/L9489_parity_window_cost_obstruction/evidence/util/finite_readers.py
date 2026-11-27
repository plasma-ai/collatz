"""Exact first tests of two replacement representations; finite scope only."""
from collections import Counter
from fractions import Fraction
from pathlib import Path
import json
import sys
from .support import module, require
controls = module('automata')
union_control, run = (controls.union_control, controls.run)
oddpart = controls.oddpart
census = module('census')
tables, sample_problem = (census.tables, census.sample_problem)
solve = module('linear').solve

def parity_word(n):
    """First bit_length(n) shortcut parities; zero padding after the halt."""
    word = []
    for _ in range(n.bit_length()):
        if n == 1:
            word.append(0)
        else:
            word.append(n & 1)
            n = (3 * n + 1) // 2 if n & 1 else n // 2
    return word

def val(n, p):
    require(n, 'Failed obligation: n')
    k = 0
    while n % p == 0:
        k += 1
        n //= p
    return k

def features6(n):
    m = n
    counts = [0] * 6
    while m:
        counts[m % 6] += 1
        m //= 6
    return counts + [val(n + 1, 2), val(n + 1, 3), val(n - 1, 3), n.bit_length(), 1]

def run_checks():
    ud, uf, _ = union_control()
    edges = []
    for n in range(3, 8192, 2):
        m = oddpart(3 * n + 1)
        if n % 3 and (not uf[run(ud, n)]) and (not uf[run(ud, m)]):
            edges.append((n, m, n % 4 == 3))
    n = 51978239
    for _ in range(8):
        m = (3 * n + 1) // 2
        edges.append((n, m, True))
        n = m
    words = [(n, m, parity_word(n)[1:], parity_word(m)[1:], int(ex)) for n, m, ex in edges]
    census = []
    saved = []
    for k in (1, 2, 3):
        verdicts = Counter()
        for dt in tables(k):
            rows, rhs, witness = sample_problem(dt, words)
            if witness is not None:
                verdicts['ONE_EDGE_EXCLUSION'] += 1
            else:
                result = solve(rows, rhs, 3 * k, 5)
                verdicts[result['verdict']] += 1
                if result['verdict'] != 'UNSAT_CERTIFIED':
                    saved.append(dict(k=k, transitions=dt, result=result))
        census.append(dict(k=k, verdicts=dict(verdicts)))
    rows = [{i: -1} for i in range(11)]
    rhs = [0] * 11
    for n, m, ex in edges:
        x, y = (features6(n), features6(m))
        rows.append({i: yy - xx for i, (xx, yy) in enumerate(zip(x, y)) if xx != yy})
        rhs.append(-int(ex))
    joint = solve(rows, rhs, 11, 20)
    counts = []
    for n, m, ex in edges:
        a, b = (sum(parity_word(n)), sum(parity_word(m)))
        if a < b or (ex and a == b):
            counts.append(dict(source=n, target=m, strict=ex, source_cost=a, target_cost=b, source_word=parity_word(n), target_word=parity_word(m)))
            if len(counts) == 3:
                break
    result = dict(edges=len(edges), parity_census=census, parity_survivors=saved, simple_parity_failures=counts, joint6_result=joint)
    return result
