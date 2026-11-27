"""Exact source-filter evidence for L2538--L2540 and the associated failures.

From the repository root: uv run --no-sync python <this path>.
Default coverage includes the complete (15,24) cell, the complete rotation
guard, native controls, finite stencil/carry searches, and eleven class minima.
--quick checks small potential cells, the retained repair witness, both
four-phase returns, and all declared two-level-window cases. --only selects a
documented group. All arithmetic decisions use integers or exact rationals.
The full run takes several minutes; no universal ordinary selector is checked.
"""

import json
from math import gcd, lcm
from pathlib import Path

from tools import evidence_parser
from util import affine_tests, class_minima, cyclotomic, literal as C
from util import mixing, phase_height, potentials as P, rotation_guard
from util import rounding, stencils, windows

ASSETS = Path(__file__).parent / 'assets'


def potential_checks(quick):
    counts = P.small()
    C.need(
        counts == {'source_words': 54, 'initial_vectors': 266},
        'complete small-cell coverage',
    )
    witness = json.loads((ASSETS / 'guard_witness.json').read_text())
    item = witness['expanded_dictionary_repair']['witness']
    w, t, r = (tuple(item[key]) for key in ('source', 'target', 'potential'))
    C.need(
        w == sum(((1,) * s + (2, 2) for s in witness['source_s']), ()),
        'retained source units reconstruct the literal word',
    )
    C.need(P.word(w, r) == t, 'retained guard potential reconstructs target')
    rec = P.record(w, r)
    C.need(
        rec['full_G'] and rec['source_G'] == 2435041,
        'repair retains the whole source gcd',
    )
    C.need(
        rec['source_primitive'] == rec['target_primitive'] == 58,
        'repair compares original primitive periods',
    )
    C.need(
        rec['source_max'] == '141125919668033649868247/99230961571191723127'
        and rec['target_max'] == '141116853426736713864539/99230961571191723127',
        'exact original-height repair witness',
    )
    guards = P.guard_replays()
    C.need(
        [x['maximum_rank_pass'] for x in guards] == [True, True, False],
        'old witnesses descend; the extra rotation seed does not',
    )
    if quick:
        return
    cells = P.complete_cells()
    last = cells[-1]
    C.need(
        last['counts'] == {'total': 817190, 'full_G_extra': 50, 'height_joint': 50},
        'complete prime-cancellation cell census',
    )
    C.need(
        last['potential_span_counts'] == {4: 1, 6: 8, 7: 16, 8: 17, 9: 8},
        'complete potential-span obstruction and repair',
    )
    C.need(
        last['height_joint_primitive_periods'] == {5: 35, 15: 15},
        'primitive periods in the complete cancellation cell',
    )
    C.need(
        all(cells[i]['counts']['height_joint'] == 0 for i in (1, 2, 4, 5, 6, 7, 8)),
        'complete declared minimal control cells',
    )
    binary = P.binary((1,) * 12 + (2, 3, 7))
    C.need(binary['counts']['height'] == 45, 'binary source-height count')
    binary = P.binary((1, 1, 3, 1, 1, 2, 1, 3))
    C.need(
        tuple(binary['counts'][key] for key in ('literal', 'full_G', 'height', 'joint'))
        == (48, 6, 13, 2),
        'complete eight-phase binary potential census',
    )
    full = rotation_guard.main()
    C.need(
        list(full['best_choices']) == witness['best_choices'],
        'least-maximum rotation choice witness',
    )
    C.need(
        (
            full['full_rotations'],
            full['left_count'],
            full['right_count'],
            full['full_G'],
            full['lower_rank'],
        )
        == (764411904, 27648, 27648, 305, 0),
        'complete one-three rotation obstruction',
    )
    got = full['expanded_dictionary_repair']['witness']
    C.need(
        all(list(got[key]) == item[key] for key in ('source', 'target', 'potential')),
        'fresh residue repair reproduces retained literal witness',
    )


def cyclotomic_checks():
    out = cyclotomic.main()
    first = out['source_height_search']
    C.need(first['tests'] == 420, 'complete first-return correction search count')
    rec = first['record']
    C.need(
        rec['first_target'] == '797/13' and rec['target_primitive'] == 5,
        'integer four-phase target and primitive period',
    )
    controls = out['search_controls']
    for item in controls:
        ans = item['result']
        if item['m'] == 5 and item['word'] == (1, 1, 5):
            C.need(
                ans.get('root') == '43' and ans.get('target') == (3, 3, 1),
                'legitimate nonleast multiplier-five descent',
            )
        else:
            C.need(
                not ans.get('target'), 'minimal native controls have no accepted return'
            )


def window_checks():
    out = windows.main()
    C.need(
        (out['primitive_canonical_sources'], out['exact_constructions']) == (202, 188),
        'complete declared two-level-window coverage',
    )
    rows = out['cases']
    C.need(
        rows[1]['record']['target_conductor'] == 3,
        'multiplier-five window fails ordinary arithmetic',
    )
    C.need(
        rows[2]['record']['target_conductor'] == 1,
        'multiplier-five reduced-denominator repair',
    )
    C.need(
        rows[3]['record']['source_conductor'] == 223673
        and rows[3]['record']['target_conductor'] == 1565711,
        'odd-gcd window acquires factor seven',
    )


def mixing_checks():
    out = mixing.main()
    row = out['cells'][0]['counts']
    C.need(
        row['total'] == 792 and row['nonnegative'] == 8 and row['nontrivial'] == 0,
        'complete positive-cone failure on the eight-phase source',
    )
    w = (1, 1, 3, 1, 1, 2, 1, 3)
    t = (1, 2, 2, 2, 1, 2, 1, 2)
    result = mixing.coefficients(w, t)
    cs = [C.F(z) for z in result['coefficients']]
    C.need(
        lcm(*(z.denominator for z in cs)) == 2**9 * 31,
        'signed repair coefficient denominator',
    )
    for result in out['retained'] + [dict(result, source=w, target=t)]:
        C.need(
            not result.get('singular')
            and all(
                gcd(C.F(z).denominator, C.det(result['source'])) == 1
                for z in result['coefficients']
            ),
            'full signed certificate retains conductor',
        )
        V = mixing.krylov(result['source'])
        from sympy import Matrix

        C.need(
            V * Matrix(result['coefficients'])
            == Matrix([1 << r for r in result['potential']]),
            'independent full signed coefficient reconstruction',
        )


def stencil_checks():
    out = stencils.main()
    hard = [r for r in out if len(r['source']) >= 8 and r['m'] == 3]
    C.need(len(hard) == 9, 'declared hard-source stencil searches')
    C.need(
        all(r['counts']['joint'] == 0 for r in hard),
        'bounded signed stencils have no joint conductor-height return',
    )
    C.need(
        all(
            r['counts']['changed'] == 0
            for r in hard
            if tuple(r['source']) != (1, 2, 1, 2, 1, 2, 2, 2)
        ),
        'named nonminimal hard words have no changed literal stencil',
    )
    C.need(
        all(
            r['counts']['assignments'] == (9031 if len(r['shifts']) == 5 else 369)
            for r in hard
        ),
        'complete normalized stencil assignment counts',
    )


def rounding_checks():
    out = rounding.main()
    C.need(
        len(out) == 13 and all(len(r['lambdas']) == 49 for r in out),
        'declared integer-carry search coverage',
    )
    for row in out:
        if len(row['source']) >= 8 and row['m'] == 3:
            C.need(
                not row['witnesses'],
                'integer-carry search fails on hard rational sources',
            )
    affine = rounding.main(affine=True)
    C.need(len(affine) == 13, 'declared half-affine search coverage')
    C.need(
        all(
            not r['witnesses'] for r in affine if len(r['source']) >= 8 and r['m'] == 3
        ),
        'bounded half-affine repair fails on hard sources',
    )


def graph_checks():
    out = phase_height.main()
    C.need(out['fixed_map_checks'] == 38, 'complete small fixed-map rank check')
    for row in out['cases']:
        C.need(
            row['restricted']['record'] is None,
            'height-filtered graph has no closed path',
        )
        C.need(
            row['component_seeds']['counts']['seeds'] == 182
            and row['broad_seeds']['counts']['seeds'] == 23387,
            'complete declared affine seed coverage',
        )
        C.need(
            row['broad_seeds']['counts']['lower_rank'] == 0,
            'no lower original-rank seed return',
        )


def affine_checks():
    # Recheck the explicit witness, rather than rediscovering it in a word scan.
    u, v = (1, 1, 2, 4), (1, 1, 1, 1, 2, 5, 1, 4)
    xs, ys = C.cycle(u), C.cycle(v)
    C.need(
        C.period(u) == 4
        and C.period(v) == 8
        and xs[0].denominator == 175
        and ys[0].denominator == 25,
        'primitive nonpower multi-turn return',
    )
    maps = [(C.F(63), C.F(-26)), (C.F(1008), C.F(-415)), (C.F(63), C.F(-26))]
    for i in range(2):
        block = v[4 * i : 4 * i + 4]
        for z in (C.F(0), C.F(1)):
            lhs = (3**4 * (maps[i][0] * z + maps[i][1]) + C.carry(block)) / 2 ** sum(
                block
            )
            fz = (3**4 * z + C.carry(u)) / 2 ** sum(u)
            C.need(
                lhs == maps[i + 1][0] * fz + maps[i + 1][1],
                'formal two-turn intertwining identity',
            )
    C.need(
        maps[0][0] * xs[0] + maps[0][1] == ys[0], 'actual source and target incidence'
    )
    results = affine_tests.residue_tests()
    C.need(
        sum(r['closed'] for v in results.values() for r in v['tests']) == 1,
        'complete declared residue-cut libraries',
    )
    C.need(
        all(r['lower'] == 0 for v in results.values() for r in v['tests']),
        'no lower-rank residue-cut return',
    )


def minima_checks():
    data = json.loads((ASSETS / 'class_minima.json').read_text())
    C.need(len(data) == 11, 'eleven exact class-minimum inputs')
    for item in data:
        C.need(
            min(C.cycle(tuple(item['word']))) >= 3,
            'class-minimum rational source floor',
        )
        row = class_minima.verify(tuple(item['word']))
        C.need(
            row['actual_conductor'] == item['conductor']
            and row['least_rank'][1] == item['maximum'],
            'exact class minimum and conductor',
        )


def main():
    groups = {
        'potentials': potential_checks,
        'cyclotomic': cyclotomic_checks,
        'windows': window_checks,
        'mixing': mixing_checks,
        'stencils': stencil_checks,
        'rounding': rounding_checks,
        'phase_graph': graph_checks,
        'affine': affine_checks,
        'minima': minima_checks,
    }
    parser = evidence_parser(__doc__)
    parser.add_argument('--only', choices=groups)
    args = parser.parse_args()
    selected = (
        [args.only]
        if args.only
        else (['potentials', 'cyclotomic', 'windows'] if args.quick else groups)
    )
    for name in selected:
        print('checking', name, flush=True)
        if name == 'potentials':
            groups[name](args.quick)
        else:
            groups[name]()
    return C.CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
