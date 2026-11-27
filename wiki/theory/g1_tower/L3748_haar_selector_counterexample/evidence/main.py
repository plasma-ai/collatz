"""Complete Haar selector certificate for the actual source 5, m=4.

Checks 16385 nodes of a 32768-point symmetric trapezoid using 96-bit Arb,
degree-three spectral factors and degree-159 inverse polynomials. NumPy
generates candidates only; interval residuals, Schur stability, all terminal
coefficients and the proven quadrature error certify the stated full Haar
enclosure. Requires numpy, python-flint and tools. Default and --quick agree.
Expected runtime about 15 seconds; writes nothing. The analytic bridge is
author-recorded in the owning proof, not independently reviewed by execution.

Run: uv run --no-sync python wiki/theory/g1_tower/L3748_haar_selector_counterexample/evidence/main.py
"""

from flint import arb
from util.certificate import certify

from tools import Checker, evidence_parser


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker(quiet=True)
    result = certify()
    checker.check(
        "all spatial nodes and full inverse residuals", result["nodes"] == 16385
    )
    checker.check(
        "positive full Haar lower bound",
        result["lower"] > arb(811) / 10**6,
        str(result["lower"]),
    )
    checker.check(
        "full Haar upper bound",
        result["upper"] < arb(1407) / 10**6,
        str(result["upper"]),
    )
    checker.check("analytic derivative budget", result["derivative_bound"] < 45000)
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
