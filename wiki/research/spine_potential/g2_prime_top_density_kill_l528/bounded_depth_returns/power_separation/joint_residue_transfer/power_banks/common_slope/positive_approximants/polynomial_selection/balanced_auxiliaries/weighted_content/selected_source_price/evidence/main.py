"""Exact finite checks for selected faces and source-dependent Abel prices.

Checks analytic rational separator certificates; complete primitive face
projection and rounding; original guarded T1, GE and literal sources;
full-tape cofactor identities, source erasure, affine indices and prices;
and the periodic-border counterexample with its supported repair.
Integer/Fraction/python-flint arithmetic carries the exact verdicts. SciPy only
proposes positive faces, repaired and checked exactly before acceptance.
Also checks finite source pins, root peeling, the all-order automatic
counterexample, its two paid repairs and delayed diagonal banks.
Also checks complete quotient and residue lifts, exact price counterexamples,
phase transport, repetition and endpoint bounds. The seven Fourier records
are explicitly exploratory double-precision normalization tests, not proofs
of the exact Fourier lower bound.
Expected runtime is a few minutes on one CPU. Default is the full suite; finite checks do not establish an infinite supplier.
"""

from __future__ import annotations
import contextlib
import json
from fractions import Fraction
from pathlib import Path
import runpy
import sys
from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
STAGES = (
    ('signed_smoothing', 'signed_smoothing.py', (), 5),
    ('growing_faces', 'growing_faces.py', (), 29),
    ('positive_rounding', 'positive_rounding.py', (), 3),
    ('literal_faces', 'literal_faces.py', (), 6),
    ('variable_abel', 'variable_abel.py', (), 117),
    ('word_charge', 'word_charge.py', (), 27),
    ('affine_abel', 'affine_abel.py', (), 37),
    ('pascal_formal', 'pascal.py', ('formal',), 18),
    ('pascal_actual', 'pascal.py', ('actual',), 13),
    ('extra_fixtures', 'extra_fixtures.py', (), 7),
    ('border_projection', 'border_projection.py', (), 6),
    ('pin_small', 'pin_checks.py', ('small',), 4),
    ('pin_fixtures', 'pin_checks.py', ('fixtures',), 19),
    ('bank_identities', 'bank_identities.py', (), 15),
    ('root_branches', 'root_peeling.py', ('manufactured',), 1),
    ('root_formal', 'root_peeling.py', ('formal',), 36),
    ('root_actual', 'root_peeling.py', ('actual',), 15),
    ('root_source_change', 'root_peeling.py', ('held_ge',), 1),
    ('automatic_obstruction', 'automatic_obstruction.py', (), 26),
    ('delayed_formal', 'delayed_banks.py', ('formal',), 27),
    ('delayed_actual', 'delayed_banks.py', ('actual',), 18),
    ('delayed_controls', 'delayed_banks.py', ('controls',), 5),
    ('price_rates', 'price_rates.py', (), 8),
    ('quotient_correction', 'quotient_correction.py', (), 20),
    ('nonunit_prices', 'nonunit_prices.py', (), 12),
    ('real_image_lifts', 'real_image_lifts.py', (), 10),
    ('residue_lifts', 'residue_lifts.py', (), 20),
    ('selected_phase', 'residue_lifts.py', ('--phase',), 2),
    ('phase_transport', 'phase_transport.py', (), 2),
    ('joint_phase', 'joint_phase.py', (), 28),
    ('endpoint_exact', 'endpoint_checks.py', ('exact',), 7),
    ('endpoint_signed', 'endpoint_checks.py', ('signed',), 6),
    ('endpoint_fourier', 'endpoint_checks.py', ('fourier',), 7),
    ('price_witnesses', 'price_witnesses.py', (), 2),
)


def retained_verdicts(name, records):
    """Reject unresolved numerical proposals in the retained fixture scope."""
    if name == 'pin_small':
        return all(not row.get('counterexamples') for row in records)
    if name == 'delayed_formal':
        return all(
            row['status'] == 'exact_positive_face'
            and (row['a'] not in (243, 2187) or row['paid_basis_rows'] == row['rank'])
            for row in records
        )
    if name == 'delayed_actual':
        return all(
            row['status'] in ('exact_positive_face', 'exact_separator')
            and row['nonzero_source_basis_rows'] > 0
            and Fraction(row['selected_source_price']) >= 1
            for row in records
        )
    if name == 'delayed_controls':
        return all(
            row.get('all_differences_zero')
            or (
                row['status'] == 'exact_positive_face'
                and row['all_diagonal_columns_eligible']
                and row['nonzero_source_basis_rows'] > 0
                and Fraction(row['selected_source_price']) >= 1
            )
            for row in records
        )
    return True


def main():
    parser = evidence_parser(__doc__, quick=False)
    parser.add_argument('--output-dir', type=Path, default=HERE / 'output')
    parser.add_argument('--stage', choices=[s[0] for s in STAGES])
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)
    sys.path.insert(0, str(HERE / 'util'))
    import checks

    checker = Checker()
    for name, filename, argv, expected in STAGES:
        if args.stage and name != args.stage:
            continue
        print('checking ' + name, flush=True)
        checks.CHECKER = Checker(quiet=True)
        log = args.output_dir / (name + '.log')
        old_argv = sys.argv
        try:
            sys.argv = [filename, *argv]
            with log.open('w') as stream, contextlib.redirect_stdout(stream):
                runpy.run_path(str(HERE / 'util' / filename), run_name='__main__')
                print(checks.CHECKER.summary())
            records = [
                json.loads(line)
                for line in log.read_text().splitlines()
                if line.startswith('{')
            ]
            ok = (
                checks.CHECKER.passed
                and len(records) == expected
                and retained_verdicts(name, records)
            )
            detail = (
                f'{len(records)} records, expected {expected}; '
                + checks.CHECKER.summary()
            )
        except (Exception, SystemExit) as error:
            ok, detail = False, f'{type(error).__name__}: {error}'
        finally:
            sys.argv = old_argv
        if not checker.check(name, ok, detail):
            return checker.finish()
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
