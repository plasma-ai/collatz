"""Exact deciding search for the proposed width schedule, not an asymptotic claim."""

from fractions import Fraction as F
from math import gcd, lcm
import time
from flint import fmpz_mat, fmpq_mat


def native(m, N, a=3):
    X = [m]
    O = [0]
    bs = []
    x = m
    o = 0
    p = 1
    live = 0
    for n in range(1, N + 1):
        e = x % 2
        x = (a * x + 1) // 2 if e else x // 2
        o += e
        p *= a if e else 1
        if p < (1 << n):
            break
        live = n
        if n % 4 == 0:
            bs.append(16 * x - a ** (o - O[-1]) * X[-1])
            X.append(x)
            O.append(o)
    return X, O, bs, live


def energy(X, O, bs, h, K, a=3):
    rows = []
    for i in range(h):
        row = [
            bs[i + j] * a ** (O[i + K + 1] + O[j] - O[i + j + 1]) for j in range(K + 1)
        ]
        g = gcd(*row)
        rows.append([v // g if g else v for v in row])
    z = [F(16 ** (2 * j), (j + 1) ** 2 * a ** (2 * O[j])) for j in range(K + 1)]
    den = lcm(*(t.denominator for t in z))
    zi = [int(t * den) for t in z]

    def gram(rr):
        return (
            fmpz_mat([[v * zi[j] for j, v in enumerate(row)] for row in rr])
            * fmpz_mat(rr).transpose()
        )

    D = int(gram(rows).det())
    if not D:
        ref, r = fmpq_mat(fmpz_mat(rows).transpose()).rref()
        inds = [next(j for j in range(h) if ref[i, j]) for i in range(r)]
        rows = [rows[i] for i in inds]
        D = int(gram(rows).det()) if rows else 1
    C = [X[: K + 1]] + rows
    N = int(gram(C).det())
    return F(den * D, N) if N else None


def run(limit=1 << 16):
    start = time.monotonic()
    best = {}
    count = 0
    false_narrow = None
    false_wide = None
    for m in range(1, limit, 2):
        X, O, b, live = native(m, 96)
        for h in range(1, 9):
            if 12 * h <= live:
                E = energy(X, O, b, h, 2 * h)
                count += 1
                if E is None or E > 1:
                    false_wide = dict(m=m, h=h, K=2 * h, E=str(E))
                    break
                if h not in best or E > F(best[h]['E']):
                    best[h] = dict(m=m, h=h, K=2 * h, E=str(E))
            if false_narrow is None and 4 * (2 * h + 1) <= live:
                E = energy(X, O, b, h, h + 1)
                if E is None or E > 1:
                    false_narrow = dict(m=m, h=h, K=h + 1, E=str(E))
        if false_wide:
            break
    ans = dict(
        source_limit=limit,
        checked_banks=count,
        first_double_width_failure=false_wide,
        first_narrow_failure=false_narrow,
        maxima=list(best.values()),
        elapsed=time.monotonic() - start,
    )
    return ans
