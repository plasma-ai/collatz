"""Recheck finite affine proof certificates uniformly on their CRT cylinders.

The certificate data contains inputs (guards and edge paths), not cached
success output.  Check all binary and ternary guards and the final price
inequality with exact rational arithmetic, independently of the search.
"""

from fractions import Fraction as Q
from pathlib import Path

HERE = Path(__file__).resolve().parent


def order(q, p):
    q = Q(q)
    if q == 0:
        return None
    n, d = (abs(q.numerator), q.denominator)
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    while d % p == 0:
        d //= p
        e -= 1
    return e


def bound(a, b, r, K):
    c = order(a * r - b, 3)
    e = K + order(a, 3)
    return (e if c is None else min(c, e), c is not None and c < e)


def verify(row):
    r, K, M = (row["r"], row["K"], row["minM"])
    if not (K >= 2 and r % 9 == 2 and (M >= 1)):
        raise RuntimeError("K >= 2 and r % 9 == 2 and (M >= 1)")
    a = b = Q(1)
    D = 2
    peak = Q(1)
    for i, (kind, h, claimed) in enumerate(row["path"]):
        if not (order(b, 2) == 0 and M + order(a, 2) >= 1):
            raise RuntimeError("order(b, 2) == 0 and M + order(a, 2) >= 1")
        if not bound(a, b, r, K) == (0, True):
            raise RuntimeError("bound(a, b, r, K) == (0, True)")
        if kind == "I":
            if not 0 <= h <= D:
                raise RuntimeError("0 <= h <= D")
            f = 2 ** (D - h + 1) * 3**h
            a, b = (f * a, f * b + 1)
            base = 0
        else:
            if not kind == "F":
                raise RuntimeError("kind == 'F'")
            a, b = (3**D * a, 3**D * b - 1)
            if not (b > 0 and order(b, 2) == h + 1):
                raise RuntimeError("b > 0 and order(b, 2) == h + 1")
            if not M + order(a, 2) > h + 1:
                raise RuntimeError("M + order(a, 2) > h + 1")
            a, b = (a / 2 ** (h + 1), b / 2 ** (h + 1))
            base = h
        v, exact = bound(a, b, r, K)
        if claimed >= 0:
            if not (exact and v == claimed):
                raise RuntimeError("exact and v == claimed")
        else:
            if not i == len(row["path"]) - 1:
                raise RuntimeError("i == len(row['path']) - 1")
            if not v >= -claimed - 1:
                raise RuntimeError("v >= -claimed - 1")
            v = -claimed - 1
        if not v >= 0:
            raise RuntimeError("v >= 0")
        a, b = (a / 3**v, b / 3**v)
        D = base + v
        peak = max(peak, a)
    if not (0 < a < 1 and b > 0):
        raise RuntimeError("0 < a < 1 and b > 0")
    if not (1 - a) * 2**M > 1 - b:
        raise RuntimeError("(1 - a) * 2 ** M > 1 - b")
    return {
        "r": r,
        "K": K,
        "minM": M,
        "leading": str(a),
        "offset": str(b),
        "peak": str(peak),
    }
