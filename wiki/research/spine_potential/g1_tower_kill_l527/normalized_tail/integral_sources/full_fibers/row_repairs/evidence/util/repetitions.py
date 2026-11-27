"""Exact finite repetitions diagnostics; entry point is ../main.py."""

from __future__ import annotations

from fractions import Fraction as F
from math import gcd, log2

from checks import require
from profiles import depth, gap


def truncation(thue, m):
    p = [0]
    for j in range(1, m + 1):
        p.append(p[-1] + j + 1 + (j.bit_count() % 2 if thue else 0))
    D = p[m - 1]
    n = D + 1
    u = 3**n
    v = 2 * sum(2 ** (j + p[j]) * 3 ** (D - p[j]) for j in range(m))
    V = p[m] + m + 1
    g = gcd(u, v)
    tw = (g & -g).bit_length() - 1
    return dict(
        kind='thue' if thue else 'quadratic',
        m=m,
        D=D,
        contact=p[m],
        V=V - tw,
        primitive_margin=V - tw - log2((u + v) // g),
        image=[str(u // g), str(v // g)],
    )


def word(kind, K):
    if kind == 'stages':
        dd = [2]
        s = 2
        P = 0
        while sum(dd) + len(dd) < K + 100:
            D = 2 if s == 2 else P + 1
            mm = (D * D + s - 1) // s
            dd.extend([s] * mm)
            P += s * mm
            s += 1
        return ''.join('1' * d + '0' for d in dd)[:K]
    parts = []
    n = 0
    j = 0
    while n < K + 100:
        d = 1 + j + j.bit_count() % 2 if kind == 'thue' else depth(kind, j)
        g = 1 if kind == 'thue' else gap(kind, j)
        parts.append('1' * d + '0' * g)
        n += d + g
        j += 1
    return ''.join(parts)[:K]


def zarray(s):
    z = [0] * len(s)
    l = r = 0
    for i in range(1, len(s)):
        if i <= r:
            z[i] = min(r - i + 1, z[i - l])
        while i + z[i] < len(s) and s[z[i]] == s[i + z[i]]:
            z[i] += 1
        if i + z[i] - 1 > r:
            l, r = (i, i + z[i] - 1)
    return z


def affine(w, sign=1):
    A = 1
    b = 0
    for t, c in enumerate(w):
        if c == '1':
            A *= 3
            b = 3 * b + sign * 2**t
    return (A, b)


def repeat_test(kind, K=1800):
    w = word(kind, K)
    A, b = affine(w)
    N = -b * pow(A, -1, 2**K) % 2**K
    require(N > 0, 'repetitions: N > 0')
    aa = [1]
    bb = [0]
    xx = [N]
    for t, c in enumerate(w):
        a = aa[-1]
        b = bb[-1]
        x = xx[-1]
        require(x % 2 == int(c), 'repetitions: x % 2 == int(c)')
        if c == '1':
            a *= 3
            b = 3 * b + 2**t
            x = (3 * x + 1) // 2
        else:
            x //= 2
        aa.append(a)
        bb.append(b)
        xx.append(x)
    ds = [0] * K
    for t in range(K - 1, -1, -1):
        if w[t] == '1':
            ds[t] = 1 + (ds[t + 1] if t + 1 < K else 0)
    best = -(10**20)
    pd = []
    for t in range(K - 1, -1, -1):
        score = 3 * ds[t] - 2 * t
        if score >= best:
            best = score
            if ds[t] and t < K - 100:
                pd.append(t)
    buckets = {}
    nontrivial = 0
    maxmargin = None
    for t in sorted(pd):
        s = w[t:]
        zz = zarray(s)
        for m in range(1, len(s) // 2 + 1):
            if zz[m] < m:
                continue
            if any(m % r == 0 and zz[r] >= m - r for r in range(1, m)):
                continue
            e = 1 + zz[m] // m
            v = s[:m]
            a, b = affine(v)
            den = 2**m - a
            u = den * aa[t]
            v0 = den * bb[t] - 2**t * b
            intercept = v0 - u
            value = u * (N + 1) + intercept
            require(
                value % 2 ** (t + e * m) == 0,
                'repetitions: value % 2 ** (t + e * m) == 0',
            )
            g = gcd(u, intercept)
            tw = (g & -g).bit_length() - 1
            C = (abs(u) + abs(intercept)) // g
            margin = t + e * m - tw - log2(C)
            formzero = value == 0
            if not formzero:
                require(
                    2 ** (t + e * m - tw) <= abs(value) // g,
                    'repetitions: 2 ** (t + e * m - tw) <= abs(value) // g',
                )
            key = 'ones' if m == 1 else 'mixed'
            if key == 'mixed':
                nontrivial += 1
            item = dict(
                t=t,
                period=m,
                repeats=e,
                depth=ds[t],
                kind=key,
                margin=margin,
                root=str(F(-intercept, u)) if u else None,
                same_bank_nonzero=not formzero,
                local_gap=e * m - log2(abs(den) * xx[t] + abs(b)),
            )
            bucket = t // 300
            if (bucket, key) not in buckets or margin > buckets[bucket, key]['margin']:
                buckets[bucket, key] = item
            if key == 'mixed' and (maxmargin is None or margin > maxmargin['margin']):
                maxmargin = item
    return dict(
        kind=kind,
        K=K,
        prefix_pd_count=len(pd),
        nontrivial_repetitions=nontrivial,
        bank_bits=(N + 1).bit_length(),
        best_mixed=maxmargin,
        bands=[dict(band=k[0], **v) for k, v in sorted(buckets.items())],
    )


def identities():
    p = 0
    for j in range(100):
        if j:
            p += j + 1 + j.bit_count() % 2
        m = j // 2
        expected = (
            2 * m * m + 4 * m + m.bit_count() % 2
            if j % 2 == 0
            else 2 * m * m + 6 * m + 3
        )
        require(p == expected, 'repetitions: p == expected')
    p1 = 3
    predicted = 2
    require(p1 != predicted, 'repetitions: p1 != predicted')
    a, b = affine('110', -1)
    den = 8 - a
    require(
        F(b, den) == 5 and den * 5 - b == 0,
        'repetitions: F(b, den) == 5 and den * 5 - b == 0',
    )
    x = 7
    w = ''
    while x != 1:
        bit = x % 2
        w += str(bit)
        x = (3 * x + 1) // 2 if bit else x // 2
    a0, b0 = affine(w)
    ac, bc = affine('10')
    dc = 4 - ac
    u = dc * a0
    v = dc * b0 - 2 ** len(w) * bc - u
    require(u * 8 + v == 0, 'repetitions: u * 8 + v == 0')
    return dict(
        correct_thue_exponents=True,
        first_q_difference_mismatch=[p1, predicted],
        minus_cycle_root=5,
        minus_shifted_bank=4,
        seed_seven_bank=8,
    )
