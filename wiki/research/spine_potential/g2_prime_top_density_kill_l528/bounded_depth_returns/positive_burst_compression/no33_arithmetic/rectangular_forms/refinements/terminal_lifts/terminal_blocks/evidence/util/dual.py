"""Exact twisted-dual witnesses; no shortest-vector assertion is used."""

from fractions import Fraction as F
import math
import flint
from core import require, norm, construct, word


def dot(x, y):
    return sum((a * b for a, b in zip(x, y)))


def babai(B, target):
    b = len(B)
    BB = flint.fmpz_mat(B)
    G = flint.fmpq_mat(BB * BB.transpose())
    L = [[flint.fmpq(0) for _ in range(b)] for _ in range(b)]
    dd = []
    for i in range(b):
        for j in range(i):
            L[i][j] = (
                G[i, j] - sum((L[i][k] * L[j][k] * dd[k] for k in range(j)))
            ) / dd[j]
        dd.append(G[i, i] - sum((L[i][k] ** 2 * dd[k] for k in range(i))))
        require(dd[-1] > 0, 'Exact arithmetic obligation')
    out = list(target)
    ip = [flint.fmpq(dot(target, row)) for row in B]
    for i in reversed(range(b)):
        gi = []
        for j in range(i + 1):
            gi.append(ip[j] - sum((L[j][k] * gi[k] for k in range(j))))
        cc = gi[i] / dd[i]
        c = (2 * int(cc.numerator) + int(cc.denominator)) // (2 * int(cc.denominator))
        out = [a - c * x for a, x in zip(out, B[i])]
        ip = [x - c * G[i, k] for k, x in enumerate(ip)]
    return list(map(int, out))


def certificate(n, name):
    _, _, K = construct(n, word(name, 20 * n + 4))
    b = len(K)
    c = n - (n + 1) // 2 + 1
    tag = [r[c + n] % 2 for r in K]
    require(any(tag), 'Nonzero prescribed parity class')
    primal = min((r for r, t in zip(K, tag) if t), key=norm)
    KF = flint.fmpq_mat(K)
    D = (KF * KF.transpose()).inv() * KF
    dd = [
        [F(int(D[i, j].numerator), int(D[i, j].denominator)) for j in range(D.ncols())]
        for i in range(b)
    ]
    den = math.lcm(*(x.denominator for row in dd for x in row))
    dint = [[int(x * den) for x in row] for row in dd]
    B = [
        [int(x) for x in row]
        for row in flint.fmpz_mat([[2 * x for x in row] for row in dint]).lll().tolist()
    ]
    target = [sum(tag[i] * dint[i][k] for i in range(b)) for k in range(2 * n + 1)]
    rem = babai(B, target)
    y = [F(x, 2 * den) for x in rem]
    require(any(y), 'Nonzero twisted-dual witness')
    for r, t in zip(K, tag):
        pairing = 2 * dot(r, y)
        require(
            pairing.denominator == 1 and int(pairing) % 2 == t,
            'Every basis pairing proves membership in the exact dual coset',
        )
    lower = 1 / (2 * sum(map(abs, y)))
    require(norm(primal) >= lower, 'Primal and dual bounds are consistent')
    return norm(primal), lower
