"""Recompute accepted-loop, cyclic-selector and prime-signature evidence.

From the repository root:
  uv run --no-sync python wiki/theory/g0_cycles/unit_support/L7867_accepted_loop_descent/evidence/main.py

Exact integers, fractions and rational valuation-matrix ranks. Every recorded
finite domain runs by default; ordinarily only a few seconds are needed. Universal statements rest
on the written proofs. No counting theorem, private file or saved output is an
input. The programs write their complete fresh results under ignored output/.
"""

import json
import time
from pathlib import Path

from util import (
    affine_support,
    arc_powers,
    chord_search,
    cycle_rank,
    defect_system,
    first_tests,
    line_test,
    rank_budget,
    raw_graphs,
    ray_budget,
)

from tools import Checker, evidence_parser


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    root = Path(__file__).resolve().parent / 'output'
    root.mkdir(exist_ok=True)
    jobs = [
        ('signed products', first_tests.all_tests),
        ('cyclic arcs', arc_powers.main),
        ('accepted graphs', raw_graphs.main),
        ('short chords', chord_search.test),
        ('rank counterexample', rank_budget.main),
        ('compressed defects', defect_system.main),
        ('signature budget', ray_budget.main),
        ('coefficient lines', line_test.main),
        ('cycle rank', cycle_rank.main),
        ('affine support', affine_support.main),
    ]
    for name, job in jobs:
        begin = time.monotonic()
        print('Recomputing ' + name, flush=True)
        job()
        print(f'Completed {name} in {time.monotonic() - begin:.2f} seconds', flush=True)

    def read(name):
        return json.loads((root / (name + '.json')).read_text())

    checker = Checker()
    scans = read('first_tests')
    expected = {
        'T1': (1, 1, 0),
        'M5': (4, 2, 0),
        'M17': (7875, 11, 4),
        'F13': (18, 3, 0),
        'F17': (18, 3, 0),
        'F1': (4, 2, 0),
        'path7': (1686, 7, 1),
        'path31': (37080, 9, 1),
        'path55': (37080, 10, 2),
        'path95': (37080, 9, 1),
        'path143': (365, 6, 1),
        'path2375': (7875, 8, 1),
        'R47': (80, 0, 0),
    }
    checker.check(
        'complete stated weight-one coefficient boxes',
        all(
            (scans[n]['checked'], scans[n]['distinct'], len(scans[n]['new'])) == v
            for n, v in expected.items()
        ),
    )
    arc = read('arc_powers')
    checker.check(
        'cyclic arc selector domains and finite null result',
        all(
            arc[n]['selectors'] == v and not arc[n]['accepted']
            for n, v in {
                'T1': 0,
                'M5': 6,
                'M17': 196,
                'F13': 24,
                'F17': 24,
                'F1': 6,
                'R47': 32,
            }.items()
        ),
    )
    checker.check(
        'noncyclic boundary factor retained',
        arc['path_boundary']['boundary'] == '143/137',
    )
    defects = read('defect_system')
    loops = [z for values in defects['path_loops'].values() for z in values]
    checker.check(
        'all fifteen retained proper-loop records fail the height condition',
        len(loops) == 15
        and all(z['height_obstruction'] and not z['integral'] for z in loops),
    )
    checker.check(
        'complete control row permutations',
        all(
            tuple(
                defects['permutations'][n][key]
                for key in ['total', 'integral', 'proper_integral']
            )
            == v
            and len(defects['permutations'][n]['normalized_cycles']) == 1
            for n, v in {
                'M5': (2, 2, 0),
                'M17': (5040, 840, 833),
                'F13': (6, 6, 3),
                'F17': (6, 6, 3),
            }.items()
        ),
    )
    ranks = read('rank_budget')
    checker.check(
        'signed-product coordinates escape the source scalar span',
        ranks['path143']['coordinate_rank'] == 8
        and ranks['path143']['union_coordinate_rank'] == 9
        and ranks['separating_character']['new_character'] == -1,
    )
    rays = read('ray_budget')
    checker.check(
        'exact pair-rank budgets on every finite fixture',
        all(v['observed_pair_rank'] <= v['pair_rank_bound'] for v in rays.values()),
    )
    lines = read('line_test')
    checker.check(
        'specified line domains',
        sum(z['lines'] for z in lines.values()) == 1152
        and max(z['max_hits'] for z in lines.values()) == 2,
    )
    cyclic = read('cycle_rank')
    checker.check(
        'rank-two controls preserved',
        cyclic['M5']['ratio_rank'] == 2
        and cyclic['F1']['ratio_rank'] == 2
        and cyclic['Q7']['ratio_rank'] == 2
        and not cyclic['Q7']['ordinary_integer_unit'],
    )
    checker.check(
        'two-row unit-3 classification',
        [v['word'] for v in cyclic['positive_unit_two_row_words'] if v['integral']]
        == [[2, 2]],
    )
    checker.check('affine block support comparison', len(read('affine_support')) == 94)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
