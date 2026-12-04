"""Check the complete finite ranges and tail bases used in L9583.

The analytic tail consumes L328. These integer checks do not certify
that imported theorem or exclude positive integer cycles.

Full command from the repository root:
  uv run --no-sync python wiki/theory/models_computation/L9583_positive_unit_word_size_bounds/evidence/main.py
Dependencies: standard-library integer/Fraction arithmetic and the repository
tools harness. Expected runtime: less than one second. The two finite domains
are 2<=k<=102 and 1<=k<=127; the remaining checks are explicit integer bases.
"""

from fractions import Fraction

from tools import Checker, evidence_parser


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    check = Checker()
    ratios = []
    for k in range(2, 103):
        a = 3**k
        p = a.bit_length()
        ratios.append((Fraction((2**p-a)*2**k, a), p, k))
    check.check("all minimum-p separation tests, 2<=k<=102",
                all(r >= 1 for r, _, _ in ratios))
    check.check("finite minimum ratio and its type",
                min(ratios) == (Fraction(40, 27), 5, 3))
    check.check("separation tail base at k=103", 2**103 > 540*103**14)
    check.check("separation tail monotonicity from k=20", 21**14 < 2*20**14)
    products = []
    for k in range(1, 128):
        a = 3**k
        q = 1 << a.bit_length()
        c = 3*2**k
        products.append(q*c**k > a*(c+1)**k)
    check.check("all minimum product tests, 1<=k<=127", all(products))
    check.check("minimum tail base at k=128", 2**128 > 180*128**15)
    check.check("minimum tail monotonicity from k=22", 23**15 < 2*22**15)
    check.check("half-3^k minimum induction base at k=2", 2*2*(1+2**2) < 3**3)
    # Two rational fixed words exercise the stated scope, not a unit source.
    check.check("rational word 11100 satisfies the size bounds",
                Fraction(76, 5) < 2**5 and Fraction(19, 5) < 2**3
                and 2*Fraction(19, 5) < 3**3)
    check.check("rational word 1100 satisfies the size bounds",
                Fraction(20, 7) < 2**4 and Fraction(5, 7) < 2**2
                and 2*Fraction(5, 7) < 3**2)
    return check.finish()


if __name__ == "__main__":
    raise SystemExit(main())
