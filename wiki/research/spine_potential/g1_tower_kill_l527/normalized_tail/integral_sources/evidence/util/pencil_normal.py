"""A paid integral source-annihilating normal form at the actual control.

This constructs the right basis change and its inverse. It does not infer a
cofinal norm bound from the local modules or from rational canonical form.
"""

from checks import require
import json
from fractions import Fraction as F
from math import comb, gcd, lcm, log2
from pathlib import Path
from flint import fmpz_mat, fmpq_mat


def ck(ok, msg):
    require(ok, msg)


def v2(n):
    n = abs(int(n))
    return (n & -n).bit_length() - 1


def actual(seed, count):
    depths, gaps, banks = ([], [], [])
    x = seed
    for _ in range(count):
        start = x
        d = g = 0
        while x % 2:
            x = (3 * x + 1) // 2
            d += 1
        while not x % 2:
            x //= 2
            g += 1
        depths.append(d)
        gaps.append(g)
        banks.append((start + 1) // 2**d)
    return (depths, gaps, banks)


def rows(matrix):
    return [
        [int(matrix[i, j]) for j in range(matrix.ncols())]
        for i in range(matrix.nrows())
    ]


def rnorm(matrix):
    return max(
        (
            sum((abs(int(matrix[i, j])) for j in range(matrix.ncols())))
            for i in range(matrix.nrows())
        )
    )


def run():
    n, m, seed = (6, 18, 837799)
    last = 3 + n - 1 + 3 * (m - 1)
    dd, gg, mm = actual(seed, last + 2)
    M = mm[0]
    aa = [F(-(3 ** dd[0]))]
    bb = [F(-(2 ** gg[0] - 1))]
    G = gg[0]
    for j in range(1, last + 1):
        ratio = F(3, 2) ** dd[j]
        aa.append(ratio * aa[-1])
        bb.append(ratio * bb[-1] - (2 ** gg[j] - 1) * 2**G)
        G += gg[j]
        ck(
            aa[-1] * M + bb[-1] == -(2 ** (G + dd[j + 1])) * mm[j + 1],
            'one original bank',
        )
    source = []
    for i in range(n):
        row = [
            aa[3 + i + 3 * k] / aa[i + 3 * k] * bb[i + 3 * k] - bb[3 + i + 3 * k]
            for k in range(m)
        ]
        den = lcm(*(x.denominator for x in row))
        z = [int(x * den) for x in row]
        g = gcd(*z)
        source.append([x // g for x in z])
    S = fmpz_mat(source)
    H, U = S.transpose().hnf(transform=True)
    ck(U * S.transpose() == H and abs(int(U.det())) == 1, 'exact source normal form')
    zero = [i for i in range(m) if not any((H[i, j] for j in range(n)))]
    K = fmpz_mat([[U[i, j] for j in range(m)] for i in zero])
    Kred, R = K.lll(transform=True)
    ck(Kred == R * K and abs(int(R.det())) == 1, 'kernel basis reduction')
    P = rows(U)
    for i, row in zip(zero, rows(Kred)):
        P[i] = row
    P = fmpz_mat(P)
    C = P.transpose()
    Cqi = fmpq_mat(C).inv()
    ck(all((x.denominator == 1 for x in Cqi)), 'inverse remains integral')
    Ci = fmpz_mat([[int(Cqi[i, j]) for j in range(m)] for i in range(m)])
    ck(
        C * Ci == fmpz_mat([[int(i == j) for j in range(m)] for i in range(m)]),
        'both changes retained',
    )
    SC = S * C
    ck(
        all((SC[i, j] == 0 for i in range(n) for j in zero)),
        'literal source zero block',
    )
    rawa = [[aa[3 + i + 3 * k] for k in range(m)] for i in range(n)]
    rawb = [[bb[3 + i + 3 * k] for k in range(m)] for i in range(n)]
    den = lcm(*(x.denominator for row in rawa + rawb for x in row))
    A = fmpz_mat([[int(x * den) for x in row] for row in rawa])
    B = fmpz_mat([[int(x * den) for x in row] for row in rawb])
    An, Bn = (A * C, B * C)
    ck(An * Ci == A and Bn * Ci == B, 'paid pencil and its inverse')
    ck(
        all(
            (
                An[i, j] == (A * Kred.transpose())[i, k]
                and Bn[i, j] == (B * Kred.transpose())[i, k]
                for i in range(n)
                for k, j in enumerate(zero)
            )
        ),
        'same actual annihilating pencil',
    )
    old = rnorm(A) + rnorm(B)
    new = rnorm(An) + rnorm(Bn)
    ck(
        new <= old * rnorm(C) and old <= new * rnorm(Ci),
        'two coefficient operator norm bounds',
    )
    path = Path(__file__).resolve().parents[1] / 'assets/pencil_image_basis.json'
    basis = fmpz_mat(json.loads(path.read_text()))
    Delta = abs(int(basis.det()))
    E = v2(Delta)
    odd = Delta >> E
    t = odd * ((M - 7) * pow(odd, -1, 2**E) % 2**E)
    if 2 * t > Delta:
        t -= Delta
    ck(t % odd == 0 and (t - M + 7) % 2**E == 0, 'exact local-module translation')
    T = fmpz_mat(
        [
            [comb(i, j) * t ** (i - j) if j <= i else 0 for j in range(n + 1)]
            for i in range(n + 1)
        ]
    )
    Ti = fmpz_mat(
        [
            [comb(i, j) * (-t) ** (i - j) if j <= i else 0 for j in range(n + 1)]
            for i in range(n + 1)
        ]
    )
    ck(
        abs(int(T.det())) == 1
        and T * Ti
        == fmpz_mat([[int(i == j) for j in range(n + 1)] for i in range(n + 1)]),
        'translation and inverse',
    )
    translated = basis * T
    ck(abs(int(translated.det())) == Delta, 'unchanged image index')
    ck(
        bb[0] + aa[0] * t != bb[0],
        'translation changes the actual first-toll initialization',
    )
    new_toll = -(bb[0] + aa[0] * t)
    candidate = int(new_toll + 1)
    admissible_first_gap = candidate > 1 and candidate & candidate - 1 == 0
    out = dict(
        seed=seed,
        bank=M,
        source_rank=n,
        kernel_rank=len(zero),
        denominator_v2=v2(den),
        right_norm_bits=rnorm(C).bit_length(),
        inverse_norm_bits=rnorm(Ci).bit_length(),
        original_pencil_norm_bits=old.bit_length(),
        normal_pencil_norm_bits=new.bit_length(),
        image_index_bits=Delta.bit_length(),
        index_v2=E,
        translation_bits=abs(t).bit_length(),
        translation_norm_bits=rnorm(T).bit_length(),
        translation_inverse_norm_bits=rnorm(Ti).bit_length(),
        translated_first_toll_is_admissible=admissible_first_gap,
        source_matrix=source,
        right_change=rows(C),
        inverse_change=rows(Ci),
        normal_A=rows(An),
        normal_B=rows(Bn),
        zero_columns=zero,
    )
    return out
