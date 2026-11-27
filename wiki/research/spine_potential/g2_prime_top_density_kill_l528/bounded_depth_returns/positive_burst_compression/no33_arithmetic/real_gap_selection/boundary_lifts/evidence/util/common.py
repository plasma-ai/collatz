"""Exact arithmetic for the integral boundary-lift certificates."""

from __future__ import annotations
import json
import math
from fractions import Fraction as F
from pathlib import Path
from flint import fmpz_mat, fmpz_poly as P, fmpq_mat

ROOT = next(
    p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').is_file()
)
BASE = Path(__file__).resolve().parents[3]
ASSETS = BASE / 'ghost_recovery/evidence/assets'


def require(condition, message):
    """Fail a mathematical obligation even under python -O."""
    if not condition:
        raise ValueError(message)


ZERO, ONE = (P([]), P([1]))
LOG9 = math.log2(9)


def E_V(n):
    return (68 * n * n + 46 * n, 120 * n * n + 75 * n + 7)


def margin_bits(n):
    e, v = E_V(n)
    return v - e * math.log2(3) - math.log2(5)


def phi_bits(n, bits):
    """Phi(h)=binom(h,2)+C_(M+h)-C_M from the whole prefix bits (index 0..)."""
    m = 8 * n
    pre = [0]
    for b in bits:
        pre.append(pre[-1] + b)
    return {h: h * (h - 1) // 2 + pre[m + h] - pre[m] for h in range(1 - 3 * n, n + 2)}


def center_bits(n):
    return [int(j == 8 * n) for j in range(9 * n + 2)]


def tm_bits(n):
    return [j.bit_count() % 2 for j in range(9 * n + 2)]


def mono(e):
    return P([0] * e + [1])


def degree(row):
    return max((p.degree() for p in row))


def evaluate(row):
    d = degree(row)
    return [
        sum((int(p[a]) * 8**a * 9 ** (d - a) for a in range(p.degree() + 1)))
        for p in row
    ]


def surplus_of(n, r):
    h = max((abs(int(a)) for a in r))
    return margin_bits(n) - math.log2(h)


def poly_kernel_ok(n, ph, row, rows_range=None):
    rr = rows_range or range(1, n + 1)
    for i in rr:
        s = ZERO
        for k, p in enumerate(row):
            if p != 0:
                s += mono(ph[i - k]) * p
        if s != 0:
            return False
    return True


def full_pair(n, r, bits):
    """Exact original pair (A,B) from the whole prefix, nothing removed."""
    q, z, m = (F(8, 9), F(128, 243), 8 * n)
    e, _ = E_V(n)
    t = q**m * z
    pre = [0]
    for b in bits:
        pre.append(pre[-1] + b)
    sums, total = ([], F(0))
    for j in range(m + 1):
        total += q ** (j * (j - 1) // 2 + pre[j]) * z**j
        sums.append(total)
    a = 3**e * sum((r[k] * t**k * sums[m - k] for k in range(len(r)) if r[k]), F(0))
    b = 3**e * sum((r[k] * t**k for k in range(len(r)) if r[k]), F(0))
    require(
        a.denominator == 1 and b.denominator == 1,
        'a.denominator == 1 and b.denominator == 1',
    )
    return (int(a), int(b))


def rank(vals):
    return fmpz_mat([list(map(int, v)) for v in vals]).rank() if vals else 0


def load(name):
    return json.loads((ASSETS / name).read_text())


def integer_T(n, ph, rows, ncols):
    """Integer-scaled original kernel equations at q=8/9 for the given rows."""
    out = []
    for i in rows:
        ex = [ph[i - k] for k in range(ncols)]
        lo, hi = (min(ex), max(ex))
        out.append([8 ** (x - lo) * 9 ** (hi - x) for x in ex])
    return out


def int_kernel(A, ncols):
    """Saturated integer kernel basis of the integer matrix A (rows), LLL-reduced."""
    M = fmpz_mat(A)
    r = M.rank()
    H, U = M.transpose().hnf(transform=True)
    require(H == U * M.transpose(), 'H == U * M.transpose()')
    rows = fmpz_mat([[int(U[i, j]) for j in range(ncols)] for i in range(r, ncols)])
    require(
        M * rows.transpose() == fmpz_mat(M.nrows(), ncols - r),
        'M * rows.transpose() == fmpz_mat(M.nrows(), ncols - r)',
    )
    rows = rows.lll()
    return [[int(rows[i, j]) for j in range(ncols)] for i in range(rows.nrows())]
