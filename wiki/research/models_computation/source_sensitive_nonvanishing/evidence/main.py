"""Exact finite evidence for source-sensitive nonvanishing.

Run: uv run --no-sync python wiki/research/models_computation/source_sensitive_nonvanishing/evidence/main.py
Default: every retained part. --part selects explicitly reduced coverage.
Integer/Fraction/python-flint arithmetic carries obligations. Floating logs
are diagnostics only. Expected full runtime: several minutes, one process.
No finite replay proves an infinite ordinary source or the open selectors.
"""
import contextlib
import importlib
import json
from pathlib import Path
import sys
import time

from tools import evidence_parser

BASE = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE / 'util'))
sys.set_int_max_str_digits(0)
from checks import CHECKER, require


def fixtures():
    import fixtures as f
    f.test1()
    eps = f.test3()
    f.test2(eps)
    f.test4(40)
    f.controls()
    a = f.OUT['test1']
    require(a['eps_word'] == '001' and a['Y0'] == 0 and a['r0'] == 0
            and a['r1'] == 128 and a['v2_r1'] == 7 and a['native'], 'direct zero fixture')
    a = f.OUT['test2']
    require(a['a'] == 1 and a['b_eq_minus_zeta0'] and a['a_zeta_plus_b'] == 0
            and a['M'] == 126, 'zeta zero fixture and exact precision')
    a = f.OUT['test3']
    require(a['native126'] and a['windows_distinct'] and a['all_cols_eq_t']
            and a['H'] == 251299856273 and a['twoH_lt_q6'] and a['src_form'] == 1
            and a['A'] == 115 and a['B_eq_minus_115v0'] and a['Av0_plus_B'] == 0
            and a['gcd'] == 115 and a['shortcut_steps_to_1'] == 887,
            'full retained gamma and original positive source')
    expected = {
        '3x-1@5': [5, 7, 10],
        '3x-1@17': [17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34],
        '5x+1@13': [13, 33, 83, 208, 104, 52, 26],
        '5x+1@17': [17, 43, 108, 54, 27, 68, 34],
    }
    for name, cycle in expected.items():
        require(f.OUT['controls'][name]['cycle'] == cycle, 'complete native control ' + name)
        require(f.OUT['controls'][name]['source_defect_a'] == 0,
                'native cycle has its full zero leading defect: ' + name)
    controls = f.OUT['controls']
    require(controls['quinary_short'] == {'110': (25, 8, 7), '101': (25, 8, 9)},
            'native short quinary deposits')
    require(controls['quinary_short_guards_mod8'] == {'110': [1], '101': [7]},
            'native short quinary guards')
    require(controls['quinary_7blocks'] ==
            {'1101110': (3125, 128, 1187), '1110110': (3125, 128, 1087)},
            'native quinary GE multipliers and offsets')
    require(all(controls[name]['P'] == 125 and controls[name]['Q'] == 128
                for name in ('5x+1@13', '5x+1@17')),
            'complete quinary control cycles are contracting')
    return f.OUT


def words():
    import fixtures as f
    result = f.test5()
    require(result['nwords'] == 8190 and result['native_fail'] == 0
            and result['min_Rstar_drop'] == 2 and result['min_Rstar'] == 317
            and result['liouville_checks'] == 548862, 'complete finite word and repetition coverage')
    # Use the complete unique inverse history, including earlier predecessors.
    import itertools
    for B in range(1, 13):
        for word in itertools.product((8, 9), repeat=B):
            start = f.least_t0(word)
            ts, ds = f.chain(start, B)
            while True:
                prev, digit = f.pred(ts[0])
                if prev is None:
                    break
                ts.insert(0, prev)
                ds.insert(0, digit)
            n = len(ds)
            a, b = 115 * ts[0] - ds[0], 115 * ts[-1] - ds[-1]
            rhs = sum((ds[i] - ds[i-1]) * 128**i * 243**(n-i)
                      for i in range(1, n) if ds[i] != ds[i-1])
            require(243**n*a - 128**n*b == rhs, 'signed S-unit identity at the full original root')
    import clock
    clock.main()
    return result


def height():
    import height as h
    exhaustive = h.exhaustive()
    require(sum(row['tested'] for row in exhaustive) == 4777,
            'complete minimum-recurrence height finite domain')
    return dict(exhaustive=exhaustive, structured=h.structured(),
                sources=h.source_branch(), frozen_gates=h.frozen_gates())


def cyclotomic():
    import cyclotomic as c
    import recurrences as r
    interleave = r.interleaving()
    require(not interleave['noncollision_failures'], 'interleaved finite noncollision witness')
    return dict(polynomials=c.cyclo_tests(), actual_interleave=c.actual_interleave(),
                finite_rigidity=c.finite_rigidity_repair(), interleaving=interleave)


def rigidity():
    import rigidity as r
    semigroup = r.semigroup()
    require(all(row['useful'] for sample in semigroup for row in sample['charts']),
            'all twelve semigroup chart inequalities')
    transformed = r.transformed_noncyclotomic()
    require(transformed['tested'] == 8000 and transformed['R4u_counterexample'] is None,
            'retained transformation first test has its stated finite outcome')
    return dict(semigroup=semigroup, transformed=transformed)


def separation():
    import separation as s
    a = s.seeds()
    require(all(not r['RS4_failures'] for r in a), 'finite fourfold separation test')
    require(sum(row['seeds'] for row in a) == 17062
            and sum(row['eligible'] for row in a) == 1235
            and sum(row['distinct_filters'] for row in a) == 58,
            'complete fourfold seed coverage')
    adverse = s.adverse()
    require(all(row['rejected_as_minimal_binary'] for row in adverse),
            'all retained unit-value adversaries fail binary Gram volume')
    return dict(seeds=a, adverse=adverse)


def filters():
    import filters as f
    return dict(filters=f.filter_replay(), controls=f.controls(),
                reset=f.full_reset(), delayed_overlap=f.delayed_indicator_overlap())


PARTS = ('fixtures', 'words', 'height', 'cyclotomic', 'rigidity', 'separation',
         'filters', 'charts', 'normal_indices', 'lattices', 'reentry',
         'carries', 'quotient_lifts', 'quotient_index', 'positive_selection',
         'endpoint_prices', 'staircases', 'boundary_content', 'switch_jumps',
         'completed_runs', 'affine_codes', 'bounded_run_words',
         'switch_compression', 'reset_uniform', 'reset_compression',
         'shadow_identities', 'triple_code', 'shadow_returns', 'collision_rates',
         'sourcewise_height', 'transport_prices', 'coupled_prefixes', 'periodic_prices')


def main():
    parser = evidence_parser(__doc__, quick=False)
    parser.add_argument('--part', choices=PARTS)
    args = parser.parse_args()
    output = BASE / 'output'
    output.mkdir(exist_ok=True)
    for name in ((args.part,) if args.part else PARTS):
        start = time.monotonic()
        with (output / (name + '.txt')).open('w') as log:
            with contextlib.redirect_stdout(log):
                result = globals()[name]() if name in globals() else importlib.import_module(name).main()
        if result is not None:
            (output / (name + '.json')).write_text(json.dumps(result, indent=2, default=str) + '\n')
        print(f'{name}: checked ({time.monotonic() - start:.1f}s)', flush=True)
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
