"""Deterministic lattice basis checks; see the evidence index for scope."""
from checks import require
import math, random, sys, itertools, json
import flint
p, q = (243, 128)
lam = p / q

def gamma_lattice(s, T, L, wbits=6):
    """Weighted-LLL-reduced basis of Gamma_{T,L}(s). Returns list of integer vectors."""
    n = T + 1
    cols = [[s[i + r] - s[i] for r in range(1, L)] for i in range(n)]
    W = [max(1, round(2 ** wbits * lam ** i)) for i in range(n)]
    K = 2 ** (8 * L + 40 + wbits)
    rows = []
    for i in range(n):
        row = [0] * n + [K * c for c in cols[i]]
        row[i] = W[i]
        rows.append(row)
    M = flint.fmpz_mat(rows).lll()
    basis = []
    for i in range(M.nrows()):
        row = [int(M[i, j]) for j in range(M.ncols())]
        if all((x == 0 for x in row[n:])):
            g = [row[j] // W[j] for j in range(n)]
            require(all((row[j] == g[j] * W[j] for j in range(n))), 'lattice_basis: all((row[j] == g[j] * W[j] for j in range(n)))')
            basis.append(g)
    return basis

def H(g):
    return sum((abs(x) * lam ** i for i, x in enumerate(g)))
