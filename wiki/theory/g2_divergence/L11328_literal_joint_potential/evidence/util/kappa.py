"""Exact all-row quality search; finite failure raises rather than certifying a bound."""

from fractions import Fraction as F
from math import gcd
from literal import need


def v(x, p):
    need(x != 0, 'finite valuation')
    x = abs(x)
    c = 0
    while x % p == 0:
        x //= p
        c += 1
    return c


def history(n, length, p=3):
    x, s, c, out = n, 0, 0, []
    for t in range(length + 1):
        need(p**s * n + c == 2**t * x, 'entire original prefix')
        out.append((t, x, s, c))
        if x % 2:
            c = p * c + 2**t
            x = (p * x + 1) // 2
            s += 1
        else:
            x //= 2
    return out


def quality(n, t, X, s, C, a, b, p=3):
    A, B = a * p**s, a * C + b * 2**t
    g = gcd(A, B)
    A //= g
    B //= g
    E = A * n + B
    if E == 0:
        return None
    return F(2 ** v(E, 2), abs(A) + abs(B)), (A, B)


def gauss(u, w):
    def dot(x, y):
        return x[0] * y[0] + x[1] * y[1]

    if dot(u, u) > dot(w, w):
        u, w = w, u
    while True:
        mu = dot(u, w)
        nu = dot(u, u)
        r = (2 * mu + nu) // (2 * nu)  # round(mu/nu)
        w = (w[0] - r * u[0], w[1] - r * u[1])
        if dot(w, w) >= dot(u, u):
            return u, w
        u, w = w, u


def ceildiv(a, b):
    return -((-a) // b)


def box_points(m, X, B, amax=None):
    amax = B if amax is None else min(amax, B)
    if amax <= 0:
        return []
    if amax * (2 * B // m + 1) <= 4 * B * B // m + 64:
        out = []
        for a in range(1, amax + 1):
            residue = (-a * X) % m
            lo = ceildiv(-B - residue, m)
            hi = (B - residue) // m
            out.extend(
                (a, residue + k * m)
                for k in range(lo, hi + 1)
                if gcd(a, residue + k * m) == 1
            )
        return out
    u, w = gauss((1, -(X % m)), (0, m))
    det = u[0] * w[1] - u[1] * w[0]
    need(abs(det) == m, 'lattice determinant')
    if det < 0:
        w = (-w[0], -w[1])
    # c2=(u0*b-u1*a)/m, a in [1,amax], |b| <= B.
    c2max = (abs(u[0]) * B + abs(u[1]) * amax) // m
    out = []
    for c2 in range(-c2max, c2max + 1):
        low = high = None
        possible = True
        for coef, shift, lo, hi in (
            (u[0], c2 * w[0], 1, amax),
            (u[1], c2 * w[1], -B, B),
        ):
            if coef == 0:
                if not lo <= shift <= hi:
                    possible = False
                    break
                continue
            if coef > 0:
                ll, hh = ceildiv(lo - shift, coef), (hi - shift) // coef
            else:
                ll, hh = ceildiv(hi - shift, coef), (lo - shift) // coef
            low = ll if low is None else max(low, ll)
            high = hh if high is None else min(high, hh)
        if not possible or low > high:
            continue
        candidates = (
            range(low, high + 1) if c2 else (c for c in (-1, 1) if low <= c <= high)
        )
        for c1 in candidates:
            a, b = c1 * u[0] + c2 * w[0], c1 * u[1] + c2 * w[1]
            if gcd(a, b) == 1:
                out.append((a, b))
    return out


def kappa(n, t, X, s, C, eps=F(1), p=3, Bmax=2**40, want=2):
    eps = F(eps)
    need(eps > 0 and X > 0, 'positive exact quality threshold')
    M = F(n) / eps
    Bx = 4
    while Bx <= Bmax:
        good = {}
        top = Bx * (X + 1)
        lo = F(max(X - Bx, 1)) / M  # m >= |Z|/M >= (X-B)/M
        y = 0
        while p**y <= top:
            if y > s:
                break
            x = 0
            m3 = p**y
            # smallest x with 2^x p^y >= lo
            while 2**x * m3 < lo:
                x += 1
            while 2**x * m3 <= top:
                mm = 2**x * m3
                # a good operator found at its own m has |aX+b| <= m*M
                amax = int((mm * M + Bx) / X) + 1
                if amax < 1:
                    x += 1
                    continue
                for a, b in box_points(mm, X, Bx, amax):
                    if gcd(a, b) != 1 or (a, b) in good:
                        continue
                    if a * X + b == 0:
                        continue
                    r = quality(n, t, X, s, C, a, b, p)
                    if r and r[0] >= eps:
                        good[(a, b)] = (max(a, abs(b)), r[0], r[1])
                x += 1
            y += 1
        if len(good) >= want:
            items = sorted(good.items(), key=lambda kv: (kv[1][0], -kv[1][1]))
            return (
                Bx,
                [(ab, pr, float(Q)) for ab, (pr, Q, row) in items[:want]],
                len(good),
            )
        Bx *= 4
    raise ArithmeticError('declared all-row price search exhausted')
