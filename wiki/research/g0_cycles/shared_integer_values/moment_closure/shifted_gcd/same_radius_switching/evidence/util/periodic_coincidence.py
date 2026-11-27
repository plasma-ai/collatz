"""Exact long-periodic-window criterion checks and changed-offset controls."""
from util.checks import require
from itertools import product
from math import gcd
A, B = (3 ** 266, 2 ** 422)
C = 310369601280422700989674066019429196920747677297323405336958853511641
K = 5 * C
require(3 * K < 2 * A, 'exact obligation: 3 * K < 2 * A')

def data(w):
    p = q = 1
    u = 0
    for x in w:
        a, b = (A * 3 ** x, B * 2 ** x)
        p, q, u = (a * p, b * q, a * u + b * q)
    return (p, q, u)

def modulus(w, j):
    m = len(w)
    return 2 ** (1 + sum((422 + w[i % m] for i in range(j + 1)))) * 3 ** (266 + sum((266 + w[i % m] for i in range(-j, 0))))

def check_all():
    rows = 0
    for m in range(1, 9):
        for w in product((0, 1), repeat=m):
            p, q, u = data(w)
            D = q - p
            if D <= 0:
                continue
            require(K * u < 2 * p * q // 3, 'exact obligation: K * u < 2 * p * q // 3')
            require(C * u % D != 0, 'exact obligation: C * u % D != 0')
            for j in (m - 1, 2 * m, 3 * m):
                M = modulus(w, j)
                require(C * u < M, 'exact obligation: C * u < M')
                rho = C * u * pow(D, -1, M) % M
                y = (D * rho - C * u) // M
                require(D * rho - C * u == M * y and y >= 1, 'exact obligation: D * rho - C * u == M * y and y >= 1')
                require(M < D * rho, 'exact obligation: M < D * rho')
                require(M < rho * 2 ** (423 * (j + 1)), 'exact obligation: M < rho * 2 ** (423 * (j + 1))')
                rows += 1
    print('Corrected long-periodic bound checked:', rows, 'word/radius pairs', flush=True)
    for w in ((0,), (0, 1), (0, 0, 1, 0, 1), (0, 0, 1, 0, 1, 1)):
        p, q, u = data(w)
        D = q - p
        d = D // gcd(D, u)
        z = d * u // D
        j = 4 * len(w)
        M = modulus(w, j)
        rho = d * u * pow(D, -1, M) % M
        require(rho == z and 5 * z < M, 'exact obligation: rho == z and 5 * z < M')
        require(M > rho * 2 ** (423 * (j + 1)), 'exact obligation: M > rho * 2 ** (423 * (j + 1))')
    print('All four changed-offset cycles violate the long-periodic bound: PASS', flush=True)
