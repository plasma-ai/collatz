"""Exact controls for L903's complete inverse-word law.

From the repository root run uv run --no-sync python followed by this path.
Default and --quick agree: full geometric exponent sums through level four
at b=1/4 and b=1/3, and all exponent tuples in {1,...,6}^m for m<=4.
The full sums use the exact period of powers of two modulo 3^m, not a
large-exponent cutoff. The separately bounded word test checks literal
integrality and the positive/negative affine difference. Integer/Fraction
arithmetic only; Python standard library and tools, no files written.
Expected runtime: a few seconds. Infinite tails and entropy use the proof.
"""

from __future__ import annotations

from collections.abc import Callable
from fractions import Fraction
from functools import cache
from itertools import product

from tools import Checker, evidence_parser


def normalized_mass(b: Fraction) -> Callable[[int, int], Fraction]:
    """Sum b^(A-m) over every admissible exponent word, exactly."""
    @cache
    def mass(m: int, n: int) -> Fraction:
        if m == 0:
            return Fraction(1)
        modulus = 3**m
        period = 2 * 3**(m-1)
        total = Fraction()
        for a in range(1, period+1):
            numerator = 2**a*n - 1
            if numerator % 3 == 0:
                total += (b**(a-1) / (1-b**period)
                          * mass(m-1, (numerator//3) % (modulus//3)))
        return total
    return mass


def main() -> int:
    """Check the complete small-level laws and literal branch controls."""
    evidence_parser(__doc__).parse_args()
    checks = Checker()
    b, bprime = Fraction(1, 4), Fraction(1, 3)
    laws = [normalized_mass(value) for value in (b, bprime)]
    complete = first_arrivals = prefixes = moments = True
    values = [[law(m, -1) for m in range(5)] for law in laws]
    rho = Fraction(9, 16)
    for m in range(5):
        for j, law in enumerate(laws):
            complete &= law(m, 2*3**m-1) == values[j][m]
            complete &= law(m, 4*3**m-1) == values[j][m]
        first_arrivals &= 1 <= values[0][m] <= Fraction(23, 14)
        moments &= values[1][m] / values[0][m] < 4
        if m:
            first_arrivals &= 0 <= values[0][m]-values[0][m-1] <= rho**m / 2
        for t in range(m+1):
            prefixes &= (values[0][t] / values[0][m]
                         >= 1 - rho**(t+1)/(2*(1-rho)))
    checks.check('complete infinite geometric sums match both positive address representatives', complete)
    checks.check('negative first-arrival increments and the exact critical sum bound',
                 first_arrivals and values[0][1]-1 == b*b/(1-b*b))
    checks.check('complete all-one prefix ratios obey the exponential error bound', prefixes)
    checks.check('complete tilted partition ratios bound the deficit exponential moment', moments)
    averages = True
    for value, law in zip((b, bprime), laws, strict=True):
        for m in range(5):
            average = sum((law(m, n) for n in range(3**m)), Fraction()) / 3**m
            averages &= average == (1 / (3*(1-value)))**m
    checks.check('complete residue averages retain the one-third branch domain factor', averages)

    matching = True
    tuples = admissible = 0
    for m in range(1, 5):
        for word in product(range(1, 7), repeat=m):
            negative, positive, total = -1, 2*3**m-1, 0
            valid = True
            for j, a in enumerate(word, start=1):
                left, right = 2**a*negative-1, 2**a*positive-1
                matching &= (left % 3 == 0) == (right % 3 == 0)
                if left % 3:
                    valid = False
                    break
                negative, positive = left//3, right//3
                total += a
                matching &= negative < 0 < positive and negative % 2 == positive % 2 == 1
                matching &= positive-negative == 2**(total+1)*3**(m-j)
            tuples += 1
            admissible += valid
    checks.check('all bounded exponent words retain literal signs, parity and full ternary precision',
                 matching and tuples == sum(6**m for m in range(1, 5)) and admissible > 0)
    # The special constants use only 3^2>2^3 and the explicit rho=9/16.
    checks.check('entropy specialization constants have exact supporting inequalities',
                 3**2 > 2**3 and rho == Fraction(3, 4)**2
                 and 1 + rho/(2*(1-rho)) == Fraction(23, 14))
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
