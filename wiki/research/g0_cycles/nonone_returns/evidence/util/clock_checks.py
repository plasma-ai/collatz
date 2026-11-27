"""Exact next events, complete rational calibrations and finite cap diagnostics."""

import json
from fractions import Fraction as F
from pathlib import Path

from .clock_probes import data, fixed, native, next_events, run as orbit
from .order_witnesses import require


def run():
    events = next_events()
    require(events['ordinary_checks'] == 432, 'complete ordinary next-event domain')
    special = next(row for row in events['shadows'] if row['r'] == 254)
    require(special['ell'] == 11, 'valuation-guess counterexample')
    p = [0, 2, 2, 1, 0, 2]
    for r, expected, pre in (
        (1, (31, 51), 2313),
        (2, (39, 65), 674),
        (3, (47, 79), 5565),
    ):
        bare = p + [0] * (2 * r) + [2] * (r + 1)
        row = orbit(bare, F(14), F(1))
        require(
            row['result'] == 'cycle'
            and (row['Kp'], row['Ap']) == expected
            and row['preT'] == pre
            and row['same_slope'],
            'bare-family complete rational return',
        )
        guard = [2] * (6 * r + 10) + [0] + bare
        k, a, _ = data(guard)
        require(
            (k, a) == (32 * r + 65, 50 * r + 101) and 3**k > 2**a,
            'guarded word is not a positive closed lap',
        )
        repaired = guard + [1] * ((-sum(guard)) % 6)
        zeros = 0
        while 3 ** data(repaired)[0] > 2 ** data(repaired)[1]:
            repaired.append(0)
            zeros += 1
        require(
            zeros == {1: 2, 2: 4, 3: 5}[r], 'least positive residual zero completion'
        )
        for slope, offset in (
            (F(14), F(1)),
            (F(34), F(3)),
            (F(17, 2187), F(13556, 2187)),
        ):
            row = orbit(repaired, slope, offset)
            require(
                row['result'] == 'cap' and row['capT'] == 20000,
                'declared finite nonreturn only',
            )
    labels = [0, 0] + [2] * 5 + [1, 1]
    for i in range(len(labels)):
        row = orbit(labels[i:] + labels[:i], F(34), F(3), 50000)
        require(
            row['result'] == 'cycle'
            and (row['Kp'], row['Ap']) == (150, 240)
            and row['rank_target'] == [90, 45]
            and row['same_slope'],
            'all nine U entry cuts retain primitive lap ratio five',
        )
    assets = Path(__file__).resolve().parents[1] / 'assets/r_return_words.json'
    for fixture, low in zip(json.loads(assets.read_text()), (-490, -1680, -181)):
        c, r = int(fixture['c']), int(fixture['r'])
        labels = [2] * r + [1, 1] + [0] * c
        require(fixed(labels) == F(fixture['source_w']), 'retained R entry source cut')
        row = orbit(labels, F(17, 2187), F(13556, 2187), 50000)
        require(
            row['result'] == 'cycle'
            and row['clock_range'] == [low, 0]
            and row['same_slope']
            and (row['Kp'], row['Ap']) == data(labels)[:2],
            'R finite preperiod and bounded tail clock',
        )
    x, y = F(23, 5), F(1, 5)
    for _ in range(3):
        x, _ = native(x)
    y, _ = native(y)
    require(x == F(23, 5) and y == F(1, 5), 'same denominator with different slopes')
