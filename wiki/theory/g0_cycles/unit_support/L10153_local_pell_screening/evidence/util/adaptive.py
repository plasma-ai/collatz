"""Recheck source-conductor synchronization with the full old conductor."""

from fractions import Fraction as Q
from math import gcd
from pathlib import Path
import json

OUT = Path(__file__).resolve().parent.parent / 'output'


def check(c, s):
    if not c:
        raise ArithmeticError(s)


def cd(w):
    C = A = 0
    for a in w:
        C = 3 * C + 2**A
        A += a
    return C, 2**A - 3 ** len(w)


def phase(q, w):
    C, D = cd(w)
    x = Q(q * C, D)
    xs = []
    for a in w:
        xs.append(x)
        x = (3 * x + q) / 2**a
    check(x == xs[0], 'closure')
    return xs


def run():
    w = (1, 2, 2, 2, 2, 1)
    q = 59
    C, D = cd(w)
    source = phase(q, w)
    check(all(x.denominator == 1 for x in source), 'ordinary source')
    u = 4 * pow(3, -1, D) % D
    B = 1
    t = u
    while t != 1:
        t = t * u % D
        B += 1
    records = []
    for b1 in (0, B // 2, B):
        wp = w + (2,) * b1 + w + (2,) * (B - b1)
        cp, dp = cd(wp)
        x = Q(q * cp, dp)
        padded = phase(q, wp)
        check(padded[0] == x and all(y > 0 for y in padded), 'positive padded phases')
        check(
            all(
                3 * y + q == 2**a * padded[(i + 1) % len(padded)]
                for i, (y, a) in enumerate(zip(padded, wp))
            ),
            'every literal padded equation',
        )
        check(dp % D == q * cp % D == 0, 'full old conductor cancellation')
        check(x.denominator > 1, 'unexpected integral word')
        records.append(
            {
                'first_seed_count': b1,
                'numerator': str(q * cp),
                'conductor': str(dp),
                'gcd': str(gcd(dp, q * cp)),
                'reduced_denominator': str(x.denominator),
                'start': str(x),
                'padded_word': wp,
                'padded_states': list(map(str, padded)),
            }
        )
    out = {
        'source': list(map(str, source)),
        'source_word': w,
        'offset': q,
        'old_conductor': D,
        'seed_count_order': B,
        'records': records,
    }
    (OUT / 'adaptive.json').write_text(json.dumps(out, indent=2))
    print('old conductor', D, 'seed count', B, 'source', source)
    print(
        'full old conductor cancels in all',
        len(records),
        'patterns; residual denominator bits',
        [int(r['reduced_denominator']).bit_length() for r in records],
    )

    return out
