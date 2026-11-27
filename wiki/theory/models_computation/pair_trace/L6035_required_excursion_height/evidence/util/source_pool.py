"""Complete all-length gain certificate at endpoint 46."""

from fractions import Fraction as F
from .arithmetic import require, actual, affine


def endpoint46():
    target = 46
    rows = []
    closed = 0
    for m in range(1, target + 1):
        x = m
        seen = set()
        w = ''
        xs = [x]
        while x not in seen:
            seen.add(x)
            b = str(x % 2)
            w += b
            x = (3 * x + 1) // 2 if b == '1' else x // 2
            xs.append(x)
        require(x in (1, 2), 'every complete source trace closes')
        closed += 1
        if m == target or target not in xs:
            continue
        t = xs.index(target)
        v = w[:t]
        k = F(3 ** v.count('1'), 2**t)
        if k <= 1:
            continue
        z = target
        Y = F(1)
        peak = Y
        for bit in reversed(v):
            if bit == '0':
                z *= 2
                Y *= 2
            else:
                z = (2 * z - 1) // 3
                Y = (2 * Y + 1) / 3
            peak = max(peak, Y)
        require(z == m and actual(m, v) == target, 'full head replay')
        p, c, d = affine(v)
        require(d * target - c == p * m, 'whole incoming conductor')
        rows.append(
            {
                'source': m,
                'length': t,
                'odds': v.count('1'),
                'clock': str(k),
                'peak_integer': max(xs[: t + 1]),
                'peak_anchor': str(peak),
                'word': v,
            }
        )
    require([r['source'] for r in rows] == [27, 31, 41], 'complete gain source pool')
    require(
        all(
            r['peak_integer'] == 4616 and F(r['peak_anchor']) == F(11128, 81)
            for r in rows
        ),
        'same necessary peak over every head',
    )
    require(4616 > 46**2 and F(11128, 81) > 46, 'physical-cap repair fails')
    require(
        target // 2 == 23 and F(1) / F(1, 2) > 1, 'moving endpoint empty-head repair'
    )
    report = {
        'endpoint': target,
        'completed_source_traces': closed,
        'all_gain_heads': rows,
        'next_endpoint': 23,
        'next_empty_gain': '2',
    }
    return report
