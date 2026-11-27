"""Dense rejected products and a separate conditional full-group census."""

from fractions import Fraction as F
from itertools import product
from sympy import Matrix
from sympy.matrices.normalforms import hermite_normal_form
from .common import evaluate, require, residue, support, valuation, enumerate_support


def vec(r, S):
    return Matrix([valuation(r, p) for p in S])


def matrix_of(rs, S):
    return Matrix.hstack(*(vec(r, S) for r in rs))


def membership(B, v):
    try:
        coords, free = B.gauss_jordan_solve(v)
    except ValueError:
        return None
    require(free.rows == 0, 'independent lattice basis')
    if any(x.q != 1 for x in coords):
        return None
    require(B * coords == v, 'exact lattice coordinates')
    return [int(x) for x in coords]


def run():
    states = [31, 47, 71, 107]
    rs = [F(3 * n + 1, 3 * n) for n in states[:-1]]
    for n, y in zip(states, states[1:]):
        require(3 * n + 1 == 2 * y, 'ordinary adjacent equation')
    require([residue(r, 7) for r in rs] == [5, 2, 6], 'mod-seven source')
    S = support(rs)
    alpha = rs[0] / rs[1]
    beta = rs[1] / rs[2]
    require(
        valuation(alpha, 31) == -1 and valuation(beta, 31) == 0, 'independence at 31'
    )
    require(valuation(beta, 107) == -1, 'independence at 107')
    # h*=(0,3,-2), with products of sixth powers of two independent weight-zero
    # ratios. Every member has weight one, dyadic valuation one, v_3=-1, R=1 mod 7.
    hstar = (0, 3, -2)
    base = evaluate(rs, hstar)
    require(residue(base, 7) == 1, 'base residue')
    best = None
    examined = 0
    for a, b in product(range(-16, 17), repeat=2):
        h = (6 * a, 3 - 6 * a + 6 * b, -2 - 6 * b)
        R = evaluate(rs, h)
        require(
            sum(h) == 1 and valuation(R, 2) == 1 and valuation(R, 3) == -1,
            'eligible valuations',
        )
        require(residue(R, 7) == 1, 'affine sublattice congruence')
        require((R.numerator - R.denominator) % 7 == 0, 'gap divisible by seven')
        examined += 1
        if R > 1 and (best is None or R < best[0]):
            best = (R, h, a, b)
    R, h, a, b = best
    print(
        'dense witness',
        h,
        'gap digits',
        len(str(R.numerator - R.denominator)),
        flush=True,
    )

    universe = enumerate_support(S)
    classes = {}
    for label, gens in [('source', rs), ('seeded', rs + [F(2), F(3)])]:
        A = matrix_of(gens, S)
        B = hermite_normal_form(A)
        hits = {}
        for t in universe['values']:
            v = vec(F(t + 1, t), S)
            coords = membership(B, v)
            if coords is not None:
                hits[t] = coords
        classes[label] = dict(rank=B.cols, basis=B.tolist(), parameters=hits)
        print(
            label,
            'support',
            S,
            'X',
            len(universe['values']),
            'integer neighbors',
            list(hits),
            flush=True,
        )
    out = dict(
        states=states,
        exponents=[1, 1, 1],
        ratios=list(map(str, rs)),
        support=S,
        independent_ratios=[str(alpha), str(beta)],
        hstar=hstar,
        prime=7,
        tested_affine_vectors=examined,
        witness=dict(
            h=h,
            R=str(R),
            gap=str(R.numerator - R.denominator),
            Q=str(R.denominator),
            a=a,
            b=b,
        ),
        complete_support=universe,
        group_census=classes,
    )
    return out
