"""Rebuild exact mixed-Pell tests and conditional product/deflation cones.

Default runs every declared domain, including the exact junction box through
1001 and both double-junction boxes. Support-list completeness is conditional
on L7856 section 3; every literal equation and rational cone certificate is
checked exactly. No finite search proves cyclic incompatibility.
"""

from pathlib import Path
import contextlib
import json
from util import cones, junction_exact, local_checks, shared
from tools import Checker, evidence_parser


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    output = Path(__file__).resolve().parent / 'output'
    output.mkdir(exist_ok=True)
    check = Checker()
    for module in (cones, junction_exact):
        alive = False
        try:
            module.check(False, 'deliberate guard test')
        except AssertionError:
            alive = True
        check.check(f'{module.__name__} guards survive optimization', alive)
    with (output / 'details.txt').open('w') as log, contextlib.redirect_stdout(log):
        local = local_checks.run()
        exact = junction_exact.run()
        doubles = [
            local_checks.double_junctions(20000, 61),
            local_checks.double_junctions(50, 301),
        ]
        planted = local_checks.planted_double_checks()
        closures = cones.run()
        shared_rows = shared.run()
    result = dict(
        local=local,
        exact=exact,
        doubles=doubles,
        planted=planted,
        closures=closures,
        shared=shared_rows,
    )
    (output / 'exact.json').write_text(json.dumps(result, indent=2, default=str) + '\n')
    check.check(
        'literal lift and equal-index domains',
        local['literal_lifts'] == 1596 and local['equal_index_checks'] == 18480,
    )
    check.check(
        'all formal opposite-sign pairs excluded by growth',
        local['opposite_sign_pairs'] == 48 and local['minimum_exclusion_ratio'] == 68,
    )
    check.check(
        'integer-root planted checks', exact['root_checks'] == 4851 and planted == 500
    )
    check.check(
        'complete matched and proportional boxes',
        exact['M_candidates'] == 167568
        and exact['P_candidates'] == 516213
        and exact['integer_power_candidates'] == 430
        and not exact['exact_hits'],
    )
    check.check(
        'both double-junction domains',
        [r['exact_tests'] for r in doubles] == [722189, 20437]
        and all(not r['hits'] for r in doubles),
    )
    check.check(
        'conditional complete closures',
        [len(z['history'][-1]['accepted']) for z in closures]
        == [2, 2, 13, 3, 3, 3, 3, 4, 4, 21],
    )
    check.check(
        'shared-prime eight-row separator',
        shared_rows['rank'] == 7
        and all(z['index'] == 1 for z in shared_rows['rows'])
        and shared_rows['cone']['kind'] == 'no_nonzero_nonnegative_balance',
    )
    print('Closure completeness remains conditional on L7856 section 3.')
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
