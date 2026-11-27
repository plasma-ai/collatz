"""Enumerate all integer Boolean linear filters using their binary basis values.

There is no coefficient box: an invertible word matrix determines every possible
coefficient vector from at most n-1 binary values and the exact sum-one equation.
"""

from __future__ import annotations

from math import lcm

import sympy as sp
from util.temporal_filter_graph import value
from util.temporal_filter_sources import output_words


def need(ok, message):
    if not ok:
        raise ArithmeticError(message)


def exact_filters(n):
    words = sorted(output_words(n))
    rows = [tuple([1] * n)]
    indices = []
    rank = 1
    for i, w in enumerate(words):
        new_rank = sp.Matrix(rows + [w]).rank()
        if new_rank > rank:
            rows.append(w)
            indices.append(i)
            rank = new_rank
            if rank == n:
                break
    need(rank == n, 'word evaluation matrix has full rank')
    matrix = sp.Matrix(rows)
    inverse = matrix.inv()
    den = lcm(*(int(q.q) for q in inverse))
    integer_inverse = [[int(inverse[i, j] * den) for j in range(n)] for i in range(n)]
    need(sp.Matrix(integer_inverse) * matrix == sp.eye(n) * den, 'exact matrix inverse')
    vector = [row[0] for row in integer_inverse]
    columns = [[row[j] for row in integer_inverse] for j in range(1, n)]
    # Complementary words have redundant constraints when the coefficient sum is one.
    half_words = [w for w in words if w[0] == 0]
    feasible = []
    integral_vectors = 0
    old_gray = 0
    for number in range(1 << (n - 1)):
        if number:
            gray = number ^ (number >> 1)
            diff = gray ^ old_gray
            bit = diff.bit_length() - 1
            sign = 1 if gray & diff else -1
            for j, c in enumerate(columns[bit]):
                vector[j] += sign * c
            old_gray = gray
        if any(x % den for x in vector):
            continue
        integral_vectors += 1
        h = tuple(x // den for x in vector)
        need(sum(h) == 1, 'basis enforces coefficient sum')
        if not all(sum(x * y for x, y in zip(h, w)) in (0, 1) for w in half_words):
            continue
        need(
            all(sum(x * y for x, y in zip(h, w)) in (0, 1) for w in words),
            'full complement language check',
        )
        feasible.append(h)
    need(feasible, 'all coordinate projections are feasible')
    smallest = min((value(h), h) for h in feasible)
    result = {
        'length': n,
        'word_count': len(words),
        'basis_word_indices': indices,
        'basis_matrix': rows,
        'inverse_denominator': den,
        'integer_inverse': integer_inverse,
        'binary_basis_values_examined': 1 << (n - 1),
        'integral_candidates': integral_vectors,
        'feasible_integer_filters': feasible,
        'minimum_alpha': str(smallest[0]),
        'minimizer': smallest[1],
        'nonprojection_filters': [
            h for h in feasible if sorted(h) != [0] * (n - 1) + [1]
        ],
    }
    return result


def run():
    return [exact_filters(n) for n in range(2, 21)]
