"""Exact conditional-address and Green-tail controls for L937.

Run with uv run --no-sync python and this path from the repository root.
Default and --quick agree. Cover all cylinders through depth four, with
all geometric exponents summed by their exact period, at b=1/4 and 1/3.
The common scale per depth cancels from this identity. Check the Green
conditional-mean algebra at convergent rational scales, rational
enclosures at the actual s=3/2, and pole residues through level seven.
No floating point, output files, or integer branch counterexample.
"""

from __future__ import annotations

from fractions import Fraction
from functools import cache

from tools import Checker, evidence_parser


def normalized_law(b: Fraction):
    """Return the full sum of b^(A-m) at every ternary address."""
    @cache
    def mass(depth: int, residue: int) -> Fraction:
        if depth == 0:
            return Fraction(1)
        modulus = 3**depth
        period = 2 * 3**(depth - 1)
        total = Fraction(0)
        for exponent in range(1, period + 1):
            numerator = 2**exponent * residue - 1
            if numerator % 3 == 0:
                total += b**(exponent - 1) / (1 - b**period) * mass(
                    depth - 1, numerator // 3 % (modulus // 3)
                )
        return total

    return mass


def main() -> int:
    evidence_parser(__doc__).parse_args()
    checks = Checker()
    conditional_ok, green_algebra_ok, cases = True, True, 0
    for b in (Fraction(1, 4), Fraction(1, 3)):
        mass = normalized_law(b)
        mean_factor = 1 / (3 * (1 - b))
        for depth in range(5):
            for level in range(depth + 1):
                for residue in range(3**level):
                    actual = sum(
                        (mass(depth, residue + j * 3**level) for j in range(3**(depth - level))),
                        Fraction(0),
                    ) / 3**(depth - level)
                    expected = mass(level, residue) * mean_factor**(depth - level)
                    cases += 1
                    conditional_ok = conditional_ok and actual == expected

        # The full-tail algebra is universal in its per-step scale w.
        # These rational scales make all quantities exact and gamma<1.
        w = Fraction(3, 2)
        gamma = w * mean_factor
        values = [mass(level, 3**level - 1) for level in range(5)]
        averages = [
            sum((w**j * values[j] for j in range(level)), Fraction(0))
            + w**level * values[level] / (1 - gamma)
            for level in range(5)
        ]
        for level in range(1, 5):
            complement = averages[level] - w * averages[level - 1]
            first_arrivals = [values[j] - values[j - 1] for j in range(1, level + 1)]
            expected = 1 + sum(
                (w**j * first_arrivals[j - 1] for j in range(1, level)),
                Fraction(0),
            ) + w**level * first_arrivals[-1] / (1 - gamma)
            green_algebra_ok = green_algebra_ok and gamma < 1 and complement == expected >= 0
    checks.check("all 358 complete conditional address sums agree", conditional_ok and cases == 358)
    checks.check("Green complement algebra retains the full time tail", green_algebra_ok)

    checks.check(
        "exact square enclosures for w, rho and h at s=3/2",
        Fraction(27, 8) > Fraction(9, 5)**2
        and Fraction(27, 64) < Fraction(13, 20)**2
        and Fraction(729, 512) > Fraction(19, 16)**2,
    )
    checks.check(
        "gamma lies strictly between 9/10 and 1 at s=3/2",
        Fraction(12, 7)**2 < 3 and 2 < Fraction(10, 7)**2
        and Fraction(12, 13) > Fraction(9, 10)
        and 2 < Fraction(3, 2)**2,
    )
    bound = Fraction(1, 10) * Fraction(5, 9)**32 + Fraction(23, 15) * Fraction(13, 20)**32
    checks.check(
        "full Green complement ratio at t=32 is below 1/400001",
        bound < Fraction(1, 400001)
        and 1 - Fraction(1, 400001) == 1 / (1 + Fraction(1, 400000)),
    )

    poles_ok = True
    for level in range(1, 8):
        modulus = 3**level
        period = 2 * 3**(level - 1)
        residues = {-pow(2, 1 - exponent, modulus) % modulus for exponent in range(1, period + 1)}
        poles_ok = poles_ok and residues == {x for x in range(modulus) if x % 3 != 0}
        for exponent in range(1, period + 1):
            pole = -Fraction(1, 2**(exponent - 1))
            poles_ok = poles_ok and (2**exponent * pole - 1) / 3 == -1
    checks.check("rational pullback poles cover every unit residue through level seven", poles_ok)
    return checks.finish()


if __name__ == "__main__":
    raise SystemExit(main())
