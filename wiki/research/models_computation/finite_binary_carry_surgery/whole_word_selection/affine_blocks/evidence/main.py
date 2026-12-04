"""Exact evidence for phase quotients and source-dependent affine blocks.

Recomputes all claimed finite domains from words and exact arithmetic.
Checks remain active under python -O. No precomputed success is read.
The finite domains do not prove arbitrary unit-source coverage.
"""

from util import certificates, families, phases, runs, scalar, seams, states

from tools import Checker, evidence_parser


def main():
    parser = evidence_parser(__doc__, quick=False)
    parser.add_argument("--details", action="store_true")
    args = parser.parse_args()
    checker = Checker()
    cases = [
        ("coprime phase quotient and full support", phases.support_check),
        ("all-type quotient and full support", seams.all_type_ring),
        ("full ordered-seam identities", seams.seams),
        ("original all-r controls and offset235", seams.controls),
        ("exact necklace, norm, and ideal domain", certificates.necklaces_and_ideals),
        (
            "associate-width and divisor counterexamples",
            certificates.balance_and_arithmetic,
        ),
        (
            "localized quotients and native scalar controls",
            certificates.localized_quotients,
        ),
        ("bounded offset-pair domain", certificates.offset_pairs),
        ("scalar block resonance and bounded carries", scalar.check),
        ("longer scalar runs", runs.check),
        ("two-length source compiler", certificates.affine_compiler),
        ("native affine language and every complete cap", families.check),
        ("finite changing-offset state graph", states.check),
        ("exact tail cutoff and two repaired languages", certificates.tail_repairs),
    ]
    for name, run in cases:
        try:
            detail = run()
        except Exception as error:
            checker.check(name, False, repr(error))
        else:
            checker.check(name, True)
            if args.details and detail is not None:
                print(detail)
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
