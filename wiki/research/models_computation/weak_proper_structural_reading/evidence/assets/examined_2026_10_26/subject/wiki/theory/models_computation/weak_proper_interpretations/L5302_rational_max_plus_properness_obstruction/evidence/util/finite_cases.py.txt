"""Exact finite stress tests for the signed zero-rate recurrence argument.

Tests are illustrative checks, not a substitute for its general proof.
"""

import itertools
import json
import random
from collections import deque
from fractions import Fraction
import sympy as sp


def boolean_product(a, b, d=2):
    return tuple(
        (
            int(any((a[i * d + k] and b[k * d + j] for k in range(d))))
            for i in range(d)
            for j in range(d)
        )
    )


def row_product(v, a):
    out = []
    d = len(v)
    for j in range(d):
        weights = [
            v[i] + a[i * d + j]
            for i in range(d)
            if v[i] is not None and a[i * d + j] is not None
        ]
        out.append(max(weights) if weights else None)
    return tuple(out)


def matrix_product(a, b, d):
    return sum((row_product(a[i * d : (i + 1) * d], b) for i in range(d)), ())


def identity(d):
    return tuple((0 if i == j else None for i in range(d) for j in range(d)))


def product(word, matrices, d):
    out = identity(d)
    for letter in word:
        out = matrix_product(out, matrices[letter], d)
    return out


def support(a):
    return tuple((int(x is not None) for x in a))


def normalize(row):
    height = max((x for x in row if x is not None))
    return (tuple((None if x is None else x - height for x in row)), height)


def sparse_marker_tests():
    rng = random.Random(5301)
    binary_matrices = list(itertools.product((0, 1), repeat=4))
    unit = (1, 0, 0, 1)
    zero = (0, 0, 0, 0)
    words = [''.join(p) for k in range(7) for p in itertools.product('ft', repeat=k)]
    cases = checks = max_marker = 0
    for f, t in itertools.product(binary_matrices, repeat=2):
        if not (f[1] or t[1]) or not (f[2] or t[2]):
            continue
        monoid = {unit: ''}
        queue = deque([unit])
        while queue:
            a = queue.popleft()
            for letter, b in [('f', f), ('t', t)]:
                c = boolean_product(a, b)
                if c not in monoid:
                    monoid[c] = monoid[a] + letter
                    queue.append(c)
        if zero in monoid:
            continue
        ideals = {
            a: {
                boolean_product(boolean_product(x, a), y)
                for x in monoid
                for y in monoid
            }
            for a in monoid
        }
        minimum = min(map(len, ideals.values()))
        choices = [
            a
            for a in monoid
            if len(ideals[a]) == minimum and boolean_product(a, a) == a
        ]
        e_support = min(choices, key=lambda a: len(monoid[a]))
        marker = monoid[e_support]
        if not marker:
            a, marker = (f, 'f')
            while a != unit:
                a, marker = (boolean_product(a, f), marker + 'f')
        beta = {
            tuple(e_support[i * 2 : (i + 1) * 2])
            for i in range(2)
            if e_support[i * 2 + i]
        }
        if not beta:
            raise ValueError('Exact obligation failed: beta')
        if not all(
            (
                tuple(e_support[i * 2 : (i + 1) * 2]) in beta
                for i in range(2)
                if any(e_support[i * 2 : (i + 1) * 2])
            )
        ):
            raise ValueError(
                'Exact obligation failed: all((tuple(e_support[i * 2:(i + 1) * 2]) in beta for i in range(2) if any(e_support[i * 2:(i + 1) * 2])))'
            )
        if not all(
            (
                not any((x and y for x, y in zip(a, b)))
                for a in beta
                for b in beta
                if a != b
            )
        ):
            raise ValueError(
                'Exact obligation failed: all((not any((x and y for x, y in zip(a, b))) for a in beta for b in beta if a != b))'
            )
        for _ in range(4):
            matrices = {
                letter: tuple((rng.randrange(-3, 4) if x else None for x in a))
                for letter, a in [('f', f), ('t', t)]
            }
            h = product(marker, matrices, 2)
            bound = max(
                (
                    max(row) - min(row)
                    for i in range(2)
                    if (row := [x for x in h[i * 2 : (i + 1) * 2] if x is not None])
                )
            )
            for b in beta:
                for start in [
                    tuple((0 if x else None for x in b)),
                    tuple((rng.randrange(-7, 8) if x else None for x in b)),
                ]:
                    for word in words:
                        result = row_product(
                            row_product(start, product(word, matrices, 2)), h
                        )
                        if not support(result) in beta:
                            raise ValueError(
                                'Exact obligation failed: support(result) in beta'
                            )
                        finite = [x for x in result if x is not None]
                        if not max(finite) - min(finite) <= bound:
                            raise ValueError(
                                'Exact obligation failed: max(finite) - min(finite) <= bound'
                            )
                        checks += 1
            cases += 1
            max_marker = max(max_marker, len(marker))
    return {
        'signed_matrix_pairs': cases,
        'row_checks': checks,
        'longest_marker': max_marker,
    }


def finite_control_tests():
    rng = random.Random(5302)
    checked = []
    for sample in range(100):
        matrices = {
            letter: tuple((rng.randrange(-2, 3) for _ in range(4))) for letter in 'ft'
        }
        states = [(0, 0)]
        indices = {states[0]: 0}
        edges = []
        for row in states:
            outgoing = []
            for letter in 'ft':
                new, gain = normalize(row_product(row, matrices[letter]))
                if new not in indices:
                    indices[new] = len(states)
                    states.append(new)
                outgoing.append((indices[new], gain, letter))
            edges.append(outgoing)
        reach = []
        for i in range(len(states)):
            seen, todo = ({i}, [i])
            for j in todo:
                for nxt, _, _ in edges[j]:
                    if nxt not in seen:
                        seen.add(nxt)
                        todo.append(nxt)
            reach.append(seen)
        component = None
        for i in range(len(states)):
            c = {j for j in reach[i] if i in reach[j]}
            if all((nxt in c for j in c for nxt, _, _ in edges[j])):
                component = sorted(c)
                break
        if not component is not None:
            raise ValueError('Exact obligation failed: component is not None')
        n = len(component)
        position = {s: j for j, s in enumerate(component)}
        transition = sp.zeros(n, n)
        for i, state in enumerate(component):
            for nxt, _, _ in edges[state]:
                transition[i, position[nxt]] += sp.Rational(1, 2)
        equations = transition.T - sp.eye(n)
        rhs = sp.zeros(n, 1)
        for j in range(n):
            equations[n - 1, j] = 1
        rhs[n - 1] = 1
        stationary = equations.inv() * rhs
        rate = sum(
            (
                stationary[i] * sp.Rational(sum((g for _, g, _ in edges[s])), 2)
                for i, s in enumerate(component)
            )
        )
        numerator, denominator = map(int, sp.fraction(rate))
        centered = {
            a: tuple((denominator * x - numerator for x in m))
            for a, m in matrices.items()
        }
        found = None

        def visit(start, now, seen, word, weight):
            nonlocal found
            if found:
                return
            for nxt, gain, letter in edges[now]:
                newweight = weight + denominator * gain - numerator
                if nxt == start and newweight <= 0:
                    found = (start, word + letter, newweight)
                    return
                if nxt not in seen:
                    visit(start, nxt, seen | {nxt}, word + letter, newweight)

        for start in component:
            visit(start, start, {start}, '', 0)
        if not found is not None:
            raise ValueError('Exact obligation failed: found is not None')
        start, word, gain = found
        v = tuple((denominator * x for x in states[start]))
        mp = product(word, centered, 2)
        if not row_product(v, mp) == tuple((x + gain for x in v)):
            raise ValueError(
                'Exact obligation failed: row_product(v, mp) == tuple((x + gain for x in v))'
            )
        m = identity(2)
        for k in range(1, 41):
            m = matrix_product(m, mp, 2)
            if not max((x for x in m if x is not None)) <= max(v) - min(v):
                raise ValueError(
                    'Exact obligation failed: max((x for x in m if x is not None)) <= max(v) - min(v)'
                )
        checked.append(
            {
                'original_rate': str(rate),
                'control_states': len(states),
                'return_word': word,
                'return_gain': gain,
            }
        )
    return {
        'exact_centered_cases': len(checked),
        'max_control_states': max((x['control_states'] for x in checked)),
        'examples': checked[:5],
    }


def simultaneous_example():
    d = 7
    f, t = ([None] * (d * d), [None] * (d * d))
    for matrix, scalars in [(f, (1, -1)), (t, (-1, 1))]:
        for i, weight in enumerate(scalars):
            matrix[i * d + i] = weight
    f[2 * d + 3], f[3 * d + 2] = (3, -1)
    t[2 * d + 2], t[3 * d + 3] = (-4, 2)
    for matrix, drift in [(f, 1), (t, -1)]:
        for i, a in enumerate((0, 2)):
            for j, b in enumerate((0, -2)):
                matrix[(i + 4) * d + j + 4] = a + b + drift
    f[6 * d + 6] = 7
    f[0 * d + 1] = 11
    t[1 * d + 2] = 13
    f[3 * d + 4] = 17
    matrices = {'f': tuple(f), 't': tuple(t)}
    period = 'fttfttff'
    p = product(period, matrices, d)
    values, m = ([], identity(d))
    for k in range(1, 101):
        m = matrix_product(m, p, d)
        values.append(max((x for x in m if x is not None)))
    if not len(set(values[5:])) == 1:
        raise ValueError('Exact obligation failed: len(set(values[5:])) == 1')
    return {
        'period': period,
        'powers_checked': len(values),
        'values_first_ten': values[:10],
        'max_value': max(values),
    }
