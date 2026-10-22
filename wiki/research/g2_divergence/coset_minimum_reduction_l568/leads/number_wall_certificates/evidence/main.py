#!/usr/bin/env python3
"""Exact first-pair number-wall coding diagnostic, at author-recorded standing.

From the repository root: uv run --no-sync python <this path> [--quick].
The default checks target rows 0..32, columns [64,2112), q=8,16,32 and
square radii 1..8, both signs separately and jointly without a sign label.
--quick checks rows 0..8, columns [64,96), q=8, radii 1,2,8. Both modes
retain the full recorded digit returns and the fixed interior controls.

Arithmetic: stdlib integers and Fraction, plus tools.Checker/evidence_parser.
Inputs: the live L568 CSV's anchor convention and assets/controls.json.
Walls are direct pivot-safe Bareiss determinants, cached by identical matrices;
field frame identities do not generate them. Each rational/F2 frame branch
is checked only on its complete support; absent branches are printed.

Expected successful outcome: every tested coding is rejected by an exact
repeated-input/different-output witness. A missed witness, invalid input,
inexact division, or failed field identity exits nonzero, also under -O.
No process deadline or cached success is used. See _index.md for measured
cost, exact halos, finite alphabets, source indexing and mathematical limits.
"""

from __future__ import annotations

import csv
import json
from pathlib import Path
from time import perf_counter

from tools import Checker, evidence_parser

from util.coding import fixed_collisions, test_coding
from util.frames import field_checks
from util.walls import Determinants, Wall, determinant_controls, make_stream, require, symbol, wall_controls


EVIDENCE = Path(__file__).resolve().parent
TABLE = EVIDENCE.parents[5] / 'theory/g2_divergence/L568_coset_minimum_reduction/evidence/windowed_table_independent/windowed_table.csv'


def emit(kind: str, data: dict) -> None:
    print(json.dumps({'kind': kind, **data}, sort_keys=True), flush=True)


def anchors(controls: dict, checker: Checker) -> list[dict]:
    with TABLE.open(newline='') as handle:
        rows = list(csv.DictReader(handle))
    selected = [row for row in rows if int(row['D']) in (5, 13, 7153)]
    require(len(selected) == 6, 'live table must supply precisely six requested anchor rows')
    results = []
    for anchor in controls['anchors']:
        require(abs(2 ** anchor['A'] - 3 ** anchor['K']) == anchor['D'], 'conductor mismatch')
        for sigma, name in ((1, 'positive'), (-1, 'negative')):
            matches = [row for row in selected if int(row['D']) == anchor['D'] and int(row['sign']) == sigma]
            require(len(matches) == 1, 'missing or duplicate rung/sign table row')
            row = matches[0]
            expected = {
                'A': anchor['A'], 'K': anchor['K'], 'D_prev': anchor['D_previous'],
                'anchor_three_exponent': 0, 'window_offset': 0, 'window_length': 200000,
                'period_if_detected': anchor['return'], 'effective_window_length': anchor['return'],
            }
            require(all(int(row[key]) == value for key, value in expected.items()),
                    f'table convention/parameter mismatch at {anchor["D"],sigma}')
            base = sigma * pow(anchor['D_previous'], -1, anchor['D']) % anchor['D']
            require(base == anchor[name], 'canonical base mismatch')
            results.append({**anchor, 'sign': sigma, 'base': base})
    require(abs(2 ** 3 - 3 ** 2) == controls['anchors'][0]['D_previous'] == 1,
            'D=5 preceding-conductor convention failed')
    checker.check('live table: beta=0 three-exponent coordinate and all six anchors', True)
    return results


def alignment(streams: dict, controls: dict, through: int, checker: Checker) -> None:
    v, r, u = (8, 5), (5, 3), (11, 7)
    error = lambda p: 2 ** p[0] - 3 ** p[1]
    det = lambda a, b: a[0] * b[1] - a[1] * b[0]
    require(tuple(u[i] + r[i] for i in range(2)) == tuple(2 * x for x in v), 'turn relation failed')
    require(abs(det(v, r)) == abs(det(v, u)) == 1 and det(v, r) == -det(v, u),
            'unimodular turn hypotheses failed')
    eps = 1 if error(tuple(v[i] + u[i] for i in range(2))) > 0 else -1
    eta = 1 if error(r) > 0 else -1
    phase, beta_prime = -(v[0] + u[0]), r[1]
    require((eps, eta, phase, beta_prime) == (-1, 1, -19, 3), 'turn parameters changed')
    for control in controls['collisions']:
        sigma = control['target_sign']
        sigma_prime = sigma * eps * eta
        source = streams[13, sigma_prime]
        g = source.base * pow(3, beta_prime, 13) * pow(2, phase, 13) % 13
        direct = -sigma * eps * pow(3, -v[1], 13) * pow(error(u), -1, 13) % 13
        require(sigma_prime == -sigma and g == direct == control['transported_base'],
                'held within-modulus transport formula failed')
        require(pow(3, beta_prime, 13) == 1, 'beta shift does not disappear at this modulus')
        transported = make_stream(13, g, 12, through, checker)
        require(all(transported.digit(n) == source.digit(n + 19) for n in range(12)),
                'inverse-doubling digit shift must be n+19')
        checker.check(f'target sign {sigma:+d}: g={g}, within-modulus digit shift +19', True)
    emit('alignment', {
        'v': v, 'r': r, 'u': u, 'eps': eps, 'eta': eta, 'beta': 0,
        'sigma_prime': '-sigma', 'beta_prime': beta_prime, 'phase': phase,
        'proved_coordinate_identity': 'theta^g_n = theta^(b_13(-sigma))_(n+19)',
        'tested_cross_modulus_hypothesis': 'source sign -sigma at (m,n+19) predicts target sign sigma at (m,n)',
        'affine_source_to_target': '(m,l) -> (m,l-19)',
        'cross_modulus_identification': 'candidate, not supplied by the coordinate identity',
    })


def run(quick: bool, checker: Checker) -> None:
    started = perf_counter()
    last_row, start, stop = (8, 64, 96) if quick else (32, 64, 2112)
    radii, qs = ((1, 2, 8), (8,)) if quick else (tuple(range(1, 9)), (8, 16, 32))
    radius = max(radii)
    # The common rectangle includes the full source-patch halo, plus two
    # additional wall rows/columns for frame inspection. No implicit wrap in
    # the window census: a clipped component stays excluded.
    low, high = start - radius - 2, stop + 19 + radius + 2
    wall_last, wall_first = last_row + radius + 2, -max(radius, 2)
    digit_low, digit_high = low - wall_last, high + wall_last
    controls = json.loads((EVIDENCE / 'assets/controls.json').read_text())
    anchor_rows = anchors(controls, checker)
    emit('parameters', {
        'mode': 'quick_reduced' if quick else 'full', 'R_0': last_row, 'q': qs, 'radii': radii,
        'target_columns_half_open': [start, stop], 'target_rows_inclusive': [0, last_row],
        'source_patch_columns_half_open': [start + 19 - radius, stop + 19 + radius],
        'source_patch_rows_inclusive': [-radius, last_row + radius],
        'all_wall_columns_half_open': [low, high], 'all_wall_rows_inclusive': [wall_first, wall_last],
        'determinant_digit_halo_half_open': [digit_low, digit_high],
        'streamed_positive_digit_intervals': {
            anchor['D']: [0, max(anchor['return'], digit_high)] for anchor in controls['anchors']
        },
        'negative_columns': 'periodic extension after checked state return; no minimal-period claim',
        'negative_rows': 'S[-1,n]=1; S[m,n]=0 for m<-1',
        'alphabet_F2': 'parity only, without exact-zero flag or valuation',
        'alphabet_A_q': '(x mod 2^q, min(v2(x),q), x==0); zero valuation slot q',
        'alphabet_cardinality_upper_bound': '2^(q+1)*(q+1)',
        'integer_values': 'retained exactly in memory; never used as a finite alphabet',
        'count_convention': 'conflicting later observations differ from the first output for that input',
        'rung_independence': 'untested: one informative pair',
    })
    cache, streams, walls = Determinants(), {}, {}
    determinant_controls(cache, checker)
    for q in qs:
        require(symbol(0, q) == (0, q, True) and
                symbol(1 << q, q) == (0, q, False) and
                symbol(-(1 << (q + 1)), q) == (0, q, False),
                'finite alphabet lost the exact-zero distinction or valuation cap')
    checker.check('finite alphabets distinguish exact zero from a nonzero multiple of 2^q', True)
    for anchor in anchor_rows:
        d, sigma = anchor['D'], anchor['sign']
        streams[d, sigma] = make_stream(d, anchor['base'], anchor['return'], digit_high, checker)
        emit('anchor', {**anchor, 'rational_input': f'-{anchor["base"]}/{d}',
                        'period_status': 'return checked; minimality not asserted'})
    alignment(streams, controls, digit_high, checker)
    for key, stream in streams.items():
        build_started = perf_counter()
        wall = Wall.build(stream, key[1], low, high, wall_last, wall_first, cache)
        walls[key] = wall
        controls_result = wall_controls(wall, cache, checker)
        emit('wall', {
            'wall': wall.label, 'seconds': perf_counter() - build_started,
            'controls': controls_result, 'period_zero_row_bound': stream.period,
            'nonzero_counts_by_nonnegative_row': [sum(x != 0 for x in row) for row in wall.rows],
            'distinct_exact_values': len(wall.valuations),
            'largest_finite_v2': max(v for v in wall.valuations.values() if v is not None),
            'determinant_cache_cumulative': dict(cache.stats),
        })
    fixed_collisions(walls, controls, qs, radii, checker, emit)
    for wall in walls.values():
        for binary in (False, True):
            emit('frames', field_checks(wall, binary, qs, checker))
    results = test_coding(walls, last_row, start, stop, qs, radii, checker, emit)
    expected_tests = (len(qs) + 1) * len(radii) * 3
    checker.check('all declared alphabets, radii and sign cases executed', len(results) == expected_tests)
    emit('conclusion', {
        'tested_codings': len(results), 'verdict': 'all declared position-free direct codings rejected',
        'seconds': perf_counter() - started, 'determinants': dict(cache.stats),
        'standing': 'author-recorded finite evidence; no independent review',
        'untested': ['other alignments', 'independently supplied substitution state',
                     'absolute-position colors', 'rung independence', 'carry-sensitive replacement rules',
                     'NW-TO-WCM', 'inventory theorem', 'G2 prime', 'm=92 bridge'],
        'post_mortem': 'period-12 repetition makes the exact source patches identical; larger patches of the same data cannot distinguish the control columns',
        'next_test': 'specify independent state or coordinates, then distinguish the same two columns before a larger experiment',
    })


def main() -> int:
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    try:
        run(args.quick, checker)
    except (ValueError, ArithmeticError, KeyError, OSError, TypeError) as error:
        checker.check('complete exact instrument', False, f'{type(error).__name__}: {error}')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
