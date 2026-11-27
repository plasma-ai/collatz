"""Exact shared arithmetic; inputs resolve only within the corpus."""

from __future__ import annotations
import json
import math
import random
from fractions import Fraction as F
from pathlib import Path
from flint import fmpz_mat, fmpz_poly as P, fmpq_mat

BASE = Path(__file__).resolve().parents[3]
ASSETS = BASE / "ghost_recovery/evidence/assets"
ZERO, ONE = P([]), P([1])


def require(condition, message):
    if not condition:
        raise ValueError(message)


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


def evaluate(row):
    d = degree(row)
    return [
        sum((int(p[a]) * 8**a * 9 ** (d - a) for a in range(p.degree() + 1)))
        for p in row
    ]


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
        "a.denominator == 1 and b.denominator == 1",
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


def bareiss_det(A):
    A = [row[:] for row in A]
    m = len(A)
    sign, prev = (1, ONE)
    for c in range(m - 1):
        if A[c][c] == 0:
            piv = next((r for r in range(c + 1, m) if A[r][c] != 0), None)
            if piv is None:
                return ZERO
            A[c], A[piv] = (A[piv], A[c])
            sign = -sign
        for r in range(c + 1, m):
            for k in range(c + 1, m):
                num = A[r][k] * A[c][c] - A[r][c] * A[c][k]
                q, rem = divmod(num, prev)
                require(rem == 0, "rem == 0")
                A[r][k] = q
        prev = A[c][c]
    return A[m - 1][m - 1] * sign


def height(row):
    return max((abs(int(p[a])) for p in row for a in range(p.degree() + 1)), default=0)


def degree(row):
    return max((p.degree() for p in row))


def boundary(n, ph, R):
    f = ZERO
    for k in range(1, 2 * n + 1):
        if R[k] != 0:
            f += R[k] * mono(ph[n + 1 - k])
    return (R[0], f)


def delta(n, ph, R, U):
    r0, fr = boundary(n, ph, R)
    u0, fu = boundary(n, ph, U)
    return r0 * fu - u0 * fr


def ordY(p):
    for a in range(p.degree() + 1):
        if p[a] != 0:
            return (a, int(p[a]))
    return (None, 0)


def words(n, name, seed=0):
    L = 9 * n + 2
    if name == "zero":
        return [0] * L
    if name == "tm":
        return tm_bits(n)
    if name == "center":
        return center_bits(n)
    if name == "alt":
        return [j % 2 for j in range(L)]
    if name == "ones":
        return [1] * L
    if name.startswith("rand"):
        rng = random.Random(1000 * seed + n)
        return [rng.randrange(2) for _ in range(L)]
    raise ValueError(name)
