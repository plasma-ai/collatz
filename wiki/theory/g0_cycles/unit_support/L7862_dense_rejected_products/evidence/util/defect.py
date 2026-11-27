"""Exact common denominators and both signs of the winding recurrence."""

from fractions import Fraction
from math import gcd
from .common import require


def weighted_sum(m, word, offsets):
    total = 0
    prefix = 0
    for a, g in zip(word, offsets):
        total = m * total + g * 2**prefix
        prefix += a
    return total


def audit(m, c, word, raw, offsets):
    k = len(word)
    require(k == len(raw) == len(offsets), 'lengths')
    for n, a, g, t in zip(raw, word, offsets, raw[1:] + raw[:1]):
        require(m * n + c * g == 2**a * t, 'raw equation')
    D = 2 ** sum(word) - m**k
    C = weighted_sum(m, word, [1] * k)
    B = weighted_sum(m, word, [g - 1 for g in offsets])
    require(D * raw[0] == c * (C + B), 'composition')
    predicted = abs(D) // gcd(abs(D), B)
    x = Fraction(c * C, D)
    states = []
    for a in word:
        states.append(x)
        x = (m * x + c) / 2**a
    require(x == states[0], 'unit return')
    require(all(y.denominator == predicted for y in states), 'common denominator')
    require(all(0 < y <= n for y, n in zip(states, raw)), 'positive descent')
    if any(g > 1 for g in offsets):
        require(all(y < n for y, n in zip(states, raw)), 'strict descent')
    exceptional = [g for g in offsets if g != 1]
    if len(exceptional) == 1:
        require(
            predicted == abs(D) // gcd(abs(D), exceptional[0] - 1), 'single exception'
        )
    return dict(
        m=m,
        c=c,
        word=word,
        raw=raw,
        offsets=offsets,
        conductor=D,
        excess=B,
        denominator=predicted,
        unit_states=list(map(str, states)),
    )


def run():
    records = [
        audit(3, 1, [1, 1, 1, 4, 1], [143, 215, 323, 485, 91], [1, 1, 1, 1, 13]),
        audit(3, 1, [1, 1, 1, 4], [65, 121, 205, 331], [47] * 4),
        audit(3, -1, [1, 1, 1, 2, 1, 1, 4], [17, 25, 37, 55, 41, 61, 91], [1] * 7),
        audit(3, -1, [1, 2], [5, 7], [1, 1]),
        audit(5, 1, [1, 1, 5], [13, 33, 83], [1, 1, 1]),
        audit(5, 1, [1, 3, 3], [17, 43, 27], [1, 1, 1]),
    ]

    # The variable-offset loop is induced by actual gcd contractions.
    raw = records[0]['raw']
    require(
        all(
            gcd(n, t) == g
            for n, t, g in zip(raw, raw[1:] + raw[:1], records[0]['offsets'])
        ),
        'gcd loop',
    )
    require(records[0]['excess'] == 1536, 'five-edge excess')
    require(records[0]['denominator'] == 13, 'five-edge denominator')
    require(records[1]['denominator'] == 47, 'offset-47 control')

    # Algebraic winding recurrence, for positive and negative conductors. This is
    # an identity test, not a claim that these independent words share a vertex.
    wind_tests = []
    for m, E, r, A, k in [(3, 8, 5, 2, 1), (3, 3, 2, 3, 2), (5, 7, 3, 7, 3)]:
        Ds = [2 ** (E + t * A) - m ** (r + t * k) for t in range(12)]
        Ds0 = 2**A - m**k
        require(all(D * Ds0 > 0 for D in Ds), 'winding signs')
        base = 2**A if Ds0 > 0 else m**k
        require(
            all(abs(v) > base * abs(u) for u, v in zip(Ds, Ds[1:])),
            'strict winding growth',
        )
        wind_tests.append(dict(m=m, E=E, r=r, A=A, k=k, conductors=Ds))

    out = dict(records=records, winding_identity_tests=wind_tests)
    return out
