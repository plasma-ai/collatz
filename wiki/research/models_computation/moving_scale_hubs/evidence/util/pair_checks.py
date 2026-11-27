"""Fixed-source quadratic checks; no uniform supplier or tier is certified.

All paths start below 4096. Ternary paths resolve by repetition; quinary paths
may stop on first crossing 2^22, with an explicit complete-future remainder.
The exact input witnesses are resolved from this module's evidence directory.
"""

from __future__ import annotations

import json
from fractions import Fraction as F
from pathlib import Path

from . import (
    complete_pairs,
    finite_pair_budget,
    finite_potential,
    pair_intervals,
    record_controls,
    root_flux_pairs,
)
from .exit_partitions import exits
from .pair_resolvent import T


def check(checker):
    witness = json.loads(
        (Path(__file__).resolve().parents[1] / 'assets/pair_witnesses.json').read_text()
    )
    checker.check('fixed original-source domain', witness['source_cutoff'] == 4096)
    checker.check(
        'exact exponent margins', 12**4 > 32 * 5**4 and 12**16 < 2**21 * 5**16
    )
    for q, c in [(3, 1), (3, -1), (5, 1)]:
        full = complete_pairs.solve(q, c)
        budget = finite_pair_budget.solve(q, c)
        finite = finite_potential.solve(q, c)
        flux = root_flux_pairs.solve(q, c)
        checker.check(
            f'complete pair certificates for {q}x{c:+}',
            [r['A'] for r in full['rows']] == witness['scales']
            and [r['A'] for r in finite['rows']] == witness['scales'][:-1]
            and len(budget['rows']) == len(flux['rows']) == 4,
        )
        checker.check(
            f'original trajectory coverage for {q}x{c:+}',
            full['complete'] + full['unresolved'] == 4095
            and (
                full['unresolved'] == 0
                if q == 3
                else (full['complete'], full['unresolved']) == (407, 3688)
            ),
        )
        if (q, c) == (3, 1):
            checker.check(
                'exact coherent complete pair weights',
                [r['Q_lo'] / r['E'] for r in full['rows']]
                == [F(x) for x in witness['plus_Q_weights']],
            )
            checker.check(
                'actual future direct-source price exceeds current price',
                full['rows'][0]['direct_future'][1]['direct_pair_cost'] == 6925
                and 6925 > 8 * 256,
            )
            first = budget['rows'][0]
            checker.check(
                'complete positive merger and covariance witness',
                first['M'] == F(129625855, 145152)
                and first['C'] == F(1044319, 192)
                and first['Z'] == F(7256813, 972),
            )
            checker.check(
                'root-corrected covariance is not nonpositive',
                all(r['Cdelta'] > 0 and r['Croot'] > 0 for r in flux['rows']),
            )
            checker.check(
                'finite residue square scope',
                all(r['Zdelta'] < 4 * r['A'] for r in flux['rows']),
            )
            root = flux['rows'][0]['positive_witness']
            checker.check(
                'named root-corrected component',
                [root[k] for k in ['B', 'target', 'L', 'N', 'V', 'R', 'roots', 'delta']]
                == [512, 593, 51, 35, 86, 34, 1, 16],
            )
            newborn = first['newonly_witness']
            checker.check(
                'exact newborn-only heavy component',
                newborn['B'] == witness['new_only']['B']
                and newborn['target'] == witness['new_only']['target']
                and newborn['original_sources'] == witness['new_only']['sources'],
            )
        print(
            f'Pair scope {q}x{c:+}: 4095 original sources; '
            f'{full["complete"]} completed, {full["unresolved"]} unresolved; '
            f'finite heavy/drift constant {finite["finite_panel_constant"]}.'
        )

    n = witness['norm']
    A = n['A']
    _, atoms, _ = exits(3, 1, A)
    next_labels, _, _ = exits(3, 1, 2 * A)
    checker.check(
        '18 distinct actual exits share one completed return',
        len(set(n['old_exits'])) == 18
        and all(e in atoms and next_labels[e] == n['target'] for e in n['old_exits']),
    )
    checker.check('arbitrary-input norm of four is false', 1 + T * 18 == F(17, 2) > 4)
    light = witness['old_light']
    A = light['A']
    _, atoms, _ = exits(3, 1, A)
    next_labels, _, _ = exits(3, 1, 2 * A)
    checker.check(
        'old light atoms merge into a heavy destination',
        all(
            len(atoms[e]) == v <= 4 and next_labels[e] == light['target']
            for e, v in light['atoms']
        )
        and sum(v for _, v in light['atoms']) == 7 > 4,
    )
    intervals = pair_intervals.compute()
    checker.check(
        'exact all-interval finite optimum and coherent minimizer',
        intervals[0]['finite_optimal_QP_K'] == '500183/5824'
        and intervals[0]['witness'] == [512, 4096]
        and intervals[0]['scalar_weights'] == witness['optimal_scalar_weights']
        and all(r['finite_optimal_QP_K'] == '0' for r in intervals[1:]),
    )
    controls = record_controls.compute()
    checker.check('declared parity-window coverage', len(controls['windows']) == 36)
    expected = {
        (3, 1): [2, 8, 14, 47],
        (3, -1): [8, 9, 24, 39],
        (5, 1): [60, 127, 254, 512],
    }
    for qc, counts in expected.items():
        rows = [
            r for r in controls['windows'] if (r['q'], r['c']) == qc and r['k'] == 28
        ]
        checker.check(
            f'exact finite dip-free word counts for {qc}',
            [r['dipfree'] for r in rows] == counts,
        )
    checker.check(
        'variable endpoint overshoot retained',
        [(r['y'], r['z']) for r in controls['crossings'][:2]]
        == [(27, 890), (31, 1079)],
    )
    checker.check(
        'nested-floor countermodel and all-odd family coverage',
        len(controls['nested']) == 4 and len(controls['products']) == 5,
    )
