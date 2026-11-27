"""Exact arithmetic helpers; every certificate obligation is checked under Python -O."""

from fractions import Fraction as Q
from flint import fmpz_mat, fmpq_mat
from .exact import hnf_rows
from .lattice import lll, babai


def pair(x):
    q = Q(x)
    return [q.numerator, q.denominator]


def phase(mod, v, Z):
    weights = mod.weights()
    target = [a * b for a, b in zip(v, weights)]
    raw = [[a * b for a, b in zip(z, weights)] for z in Z]
    B = lll(raw)
    if not hnf_rows(B) == hnf_rows(raw):
        raise ArithmeticError('Exact obligation failed: hnf_rows(B) == hnf_rows(raw)')
    if not B:
        return dict(
            rank=0,
            lift=v,
            weights=weights,
            perp_squared=[sum((x * x for x in target)), 1],
        )
    n = len(B)
    G = fmpz_mat(B) * fmpz_mat(B).transpose()
    D = int(G.det())
    adj = fmpq_mat(G).inv() * D
    if not all((adj[i, j].denominator == 1 for i in range(n) for j in range(n))):
        raise ArithmeticError(
            'Exact obligation failed: all((adj[i, j].denominator == 1 for i in range(n) for j in range(n)))'
        )
    A = [[int(adj[i, j]) for j in range(n)] for i in range(n)]
    if not fmpz_mat(A) * G == fmpz_mat(
        [[D * int(i == j) for j in range(n)] for i in range(n)]
    ):
        raise ArithmeticError(
            'Exact obligation failed: fmpz_mat(A) * G == fmpz_mat([[D * int(i == j) for j in range(n)] for i in range(n)])'
        )
    r = [sum((a * b for a, b in zip(z, target))) for z in B]
    a = [sum((A[i][j] * r[j] for j in range(n))) for i in range(n)]
    perp2 = Q(sum((x * x for x in target))) - Q(sum((x * y for x, y in zip(r, a))), D)
    if not perp2 >= 0:
        raise ArithmeticError('Exact obligation failed: perp2 >= 0')
    short = babai(target, B)
    best = Q(0)
    witness = None
    directions = [[int(i == j) for j in range(n)] for i in range(n)]
    _, T = fmpz_mat(A).lll(transform=True, rep='gram')
    directions += [[int(T[i, j]) for j in range(n)] for i in range(n)]
    for z in directions:
        num = sum((x * y for x, y in zip(z, a))) % D
        num = min(num, D - num)
        den = D * sum((z[i] * A[i][j] * z[j] for i in range(n) for j in range(n)))
        val = Q(num * num, den)
        if val > best:
            best, witness = (val, z)
    if not best <= sum((x * x for x in short)) - perp2:
        raise ArithmeticError(
            'Exact obligation failed: best <= sum((x * x for x in short)) - perp2'
        )
    return dict(
        rank=n,
        lift=v,
        weights=weights,
        weighted_basis=B,
        Gram=G.tolist(),
        D=D,
        adjugate=A,
        r=r,
        a_mod_D=[t % D for t in a],
        perp_squared=pair(perp2),
        dual_witness=witness,
        dual_lower_squared=pair(best),
        Babai_weighted_lift=short,
        Babai_squared=sum((x * x for x in short)),
    )
