"""Even source: exact finite evidence helpers."""

from pathlib import Path
import sys

BASE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(BASE / 'evidence/util'))
sys.path.insert(0, str(BASE / 'escape_costs/evidence/util'))
from checks import require
from flint import fmpz_mat
from boundary import setup, summarize


def case(D, K):
    L = D + D // 2 - K
    c, pre, sign = setup('thue', 10 * D + 200)
    rows = [[c[k - j] for j in range(D + 1)] for k in range(D + 1, L)]
    rows += [[int(i == j) for i in range(D + 1)] for j in range(1, D + 1, 2)]
    if K:
        rows.append([1 + sum(c[: D - i + 1]) for i in range(D + 1)])
    C = fmpz_mat(rows).transpose()
    H, U = C.hnf(transform=True)
    require(U * C == H and abs(int(U.det())) == 1, 'even_source: exact obligation 20')
    inds = [i for i in range(D + 1) if not any((H[i, j] for j in range(H.ncols())))]
    basis = fmpz_mat([[int(U[i, j]) for j in range(D + 1)] for i in inds])
    require(not any(basis * C), 'even_source: exact obligation 23')
    res = summarize(basis, c, D, L, pre, sign, 'thue')
    for rec in res['selected']:
        require(not any(rec['B'][1::2]), 'even_source: exact obligation 26')
    return dict(D=D, L=L, K=K, source_rank=basis.nrows(), **res)
