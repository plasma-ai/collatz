"""Exact witnesses for native pair lifting, relative poles and failed shortcuts."""

from __future__ import annotations

from fractions import Fraction as F

from .anchored_cuts import step, trace, word
from .native import require


def lift_pair(k):
    w = word(k + 1)
    r, v, Q, P = (0, 0, 1, 1)
    for j, e in enumerate(w[:k]):
        wanted = 0 if e == 1 or w[j + 1] == 1 else 2
        t = (wanted - v) * pow(P, -1, 3) % 3
        r, v = (r + Q * t, step(v + P * t, e))
        Q, P = (Q * 3, P << e)
    lower_bound = 3 ** (2 * k)
    h = max(0, (lower_bound - r + Q - 1) // Q)
    h += (r + h) % 2
    m = r + Q * h
    lo, wl = trace(m, w[:k])
    hi, wh = trace(m + 2, w[:k])
    require(len(wl) == len(wh) == k, 'len(wl) == len(wh) == k')
    require(
        [y - x for x, y in zip(lo, hi)] == [3 if e == 1 else 2 for e in w],
        '[y - x for x, y in zip(lo, hi)] == [3 if e == 1 else 2 for e in w]',
    )
    require(
        all(m <= x < 2 * m for x in lo + hi), 'all((m <= x < 2 * m for x in lo + hi))'
    )
    for path in (lo, hi):
        require(
            [2 if 2 * x < 3 * m else 1 for x in path[:-1]] == list(w[:k]),
            '[2 if 2 * x < 3 * m else 1 for x in path[:-1]] == list(w[:k])',
        )
    return {'k': k, 'm': m, 'lower_states': lo, 'upper_states': hi}


def rational_step(x, e):
    r = x.numerator * pow(x.denominator, -1, 3) % 3
    if e == 1:
        require(r == 0, 'r == 0')
        return 2 * x / 3
    return (4 * x + (0, -1, 1)[r]) / 3


def pole_trace(w, xs):
    initial = xs
    tr = [list(map(str, xs))]
    offsets = []
    for e in w:
        offsets.append([int(x - xs[0]) for x in xs])
        require(
            all((x - xs[0]).denominator == 1 for x in xs),
            'all(((x - xs[0]).denominator == 1 for x in xs))',
        )
        xs = [rational_step(x, e) for x in xs]
        tr.append(list(map(str, xs)))
    require(xs == initial, 'xs == initial')
    return {
        'word': ''.join('AB'[e - 1] for e in w),
        'trace': tr,
        'offsets_before_letters': offsets,
        'max_diameter': max(t[-1] for t in offsets),
    }


def run():
    for x in range(1, 501):
        tab, wab = trace(x, (1, 2))
        tba, wba = trace(x, (2, 1))
        both = len(wab) == len(wba) == 2
        require(both == (x % 9 == 0), 'both == (x % 9 == 0)')
        if both:
            require(
                tab[-1] == tba[-1] == 8 * x // 9, 'tab[-1] == tba[-1] == 8 * x // 9'
            )
    ab_triple = [trace(x, (1, 2))[0] for x in (3, 6, 9)]
    bba_triple = [trace(x, (2, 2, 1))[0] for x in (0, 8, 12)]
    require(
        all(len(t) == 4 for t in bba_triple), 'all((len(t) == 4 for t in bba_triple))'
    )
    require(
        len({(t[1] % 2, t[2] % 2) for t in bba_triple}) == 3,
        'len({(t[1] % 2, t[2] % 2) for t in bba_triple}) == 3',
    )
    w5 = word(5)
    integer_triple = [trace(x, w5, anchor=False)[0] for x in (410, 412, 424)]
    for path in integer_triple:
        require(
            [2 if 2 * x < 3 * 410 else 1 for x in path[:-1]] == list(w5),
            '[2 if 2 * x < 3 * 410 else 1 for x in path[:-1]] == list(w5)',
        )
        require(
            all(410 <= x < 820 for x in path), 'all((410 <= x < 820 for x in path))'
        )
    require(
        [t[-1] - t[0] for t in integer_triple] == [22] * 3,
        '[t[-1] - t[0] for t in integer_triple] == [22] * 3',
    )
    return {
        'native_pairs': [lift_pair(k) for k in (5, 8)],
        'rational_relative_cycles': [
            pole_trace(w5, [F(-16, 13), F(10, 13), F(166, 13)]),
            pole_trace(
                word(13)[1:], [F(-110138, 7153), F(147370, 7153), F(175982, 7153)]
            ),
        ],
        'native_annular_relative_block': {'m': 410, 'paths': integer_triple},
        'common_domain_AB_BA_checks': 500,
        'same_future_does_not_give_both_orders': ab_triple,
        'no_common_parity_pair_across_BBA': bba_triple,
    }
