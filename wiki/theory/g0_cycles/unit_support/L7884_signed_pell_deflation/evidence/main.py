"""Recompute literal deflations, exact exchange controls and conditional closures.

Run from the repository root. The universal conclusions use the written
proofs. All-height support completeness depends on L7856 section 3; the
M17 coset closure additionally takes L7878's conditional complete list.
No cached output or private scratch input is read. Guards survive python -O.
"""

from __future__ import annotations

import contextlib
import json
from pathlib import Path

from util import deflation, exchange

from tools import Checker, evidence_parser


def main() -> int:
    """Rebuild every retained domain and check its stated scope."""
    evidence_parser(__doc__, quick=False).parse_args()
    output = Path(__file__).resolve().parent / 'output'
    output.mkdir(exist_ok=True)
    check = Checker()
    guarded = False
    try:
        exchange.require(False, 'deliberate guard check')
    except AssertionError:
        guarded = True
    check.check('exact guards survive optimization', guarded)
    with (output / 'details.txt').open('w') as log, contextlib.redirect_stdout(log):
        ordinary = exchange.run()
        reductions = deflation.run()
    (output / 'exact.json').write_text(
        json.dumps(
            {'exchanges': ordinary, 'deflations': reductions}, indent=2, default=str
        )
        + '\n'
    )
    check.check(
        'square split finite domains and both output signs',
        [
            (
                ordinary['square_counts'][m]['tested'],
                ordinary['square_counts'][m]['hits'],
                ordinary['square_counts'][m]['positive'],
                ordinary['square_counts'][m]['negative'],
            )
            for m in (3, 5)
        ]
        == [(3334, 38, 19, 19), (4001, 36, 18, 18)],
    )
    check.check(
        'all declared coupled transfer and phase domains',
        [
            (r['tested'], r['accepted'], r['phase_tested'], r['mixed_integral'])
            for r in ordinary['coupled']
        ]
        == [
            (4, 2, 28, 0),
            (625, 1, 2793, 0),
            (16, 2, 28, 0),
            (81, 5, 117, 0),
            (81, 5, 117, 0),
        ],
    )
    check.check(
        'complete declared doubled-word composition domains',
        [(r['tested'], len(r['classes'])) for r in ordinary['censuses']]
        == [(10, 1), (203490, 1), (84, 1), (1287, 2)],
    )
    check.check(
        'literal seventh-factor output escapes triple closure',
        str(ordinary['root_lattice']['witness_ratio']) == '50/51'
        and len(ordinary['root_lattice']['box_rows']) == 5,
    )
    check.check(
        'direct signed Pell domain and positive index-five witness',
        reductions['direct_cases'] == 736
        and reductions['large']['index'] == 5
        and reductions['large']['child'] == {'n': 7, 'c': 1, 'a': 1, 'v': 11},
    )
    check.check(
        'all declared lost-prime polynomial tests',
        len(reductions['lost_prime_tests']) == 120
        and all(
            min(r['missing_prime_residuals']) > 1
            for r in reductions['lost_prime_tests']
        ),
    )
    check.check(
        'conditional complete alternating closures',
        [
            (
                r['name'],
                [len(s['accepted']) for s in r['snapshots']],
                r['full_eligible'],
            )
            for r in reductions['closures']
        ]
        == [
            ('T1', [1, 2], 2),
            ('F1', [2, 3], 3),
            ('P65_two', [2, 3], 11),
            ('P85_one', [1, 2, 3, 5], 5),
            ('P13_two', [2, 3, 4], 4),
            ('P31_three', [3], 5),
            ('F13', [3], 11),
            ('F17', [3], 7),
        ],
    )
    check.check(
        'new individual direction versus paired mean escape',
        [r['all_same_mean'] for r in reductions['mean_tests']]
        == [False, False, True, True, False],
    )
    check.check(
        'conditional M17 list has only one nonfundamental row',
        [(r['n'], r['index']) for r in reductions['m17'] if r['index'] > 1]
        == [(4961, 2)],
    )
    print(
        'Full-support closure completeness remains conditional on the stated premises.'
    )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
