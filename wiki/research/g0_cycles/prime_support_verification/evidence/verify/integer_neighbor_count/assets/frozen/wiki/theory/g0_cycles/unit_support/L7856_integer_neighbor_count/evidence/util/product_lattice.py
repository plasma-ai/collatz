"""Exact arbitrary-arity ratio-group membership on completely enumerated supports.

The comparisons use the separately proved Pell enumerator. No bounded
exponent box is used for the all-product classifications.
"""

from __future__ import annotations

from fractions import Fraction
from math import gcd

from sympy import Matrix, factorint
from sympy.matrices.normalforms import hermite_normal_form

from .checks import require
from .literal_closure import close
from .pell_count import enumerate_support
from .ternary_tests import FIX, literal, odd_part, support


def vec(x, S):
    x = Fraction(x)
    f = factorint(x.numerator)
    g = factorint(x.denominator)
    return Matrix([f.get(p, 0) - g.get(p, 0) for p in S])


def matrix_of(ratios, S):
    return Matrix.hstack(*(vec(x, S) for x in ratios))


def membership(B, v):
    try:
        coords, free = B.gauss_jordan_solve(v)
    except ValueError:
        return None
    require(free.rows == 0, 'Exact obligation failed: free.rows == 0')
    if any((x.q != 1 for x in coords)):
        return None
    require(B * coords == v, 'Exact obligation failed: B * coords == v')
    return [int(x) for x in coords]


def classify(rows, mult, c, universe=None):
    vals = {min(mult * n, 2**e * y) for n, e, y in rows}
    ratios = [Fraction(t + 1, t) for t in sorted(vals)]
    S = support(ratios)
    A = matrix_of(ratios, S)
    require(
        A.rank() == A.cols,
        'Retained source columns must be independent for the lattice certificate',
    )
    B = hermite_normal_form(A)
    require(
        all((membership(B, A[:, i]) is not None for i in range(A.cols))),
        'Exact obligation failed: all((membership(B, A[:, i]) is not None for i in range(A.cols)))',
    )
    if A.rank() == A.cols:
        require(
            all((membership(A, B[:, i]) is not None for i in range(B.cols))),
            'Exact obligation failed: all((membership(A, B[:, i]) is not None for i in range(B.cols)))',
        )
    if universe is None:
        universe = enumerate_support(S)
    else:
        require(universe['S'] == S, "Exact obligation failed: universe['S'] == S")
    accepted = {}
    for t in universe['values']:
        v = vec(Fraction(t + 1, t), S)
        coords = membership(B, v)
        if coords is not None:
            oldcoords = membership(A, v) if A.rank() == A.cols else None
            accepted[t] = dict(basis_coordinates=coords, source_coordinates=oldcoords)
    eligible = {
        t: row
        for t, row in accepted.items()
        if any((r[3] for r in literal([t], mult, c)))
    }
    ternary = close(rows, mult, c)
    require(ternary['complete'], "Exact obligation failed: ternary['complete']")
    require(
        set(ternary['values']) <= set(eligible),
        "Exact obligation failed: set(ternary['values']) <= set(eligible)",
    )
    for t, data in eligible.items():
        if data['source_coordinates'] is not None:
            h = data['source_coordinates']
            require(sum(h) == 1, 'Exact obligation failed: sum(h) == 1')
            result = Fraction(1)
            for r, power in zip(ratios, h):
                result *= r**power
            require(
                result == Fraction(t + 1, t),
                'Exact obligation failed: result == Fraction(t + 1, t)',
            )
    return dict(
        rows=rows,
        mult=mult,
        c=c,
        source_parameters=sorted(vals),
        ratios=list(map(str, ratios)),
        support=S,
        rank=B.cols,
        basis=B.tolist(),
        universe_size=universe['count'],
        all_product_parameters=accepted,
        eligible_parameters=eligible,
        literal=literal(sorted(eligible), mult, c),
        ternary_parameters=ternary['values'],
        beyond_ternary=sorted(set(eligible) - set(ternary['values'])),
    )


def run(data):
    old = data['pell_count']
    out = {}
    for name in ['T1', 'M5', 'F13', 'F17', 'F1']:
        F = FIX[name]
        S = support(
            [
                Fraction(min(F['mult'] * n, 2**e * y) + 1, min(F['mult'] * n, 2**e * y))
                for n, e, y in F['rows']
            ]
        )
        row = classify(F['rows'], F['mult'], F['c'], old[','.join(map(str, S))])
        out[name] = row
    for name, states in [
        ('path7', [7, 11, 17, 13, 5, 1]),
        ('path35', [35, 53]),
        ('path65', [65, 49, 37]),
    ]:
        rows = [(n, odd_part(3 * n + 1)[1], odd_part(3 * n + 1)[0]) for n in states]
        S = support([Fraction(3 * n + 1, 3 * n) for n in states])
        universe = old.get(','.join(map(str, S)))
        row = classify(rows, 3, 1, universe)
        out[name] = row
    S = [2, 3, 5, 7]
    ratios = [Fraction(5, 3), Fraction(7, 2)]
    A = matrix_of(ratios, S)
    vals = [
        t
        for t in old['2,3,5,7']['values']
        if membership(A, vec(Fraction(t + 1, t), S)) is not None
    ]
    require(
        gcd(*(r.numerator - r.denominator for r in ratios)) == 1,
        'Exact obligation failed: gcd(*(r.numerator - r.denominator for r in ratios)) == 1',
    )
    require(vals == [], 'Exact obligation failed: vals == []')
    out['primitive_gap_ideal'] = dict(
        ratios=list(map(str, ratios)), complete_integer_parameters=vals
    )
    return out
