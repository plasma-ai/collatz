"""Exact unrestricted LRA completions of specified coupled blocks.

The lower blocks and five top diagonal entries are fixed. All nonnegative
coupling and output coefficients are unrestricted real variables. The
initial vector is strictly positive, and either dynamic row may be strict.
These are finite families in dimensions three and four, not exhaustive searches.
"""

from __future__ import annotations

from collections.abc import Sequence
from fractions import Fraction as Q
from itertools import product

import z3

Scalar = Q | z3.ArithRef
Matrix = list[list[Scalar]]


def matmul(a: Matrix, b: Matrix) -> Matrix:
    """Multiply exact rational or symbolic matrices."""
    return [[sum(x * y for x, y in zip(row, col)) for col in zip(*b)] for row in a]


def mv(a: Matrix, v: Sequence[Scalar]) -> list[Scalar]:
    """Apply an exact rational or symbolic matrix."""
    return [sum(x * y for x, y in zip(row, v)) for row in a]


def scale(q: Q, a: Matrix) -> Matrix:
    """Scale a fixed rational matrix."""
    return [[q * x for x in row] for row in a]


def zq(x: Q | int) -> z3.ArithRef:
    """Convert a rational constant to exact SMT arithmetic."""
    x = Q(x)
    return z3.RealVal(f'{x.numerator}/{x.denominator}')


IDENTITY = [[Q(1), Q(0)], [Q(0), Q(1)]]
P = [[Q(0), Q(1)], [Q(1), Q(0)]]
K = [[Q(1, 3), Q(1, 3)], [Q(2, 3), Q(2, 3)]]
V = [[Q(2, 3), Q(2, 3)], [Q(1, 3), Q(1, 3)]]
J = [[Q(1, 2), Q(1, 2)], [Q(1, 2), Q(1, 2)]]
rules = [
    (2, 0, 0, 2),
    (3, 0, 1, 2),
    (4, 0, 0, 3),
    (2, 1, 1, 3),
    (3, 1, 0, 4),
    (4, 1, 1, 4),
]


def lower_blocks(family: str, lam: Q, mu: Q) -> list[Matrix]:
    """Build one of the four exact lower-block representations."""
    if family == 'rank_permutation':
        return [scale(lam, J), scale(lam, P), scale(mu, J), scale(mu, J), scale(mu, J)]
    if family == 'permutation_rank':
        return [scale(lam, P), scale(lam, J), scale(mu, J), scale(mu, J), scale(mu, J)]
    if family == 'rank_rank':
        return [
            scale(lam, K),
            scale(lam, V),
            scale(mu, IDENTITY),
            scale(mu, P),
            scale(mu, IDENTITY),
        ]
    if family == 'permutation_average':
        return [
            scale(lam, IDENTITY),
            scale(lam, P),
            scale(mu, J),
            scale(mu, J),
            scale(mu, J),
        ]
    raise ValueError(family)


def complete(lower: list[Matrix], diag: list[Q], a: tuple[Q, ...]) -> str:
    """Decide all coupling and output coefficients without bounds."""
    d = len(a)
    u = [[z3.Real(f'u{i}_{j}') for j in range(d)] for i in range(5)]
    c = [z3.Real(f'c{j}') for j in range(d)]
    ms = [
        [
            [zq(diag[i]), *u[i]],
            *[[zq(0), *[zq(x) for x in row]] for row in lower[i]],
        ]
        for i in range(5)
    ]
    f, t, aa, b, cc = ms
    r = [zq(1), *c]
    av = [zq(1), *[zq(x) for x in a]]
    s = z3.SolverFor('QF_LRA')
    s.set(timeout=1000)
    s.add([v >= 0 for row in u for v in row] + [v >= 0 for v in c])
    for x, y, w, z in rules:
        left, right = matmul(ms[x], ms[y]), matmul(ms[w], ms[z])
        s.add([q >= v for row, other in zip(left, right) for q, v in zip(row, other)])
    for x, target in [(aa, mv(t, av)), (b, mv(f, mv(f, av))), (cc, mv(t, mv(f, av)))]:
        s.add([q >= v for q, v in zip(mv(x, av), target)])
    even = [sum(r[i] * f[i][j] for i in range(d + 1)) - r[j] for j in range(d + 1)]
    odd = [sum(r[i] * (t[i][j] - cc[i][j]) for i in range(d + 1)) for j in range(d + 1)]
    s.add([x >= 0 for x in even + odd])
    s.add(sum(even) + sum(odd) > 0)
    s.add([sum(row) > 0 for m in (f, t) for row in m])
    ans = s.check()
    return str(ans)


def probe() -> list[dict[str, str | list[str]]]:
    """Re-run all 1584 fixed-block completion problems."""
    rows = []
    diags = []
    for alpha, beta in product(
        [Q(1), Q(3, 2), Q(2)], [Q(0), Q(1, 2), Q(1), Q(2), Q(4)]
    ):
        diags.append([alpha, alpha, beta, beta, beta])
    for tau in [Q(0), Q(1, 2), Q(2)]:
        diags.append([Q(1), tau, Q(0), Q(0), Q(0)])
    for beta in [Q(1, 2), Q(1), Q(2), Q(4)]:
        diags.append([Q(1), Q(0), beta, Q(0), Q(0)])
    for family, lam, a in product(
        ['rank_permutation', 'permutation_rank', 'rank_rank', 'permutation_average'],
        [Q(1, 3), Q(2, 3), Q(3, 2)],
        [(Q(1), Q(1)), (Q(1), Q(2))],
    ):
        unit = lower_blocks(family, lam, Q(1))
        f, t, aa, b, cc = unit
        targets = [mv(t, a), mv(f, mv(f, a)), mv(t, mv(f, a))]
        denominators = [mv(m, a) for m in [aa, b, cc]]
        base = max(
            v / q
            for target, den in zip(targets, denominators)
            for v, q in zip(target, den)
        )
        for factor, diag in product([Q(1), Q(3, 2), Q(2)], diags):
            mu = base * factor
            lower = lower_blocks(family, lam, mu)
            for x, y, w, z in rules:
                if matmul(lower[x], lower[y]) != matmul(lower[w], lower[z]):
                    raise ValueError('lower carries not exact')
            ans = complete(lower, diag, a)
            item = {
                'family': family,
                'lambda': str(lam),
                'mu': str(mu),
                'initial_lower': [str(x) for x in a],
                'top_diagonals': [str(x) for x in diag],
                'result': ans,
            }
            rows.append(item)
    return rows


def rank_one_blocks(q: Q, lam: Q, mu: Q) -> list[Matrix]:
    """Build exact carries with three distinct positive rank-one ternary maps."""
    p = [[Q(0), Q(1), Q(0)], [Q(1), Q(0), Q(0)], [Q(0), Q(0), Q(1)]]
    t = [[Q(1), Q(0), Q(0)], [Q(0), Q(0), Q(1)], [Q(0), Q(1), Q(0)]]
    vectors = [[Q(1), Q(1), q], [Q(1), q, Q(1)], [q, Q(1), Q(1)]]
    ternary = [[[mu * x / (q + 2)] * 3 for x in v] for v in vectors]
    return [scale(lam, p), scale(lam, t), *ternary]


def rank_one_probe() -> list[dict[str, str | list[str]]]:
    """Re-run 216 four-coordinate completions with distinct ternary images."""
    rows = []
    for q, lam, a in product(
        [Q(1, 2), Q(2), Q(3)],
        [Q(1, 3), Q(2, 3), Q(3, 2)],
        [(Q(1), Q(1), Q(1)), (Q(1), Q(2), Q(3))],
    ):
        f, t, aa, b, cc = rank_one_blocks(q, lam, Q(1))
        targets = [mv(t, a), mv(f, mv(f, a)), mv(t, mv(f, a))]
        denominators = [mv(m, a) for m in [aa, b, cc]]
        base = max(
            v / x
            for target, den in zip(targets, denominators)
            for v, x in zip(target, den)
        )
        for factor, beta in product([Q(1), Q(3, 2), Q(2)], [Q(0), Q(1, 2), Q(1), Q(2)]):
            mu = base * factor
            lower = rank_one_blocks(q, lam, mu)
            for x, y, w, z in rules:
                if matmul(lower[x], lower[y]) != matmul(lower[w], lower[z]):
                    raise ValueError('rank-one lower carries not exact')
            diag = [Q(1), Q(1), beta, beta, beta]
            rows.append(
                {
                    'q': str(q),
                    'lambda': str(lam),
                    'mu': str(mu),
                    'beta': str(beta),
                    'initial_lower': [str(x) for x in a],
                    'result': complete(lower, diag, a),
                }
            )
    return rows
