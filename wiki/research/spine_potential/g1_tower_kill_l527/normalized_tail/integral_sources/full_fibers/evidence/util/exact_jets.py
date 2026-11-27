"""Exact jets: exact finite evidence helpers."""

from pathlib import Path
import sys

BASE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(BASE / 'evidence/util'))
sys.path.insert(0, str(BASE / 'escape_costs/evidence/util'))
from checks import require
from fractions import Fraction as Q
from math import comb, factorial, lcm
from flint import fmpq, fmpq_poly, fmpz_mat
from boundary import setup, source, conv, rowlist, summarize, v2


def moments(x, n):
    S = [[0] * (n + 1) for _ in range(n + 1)]
    S[0][0] = 1
    for k in range(1, n + 1):
        for j in range(1, k + 1):
            S[k][j] = j * S[k - 1][j] + S[k - 1][j - 1]
    return [
        sum(
            (
                Q(S[k][j] * factorial(j) * x**j, (1 - x) ** (j + 1))
                for j in range(k + 1)
            ),
            Q(0),
        )
        for k in range(n + 1)
    ]


def jets(h, d, K):
    values = [Q(0)] * K
    mm = moments(2**h, 2 * K)
    for r in range(h):
        P = fmpq_poly([r * (d + 1), fmpq(h, 2) + h * d + r, fmpq(h, 2)])
        binomial = fmpq_poly([1])
        for ell in range(K):
            values[ell] += 2**r * sum(
                (
                    Q(int(c.numerator), int(c.denominator)) * mm[k]
                    for k, c in enumerate(binomial)
                ),
                Q(0),
            )
            binomial = binomial * (P - ell) / (ell + 1)
    require(not values or values[0] == -1, 'exact_jets: exact obligation 34')
    return values


def case(kind, D, K, m=None):
    L = 2 * D - K
    count = max(10 * D + 200, 1000)
    if kind == 'phase':
        c, pre = source('ramp', 4 * (m - 2), count)
    else:
        c, pre, _ = setup('ramp4', count)
    beta = jets(4, pre[2], K)
    b = min(30, v2(1 + sum(c)))
    for r, val in enumerate(beta):
        direct = sum((comb(j, r) * a for j, a in enumerate(c) if a and j >= r))
        require(
            (direct * val.denominator - val.numerator) % 2**b == 0,
            'exact_jets: exact obligation 50',
        )
    rows = [[c[k - j] for j in range(D + 1)] for k in range(D + 1, L)]
    for r in range(K):
        vec = []
        for i in range(D + 1):
            full = sum((comb(i, k) * beta[r - k] for k in range(min(i, r) + 1)), Q(0))
            trunc = sum((comb(j, r) * c[j - i] for j in range(max(i, r), D + 1)))
            vec.append(full - trunc)
        den = lcm(*(v.denominator for v in vec))
        rows.append([int(v * den) for v in vec])
    C = fmpz_mat(rows).transpose()
    H, U = C.hnf(transform=True)
    require(U * C == H and abs(int(U.det())) == 1, 'exact_jets: exact obligation 62')
    inds = [i for i in range(D + 1) if not any((H[i, j] for j in range(H.ncols())))]
    if not inds:
        return dict(kind=kind, D=D, K=K, L=L, source_rank=0, m=m)
    basis = fmpz_mat([[int(U[i, j]) for j in range(D + 1)] for i in inds])
    require(not any(basis * C), 'exact_jets: exact obligation 67')
    res = summarize(basis, c, D, L, pre, 1, 'ramp4')
    return dict(
        kind=kind,
        D=D,
        K=K,
        L=L,
        source_rank=basis.nrows(),
        m=m,
        beta=[str(v) for v in beta],
        **res,
    )


def identity_checks():
    for precision in (8, 16, 32, 64, 128):
        mod = 2**precision
        c, _, _ = setup('thue', precision**2 + 50)
        direct = sum((j * a for j, a in enumerate(c))) % mod
        tm = sum((i.bit_count() % 2 * 4**i for i in range(precision))) % mod
        require(
            direct == (2 * pow(3, -1, mod) + tm) % mod,
            'exact_jets: exact obligation 80',
        )
    return dict(thue_first_jet_verified_precisions=[8, 16, 32, 64, 128])
