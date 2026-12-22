"""Outward-rounded checks for pure 22-mark policies at header width 132."""

from __future__ import annotations

from decimal import Decimal, localcontext
from fractions import Fraction as F
from functools import cache
from math import isqrt

D = 1 << 320
B = 1 << 80


def ratio(x, y=1):
    return (x * D // y, -((-x) * D // y))


def add(x, y):
    return x[0] + y[0], x[1] + y[1]


def neg(x):
    return -x[1], -x[0]


def mul(x, y):
    p = [a * b for a in x for b in y]
    return min(p) // D, -(-max(p) // D)


def div(x, y):
    if not (y[0] > 0):
        raise ArithmeticError('y[0] > 0')
    return mul(x, (D * D // y[1], -(-D * D // y[0])))


def sqrt(x):
    return isqrt(x[0] * D), isqrt(x[1] * D) + 1


def exp(x):
    # Exact dyadic inputs within 450 decimal digits. Decimal.exp is
    # correctly rounded to nearest. Widen by one decimal step.
    def endpoint(v, upper):
        if not (abs(v) < 4096 * D):
            raise ArithmeticError('abs(v) < 4096*D')
        with localcontext() as c:
            c.prec = 450
            t = Decimal(v) / D
            c.prec = 130
            r = t.exp()
            n, d = (r.next_plus() if upper else r.next_minus()).as_integer_ratio()
            return ratio(n, d)[int(upper)]

    return endpoint(x[0], False), endpoint(x[1], True)


def constants():
    def atan(q):
        s = sum(F((-1) ** j, (2 * j + 1) * q ** (2 * j + 1)) for j in range(100))
        return int(s * D), int(s * D) + 2

    pi = add(mul(ratio(16), atan(5)), mul(ratio(-4), atan(239)))
    l = sum(F(2, (2 * j + 1) * 3 ** (2 * j + 1)) for j in range(110))
    return (int(l * D), int(l * D) + 2), sqrt(mul(ratio(2), pi))


L, ROOT = constants()
HALF = ratio(1, 2)


def normal(x):
    if x[1] < 0:
        return add(ratio(1), neg(normal(neg(x))))
    if x[0] < 0:
        return add(HALF, x)  # the density is below 1
    # Phi(x)-1/2 = phi(x) sum_{j>=0} x^(2j+1)/(2j+1)!!.
    a = mul(x, x)
    p = lo = x[0]
    q = hi = x[1]
    for j in range(1, 4096):
        denom = (2 * j + 1) * D
        if 2 * a[1] <= denom and q <= 100:
            hi += q
            break
        p = p * a[0] // denom
        q = -(-q * a[1] // denom)
        lo += p
        hi += q
    else:
        raise ValueError('normal series did not converge')
    return add(HALF, div(mul(exp(mul(neg(a), HALF)), (lo, hi)), ROOT))


@cache
def V(m):
    # z -> z+1+1/(z-1), rounded up on a 2^-40 grid.
    scale = 1 << 40
    z = 2 * scale
    for _ in range(m // 4):
        z = z + scale - (-scale * scale // (z - scale))
    return ratio(7 * z, 10 * scale)


def cdf(t, v):
    s = sqrt(v)
    u, w = div(t, s), mul(L, s)
    c = mul(HALF, mul(w, w))
    z = mul(L, t)
    plus = mul(exp(add(c, z)), normal(neg(add(w, u))))
    minus = mul(exp(add(c, neg(z))), normal(add(u, neg(w))))
    return add(normal(u), mul(HALF, add(plus, neg(minus))))


@cache
def nodes(m):
    v = V(m)
    points = [(0, 0)]
    for j in range(-150, 80):
        t = ratio(j, 2)
        x = cdf(t, v)
        y = cdf(add(t, ratio(667, 50)), v)  # 14 - .66
        X, Y = -(-x[1] * B // D), y[0] * B // D
        if points[-1][0] < X < B and points[-1][1] <= Y < B:
            points.append((X, Y))
    points.append((B, B))
    return tuple(points)


def validate(row):
    d, h, k, t, n, scale, *weights = row
    if not (h == 132 and 200 <= d - h <= 800 and 2 <= k <= 52):
        raise ArithmeticError('h == 132 and 200 <= d-h <= 800 and 2 <= k <= 52')
    if not (scale == 56 and weights == [0] * 22 + [1 << 56]):
        raise ArithmeticError('scale == 56 and weights == [0]*22+[1 << 56]')
    if not (0 < t < n <= 512 and 100 * t <= 62 * n and 2 * (d - h) * t <= d * n):
        raise ArithmeticError('0 < t < n <= 512 and 100*t <= 62*n and 2*(d-h)*t <= d*n')
    cut = B >> k
    z = nodes(d - h)
    s = n - t
    # For unnormalized abscissa X the target is B^(t/n) X^(s/n).
    for (x, y), (X, Y) in zip(z, z[1:]):
        if X < cut:
            continue
        a = X * y - x * Y
        b = Y - y
        c = X - x

        def test(num, den=1):
            return (a * den + b * num) ** n >= (c**n) * (B * den) ** t * num**s

        if not test(X) or (x < cut and not test(cut)):
            return False
        if max(x, cut) * t * b < s * a < X * t * b and not test(s * a, t * b):
            return False
    return True
