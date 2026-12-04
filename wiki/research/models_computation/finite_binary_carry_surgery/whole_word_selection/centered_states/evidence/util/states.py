"""Source-driven affine states, exact return identities, and native tails."""
from __future__ import annotations

import json
from fractions import Fraction as F
from math import gcd

from .checks import require
from .words import decode, num, phases


def step_state(a, b, eps):
    require(
        a.denominator % 2 and b.denominator % 2,
        'a.denominator % 2 and b.denominator % 2',
    )
    require(a.numerator % 2 == 0, 'a.numerator % 2 == 0')
    eta = b.numerator % 2
    aa = a * F(3) ** (eta - eps)
    bb = (3**eta * b + eta - aa * eps) / 2
    require(
        aa.numerator % 2 == 0 and aa.denominator % 2,
        'aa.numerator % 2 == 0 and aa.denominator % 2',
    )
    require(bb.denominator % 2, 'bb.denominator % 2')
    return (aa, bb, eta)


def transduce(w, a=F(4), b=F(-3)):
    target = []
    states = [(a, b)]
    for c in w:
        a, b, eta = step_state(a, b, int(c))
        target.append(str(eta))
        states.append((a, b))
    return (''.join(target), states)


def native_orbit(x, s, limit=10000):
    seen = {}
    path = []
    while x not in seen and len(path) < limit:
        require(x > 0, 'x > 0')
        seen[x] = len(path)
        path.append(x)
        x = (3 * x + s) // 2 if x % 2 else x // 2
    if x not in seen:
        return None
    return (path[: seen[x]], path[seen[x] :])


def control(w):
    d = (1 << len(w)) - 3 ** w.count('1')
    s = d // gcd(num(w), d)
    labels = [int(s * x) for x in phases(w, F(num(w), d))[:-1]]
    rows = []
    for i, x in enumerate(labels):
        y = 4 * x - 3 * s
        if y <= 0:
            rows.append(dict(cut=i, x=x, y=y, positive=False))
            continue
        tail, cycle = native_orbit(y, s)
        r = w[i:] + w[:i]
        v, states = transduce(r)
        q = v.count('1') - r.count('1')
        require(states[-1][0] == 4 * F(3) ** q, 'states[-1][0] == 4 * F(3) ** q')
        yy = F(y, s)
        xx = F(x, s)
        target_phases = phases(v, yy)
        source_phases = phases(r, xx)
        for j, (a, b) in enumerate(states):
            require(
                target_phases[j] == a * source_phases[j] + b,
                'target_phases[j] == a * source_phases[j] + b',
            )
        row = dict(
            cut=i,
            x=x,
            y=y,
            positive=True,
            tail=tail if len(tail) <= 20 else dict(length=len(tail), maximum=max(tail)),
            cycle=cycle
            if len(cycle) <= 5
            else dict(minimum=min(cycle), maximum=max(cycle)),
            target_period=len(cycle),
            target_ones=sum(z % 2 for z in cycle),
            source_max=max(labels),
            target_cycle_max=max(cycle),
            first_output=v,
            final_state=list(map(str, states[-1])),
        )
        rows.append(row)
    print('CONTROL', json.dumps(dict(word=w, offset=s, source=labels, cuts=rows)))


def verify_return_identity():
    samples = [
        '10',
        '11111101010100',
        '1111110101010010',
        '1011111101010100',
        '1011001',
        '11100',
    ]
    for w in samples:
        v, states = transduce(w)
        d = (1 << len(w)) - 3 ** w.count('1')
        partner = decode(4 * num(w) - 3 * d, len(w), w.count('1'))
        require(
            (states[-1] == (F(4), F(-3))) == (partner is not None),
            '(states[-1] == (F(4), F(-3))) == (partner is not None)',
        )
        if partner is not None:
            require(v == partner, 'v == partner')
        print('RETURN', w, v, tuple(map(str, states[-1])), partner)


def partners(u):
    length, k = (len(u), u.count('1'))
    if not 1 <= k < length:
        return None
    q = 1 << length
    e = num(u) + 3**k - q
    if e % 3:
        return None
    v0 = decode(2 * (e // 3) - 3 ** (k - 1) + q, length, k - 1)
    if v0 is None:
        return None
    v1 = decode(2 * e - 3 ** (k + 1) + q, length, k + 1)
    if v1 is None:
        return None
    return (v0, v1)


def tail_check():
    source = [19, 31, 49, 76, 38]
    for x, length in zip(source, (12, 16, 10, 19, 8)):
        tail, cycle = native_orbit(4 * x - 15, 5)
        require(len(tail) == length and set(cycle) == set(source), ('strict tail', x))
        require(4 * x - 15 not in cycle, ('initial target is not periodic', x))
    tail, cycle = native_orbit(5, 1)
    require(tail == [5, 8, 4] and set(cycle) == {1, 2}, 'terminal wrong-cut tail')
    verify_return_identity()
    for w in ('10', '11100', '1100', '1111110101010010'):
        control(w)
