"""Exact native orbit and complete-word helpers for structured payment evidence."""

from fractions import Fraction as F

def check(ok, message):
    if not ok:
        raise RuntimeError(message)


def orbit(p, mult=3, sign=1, cap=10000, stop_descent=True):
    n, A, C, base = p, 0, 0, 1
    rows = [(0, n, A, C, base, 0)]
    seen = {n}
    for t in range(1, cap + 1):
        raw = mult * n + sign
        a = (raw & -raw).bit_length() - 1
        C = mult * C + (1 << A)
        A += a
        base *= mult
        n = raw >> a
        check((1 << A) * n == base * p + sign * C, "affine identity")
        rows.append((t, n, A, C, base, a))
        if stop_descent and n < p:
            return rows
        if stop_descent and n in seen:
            return rows
        seen.add(n)
    return rows


def word_source(word):
    A, C, base = 0, 0, 1
    for a in word:
        C = 3 * C + (1 << A)
        A += a
        base *= 3
    mod = 1 << (A + 1)
    # Exact valuations require an odd terminal point, not just divisibility.
    p = (((1 << A) - C) * pow(base, -1, mod)) % mod
    check(p > 0 and p % 2 == 1, "positive odd source")
    return p, A, C, base
