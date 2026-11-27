"""Exact evidence for minimum-root localization and guarded certificates.

Default and --quick both run the complete retained finite coverage. General
claims use their written proofs. Exact integer/Fraction arithmetic, retained
descent words, and the committed L2171 fixture are the only mathematical
inputs. Expected runtime: a few seconds. No output file is a premise.
"""

import contextlib
import io
import sys
from pathlib import Path

from tools import Checker, evidence_parser

sys.path.insert(0,str(Path(__file__).resolve().parent / "util"))

from common import need
from localization_checks import (certificate_tests, exchange_tests,
                                 localization_gap_tests, interior_tests)
from context_checks import (mixed_circuits, quotient_tests, root_repair,
                            closed_root_test, delayed_roots, small_minimum_tests)
from residue_checks import append_and_charge_tests, pin_and_prefix_tests


def main():
    args = evidence_parser(__doc__).parse_args()
    if args.quick:
        print("QUICK: all twelve retained checks run; no coverage reduction.")
    checker = Checker()
    checks = [
        ("append recurrence, charge and frozen continuations",append_and_charge_tests),
        ("signed closed pins and first-contraction fixtures",pin_and_prefix_tests),
        ("exact phase pairs, mixed certificate and native controls",certificate_tests),
        ("mechanical rotations and all prefix-transfer costs",exchange_tests),
        ("finite localization gap and exact tail comparisons",localization_gap_tests),
        ("bounded interior census and retained conductor witnesses",interior_tests),
        ("parameterized mixed products and ordinary norm floors",mixed_circuits),
        ("moving quotients and bounded exponent-change guards",quotient_tests),
        ("guarded polynomials, factorial contents and literal forcing",root_repair),
        ("modified closed word beyond the local ceiling",closed_root_test),
        ("arbitrarily delayed-root construction at four lengths",delayed_roots),
        ("all fifteen small minimum descent witnesses",small_minimum_tests),
    ]
    for name,function in checks:
        print("Checking "+name+" ...",flush=True)
        transcript = io.StringIO()
        try:
            with contextlib.redirect_stdout(transcript):
                result = function()
                if function is mixed_circuits:
                    need(result["identities"] == 5840,"mixed-circuit domain")
                elif function is quotient_tests:
                    need(result["rows"] == 23000 and result["bounded_shift_rows"] == 137512,
                         "declared quotient domains")
                elif function is root_repair:
                    need(result["upper_exclusive"] == 26047 and result["fixed_divisor_cases"] == 128,
                         "declared root and factorial domains")
        except Exception as error:
            checker.check(name,False,str(error))
            print(transcript.getvalue())
        else:
            checker.check(name,True)
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
