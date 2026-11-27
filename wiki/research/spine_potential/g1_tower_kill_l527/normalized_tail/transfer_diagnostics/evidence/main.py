"""Exact finite source filters, projected value classes and content controls.

Reconstructs every rational pencil and lattice from its tape. These are finite
diagnostics; no extrapolation to a cofinal ordinary-size bound is checked.
"""

from __future__ import annotations

from util.adaptive import analyze
from util.common import CHECKER, verify
from util.common_denominator import solve
from util.projection import run

from tools import evidence_parser


def source_checks():
    expected = {3: (72, 18, 24), 6: (169, 20, 36), 9: (337, 37, 48), 12: (551, 52, 61)}
    for n, target in expected.items():
        row = analyze(n, 'parity')
        verify(
            row['order'] == row['rank'] == n,
            'minimal full-column source annihilator order',
        )
        verify(
            tuple(row[key] for key in ('coefficient_H', 'monic_cost_H', 'source_gain'))
            == target,
            'primitive and monic source-filter costs',
        )
        verify(row['leading_v_a'] == 0, 'leading coefficient is prime to three')
        regular = analyze(n, 'periodic')
        verify(
            regular['order'] == 3
            and regular['coefficient_H'] == 12
            and regular['monic_cost_H'] == 11,
            'periodic three-step source filter',
        )
    control = analyze(6, 'parity', 5)
    verify(
        control['order'] == 6
        and control['coefficient_H'] == 250
        and control['monic_cost_H'] == 23,
        'multiplier-five filter control',
    )


def projection_checks():
    # E, two-primary index exponent, Taylor exponents, best individual margin,
    # certified joint margin; the last is a witness lower bound, not an optimum.
    expected = {
        3: (62, 62, [62, 0], -30, 31),
        6: (303, 435, [303, 132, 0], -152, 157),
        9: (847, 1574, [847, 499, 221, 0], -444, 453),
        12: (1829, 4204, [1829, 1260, 768, 347, 0], -970, 986),
    }
    for n, (value, index, jets, individual, joint) in expected.items():
        row = run(n, translation=int(n == 6))
        result = row['coset']
        verify(
            (result['E'], result['sigma'], result['jets']) == (value, index, jets),
            'full-source exact value, index and Taylor profile',
        )
        verify(
            row['individual_margin'] == individual,
            'individual projected minors retain their negative margin',
        )
        verify(result['margin'] >= joint, 'certified joint value-class witness')
        verify(
            result['defect'] == (7 if n == 9 else 0),
            'diagonal Taylor equality fails at order nine',
        )
        if n == 6:
            translated = row['translated_source_control']
            verify(
                translated['initial_constant_changed']
                and translated['integer_test_bank'] == 1,
                'translated control discloses its different initial condition',
            )
            verify(
                (translated['E'], translated['sigma'], translated['jets'])
                == (value, index, jets)
                and translated['margin'] <= 0,
                'local invariants survive the integer-bank translation',
            )
    for n, joint in ((6, 174), (9, 492), (12, 1057)):
        row = run(n, source_length=1)
        verify(
            row['source_rank'] == 1 and row['coset']['margin'] >= joint,
            'one-term source projection witness',
        )
    for n, joint in ((6, 166), (9, 464)):
        verify(
            run(n, source_length=2)['coset']['margin'] >= joint,
            'two-term source projection witness',
        )
    for a, eta in ((5, 1), (3, -1)):
        row = run(6, a=a, eta=eta)
        verify(
            row['coset']['E'] == 303
            and row['coset']['sigma'] == 435
            and row['coset']['jets'] == [303, 132, 0],
            'multiplier and sign transports retain the local arithmetic',
        )
    for eta in (1, -1):
        row = run(3, tape='cycle', eta=eta)
        verify(
            row['all_polynomials_vanish_at_cycle_bank'],
            'all linear projected polynomials retain the exact cyclic root',
        )
        row = run(6, tape='cycle', eta=eta)
        verify(
            row['all_projected_minors_identically_zero'],
            'higher cyclic minors are not mistaken for nonzero suppliers',
        )


def denominator_checks():
    row = solve(2, 9, 9)
    verify(
        (row['K'], row['L'], row['H'], row['V']) == (18, 26, 1491, 1305),
        'common-denominator counterexample parameters and primitive size',
    )
    verify(
        row['content_qfactorial_uncovered'] == {'18': 37, '27': 37, '36': 1},
        'proposed short q-factorial content divisor misses factor thirty-seven',
    )
    for a, eta in ((3, 1), (3, -1), (5, 1)):
        row = solve(3, 2, 1, multiplier=a, sign=eta)
        verify(
            row['coefficient_signs'] == [1, eta],
            'common-denominator sign and multiplier controls',
        )


def main():
    evidence_parser(__doc__).parse_args()
    source_checks()
    projection_checks()
    denominator_checks()
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
