"""Exact finite-period inequalities on all strongly connected three-state DFAs."""

from __future__ import annotations

from fractions import Fraction as Q
from itertools import product

import z3

from tools import Checker

Transitions = tuple[tuple[int, ...], ...]
Vector = tuple[Q, ...]


def probe(delta: Transitions, periods: tuple[int, ...]) -> dict | None:
    """Decide whether the specified finite comparisons force constant cycle mean."""
    n = len(delta)

    def after(word: str, state: int = 0) -> int:
        for bit in word:
            state = delta[state][int(bit)]
        return state

    def paths(state: int) -> dict[int, str]:
        known, todo = {state: ''}, [state]
        for start in todo:
            for bit in (0, 1):
                target = delta[start][bit]
                if target not in known:
                    known[target] = known[start] + str(bit)
                    todo.append(target)
        return known

    routes = [paths(s) for s in range(n)]
    if any(len(route) < n for route in routes):
        return None

    def edges(word: str, state: int) -> Vector:
        counts = [Q(0)] * (2 * n)
        for bit in word:
            digit = int(bit)
            counts[2 * state + digit] += 1
            state = delta[state][digit]
        return tuple(counts)

    cache: dict[tuple[str, int], Vector] = {}

    def average(word: str, state: int) -> Vector:
        key = word, state
        if key not in cache:
            seen, sequence = {}, []
            current = state
            while current not in seen:
                seen[current] = len(sequence)
                sequence.append(current)
                current = after(word, current)
            cycle = sequence[seen[current] :]
            counts = [Q(0)] * (2 * n)
            for start in cycle:
                counts = [
                    a + b for a, b in zip(counts, edges(word, start), strict=True)
                ]
            cache[key] = tuple(a / len(cycle) for a in counts)
        return cache[key]

    pairs = {
        q: {(after(bin(p)[3:]), after(bin(3 * p + q)[3:])) for p in range(1, 256)}
        for q in range(3)
    }
    rows = set()
    for length in periods:
        modulus = 2**length - 1
        for u in range(1, modulus):
            q, v = divmod(3 * u, modulus)
            word, target = format(u, f'0{length}b'), format(v, f'0{length}b')
            for s, t in pairs[q]:
                rows.add(
                    tuple(
                        a - b
                        for a, b in zip(
                            average(word, s), average(target, t), strict=True
                        )
                    )
                )
    cycles = [
        routes[0][s] + str(bit) + routes[delta[s][bit]][0]
        for s in range(n)
        for bit in (0, 1)
    ]
    kappa = tuple(a / len(cycles[0]) for a in edges(cycles[0], 0))
    targets = [
        tuple(a - len(word) * b for a, b in zip(edges(word, 0), kappa, strict=True))
        for word in cycles
    ]
    variables = [z3.Real(f'g{i}') for i in range(2 * n)]

    def expression(vector: Vector) -> z3.ArithRef:
        return z3.Sum(
            [z3.RealVal(str(x)) * y for x, y in zip(vector, variables, strict=True)]
        )

    solver = z3.SolverFor('QF_LRA')
    solver.set(timeout=10000)
    solver.add(*[expression(row) >= 0 for row in sorted(rows)])
    solver.add(z3.Or(*[expression(v) != 0 for v in targets]))
    result = solver.check()
    record = {
        'delta': delta,
        'periods': periods,
        'constraints': len(rows),
        'result': str(result),
    }
    if result == z3.sat:
        record['witness'] = [
            str(solver.model().eval(x, model_completion=True)) for x in variables
        ]
    if result == z3.unknown:
        record['reason'] = solver.reason_unknown()
    return record


def verify(check: Checker) -> list[dict]:
    """Verify the 296 finite three-state implications and the odd-period control."""
    records = []
    for values in product(range(3), repeat=6):
        delta = (values[:2], values[2:4], values[4:])
        result = probe(delta, (2, 3, 4, 5, 6))
        if result is not None:
            check.check(
                f'three-state implication {delta}',
                result['result'] == 'unsat',
                str(result),
            )
            records.append(result)
    check.check('all strongly connected three-state DFAs', len(records) == 296)
    phase = ((1, 1), (0, 0))
    odd = probe(phase, (3, 5))
    full = probe(phase, (2, 3, 4, 5, 6))
    check.check(
        'odd-period phase control has a countermodel',
        odd is not None and odd['result'] == 'sat',
    )
    check.check(
        'even periods reject that phase control',
        full is not None and full['result'] == 'unsat',
    )
    print(
        f'automaton scope: {len(records)} strongly connected three-state DFAs',
        flush=True,
    )
    return records
