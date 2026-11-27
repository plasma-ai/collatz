"""Replay the mathematical scopes of lap repair and bounded-carry selection."""

from __future__ import annotations

import json
from fractions import Fraction as Q
from pathlib import Path

from . import (
    carry_height,
    common as C,
    label_permutations,
    lap_algebra,
    lap_controls,
    window_decode,
    window_search,
    window_witness,
)

ASSETS = Path(__file__).resolve().parents[1] / 'assets'


def data(name):
    return json.loads((ASSETS / name).read_text())


def algebra():
    results = lap_algebra.controls()
    expected = data('algebra_expected.json')
    C.need(len(results) == len(expected), 'all declared algebra controls')
    for row, wanted in zip(results, expected):
        for key, value in wanted.items():
            actual = list(row[key]) if key == 'word' else row[key]
            C.need(
                actual == value, 'exact algebra invariant: ' + row['name'] + ' ' + key
            )


def laps():
    results = lap_algebra.lap_repair()
    expected = data('lap_expected.json')
    for row, wanted in zip(results, expected):
        for key, value in wanted.items():
            C.need(row[key] == value, 'exact finite-lap repair invariant: ' + key)
    C.need(len(results) == len(expected) == 2, 'both retained modal controls')
    small = lap_controls.run()
    C.need(
        sum(r['repair'] == 'success' for r in small) == 10,
        'native self returns and both genuine target repairs',
    )
    failures = {r['name']: r['target_q'] for r in small if r['repair'] != 'success'}
    C.need(
        failures
        == {'five17 false ordinary target': 3, 'five1 false ordinary target': 7},
        'exact conductor failures block every finite-lap repair',
    )
    # A compact split with exposed coefficients, independent of the deterministic
    # interval selector used by lap_controls.repair.
    w, v = (1, 1, 5), (1, 3, 3)
    S, H = lap_algebra.prefixes(w), lap_algebra.prefixes(v)
    beta = {0: Q(187, 240), 2: Q(64, 5), 3: Q(8, 3)}
    X, Y = lap_algebra.literal(w, 5, 1), lap_algebra.literal(v, 5, 1)
    C.need(
        sum(z * Q(5) ** (-t) for t, z in beta.items()) == Q(21, 16),
        'compact dyadic slope',
    )
    C.need(Y[0] - Q(21, 16) * X[0] == Q(-1, 16), 'compact dyadic translation')
    for j in range(3):
        C.need(
            sum(z * Q(2) ** S(j - t) for t, z in beta.items()) == Q(2) ** H(j),
            'compact split preserves every exact window',
        )


def search():
    results = window_search.run()
    expected = data('window_counts.json')['lower_rank_search']
    C.need(len(results) == len(expected), 'complete declared lower-rank search domains')
    for row, wanted in zip(results, expected):
        for key, value in wanted.items():
            C.need(
                row[key] == value, 'lower-rank search count: ' + row['name'] + ' ' + key
            )


def decoder(full):
    window_witness.run()
    if not full:
        print('quick: sparse and factor coefficient searches omitted', flush=True)
        return
    counts = data('window_counts.json')
    for key in ('decoder_controls', 'decoder_retained'):
        for row in counts[key]:
            result = window_decode.run(
                row['name'],
                tuple(row['source']),
                row['m'],
                row['b'],
                factor=row['name'] == 'retained factor',
            )
            C.need(
                result['statistics'] == row['statistics'],
                'complete coefficient box: ' + row['name'],
            )


def height(full):
    window_witness.run()
    w, v = (1, 1, 3, 1, 1, 2, 1, 3), (1, 2, 2, 2, 1, 2, 1, 2)
    # Each solve checks full exact identities for its positive witness.
    cuts = range(8) if full else range(1)
    for i in cuts:
        result = label_permutations.solve(w, v[i:] + v[:i])
        C.need(
            result['statistics'] == {'permutations': 40320, 'positive_span_7': 1},
            'unique positive canonical permutation at each retained target cut',
        )
        C.need(
            result['witness']['rank_down'] and result['witness']['span'] == 7,
            'changed target lowers original primitive rank',
        )
    rotation = label_permutations.solve((1, 2, 1, 2, 1, 2, 2, 2), v)
    C.need(
        rotation['statistics'] == {'permutations': 40320, 'positive_span_0': 8},
        'source-rotation negative control',
    )
    C.need(
        rotation['witness']['is_source_rotation']
        and not rotation['witness']['rank_down'],
        'nonzero relation is not itself a changed cycle',
    )
    if not full:
        print(
            'quick: remaining target rootings and native full cells omitted', flush=True
        )
        return
    counts = data('window_counts.json')
    for key in ('height', 'height_negative'):
        for row in counts[key]:
            result = carry_height.run(
                row['name'], tuple(row['source']), row['m'], row['b']
            )
            C.need(
                result['statistics'] == row['statistics'],
                'complete same-count word/carry cell: ' + row['name'],
            )
