"""Coupled jets: exact finite evidence helpers."""

from pathlib import Path
import sys

BASE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(BASE / 'evidence/util'))
sys.path.insert(0, str(BASE / 'escape_costs/evidence/util'))
from checks import require
from fractions import Fraction as Q
from math import comb, lcm
from flint import fmpq_poly, fmpz_mat
from boundary import setup, summarize
from exact_jets import moments


def theta_jets(K):
    out = [Q(0)] * K
    mm = moments(4, 2 * K)
    for scalar, P in ((2, fmpq_poly([1, 4, 2])), (4, fmpq_poly([3, 6, 2]))):
        binomial = fmpq_poly([1])
        for r in range(K):
            out[r] += scalar * sum(
                (
                    Q(int(c.numerator), int(c.denominator)) * mm[k]
                    for k, c in enumerate(binomial)
                ),
                Q(0),
            )
            binomial = binomial * (P - r) / (r + 1)
    return out


def case(D, K):
    release = 2 * K - 1 if K else 0
    L = 2 * D - release
    require(L > D, 'coupled_jets: exact obligation 31')
    c, pre, sign = setup('thue', max(10 * D + 200, 2000))
    beta = theta_jets(K)
    rows = [[c[k - j] for j in range(D + 1)] for k in range(D + 1, L)]
    for r in range(K - 1):
        rows.append(
            [(1 - (-1) ** i) * comb(i, r) if i >= r else 0 for i in range(D + 1)]
        )
    for r in range(K):
        vec = []
        for i in range(D + 1):
            br = sum((comb(i, s) * beta[r - s] for s in range(min(i, r) + 1)), Q(0))
            ar = sum((2 * comb(j, r) * c[j - i] for j in range(max(i, r), D + 1)))
            if r:
                ar += sum(
                    (
                        (1 + (-1) ** j) * comb(j, r - 1) * c[j - i]
                        for j in range(max(i, r - 1), D + 1)
                    )
                )
            vec.append(br - ar)
        den = lcm(*(x.denominator for x in vec))
        rows.append([int(x * den) for x in vec])
    C = fmpz_mat(rows).transpose()
    H, U = C.hnf(transform=True)
    require(U * C == H and abs(int(U.det())) == 1, 'coupled_jets: exact obligation 50')
    inds = [i for i in range(D + 1) if not any((H[i, j] for j in range(H.ncols())))]
    if not inds:
        return dict(D=D, L=L, K=K, source_rank=0)
    basis = fmpz_mat([[int(U[i, j]) for j in range(D + 1)] for i in inds])
    require(not any(basis * C), 'coupled_jets: exact obligation 55')
    res = summarize(basis, c, D, L, pre, sign, 'thue')
    return dict(D=D, L=L, K=K, source_rank=basis.nrows(), **res)
