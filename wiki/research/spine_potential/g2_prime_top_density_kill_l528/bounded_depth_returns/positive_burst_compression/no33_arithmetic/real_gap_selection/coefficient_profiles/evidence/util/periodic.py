"""Integral vector interpolation and all original prefix columns."""

import itertools
import math
from flint import fmpz_poly as P, fmpz_mat
from core import require, mono, degree, height


def shifted(p, e):
    if e >= 0:
        return mono(e) * p
    require(all((p[j] == 0 for j in range(-e))), "all((p[j] == 0 for j in range(-e)))")
    return P(p.coeffs()[-e:])


def prefix_data(bits):
    c = [0]
    for bit in bits:
        c.append(c[-1] + bit)
    return c


def phi(c, M, h):
    return h * (h - 1) // 2 + c[M + h] - c[M]


def root_coefficients(n, p, omit=None):
    a = [P([1])]
    for i in range(1, n + 1):
        if i == omit:
            continue
        b = [P([]) for _ in range(len(a) + 1)]
        for j, v in enumerate(a):
            b[j] += v
            b[j + 1] -= mono(p * i) * v
        a = b
    return a


def construct(n, period, M):
    p = len(period)
    s = sum(period)
    d = p * n
    L = p * (p - 1) // 2 * n * n
    bits = [period[j % p] for j in range(M + n + 2)]
    c = prefix_data(bits)

    def alpha(l, r):
        return ((p * l + r) * (p * l + r + 1) - r * (r + 1)) // 2 - l * s

    out = []
    R = [P([]) for _ in range(d + 1)]
    for l, v in enumerate(root_coefficients(n, p)):
        R[p * l] = shifted(v, L - alpha(l, 0))
    out.append(R)
    for i in range(1, n + 1):
        coeff = root_coefficients(n, p, i)
        for r in range(1, p):
            e = phi(c, M, i - r) - phi(c, M, i)
            R = [P([]) for _ in range(d + 1)]
            for l, v in enumerate(coeff):
                R[p * l] = -shifted(v, L + e - alpha(l, 0))
                R[p * l + r] = shifted(v, L - alpha(l, r))
            out.append(R)
    return (bits, c, out)


def original_columns(n, M, d, bits, base=3):
    """Full A/B columns as integers, via exact prefix numerators; no gcd division."""
    E = M * M + d * d + 6 * M - d
    V = (3 * M * M + 6 * M * n + 17 * M + 14 * n + 14) // 2
    c = prefix_data(bits)
    sums = [1]
    den_exp = [0]
    for j in range(1, M + 1):
        ex = j * (j - 1) + 2 * c[j] + 5 * j
        num = sums[-1] * base ** (ex - den_exp[-1]) + 2 ** (
            3 * (j * (j - 1) // 2 + c[j]) + 7 * j
        )
        sums.append(num)
        den_exp.append(ex)
    A = []
    B = []
    for k in range(d + 1):
        e = E - (2 * M + 5) * k - den_exp[M - k]
        require(e >= 0, "e >= 0")
        A.append(2 ** ((3 * M + 7) * k) * sums[M - k] * base**e)
        B.append(2 ** ((3 * M + 7) * k) * base ** (E - (2 * M + 5) * k))
    return (E, V, A, B)


def run(n, period, Mfactor=18, check_poly=True):
    p = len(period)
    s = sum(period)
    M = Mfactor * n
    d = p * n
    require(d >= n + 2 and M >= d, "d >= n + 2 and M >= d")
    bits, c, rows = construct(n, period, M)
    if check_poly:
        for R in rows:
            for i in range(1, n + 1):
                require(
                    not sum(
                        (mono(phi(c, M, i - k)) * R[k] for k in range(d + 1)), P([])
                    ),
                    "not sum((mono(phi(c, M, i - k)) * R[k] for k in range(d + 1)), P([]))",
                )
    ds = list(map(degree, rows))
    dbound = (
        p * (p - 1) // 2 * n * n
        + (p * n + s) ** 2 // (2 * p * (p + 1))
        + (p - 1) * (p - 2) // 2
    )
    require(max(ds) <= dbound, "max(ds) <= dbound")
    require(
        all((sum((abs(int(v)) for v in f.coeffs())) <= 2**n for R in rows for f in R)),
        "all((sum((abs(int(v)) for v in f.coeffs())) <= 2 ** n for R in rows for f in R))",
    )
    vals = [
        [
            sum((int(f[j]) * 8**j * 9 ** (D - j) for j in range(f.degree() + 1)))
            for f in R
        ]
        for R, D in zip(rows, ds)
    ]
    rank = fmpz_mat(vals).rank()
    require(rank == d + 1 - n == len(rows), "rank == d + 1 - n == len(rows)")
    E, V, A, B = original_columns(n, M, d, bits)
    pairs = [
        [sum((v[k] * col[k] for k in range(d + 1))) for col in (A, B)] for v in vals
    ]
    require(fmpz_mat(pairs).rank() == 2, "fmpz_mat(pairs).rank() == 2")
    H = max((abs(v) for r in vals for v in r))
    margin = math.floor(V - E * math.log2(3) - math.log2(5) - math.log2(H))
    require(
        5 * H * 3**E * 2 ** max(0, margin) < 2 ** (V - min(0, margin)),
        "5 * H * 3 ** E * 2 ** max(0, margin) < 2 ** (V - min(0, margin))",
    )
    ij = next(
        (
            (i, j)
            for i, j in itertools.combinations(range(len(rows)), 2)
            if pairs[i][0] * pairs[j][1] != pairs[j][0] * pairs[i][1]
        )
    )
    H5 = max(
        (
            abs(sum((int(f[j]) * 8**j * 25 ** (D - j) for j in range(f.degree() + 1))))
            for R, D in zip(rows, ds)
            for f in R
        )
    )
    margin5 = math.floor(V - E * math.log2(5) - math.log2(5) - math.log2(H5))
    require(margin5 < 0, "margin5 < 0")
    return dict(
        n=n,
        period=period,
        prefix=bits,
        M=M,
        d=d,
        E=E,
        V=V,
        degree_bound=dbound,
        degrees=ds,
        heights=list(map(height, rows)),
        point_rank=rank,
        original_pair_rank=2,
        independent_pair_indices=ij,
        strict_surplus=margin,
        native_five_strict_surplus=margin5,
    )
