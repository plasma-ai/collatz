"""Exact conductor, language, chart and native-control checks.
No claim of independent review or of a uniform ordinary selector.
"""

from __future__ import annotations

import math
from fractions import Fraction as F
from itertools import product

from .affine_reconstruction import affine, seven_word, zerochart
from .closed_arithmetic import T_word, rho, src_counts, src_cycle_w
from .extension_support import require
from .target_words import comps, search


def six(q):
    d = q.denominator
    for p in (2, 3):
        while d % p == 0:
            d //= p
    return d == 1


def row(Z, s, v, W):
    p, b = Z
    P, B = W
    k = len(v)
    a = sum(v)
    require(
        p * F(3**k, 2**a) == P * F(3 ** (s + 2), 2 ** (s + 4)),
        'p * F(3 ** k, 2 ** a) == P * F(3 ** (s + 2), 2 ** (s + 4))',
    )
    require(
        F(3**k * b + rho(v), 2**a) == B + P * F((0, 1, 5)[s], 2 ** (s + 4)),
        'F(3 ** k * b + rho(v), 2 ** a) == B + P * F((0, 1, 5)[s], 2 ** (s + 4))',
    )


def run():
    A = (F(14), F(1))
    H = (F(42), F(5))
    F0 = (F(28), F(3))
    G = (F(84), F(7))
    I = (F(112), F(5))
    rows = [
        (A, 0, [2, 2], A),
        (A, 1, [1, 1, 3], A),
        (A, 2, [1, 2, 1, 1], F0),
        (F0, 2, [1, 1, 3, 1], F0),
        (F0, 1, [1, 1, 1, 2], G),
        (G, 1, [1, 2], I),
        (I, 1, [5, 2, 1], A),
        (A, 2, [1, 2, 1, 1, 1], H),
        (H, 2, [1, 3, 1, 1], H),
        (H, 0, [4], A),
    ]
    for args in rows:
        row(*args)
    for a, t in product(range(1, 9), range(3, 9)):
        lab = [2] * a + [1] * t
        K, B = src_counts(lab)
        v = (
            [1, 2, 1, 1]
            + [1, 1, 3, 1] * (a - 1)
            + [1, 1, 1, 2]
            + [1, 2]
            + [5, 2, 1]
            + [1, 1, 3] * (t - 3)
        )
        require(len(v) == K and sum(v) == B, 'len(v) == K and sum(v) == B')
        if 2**B > 3**K:
            w = src_cycle_w(lab)[0]
            y = 14 * w + 1
            end, actual = T_word(y, K)
            require(
                y == end and actual == v and (max(v) >= 3),
                'y == end and actual == v and (max(v) >= 3)',
            )
    charts = []
    ys1 = [F(n, 5) for n in (19, 31, 49, 23, 29, 37)]
    ys2 = [F(-n, 17) for n in (65, 89, 125, 179, 73, 101, 103, 143)] + [F(-5), F(-7)]
    for y1, y2 in product(ys1, ys2):
        p = (y1 - y2) / F(42, 85)
        b = y1 - p / 5
        if six(p) and six(b):
            charts.append((str(p), str(b), str(y1), str(y2)))
            v1 = T_word(y1, 3)[1]
            v2 = T_word(y2, 4)[1]
            row((p, b), 1, v1, (p, b))
            row((p, b), 2, v2, (p, b))
    require(
        len(charts) == 11 and ('29', '-2', '19/5', '-179/17') in charts,
        "len(charts) == 11 and ('29', '-2', '19/5', '-179/17') in charts",
    )
    for K in range(16, 90, 2):
        for B in range(10, K, 2):
            if (2 * (K + B) - K) % 6 == 0:
                v = seven_word(K, K + B)
                require(rho(v) % 7 == 0, 'rho(v) % 7 == 0')
                expected = (
                    3**K - 2**K
                    if K % 6 == 0
                    else 5 * 3 ** (K - 1) - 2 ** (K + 1)
                    if K % 6 == 2
                    else 339 * 3 ** (K - 5) - 2 ** (K + 2)
                )
                require(rho(v) == expected, 'rho(v) == expected')
    lab = list(map(int, '011211'))
    K, Aa = src_counts(lab)
    delta = 2**Aa - 3**K
    w = src_cycle_w(lab)[0]
    g = delta // w.denominator
    Hplus = 2 ** (Aa // 2) + 3 ** (K // 2)
    g2 = g // math.gcd(g, Hplus)
    require(
        (g, g2, w) == (91595, 13085, F(1936, 7493)),
        '(g, g2, w) == (91595, 13085, F(1936, 7493))',
    )
    v, checks = search(K // 2, Aa // 2, g2, Aa // 2 - K // 2)
    require(
        v is None and sum((n for _, n, _ in checks)) == 1287,
        'v is None and sum((n for _, n, _ in checks)) == 1287',
    )
    count = 0
    for u in comps(15, 9, 1):
        require(rho(u) % 13085 != 0, 'rho(u) % 13085 != 0')
        count += 1
    require(count == 3003, 'count == 3003')
    u = [1] * 5 + [5]
    v = u * 3
    require(
        len(v) == K and sum(v) == Aa and (rho(v) % g == 0),
        'len(v) == K and sum(v) == Aa and (rho(v) % g == 0)',
    )
    rebuilt = affine(lab, v)
    zero_data = zerochart(lab, v)
    p = F(67, 3)
    b = F(4, 3)
    row((p, b), 1, [2, 1, 2], (p, b))
    row((p, b), 2, [1, 1, 3, 1], (p, b))
    P = (F(268, 9), F(13, 9))
    Z = (F(134, 9), F(1))
    row(P, 0, [4, 1], Z)
    y = Z[0] * F(-5, 17) + Z[1]
    vals = [y]
    es = []
    for _ in range(12):
        yy, v = T_word(y, 1)
        es += v
        y = yy
        vals.append(y)
    require(
        vals[:10]
        == [
            F(-517, 153),
            F(-233, 51),
            F(-27, 17),
            F(-1, 17),
            F(7, 17),
            F(19, 17),
            F(37, 17),
            F(1, 17),
            F(5, 17),
            F(1, 17),
        ],
        'vals[:10] == [F(-517, 153), F(-233, 51), F(-27, 17), F(-1, 17), F(7, 17), F(19, 17), F(37, 17), F(1, 17), F(5, 17), F(1, 17)]',
    )
    controls = [
        (3, -1, 5),
        (3, -1, 17),
        (5, 1, 13),
        (5, 1, 17),
        (3, 1, -1),
        (3, 1, -5),
        (3, 1, -17),
    ]
    ctrl = []
    for m, c, start in controls:
        cur = start
        seen = []
        word = []
        for _ in range(100):
            if cur in seen:
                break
            seen.append(cur)
            z = m * cur + c
            e = (abs(z) & -abs(z)).bit_length() - 1
            require(e >= 1 and z % 2**e == 0, 'e >= 1 and z % 2 ** e == 0')
            cur = z // 2**e
            word.append(e)
        require(cur == start, 'cur == start')
        ctrl.append([m, c, start, seen, word])
    for labels in (
        '20221121020122212201200101000001111120022212222200',
        '22212001212200201202211021002021020221120101002211',
    ):
        lab = list(map(int, labels))
        k, a = src_counts(lab)
        target = seven_word(k, a)
        result = affine(lab, target)
        require(
            (k, a, result['g'], result['target_blocks']) == (154, 254, 7, 2),
            'complete length-fifty full-g reconstruction',
        )
        require(
            result['target_primitive_length'] == k,
            'length-fifty target has its original primitive counts',
        )
