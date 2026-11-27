"""Saturated integral kernels and certified rank-two reductions."""

import json
import math
import random

import flint
from common import require, v


def sat_kernel(rows):
    A = flint.fmpz_mat(rows)
    X, dim = A.nullspace()
    require(dim, "dim")
    B = flint.fmpz_mat([[X[i, j] for i in range(X.nrows())] for j in range(dim)])
    H = B.transpose().hnf()
    H = flint.fmpz_mat([[H[i, j] for j in range(dim)] for i in range(dim)])
    S = flint.fmpq_mat(H).inv().transpose() * flint.fmpq_mat(B)
    Z = []
    for i in range(dim):
        row = []
        for j in range(S.ncols()):
            require(S[i, j].q == 1, "S[i, j].q == 1")
            row.append(int(S[i, j].p))
        Z.append(row)
    L = flint.fmpz_mat(Z).lll()
    return [[int(L[i, j]) for j in range(L.ncols())] for i in range(dim)]


def reduce2(H, S):
    H = flint.fmpz_mat(H)
    T = flint.fmpq_mat(H) * S * flint.fmpq_mat(H.transpose())
    den = math.lcm(*(int(T[i, j].q) for i in range(2) for j in range(2)))
    Gint = flint.fmpz_mat([[int(T[i, j] * den) for j in range(2)] for i in range(2)])
    Greduced, U = Gint.lll(transform=True, rep="gram", gram="exact")
    require(
        U * Gint * U.transpose() == Greduced and abs(U.det()) == 1,
        "U * Gint * U.transpose() == Greduced and abs(U.det()) == 1",
    )
    H = U * H
    T = flint.fmpq_mat(Greduced) / den
    a, b, c = (T[0, 0], T[0, 1], T[1, 1])
    require(a > 0 and a * c > b * b, "a > 0 and a * c > b * b")
    count = 0
    while True:
        if c < a:
            a, c = (c, a)
            H = flint.fmpz_mat(
                [[H[1, j] for j in range(2)], [H[0, j] for j in range(2)]]
            )
        q = b / a
        mu = (2 * int(q.p) + int(q.q)) // (2 * int(q.q))
        if mu == 0:
            require(a <= c and 2 * abs(b) <= a, "a <= c and 2 * abs(b) <= a")
            break
        c = c - 2 * mu * b + mu * mu * a
        b = b - mu * a
        H = flint.fmpz_mat(
            [[H[0, j] for j in range(2)], [H[1, j] - mu * H[0, j] for j in range(2)]]
        )
        count += 1
    check = flint.fmpq_mat(H) * S * flint.fmpq_mat(H.transpose())
    require(
        check == flint.fmpq_mat([[a, b], [b, c]]),
        "check == flint.fmpq_mat([[a, b], [b, c]])",
    )
    return (a, H, count)


def allowed(a, b, p=3):
    return bool(b) and (not a or v(a, p) >= v(b, p))


def actual_minimum(H, S):
    H = flint.fmpz_mat(H)
    require(
        H[1, 0] == 0 and H[0, 0] > 0 and (H[1, 1] > 0),
        "H[1, 0] == 0 and H[0, 0] > 0 and (H[1, 1] > 0)",
    )
    ga = int(H[0, 0])
    gb = math.gcd(int(H[0, 1]), int(H[1, 1]))
    beta = v(gb, 3)
    T = beta - v(ga, 3)
    require(T > 0, "T > 0")
    ell = v(int(H[1, 1]) // gb, 3)
    HH = flint.fmpz_mat(
        [[3 ** (T + ell) * H[0, j] for j in range(2)], [H[1, j] for j in range(2)]]
    )
    a, Hr, _ = reduce2(HH, S)
    Gram = flint.fmpq_mat(Hr) * S * flint.fmpq_mat(Hr.transpose())
    unit = [bool(Hr[i, 1]) and v(Hr[i, 1], 3) == beta + ell for i in range(2)]
    require(any(unit), "any(unit)")
    index = 0 if unit[0] else 1
    require(allowed(Hr[index, 0], Hr[index, 1]), "allowed(Hr[index, 0], Hr[index, 1])")
    return (Gram[index, index], Hr, index, dict(T=T, ell=ell, beta=beta))


def test():
    rng = random.Random(41013)
    count = 0
    second = 0
    for j in range(120):
        T = rng.randrange(1, 4)
        ell = rng.randrange(0, 3)
        b = rng.randrange(1, 30)
        c = 3**ell * rng.choice([1, 2, 4, 5, 7, 8])
        if math.gcd(b, c) > 1:
            continue
        H = flint.fmpz_mat([[1, 3**T * b], [0, 3**T * c]])
        U = flint.fmpz_mat(
            [[rng.randrange(1, 8), rng.randrange(-4, 5)], [0, rng.randrange(1, 8)]]
        )
        S = flint.fmpq_mat(U.transpose() * U)
        minimum, Hr, index, meta = actual_minimum(H, S)
        second += index
        brute = None
        for a in range(-9, 10):
            for b in range(-9, 10):
                aa = a * int(Hr[0, 0]) + b * int(Hr[1, 0])
                bb = a * int(Hr[0, 1]) + b * int(Hr[1, 1])
                if not allowed(aa, bb):
                    continue
                q = S[0, 0] * aa * aa + 2 * S[0, 1] * aa * bb + S[1, 1] * bb * bb
                if brute is None or q < brute:
                    brute = q
        require(brute == minimum, "brute == minimum")
        count += 1
    print(
        json.dumps(
            dict(kind="abstract_actual_minimum", cases=count, second_vector=second)
        ),
        flush=True,
    )
