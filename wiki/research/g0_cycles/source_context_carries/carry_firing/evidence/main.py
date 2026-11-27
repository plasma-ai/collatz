"""Replay the declared stable-carry, firing and source-rotation experiments.

From the repository root run:
uv run --no-sync python -O wiki/research/g0_cycles/source_context_carries/carry_firing/evidence/main.py

The default and --quick run the same complete domains. Inputs resolve from
assets/ and all products go to ignored output/. Integer/Fraction arithmetic
is exact; the retained affine feasibility domains additionally use Z3 and
SymPy from the locked repository environment. Expected runtime is a few
minutes, dominated by the stable-carry census and affine feasibility checks.
Every stage is executed afresh and failure propagates under python -O.
Finite experiments do not prove ordinary profile selection or cycle exclusion.
The general results have separate mathematical proofs; these are author checks.
"""
import contextlib
import importlib
import json
import sys
import time
from fractions import Fraction
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "util"))
from locations import ASSETS, OUTPUT


def read(stem):
    return json.loads((OUTPUT / (stem + ".json")).read_text())


def stable_spans(checker):
    from stable_span import run, columns
    from stable_carries import source, require
    import sympy as sp

    rows = {r['name']: r for r in read('stable_carries')}
    results = []
    for name in ('bad40', 'relation40'):
        for extra, cap in (((), None), ((-1,), None), ((-1, 2), None),
                           ((-1, 2, -2, 3, -3), 3)):
            result = run(rows[name], extra=extra, cap=cap, timeout=120000)
            results.append(result)
            checker.check('complete stated stable span: ' + name + ' ' + str(extra),
                          result['status'] == 'unsat', result['status'])
    (OUTPUT / 'stable_span_decisions.json').write_text(json.dumps(results, indent=2) + '\n')
    witness = json.loads((ASSETS / 'full_span_target.json').read_text())
    row = rows['one7_two10']
    require(witness['word'] == row['word'], 'retained full-span source word')
    cols = columns(row, ())
    matrix = sp.Matrix([[v[i] for v, _ in cols] for i in range(len(row['word']))])
    checker.check('whole stable span has rank seventeen', matrix.rank() == 17)
    values = [Fraction(witness['coefficients'].get(label, '0')) for _, label in cols]
    checker.check('retained full-span coefficients',
                  all(sum(v[i]*a for (v, _), a in zip(cols, values))
                      == 2**h-1 for i, h in enumerate(witness['height'])))
    fs = [e + witness['height'][(i + 1) % len(row['word'])] - witness['height'][i]
          for i, e in enumerate(row['word'])]
    require(fs == witness['target_word'] and min(fs) >= 1, 'retained full-span target word')
    _, target = source(fs)
    c = witness['native_forcing']
    checker.check('retained native full-span witness',
                  all((c*y).denominator == 1 for y in target)
                  and c*min(target) == int(witness['native_target_minimum']) == 2349557)


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    stages = ('stable_carries', 'stable_pair_types', 'affine_pairs',
              'integer_neighbors', 'neighbor_catalog', 'lifted_targets',
              'checkpoint_paths', 'unit_paths', 'carry_checks',
              'rotation_integer_spans', 'rotation_pair_spans',
              'rotation_triple_spans', 'rotation_checks')
    for stage in stages:
        begin = time.monotonic()
        print('Running ' + stage, flush=True)
        with (OUTPUT / (stage + '.log')).open('w') as log:
            with contextlib.redirect_stdout(log):
                importlib.import_module(stage).main()
        checker.check('fresh exact replay: ' + stage, True)
        print('Completed ' + stage + ' in ' + str(round(time.monotonic()-begin, 2)) + 's', flush=True)
    rows = {r['name']: r for r in read('stable_carries')}
    expected = {'small122': (6,3,2,1), 'small11222': (19,10,3,0),
                'one7_two10': (25,1,0,0), 'bad40': (5,0,0,0),
                'relation40': (8,2,0,0), 'graph306': (962,0,0,0),
                'tall1224': (810,0,0,0)}
    checker.check('complete stable-carry domains', set(rows) == set(expected)
                  and all(tuple(rows[n][k] for k in ('fixed_count','mersenne_count','legal_count','success_count')) == v
                          for n,v in expected.items()))
    pairs = {r['name']: r for r in read('stable_pair_types')}
    checker.check('all graph306 stable pairs obstructed',
                  pairs['graph306']['pairs_with_replacement'] == 463203
                  and pairs['graph306']['AP_ruled_out'] == 463203)
    affine = read('affine_pairs')
    checker.check('all remaining affine pairs obstructed',
                  len(affine) == 180 and all(r['status'] == 'unsat' for r in affine))
    neighbors = read('integer_neighbors')
    checker.check('complete binary integer-neighbour domain',
                  neighbors['small_source_count'] == 211 and not neighbors['small_hits']
                  and all(not r['hits'] for r in neighbors['guard_neighbours']))
    catalog = read('neighbor_catalog')
    checker.check('complete small composition domain and three neighbours',
                  len(catalog['cells']) == 18 and sum(r['words'] for r in catalog['cells']) == 119518
                  and len(catalog['witnesses']) == 3
                  and all((r['K'],r['A']) == (10,16) for r in catalog['witnesses']))
    paths = read('checkpoint_paths')
    checker.check('complete prescribed-load checkpoint search',
                  sum(r['checked_checkpoints'] for r in paths) == 11450765
                  and sum(len(r['hits']) for r in paths) == 153
                  and all(not r['hits'] for r in paths if r['name'] != 'small122'))
    unit = read('unit_paths')
    checker.check('every unit state at paid loads', len(unit) == 12
                  and all((r['hit'] is not None) == (r['name'] == 'small122') for r in unit))
    spans = read('rotation_pair_spans')
    checker.check('complete real pair-envelope domains',
                  sum(r['counts']['spans'] for r in spans) == 1995
                  and sum(r['counts']['normalized_pivots'] for r in spans) == 1865749
                  and all(r['counts'].get('strict_rational',0) == 0 for r in spans))
    triples = read('rotation_triple_spans')
    checker.check('complete consecutive triple spans',
                  sum(r['counts']['consecutive_triples'] for r in triples) == 105
                  and {r['name']:r['counts'].get('strict_native',0) for r in triples}
                  == {'small122':3,'small11222':0,'one7_two10':0,'bad40':0,
                      'relation40':0,'five13':0,'five17':3})
    cross = read('rotation_checks')
    checker.check('separate full small-height and local checks',
                  (cross['nullspace_families'],cross['direct_normalized_height_masks'],
                   cross['ordinary_local_pairs'],cross['strict_crossings']) == (27,12279,81216,76)
                  and cross['positive_control_minimum'] == 19)
    print('Running retained stable-span decisions', flush=True)
    stable_spans(checker)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
