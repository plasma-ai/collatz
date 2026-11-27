"""Exact source and bank formulas supporting the paired Thue obstruction.

Run from the repository root. No external inputs; a few seconds.
The all-order finite-alphabet argument is proved in mathematical text.
"""

from __future__ import annotations

from fractions import Fraction
from math import gcd

from tools import Checker, evidence_parser


def sigma(n: int) -> int:
    """Return the Thue sign at a nonnegative index."""
    return (-1) ** n.bit_count()


def base_depth(j: int) -> int:
    """Return the unperturbed three-phase depth."""
    return 1 + (j + 2) // 3


def check_pairing(checker: Checker) -> None:
    """Compare two original reset steps with each paired-source formula."""
    for a in (3, 5):
        q = Fraction(a, 2)
        for eta in (-1, 1):
            for m in range(48):
                left, right = base_depth(2 * m), base_depth(2 * m + 1)
                bit = (1 - sigma(m)) // 2
                y = Fraction(7, 3)
                paired = []
                for e in (bit, 1 - bit):
                    step = (q ** (left + e) * y + eta) / 2
                    step = (q ** (right + 1 - e) * step + eta) / 2
                    source = eta * (q ** (right + 1 - e) + 2) / 4
                    checker.check(
                        f'a={a},eta={eta},m={m},e={e}: two steps',
                        step == q ** (left + right + 1) * y / 4 + source,
                    )
                    paired.append(step)
                source = Fraction(eta, 2) + Fraction(eta, 8) * q**right * (
                    (q + 1) + (q - 1) * sigma(m)
                )
                checker.check(
                    f'a={a},eta={eta},m={m}: sign source',
                    paired[0] == q ** (left + right + 1) * y / 4 + source,
                )
                checker.check(
                    f'a={a},eta={eta},m={m}: complementary difference',
                    paired[0] - paired[1]
                    == Fraction(eta, 4) * q**right * (q - 1) * sigma(m),
                )
                checker.check(
                    f'a={a},eta={eta},m={m}: complementary sum',
                    paired[0] + paired[1]
                    == q ** (left + right + 1) * y / 2
                    + Fraction(eta, 4) * (q**right * (q + 1) + 4),
                )
                checker.check(
                    f'a={a},eta={eta},m={m}: phase depth',
                    right == 2 * (m // 3) + (2, 2, 3)[m % 3],
                )


def check_bank(checker: Checker) -> None:
    """Compare independently generated moments with the quadratic blocks."""
    for a in (3, 5):
        r = Fraction(2, a)
        for length in (1, 2, 4, 8):
            exponent = 0
            direct = Fraction(1)
            for j in range(1, 6 * length):
                exponent += base_depth(j) + (1 - sigma(j)) // 2
                direct += 2**j * r**exponent
            regrouped = Fraction(0)
            for s in range(3):
                c, d = (0, 5, 11)[s], (3, 8, 15)[s]
                for k in range(length):
                    bit = (1 - sigma(3 * k + s)) // 2
                    exponent = 6 * k * k + (4 * s + 12) * k + c
                    regrouped += 4**s * 64**k * r**exponent * (1 + (r - 1) * bit)
                    regrouped += (
                        2 * 4**s * 64**k * r ** (6 * k * k + (4 * s + 14) * k + d)
                    )
            checker.check(
                f'a={a},length={6 * length}: original bank prefix',
                direct == regrouped,
            )


def check_doubling(checker: Checker) -> None:
    """Check exact finite quadratic decompositions without convergence claims."""
    x, y = Fraction(2, 3), Fraction(4, 9)
    for depth in range(1, 5):
        h, length = 2**depth, 6
        left = sum(
            (sigma(n) * x ** (n * n) * y**n for n in range(h * length)),
            Fraction(0),
        )
        right = Fraction(0)
        for b in range(h):
            inner = sum(
                (
                    sigma(k)
                    * (x ** (h * h)) ** (k * k)
                    * (x ** (2 * h * b) * y**h) ** k
                    for k in range(length)
                ),
                Fraction(0),
            )
            right += sigma(b) * x ** (b * b) * y**b * inner
        checker.check(f'doubling depth={depth}: exact finite sum', left == right)
        checker.check(
            f'doubling depth={depth}: distinct arguments',
            len({x ** (2 * h * b) for b in range(h)}) == h,
        )
        for phase in range(3):
            left = sum(
                (sigma(3 * n + phase) * x ** (n * n) * y**n for n in range(h * length)),
                Fraction(0),
            )
            right = Fraction(0)
            for b in range(h):
                carry, residue = divmod(3 * b + phase, h)
                inner = sum(
                    (
                        sigma(3 * k + carry)
                        * (x ** (h * h)) ** (k * k)
                        * (x ** (2 * h * b) * y**h) ** k
                        for k in range(length)
                    ),
                    Fraction(0),
                )
                right += sigma(residue) * x ** (b * b) * y**b * inner
            checker.check(
                f'doubling depth={depth},phase={phase}: exact finite sum',
                left == right,
            )


def check_truncation(checker: Checker) -> None:
    """Check the complete primitive residual in the uniform-truncation repair."""
    for a in (3, 5):
        for eta in (-1, 1):
            for n in (3, 6, 12, 13, 18, 24):
                depths = [base_depth(j) + (1 - sigma(j)) // 2 for j in range(n + 2)]
                sums, times, intercepts = [0], [0], [0]
                for j in range(n + 1):
                    sums.append(sums[-1] + depths[j])
                    times.append(times[-1] + 1 + depths[j + 1])
                    intercepts.append(
                        a ** depths[j] * intercepts[-1] + eta * 2 ** times[j]
                    )
                slope, intercept = a ** sums[n], intercepts[n]
                norm = slope + abs(intercept)
                prefix = f'a={a},eta={eta},n={n}'
                checker.check(
                    f'{prefix}: complete primitive gcd', gcd(slope, intercept) == 1
                )
                checker.check(
                    f'{prefix}: ordinary norm bound', slope <= norm <= 4 * slope
                )
                checker.check(
                    f'{prefix}: clock identity',
                    times[n] == sums[n] + n + depths[n] - depths[0],
                )
                modulus = 2 ** (times[n] + 1)
                bank = -eta * sum(
                    2 ** times[j] * pow(a, -sums[j + 1], modulus) for j in range(n + 1)
                )
                checker.check(
                    f'{prefix}: exact dyadic value',
                    (slope * bank + intercept) % modulus == 2 ** times[n],
                )
                if n >= 13:
                    checker.check(
                        f'{prefix}: negative exact margin', 2 ** times[n] < norm
                    )


def main() -> int:
    """Run all formula checks; failures remain active with Python optimization."""
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    check_pairing(checker)
    check_bank(checker)
    check_doubling(checker)
    check_truncation(checker)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
