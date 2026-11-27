"""Exact contact lattices, evaluations and finite reset certificates.

The discovery algorithm supplies bases; completeness is checked separately
by rational rank and integral primitivity. No check depends on assert.
"""

import importlib.util
import math
from fractions import Fraction as F
from pathlib import Path

from flint import fmpz_mat

CHECKER = None
AREA = Path(__file__).resolve().parents[3]
_spec = importlib.util.spec_from_file_location(
    'retained_reset_series',
    AREA / 'L3450_integral_pade_image_escape/evidence/util/series.py',
)
_series = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_series)


def check(condition, label):
    if CHECKER is not None:
        CHECKER.check(label, bool(condition))
    if not condition:
        raise ArithmeticError(label)


def binary(n):
    _series.CHECKER = CHECKER
    return _series.binary_series(n)


def burst(n):
    c = [0] * (n + 1)
    c[0] = 1
    e = j = block = 0
    while e <= n:
        for _ in range(7 * block + block.bit_count() % 2):
            e += 2
            j += 1
            if e > n:
                return c
            c[e] = 2**j
        block += 1
        e += 15 * block + 3
        j += 1
        if e <= n:
            c[e] = 2**j
    return c


def digits(n, a=2, b=3, bank=243):
    u = -bank
    out = []
    for _ in range(n + 1):
        d = u % a
        out.append(d)
        u = b * ((u - d) // a)
    return out


def source(kind, n):
    return binary(n) if kind == 'binary' else burst(n) if kind == 'burst' else digits(n)


def conv(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if y:
                    out[i + j] += x * y
    return out


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def determinant(a, b):
    return a[0] * b[1] - a[1] * b[0]


def v2(z):
    return None if not z else (abs(z) & -abs(z)).bit_length() - 1


def oddpart(z):
    check(z != 0, 'nonzero content')
    return abs(z) >> v2(z)


def weights(D, a=1, b=1):
    w = [2**j * 3 ** (D - j) for j in range(D + 1)]
    return [a * z for z in w] + [b * z for z in w]


def evaluate(row, D, xnum=2, xden=3):
    w = [xnum**j * xden ** (D - j) for j in range(D + 1)]
    return [dot(row[: D + 1], w), dot(row[D + 1 :], w)]


def pair_check(row, c, D, L):
    check(len(row) == 2 * D + 2, 'pair dimension')
    cp = conv(row[D + 1 :], c)
    check(
        cp[: D + 1] == row[: D + 1] and not any(cp[D + 1 : L]), 'all contact equations'
    )


def full_check(rows, c, D, L):
    for row in rows:
        pair_check(row, c, D, L)
    Q = fmpz_mat([r[D + 1 :] for r in rows])
    C = fmpz_mat([[c[k - j] for k in range(D + 1, L)] for j in range(D + 1)])
    check(len(rows) == D + 1 - C.rank(), 'full rational kernel dimension')
    check(Q.rank() == len(rows), 'independent kernel rows')
    H = Q.transpose().hnf()
    square = [r for r in H.tolist() if any(r)]
    check(abs(int(fmpz_mat(square).det())) == 1, 'primitive integer kernel')


def kernel(c, D, L):
    B = fmpz_mat([[int(i == j) for j in range(D + 1)] for i in range(D + 1)])
    for lo in range(D + 1, L, 8):
        C = fmpz_mat(
            [[c[k - j] for k in range(lo, min(L, lo + 8))] for j in range(D + 1)]
        )
        H, U = (B * C).hnf(transform=True)
        UB = U * B
        rows = [
            [int(UB[i, j]) for j in range(D + 1)]
            for i in range(H.nrows())
            if all(H[i, j] == 0 for j in range(H.ncols()))
        ]
        if not rows:
            return []
        B = fmpz_mat(rows).lll()
    rows = []
    for q in B.tolist():
        q = list(map(int, q))
        rows.append(conv(q, c)[: D + 1] + q)
    return [list(map(int, r)) for r in fmpz_mat(rows).lll().tolist()]


def image(rows, D):
    vals = [evaluate(r, D) for r in rows]
    H = fmpz_mat(vals).hnf()
    return [[int(z) for z in r] for r in H.tolist() if any(r)]


def index(rows):
    return abs(determinant(*rows)) if len(rows) == 2 else 0


def defect(row, c, D, L):
    return sum(row[D + 1 + j] * c[L - j] for j in range(D + 1))


def times_factor(row, D):
    out = []
    for p in (row[:D], row[D:]):
        out.extend(
            2 * (p[i] if i < D else 0) - 3 * (p[i - 1] if i else 0)
            for i in range(D + 1)
        )
    return out


def divide_factor(row, D):
    out = []
    for p in (row[: D + 1], row[D + 1 :]):
        q = []
        for j in range(D):
            z = p[j] + (3 * q[-1] if j else 0)
            check(z % 2 == 0, 'integral division by 2-3X')
            q.append(z // 2)
        check(p[D] == -3 * q[-1], 'exact top coefficient in factor division')
        out.extend(q)
    return out


def gauss(rows, metric):
    rows = [r[:] for r in rows]
    while True:
        if metric(rows[1], rows[1]) < metric(rows[0], rows[0]):
            rows.reverse()
        q = round(F(metric(rows[0], rows[1]), metric(rows[0], rows[0])))
        if not q:
            return rows
        rows[1] = [z - q * y for z, y in zip(rows[1], rows[0])]


def bad(row, S=0, T=0, E=0, d=5):
    A, B = row
    C, D = 2**T * A + 3**d * E * B, 3 ** (S + d) * B
    return D != 0 and (-C) % D == 0 and (-C) // D >= 1


def precision(c, rows):
    H = len(c)
    mod = 2**H
    f = sum(z * pow(2, j, mod) * pow(3, -j, mod) for j, z in enumerate(c) if z) % mod
    vals = [v2((A - f * B) % mod) for A, B in rows]
    nonzero = [z for z in vals if z is not None]
    check(bool(nonzero), 'precision resolved below omitted-tail threshold')
    return min(nonzero)


def finite_strip(c, D, L, N):
    x = F(2, 3)
    pw = [x**j for j in range(N + D + 1)]
    tails = [F(0)] * (N + 2)
    for j in range(N, -1, -1):
        tails[j] = tails[j + 1] + c[j] * pw[j]
    return tails[0], sum(pw[j] * tails[L - j] for j in range(D + 1)), sum(pw[: D + 1])


def realize(depths, gaps, expected=None):
    S = T = E = 0
    for d, dn, g in zip(depths, depths[1:], gaps):
        E = 3**d * E + (2**g - 1) * 2**T
        S += d
        T += g + dn
    mod = 2 ** (T + 1)
    M = ((2**T - E) * pow(3, -S, mod)) % mod
    check(M > 0 and M % 2 == 1, 'positive odd finite realizer')
    x = 2 ** depths[0] * M - 1
    m = M
    for d, dn, g in zip(depths, depths[1:], gaps):
        check(x + 1 == 2**d * m and m % 2 == 1, 'exact depth at checkpoint')
        for _ in range(d):
            check(x % 2 == 1, 'odd shortcut step')
            x = (3 * x + 1) // 2
        for _ in range(g):
            check(x % 2 == 0, 'even shortcut step')
            x //= 2
        check(x % 2 == 1, 'exact end of even gap')
        num = 3**d * m + (2**g - 1)
        check(num % 2 ** (g + dn) == 0, 'integral reset')
        m = num // 2 ** (g + dn)
        check(m % 2 == 1 and x + 1 == 2**dn * m, 'reset bank equals shortcut state')
    check(3**S * M + E == 2**T * m, 'complete original-prefix identity')
    result = dict(M=M, x0=2 ** depths[0] * M - 1, S=S, T=T, E=E)
    if expected is not None:
        check(
            all(result[k] == expected[k] for k in result),
            'retained positive realizer and clocks',
        )
    return result


def prefix_series(depths, gaps, N):
    out = [0] * (N + 1)
    e = G = 0
    for dn, g in zip(depths[1:], gaps):
        if e <= N:
            out[e] = (2**g - 1) * 2**G
        G += g
        e += dn
    check(e > N, 'actual prefix determines every retained source coefficient')
    return out
