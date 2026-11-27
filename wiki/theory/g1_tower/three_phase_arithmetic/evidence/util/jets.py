"""Formal-X first-confluent matrices and fraction-free polynomial ranks."""
from flint import nmod_poly
from common import ck, order

def bareiss_rank(rows, p):
    A = [[nmod_poly(v, p) for v in row] for row in rows]
    n = len(A)
    prev = nmod_poly([1], p)
    pivots = []
    for k in range(n):
        hit = next(((i, j) for i in range(k, n) for j in range(k, n) if A[i][j]), None)
        if hit is None:
            return (k, pivots)
        i, j = hit
        A[k], A[i] = (A[i], A[k])
        if j != k:
            for row in A:
                row[k], row[j] = (row[j], row[k])
        pivot = A[k][k]
        pivots.append(pivot.degree())
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                num = pivot * A[i][j] - A[i][k] * A[k][j]
                quo, rem = divmod(num, prev)
                ck(not rem, (k, i, j))
                A[i][j] = quo
            A[i][k] = nmod_poly([], p)
        prev = pivot
    return (n, pivots)

def first_jet_matrix(n, p, mult=3, q_residue=None):
    m = order(mult, p)
    H = 3 * m
    eps = (-1) ** (m + 1)
    z = pow(2, H, p)
    ck(z != eps % p and n >= 2 * H, 'exact arithmetic')
    q = mult * pow(2, -1, p) % p if q_residue is None else q_residue
    ck(pow(q, m, p) == 1 and q != 1, 'exact arithmetic')
    aa = [1]
    bb = [p - 1]
    da = [0]
    db = [0]
    for j in range(1, 2 * n - 1):
        t = 1 + (j + 2) // 3
        u = pow(q, t, p)
        du = t * pow(q, t - 1, p) % p
        da.append((du * aa[-1] + u * da[-1]) % p)
        db.append((du * bb[-1] + u * db[-1]) % p)
        aa.append(u * aa[-1] % p)
        bb.append((u * bb[-1] - pow(2, j, p)) % p)
    rows = []
    for i in range(n):
        row = []
        for j in range(n):
            t = i + j
            if i < 2 * H:
                v = [bb[t], aa[t]]
            else:

                def F(arr):
                    return (arr[t] - (eps + z) * arr[t - H] + eps * z * arr[t - 2 * H]) % p
                ck(F(aa) == F(bb) == 0, 'exact arithmetic')
                v = [F(db), F(da)]
            row.append(v)
        rows.append(row)
    return (rows, {'p': p, 'q_residue': q, 'm': m, 'n': n, 'base_annihilator_degree': 2 * H, 'forced_t_order': n - 2 * H})
