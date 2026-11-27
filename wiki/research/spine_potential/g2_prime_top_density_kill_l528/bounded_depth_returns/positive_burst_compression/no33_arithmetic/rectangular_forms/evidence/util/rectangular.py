"""Exact rectangular local forms, saturated integer kernels, and paid values.

Exploratory author computation; every retained vector is checked in the
original rational vanishing system. No LLL output is a theorem about limits.
"""

from math import gcd
import random
from flint import fmpz_mat, ctx
from gmpy2 import mpz, gcd as big_gcd
from checks import require

ctx.threads = 1


def v2(x):
    x = abs(x)
    return None if not x else int((x & -x).bit_length() - 1)


def vp(x, p):
    if not x:
        return None
    x = abs(x)
    n = 0
    while x % p == 0:
        x //= p
        n += 1
    return n


def primitive(row):
    g = 0
    for x in row:
        g = gcd(g, int(x))
    return [int(x) // g for x in row]


def dominance_half(M, r, p=3):
    """Exact real cone: the first nonzero coefficient dominates the rest."""
    nonzero = [k for k, x in enumerate(r) if x]
    if not nonzero:
        return False
    h, d = (nonzero[0], nonzero[-1])
    a = mpz(1) << 3 * M + 7
    b = mpz(p) ** (2 * M + 5)
    lhs = sum((abs(mpz(r[k])) * a ** (k - h) * b ** (d - k) for k in nonzero if k > h))
    return bool(2 * lhs <= abs(mpz(r[h])) * b ** (d - h))


def cumulative(bits):
    c = [0]
    for b in bits:
        c.append(c[-1] + b)
    return c


def matrix(bits, M, degree, orders, p=3):
    C = cumulative(bits)
    rows = []
    for i in orders:
        exps = [
            -k * i + k * (k + 1) // 2 + C[M + i - k] - C[M + i]
            for k in range(degree + 1)
        ]
        low, high = (min(exps), max(exps))
        row = [2 ** (3 * (e - low)) * p ** (2 * (high - e)) for e in exps]
        rows.append(primitive(row))
    return fmpz_mat(rows)


def kernel_basis(A):
    H, U = A.transpose().hnf(transform=True)
    require(H == U * A.transpose(), 'Exact arithmetic obligation failed')
    rank = sum((any((H[i, j] for j in range(H.ncols()))) for i in range(H.nrows())))
    rows = [[U[i, j] for j in range(U.ncols())] for i in range(rank, U.nrows())]
    K = fmpz_mat(rows)
    require(
        A * K.transpose() == fmpz_mat(A.nrows(), K.nrows()),
        'Exact arithmetic obligation failed',
    )
    return (K.lll(), rank)


def square_vector(bits, M, n, p=3):
    A = matrix(bits, M, n, range(1, n + 1), p)
    K, rank = kernel_basis(A)
    if K.nrows() != 1:
        return None
    return primitive([K[0, k] for k in range(n + 1)])


def evaluate(bits, M, r, p=3, include_pair=False):
    """Full primitive A/B = P(z)/Q(z), and certified infinite error value."""
    d = len(r) - 1
    C = cumulative(bits)
    nonzero = [k for k, x in enumerate(r) if x]
    if not nonzero:
        return {'zero_vector': True}
    E = lambda j: j * (j - 1) + 2 * C[j] + 5 * j
    D = lambda j: 3 * j * (j - 1) // 2 + 3 * C[j] + 7 * j
    hs = [k * (2 * M + 5) for k in range(d + 1)]
    gs = [k * (3 * M + 7) for k in range(d + 1)]
    outer = max((max(hs[k], hs[k] + E(M - k)) for k in nonzero))
    end = min(len(C) - 1, M + 3 * d + 40)
    nums = {0: mpz(1)}
    partial, prev = (mpz(1), 0)
    for j in range(1, end + 1):
        ex = E(j)
        partial = partial * mpz(p) ** (ex - prev) + (mpz(1) << D(j))
        prev = ex
        if M - d <= j <= M or j == end:
            nums[j] = partial
    A = sum(
        (
            mpz(r[k])
            * (mpz(1) << gs[k])
            * nums[M - k]
            * mpz(p) ** (outer - hs[k] - E(M - k))
            for k in nonzero
        )
    )
    B = sum(
        (mpz(r[k]) * (mpz(1) << gs[k]) * mpz(p) ** (outer - hs[k]) for k in nonzero)
    )
    common = big_gcd(A, B)
    if not common:
        return {'evaluation_zero': True}
    A, B = (A // common, B // common)
    if B < 0:
        A, B = (-A, -B)
    V = v2(B * nums[end] - A * mpz(p) ** E(end))
    tail = v2(B) + D(end + 1) if B else None
    certified = V is not None and (not B or V < tail)
    H = int(max(abs(A), abs(B)).bit_length())
    positive_source_root = bool(
        B and A % B == 0 and (A // B >= 129) and ((A // B - 1) % 128 == 0)
    )
    result = {
        'height_bits': H,
        'valuation': V if certified else None,
        'value_certified': certified,
        'gain_lower': V - H if certified else None,
        'R_height_bits': max((abs(x) for x in r)).bit_length(),
        'R0_bits': abs(r[0]).bit_length(),
        'R0_v2': v2(r[0]),
        'Rd_v2': v2(r[-1]),
        'first_nonzero_k': nonzero[0],
        'last_nonzero_k': nonzero[-1],
        'gcd_bits': int(common.bit_length()),
        'gcd_v2': v2(common),
        'outer_E': outer,
        'root_positive_source': positive_source_root,
        'ratio_between_1_and_3': bool(B and B < A < 3 * B),
        'A_bits': int(abs(A).bit_length()),
        'B_bits': int(abs(B).bit_length()),
        'end': end,
        'tail_lower': tail,
        'r': r,
    }
    if include_pair:
        result['_pair'] = (A, B)
    return result


def word(name, N, M):
    if name == 'ramp':
        return [0] * N
    if name == 'center':
        return [int(j == M) for j in range(N)]
    if name == 'edge':
        return [int(j == M - 7) for j in range(N)]
    if name == 'period2':
        return [j % 2 for j in range(N)]
    if name == 'thue_morse':
        return [j.bit_count() % 2 for j in range(N)]
    if name == 'random':
        rng = random.Random(4465)
        return [rng.randrange(2) for j in range(N)]
    raise ValueError(name)
