"""Complete one-period 6-smooth scale range and a bounded winding repair."""
from __future__ import annotations

import json
from fractions import Fraction as F

from .checks import require
from .grammars import H, U, native
from .words import decode, num, peak_num


def valuation(n, p):
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return (v, n)


def candidates(x, s, maximum):
    delta = x - s
    require(delta, 'delta')
    sign = 1 if delta > 0 else -1
    v2, core = valuation(abs(delta), 2)
    v3, core = valuation(core, 3)
    require(maximum > s, 'maximum > s')
    bound = maximum - s if sign > 0 else s
    two = core
    e = 0
    while two < bound:
        z = two
        f = 0
        while z < bound:
            y = s + sign * z
            require(0 < y < maximum, '0 < y < maximum')
            a = F(2) ** (e - v2) * F(3) ** (f - v3)
            require(y == s + a * delta, 'y == s + a * delta')
            yield (a, y, (e - v2, f - v3))
            z *= 3
            f += 1
        two *= 2
        e += 1


def search(w, max_winding=1):
    s, xs = native(w)
    maximum = max(xs)
    p, k = (len(w), w.count('1'))
    d = (1 << p) - 3**k
    count = 0
    hits = []
    for cut, x in enumerate(xs):
        r = w[cut:] + w[:cut]
        for a, y in ((a, y) for a, y, exponents in candidates(x, s, maximum)):
            count += 1
            sv = a * num(r) + (1 - a) * d
            if sv.denominator != 1:
                continue
            v = decode(int(sv), p, k)
            if v is not None and peak_num(v) * s < maximum * d:
                hits.append(
                    dict(
                        cut=cut,
                        scale=str(a),
                        source_start=x,
                        target_start=y,
                        target=v,
                        source_max=maximum,
                        target_max=peak_num(v) * s // d,
                        period=p,
                        source_period=p,
                    )
                )
                continue
            if max_winding == 1:
                continue
            yy = y
            values = []
            seen = {}
            while (
                0 < yy < maximum and yy not in seen and (len(values) < max_winding * p)
            ):
                seen[yy] = len(values)
                values.append(yy)
                yy = (3 * yy + s) // 2 if yy % 2 else yy // 2
            if yy != y or sum(z % 2 for z in values) * p != k * len(values):
                continue
            require(p % len(values) != 0, 'p % len(values) != 0')
            hits.append(
                dict(
                    cut=cut,
                    scale=str(a),
                    source_start=x,
                    target_start=y,
                    target=''.join(str(z % 2) for z in values),
                    source_max=maximum,
                    target_max=max(values),
                    period=len(values),
                    source_period=p,
                )
            )
    print(
        'SMOOTH',
        json.dumps(
            dict(
                word=w,
                offset=s,
                candidates=count,
                max_winding=max_winding,
                hits=hits[:8],
                total_hits=len(hits),
            ),
            sort_keys=True,
        ),
    )
    return hits


def check():
    fixtures = [
        ('11100', 21, 0),
        (U + U + H * 6, 1244, 55),
        (U + H * 2 + U + H * 4, 847, 0),
    ]
    for w, expected_count, expected_hits in fixtures:
        s, xs = native(w)
        count = sum(sum(1 for _ in candidates(x, s, max(xs))) for x in xs)
        require(
            count == expected_count,
            ('entire finite scale domain', count, expected_count),
        )
        hits = search(w, 1)
        require(
            len(hits) == expected_hits, ('one-period hits', len(hits), expected_hits)
        )
        if expected_hits == 0:
            require(not search(w, 6), 'bounded six-traversal repair fails')
