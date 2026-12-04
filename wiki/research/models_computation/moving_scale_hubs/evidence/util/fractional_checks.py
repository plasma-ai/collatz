"""Complete component credit and fractional prices on sources below 4096.

All mathematical guards remain active under python -O. Constants checked on
these finite panels are descriptive and do not certify uniform suppliers.
"""

from __future__ import annotations

import json
from fractions import Fraction as F
from pathlib import Path

from . import first_coalescence, fractional_center, fractional_price, vertex_balance
from .exit_partitions import exits


def check(checker):
    checker.check(
        'fractional consumer exponent and coefficient margins',
        21**32 < 2**35 * 10**32
        and 63**3 > 243 * 32**2
        and F(27, 20) ** 3 > F(9, 4)
        and F(5, 128) ** 2 * F(35, 3) ** 3 > F(9, 8) ** 5
        and 44**3 > 243 * 7**3,
    )
    for n in [0, 1, 2, 3, 8, 17, 4095]:
        lo, hi = fractional_price.power(n)
        checker.check(
            f'integer cube-root enclosure at mass {n}',
            lo**3 <= n**5 <= hi**3 and hi - lo <= F(1, 2**32),
        )
    for q, c in [(3, 1), (3, -1), (5, 1)]:
        cuts = first_coalescence.run(q, c)
        vertices = vertex_balance.run(q, c)
        prices = fractional_price.solve(q, c)
        center = fractional_center.solve(q, c)
        checker.check(
            f'original-source and panel coverage for {q}x{c:+}',
            cuts['complete'] + cuts['unresolved'] == 4095
            and len(vertices['events']) == 4095
            and [r['A'] for r in prices['rows']] == [256, 512, 1024, 2048, 4096]
            and [r['A'] for r in center['rows']] == [256, 512, 1024, 2048]
            and (
                cuts['unresolved'] == 0
                if q == 3
                else (cuts['complete'], cuts['unresolved']) == (407, 3688)
            ),
        )
        checker.check(
            f'explicit fractional future scope for {q}x{c:+}',
            all(r['tail'] == 0 for r in prices['rows'])
            if q == 3
            else all(r['tail'] > 0 for r in prices['rows']),
        )
        if (q, c) == (3, 1):
            row = cuts['cuts'][0]
            checker.check(
                'completed gain/absorption bank has positive net charge',
                row['gain'] == F(678637685, 124416)
                and row['loss'] == F(595507105, 746496)
                and row['gain_minus_loss'] == F(3476319005, 746496),
            )
            checker.check(
                'net merger sign reverses on the same panels',
                all(r['gain_minus_loss'] > 0 for r in cuts['cuts'][:3])
                and cuts['cuts'][3]['gain_minus_loss'] < 0,
            )
            e = vertices['events'][61]
            checker.check(
                'arithmetic address order does not order component masses',
                e['n'] == 62
                and e['u'] == 2
                and e['v'] == 3
                and e['rank_credit'] == 0
                and e['weighted_gain'] == 36,
            )
            checker.check(
                'integer insertions retain every gain and absorption',
                [
                    (r['merger_gain'], r['annex_gain'], r['absorption'])
                    for r in vertices['rows']
                ]
                == [
                    (2032, 4275, 282),
                    (24864, 20562, 291),
                    (93014, 95848, 1397),
                    (475844, 381232, 5029),
                ],
            )
            checker.check(
                'minimum ratio is maximized over all components',
                [r['max_relative'] for r in cuts['atoms']]
                == [
                    F(297, 64),
                    F(1161, 256),
                    F(3051, 512),
                    F(3267, 512),
                    F(28107, 4096),
                ],
            )
            checker.check(
                'actual fractional return needs additive price at named scales',
                all(r['F_lo'] > 2 * r['E_hi'] for r in prices['rows'][:3]),
            )
            checker.check(
                'corrected fractional covariance is positive with full futures',
                F(65141, 100) < center['rows'][0]['C_delta'][0]
                and center['rows'][0]['C_delta'][1] < F(65143, 100)
                and all(r['C_delta'][0] > 0 for r in center['rows']),
            )
        print(
            f'Component credit {q}x{c:+}: 4095 sources, '
            f'{cuts["complete"]} repeated, {cuts["unresolved"]} unresolved; '
            'complete tails enclosed; no uniform estimate certified.'
        )
    witness = json.loads(
        (Path(__file__).resolve().parents[1] / 'assets/pair_witnesses.json').read_text()
    )['norm']
    A = witness['A']
    _, atoms, _ = exits(3, 1, A)
    high, _, _ = exits(3, 1, 2 * A)
    checker.check(
        'fractional arbitrary-input norm exceeds four on eighteen labels',
        len(set(witness['old_exits'])) == 18
        and all(
            e in atoms and high[e] == witness['target'] for e in witness['old_exits']
        )
        and 18**2 * 10**3 > 63**3,
    )
