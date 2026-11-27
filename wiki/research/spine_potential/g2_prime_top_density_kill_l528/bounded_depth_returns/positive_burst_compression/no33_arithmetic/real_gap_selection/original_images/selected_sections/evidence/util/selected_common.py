"""Complete profile inputs, exact indices, and native original evaluations."""

from pathlib import Path
from fractions import Fraction as Fr
import sys, math
from flint import fmpz_mat, fmpq_mat, fmpq

HERE = Path(__file__).resolve().parent
ASSETS = HERE.parent / "assets"
PROFILE = HERE.parents[2] / "profile_sections" / "evidence" / "util"
sys.path.insert(0, str(PROFILE))
from weighted_points import point_matrix, digits
from common import bits_for, P, reduce_affine

sys.path.insert(0, str(HERE))


def require(condition, message):
    if not condition:
        raise ValueError(message)


def index_of(A):
    H = A.transpose().hnf()
    ix = [i for i in range(H.nrows()) if any(H[i, j] for j in range(H.ncols()))]
    if len(ix) != A.nrows():
        return 0
    return abs(int(fmpz_mat([[H[i, j] for j in range(H.ncols())] for i in ix]).det()))


def strip23(a):
    a = abs(int(a))
    require(a > 0, "Nonzero full image index")
    while a % 2 == 0:
        a //= 2
    while a % 3 == 0:
        a //= 3
    return a


def prefix(n, mask):
    bits = [0] * (9 * n + 2)
    bits[6 * n + 1 : 9 * n] = [(mask >> j) & 1 for j in range(3 * n - 1)]
    return bits


def full_kernel(A):
    H, U = A.transpose().hnf(transform=True)
    require(
        U * A.transpose() == H and abs(U.det()) == 1,
        "Complete unimodular kernel transform",
    )
    null = [i for i in range(H.nrows()) if not any(H[i, j] for j in range(H.ncols()))]
    return fmpz_mat([[U[i, k] for k in range(A.ncols())] for i in null])


def originals(n, bits, row, base=3):
    h = base * base
    q = Fr(8, h)
    z = Fr(128, base**5)
    M = 8 * n
    E = 68 * n * n + 46 * n
    A, o, s = point_matrix(n, bits, h)
    require(
        A * fmpz_mat([[x] for x in row]) == fmpz_mat(n, 1), "Every evaluated equation"
    )
    C = [0]
    for bit in bits:
        C.append(C[-1] + bit)
    partial = []
    acc = Fr(0)
    for j in range(M + 1):
        acc += q ** (j * (j - 1) // 2 + C[j]) * z**j
        partial.append(acc)
    t = q**M * z
    xs = [Fr(8 ** o[k] * row[k], h ** s[k]) for k in range(2 * n + 1)]
    bb = sum(xs[k] * t**k for k in range(2 * n + 1)) * base**E
    aa = sum(xs[k] * t**k * partial[M - k] for k in range(2 * n + 1)) * base**E
    require(aa.denominator == bb.denominator == 1, "Both complete original integers")
    F = max(Fr(abs(row[k]), h ** (s[k] - o[k])) for k in range(2 * n + 1))
    require(
        max(abs(aa), abs(bb)) <= 5 * F * base**E * q ** (n * n),
        "Fully charged direct native price",
    )
    pol = []
    for k in range(2 * n + 1):
        pp = digits(row[k], s[k] - o[k], h)
        pol.append([0] * o[k] + list(map(int, pp.coeffs())))
    D = max(len(p) - 1 for p in pol)
    rv = [sum(Fr(c) * q**j for j, c in enumerate(p)) * h**D for p in pol]
    require(all(v.denominator == 1 for v in rv), "Entire native homogenizer retained")
    require(
        all(rv[k] * h ** s[k] == 8 ** o[k] * row[k] * h**D for k in range(2 * n + 1)),
        "Complete integral polynomial preimages",
    )
    require(
        all(
            sum(
                rv[k] * q ** ((i - k) * (i - k - 1) // 2 + C[M + i - k] - C[M])
                for k in range(2 * n + 1)
            )
            == 0
            for i in range(1, n + 1)
        ),
        "All lifted evaluated equations",
    )
    return int(aa), int(bb), F, D
