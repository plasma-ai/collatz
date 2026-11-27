"""Check primitive-center transport, renewal and fixed-residual certificates.

The default regenerates every required output before checking its consequences.
Exact integer/Fraction decisions certify the declared finite domains only.
Floating logarithms report diagnostics; they certify no infinite supplier.
"""
from __future__ import annotations

import json
import runpy
import sys
import traceback
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
BASE = HERE.parent.parent
OUT = HERE / 'output'
sys.path.insert(0, str(BASE / 'packet_trees/evidence/util'))
sys.path.insert(0, str(BASE / 'complete_centers/evidence/util'))
import common as co


def read(name):
    return json.loads((OUT / (name + '.json')).read_text())


def check_results():
    first = read('first_tests')
    transport = first['transport']
    fields = ('pairs', 'edges', 'zero_targets', 'even_denominators',
              'ternary_cancellations', 'fully_prepaid_edges')
    co.require(tuple(transport[k] for k in fields) ==
               (1440, 22045, 151, 20487, 870, 596), 'exact transport domains')
    co.require(first['dual']['density_control'] == dict(N=12, classes=30, total=4096),
               'complete triangular toll-box count')
    lattice = read('lattice_search')
    co.require(tuple(sum(r[k] for r in lattice) for k in
                     ('candidates', 'positive', 'six_units', 'floor')) ==
               (46860, 1735, 6, 0), 'specified finite lattice coefficient boxes')
    joint = read('joint_transport')
    co.require(joint['algebra_checks'] == 4350 and len(joint['comparisons']) == 9,
               'joint transport exact domain')
    co.require(sum(r['joint_attains_global'] for r in joint['comparisons']) == 5 and
               sum(r['fixed_source_attains_global'] for r in joint['comparisons']) == 1,
               'full-price fixed and jointly recentered comparisons')
    rays = read('ray_refresh')
    co.require(rays['algebra_checks'] == 18843 and len(rays['complete']) == 9,
               'fresh Euclidean renewal domains')
    co.require(sum(r['attains_global'] for r in rays['complete']) == 4,
               'Euclidean renewal attains four next complete minima')
    units = read('unit_refresh')
    co.require(units['small_exhaustive_checks'] == 360,
               'independent raw-unit progression checks')
    primitive = read('primitive_refresh')
    co.require(primitive['representation_checks'] == 8037 and
               primitive['small_exhaustive_checks'] == 80,
               'all-content adjugate checks and independent envelope checks')
    co.require(sum(e['cells'] for r in primitive['full'] for e in r['envelopes']) ==
               23676990, 'complete clock/sign cells for fixed residuals')
    expected = {
        ('content_27', 1): (11, 144, 144, -1),
        ('content_27', 2): (15, 936, 680, 5),
        ('content_27', 3): (20, 24624, 5760, 5),
        ('content_27', 4): (27, 1018720, 320416, 527),
        ('chronology_379', 2): (19, 19392, 7680, 5),
        ('chronology_379', 3): (29, 11031552, 2657280, 5),
        ('prefix_first_4099', 2): (21, 60534, 30780, 5),
        ('prefix_first_4099', 3): (25, 841320, 164160, 5),
        ('prefix_first_4099', 4): (37, 1045206720, 328746816, 527),
    }
    co.require(len(primitive['comparisons']) == len(expected), 'all complete comparisons')
    for row in primitive['comparisons']:
        unit = row['primitive_unit_best']['center']
        best = row['global_best']['center']
        co.require((row['N'], unit['W'], best['W'], best['Q']) ==
                   expected[(row['name'], row['p'])], 'unit versus global complete minimum')
        if (row['name'], row['p']) == ('content_27', 2):
            co.require((unit['q0'], unit['qj'], best['q0'], best['qj']) ==
                       ('5/9', '8/13', '1', '17/12'), 'explicit omitted-content witnesses')
            rep = row['primitive_unit_best']['representation']
            co.require((rep['a'], rep['b'], rep['content'], rep['raw_residual']) ==
                       (373, -384, 11, 11), 'unit optimum requires primitive content')
    raw = next(r for r in units['complete'] if (r['name'], r['p']) == ('content_27', 2))
    co.require(raw['paid_best']['W'] == 1008, 'raw-unit minimum misses primitive-unit minimum')
    alignment = read('refresh_alignment')
    co.require(alignment['checks'] == 103, 'all maximizing cores and specified three scales')
    co.require(3**60 < 2**99 < 5**60, 'ternary-positive closing sign control')


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    verdict = Checker()
    try:
        OUT.mkdir(exist_ok=True)
        co.require(len(co.records()) == 10, 'ten unchanged ordinary integer histories')
        for name in ('first_tests', 'lattice_search', 'joint_transport', 'ray_refresh',
                     'unit_refresh', 'primitive_refresh', 'refresh_alignment'):
            print('Checking', name, flush=True)
            runpy.run_path(str(HERE / 'util' / (name + '.py')), run_name='__main__')
        check_results()
        verdict.check('all declared finite controls and exact identities', co.checker.passed)
        print('Underlying checks:', co.checks_performed)
    except Exception:
        traceback.print_exc()
        verdict.check('portable evidence execution', False)
    return verdict.finish()


if __name__ == '__main__':
    sys.set_int_max_str_digits(1000000)
    raise SystemExit(main())
