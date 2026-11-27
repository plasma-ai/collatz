"""Exact finite evidence for joint literal renewal and its envelope failure.

Full mode reconstructs both required rolling banks, all-endpoint selectors,
the complete declared pivot/level components, and the retained five-step
path. Quick mode omits the rolling-bank, all-endpoint selector, and
integer-only all-row floor enumerations. Arithmetic is integral or Fraction;
no cached success is read.
See the adjacent evidence scope page for domains and limits.
Dependencies: Python standard library and repository tools helpers.
Expected runtime: roughly 1-2 minutes full, several seconds quick, on one CPU.
"""

import contextlib
import io
import json
import runpy
import sys
from fractions import Fraction as F
from pathlib import Path

from tools import Checker, evidence_parser

BASE = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE / 'util'))
import literal as lit
import joint_potential as potential
import level_pivot_components as components
import merger_budget as merger
import pivot_paths as pivots
import potential_envelope as envelope
import potential_initial as initial


def fixed_path():
    data = json.loads((BASE / 'assets' / 'renewal_path.json').read_text())
    n, T = data['n'], data['common_cut']
    hs, D = lit.complete_history(n)
    lit.need(D[T] == 3 * lit.order(hs[T]['x'] + 1, 2), 'full-pd common cut')
    keep = pivots.canonical(n, data['kept_row'], hs[T])
    current = pivots.canonical(n, data['initial_row'], hs[T])
    Nkeep = F(keep['price']) / keep['Q']
    start = Nkeep * F(current['price']) / current['Q']
    factors = F(1)
    for spec in data['moves']:
        i, oi, k, ok, q = spec
        lit.need(
            min(z['x'] for z in hs[: k + 1]) >= n, 'whole original floor at endpoints'
        )
        before = pivots.canonical(n, spec, hs[T])
        after = pivots.canonical(n, [i, oi, k, ok, q - 1], hs[T])
        lit.need(
            before['ray'] == current['ray'], 'exact same-ray endpoint/conductor alias'
        )
        lit.need(after['ray'] != keep['ray'], 'independent nonzero pair throughout')
        factor = F(after['price'], before['price']) * before['Q'] / after['Q']
        factors *= factor
        current = after
    final = Nkeep * F(current['price']) / current['Q']
    lit.need(
        final / start == factors == F(data['net_factor']),
        'exact accumulated level charge',
    )
    lit.need(
        current['local'] == (1, 1) and current['Q'] < 1, 'quality-loss renewal output'
    )
    lit.need(final == F(data['final_product']), 'exact final independent pair budget')


def envelope_check():
    first = initial.initial(31)
    lit.need(
        first['first'] == 8 and first['R'] == F(65, 512),
        'complete initial native minimum',
    )
    result = envelope.exclude(31, 12, first['R'])
    lit.need(
        result['price_bound'] == 122 and result['primitive_rows'] == 18223,
        'entire price-box coverage',
    )
    lit.need(
        result['depth'] == 2 and result['excluded'], 'same-depth full-pd exclusion'
    )
    lit.need(result['box_min_product'] == F(344775739, 1073741824), 'exact box minimum')


def component_checks():
    cases = [
        (4194303, [(26, 22, 27, 22, 19), (27, 26, 38, 20, 1)], [40, 45, 48], 978),
        (
            129999294555010143092735,
            [(78, 78, 82, 80, 1), (81, 77, 83, 81, 5)],
            [83, 84, 96],
            244,
        ),
        (4194303, [(34, 33, 36, 28, 1), (34, 33, 46, 39, 1)], [40, 45, 48], 21),
        (
            129999294555010143092735,
            [(80, 79, 88, 81, 2), (80, 79, 95, 75, 2)],
            [77, 84, 96],
            8,
        ),
    ]
    reports = []
    for n, seeds, cuts, expected in cases:
        result = components.component(n, seeds, cuts)
        lit.need(
            result['complete'] and result['states'] == expected,
            'complete specified move component',
        )
        reports.append(result)
    lit.output_path('complete_components.json').write_text(
        json.dumps(reports, default=str, indent=2) + '\n'
    )


def rolling_checks():
    for n, count in [(4194303, 728799), (129999294555010143092735, 638085)]:
        result = potential.run(n)
        lit.need(
            result['rows'] == count, 'complete declared endpoint/donor/conductor bank'
        )
        if n == 129999294555010143092735:
            lit.need(
                result['entry'] == 77 and result['floor_exit'] == 100,
                'unchanged original entry and exit',
            )
            lit.need(
                result['good_occurrences'] == 13812
                and result['distinct_good_rays'] == 1788,
                'complete good-ray reproduction',
            )
            by_cut = {r['T']: r for r in result['reports']}
            lit.need(
                not by_cut[77]['good_available'] and not by_cut[78]['good_available'],
                'empty good entry banks',
            )
            for cut, price in [(81, 32129), (82, 7367), (83, 83), (84, 59), (96, 29)]:
                lit.need(
                    by_cut[cut]['good_available'][1]['price'] == price,
                    'complete rolling second primitive price',
                )
            lit.need(
                by_cut[84]['potential'] > by_cut[83]['potential'],
                'per-cut monotonicity failure',
            )
        lit.output_path(f'rolling_{n}.json').write_text(
            json.dumps(result, default=str, indent=2) + '\n'
        )


def selector_checks():
    small = [
        merger.run(
            31, [6, 8, 11, 12], [12], epsilon=F(0), objective='cost', cost_prune=flag
        )
        for flag in (False, True)
    ]
    lit.need(
        small[0]['reports'][0]['certified_potential']
        == small[1]['reports'][0]['certified_potential'],
        'exact certificate pruning agrees with full small search',
    )
    for n, cuts in [(4194303, [40, 45, 48]), (129999294555010143092735, [77, 84, 96])]:
        hs, _ = lit.complete_history(n)
        end = next(z['t'] for z in hs if z['x'] < n)
        result = merger.run(
            n,
            list(range(n.bit_length(), end)),
            cuts,
            epsilon=F(0),
            objective='cost',
            require_pd_endpoints=False,
        )
        last = result['reports'][-1]
        lit.need(len(last['first_two']) == 2, 'two independent certified outputs')
        if n == 129999294555010143092735:
            lit.need(last['certified_potential'] < F(1, 30), 'fresh final batch budget')
            lit.need(
                {tuple(v['rows'][2]['local']) for v in last['first_two']}
                == {(1, -1), (167, -77)},
                'actual final local pair',
            )
        lit.output_path(f'selector_{n}.json').write_text(
            json.dumps(result, default=str, indent=2) + '\n'
        )


def module_check(name):
    with contextlib.redirect_stdout(io.StringIO()) as output:
        runpy.run_path(str(BASE / 'util' / name), run_name='__main__')
    lit.output_path(name + '.txt').write_text(output.getvalue())


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    checks = [
        (
            'native normalization, deadline and clock fixtures',
            lambda: module_check('press_checks.py'),
        ),
        (
            'two-norm target triangles and controls',
            lambda: module_check('target_triangle.py'),
        ),
        (
            'level-ratio and native control fixtures',
            lambda: module_check('merger_wedge.py'),
        ),
        (
            'synchronized rational returns and drift counterexample',
            lambda: module_check('synchronized_mergers.py'),
        ),
        ('alias completeness comparisons and paid pivot controls', pivots.self_checks),
        ('source-31 complete envelope refutation', envelope_check),
        (
            'primitive shadows and full-depth excursion family',
            lambda: module_check('window_attack.py'),
        ),
        ('independent replay of the retained renewal path', fixed_path),
        ('complete finite level and pivot components', component_checks),
    ]
    if args.quick:
        print(
            'QUICK: rolling banks, all-endpoint selectors, and all-row floors omitted.'
        )
    else:
        checks += [
            ('complete rolling second-price reproduction', rolling_checks),
            ('all-endpoint certified two-output selector', selector_checks),
            (
                'integer-only all-row price floors and controls',
                lambda: module_check('exact_floor.py'),
            ),
        ]
    for label, check in checks:
        try:
            check()
        except Exception as error:
            checker.check(label, False, str(error))
        else:
            checker.check(label, True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
