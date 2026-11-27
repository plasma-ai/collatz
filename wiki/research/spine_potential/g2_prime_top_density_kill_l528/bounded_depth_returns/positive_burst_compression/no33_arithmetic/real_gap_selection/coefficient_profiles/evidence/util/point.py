"""Rational-point pivots with all Taylor denominators retained."""

import itertools
import math
from flint import fmpz_poly as P, fmpz_mat
from core import require, degree, height, mono, evaluate, E_V, bareiss_det

L = P([-8, 9])
ZERO = P([])
ONE = P([1])


def order_L(p):
    if not p:
        return None
    v = 0
    while True:
        q, r = divmod(p, L)
        if r:
            return v
        p = q
        v += 1


def gaussian(n):
    rows = [ONE]
    for s in range(1, n + 1):
        rows = [
            (rows[j] if j < len(rows) else ZERO)
            + (mono(s - j) * rows[j - 1] if j else ZERO)
            for j in range(s + 1)
        ]
    return rows


def base(n, j):
    row = [ZERO] * (2 * n + 1)
    for m, g in enumerate(gaussian(n)):
        row[j + m] = (-1) ** m * mono(j * (n - m)) * g
    return row


def depth(n, j):
    row = [ZERO] * (2 * n)
    for m, g in enumerate(gaussian(n + 1)):
        row[j + m] = (-1) ** m * mono((j + 1) * (n + 1 - m)) * g
    return row


def taylor_integer(p, h, m):
    """Exactly 9^m times Taylor_h(p) at q=8/9, expanded in Y."""
    out = ZERO
    for k in range(p.degree() + 1):
        for j in range(min(h, k) + 1):
            out += int(p[k]) * math.comb(k, j) * 8 ** (k - j) * 9 ** (m - k) * L**j
    return out


def recover(rows):
    r = len(rows)
    D = max(map(degree, rows))
    m = (r - 1) * D
    best = None
    defect = r - fmpz_mat([evaluate(R) for R in rows]).rank()
    for S in itertools.combinations(range(len(rows[0])), r):
        B = [[R[j] for j in S] for R in rows]
        p = bareiss_det(B)
        h = order_L(p)
        if h is not None and (best is None or h < best[0]):
            best = (h, B, p, S)
        if h == defect:
            break
    require(best, "best")
    h, B, p, S = best
    A = [
        [
            (-1) ** (i + j)
            * bareiss_det(
                [[B[a][b] for b in range(r) if b != i] for a in range(r) if a != j]
            )
            for j in range(r)
        ]
        for i in range(r)
    ]
    out = []
    for aa in A:
        ta = [taylor_integer(a, h, m) for a in aa]
        rr = []
        for k in range(len(rows[0])):
            v = sum((a * R[k] for a, R in zip(ta, rows)), ZERO)
            q, rem = divmod(v, L**h)
            require(not rem, "not rem")
            rr.append(q)
        require(degree(rr) <= D, "degree(rr) <= D")
        out.append(rr)
    require(
        fmpz_mat([evaluate(R) for R in out]).rank() == r,
        "fmpz_mat([evaluate(R) for R in out]).rank() == r",
    )
    Hp = math.factorial(r) * (D + 1) ** (r - 1) * math.prod((height(R) for R in rows))
    require(9**h <= Hp, "9 ** h <= Hp")
    bound = 9**m * Hp * (m + 1) * (h + 1) * max(1, 2 * m) ** h
    require(max(map(height, out)) <= bound, "max(map(height, out)) <= bound")
    return (
        out,
        dict(
            r=r,
            D=D,
            m=m,
            h=h,
            input_bits=[math.log2(height(R)) for R in rows],
            output_bits=[math.log2(height(R)) for R in out],
            bound_bits=math.log2(bound),
        ),
    )


def price(n, rows):
    vals = [evaluate(R) for R in rows]
    E, V = E_V(n)
    H = max((abs(x) for R in vals for x in R))
    s = math.floor(V - E * math.log2(3) - math.log2(5) - math.log2(H))
    require(
        2**s * 5 * H * 3**E < 2**V if s >= 0 else 5 * H * 3**E < 2 ** (V - s),
        "2 ** s * 5 * H * 3 ** E < 2 ** V if s >= 0 else 5 * H * 3 ** E < 2 ** (V - s)",
    )
    return s
