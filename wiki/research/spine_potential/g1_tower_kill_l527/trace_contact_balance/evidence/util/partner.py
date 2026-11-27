"""Exact tests of full-kernel partner and finite window repairs.

Reconstructs the entire finite kernel; this is not a cofinal bound.
"""
from common import *
from flint import fmpq_mat
import argparse
import time

def product(eps, q, T):
    return [sum((q[j] * eps[(i - j) % T] for j in range(len(q)))) for i in range(T)]

def test(k, e):
    T, r, c, b, h = params(k)
    eps = M.signs(r)
    g = h - e
    t0 = time.monotonic()
    rows = kernel_basis(eps, T, g)
    rows = lll(rows)
    print(json.dumps({'phase': 'basis', 'k': k, 'window': e, 'grade': g, 'rank': len(rows), 'seconds': time.monotonic() - t0}), flush=True)
    partners = []
    columns = []
    for q in rows:
        y = product(eps, q, T)
        require(not any(y[g:]), 'partner: not any(y[g:])')
        p = list(reversed(y[:g]))
        require(all((x % 2 == 0 for x in p)), 'partner: all((x % 2 == 0 for x in p))')
        p = [x // 2 for x in p]
        for shift in range(e + 1):
            ps = [0] * shift + p + [0] * (h + 1 - shift - len(p))
            require(len(ps) == h + 1, 'partner: len(ps) == h + 1')
            partners.append(ps)
            image = product(eps, ps, T)
            columns.append(image[h:])
    F = fmpz_mat(columns).transpose()
    rank_f = F.rank()
    rank_p = fmpz_mat(partners).rank()
    nullity = len(columns) - rank_f
    exact_image_dim = rank_p - rank_f
    if k == 4 and e in (0, 2, 8):
        require(rank_p == rank_f == 58 and exact_image_dim == 0, 'partner: rank_p == rank_f == 58 and exact_image_dim == 0')
    print(json.dumps({'phase': 'result', 'k': k, 'T': T, 'window': e, 'grade': g, 'input_rank': len(rows), 'candidate_count': len(columns), 'polynomial_rank': rank_p, 'defect_rank': rank_f, 'exact_repair_image_dim': exact_image_dim, 'seconds': time.monotonic() - t0}), flush=True)
    if exact_image_dim:
        H, U = F.transpose().hnf(transform=True)
        repair_rows = []
        for i in range(H.nrows()):
            if any((H[i, j] for j in range(H.ncols()))):
                continue
            repair_rows.append([sum((int(U[i, j]) * partners[j][t] for j in range(U.ncols()))) for t in range(h + 1)])
        HH = fmpz_mat(repair_rows).hnf()
        repair_rows = [list(map(int, row)) for row in HH.tolist() if any(row)]
        repaired = lll(pair_rows(repair_rows, eps, T, h))
        repaired.sort(key=lambda v: sum((x * x for x in v)))
        pp = [(fmpq_poly(v[:h + 1]), fmpq_poly(v[h + 1:])) for v in repaired]
        G = fmpq_poly(list(eps))
        for v in pp:
            M.contact(v, G, T, h)
        w = fmpq(2 ** (2 * k + 25), 3 ** (2 * k + 18))
        sep = next(((i, j) for i in range(len(pp)) for j in range(i) if M.determinant(pp[i], pp[j])(w)), None)
        print(json.dumps({'phase': 'repair', 'k': k, 'window': e, 'rank': len(pp), 'root_separating_pair': sep, 'log2_first_norms': [0.5 * log2(sum((x * x for x in v))) for v in repaired[:4]], 'seconds': time.monotonic() - t0}), flush=True)
        (OUTPUT / f'partner_repair_{k}_{e}.json').write_text(json.dumps({'basis': repaired, 'separation': sep}))
