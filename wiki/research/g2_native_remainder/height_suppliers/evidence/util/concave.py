"""Exact concave clock hulls, facet certificates, and formal-tail controls."""

from fractions import Fraction as Q
from .obligations import require
import math
import random
from .native import source, clocks


def affine(U, V, H):
    lo, hi = (Q(4, 5), Q(1))
    for u, v in zip(U, V):
        lo = max(lo, Q(2 * v - H, 2 * u))
        hi = min(hi, Q(2 * v + H, 2 * u))
    return lo <= hi


def concave(U, V, H, witness=False):
    low = [max(0, 10 * v - 5 * H - 8 * u) for u, v in zip(U, V)]
    if any((y > 2 * x for x, y in zip(U, low))):
        return None if witness else False
    low[-1] = max(low)
    hull = [(0, 0)]
    for p in zip(U, low):
        while len(hull) >= 2:
            a, b = hull[-2:]
            if (b[1] - a[1]) * (p[0] - b[0]) > (p[1] - b[1]) * (b[0] - a[0]):
                break
            hull.pop()
        hull.append(p)
    j = 0
    for u, v in zip(U, V):
        while hull[j + 1][0] < u:
            j += 1
        x, y = hull[j]
        xx, yy = hull[j + 1]
        numerator = y * (xx - x) + (yy - y) * (u - x)
        if numerator > (10 * v + 5 * H - 8 * u) * (xx - x):
            return None if witness else False
    if witness:
        return dict(H=H, scaled_hull=hull)
    return True


def minimum(check, U, V, upper):
    require(check(U, V, upper), 'exact mathematical obligation')
    lo, hi = (-1, upper)
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if check(U, V, mid):
            hi = mid
        else:
            lo = mid
    return hi


def ordinary_tests():
    rng = random.Random(9135)
    cases = []
    for q in (0, 1, 3, 6, 12, 24, 48, 90, 150, 180, 225, 270):
        for k in range(5):
            bits = (
                [k % 2] * q + [1 - k % 2] + [rng.randrange(2) for _ in range(299 - q)]
            )
            r = source(bits)
            U, V = clocks(bits, r)
            H = r.bit_length() - 1
            hc = minimum(concave, U, V, H)
            ha = minimum(affine, U, V, H)
            require(hc <= ha, 'exact mathematical obligation')
            cases.append(
                dict(
                    q=q,
                    N=len(bits),
                    r=r,
                    bits=''.join(map(str, bits)),
                    price_half_units=H,
                    affine_half_units=ha,
                    concave_half_units=hc,
                    saved_half_units=ha - hc,
                    witness=concave(U, V, hc, True),
                )
            )
    best = max(cases, key=lambda r: r['saved_half_units'])
    return dict(
        tested=len(cases),
        all_within_original_price=True,
        strict_concave_improvements=sum((c['saved_half_units'] > 0 for c in cases)),
        best=best,
        summary=[
            {
                k: c[k]
                for k in (
                    'q',
                    'affine_half_units',
                    'concave_half_units',
                    'saved_half_units',
                )
            }
            for c in cases
        ],
    )


def depths(word, tail_bound):
    ds = [0] * (len(word) + 1)
    D = [0] * (len(word) + 1)
    D[-1] = tail_bound
    for t in range(len(word) - 1, -1, -1):
        ds[t] = ds[t + 1] + 1 if word[t] == '1' else 0
        D[t] = max(3 * ds[t], D[t + 1] - 2)
    return (ds, D)


def concave_word_test(word):
    n = len(word)
    src = word + '01' * 100
    U = [t for t, e in enumerate(src) if e == '0']
    V = [u + math.isqrt(u + 1) - 1 for u in U]
    require(len(set(V)) == len(V), 'exact mathematical obligation')
    out = ['1'] * (V[-1] + 1)
    for v in V:
        out[v] = '0'
    ds, Ds = depths(src, 3)
    do, Do = depths(''.join(out), 6)
    checked = 0
    worst = None
    for p in range(n):
        if Ds[p] != 3 * ds[p]:
            continue
        rt = math.isqrt(p + 1)
        ceilrt = rt + (rt * rt != p + 1)
        A = p + ceilrt - 2
        if A < 0:
            continue
        require(2 * Do[A] <= 9 * ds[p] + 27, (p, A, Do[A], ds[p]))
        checked += 1
        slack = 9 * ds[p] + 27 - 2 * Do[A]
        if worst is None or slack < worst['slack_twice']:
            worst = dict(
                p=p, A=A, source_depth=ds[p], output_D_upper=Do[A], slack_twice=slack
            )
    return (checked, worst)


def word_tests():
    rng = random.Random(414)
    tested = 0
    worst = None
    for _ in range(80):
        w = ''.join((rng.choice('01') for _ in range(600)))
        n, r = concave_word_test(w)
        tested += n
        if r and (worst is None or r['slack_twice'] < worst['slack_twice']):
            worst = r
    w = ''.join(
        (
            '0' * math.ceil(3 * j / 2) + ('1' * j + '0') * 3 + '1' * j
            for j in range(2, 70)
        )
    )
    n, r = concave_word_test(w)
    tested += n
    return dict(
        formal_words=81,
        pd_anchors=tested,
        worst=worst,
        unbounded_depth_pattern_check=r,
        scope='Full analytic continuation bounds; no ordinary source assertion',
    )


def hull_budget(U, V, a=Q(4, 5), b=Q(1)):
    w = [Q(v) - a * u for u, v in zip(U, V)]
    cuts = [(Q(0), dict(kind='nonnegative'))]
    for i, (u, v) in enumerate(zip(U, V)):
        cuts.extend(
            [
                (a * u - v, dict(kind='lower_slope', indices=[i])),
                (Q(v) - b * u, dict(kind='upper_slope', indices=[i])),
            ]
        )
    B, certificate = max(cuts, key=lambda c: c[0])
    for iteration in range(10000):
        pts = [(Q(0), Q(0), Q(0), 0, -1)]
        for i, (u, wi) in enumerate(zip(U, w)):
            pts.append(
                (
                    Q(u),
                    max(Q(0), wi - B),
                    wi if wi > B else Q(0),
                    int(wi > B),
                    i if wi > B else -1,
                )
            )
        hi = max(pts, key=lambda p: p[1])
        pts[-1] = (pts[-1][0], hi[1], hi[2], hi[3], hi[4])
        hull = []
        for p in pts:
            while len(hull) >= 2:
                x, y = hull[-2:]
                if (y[1] - x[1]) * (p[0] - y[0]) > (p[1] - y[1]) * (y[0] - x[0]):
                    break
                hull.pop()
            hull.append(p)
        require(
            hull[1][1] - hull[0][1] <= (b - a) * (hull[1][0] - hull[0][0]),
            'exact mathematical obligation',
        )
        require(
            all((hull[i + 1][1] >= hull[i][1] for i in range(len(hull) - 1))),
            'exact mathematical obligation',
        )
        newB, newcert = (B, certificate)
        j = 0
        for i, (u, wi) in enumerate(zip(U, w)):
            while hull[j + 1][0] < u:
                j += 1
            l, r = hull[j : j + 2]
            left, right = (r[0] - u, u - l[0])
            if left * l[1] + right * r[1] <= (r[0] - l[0]) * (wi + B):
                continue
            num = left * l[2] + right * r[2] - (r[0] - l[0]) * wi
            den = left * l[3] + right * r[3] + r[0] - l[0]
            needed = num / den
            require(needed > B, 'exact mathematical obligation')
            cert = dict(
                kind='curvature',
                indices=[l[4], i, r[4]],
                vertices=[int(l[0]), int(r[0])],
            )
            if l[4] == r[4]:
                cert['kind'] = 'lower_secant'
            elif l[0] == 0:
                cert['kind'] = 'origin_concavity'
            if needed > newB:
                newB, newcert = (needed, cert)
        if newB == B:
            return dict(
                B=B,
                certificate=certificate,
                iterations=iteration + 1,
                hull=[(int(p[0]), p[1]) for p in hull],
            )
        B, certificate = (newB, newcert)
    raise AssertionError('finite cutting-plane search did not terminate')


def direct_budget(U, V, a=Q(4, 5), b=Q(1)):
    """Independent closed-form facet enumeration, cubic only on small arrays."""
    vals = [Q(0)]
    for i, (u, v) in enumerate(zip(U, V)):
        vals.extend([a * u - v, Q(v) - b * u])
        for j in range(i + 1, len(U)):
            vals.append((Q(v) - a * u - V[j] + a * U[j]) / 2)
            vals.append(Q(u * V[j] - U[j] * v, u + U[j]))
            for k in range(j + 1, len(U)):
                vals.append(
                    Q(
                        (U[k] - U[j]) * v + (U[j] - u) * V[k] - (U[k] - u) * V[j],
                        2 * (U[k] - u),
                    )
                )
    return max(vals)
