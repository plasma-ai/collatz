"""Exact finite checks for signed burst bases and affine source Hankel rows.

Runs the complete declared domains in seconds. Fractions and integers decide
all checks; floating logarithms are diagnostic only. No infinite-orbit claim
is inferred from finite tapes, and no independent verification is asserted.
"""
from pathlib import Path
import json

from tools import evidence_parser
from util import boundary_checks as boundary, hankel_checks as hankel
from util.guard import checker


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    groups = (
        ("solenoid, repetition, decoder and positive-product boundaries", (
            boundary.solenoid_tests, boundary.conjugacy_tests,
            boundary.signed_nonlinear_tests, boundary.switch_tests,
            boundary.self_encoding_test, boundary.mixed_pascal_test,
            boundary.form_height_test, boundary.control_tests,
            boundary.actual_pascal_tests)),
        ("signed bases, all guards, full heights and native controls", (
            hankel.varied_basis_tests, hankel.exhaustive_native_tests,
            hankel.arbitrary_conductor_tests)),
        ("affine Hankel rows, source content, shifted banks and transport", (
            hankel.source_hankel_tests, hankel.fresh_hankel_tests,
            hankel.determinant_transport_tests, hankel.hadamard_boundary_tests)),
    )
    for label, functions in groups:
        try:
            for function in functions:
                function()
        except (RuntimeError, ArithmeticError, ValueError, OSError) as error:
            checker.check(label + ": " + str(error), False)
            print("FAIL:", label, error)
        else:
            checker.check(label, True)
            print("PASS:", label)
    inputs = Path(__file__).parent / "assets" / "hankel_rows.json"
    retained = json.loads(inputs.read_text())
    checker.check("retained native rows recomputed with all coefficients and content",
                  bool(retained) and hankel.WITNESSES == retained)
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
