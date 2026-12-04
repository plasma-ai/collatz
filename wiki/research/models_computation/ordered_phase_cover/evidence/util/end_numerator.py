"""Common-h endpoint intersections, retaining full C,D and unfinished middle."""

from __future__ import annotations

from pathlib import Path

EV = Path(__file__).resolve().parents[1]
from util.core import require as req


def data(r, A, word=None, m=3, c=1):
    if word is None:
        t = A - r
        word = [(j + 1) * A // r - j * A // r for j in range(r)]
        ids = [j for j in range(1, r) if 0 < j * A % r < t]
    else:
        ids = [j for j in range(1, r) if word[j - 1] >= 2]
    pref = [0]
    for a in word:
        pref.append(pref[-1] + a)
    ps = [pref[j] - 1 for j in ids]
    qs = [r - 1 - j for j in ids]
    D = c * ((1 << A) - m**r)
    T = m ** (r - 1)
    C = U = 0
    choices = set(ids)
    for j, a in enumerate(word):
        C += T
        if j in choices:
            U += T // 2
        if j + 1 < r:
            T = (T // m) << a
    req(D > 0, 'positive native original-unit profile')
    lo = max(3, -(-(C - U) // D))
    hi = C // D
    return dict(
        r=r,
        A=A,
        m=m,
        c=c,
        D=D,
        C=C,
        U=U,
        lo=lo,
        hi=hi,
        ids=ids,
        ps=ps,
        qs=qs,
        word=word,
    )


def endpoint(z, side, depth):
    ps, qs, n = z['ps'], z['qs'], len(z['ids'])
    req(depth < n, 'unfinished middle remains')
    if side == 'left':
        inds = list(range(depth))
        mod = 1 << ps[depth]
    else:
        inds = list(range(n - 1, n - depth - 1, -1))
        mod = z['m'] ** qs[n - depth - 1]
    inv = pow(z['D'], -1, mod)
    vals = [((z['C'] * inv) % mod, 0)]
    for k, i in enumerate(inds):
        d = pow(2, ps[i], mod) * pow(z['m'], qs[i], mod) * inv % mod
        vals += [((h - d) % mod, bits | (1 << k)) for h, bits in vals]
    req(
        len({h for h, _ in vals}) == len(vals),
        'native valuation makes endpoint patterns distinct',
    )
    out = {}
    for h, bits in vals:
        first = z['lo'] + (h - z['lo']) % mod
        if first % 2 == 0 and mod % 2:
            first += mod
        step = mod * (2 if mod % 2 else 1)
        for x in range(first, z['hi'] + 1, step):
            if x % 2:
                out[x] = {i: (bits >> k) & 1 for k, i in enumerate(inds)}
    return out, mod


def partial(z, h, fixed):
    ps, qs, m = z['ps'], z['qs'], z['m']
    chosen = sum(((1 << ps[i]) * m ** qs[i]) * v for i, v in fixed.items())
    removed = sum((1 << ps[i]) * m ** qs[i] for i in fixed)
    target = z['C'] - z['D'] * h - chosen
    return 0 <= target <= z['U'] - removed, target


def check(z, extra=0):
    width = z['hi'] - z['lo'] + 1
    if width < 1:
        return dict(empty_interval=True)
    # Each end's modulus strictly exceeds the whole real interval length.
    L = next((d for d, p in enumerate(z['ps']) if (1 << p) > width), None)
    R = next((d for d, q in enumerate(reversed(z['qs'])) if z['m'] ** q > width), None)
    if L is None or R is None or L + R + 2 * extra >= len(z['ids']):
        return dict(small_cell=True, lo=z['lo'], hi=z['hi'])
    L += extra
    R += extra
    left, M2 = endpoint(z, 'left', L)
    right, M3 = endpoint(z, 'right', R)
    common = sorted(left.keys() & right.keys())
    surviving = []
    for h in common:
        fixed = left[h] | right[h]
        ok, target = partial(z, h, fixed)
        if ok:
            surviving.append(h)
    out = dict(
        r=z['r'],
        A=z['A'],
        lo=z['lo'],
        hi=z['hi'],
        width=width,
        left_depth=L,
        right_depth=R,
        mod2=str(M2),
        mod3=str(M3),
        left=len(left),
        right=len(right),
        intersection=len(common),
        interval_survivors=len(surviving),
        survivors=surviving[:20],
        heuristic_product=len(left) * len(right) / max(1, width / 2),
    )
    return out
