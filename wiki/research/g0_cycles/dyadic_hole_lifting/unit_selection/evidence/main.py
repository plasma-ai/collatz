"""Replay the formal-module and unit-selection results at their stated scopes.

From the repository root:
uv run --no-sync python -O wiki/research/g0_cycles/dyadic_hole_lifting/unit_selection/evidence/main.py

Default: all eleven sections, exact integers and Fractions, standard library
and tools.Checker, under 4 GiB; allow two minutes. Reads only the W1/W2 word
asset held with L2289 and the recipes in util/. Writes no files. Checks the
block identities, the compressed canonical path to L2294's padded vector,
formal representatives and complete bounded neighborhoods, relative bases,
rank/cut exceptions, closing-zero counterexamples and raw repairs, two-register
unit descent, the six-state content counterexample, and the complete rational
period-2..9 first test. All four named integer controls are retained.
The finite experiments prove no uniform strict supplier. The single-drop
tail's external logarithmic inequality is not verified by this program.
--section restricts coverage explicitly; --quick is not offered.
"""

from fractions import Fraction as F
from time import monotonic

from tools import evidence_parser
from util import (
    annular_content,
    arithmetic_checks,
    closure_fibers,
    common,
    cross_block,
    cut_tests,
    formal_quotient,
    module_normal_form,
    relative_basis,
    unit_euclid,
    unit_pair_supplier,
    unit_transitions,
)

SECTIONS = {
    module.__name__.split('.')[-1]: module
    for module in (
        cross_block,
        formal_quotient,
        relative_basis,
        unit_transitions,
        arithmetic_checks,
        module_normal_form,
        cut_tests,
        closure_fibers,
        unit_euclid,
        annular_content,
        unit_pair_supplier,
    )
}
need = common.need


def check_report(name, report):
    """Check the finite conclusions stated in the mathematical pages."""
    if name == 'cross_block':
        path = report['reachable_padding']
        need(
            path['anchors'] == [263, 261]
            and path['seed_index'] == 0
            and path['m'] == 747
            and len(path['segments']) == 32,
            'specified canonical seed and compressed path',
        )
        need(
            all(
                not s['noncertificate_path']['danger_indices'] for s in path['segments']
            ),
            'no integer in any of the 32 real danger intervals',
        )
        need(len(path['total_unit_distance']) == 583, 'specified path length magnitude')
        need(
            [r['annular_balance_after_compression'] for r in report['words']]
            == ['-3', '-185/32'],
            'compression alone fails the annular equation',
        )
        need(
            [r['block']['blocks'] for r in report['words']] == [83, 87],
            'all maximal blocks of both held words tested',
        )
    elif name == 'formal_quotient':
        need(
            [r['pivots'] for r in report['words']] == [(0, 1, 2, 3), (0, 1, 2, 4)],
            'specified four-state unit bases',
        )
        for r, expected in zip(report['words'], (12740, 25424)):
            need(
                r['short_escape']
                == {'presentations': expected, 'strict_escape': False},
                'complete declared bounded neighborhood has no strict escape',
            )
    elif name == 'relative_basis':
        need(
            [r['rank'] for r in report] == [3, 4]
            and report[1]['four_minor_gcd'] == 7
            and report[1]['nonzero_four_minors'] == 187,
            'rank and absolute-unit-minor counterexamples',
        )
    elif name == 'unit_transitions':
        need(
            [r['directions_tested'] for r in report] == [1102, 1985]
            and all(len(r['unit_direction_hits']) == 1 for r in report),
            'exact scope of the two target-directed unit-move first tests',
        )
    elif name == 'arithmetic_checks':
        need(report['valuation_triples'] == 44440, 'declared valuation sample')
    elif name == 'module_normal_form':
        need(
            report[0]['cases']['unit']['norm']
            == report[0]['cases']['padded']['norm']
            == '1',
            'formal normalization removes all formal padding',
        )
        need(
            report[1]['cases']['D']['nonunit_content'] == '17',
            'normal form exposes the actual factor seventeen',
        )
        need([r['rank'] for r in report[2:4]] == [1, 2], 'both formal-image rank cases')
    elif name == 'cut_tests':
        need(
            [r['rank'] for r in report[-5:]] == [1, 2, 2, 2, 2],
            'formal image rank depends on the cut',
        )
        w1 = [r for r in report if r['word'] == 'W1']
        need(
            w1[0]['padding_block_is_formal_zero']
            and not w1[5]['padding_block_is_formal_zero'],
            'formal zero at cut zero need not be formal zero at cut five',
        )
        need(
            all(F(r['norm']) >= 1 for r in report[:18]),
            'nine tested cuts do not escape either trap',
        )
    elif name == 'closure_fibers':
        for r, triangle, p, q in zip(
            report, ((0, 3, 4), (1, 2, 5)), (256, 1), (-1, -9 * 2**23)
        ):
            e = r['raw_escape']
            need(
                tuple(e['triangle']) == triangle
                and int(e['p']) == p
                and int(e['q']) == q
                and 0 < F(e['raw_norm']) < 1,
                'specified raw unit-scaled escape',
            )
        need(
            F(68, 100) < F(report[0]['raw_escape']['raw_norm']) < F(69, 100)
            and F(49, 1000) < F(report[1]['raw_escape']['raw_norm']) < F(50, 1000),
            'stated rational enclosures of the raw norms',
        )
        need(
            all(F(r['old_move_norm']) > 1 for r in report[0]['padding_tests']),
            'old W1 content-dependent move fails on all four closing-zero pads',
        )
        need(
            [F(r['old_move_norm']) < 1 for r in report[1]['padding_tests']]
            == [False, True, False, False],
            'exact scope of the W2 closing-zero tests',
        )
    elif name == 'unit_euclid':
        rows = report['modules']
        need(
            [r['unit_updates'] for r in rows[:4]] == [211, 212, 0, 6],
            'specified two-register replays terminate',
        )
        need(
            [r['minimum_norm'] for r in rows[4:]] == ['1', '1', '35', '5'],
            'annular minima of the four integer controls',
        )
        need(
            report['fixed_increment']['two_register_terminal_vectors']
            == [[115, 1], [7, 1]],
            'explicit two-register escape from the fixed-increment obstruction',
        )
    elif name == 'annular_content':
        need(
            report['cycles_checked'] == 1097 and not report['annular_immune'],
            'complete declared finite-period content test',
        )
        need(
            len(report['different']) == 1,
            'one unequal-content cycle in the declared range',
        )
        r = report['different'][0]
        need(
            r
            == {
                'word': [1, 2, 1, 3, 1, 3],
                'denominator': 1319,
                'numerators': [1405, 2767, 2405, 4267, 1765, 3307],
                'heights': [2, 1, 2, 1, 2, 1],
                'odd_content': 1,
                'annular_content': 5,
            },
            'literal six-state counterexample to equality of the two ideals',
        )
    elif name == 'unit_pair_supplier':
        need(
            report['small_cycles'] == report['small_single_strict'] == 1097
            and report['small_two_value'] == 0
            and not report['failures'],
            'small-period examples all use the single-member alternative',
        )
        for r in report['held_words']:
            need(
                r['canonical_triples_tested'] == 524
                and 0 < F(r['result']['raw_combination_norm']) < 1,
                'held-word first test uses only the declared canonical subset',
            )
        need(
            [r['result'] for r in report['controls']]
            == [
                {'selector_pass': False, 'distinct_norms': 1},
                {'selector_pass': False, 'two_smallest': ['1', '5']},
                {'selector_pass': False, 'two_smallest': ['5', '25']},
                {'selector_pass': False, 'two_smallest': ['1', '5']},
            ],
            'strict sum threshold preserves all four controls',
        )


def main():
    parser = evidence_parser(__doc__, quick=False)
    parser.add_argument(
        '--section', choices=SECTIONS, help='run only this stated section'
    )
    args = parser.parse_args()
    for name in [args.section] if args.section else SECTIONS:
        start = monotonic()
        report = SECTIONS[name].run()
        check_report(name, report)
        print(f'{name}: checked ({monotonic() - start:.2f}s)', flush=True)
    return common.CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
