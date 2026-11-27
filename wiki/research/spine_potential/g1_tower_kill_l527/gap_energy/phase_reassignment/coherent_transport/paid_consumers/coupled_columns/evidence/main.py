# evidence: full
"""Replay signed rounding, original-unit mass and bounded phase consumers.

From the repository root, run:
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/coherent_transport/paid_consumers/coupled_columns/evidence/main.py

The deterministic full suite reconstructs deep/CRT inputs and actual control
orbits from their retained constructors. Exact integer and Fraction arithmetic
checks the declared formulas and bounded two-phase optima. Mixed-output
searches use numerical selectors with exact replay; they are not certificates
of a global optimum. The pinned repository Python environment is required.
The suite takes several minutes and writes only disposable output/. --quick
runs the small rectangle/root, structural, mass-norm and sharpness checks,
omitting deep searches, raw fixtures and the large rounding domains. It does
not verify the cofinal H1 estimate, the imported arithmetic premise, or L527.
"""

import contextlib
import json
from pathlib import Path
import sys
import time
import traceback

from tools import Checker, evidence_parser

sys.path.insert(0, str(Path(__file__).resolve().parent / 'util'))
import allocation_checks as a
import rounding_checks as r


def survivor_domains():
    return [a.survivors(*args) for args in
            [(6,32,12,12),(8,32,24,10),(8,16,24,10),(10,32,32,8)]]


def main():
    args = evidence_parser(__doc__).parse_args()
    output = Path(__file__).resolve().parent / 'output'
    output.mkdir(exist_ok=True)
    checker = Checker()
    steps = [
        ('suffix_lifts', a.lift_tests),
        ('sparse_survivors', survivor_domains),
        ('cofactor_change', a.cofactor_tests),
        ('structural_controls', a.structural_tests),
        ('dyadic_mixed_outputs', a.mixed_tests),
        ('clipped_root_windows', r.clipped_root_validation),
        ('two_phase_rectangles', r.phase_fixtures),
        ('raw_unit_mass', r.raw_tests),
        ('mass_norm_separation', r.geometric_mass_norm),
        ('fractional_rounding', r.balanced_tests),
        ('joint_rounding', r.joint_rounding_tests),
        ('sharpness', r.sharpness_tests),
        ('mixed_phase_outputs', r.mixed_phase_tests),
    ]
    if args.quick:
        print('Reduced coverage: small rectangles, clipped roots, structural controls, '
              'mass-norm witnesses and sharpness only.', flush=True)
        steps = [
            ('structural_controls', a.structural_tests),
            ('clipped_root_windows', r.clipped_root_validation),
            ('small_rectangles', r.rectangle_validation),
            ('mass_norm_separation', r.geometric_mass_norm),
            ('sharpness', r.sharpness_tests),
        ]
    for label, run in steps:
        print(f'Checking {label}', flush=True)
        started = time.monotonic()
        try:
            with (output / f'{label}.json').open('w') as stream:
                with contextlib.redirect_stdout(stream):
                    result = run()
                    print(json.dumps(result, indent=2, default=str))
        except Exception:
            checker.check(label, False, traceback.format_exc())
        else:
            checker.check(label, True)
        print(f'Finished {label} in {time.monotonic() - started:.1f}s', flush=True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
