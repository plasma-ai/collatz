"""Check full-divisor height transport certificates and their exact limitations.

From the repository root:
  uv run --no-sync python wiki/research/models_computation/finite_binary_carry_surgery/whole_word_selection/height_transports/evidence/main.py

Checks: all nonzero words at lengths 2..11 for the m=3,5 modular dictionary;
the complete two-phase classes of twelve specified native fixtures; two
parameterized torsion-carry witnesses; complete bounded graphs at offsets
13, 71 and 10289; full signed quotients and native phase caps; and the
factor-transfer and shared-prime counterexamples; the 15028 specified balanced
intervals and rational enclosure of the conditional k>=728 bound; and four
residual resultant pairs including the irreducible degree-37 example. Inputs
are exact in util/certificates.py and util/limits.py. Uses integer/Fraction
arithmetic, the standard library, SymPy for exact polynomial resultants and
irreducibility, and tools.Checker.
Expected runtime: seconds to a few minutes. No universal
unit-source supplier, independent review, or proof of L526 is claimed.
"""

from tools import Checker, evidence_parser
from util import certificates
from util import limits


def main():
    parser = evidence_parser(__doc__, quick=False)
    parser.add_argument("--details", action="store_true")
    args = parser.parse_args()
    checker = Checker()
    for name, run in (
        ("full-modulus height dictionary and literal decoder", certificates.representation),
        ("complete two-phase selectors and native controls", certificates.selectors),
        ("genuine threefold carries and inherited factor 157", certificates.carries),
        ("complete positive-cone exclusions and signed native caps", certificates.cone_and_signed),
        ("unit-factor descent and shared-prime cofactor failure", certificates.factor_and_cofactor),
        ("balanced-interval identity and conditional block threshold", limits.crossover),
        ("residual factor and resultant-size counterexamples", limits.residuals),
    ):
        try:
            detail = run()
        except Exception as error:
            checker.check(name, False, repr(error))
        else:
            checker.check(name, True)
            if args.details:
                print(detail)
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
