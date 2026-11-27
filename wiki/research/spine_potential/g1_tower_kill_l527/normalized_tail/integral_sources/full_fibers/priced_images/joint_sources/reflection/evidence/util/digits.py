"""Exact greedy digit sources and returned integral contact rows."""

from .checks import ck
import flint


def contact_lattice(coeffs, D, N):
    cols = D + 1
    rows = []
    for n in range(D + 1, N):
        rows.append([coeffs.get(n - i, 0) for i in range(cols)])
    if not rows:
        return [[1 if a == b else 0 for a in range(cols)] for b in range(cols)]
    w = 1 << 200
    big = []
    for i in range(cols):
        r = [1 if a == i else 0 for a in range(cols)]
        r += [w * rows[n][i] for n in range(len(rows))]
        big.append(r)
    L = flint.fmpz_mat(big).lll()
    ker = []
    for i in range(L.nrows()):
        row = [int(L[i, a]) for a in range(L.ncols())]
        if all((x == 0 for x in row[cols:])):
            ker.append(row[:cols])
    return ker


def digit_model(nmax, Y):
    prec = nmax + 64
    mod = 1 << prec
    inv3 = pow(3, -1, mod)
    target = -Y % mod
    S = 0
    coeffs = {}
    for n in range(nmax + 1):
        if target - S >> n & 1:
            coeffs[n] = 1
            S = (S + pow(2, n, mod) * pow(inv3, n, mod)) % mod
        ck((target - S) % (1 << n + 1) == 0, '(target - S) % (1 << n + 1) == 0')
    return coeffs
