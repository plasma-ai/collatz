"""Recompute the exact completion and unit-support experiments.

Run from the repository root with:
  uv run --no-sync python wiki/theory/g0_cycles/unit_support/L7850_integral_completion/evidence/main.py

Uses integers, Fraction, exact SymPy matrices and explicit finite algebras.
The default checks every retained finite domain, including 78,246 algebraic
elements in the nested saturation test. It does not classify all S-unit pairs,
compute a fundamental unit basis, or establish a periodic-source growth law.
"""
from collections import Counter
from fractions import Fraction
from itertools import combinations
import json
from pathlib import Path
import sys
import time

from tools import Checker, evidence_parser
from util import completion, fixtures, mixed_units, norm_generators, norm_products
from util import pell_matching, rank_pell_helix, single_field

ASSETS = Path(__file__).resolve().parent / 'assets'


def normalized(value):
    return json.loads(json.dumps(value, sort_keys=True))


def closure_certificate(record):
    """Check derivations and all possible next completions independently."""
    values = record['values']
    have = set(values)
    if len(have) != len(values) or any(t <= 0 for t in have):
        return False
    parents = record['witnesses']
    known = {int(t) for t, row in parents.items() if row is None}
    if set(map(int, parents)) != have:
        return False
    while True:
        added = set()
        for t in have - known:
            a, b = parents[str(t)]
            if a < b and {a, b} <= known and t * (b-a) == a*(b+1):
                added.add(t)
        if not added:
            break
        known |= added
    if known != have:
        return False
    for a, b in combinations(sorted(have), 2):
        numerator, denominator = a*(b+1), b-a
        if numerator % denominator == 0 and numerator//denominator not in have:
            return False
    actual_support = fixtures.support([Fraction(v) for t in have for v in (t, t+1)])
    if actual_support != record['support']:
        return False
    symmetries = set()
    for t in have:
        x, y = Fraction(-t), Fraction(t+1)
        symmetries.update((x, y, 1/x, 1/y, -x/y, -y/x))
    return len(symmetries) == record['symmetry_solution_count']


def marked_cycles(rows):
    """Directed cycles in the literal edge graph, modulo rotation."""
    edges = {n: y for n, _, y in rows}
    cycles, visited = set(), set()
    for start in sorted(edges):
        path, positions = [], {}
        vertex = start
        while vertex in edges and vertex not in visited and vertex not in positions:
            positions[vertex] = len(path)
            path.append(vertex)
            vertex = edges[vertex]
        if vertex in positions:
            cycle = path[positions[vertex]:]
            cycles.add(min(tuple(cycle[i:]+cycle[:i]) for i in range(len(cycle))))
        visited.update(path)
    return cycles


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    check = Checker()
    modules = [completion, mixed_units, rank_pell_helix, single_field,
               norm_generators, norm_products, pell_matching]
    for module in modules:
        name = module.__name__.rsplit('.', 1)[-1]
        started = time.monotonic()
        print(f'Recomputing {name}...', flush=True)
        actual = normalized(module.run())
        expected = json.loads((ASSETS / (name + '.json')).read_text())
        check.check(name + ': exact retained mathematical data', actual == expected)
        print(f'Completed {name} in {time.monotonic()-started:.1f} seconds.', flush=True)
        if name == 'completion':
            for fixture, record in actual['integer_closures'].items():
                check.check(fixture + ': independent closure certificate', closure_certificate(record))
                check.check(fixture + ': no omitted height or count candidates',
                            not record['too_high'] and not record['count_limited'])
                if fixture in fixtures.FIX:
                    source = fixtures.FIX[fixture]
                    expected_cycles = marked_cycles(source['rows'])
                    if source['c'] == -1:
                        expected_cycles.add((1,))
                else:
                    expected_cycles = {(1,)}
                check.check(fixture + ': cycles in the marked literal graph',
                            marked_cycles(record['ordinary_rows']) == expected_cycles)
            ordinary = actual['integer_closures']['ordinary_path_7']
            check.check('ordinary path: five specified new literal equations',
                        ordinary['new_ordinary_rows'] == [[65, 2, 49], [85, 8, 1],
                                                        [121, 2, 91], [385, 2, 289], [833, 2, 625]])
            rows = actual['balanced_multiset']['rows']
            check.check('balanced witness is not a cycle cover',
                        Counter(n for n, _, _ in rows) != Counter(y for _, _, y in rows))
            check.check('balanced witness exact fixed set',
                        actual['integer_closures']['balanced_multiset_65']['values'] ==
                        [1, 2, 3, 8, 21, 33, 39, 49, 51, 169, 195, 220, 1274])
    return check.finish()


if __name__ == '__main__':
    sys.exit(main())
