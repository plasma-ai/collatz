"""Coupled: exact finite evidence helpers."""

from pathlib import Path
import sys

BASE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(BASE / 'evidence/util'))
sys.path.insert(0, str(BASE / 'escape_costs/evidence/util'))
from checks import require
from flint import fmpz_mat
from boundary import setup, conv, summarize


def case(D, mode):
    K = {'raw': 0, 'one': 1, 'couple': 2, 'both': 3}[mode]
    L = 2 * D - K
    c, pre, sign = setup('thue', max(8 * D + 100, 1000))
    rows = [[c[k - j] for j in range(D + 1)] for k in range(D + 1, L)]
    if mode in ('one', 'both'):
        rows.append([1 + sum(c[: D - i + 1]) for i in range(D + 1)])
    if mode in ('couple', 'both'):
        rows.append([1 - (-1) ** i for i in range(D + 1)])
        rows.append(
            [
                5 * (-1) ** i
                - 6 * i
                - 6 * sum((j * c[j - i] for j in range(i, D + 1)))
                - 3 * sum(((-1) ** j * c[j - i] for j in range(i, D + 1)))
                for i in range(D + 1)
            ]
        )
    C = fmpz_mat(rows).transpose()
    H, U = C.hnf(transform=True)
    require(U * C == H and abs(int(U.det())) == 1, 'coupled: exact obligation 32')
    inds = [i for i in range(D + 1) if not any((H[i, j] for j in range(H.ncols())))]
    basis = fmpz_mat([[int(U[i, j]) for j in range(D + 1)] for i in inds])
    require(not any(basis * C), 'coupled: exact obligation 35')
    res = summarize(basis, c, D, L, pre, sign, 'thue')
    if mode in ('couple', 'both'):
        for rec in res['selected']:
            A, B = (rec['A'], rec['B'])
            b1 = sum(B)
            bm = sum(((-1) ** i * b for i, b in enumerate(B)))
            ap = sum((i * a for i, a in enumerate(A)))
            bp = sum((i * b for i, b in enumerate(B)))
            am = sum(((-1) ** i * a for i, a in enumerate(A)))
            require(
                b1 == bm and 5 * bm - 6 * bp - 6 * ap - 3 * am == 0,
                'coupled: exact obligation 43',
            )
    return dict(D=D, L=L, mode=mode, source_rank=basis.nrows(), **res)
