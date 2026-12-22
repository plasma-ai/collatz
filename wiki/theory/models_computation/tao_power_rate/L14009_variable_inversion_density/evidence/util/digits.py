"""Check weighted row policies with a constant lower bound on each profile."""

from __future__ import annotations

from bisect import bisect_left, bisect_right
from fractions import Fraction as F
from functools import cache
from math import ceil

import profiles as p


@cache
def count():
    v = {}
    for line in (p.assets / 'cond.txt').read_text().splitlines():
        m, q, h, x = map(int, line.split())
        v[m, q, h] = x
    if not (len(v) == 5500):
        raise ArithmeticError('len(v)==5500')
    return v


@cache
def conditional_peak(m, h, q):
    z = p.peak(m, h, q)
    if q < 12 or m > 100:
        return z
    a = max(z, F(3**q * count()[m, q, h], 1 << (m + 54)))
    if not (a <= 1):
        raise ArithmeticError('a<=1')
    return min(a, conditional_peak(m - 1, h, q)) if m > 1 else a


@cache
def availability():
    data = {}
    for name in ('smallcov.txt', 'paircoverage.txt'):
        for row in (p.assets / name).read_text().splitlines():
            q, j, h, c, d = map(int, row.split())
            if j >= q:
                continue
            if not (0 < c <= d <= 3**q and j >= 1):
                raise ArithmeticError('0<c<=d<=3**q and j>=1')
            if not (data.setdefault((q, j, h), (c, d)) == (c, d)):
                raise ArithmeticError('data.setdefault((q,j,h),(c,d))==(c,d)')
    return data


@cache
def radii(q, h, cut=65):
    S = 3**q
    r = p.radii(h)[q]
    boxes = [(S, S)]
    for k in range(r + 1, q):
        j = q - k
        c, d = availability().get((q, j, h), (0, 0))
        c, d = min(boxes[-1][0], c), min(boxes[-1][1], d)
        if d * 100 < cut * S:
            break
        boxes.append((c, d))
    # Weights on the two possible output digits. Check the combined
    # distribution of slice quantiles by examining all its atoms.
    left = {x: 2 * x for c, d in boxes for x in (c, d)}
    w = []
    for c, d in reversed(boxes):
        a = min(left[x] // ((c <= x) + (d <= x)) for x in left if x >= c)
        for x in left:
            left[x] -= a * ((c <= x) + (d <= x))
        w.append(a)
    w.reverse()
    if not (sum(w) == S):
        raise ArithmeticError('sum(w)==S')
    for x in left:
        if not (sum(a * ((c <= x) + (d <= x)) for a, (c, d) in zip(w, boxes)) <= 2 * x):
            raise ArithmeticError(
                'sum(a*((c<=x)+(d<=x)) for a,(c,d) in zip(w,boxes))<=2*x'
            )
    while w[0] == 0:
        r += 1
        w.pop(0)
    return r, w


@cache
def profile(m, h, q, cut=None):
    if cut is None:
        cut = 50 if h <= 58 else 65
    S = 3**q
    B = 2**m
    P = p.binomial(m)[: m + 1]
    r, w = radii(q, h, cut)
    peak = int(B * conditional_peak(m, h, q)) if q and m <= 100 and h in p.LAST else 0
    if len(w) == 1:
        return p.binomial(m)[r : r + m + 1], 1, 1, peak
    # X_i is the weighted mean of inverse binomial profiles at P_i,
    # scaled by S. Leave the final value at the exact right endpoint.
    x = [
        sum(a * (P[i - k] if i >= k else F(P[i], P[k])) for k, a in enumerate(w, r))
        for i in range(m)
    ] + [S * B]
    start = max(0, bisect_right(P, peak) - 1)
    H = []
    for t in P:
        z = S * t
        b = bisect_left(x, z)
        if b <= start:
            H.append(F(P[start] * z, x[start]))
        else:
            H.append(P[b - 1] + F((P[b] - P[b - 1]) * (z - x[b - 1]), x[b] - x[b - 1]))
    if not (H[-1] == B):
        raise ArithmeticError('H[-1]==B')
    # Improve the ordinates under the exact constraints. For i>0
    # increasing H[i] only affects output ordinates i+k and can
    # only break the concavity conditions at the adjacent points.
    pairs = [(k, a) for k, a in enumerate(w, r) if a]
    budget = [
        S * P[j]
        - sum(a * (H[j - k] if j >= k else H[0] * F(P[j], P[k])) for k, a in pairs)
        for j in range(m)
    ]
    if not (min(budget) >= 0):
        raise ArithmeticError('min(budget)>=0')
    for i in range(1, m):
        up = H[i - 1] + (P[i] - P[i - 1]) * (
            F(H[i - 1] - H[i - 2], P[i - 1] - P[i - 2]) if i > 1 else H[0]
        )
        hi = H[i + 1] - (P[i + 1] - P[i]) * (
            F(H[i + 2] - H[i + 1], P[i + 2] - P[i + 1]) if i + 2 <= m else 0
        )
        edges = [(i + k, a) for k, a in pairs if i + k < m]
        room = min([up - H[i], hi - H[i]] + [F(budget[j], a) for j, a in edges])
        if not (room >= 0):
            raise ArithmeticError('room>=0')
        bump = int(room)
        H[i] += bump
        for j, a in edges:
            budget[j] -= a * bump
    # Independent exact test of the resulting profile
    if not (all(0 <= H[i] <= H[i + 1] for i in range(m))):
        raise ArithmeticError('all(0<=H[i]<=H[i+1] for i in range(m))')
    if not (H[0] * (P[1] - 1) >= H[1] - H[0]):
        raise ArithmeticError('H[0]*(P[1]-1)>=H[1]-H[0]')
    if not (
        all(
            (H[i] - H[i - 1]) * (P[i + 1] - P[i])
            >= (H[i + 1] - H[i]) * (P[i] - P[i - 1])
            for i in range(1, m)
        )
    ):
        raise ArithmeticError(
            'all((H[i]-H[i-1])*(P[i+1]-P[i]) >=\n               (H[i+1]-H[i])*(P[i]-P[i-1]) for i in range(1,m))'
        )

    for j in range(m):
        if not (
            sum(a * (H[j - k] if j >= k else H[0] * F(P[j], P[k])) for k, a in pairs)
            <= S * P[j]
        ):
            raise ArithmeticError(
                'sum(a*(H[j-k] if j>=k else H[0]*F(P[j],P[k]))\n                   for k,a in pairs)<=S*P[j]'
            )

    # The cost of large input levels away from the greatest radius.
    hi = list(map(ceil, H))
    loss = sum(w[:-1])  # y=1
    for i in range(m):
        a = sum(b * hi[i - k] for k, b in enumerate(w[:-1], r) if i >= k)
        c = sum(F(b * hi[0], P[k]) for k, b in enumerate(w[:-1], r) if i < k)
        loss = max(loss, F(a, P[i]) + c)
    y = max(0, int(peak * F(S - loss, S)))
    return tuple(map(int, H)), 1, 1, y


def validate(values, make_column=profile):
    d, h, K, t, n, scale, *w = values
    m = d - h
    if not (
        h in p.LAST
        and 15 <= m <= 100
        and 2 < K <= 1000
        and scale == 56
        and 1 <= t < n <= 512
        and len(w) == 23
        and min(w) >= 0
    ):
        raise ArithmeticError(
            'h in p.LAST and 15<=m<=100 and 2<K<=1000\n            and scale==56 and 1<=t<n<=512 and len(w)==23 and min(w)>=0'
        )

    s = n - t
    W = 1 << scale
    B = 1 << m
    P = p.binomial(m)
    C = 1 << max(m - K, 0)
    col = []
    for q, a in enumerate(w):
        if a:
            f, b, c, y = make_column(m, h, q)
            col.append((f, a * b // c, y))
    for i in range(m):
        x, X = P[i : i + 2]
        width = X - x
        # Y(v) = (I+b*v)/width on each subinterval.
        events = {x: [], X: []}
        if x < C < X:
            events[C] = []
        b = 0
        I = 0
        for f, a, y in col:
            u, v = f[i : i + 2]
            if u < y:
                I += a * width * y
                if v > y:
                    z = x + F(width * (y - u), v - u)
                    events.setdefault(z, []).append(a * (v - u))
            else:
                b += a * (v - u)
                I += a * (width * u - (v - u) * x)
        start = x
        for point in sorted(events):
            z, r = point.numerator, point.denominator
            A = width * W * z
            D = I * r + b * z
            if not p.powers(B * r, t, A, n, max(z, C * r), D):
                return i
            if b > 0 and max(start, C) * t * b < s * I < point * t * b:
                if not p.powers(B * t * b, t, W * s * width, n, s * I, b * n):
                    return i
            inc = sum(events[point])
            I -= int(inc * point)
            if not (inc * point == int(inc * point)):
                raise ArithmeticError('inc*point==int(inc*point)')
            b += inc
            start = point
    return None
