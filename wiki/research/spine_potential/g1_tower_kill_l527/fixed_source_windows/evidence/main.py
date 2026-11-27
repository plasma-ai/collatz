"""Exact finite evidence for L11693--L11698 and their research context.

The full run checks the fixture ranges in assets/fixtures.json, native forward
parities, complete row identities, original-source pullbacks, canceled
coefficients, both residuals, every denominator and primitive content, and
signed/quinary/source-zero controls. It uses integer and Fraction arithmetic;
floating logarithms only display costs or cross-check algebraic log rewrites.
Dependencies: Python standard library and the repository tools.Checker.
Run from the repository root with uv run --no-sync python <this file>.
Expected runtime: under five minutes. No infinite result is inferred from a scan.
"""

import json
from pathlib import Path

from tools import Checker, evidence_parser
from util import exact as e
from util import modular


def main():
    parser = evidence_parser(__doc__, quick=False)
    parser.add_argument(
        '--output',
        type=Path,
        help='write optional diagnostics to explicit scratch storage',
    )
    args = parser.parse_args()
    fixtures = json.loads((Path(__file__).parent / 'assets/fixtures.json').read_text())
    words = json.loads(
        (Path(__file__).parent / 'assets/payload_words.json').read_text()
    )
    checker = Checker()
    results = {}

    def check(name, function):
        try:
            results[name] = function()
        except Exception as error:
            checker.check(name, False, repr(error))
        else:
            checker.check(name, True)

    def slow_windows():
        rows = [e.slow_test(n) for n in fixtures['slow_N']]
        for row, expected in zip(rows, fixtures['slow_expected'], strict=True):
            e.need(
                [*row['repeat'], row['window_rows'], row['clock_precision']]
                == expected,
                'retained slow-window witness',
            )
        return rows

    def seed_price():
        anchors, rows = e.actual(3, 1, 21819, row_limit=2)
        e.need(
            [list(row) for row in rows] == fixtures['seed21819']['rows'],
            'complete seed21819 rows',
        )
        e.need(
            [a[2] for a in anchors] == fixtures['seed21819']['banks'],
            'complete seed21819 banks',
        )
        e.need(e.compose(3, rows)[1] == 513, 'exceptional grouped ternary carry')
        return e.examine('seed21819', 3, anchors, rows)

    def all_groupings():
        result = {}
        anchors, rows = e.actual(3, 1, 21819, row_limit=2)
        result['seed21819'] = e.check_groupings(anchors, rows)
        for n in (4, 8, 12):
            anchors, rows = e.nonlinear(n)
            result[f'nonlinear_{n}'] = e.check_groupings(anchors, rows)
        for seed in (27, 703):
            anchors, rows = e.full_pd(seed)
            result[f'pd_{seed}'] = e.check_groupings(anchors[:9], rows[:8])
        return result

    def adaptive():
        result = [e.nonlinear_adaptive(r) for r in fixtures['adaptive_r']]
        e.need(
            [row['coefficient_precision'] for row in result]
            == fixtures['adaptive_precisions'],
            'adaptive exact precisions',
        )
        return result

    def multiplier():
        result = e.matched_multiplier_example()
        expected = fixtures['multiplier_seed147']
        e.need(
            result['seed'] == 147
            and result['banks'] == expected['banks']
            and result['carries'] == expected['carries']
            and result['M'] == expected['clock'],
            'retained equal-multiplier witness',
        )
        return result

    check('slow complete-window source escape: four finite prefixes', slow_windows)
    check(
        'complete-state residue capacity and independent bounded-run enumeration',
        e.count_and_packing_checks,
    )
    check(
        'eight complete shallow-carry rows at four depths',
        lambda: [e.payload_test(h, words[str(h)]) for h in fixtures['payload_depths']],
    )
    check('seed21819 outside factors and primitive norm', seed_price)
    check('every grouped original partition in the retained fixtures', all_groupings)
    check(
        'nonlinear local triple prices',
        lambda: [
            e.examine(f'nonlinear_{n}', 3, *e.nonlinear(n)) for n in (2, 4, 8, 12)
        ],
    )
    check('R1 still pays the initial native depth', e.initial_height_test)
    check('matching multipliers on one seed', multiplier)
    check(
        'matching multipliers with equal endpoint depths',
        lambda: [e.payload_multiplier_example(h, words[str(h)]) for h in (64, 128)],
    )
    check(
        'known affine calibration with both residuals',
        lambda: [e.linear_test(r) for r in fixtures['affine_r']],
    )
    check(
        'fixed affine filter on nonlinear coefficients',
        lambda: [e.nonlinear_linear_filter(r) for r in fixtures['nonlinear_fixed_r']],
    )
    check('adaptive cancellation with all outside denominators', adaptive)
    check(
        'single-patch full pullback and content',
        lambda: [e.nonlinear_local_filter(s) for s in fixtures['patch_s']],
    )
    check(
        'negative-toll and quinary block norm identities',
        lambda: [
            e.control_blocks(q, sign, seed, 4)
            for q, sign, seed in fixtures['control_cycles']
        ],
    )
    check('cycle repetition forms remain zero', e.repetition_cycle_controls)
    check(
        'native control charts and the source-zero fixture at seven', e.control_charts
    )
    check('sign-only ceiling-map control', e.ceiling_control)
    check('complete present-dominated count on the slow word', e.pd_density_test)
    check(
        'ordered double-base first test, without a native embedding claim',
        lambda: [e.staircase_unit_check(k) for k in (32, 64, 128, 256, 512, 1024)],
    )
    check(
        'nine whole-coset covers and the full small-order dual refutation',
        modular.coset_certificates,
    )
    check(
        'four common-root deflations with original residuals',
        modular.deflation_certificates,
    )
    check(
        'shortness does not force ternary nonvanishing',
        modular.automatic_guard_counterexamples,
    )
    if args.output:
        args.output.write_text(json.dumps(results, indent=2) + '\n')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
