"""Exact evidence for closed-context cut transport and its tested repairs.

Default and --quick both run the complete retained coverage (14 checks).
All decisions use integers and Fraction. Output is disposable; no cached
success, private path or independent-review premise is consumed.
"""

from __future__ import annotations

import contextlib
import io
import sys
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "evidence" / "util"))
sys.path.insert(0, str(HERE / "util"))

from closed_cut_checks import (
    need, recurrence_tests, carry_tests, quadratic_tests, adaptive_tests,
    short_quadratic_and_family_tests, mixed_basis_test,
)
from context_lattice_checks import (
    exact_rank_two, saturation_test, determinant_recurrence_tests,
    window_transport_tests, minimum_crossing_tests, repeated_block_tests,
    repeated_block_finite_tail,
)
from starting_labels import check_starting_labels


def verify_report(function, result):
    """Match the fresh exact computation to the finite clauses on the pages."""
    if function is exact_rank_two:
        need(result["best"][0] ==
             "637282570953597729454471849913950184935/18490347199815764475210615016122841",
             "stated optimal strict endpoint")
        need({(int(t[1]), int(t[2])) for t in result["candidates"]} ==
             {(-7, -9), (-4, -5), (4, 5), (7, 9)}, "complete short-vector list")
    elif function is saturation_test:
        expected = {
            "r": "3639550989010292687592927908168966960575",
            "Delta": "9811197990387937172387112887811758358528",
            "index": "246706849580412354560825298271854984",
            "augmented_index": "2", "max_coefficient_bits": 162,
        }
        need(all(result[k] == value for k, value in expected.items()),
             "stated full context class, index and coefficient charge")
    elif function is quadratic_tests:
        need(result["count"] == 61425 and all(d["hi"] == "1471" for d in result["best"]),
             "complete declared quadratic census and its optimum")
    elif function is adaptive_tests:
        d = next(t for t in result if t["name"] == "306")
        expected = {"cofactor_selected": 296, "deficient": 163, "zero_slope": 398,
                    "zero_value": 0, "structural_subunit": 1, "norm_subunit": 4,
                    "max_gamma": "4355", "R_norm_less": 133, "R_norm_more": 121,
                    "H_positive": 91, "H_negative": 150}
        need(all(d[k] == value for k, value in expected.items()),
             "declared adaptive family counts")
    elif function is minimum_crossing_tests:
        need(result["total"] == 1281 and not result["survivors"],
             "complete first-contraction domain")
    elif function is repeated_block_tests:
        need(result["tested"] == result["excludes"] == 256 and
             result["native_row_checks"] == 1062, "declared repeated-block tests")
    elif function is repeated_block_finite_tail:
        need(result["checked_periods"] == 65530 and
             result["coarse_exceptions"] == [6, 7, 8, 9, 10, 17] and
             result["exact_exceptional_pairs"] == 6, "complete finite tail and exceptions")


def main():
    args = evidence_parser(__doc__).parse_args()
    if args.quick:
        print("QUICK: no coverage reduction; all 14 retained checks run.", flush=True)
    checker = Checker()
    checks = [
        ("fixed cuts, full contents and native counterexamples", recurrence_tests),
        ("period lifts, signed carries and positive defect witness", carry_tests),
        ("complete declared partial-quadratic pair census", quadratic_tests),
        ("adaptive cofactor transport at every cut", adaptive_tests),
        ("short quadratic and finite one-run calibration", short_quadratic_and_family_tests),
        ("mixed affine coefficients, forcing and height", mixed_basis_test),
        ("complete rank-two interval optimization", exact_rank_two),
        ("forcing-augmented index and exact local ceiling", saturation_test),
        ("joint determinant transport and closing seam", determinant_recurrence_tests),
        ("two-sided residue classes and overlap carries", window_transport_tests),
        ("all first-contraction words through length twelve", minimum_crossing_tests),
        ("repetition identities, native controls and parameter box", repeated_block_tests),
        ("complete two-block finite tail below 65536", repeated_block_finite_tail),
        ("99999 odd starting-label first contractions", check_starting_labels),
    ]
    for name, function in checks:
        print("Checking " + name + " ...", flush=True)
        transcript = io.StringIO()
        try:
            with contextlib.redirect_stdout(transcript):
                result = function()
                verify_report(function, result)
        except Exception as error:
            checker.check(name, False, str(error))
            print(transcript.getvalue())
        else:
            checker.check(name, True)
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
