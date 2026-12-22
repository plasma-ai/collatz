"""Local average over slices, including the maximum of the smoothed input."""

from __future__ import annotations

from fractions import Fraction as F
from functools import cache
from itertools import accumulate
from math import comb
from pathlib import Path

from policies import powers, radii

assets = Path(__file__).resolve().parents[1] / 'assets'


@cache
def gaps():
    return {
        (q, j, h): v
        for q, j, h, v in (
            map(int, t.split()) for t in (assets / 'gaps.txt').read_text().splitlines()
        )
    }


@cache
def table():
    data = [()]
    path = assets / 'headers.txt'
    for line in path.read_text().splitlines():
        q, *widths = map(int, line.split())
        if q != len(data) or q != len(widths):
            raise ValueError('invalid header table')
        data.append(tuple(widths))
    if len(data) != 23:
        raise ValueError('missing headers')
    return tuple(data)


@cache
def binomial(n):
    return tuple(accumulate(comb(n, i) for i in range(n + 1))) + (1 << n,) * 22


@cache
def ordinary(header, m, q):
    """Return the expansion column and the rational factor applied to its weight."""
    r = radii(header)[q]
    j = q - r - 1
    missing = gaps().get((q, j, header))
    p = binomial(m)
    if not missing:
        return p[r : r + m + 1], 1, 1
    if not (j >= 1 and 0 < missing <= 3 ** (r + 2)):
        raise ArithmeticError('j >= 1 and 0 < missing <= 3**(r+2)')
    denominator = p[r] * 3 ** (r + 2)
    numerator = denominator + missing * (p[r + 1] - p[r])
    return p[r + 1 : r + m + 2], denominator, numerator


LAST = {54: 12, 58: 12, 64: 11, 70: 11, 81: 10}


@cache
def minima():
    data = (assets / 'counts.txt').read_text()
    rows = [list(map(int, row.split())) for row in data.splitlines()]
    if not ([row[0] for row in rows] == list(range(1, 113))):
        raise ArithmeticError('[row[0] for row in rows] == list(range(1,113))')
    if not (all(len(row) == 13 for row in rows)):
        raise ArithmeticError('all(len(row)==13 for row in rows)')
    if not (comb(112, 12) < 2**64):
        raise ArithmeticError('comb(112,12) < 2**64')
    return {row[0]: [0] + row[:0:-1] for row in rows}


@cache
def M(m, k):
    """Count representatives of each unit mod 3^(k+1) using k marks."""
    if m < 2 * k:
        return 0
    if k <= 12:
        return minima()[m][k]
    return max(
        M(i, k) + M(m - i, k) + 2 * sum(M(i, j) * M(m - i, k - j) for j in range(1, k))
        for i in range(1, m // 2 + 1)
    )


@cache
def parity(h, j):
    return max(sum(comb(i, j - 1) for i in range(p, h, 2)) for p in (0, 1))


@cache
def peak(m, h, q):
    """A multiple of max f, uniform over all shortened rows."""
    last = LAST[h]
    v = M(m, q)
    for j in range(1, min(last, q - 1) + 1):
        v += F(2 * M(m, q - j) * M(h, j), parity(h, j))
    a = F(3**q, 2**m) * v
    r = radii(h)[q]
    a = max(a, F(binomial(m)[r], 2**m))
    if m > 1:
        a = min(a, peak(m - 1, h, q))
    return a


@cache
def improved(h, m, q):
    f, num, den = ordinary(h, m, q)
    if q == 0 or m > 112 or h > 81:
        return f, num, den
    k = radii(h)[q] + 1
    missing = gaps().get((q, q - k, h), 0)
    a = peak(m, h, q) * (1 - F(missing, 3 ** (k + 1)))
    y = int((1 << m) * a)
    # Raise both ends only on intervals wholly below the new bound.
    w = tuple(y if i < m and f[i + 1] <= y else x for i, x in enumerate(f))
    return w, num, den


SCALE = 56


def validate(values, make_column=improved):
    """Check the policy for p >= 2^-m, returning a failing segment if it fails."""
    duration, header, cap, t, n, scale, *weights = values
    m = duration - header
    if len(weights) != 23:
        raise ValueError('expected 23 weights')
    if not (
        14 < m <= 1024
        and 1 <= cap <= 1000
        and 1 <= t < n <= 512
        and scale == SCALE
        and min(weights) >= 0
        and sum(weights) < 1 << 63
    ):
        raise ValueError('invalid policy fields')
    B = 1 << m
    W = 1 << scale
    P = binomial(m)
    terms = []
    for q, a in enumerate(weights):
        if a:
            f, num, den = make_column(header, m, q)
            terms.append((f, a * num // den))

    cutoff = 1 << max(0, m - cap)
    s = n - t

    # In unnormalized coordinates X=Bp the target is
    # W X (B/max(X, cutoff))^(t/n).  Each Y is a weighted binomial count.
    def endpoint(X, Y):
        return powers(B, t, X * W, n, max(X, cutoff), Y)

    x = P[0]
    y = sum(a * f[0] for f, a in terms)
    if not endpoint(x, y):
        return 0
    for i in range(m):
        X = P[i + 1]
        Y = sum(a * f[i + 1] for f, a in terms)
        # The tangent at the rightmost endpoint of the full power curve.
        if min(n * y - W * (s * x + t * B), n * Y - W * (s * X + t * B)) >= 0:
            x, y = X, Y
            continue
        if not endpoint(X, Y):
            return i
        a, b = X - x, Y - y
        I = a * y - b * x
        if x < cutoff < X:
            if not powers(B, t, a * W * cutoff, n, cutoff, I + b * cutoff):
                return i
        # In the power region the ratio of target to (I+bX)/a has
        # its only possible strict interior maximum at s I/(t b).
        if b > 0 and max(x, cutoff) * t * b < s * I < X * t * b:
            if not powers(B * t * b, t, W * s * a, n, s * I, b * n):
                return i
        x, y = X, Y
    return None
