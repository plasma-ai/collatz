"""Check the signed-product and contraction witnesses and finite domains.

From the repository root:
  uv run --no-sync python wiki/theory/g0_cycles/unit_support/L7862_dense_rejected_products/evidence/main.py

Uses exact integers, fractions, finite groups and SymPy valuation lattices.
The default runs every recorded finite domain. Universal claims rest on
the written proofs; complete support enumerations consume author-recorded
L7856 conditionally. No private file, cache or saved success is an input.
"""

from __future__ import annotations

import json
import sys
import time
from pathlib import Path

from tools import Checker, evidence_parser
from util import (
    budgets,
    contractions,
    cycle_search,
    defect,
    dense,
    first_tests,
    selectors,
)


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    output = Path(__file__).resolve().parent / 'output'
    output.mkdir(exist_ok=True)
    jobs = {
        'conductor': first_tests.conductor,
        'window': first_tests.window_census,
        'seeds': first_tests.fixed_seed_tests,
        'two_seeds': first_tests.two_row_seeds,
        'selectors': selectors.run,
        'dense': dense.run,
        'contractions': contractions.run,
        'defect': defect.run,
        'budgets': budgets.run,
        'cycle_orbits': cycle_search.run_orbits,
        'cycle_words': cycle_search.run_words,
    }
    data = {}
    for name, run in jobs.items():
        started = time.monotonic()
        print('Recomputing ' + name, flush=True)
        data[name] = run()
        (output / (name + '.json')).write_text(
            json.dumps(data[name], indent=2, default=int) + '\n'
        )
        print(
            f'Completed {name} in {time.monotonic() - started:.1f} seconds', flush=True
        )
    expected = {
        'M5': (264, 20, 12),
        'M17': (74207, 234, 0),
        'F13': (2344, 56, 9),
        'F17': (6826, 252, 9),
        'F1': (42, 12, 12),
        'BAL65': (33787, 689, 0),
    }
    checker.check(
        'exact complete selector intervals',
        all(
            tuple(
                data['selectors'][name][key]
                for key in ['candidates', 'passed_mod_filter', 'accepted']
            )
            == counts
            and not data['selectors'][name]['new_eligible']
            for name, counts in expected.items()
        ),
    )
    expected_window = {
        'M5': (0, 0),
        'M17': (83, 3),
        'F13': (2, 0),
        'F17': (2, 0),
        'BAL65': (237, 0),
        'P143': (63, 2),
        'P2375': (3814, 8),
        'R47': (1, 0),
    }
    checker.check(
        'specified narrow-window valuation counts',
        all(
            tuple(data['window'][name]['boxes'][-1]['eligible_windows'][1000]) == counts
            for name, counts in expected_window.items()
        ),
    )
    checker.check(
        'one-row seed recipes give no new ordinary rows',
        all(not row['new_ordinary'] for row in data['seeds'].values()),
    )
    checker.check(
        'two-row seed recipes give no new ordinary rows',
        all(not row['new'] for row in data['two_seeds'].values()),
    )
    conductor = data['conductor']['M17']['prime_tests'][139]
    checker.check(
        'full conductor residue group and weight-one coset',
        conductor['group_size'] == conductor['weight_one_coset_size'] == 138,
    )
    d = data['dense']
    checker.check(
        'dense-lattice finite witness domain',
        d['tested_affine_vectors'] == 1089 and d['witness']['h'] == (48, -123, 76),
    )
    checker.check(
        'conditional complete ordinary-path support',
        d['complete_support']['values']
        == [1, 2, 3, 8, 31, 47, 71, 93, 107, 141, 213, 1457],
    )
    checker.check(
        'conditional whole source and seeded groups',
        list(d['group_census']['source']['parameters']) == [93, 141, 213]
        and list(d['group_census']['seeded']['parameters'])
        == [1, 2, 3, 8, 93, 141, 213],
    )
    cc = data['contractions']
    checker.check(
        'distinct-input product-balanced noncycle',
        cc['balanced_witness']['product_inputs'] == 33714505825
        and cc['balanced_witness']['escaping_primes'] == [59, 211, 491, 743],
    )
    checker.check(
        'full-support continuation can reach only the trivial cycle',
        cc['saturated_walk_143']['cycle'] == [1],
    )
    checker.check(
        'full-support generated graph can escape',
        cc['closed_source_7']['completed_walk']['rows'][-1]['escaping_primes'] == [137],
    )
    checker.check(
        'unit and nonunit-offset denominator controls',
        [r['denominator'] for r in data['defect']['records']] == [13, 47, 1, 1, 1, 1],
    )
    checker.check(
        'bounded closed-source orbit search finds no proper chord',
        data['cycle_orbits']['summary']['total_contractions'] == 0,
    )
    checker.check(
        'exact primitive-word search coverage',
        data['cycle_words']['words'] == 1173488
        and len(data['cycle_words']['cycles']) == 1
        and not data['cycle_words']['contractions'],
    )
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
