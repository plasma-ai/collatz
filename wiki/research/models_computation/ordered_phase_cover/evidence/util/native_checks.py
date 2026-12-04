"""Finite obligations for native residue windows; no uniform count is assumed."""

from __future__ import annotations

import json
import math

from util import (
    end_diagnostics as diagnostic,
    end_models as models,
    end_numerator as full,
    end_phases as phase,
    end_small_checks as small,
    residue_cubes as cube,
)
from util.core import numerators, require as req


def native_controls():
    cases = [
        ([2], 3, 1, '1', 0),
        ([1, 2], 3, -1, '5', 0),
        ([1, 1, 1, 2, 1, 1, 4], 3, -1, '17', 0),
        ([1, 1, 5], 5, 1, '13', 0),
        ([1, 3, 3], 5, 1, '17', 0),
        ([1, 1, 3], 3, 1, '19/5', 3),
        ([1, 3], 3, 1, '5/7', 2),
    ]
    for w, m, c, h, outside in cases:
        row = phase.native_both(w, m, c)
        req(
            row['h'] == h and row['phase_lifts_outside'] == outside,
            'native minimum and joined integer-lift scope',
        )
    for name, g, M, n in [('wide_word', 1, 35, 22), ('prime_word', 929, 29, 19)]:
        w = json.loads((full.EV / 'assets' / f'{name}.json').read_text())['word']
        D, C = numerators(w)
        req(len(w) == 306 and sum(w) == 485, 'complete retained word')
        req(all(math.gcd(D, c) == g for c in C), 'full conductor gcd at every phase')
        row = phase.native_both(w, 3, 1)
        req(
            (row['gcd'], row['M'], row['n'], row['phase_lifts_outside'])
            == (g, M, n, 306),
            'every exact long rational phase differs from its interval CRT lift',
        )


def forward_and_stopping():
    row = cube.repairs()
    req(
        [z['count'] for z in row['prefix_decoder']] == [0, 0, 10, 2, 0],
        'every declared native minimum agrees with the independent decoder',
    )
    req(
        [z['high_density_residues'] for z in row['all_height'][:4]]
        == [4, 64, 1024, 9949],
        'exhaustive stopping-subset bijections and exact density counts',
    )
    req(
        [z['profiles_tested'] for z in row['basin_bound']] == [2, 4, 4],
        'complete small and declared mechanical-response comparisons',
    )


def forward_windows(quick):
    rows = cube.mitm(quick)
    expected = [0, 0] if quick else [0, 0, 0, 0, 8, 0]
    req(
        [z['number_of_candidate_minima'] for z in rows] == expected,
        'fixed forward precisions have the declared exact survivor counts',
    )


def numerator_joins(quick):
    cells = [
        (41, 65, 5, 2),
        (306, 485, 14, 11),
        (15601, 24727, 267, 264),
        (190537, 301994, 3532, 6889),
    ]
    for r, A, L, R in cells[:2] if quick else cells:
        row = full.check(full.data(r, A))
        req(
            (row['left'], row['right'], row['intersection']) == (L, R, 0),
            'same-integer native numerator join',
        )
        print('  numerator join:', r, A, row['width'], L, R, 0, flush=True)
    for name, counts in [('wide_word', (4, 3)), ('prime_word', (0, 1))]:
        w = json.loads((full.EV / 'assets' / f'{name}.json').read_text())['word']
        _, C = numerators(w)
        rot = C.index(min(C))
        w = w[rot:] + w[:rot]
        row = full.check(full.data(len(w), sum(w), w))
        req(
            (row['left'], row['right']) == counts and row['intersection'] == 0,
            'entire declared one-level long-word family has no integer endpoint join',
        )


def phase_joins(quick):
    cells = [
        (17, 27, 21, 14, 17, 2),
        (41, 65, 57, 26, 30, 0),
        (306, 485, 489, 231, 51, 0),
        (15601, 24727, 12346, 7379, 81, 0),
        (190537, 301994, 469218, 267002, 109, 0),
    ]
    for r, A, left, right, classes, independent in cells[:3] if quick else cells:
        z = phase.phase_join(r, A)
        req(
            (
                z['left_union'],
                z['right_union'],
                z['signatures'],
                z['uncorrelated_join'],
                z['correlated_join'],
            )
            == (left, right, classes, independent, 0),
            'all-phase join with one rank, starting level and integer',
        )
        req(
            z['disjoint_native_ends'],
            'finite tests use disjoint ends of the original word',
        )
        if r == 17:
            req(
                [x['x'] for x in z['uncorrelated_points']] == [107, 281],
                'explicit points lost when common rank and level are enforced',
            )
        if r in (17, 41):
            actual, _ = diagnostic.native_decode(
                r, A, z['M'], z['n'], z['low'], z['high']
            )
            req(
                actual == set(z['points']),
                'independent literal forward/backward integer decoder',
            )
        print('  phase join:', r, A, z['M'], z['n'], left, right, 0, flush=True)


def reciprocal_tests(quick):
    cells = [(41, 65, 1, 2), (306, 485, 2, 8), (15601, 24727, 2, 32)]
    for r, A, maximum, model_count in cells[:2] if quick else cells:
        z = full.data(r, A)
        n = len(z['ids'])
        for i in range(n):
            k = n - 1 - i
            req(z['ids'][i] + z['ids'][k] == r + 1, 'time reflection')
            req(z['ps'][i] + z['ps'][k] == A - 1, 'binary reflection')
            req(z['qs'][i] + z['qs'][k] == r - 3, 'ternary reflection')
        row = diagnostic.translation(z)
        req(
            row['max_translated_window'] == maximum,
            'exact maximum over all translated windows',
        )
        fake = dict(z)
        h0 = z['hi'] + (1 - z['hi'] % 2)
        fake['C'], fake['hi'] = fake['D'] * h0, h0
        fake['lo'] = max(3, -(-(fake['C'] - fake['U']) // fake['D']))
        req(
            h0 in full.check(fake)['survivors'],
            'explicit non-native anchor countermodel',
        )
        row = models.model(r, A)
        req(row['cluster'] == model_count, 'crowded reciprocal-weight countermodel')
        print(
            '  native / relaxed translated maximum:',
            r,
            maximum,
            model_count,
            flush=True,
        )
    req(models.decoder_test()['survivors'] == 0, 'complete paired middle decoder')


def elementary_diagnostics():
    small.counterexample()
    small.invariance()
    small.bridge()
    rows = cube.collisions()
    req(
        [z['max_window'] for z in rows[:-1]] == [2, 3, 10],
        'exact circular collision counts',
    )
    req(rows[-1]['Dirichlet_kernel'] == -1, 'unweighted Fourier kernel is not positive')


def tests(quick):
    return [
        ('native two-end controls and complete rational witnesses', native_controls),
        (
            'native decoding, stopping subsets and periodic comparison',
            forward_and_stopping,
        ),
        ('fixed forward residue windows', lambda: forward_windows(quick)),
        ('full-numerator same-integer endpoint joins', lambda: numerator_joins(quick)),
        ('rank-correlated all-phase joins', lambda: phase_joins(quick)),
        (
            'exact reflected coefficients, decoder and relaxation countermodels',
            lambda: reciprocal_tests(quick),
        ),
        (
            'counterexamples, invariance scope and explicit cutoff overlap',
            elementary_diagnostics,
        ),
    ]
