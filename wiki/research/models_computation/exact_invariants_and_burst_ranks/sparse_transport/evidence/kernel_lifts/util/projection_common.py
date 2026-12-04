from functools import reduce
from math import gcd
from flint import fmpz_mat
from kernel_support import need

def primitive_projection(bits, Y, c, p, q, w):
    bb = [sum((c[i] * bits[j + i] for i in range(p + 1))) for j in range(len(bits) - p)]
    need(all((x == 0 for x in bb[:q])) and bb[q], 'projection_common.py: all((x == 0 for x in bb[:q])) and bb[q]')
    need(all((sum((c[i] * Y[j + i] for i in range(p + 1))) == 0 for j in range(q + 1))), 'projection_common.py: all((sum((c[i] * Y[j + i] for i in range(p + 1))) == 0 for j in range(q + 1)))')
    D = p + q
    E = fmpz_mat([[bits[i + j] for i in range(D + 1)] for j in range(w)])
    J = fmpz_mat(D + 1, w)
    for j in range(w):
        for i, x in enumerate(c):
            J[q - w + 1 + j + i, j] = x
    T = E * J
    det = int(T.det())
    need(abs(det) == abs(bb[q]) ** w, 'projection_common.py: abs(det) == abs(bb[q]) ** w')
    adj = T.inv() * det
    adj = fmpz_mat([[int(adj[i, j]) for j in range(w)] for i in range(w)])
    P = fmpz_mat([[int(i == j) * det for j in range(D + 1)] for i in range(D + 1)]) - J * adj * E
    out = []
    for j in range(D + 1):
        rr = [int(P[i, j]) for i in range(D + 1)]
        g = reduce(gcd, rr, 0)
        cc = [x // g for x in rr]
        need(sum((x * y for x, y in zip(cc, Y))) == det * Y[j] // g != 0, 'projection_common.py: sum((x * y for x, y in zip(cc, Y))) == det * Y[j] // g != 0')
        out.append(cc)
    return (out, E)
