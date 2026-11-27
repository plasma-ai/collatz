"""Exact source reconstruction and saturated integer kernels; no search code."""
from __future__ import annotations

import json
import math
from fractions import Fraction as Q
from itertools import permutations
from pathlib import Path

from flint import fmpz_mat

from tools import Checker

CHECK = Checker(quiet=True)
RHO = Q(2, 3)


def need(value, message):
    if not CHECK.check(message, bool(value)):
        raise ArithmeticError(message)


def conv(a, b, n):
    out = [0] * n
    for i, x in enumerate(a[:n]):
        if x:
            for j, y in enumerate(b[: n - i]):
                if y:
                    out[i + j] += x * y
    return out


def half_clock(n):
    c = [0] * n
    j = previous = 0
    while (r := j * (j + 3) // 2) < n:
        e = 1 + r // 2
        c[r] = 2**e - 2**previous
        previous = e
        j += 1
    return c


def four_block(n):
    c = [0] * n
    j = 0
    while (r := j * (j + 3) // 2) < n:
        c[r] = 15 * 16**j
        j += 1
    return c


def nonliteral(n):
    y, c = -3, []
    for _ in range(n):
        cc = 1 if y % 2 else 2
        c.append(cc)
        y = 3 * (y - cc) // 2
    return c, 3


def integer_source(start, n):
    need(start > 0, 'positive ordinary source')
    x, odd, even, c = start, 0, 0, [0] * n
    while odd < n:
        if x % 2:
            x = (3 * x + 1) // 2
            odd += 1
        else:
            c[odd] += 2**even
            even += 1
            x //= 2
    return c, start + 1


def wnorm(P):
    return sum(abs(x) * RHO**a for p in P for a, x in enumerate(p))


def lg(x):
    """Display only; every bound is checked as an exact rational comparison."""
    x = Q(x)
    return math.log2(x.numerator) - math.log2(x.denominator) if x else -math.inf


def image(P, m):
    return tuple(sum(x * 2**a * 3 ** (m - 1 - a) for a, x in enumerate(p)) for p in P)


def contact_series(P, fs, n):
    out = conv(P[0], [1], n)
    for j in (1, 2):
        out = [x + y for x, y in zip(out, conv(P[j], fs[j], n))]
    return out


ASSETS = Path(__file__).resolve().parents[1] / 'assets'


def source(name):
    if name == 'half_clock':
        return half_clock(180), None
    if name == 'unit327':
        records = json.loads((ASSETS / 'sources.json').read_text())
        return integer_source(int(records['unit']['exit']), 140)
    if name == 'x27':
        return integer_source(27, 180)
    if name == 'nonliteral3':
        return nonliteral(180)
    if name == 'native_cycle':
        return [2**i for i in range(180)], 3
    if name == 'signed_cycle':
        return [2 ** (i // 2) if i % 2 == 0 else 0 for i in range(180)], -9
    raise ValueError(name)


def I_value(P, C, m):
    return sum(x * (-C) ** j for j, x in enumerate(image(P, m)))


def rank3(rows):
    return fmpz_mat([list(row) for row in rows]).rank() if rows else 0


def trim(p):
    p = list(p)
    while p and not p[-1]:
        p.pop()
    return p


def plus(p, q, a=1, b=1):
    return trim(
        [
            a * (p[k] if k < len(p) else 0) + b * (q[k] if k < len(q) else 0)
            for k in range(max(len(p), len(q)))
        ]
    )


def mul(p, q):
    return trim(conv(p, q, len(p) + len(q))) if p and q else []


def degree(row):
    return max(a + (j > 0) for j, p in enumerate(row) for a, x in enumerate(p) if x)


def determinant(B):
    ans = []
    for p in permutations(range(3)):
        s = -1 if sum(p[i] > p[j] for i in range(3) for j in range(i + 1, 3)) % 2 else 1
        ans = plus(ans, mul(mul(B[0][p[0]], B[1][p[1]]), B[2][p[2]]), b=s)
    return ans


def det_exact(M):
    """Fraction-free determinant, including exact-division checks."""
    a = [[int(M[i, j]) for j in range(M.ncols())] for i in range(M.nrows())]
    n = len(a)
    sign, old = 1, 1
    if not n:
        return 1
    for k in range(n - 1):
        candidates = [i for i in range(k, n) if a[i][k]]
        if not candidates:
            return 0
        p = min(candidates, key=lambda i: abs(a[i][k]).bit_length())
        if p != k:
            a[k], a[p] = a[p], a[k]
            sign = -sign
        pivot = a[k][k]
        for i in range(k + 1, n):
            left = a[i][k]
            for j in range(k + 1, n):
                numerator = pivot * a[i][j] - left * a[k][j]
                value, remainder = divmod(numerator, old)
                need(remainder == 0, 'fraction-free exact division')
                a[i][j] = value
            a[i][k] = 0
        old = pivot
    return sign * a[-1][-1]


def integer_kernel(rows, ncols):
    if not rows:
        return [[int(i == j) for j in range(ncols)] for i in range(ncols)]
    mt = fmpz_mat([[row[j] for row in rows] for j in range(ncols)])
    h, u = mt.hnf(transform=True)
    need(u * mt == h and abs(det_exact(u)) == 1, 'whole integer kernel transform')
    zero = [i for i in range(ncols) if not any(h[i, j] for j in range(h.ncols()))]
    need(len(zero) + h.rank() == ncols, 'whole integer kernel dimension')
    return [[int(u[i, j]) for j in range(ncols)] for i in zero]


def capped_rows(c, D, N):
    fs = {1: c, 2: conv(c, c, len(c))}
    cols = [(j, a) for j in (1, 2) for a in range(D)]
    rows = [[fs[j][ell - a] for j, a in cols] for ell in range(D + 1, N)]
    return cols, rows, fs


def common_positive_sources(images):
    nonzero = next((v for v in images if any(v)), None)
    if nonzero is None:
        return None
    a, b, c = nonzero
    candidates = []
    if c:
        D = b * b - 4 * a * c
        if D >= 0:
            r = math.isqrt(D)
            if r * r == D:
                for num in (b - r, b + r):
                    if num % (2 * c) == 0:
                        candidates.append(num // (2 * c))
    elif b and a % b == 0:
        candidates.append(a // b)
    return sorted(
        {
            C
            for C in candidates
            if C >= 2 and all(a - b * C + c * C * C == 0 for a, b, c in images)
        }
    )
