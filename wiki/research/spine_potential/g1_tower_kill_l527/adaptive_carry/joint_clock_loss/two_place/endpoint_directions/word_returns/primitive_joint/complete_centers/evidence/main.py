"""Verify complete rational-center minima and the exact representation controls.

All theorem checks use integer or Fraction arithmetic. Floating logarithms
are diagnostics, except comparisons of two evaluations of the same finite
logarithmic identity; those comparisons do not decide a finite minimum.
The default run checks all declared cases; it proves no cofinal supplier.
"""
from __future__ import annotations

import json
import sys
import traceback
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent.parent / 'packet_trees/evidence/util'))
sys.path.insert(0, str(HERE / 'util'))
import common as co
import center_grid
import complete_grid
import source_lattice
import series_controls
import prefix_centers
import representation_controls
from paths import OUT


def pinned_minima():
    rows = {r['name']: r for r in json.loads((OUT / 'complete_grid.json').read_text())}
    expected = {
        'content_27': (7, 7, 27, 17, 320416, '1', '53/76'),
        'chronology_379': (95, 1, 29, 14, 2657280, '-51/173', '-5/32'),
        'prefix_first_4099': (1025, 1, 37, 17, 328746816, '-1', '-23/608'),
    }
    for name, pin in expected.items():
        row = rows[name]
        best = row['best']
        co.require((row['M'], row['m'], row['N'], row['S'], best['W'], best['q0'], best['qj']) == pin,
                   'complete original-row minimum: ' + name)
        co.require(best['W'] < row['threshold'], 'minimum lies in the proved complete cover')
    for name in ('regular_ramp', 'shallow_burst', 'source_lattice_507'):
        row = rows[name]
        co.require(row['M'] + 1 >= row['threshold'] and row['best'] is None,
                   'original source price excludes a cheap center: ' + name)
    co.require(sum(r['stats']['grid_tuples'] for r in rows.values()) == 1951784,
               'complete divisor-grid tuple count')
    co.require(sum(r['stats']['rational_pairs'] for r in rows.values()) == 1063542,
               'complete reduced rational-pair count')
    co.require(sum(r['stats']['cheap'] for r in rows.values()) == 6641,
               'complete below-threshold witness count')
    co.require(sum(r['stats']['extra_cheap'] for r in rows.values()) == 1396,
               'complete witnesses with extra shared denominator')


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    verdict = Checker()
    try:
        OUT.mkdir(exist_ok=True)
        co.require(len(co.records()) == 10, 'ten original histories replayed with every letter')
        center_grid.run()
        complete_grid.main()
        pinned_minima()
        source_lattice.main()
        series_controls.series_and_discrepancy()
        prefix_centers.run()
        representation_controls.run()
        co.require(3**5 < 2**8 and 3**60 < 2**99 < 5**60,
                   'local-clock rational bound and ternary-positive closing sign')
        verdict.check('all retained exact and finite diagnostic obligations', co.checker.passed)
        print('Underlying checks:', co.checks_performed)
    except Exception:
        traceback.print_exc()
        verdict.check('portable evidence execution', False)
    return verdict.finish()


if __name__ == '__main__':
    sys.set_int_max_str_digits(1000000)
    raise SystemExit(main())
