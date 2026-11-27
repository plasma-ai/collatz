"""Exact native admission controls and nonlinear product-code evidence.

From the repository root:
uv run --no-sync python -O wiki/research/g0_cycles/nonaffine_words/source_admission/evidence/main.py

Full and --quick replay the same finite domains. Dependencies: Python standard
library, tools.Checker, a C compiler with unsigned __int128, and the retained
native_traces arithmetic and 164-source bank. Inputs resolve from this file;
no scratch files or cached success records are read. All outputs and the C
binary are disposable in output/. The C loop has an exact capacity preflight
and fails on overflow. Other arithmetic uses unbounded integers and Fractions.
The proofs give the reductions; these finite checks do not prove ordinary
source coverage or supply an independent verification tier.
"""

import contextlib
import gc
import io
import json
import runpy
import sys
import time
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
OUT = HERE / 'output'
sys.path.insert(0, str(HERE / 'util'))


def need(value, message):
    if not value:
        raise ValueError(message)


def read(name):
    return json.loads((OUT / (name + '.json')).read_text())


def tables():
    f = read('first_tests')
    need(f['native_minimum']['least'] == [24, [[47, 24, 46]]], 'complete native-191 minimum')
    need(f['native_minimum']['maximum'] == 1519, 'native maximum')
    need(f['signed_folds']['counts']['zero_mass'] == 183 and
         f['signed_folds']['counts']['negative_return'] == 121, 'all 304 signed folds')
    need(f['boolean_fold']['counts'] == {
        'and_nonintegral': 768, 'or_negative': 768, 'xor_nonintegral': 750,
        'xor_admitted': 12, 'xor_negative': 6}, 'all Boolean cuts')
    m = read('minimum_search')
    need(m['cap'] == 160 and m['bound'] == 6725 and len(m['rows']) == 60,
         'entire specified native search')
    cycles = [(r['d'], c) for r in m['rows'] for c in r['cycles']]
    need(sum(r['P'] == 0 for r in m['rows']) == 18 and len(cycles) == 45,
         'finite native cycle classification')
    need([d for d, c in cycles if c['plus']] == [977, 1459, 2311, 2441], 'plus-linked minima')
    need(not any(c['high'] for _, c in cycles), 'no retained guarded minimum')
    r = read('fold_repairs')
    need(r['ramified']['tested'] == 1000 and r['ramified']['failures'] == 30,
         'complete ramified normalizer control')
    need(r['fourier']['norm'] == 2428309 and r['fourier']['trace_residue'] == 11,
         'norm cancellation without trace cancellation')
    u = read('unit_half_controls')
    need(len(u['cells']) == 246 and sum(c['words'] for c in u['cells']) == 8328025
         and not u['witnesses'], 'specified unit-half cells only')
    s = [r for r in read('same_exponent')['rows'] if r['run']]
    need(len(s) == 90 and sum(r['lower'] for r in s) == 58, 'source-selected exponent domain')
    need(all(r['g'] == 186793 for r in s), 'same cancelled conductor factor')
    need([sum(r['K2'] == k for r in s) for k in (1, 5, 15)] == [42, 16, 32], 'different landing periods')
    c = read('carry_folds')
    need(c['counts'] == {'sum_fractional': 678, 'average_fractional': 678,
         'sum_negative': 62, 'average_negative': 62, 'sum_integer': 28,
         'average_integer': 28}, 'complete cyclic-carry cut classification')
    need(read('carry_admission')['counts'] == {'nontrivial': 28, 'full_Dh': 28},
         'all admitted cuts have full half-determinant relaxation')
    m = read('midpoint_words')
    need(len(m['cells']) == 143 and not m['witnesses'], 'finite midpoint nonmembership')
    need(sum(c['counts']['words'] for c in m['cells']) == 2845265 and
         sum(c['counts'].get('plus_pairs', 0) for c in m['cells']) == 11781,
         'midpoint complete cell coverage')
    o = read('offset_obstruction')
    need(o['longest'] == [101, 13255] and o['largest_phase'] == 9038141 and
         o['checked_odd_seeds'] == 8320, 'bounded-code convergence input')
    p = read('product_codes')
    need(p['zero_offset']['counts'] == {'rows': 9, 'unit_factor': 9}, 'zero-offset controls')
    need(len(p['offset_bank']) == 164 and all(not r['counts'] for r in p['offset_bank']),
         'native bounded-offset initial tests')
    p = read('product_prefixes')
    need(p['states'] == 1077120 and p['counts']['rows'] == 17330 and
         len(p['longest']) == 4, 'bounded-offset literal prefixes')
    r = read('relative_product_graph')
    c = r['transients']['counts']
    need((c['states'], c['ok'], c['covered_x'], c['missing_x']) ==
         (2223127, 349829, 1970, 77), 'source-relative clocked finite domain')
    need(len(r['transients']['longest']) == 8, 'clocked prefix witness')
    u = read('unclocked_products')
    c = u['transients']['counts']
    need((c['states'], c['ok'], c['covered_x'], c['missing_x']) ==
         (215673, 68276, 473, 38), 'source-relative unclocked finite domain')
    need(len(u['transients']['longest']) == 8, 'unclocked prefix witness')
    need(all(not x.get('cycles') for x in r['controls'] + u['controls']),
         'complete control graphs have no closed state')
    q = read('unclocked_rational')
    need(q['counts'] == {'constraints': 241132, 'rational_discriminants': 40,
         'factor_height_rejection': 40} and not q['rows'], 'specified rational inverse window')


def main():
    evidence_parser(__doc__).parse_args()
    OUT.mkdir(exist_ok=True)
    checker = Checker()
    probes = ['first_tests', 'minimum_search', 'fold_repairs', 'word_controls',
              'unit_half_controls', 'same_exponent', 'backward_grafts',
              'carry_folds', 'carry_admissions', 'midpoint_words', 'product_codes',
              'offset_obstruction', 'product_prefixes', 'relative_product_graph',
              'unclocked_products', 'unclocked_rational']
    for probe in probes:
        start = time.monotonic()
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                runpy.run_path(str(HERE / 'util' / (probe + '.py')), run_name='__main__')
        except Exception as error:
            checker.check(probe, False, str(error))
            return checker.finish()
        checker.check(probe, True)
        print(f'{probe}: {time.monotonic()-start:.1f}s', flush=True)
        gc.collect()
    try:
        tables()
    except Exception as error:
        checker.check('fresh finite coverage', False, str(error))
    else:
        checker.check('fresh finite coverage', True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
