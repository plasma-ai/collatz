"""Recompute the integer counts, signed-product witnesses and finite comparisons.

Run from the repository root:
  uv run --no-sync python wiki/theory/g0_cycles/unit_support/L7856_integer_neighbor_count/evidence/main.py

Uses exact integers, fractions, polynomial algebra and valuation matrices.
The default recomputes every stated finite domain, including all final
triple/five-factor closure checks. It reads no cached result. Disposable
certificates are written only to evidence/output/. The universal count and
fixed-template theorems rely on their written proofs, not these finite tests.
No cycle-forced growth statement or independent verification tier follows.
"""

from __future__ import annotations

import importlib
import json
import sys
import time
from pathlib import Path

from util import checks

from tools import Checker, evidence_parser

MODULES = [
    'completion_tests',
    'pell_count',
    'ternary_tests',
    'literal_closure',
    'product_lattice',
    'cyclic_transport',
    'template_tests',
    'quintic_tests',
    'closure_repairs',
]
EVIDENCE_DIR = Path(__file__).resolve().parent


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    check = Checker()
    data = {}
    output = EVIDENCE_DIR / 'output'
    output.mkdir(exist_ok=True)
    for name in MODULES:
        started = time.monotonic()
        print(f'Recomputing {name}...', flush=True)
        module = importlib.import_module('util.' + name)
        before = checks.COUNT
        result = module.run(data)
        data[name] = json.loads(json.dumps(result, default=int))
        (output / (name + '.json')).write_text(json.dumps(data[name], indent=2) + '\n')
        check.check(name + ': nonempty exact obligations', checks.COUNT > before)
        print(
            f'Completed {name} in {time.monotonic() - started:.1f} seconds.', flush=True
        )
    count = data['pell_count']
    expected = {
        '2': 1,
        '2,3': 4,
        '2,3,5': 10,
        '2,3,5,7': 23,
        '2,3,5,7,11,13,17': 108,
        '2,3,5,11,13,83': 36,
        '2,3,5,17,43': 20,
    }
    check.check(
        'complete integer-neighbor counts',
        all(count[s]['count'] == n for s, n in expected.items()),
    )
    check.check('minimal-unit screen domain', count['minimal_lemma_checks'] == 7170)
    triples = data['literal_closure']
    sizes = {
        'T1': 1,
        'M5': 2,
        'M17': 11,
        'F13': 3,
        'F17': 3,
        'F1': 2,
        'path143': 6,
        'path55': 31,
    }
    check.check(
        'eligible triple fixed points',
        all(
            triples[s]['complete'] and len(triples[s]['values']) == n
            for s, n in sizes.items()
        ),
    )
    check.check(
        'new contiguous triple',
        data['ternary_tests']['contiguous_witness']['triple'] == 4521,
    )
    prod = data['product_lattice']
    group_sizes = {
        'T1': (1, 1),
        'M5': (4, 2),
        'F13': (3, 3),
        'F17': (3, 3),
        'F1': (3, 2),
        'path7': (22, 7),
        'path35': (3, 2),
        'path65': (5, 3),
    }
    check.check(
        'all-product group classifications',
        all(
            (
                len(prod[s]['all_product_parameters']),
                len(prod[s]['eligible_parameters']),
            )
            == n
            for s, n in group_sizes.items()
        ),
    )
    check.check(
        'eligible group sets equal their triple closures',
        all(not prod[s]['beyond_ternary'] for s in group_sizes),
    )
    check.check(
        'primitive gaps do not force a neighbor',
        not prod['primitive_gap_ideal']['complete_integer_parameters'],
    )
    rational = data['cyclic_transport']['R47_division_saturation']
    check.check(
        'rational source division saturation',
        rational['universe']['count'] == 42 and not rational['all_integer_parameters'],
    )
    transport = data['cyclic_transport']
    check.check(
        'all cyclic triple shifts fail nontrivial transport',
        all(
            not transport[s]['nontrivial_fully_integral_triple_shifts']
            for s in ['T1', 'M5', 'M17', 'F13', 'F17', 'F1']
        ),
    )
    check.check(
        'four M17 starts have a failed shift',
        len(transport['M17']['integral_start_with_failed_shift']) == 4,
    )
    check.check(
        'ordinary shifted pair is nonintegral',
        transport['ordinary_shift_failure'][1]['parameter'] == '13287/2',
    )
    templates = data['template_tests']
    check.check(
        'ordinary five-factor witness', templates['new_row'] == [3214483, 1, 4821725]
    )
    check.check(
        'complete template exception family',
        len(templates['integer_family']) == 16
        and len(templates['ineligible_pairs']) == 16,
    )
    check.check(
        'polynomial counterexample screen domain', templates['polynomial_tests'] == 372
    )
    closures = data['closure_repairs']
    check.check(
        'complete five-factor closures',
        all(
            closures[s]['complete']
            and len(closures[s]['values']) == n
            and not closures[s]['cycles']
            for s, n in {'path55': 46, 'path95': 56, 'seven_rows': 8}.items()
        ),
    )
    check.check(
        'full final closure checks retained',
        all(
            closures[s]['full_final_check']['triples']
            for s in ['path55', 'path95', 'seven_rows']
        ),
    )
    check.check(
        'final five-factor comparison domains',
        [
            closures[s]['full_final_check']['quintic_candidates_tested']
            for s in ['path55', 'path95', 'seven_rows']
        ]
        == [12026293, 32681850, 1610],
    )
    check.check(
        'seven-factor comparison',
        not closures['seventh_test']['outputs']
        and closures['seventh_test']['tested'] == 8428,
    )
    return check.finish()


if __name__ == '__main__':
    sys.exit(main())
