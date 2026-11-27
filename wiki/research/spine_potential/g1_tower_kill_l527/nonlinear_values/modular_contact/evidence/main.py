"""Reconstruct paid contact sources, full kernel updates and root controls.

From the repository root:
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/nonlinear_values/modular_contact/evidence/main.py

Checks complete numerator truncations, finite rational prefix orders, full
coefficient contents, complete literal norms, sign guards, and actual integer
roots. Also checks unit-division cost failures, dependent past congruences,
a nonprincipal congruence source and a sharp factorial-content example.
Also reconstructs eight image lifts, thirty paid linear sources and seventeen
complete kernel-window sources. Checks target minima, full-kernel transport,
evaluated guards, rational root guards and quadratic precision bounds.
All arithmetic is exact standard-library integer/fraction arithmetic, with
the repository Checker harness. Complete inputs are in assets/; no
private files, network, lattice library or optimization solver are needed.
Normally completes in a few seconds. These are finite witness checks, not
an optimum or an H1 root-separation result. Failure remains nonzero under -O.
"""

from __future__ import annotations

import json
from pathlib import Path

from util import (
    anchor_checks,
    image_lifts,
    linear_checks,
    quotient_checks,
    refinement_checks,
    witness_checks,
)

from tools import Checker, evidence_parser


def main():
    evidence_parser(__doc__ or '', quick=False).parse_args()
    checker = Checker()
    home = Path(__file__).resolve().parent
    witnesses = json.loads((home / 'assets' / 'witnesses.json').read_text())
    checker.check(
        'specified witness domain',
        [(w['label'], w['role']) for w in witnesses]
        == [
            ('strict', 'guarded'),
            ('TM', 'guarded'),
            ('rough_filler', 'guarded'),
            ('critical_floor', 'guarded'),
            ('critical_ceil', 'guarded'),
            ('digit_bank_7', 'guarded'),
            ('digit_bank_7', 'root_control'),
            ('plus_cycle', 'root_control'),
            ('minus_cycle', 'root_control'),
            ('five_cycle', 'root_control'),
        ],
    )
    checked = [witness_checks.verify(w) for w in witnesses]
    checker.check(
        'displayed source parameter domain',
        [(w['L'], w['D'], w['T'], w['J'], w['b']) for w in witnesses]
        == [(60, 3, 197, 15, 16)] * 7 + [(24, 3, 80, 6, 16)] * 3,
    )
    checker.check(
        'both offsets and multiplier five',
        [(w['p'], w['sign']) for w in witnesses] == [(3, -1)] * 8 + [(3, 1), (5, -1)],
    )
    checker.check(
        'displayed prescribed coefficients',
        [w['c'] for w in checked[:5]] == [1, -1, -1, -1, 16],
    )
    checker.check(
        'evaluated contact differs from high formal contact',
        all(w['formal_order'] == 61 and w['T'] == 197 for w in checked[:6]),
    )
    checker.check(
        'displayed guarded gains',
        [w['gain_floor'] for w in checked[:6]] == [97, 97, 97, 97, 91, -5],
    )
    checker.check(
        'all good controls retain their actual bank',
        [w['roots'] for w in checked[6:]] == [[7], [1], [5], [3]],
    )
    for z in (1, 3, 5, 7, 9, 16):
        checker.check(
            'Delta root ' + str(z),
            (witness_checks.F(9 * (z - 7), 4096) == 0) == (z == 7),
        )
    unit = anchor_checks.unit_search()
    checker.check('unit division can increase norm', unit['WU'] > unit['WV'])
    unit_good = anchor_checks.good_unit_counterexample()
    checker.check(
        'unit division can lose goodness', unit_good['quotient_gain'] == [2, 3]
    )
    anchors = anchor_checks.anchors()
    checker.check(
        'last past modulus is not the product modulus',
        anchors['shifted'][11] == 487
        and anchors['last_modulus'] == 243
        and anchors['false_product_modulus'] == 531441,
    )
    loss = anchor_checks.factorial_content_loss()
    checker.check(
        'factorial loss can be sharp',
        loss['uniform_v3'] == 4 and loss['content_v3'] == 3,
    )
    images = json.loads((home / 'assets' / 'image_lifts.json').read_text())
    checker.check(
        'specified image-lift input domain',
        [(w['label'], w['L'], w['D'], w['T'], w['J'], w['b']) for w in images]
        == [('strict', 60, 3, 197, 15, 16), ('rough_filler', 60, 3, 197, 15, 16)]
        + [
            (label, 200, 3, 650, 50, 16)
            for label in ('strict', 'rough_filler', 'digit_bank_7')
        ]
        + [
            (label, 24, 3, 80, 6, 16)
            for label in ('plus_cycle', 'minus_cycle', 'five_cycle')
        ],
    )
    lifts = []
    for w in images:
        result = image_lifts.verify(w)
        lifts.append(result)
        checker.check('complete image lift ' + w['label'] + ' L' + str(w['L']), True)
    checker.check(
        'image-lift displayed gain floors',
        [w['gain_floor'] for w in lifts] == [97, 98, 328, 328, 324, 26, 31, 13],
    )
    checker.check(
        'the priced lift itself certifies the two asymptotic-scale examples',
        [w['theorem_guard'] for w in lifts]
        == [False, False, True, True, False, False, False, False],
    )
    checker.check(
        'image-lift bank roots survive',
        [w['roots'] for w in lifts[4:]] == [[7], [1], [5], [3]],
    )
    checker.check(
        'digit lifts and both image congruences', image_lifts.algebra_checks()
    )
    checker.check('raw deep-block product first test', image_lifts.raw_block_checks())
    linear = json.loads((home / 'assets' / 'dirichlet_images.json').read_text())
    labels = (
        'strict',
        'rough_filler',
        'critical_floor',
        'critical_ceil',
        'digit_bank_7',
        'rational_7_5',
        'quadratic',
        'plus_cycle',
        'minus_cycle',
        'five_cycle',
    )
    checker.check(
        'linear collision domain',
        [(w['label'], w['k']) for w in linear]
        == [(label, k) for label in labels for k in (64, 128, 256)],
    )
    for w in linear:
        linear_checks.check(w)
        checker.check('paid linear source ' + w['label'] + ' ' + str(w['k']), True)
    windows = json.loads((home / 'assets' / 'kernel_windows.json').read_text())
    checker.check('complete kernel window domain', len(windows) == 17)
    for w in windows:
        refinement_checks.verify(w)
        checker.check('complete source window ' + w['label'] + ' ' + str(w['L']), True)
    transport = json.loads((home / 'assets' / 'transport_inputs.json').read_text())
    checker.check(
        'full-kernel transport comparisons', quotient_checks.transport_checks(transport)
    )
    checker.check('binary kernel bases', quotient_checks.binary_kernel_checks())
    minima = json.loads((home / 'assets' / 'target_distance.json').read_text())
    checker.check('exact target minima', quotient_checks.minimum_checks(minima))
    quadratic = json.loads((home / 'assets' / 'quadratic_price.json').read_text())
    checker.check('quadratic domain', len(quadratic) == 24)
    checker.check(
        'quadratic precision bounds', quotient_checks.quadratic_checks(quadratic)
    )
    repairs = json.loads((home / 'assets' / 'root_repairs.json').read_text())
    checker.check(
        'rational integer guards',
        quotient_checks.rational_checks(repairs['rational_guard']),
    )
    checker.check(
        'paid root division',
        quotient_checks.root_division_checks(
            repairs['root_division'], windows, minima['rows']
        ),
    )
    guards = json.loads((home / 'assets' / 'guard_examples.json').read_text())
    for w in guards:
        image_lifts.verify(w)
        f = linear_checks.coefficients(w['label'], w['T'])
        B = sum(f[i] * 2**i * w['p'] ** (w['L'] - i) for i in range(w['L'] + 1))
        image_norm = 2 ** w['J'] * sum(
            abs(a) * w['b'] ** k for k, a in enumerate(w['E'])
        )
        checker.check(
            'evaluated guard passes although literal guard fails',
            image_norm < w['p'] ** w['L'] + B
            and w['correction_ratio'][0] > w['correction_ratio'][1],
        )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
