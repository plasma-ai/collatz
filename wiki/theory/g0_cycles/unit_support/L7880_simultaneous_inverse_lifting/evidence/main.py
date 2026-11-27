"""Rebuild exact evidence for inverse selection and balanced normalization.

Run from the repository root with uv run --no-sync python <this file>.
The full run reconstructs every declared finite search and every control.
All-height support-graph coverage is CONDITIONAL on L7856's finite Pell
reduction; literal identities and finite domains need no such premise.
Universal conclusions use the written proofs, never extrapolation from a
search. Inputs are embedded exact fixtures or retained repository code;
output is freshly regenerated and ignored. Python -O does not remove checks.
"""

import json
import time
from pathlib import Path

from util import (
    adaptive,
    balanced,
    complete_graph,
    cone,
    coset_balance,
    loop_guard,
    normalizations,
    selection,
)
from util.guards import need

from tools import Checker, evidence_parser


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    root = Path(__file__).resolve().parent / 'output'
    root.mkdir(exist_ok=True)
    jobs = [
        ('finite support, residue and selector tests', selection.run),
        ('conditional all-height support graphs', complete_graph.run),
        ('conditional predecessor closures', adaptive.run),
        ('primitive height-guard counterexamples', loop_guard.run),
        ('all balance atoms through length nine', balanced.run),
        ('all declared cyclic exponent orders', normalizations.run),
        ('prime dual, minimum anchor and exact finite convergence', cone.run),
        ('source-incidence ranks and literal balanced pivots', coset_balance.run),
    ]
    for name, job in jobs:
        start = time.monotonic()
        print('Recomputing ' + name, flush=True)
        job()
        print(f'Completed {name} in {time.monotonic() - start:.2f} seconds', flush=True)

    def read(name):
        return json.loads((root / (name + '.json')).read_text())

    check = Checker()
    active = False
    try:
        need(False, 'deliberately false optimization-safety guard')
    except AssertionError:
        active = True
    check.check('exact guards remain active under optimization', active)
    selected = read('selection')
    expected_residues = {'M5': 44, 'M17': 189, 'F13': 45, 'F17': 12, 'R47': 160}
    for name, expected in expected_residues.items():
        records = selected[name]['lifts']
        check.check(
            name + ': every supported seed congruence below 10^12',
            sum(r['residue_candidates'] for r in records) == expected
            and all(r['prefix_survivors'][1] == 0 for r in records),
        )
    powers = [
        r
        for name in expected_residues
        for r in selected[name]['power_selector']['trials']
    ]
    check.check(
        'all 303 order-based power seeds fail first-row support',
        len(powers) == 303
        and all(r['first_failure'] == 1 for r in powers)
        and sum(r['above_height'] for r in powers) == 293
        and max(r['seed_bits'] for r in powers) == 23441,
    )
    for name, expected in {
        'M5': (32, 2),
        'M17': (189, 7),
        'F13': (63, 3),
        'F17': (63, 3),
        'R47': (64, 0),
        'P7': (6, 6),
        'P143': (5, 5),
        'P31': (3, 3),
    }.items():
        arcs = selected[name]['arcs']
        check.check(
            name + ': full declared two-jump coefficient domain',
            (arcs['tested'], len(arcs['eligible_two_jump'])) == expected,
        )
    for name, expected in {'M17': (336, 13), 'P7': (146, 9), 'P143': (71, 6)}.items():
        arcs = selected[name]['arcs']
        check.check(
            name + ': source-promoted equal-length arcs',
            (arcs['promoted_tested'], len(arcs['promoted'])) == expected,
        )

    full = read('complete_graph')
    for name, expected in {
        'M5': (2, 3),
        'M17': (27, 25),
        'F13': (7, 4),
        'F17': (6, 1),
        'P7': (11, 10),
        'R47_units': (4, 4),
    }.items():
        data = full[name]
        check.check(
            name + ': conditional complete signed row counts',
            (len(data['rows']['1']), len(data['rows']['-1'])) == expected,
        )
        if data['fixture']['cyclic']:
            check.check(
                name + ': no nonfixed full-period accepted seed congruence',
                not data['nonfixed_congruences'] and not data['supported_lifts'],
            )
    entries = read('adaptive')
    for name, count in {'M5': 0, 'M17': 1, 'F13': 1, 'F17': 0, 'P7': 1}.items():
        check.check(
            name + ': conditional proper m-free predecessor count',
            entries[name]['ancestor_count'] == count,
        )
    check.check(
        'M17 proper ancestor is 875 to 41',
        entries['M17']['entries']['41']
        == [{'ancestor': 875, 'distance': 1, 'path': [875, 41]}],
    )
    check.check(
        'F13 proper ancestor is 1331 to 13',
        entries['F13']['entries']['13']
        == [{'ancestor': 1331, 'distance': 1, 'path': [1331, 13]}],
    )

    loops = read('loop_guard')
    check.check(
        'all 24 cyclic row orders checked; 23 pass every height guard',
        loops['permutations_tested'] == 24
        and loops['primitive_guard_pass_nonintegral'] == 23,
    )
    witness = loops['all_proper']
    check.check(
        'primitive all-proper denominator-thirteen witness',
        witness['states'] == [1001, 1505, 2261, 3395, 5335]
        and witness['normalized']
        == ['211/13', '323/13', '491/13', '743/13', '1121/13'],
    )
    atoms = read('balanced')
    orders = read('normalizations')
    for name, expected in {
        'P7_positive': (10, 3, 35),
        'M17_negative': (24, 36, 125),
        'F13_positive': (7, 2, 2),
        'F17_positive': (6, 3, 7),
        'M17_support_positive': (26, 3, 35),
        'R47_support_positive': (3, 0, 0),
        'P143_positive_bounded': (29, 14, 63),
    }.items():
        data = atoms[name]
        check.check(
            name + ': complete finite atoms and cyclic orders',
            (
                len(data['rows']),
                len(data['atoms']),
                sum(r['tested'] for r in orders[name]['results']),
            )
            == expected,
        )
    merged = orders['two_five_row_atoms']['results']
    check.check(
        'two five-row atoms: every order, no integral normalization',
        len(merged) == 6
        and sum(r['tested'] for r in merged) == 437
        and not any(r['integral'] for r in merged)
        and {q for r in merged for q in r['denominators']} == {'13', '499', '6487'},
    )
    merged8 = orders['two_eight_row_atoms']
    check.check(
        'two eight-row atoms: every order, no integral normalization',
        merged8['tested'] == 22540 and not merged8['integral'],
    )
    exact = read('cone')
    check.check(
        'sharp prime dual and genuine length-thirteen balance',
        exact['P7_cone']['weights'] == [-29, -35, -43, -46, -51]
        and exact['P7_cone']['k_coeffs'] == [8, 16, 37, 13, 0]
        and exact['P7_cone']['A_coeffs'] == [13, 26, 60, 21, 0]
        and exact['P7_cone']['sharp_loop']['denominator'] == 502829,
    )
    changed = exact['changed_family']
    check.check(
        'changed-family simple proper loop cancels 13 and retains 499',
        changed['simple']
        and all(g > 1 for g in changed['gcds'])
        and changed['conductor'] == 6487
        and changed['denominator'] == 499
        and changed['support'] == [5, 7, 11, 13, 17, 19, 43, 97]
        and changed['strict_descent'],
    )
    finite = exact['minimum_anchor']['certificate']
    check.check(
        'every odd start through 2083333 has exact first descent',
        finite['maximum_start'] == 2083333
        and finite['odd_starts'] == 1041667
        and finite['total_shortcut_steps'] == 3627358
        and finite['longest_first_descent'] == 141
        and finite['largest_odd_iterate'] == 52304792741,
    )
    check.check(
        'unit rational and offset-47 ordinary control remain distinct',
        exact['controls']['R47_unit']['denominator'] == 47
        and exact['controls']['R47_offset']['states'] == [65, 121, 205, 331],
    )
    cyclic = read('coset_balance')
    for name, expected in {
        'T1': 0,
        'M5': 1,
        'M17': 6,
        'F13': 2,
        'F17': 2,
        'R47': 3,
    }.items():
        check.check(
            name + ': exact cyclic incidence rank', cyclic[name]['rank'] == expected
        )
    check.check(
        'six literal M17 product pivots preserve source mean',
        [(p['length'], p['A']) for p in cyclic['M17_pivots']]
        == [(7, 11)] * 5 + [(14, 22)],
    )
    check.check(
        'full-support 5-cycle escapes M17 source group',
        cyclic['outside_coset']['row_character_values'] == [1, -1]
        and cyclic['outside_coset']['slope'] == '3/2',
    )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
