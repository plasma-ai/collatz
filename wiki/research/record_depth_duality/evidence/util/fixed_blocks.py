"""Exact fixed-count block tests; no asymptotic inference from census."""

from __future__ import annotations

from fractions import Fraction as F
from itertools import combinations

from .native import require


def step(x, a=3, c=1):
    return (a * x + c) // 2 if x % 2 else x // 2


def affine(word, a=3, c=1):
    p, r, q = 1, 0, 1
    for b in word:
        if b:
            p, r = a * p, a * r + c * q
        q *= 2
    return p, r, q


def blocks(n, k, a=3, c=1):
    out = []
    for pos in combinations(range(n), k):
        w = tuple(int(i in pos) for i in range(n))
        p, r, q = affine(w, a, c)
        seed = (-r * pow(p, -1, q)) % q
        x = seed or q
        y = x
        for b in w:
            require(y % 2 == b, 'y % 2 == b')
            y = step(y, a, c)
        require(q * y == p * x + r, 'q*y == p*x+r')
        out.append((w, r, seed))
    return out


def life(x, n, k, a=3, c=1, cap=10000):
    seen = set()
    j = 0
    while x not in seen and j < cap:
        seen.add(x)
        y = x
        count = 0
        for _ in range(n):
            count += y % 2
            y = step(y, a, c)
        if count != k:
            return j
        x = y
        j += 1
    require(j < cap, 'lifetime check exhausted its safety limit', x, n, k, a, c)
    return None


def merge(intervals):
    out = []
    for lo, hi in sorted(intervals):
        if out and lo <= out[-1][1]:
            out[-1] = (out[-1][0], max(hi, out[-1][1]))
        else:
            out.append((lo, hi))
    return out


def mod1(intervals, den):
    out = []
    for lo, hi in intervals:
        if hi - lo >= den:
            return [(0, den)]
        for j in range(lo // den, hi // den + 1):
            l, h = max(lo, j * den) - j * den, min(hi, (j + 1) * den) - j * den
            if l <= h:
                out.append((l, h))
    return merge(out)


def run():
    report = {}
    for a, c, n, k in [(3, 1, 8, 5), (3, -1, 8, 5), (5, 1, 7, 3)]:
        bs = blocks(n, k, a, c)
        p, q = a**k, 2**n
        H = max(F(r, q - p) for _, r, _ in bs)
        N = max(1, H.numerator // H.denominator + 1)
        lives = [(life(x, n, k, a, c), x) for x in range(1, N + 1)]
        infinite = [x for j, x in lives if j is None]
        if a == 3:
            require(not infinite, (a, c, n, k, infinite))
        longest = max((j, x) for j, x in lives if j is not None)
        if (a, c) == (3, 1):
            require(
                F(1688, 13) == H and N == 130 and longest == (2, 129),
                'complete residual interval for the contracting family',
            )
        if a == 5:
            cycle = [13, 33, 83, 208, 104, 52, 26, 13]
            require(
                [step(x, 5, 1) for x in cycle[:-1]] == cycle[1:], 'native five cycle'
            )
        report[str((a, c, n, k))] = dict(
            p=p,
            q=q,
            rmax=max(r for _, r, _ in bs),
            H=str(H),
            finite_range=N,
            max_life=longest,
            infinite_small_starts=infinite,
        )
        # This is a complete finite check after the analytic contracting bound.
        if a == 3:
            require(
                all(life(x, n, k, a, c) is not None for x in range(1, 10001)),
                'all(life(x,n,k,a,c) is not None for x in range(1,10001))',
            )

    bs = blocks(5, 4)
    # theta in the shifted coordinate u=x+1 has digits r-(81-32).
    digits = sorted(r - 49 for _, r, _ in bs)
    require(digits == [16, 24, 36, 54, 81], 'digits == [16,24,36,54,81]')
    den = 49
    ints = [(16, 81)]
    rows = []
    for depth in range(1, 15):
        ints = merge(
            [(d * den + 32 * lo, d * den + 32 * hi) for d in digits for lo, hi in ints]
        )
        den *= 81
        circle = mod1(ints, den)
        require(
            ints == [(16 * den // 49, 81 * den // 49)] and den % 49 == 0,
            'full real invariant interval',
        )
        require(circle == [(0, den)], 'full circle projection')
        rows.append(
            dict(
                depth=depth,
                components=len(ints),
                length=str(F(sum(hi - lo for lo, hi in ints), den)),
                circle_components=len(circle),
                circle_length=str(F(sum(hi - lo for lo, hi in circle), den)),
            )
        )
        if len(ints) > 100000:
            break
    report['F54_real_IFS'] = dict(
        digits=digits,
        levels=rows,
        circle_intervals=[
            [str(F(lo, den)), str(F(hi, den))] for lo, hi in mod1(ints, den)
        ][:20],
    )
    # A periodic mechanical minus cycle refutes automatic distinctness.
    cycle = [5, 7, 10, 5]
    require(
        [step(x, 3, -1) for x in cycle[:-1]] == cycle[1:],
        '[step(x,3,-1) for x in cycle[:-1]] == cycle[1:]',
    )
    require(
        [
            int((i + 1) * F(2, 3) + F(2, 3)) - int(i * F(2, 3) + F(2, 3))
            for i in range(30)
        ]
        == [1, 1, 0] * 10,
        '[int((i+1)*F(2,3)+F(2,3))-int(i*F(2,3)+F(2,3)) for i in range(30)] == [1,1,0]*10',
    )
    report['Prop_S_without_distinctness'] = dict(cycle=cycle, slope='2/3', word='110')
    return report
