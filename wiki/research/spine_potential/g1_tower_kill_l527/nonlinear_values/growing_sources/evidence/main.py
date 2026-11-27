"""Check complete nonlinear sources, prescribed directions and scope controls.

Run from the repository root:
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/nonlinear_values/growing_sources/evidence/main.py

The full deterministic check consumes 19 literal polynomial witnesses in
assets/, reconstructs their word coefficients, exact rational residuals,
complete image contents, source costs and claimed root guards, and rejects
an altered valuation. It also checks 240 specialization-deflation examples,
three inflated actual sources, five bounded formal relation boxes, the
Thue-Morse filler decomposition, the formal H1 tail counterexample, all
three cyclic arithmetic controls, the digit bank seven and the retained
Delta root. It reconstructs the ten-column circuit and polynomial-shift
failures, including all 420 assessed rows. Arithmetic is exact Python
integers and fractions plus FLINT integer polynomials and modular rank;
the existing compressed-source helper also imports mpmath for display.
Runtime is normally a few minutes, with one computational thread.

These finite checks do not prove the infinite source-cost or formal
independence theorems, any search optimum, cofinal root separation, or L527.
Inputs are resolved from this directory; there are no private or network
inputs. Generated reports go only to ignored output/. Failure checks remain
active with python -O. No reduced quick mode is offered.
"""

from __future__ import annotations

import contextlib
import importlib
import json
import sys
from fractions import Fraction
from pathlib import Path

from tools import Checker, evidence_parser


def main():
    evidence_parser(__doc__ or '', quick=False).parse_args()
    sys.set_int_max_str_digits(0)
    home = Path(__file__).resolve().parent
    output = home / 'output'
    output.mkdir(exist_ok=True)
    checker = Checker()
    for module, entry in (
        ('full_source_checks', 'run'),
        ('prescribed_checks', 'main'),
        ('specialization_deflation', 'run'),
        ('structural_checks', 'run'),
        ('wider_sources', 'run'),
        ('shifted_height', 'run'),
    ):
        target = importlib.import_module('util.' + module)
        with (output / (module + '.txt')).open('w') as log:
            with contextlib.redirect_stdout(log):
                getattr(target, entry)()
        print('Checked:', module, flush=True)

    def read(name):
        return json.loads((output / name).read_text())

    full = read('witness_checks.json')
    prescribed = read('press_witness_checks.json')
    inputs = json.loads((home / 'assets' / 'prescribed_witnesses.json').read_text())
    checker.check('seven full-source witnesses', len(full) == 7)
    checker.check(
        'twelve prescribed and graded witnesses', len(prescribed['checked']) == 12
    )
    expected = [
        ('strict', 60, 3, 197, 77),
        ('strict', 100, 3, 326, 144),
        ('strict', 160, 3, 511, 233),
        ('TM', 120, 2, 229, 15),
        ('TM', 180, 2, 362, 48),
        ('digit_bank_7', 60, 3, 181, -9),
        ('plus_cycle', 60, 2, 860, 853),
        ('minus_cycle', 60, 2, 860, 764),
        ('five_cycle', 60, 2, 860, 852),
        ('critical_floor', 4, 20, 20, 7),
        ('critical_ceil', 5, 20, 20, 6),
        ('digit_bank_7', 7, 20, 228, 210),
    ]
    checker.check(
        'retained witness parameter domain',
        [
            (row['label'], row['L'], row['D'], row['T'], row['gain_floor'])
            for row in inputs
        ]
        == expected,
    )
    bounds = {
        (row['label'], row['L']): limit
        for row, limit in zip(
            (inputs[0], inputs[1], inputs[2], inputs[3], inputs[5]),
            (568, 189, 416, 158, 84),
        )
    }
    for row in inputs:
        if row['guard_kind'] == 'lowjet':
            checker.check(
                'displayed correction ratio ' + row['name'],
                Fraction(*row['correction_ratio'])
                < Fraction(bounds[row['label'], row['L']], 1000),
            )
    checker.check('valuation mutation rejected', prescribed['order_mutation_rejected'])
    checker.check(
        'entropy bound and Delta root',
        prescribed['entropy_bound'] and prescribed['delta_root'] == 7,
    )
    checker.check(
        'strict large-bank gain floor',
        full[0]['bound'] == 2**40 and full[0]['gain_floor'] == 74,
    )
    checker.check(
        'filler full-source gain floor',
        full[1]['bound'] == 1024 and full[1]['gain_floor'] == 89,
    )
    deflation = read('specialization_deflation.json')
    checker.check(
        'deflation domain coverage',
        deflation['randomized_exact_cases'] == 240
        and deflation['actual_source_cases'] == 3,
    )
    structural = read('structural_checks.json')
    checker.check(
        'complete filler cell identity',
        structural['tm_filler_paired_identity'] and structural['tm_filler_cells'] == 14,
    )
    checker.check('five scoped relation boxes', len(structural['relation_boxes']) == 5)
    checker.check('six formal tail tests', len(structural['tail_counterexample']) == 6)
    wider = read('wider_TM_12_3_10_1.json')
    checker.check(
        'all ten-column circuits assessed',
        wider['minors'] == 210
        and wider['circuits'] == 120
        and len(wider['rows']) == 240,
    )
    checker.check(
        'no successful row in the enlarged finite family',
        wider['good'] == 0 and wider['best']['gain_floor'] == -47,
    )
    shifted = read('shifted_12_4.json')
    checker.check(
        'all shifted reductions assessed',
        len(shifted['rows']) == 180 and shifted['cuts'] == [672, 1035, 1039],
    )
    checker.check(
        'shifted finite family remains below threshold',
        not any(row['good'] for row in shifted['rows'])
        and max(row['gain_floor'] for row in shifted['rows']) == -47,
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
