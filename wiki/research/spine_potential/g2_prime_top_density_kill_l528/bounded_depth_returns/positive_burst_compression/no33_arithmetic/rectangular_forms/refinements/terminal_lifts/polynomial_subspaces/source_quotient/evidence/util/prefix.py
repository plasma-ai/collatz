"""Exact transport of the source image under changes of early bits."""

import math

import flint
from common import data, pair_columns, require, rows_int, setup, v
from quotient import actual_minimum, reduce2, sat_kernel


def trunc(word, L):
    c = 0
    value = flint.fmpq(0)
    q = flint.fmpq(8, 9)
    z = flint.fmpq(128, 243)
    for j in range(L + 1):
        value += q ** (j * (j - 1) // 2 + c) * z**j
        c += word[j]
    return value


def prepare(n):
    word = data("tm", n)
    M, C, u, _ = setup(word, n)
    cols = list(range(2 * n + 1))
    L = M - 2 * n
    R = rows_int(n, u, cols, range(1, n + 1))
    R = [[x // math.gcd(*r) for x in r] for r in R]
    K = flint.fmpz_mat(sat_kernel(R))
    G = K * K.transpose()
    Am, Bm, E = pair_columns(word, n, cols)
    P = K * flint.fmpz_mat([[a, b] for a, b in zip(Am, Bm)])
    beta = min((v(P[i, 1], 3) for i in range(P.nrows()) if P[i, 1]))
    H0 = P.hnf()
    H = flint.fmpz_mat([[H0[i, j] for j in range(2)] for i in range(2)])
    S = (
        flint.fmpq_mat(P.transpose()) * flint.fmpq_mat(G).inv() * flint.fmpq_mat(P)
    ).inv()
    return dict(n=n, word=word, L=L, K=K, P=P, H=H, S=S, F=trunc(word, L), beta=beta)


def evaluate(obj, word, verify=False):
    delta = trunc(word, obj["L"]) - obj["F"]
    C = flint.fmpq_mat([[1, 0], [delta, 1]])
    HH = flint.fmpq_mat(obj["H"]) * C
    require(all((x.q == 1 for x in HH)), "all((x.q == 1 for x in HH))")
    H = flint.fmpz_mat([[int(HH[i, j].p) for j in range(2)] for i in range(2)]).hnf()
    Cinv = flint.fmpq_mat([[1, 0], [-delta, 1]])
    S = Cinv * obj["S"] * Cinv.transpose()
    alpha = v(H[0, 0], 3)
    beta = obj["beta"]
    T = max(0, beta - alpha)
    Hbad = flint.fmpz_mat(
        [[3**T * H[0, j] for j in range(2)], [H[1, j] for j in range(2)]]
    )
    a, Hred, _ = reduce2(Hbad, S)
    l = v(H[1, 1], 3) - beta
    require(T > l >= 0, "T > l >= 0")
    require(l == 0 or v(H[0, 1], 3) == beta, "l == 0 or v(H[0, 1], 3) == beta")
    Hstrict = flint.fmpz_mat(
        [[3 ** (T + l) * H[0, j] for j in range(2)], [H[1, j] for j in range(2)]]
    )
    aplus, Hplus, _ = reduce2(Hstrict, S)
    exact, Hactual, index, meta = actual_minimum(H, S)
    require(meta["ell"] == l, "meta['ell'] == l")
    Rbound = 9 ** (obj["n"] ** 2 + 1) * 2 ** (16 * obj["n"] ** 2)
    if verify:
        Am, Bm, E = pair_columns(word, obj["n"], list(range(2 * obj["n"] + 1)))
        direct = obj["K"] * flint.fmpz_mat([[a, b] for a, b in zip(Am, Bm)])
        require(
            flint.fmpq_mat(direct) == flint.fmpq_mat(obj["P"]) * C,
            "flint.fmpq_mat(direct) == flint.fmpq_mat(obj['P']) * C",
        )
        require(
            all(
                (
                    not x
                    for x in obj["K"]
                    * flint.fmpz_mat(
                        rows_int(
                            obj["n"],
                            setup(word, obj["n"])[2],
                            list(range(2 * obj["n"] + 1)),
                            range(1, obj["n"] + 1),
                        )
                    ).transpose()
                )
            ),
            "all((not x for x in obj['K'] * flint.fmpz_mat(rows_int(obj['n'], setup(word, obj['n'])[2], list(range(2 * obj['n'] + 1)), range(1, obj['n'] + 1))).transpose()))",
        )
    return dict(
        alpha=alpha,
        beta=beta,
        T=T,
        l=l,
        lower=(int(a.p).bit_length() - int(a.q).bit_length() - 1) / 2,
        refined_lower=(int(aplus.p).bit_length() - int(aplus.q).bit_length() - 1) / 2,
        actual_lower=(int(exact.p).bit_length() - int(exact.q).bit_length() - 1) / 2,
        actual_index=index,
        passes=bool(a > (2 * obj["n"] + 1) * Rbound**2),
        refined_passes=bool(aplus > (2 * obj["n"] + 1) * Rbound**2),
        actual_passes=bool(exact > (2 * obj["n"] + 1) * Rbound**2),
        ratio_v3=None
        if not Hplus[0, 0] or not Hplus[0, 1]
        else v(Hplus[0, 0], 3) - v(Hplus[0, 1], 3),
    )
