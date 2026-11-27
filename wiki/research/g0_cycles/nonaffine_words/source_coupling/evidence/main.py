"""Exact source-coupling controls and finite native supplier tests.

Run from the repository root:
uv run --no-sync python -O wiki/research/g0_cycles/nonaffine_words/source_coupling/evidence/main.py

Full and --quick have identical coverage. Standard-library exact integers and
Fractions, tools.Checker, and the sibling native_traces evidence are required.
All inputs resolve relative to these files. The default replays the compact
controls, two specified half-source families, residue and Farey tests, native
height/time failures, finite signed graphs, and the bounded 24917/40/64 cell.
Outputs are disposable; every required table is regenerated before checking.
This is author evidence, not independent review or ordinary source coverage.
"""

import contextlib
import gc
import io
import json
import runpy
import sys
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
OUT = HERE / 'output'
sys.path.insert(0, str(HERE / 'util'))


def need(condition, message):
    if not condition:
        raise ValueError(message)


def read(name):
    return json.loads((OUT / (name + '.json')).read_text())


def check_tables():
    expected = {
        'retained164': [12, 52, 2, 98],
        'generated5313': [2426, 2345, 57, 485],
    }
    keys = [
        'equal_antipodal,skew_antipodal,nonantipodal',
        'skew_antipodal,nonantipodal',
        'equal_antipodal,nonantipodal',
        'nonantipodal',
    ]
    for name, counts in expected.items():
        result = read(name)
        need([result['counts'][key] for key in keys] == counts, 'complete pair classification')
        need(all(not row['unresolved'] for row in result['rows']), 'no unresolved exhausted class')
    need(len(read('small_native_sources')) == 94, 'deterministic small native set')
    result = read('n2')
    need((result['n'], result['success'], result['unresolved']) == (3, 2, 0), 'three-block controls')
    result = read('n3')
    need(result['counts'] == {
        'sources': 53, 'synchronised_1': 77,
        'weighted_candidates': 1078, 'synchronised_2': 4,
    }, 'dyadic residue candidate domain')
    need(len(result['passes']) == 9 and all(
        row['m'] == 3 and all(y == str(row['d']) for y in row['ys'])
        for row in result['passes']), 'all nine accepted rows are distinguished fixed points')
    result = read('residue_weights')
    need(result['counts'] == {'sources': 55, 'candidates': 2091, 'literal_trivial': 10},
         'mixed residue repair domain and failure')
    result = read('n4')
    need(result['n'] == 18 and all(not p.get('hits') for row in result['rows'] for p in row['parents']),
         'Farey regrouping has no literal target in the specified domain')
    need(read('height164')['counts'] == {'success': 163, 'failure': 1}, 'retained height trap')
    need(read('height5313')['counts'] == {'success': 5272, 'failure': 41}, 'generated height trap')
    result = read('excursions')
    need(len(result) == 42 and all(row['unresolved'] == 0 for row in result), 'all excursion seeds close')
    need(sum(row['maximum_descent'] is None for row in result) == 5, 'five complete maximum failures')
    need(all(row['original_rank_descent'] is not None for row in result), 'original rank remains supplied')
    result = read('cell_24917_40_64')
    need(result['counts'] == {'success': 16}, 'entire specified high-minimum cell')
    need([row['minimum'] for row in result['sources']] == [
        77003, 88267, 95915, 117707, 119863, 122971, 125047, 129259,
        132779, 147059, 165979, 168379, 169435, 172147, 179371, 210227,
    ], 'specified source minima')
    result = read('one_lap')
    need([row['counts'] for row in result] == [
        {'success': 161, 'horizon_failure': 3},
        {'success': 5181, 'horizon_failure': 132},
    ], 'one-source-period failures')
    result = read('one_lap_repairs')
    need(len(result) == 135 and all(row['least_return'] is not None for row in result),
         'every time-bound failure has a free return')
    need(max(row['least_return']['first_return'] for row in result) == 168, 'largest least return')
    need(all(row['least_return']['first_return'] <= 5*len(row['word']) for row in result),
         'finite five-period observation only')
    for filename, states in [('repair_graph', 199521), ('signed_graph', 395462)]:
        result = read(filename)
        need(len(result) == 9, 'nine graph controls')
        source = next(row for row in result if row['name'] == 'half24917')
        need(source['B'] == 106900033183055, 'safe target height bound')
        last = source['rows'][-1]
        need(last['bank_size'] == states and not last['good'], 'complete bounded expression bank failure')
        need([(c['K'], c['M']) for c in last['cycles']] == [(1, 24917), (40, 6942865)],
             'only distinguished fixed point and source cycle')


def main():
    evidence_parser(__doc__).parse_args()
    OUT.mkdir(exist_ok=True)
    checker = Checker()
    probes = [
        'compact_controls', 'pair_classes', 'numeric_tests', 'residue_weights',
        'height_supplier', 'excursions', 'half_source_census', 'repair_graph',
        'signed_graph', 'one_lap', 'native_controls',
    ]
    for probe in probes:
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                runpy.run_path(str(HERE / 'util' / (probe + '.py')), run_name='__main__')
        except Exception as error:
            checker.check(probe, False, str(error))
            return checker.finish()
        checker.check(probe, True)
        gc.collect()
    try:
        check_tables()
    except Exception as error:
        checker.check('fresh exact tables', False, str(error))
    else:
        checker.check('fresh exact tables', True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
