"""Original binary exponents and exact Cramer numerator identities."""

import math
from flint import fmpz_poly, fmpz_mat, fmpq_mat
from algebra import phi_table, integer_matrix, require


def word(name, n):
    if name == 'tm':
        return [j.bit_count() % 2 for j in range(6 * n + 1, 9 * n)]
    if name == 'center':
        return [0] * (2 * n - 1) + [1] + [0] * (n - 1)
    if name == 'edge':
        return [1] + [0] * (3 * n - 2)
    if name == 'ramp':
        return [0] * (3 * n - 1)
    if name.startswith('bits:'):
        return list(map(int, name[5:]))
    raise ValueError(name)


def val(a, p):
    a = abs(int(a))
    if not a:
        return None
    v = 0
    while a % p == 0:
        v += 1
        a //= p
    return v


def bits(a):
    return math.log2(abs(int(a))) if a else -math.inf


def origin(n, w):
    phi = phi_table(w, n)
    b = max((h for h in (0, 1) if phi[h] == 0))
    J = list(range(1 - b, n + 1 - b))
    Jc = [k for k in range(2 * n + 1) if k not in J]
    return (phi, J, Jc)


def poly_det(matrix):
    B = [list(row) for row in matrix]
    den = fmpz_poly([1])
    sign = 1
    n = len(B)
    for k in range(n - 1):
        if not B[k][k]:
            j = next((j for j in range(k + 1, n) if B[j][k]), None)
            if j is None:
                return fmpz_poly([])
            B[k], B[j] = (B[j], B[k])
            sign *= -1
        p = B[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                q, r = divmod(p * B[i][j] - B[i][k] * B[k][j], den)
                require(not r, 'not r')
                B[i][j] = q
        den = p
    return sign * B[-1][-1]


def det_data(n, w, name):
    phi, J, Jc = origin(n, w)
    T = [[fmpz_poly([0] * phi[i - k] + [1]) for k in J] for i in range(1, n + 1)]
    d = poly_det(T)
    require(d[0] == 1, 'd[0] == 1')
    mm = sum((phi[i - J[n - i]] for i in range(1, n + 1)))
    dh = sum((int(c) * 8**j * 9 ** (d.degree() - j) for j, c in enumerate(d)))
    require(dh % 2, 'dh % 2')
    excess = 2 * (mm - d.degree()) + val(dh, 3)
    A = integer_matrix(w, n)
    AJ = fmpz_mat([[A[i, k] for k in J] for i in range(n)])
    AJc = fmpz_mat([[A[i, k] for k in Jc] for i in range(n)])
    G = fmpq_mat(AJ).solve(fmpq_mat(AJc))
    a = max((val(g.q, 3) for g in G.entries()))
    emax = max(phi.values())
    beta = max([0.0] + [bits(g.p) - bits(g.q) for g in G.entries() if g])
    return dict(
        n=n,
        name=name,
        word=''.join(map(str, w)),
        degree=d.degree(),
        mm=mm,
        deficit=mm - d.degree(),
        lc=int(d[d.degree()]),
        c3=excess,
        a3=a,
        t3_slack=2 * emax - a,
        beta_bits=beta,
        det_sign=1 if dh > 0 else -1,
        coefficients=list(map(int, d)),
    )


def numerator_matrix(n, w):
    phi, J, Jc = origin(n, w)
    T = [[fmpz_poly([0] * phi[i - k] + [1]) for k in J + Jc] for i in range(1, n + 1)]
    B = [list(row) for row in T]
    old = fmpz_poly([1])
    for k in range(n - 1):
        pivot = B[k][k]
        require(pivot and pivot[0] == 1, 'pivot and pivot[0] == 1')
        for i in range(k + 1, n):
            for j in range(k + 1, 2 * n + 1):
                q, r = divmod(pivot * B[i][j] - B[i][k] * B[k][j], old)
                require(not r, 'not r')
                B[i][j] = q
            B[i][k] = fmpz_poly([])
        old = pivot
    delta = B[n - 1][n - 1]
    require(delta[0] == 1, 'delta[0] == 1')
    N = [[fmpz_poly([]) for _ in Jc] for _ in J]
    for i in reversed(range(n)):
        for k in range(n + 1):
            rhs = delta * B[i][n + k] - sum(
                (B[i][j] * N[j][k] for j in range(i + 1, n)), fmpz_poly([])
            )
            N[i][k], rem = divmod(rhs, B[i][i])
            require(not rem, 'not rem')
    for i in range(n):
        for k in range(n + 1):
            require(
                sum((T[i][j] * N[j][k] for j in range(n)), fmpz_poly([]))
                == delta * T[i][n + k],
                'sum((T[i][j] * N[j][k] for j in range(n)), fmpz_poly([])) == delta * T[i][n + k]',
            )
    return (phi, J, Jc, delta, N)
