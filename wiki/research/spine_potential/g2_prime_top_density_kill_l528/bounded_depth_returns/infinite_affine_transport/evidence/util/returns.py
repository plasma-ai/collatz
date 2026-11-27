"""Named paid depth audits, amplitude captures and exact failed return rules.

No discovery census or private file is read. Complete envelope values come
from ordinary cycle analysis; the finite audit separately closes its tail.
"""

from __future__ import annotations

from fractions import Fraction as F

from .carry import pair_rows, require, v2
from .windows import ratio


def step(z, a=3, c=1):
    return (a * z + c) // 2 if z % 2 else z // 2


def audit(rows, t, bound):
    h = next(
        s
        for s in range(len(rows) - t)
        if (rows[t + s]['y'] + 1) ** 3 <= 2 ** (bound + 2 * s)
    )
    score = max(3 * v2(rows[t + j]['y'] + 1) - 2 * j for j in range(h + 1))
    require(score <= bound and rows[t]['Dy'] <= bound, 'finite and full audit')
    return h, score


def check_all(checker):
    n = 75124462347309904618683559
    rows = pair_rows(n, n - 1)
    h, score = audit(rows, 87, 18)
    checker.check(
        'direct full-price depth audit without initial parity agreement',
        n.bit_length() == 86
        and (h, score) == (50, 7)
        and (rows[87]['x'], rows[87]['y'], rows[87]['k'])
        == (185220710882852167387197235075, 299868364085582, 31)
        and v2(rows[87]['x'] - rows[87]['y']) == 0
        and (rows[87]['Dx'], rows[87]['Dy']) == (6, 7)
        and rows[137]['y'] == 676991927111
        and ratio(rows[87])
        == F(185220710882853208626877036101, 185220710882852167387197235076)
        and min(r['x'] for r in rows[:138]) >= n
        and next(r['t'] for r in rows if r['x'] < n) == 140,
    )
    checker.check(
        'earlier direct audit cannot retain the original floor',
        audit(rows, 84, 9) == (57, 1) and 84 + 57 > 140,
    )

    base = pair_rows(31743, 31742)
    u = ''.join(str(r['x'] % 2) for r in base[:27])
    v = ''.join(str(r['y'] % 2) for r in base[:27])
    checker.check(
        'negative capture returns upward and exits before original descent',
        (base[20]['x'], base[20]['y'], base[20]['k'], base[20]['R'])
        == (144797, 434393, -1, 1)
        and (base[27]['x'], base[27]['y'], base[27]['k'], base[27]['R'])
        == (91631, 91630, 0, 0)
        and (base[28]['x'], base[28]['y'], base[28]['k'], base[28]['R'])
        == (137447, 45815, 1, 1)
        and u == '111111111101101100001001101'
        and v == '011111111100111110011011000'
        and u.count('1') == v.count('1') == 18
        and min(r['x'] for r in base[:29]) >= 31743
        and all(3 ** u[:j].count('1') >= 2**j for j in range(28))
        and next(r['t'] for r in base if r['x'] < 31743) == 46
        and ratio(base[32]) == F(231945, 231944)
        and ratio(base[44]) == F(1458, 1457),
    )
    for z in (0, 1, 2, 719, 4095):
        original = 31743 + 2**27 * z
        x, y, k = original, original - 1, 0
        for j in range(28):
            require(x >= original, 'lifted original floor')
            if j == 20:
                require(k == -1 and F(3) ** k * (y + 1) - x == 1, 'lifted capture')
            if j == 27:
                require(
                    (x, y, k) == (91631 + 3**18 * z, 91630 + 3**18 * z, 0),
                    'lifted adjacent return',
                )
                break
            require((x % 2, y % 2) == (int(u[j]), int(v[j])), 'literal lifted words')
            k += x % 2 - y % 2
            x, y = step(x), step(y)
    checker.check('five exact priced lifts of the upward-return words', True)

    states = 0
    for a in (3, 5):
        shift = F(1, a - 2)
        for x in range(1, 40):
            for y in range(1, 40):
                for k in range(-4, 1):
                    if F(a) ** k * (y + shift) <= x + shift:
                        kk = k + x % 2 - y % 2
                        require(
                            F(a) ** kk * (step(y, a) + shift) <= step(x, a) + shift,
                            'local integer trap',
                        )
                        states += 1
    checker.check('positive ternary and quinary local amplitude traps', states > 0)
    x, y, k = 31, 287, -2
    for t in range(57):
        if t < 56:
            require(x >= 31, 'local source floor')
        if t == 29:
            require(
                (x, y, k) == (638, 1, 6) and F(3) ** k * F(y + 1, x + 1) == F(162, 71),
                'local-state amplitude escape',
            )
        if t == 56:
            require(x == 23, 'first local source descent')
            break
        k += x % 2 - y % 2
        x, y = step(x), step(y)
    checker.check('local closure fails without an original paid history', True)

    originals = [31743, 96502578175] + [2**j - 5 for j in (17, 23, 29, 37, 61, 101)]
    tests = []
    for original in originals:
        x, y, k = original, original - 1, 0
        capture = None
        for t in range(1500):
            if x < original:
                break
            q = F(3) ** k * F(y + 1, x + 1)
            if capture is None and k < 0 and q <= 1:
                capture = t
            if capture is not None:
                require(q <= 2, 'named paid-history first test')
            k += x % 2 - y % 2
            x, y = step(x), step(y)
        else:
            raise ValueError('named test did not reach original descent')
        tests.append((original, capture, t))
    checker.check(
        'eight named paid first tests end at literal source descent',
        tests[0] == (31743, 20, 46) and tests[1] == (96502578175, 20, 127),
    )

    rows = pair_rows(703, 702)
    checker.check(
        'successful direct depth audit does not regenerate amplitude',
        audit(rows, 53, 18) == (0, 0)
        and (rows[53]['Dx'], rows[53]['Dy']) == (5, 1)
        and ratio(rows[53]) == F(19683, 11743)
        and ratio(rows[54]) == F(39366, 17615)
        and min(ratio(r) for r in rows[54:81]) == F(6561, 2936)
        and next(r['t'] for r in rows if r['x'] < 703) == 81,
    )
    small = pair_rows(27, 26)
    qx = sum(r['x'] % 2 for r in small[:7])
    qy = sum(r['y'] % 2 for r in small[:7])
    checker.check(
        'fixed-prefix slope divisibility does not force cancellation',
        small[7]['x'] - small[7]['y'] == 159
        and 3**qx - 3**qy == 720
        and min(r['x'] for r in small[:8]) >= 27,
    )
    cycles = [
        (3, -1, [5, 7, 10]),
        (3, -1, [17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34]),
        (3, 1, [1, 2]),
        (5, 1, [1, 3, 8, 4, 2]),
        (5, 1, [13, 33, 83, 208, 104, 52, 26]),
    ]
    for a, c, cycle in cycles:
        require(
            all(
                step(z, a, c) == cycle[(j + 1) % len(cycle)]
                for j, z in enumerate(cycle)
            ),
            'native cycle control',
        )
    checker.check(
        'signed local trap and quinary tail-audit failure controls',
        F(82 - 1, 9 * (10 - 1)) == 1
        and F(41 - 1, 9 * (5 - 1)) == F(10, 9)
        and (1 + 1) ** 3 == 2**3
        and 3 * v2(step(1, 5) + 1) - 2 == 4,
    )
    return {
        'local_states': states,
        'paid_capture_tests': tests,
        'direct_audit': {'original': n, 'clock': 87, 'offset': h, 'score': score},
    }
