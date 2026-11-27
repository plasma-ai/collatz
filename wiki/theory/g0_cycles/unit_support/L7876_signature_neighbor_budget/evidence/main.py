"""Recompute signature budgets, signed cosets and elementary counterexamples.

From the repository root:
  uv run --no-sync python <this evidence directory>/main.py

The default run covers every declared finite domain. All-product completeness
is conditional on L7856's finite Pell reduction; finite identities and searches
are exact without that premise. Fresh output is never a required saved input.
"""

from __future__ import annotations

import json
import time
from pathlib import Path

from util import (
    checks,
    higher_signed,
    inverse_labels,
    multi_arc,
    orientation_height,
    period_pullback,
    signed_closure,
    witnesses,
)

from tools import Checker, evidence_parser


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    root = Path(__file__).resolve().parent / 'output'
    root.mkdir(exist_ok=True)
    jobs = [
        ('signature and cyclic parity budgets', checks.main),
        ('disconnected selectors and shared chords', multi_arc.main),
        ('conditional full coset reconstruction', inverse_labels.main),
        ('both-sign triple closures', signed_closure.main),
        ('orientation and height search', orientation_height.main),
        ('inverse-period integrality', period_pullback.run),
        ('both-sign five-factor closure', lambda: higher_signed.run(3)),
        ('both-sign seven-factor closure', lambda: higher_signed.run(4)),
        ('literal witnesses and joint bounds', witnesses.main),
    ]
    for name, job in jobs:
        start = time.monotonic()
        print('Recomputing ' + name, flush=True)
        job()
        print(f'Completed {name} in {time.monotonic() - start:.2f} seconds', flush=True)

    def read(name):
        return json.loads((root / (name + '.json')).read_text())

    checker = Checker()
    for name, expected in {
        'T1': (1, 1, 0),
        'M5': (2, 0, 2),
        'M17': (64, 2, 11),
        'F13': (4, 3, 0),
        'F17': (4, 3, 0),
        'R47': (8, 0, 0),
        'P7': (4, 4, 0),
        'P7_four': (8, 5, 1),
        'P7_full': (32, 7, 2),
        'P31': (4, 3, 0),
        'P143': (16, 6, 0),
    }.items():
        data = read(name)
        checker.check(
            name + ': complete conditional coset count',
            (
                data['parity_classes'],
                len(data['accepted']['1']),
                len(data['accepted']['-1']),
            )
            == expected,
        )
    data = read('multi_arc')
    checker.check(
        'all 1352078 long-path selectors, with both boundary factors',
        data['long_path']['tested'] == 1352078 and not data['long_path']['accepted'],
    )
    cycles = data['cyclic_disconnected']
    checker.check(
        'all 35212 eligible disconnected selectors on 39 rational words',
        len(cycles) == 39
        and sum(row['candidates'] for row in cycles) == 35212
        and all(not row['accepted'] for row in cycles),
    )
    checker.check(
        'complete finite shared-chord census',
        sum(row['shared'] for row in data['shared_chords'].values()) == 33928
        and sum(row['accepted'] for row in data['shared_chords'].values()) == 3,
    )
    data = read('checks')
    checker.check(
        'cyclic weighted jump-set counts',
        [
            data['cyclic_block_budget'][str(k)]['budget_if_k_or_A_odd']
            for k in range(2, 8)
        ]
        == [2, 10, 32, 116, 332, 1086],
    )
    checker.check(
        'correct conditional prime-width union-bound thresholds',
        list(data['correct_width_threshold'].values())
        == [2, 3, 5, 9, 21, 41, 80, 198, 394],
    )
    counts = read('orientation_height')['positive_path_search']['counts']
    checker.check(
        'complete orientation and height search domain',
        (
            counts['paths'],
            counts['candidates'],
            counts['accepted'],
            counts['negative'],
            counts['new_to_path_below_path_min'],
        )
        == (6666, 4993274, 5879, 3583, 4),
    )
    data = read('period_pullback')
    controls = [row for name, row in data.items() if name != 'positive_tail']
    checker.check(
        '130 phase-seed trials: twenty fixed and 110 nonintegral',
        sum(len(row['fixed_lifts']) for row in controls) == 20
        and sum(row['rejected_nonfixed_count'] for row in controls) == 110
        and all(not row['nonfixed_integer_lifts'] for row in controls),
    )
    checker.check(
        'bounded arity does not classify all signed products',
        read('P2375_both')['stages'] == [7]
        and all(
            read('P2375_signed_arity_' + str(a))['stages'] == [7, 8] for a in (5, 7)
        ),
    )
    data = read('witnesses')
    checker.check(
        'joint conditional bounds on all reconstructed fixtures',
        all(
            row['positive'] + row['negative'] <= row['joint_bound']
            for row in data.values()
            if 'joint_bound' in row
        ),
    )
    witness = data['new_to_path_below_path_min']
    checker.check(
        'new input below every source state, with explicit successor leakage',
        witness['output']['n'] == 527
        and min(witness['source_states']) == 695
        and witness['following_new_primes'] == [1187],
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
