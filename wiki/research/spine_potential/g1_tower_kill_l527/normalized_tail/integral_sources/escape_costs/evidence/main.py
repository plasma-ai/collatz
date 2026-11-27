"""Reconstruct finite source-cost, phase-window, and transfer controls.

Run from the repository root with uv run --no-sync python <this file>.
Python integers, Fraction and python-flint carry the exact identities and
inequalities. Floating logs describe sizes and diagnostic comparisons only.
The full finite domains and limitations are in evidence/_index.md. Default
runtime is several minutes; --quick omits the larger degree and Padé cases.
No cached output, scratch file or private checkout is an input. The infinite
statements require the mathematical proofs, not these finite checks.
"""

import json
import sys
from fractions import Fraction
from pathlib import Path

from tools import evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / 'evidence' / 'util'))
sys.path.insert(0, str(HERE / 'util'))

from checks import CHECKER, require
import source
import scope_controls
import image_fibers
import offdiagonal
import simultaneous
import cyclic_controls
import short_selector
import reset_guard
import projected_update
import prefix_filter
import phase_basis


def paid_above(row, bits):
    require(not row['zero_image'], 'paid row has nonzero image')
    require(
        Fraction(2) ** row['V'] * int(row['gcd']) > int(row['raw_cost']) * 2**bits,
        f'complete coefficient price saves more than {bits} bits',
    )


def run(quick):
    out = {}
    out['prefix_controls'] = source.controls()
    out['cyclic'] = [
        cyclic_controls.run(seed, p, sign, D)
        for seed, p, sign in [(7, 3, 1), (5, 3, -1), (1, 5, 1)]
        for D in ([8] if quick else [8, 20, 32])
    ]
    out['tail_scope'] = [scope_controls.tail_scope(r) for r in [2, 3]]
    require(out['tail_scope'][1]['rank_two_mod3'], 'lacunary degree-512 rank-two cut')
    require(
        not out['tail_scope'][0]['rank_two_mod3'],
        'degree-32 cut is not used for rank two',
    )
    out['five'] = [scope_controls.five_control(D) for D in [16, 24, 32]]
    require(
        all(r['SCinf_flat_ok'] and r['ARCH_upper_closes'] for r in out['five']),
        'rational multiplier-five control satisfies relaxed bounds',
    )
    out['geometric'] = [scope_controls.formal_h1(j) for j in range(7)]
    out['factorial'] = scope_controls.factorial_h1(12)
    out['slow_gaps'] = reset_guard.slow_control()
    print(
        'Scope, sign, multiplier, and finite positive-prefix controls checked.',
        flush=True,
    )

    out['phase_small'] = phase_basis.small_checks()
    out['phase_actual'] = phase_basis.actual_controls()
    ms = [3, 6] if quick else [3, 4, 6, 10, 18, 34]
    out['phase_filtered'] = [phase_basis.filtered(4, m) for m in ms]
    for rec in out['phase_filtered']:
        for row in rec['rows']:
            paid_above(row, {3: 14, 4: 22, 6: 42, 10: 95, 18: 237, 34: 679}[rec['m']])
    print(
        'Symbolic phase basis, full source membership, exact images and paid filters checked.',
        flush=True,
    )

    out['thue'] = short_selector.thue()
    out['selected'] = [
        r for seed in [27, 837799] for r in short_selector.selector_rows(seed)
    ]
    out['natural'] = [
        r for seed in [7, 27, 837799] for r in reset_guard.reset_rows(seed)
    ]
    out['weak'] = reset_guard.weak_source_rows(out['selected'])
    require(len(out['selected']) == 102, 'all selected actual source cuts')
    require(len(out['natural']) == 76, 'natural good complete reset rows')
    require(
        sum(len(r['rows']) for r in out['weak']) == 216, 'weak-character source rows'
    )
    require(
        sum(not a['unit_character'] for r in out['weak'] for a in r['rows']) == 84,
        'additional rows beyond the unit-numerator guard',
    )

    specs = [('ramp', j, D) for j in [4, 8, 16, 32] for D in [16, 24, 32]]
    specs += [('integer_digits', j, D) for j in [16, 64, 128] for D in [16, 32]]
    specs += [('seed27', j, D) for j in [3, 26] for D in [8, 16, 24]]
    if quick:
        specs = [('ramp', 16, 24), ('integer_digits', 16, 16), ('seed27', 26, 8)]
    out['filters'] = [prefix_filter.case(*args) for args in specs]
    out['phase_cuts'] = [
        prefix_filter.case('ramp', anchor, D)
        for anchor in ([16] if quick else [16, 32, 64])
        for D in [
            4 * (2 + anchor // 4) - 2,
            4 * (2 + anchor // 4),
            4 * (2 + anchor // 4) + 2,
        ]
    ]
    print(
        'Natural and contact guards, support horizons and original-prefix inclusions checked.',
        flush=True,
    )

    out['fibers'] = [
        image_fibers.case(kind, D)
        for kind in ['ramp', 'bounded']
        for D in ([20] if quick else [20, 32, 48, 64, 80])
    ]
    for rec in out['fibers']:
        for test in rec['tests']:
            if test['target'].startswith('short_image'):
                if rec['kind'] == 'ramp':
                    require(
                        test['coefficient_bound_closes'],
                        'two ramp image lifts satisfy the paid real bound at M=1',
                    )
                elif int(test['original_M1_value']):
                    require(
                        abs(int(test['original_M1_value'])) == 2 ** rec['L'],
                        'independent integer-bank value retains its exact price',
                    )
                    require(
                        not test['coefficient_bound_closes'],
                        'integer-bank escape cannot close',
                    )

    out['offdiagonal'] = []
    for h in [1, 2, 4]:
        for n in [12] if quick else [12, 20, 28]:
            for m in sorted({3 * n // 4, n, 5 * n // 4}):
                base = offdiagonal.pade(h, n, m)
                rec = dict(h=h, n=n, m=m, singular=base is None)
                if base:
                    cases = [
                        offdiagonal.evaluate(h, n, m, base, k)
                        for k in range(2 * max(n, m) // h + 4)
                    ]
                    rec['best'] = max(
                        (x for x in cases if x), key=lambda x: x['paid_margin']
                    )
                    rec['coefficients'] = base[:2]
                out['offdiagonal'].append(rec)
    out['simultaneous'] = []
    for h in [2, 4]:
        for r in [2] if quick else [2, 4, 6]:
            for n in [h * r - 1, h * r, (h + 1) * r]:
                base = simultaneous.simultaneous(h, n, r)
                A, B, _, K, _ = base
                cases = [
                    offdiagonal.evaluate(h, len(A) - 1, len(B) - 1, base, k)
                    for k in range(2 * max(len(A), len(B)) // h + 4)
                ]
                out['simultaneous'].append(
                    dict(
                        h=h,
                        r=r,
                        n=n,
                        contact=K,
                        A=A,
                        B=B,
                        best=max(
                            (x for x in cases if x), key=lambda x: x['paid_margin']
                        ),
                    )
                )
    print(
        'Exact image fibers and off-diagonal/simultaneous constructions checked.',
        flush=True,
    )

    out['projected'] = [
        projected_update.run(kind, 20 if quick else max_degree)
        for kind, max_degree in [('ramp', 80), ('persistent', 64), ('seed27', 48)]
    ]
    return out


def main():
    args = evidence_parser(__doc__).parse_args()
    sys.set_int_max_str_digits(0)
    if args.quick:
        print(
            'QUICK: reduced fiber, scalar, filtered-prefix and projected-update ranges.'
        )
    data = run(args.quick)
    output = HERE / 'output'
    output.mkdir(exist_ok=True)
    (output / ('quick.json' if args.quick else 'full.json')).write_text(
        json.dumps(data, indent=2) + '\n'
    )
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
