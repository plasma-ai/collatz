"""Exact finite controls for binary contact and pole products.

Run from the repository root with uv run --no-sync python and this path.
Default and --quick both check h in (4,6,8,12,16,24,32,48,64,96,128).
Runtime is a few seconds. Integer/rational FLINT arithmetic checks the
literal binary words, closed polynomial formulas, independent rational
reconstruction, maximal contact, coprimality, and a negative-pole sign
certificate. It also checks Hankel normalization and the improper
degree-one continuation. No floating roots or cached outputs are used.

Dependencies are python-flint, the standard library, and tools.Checker /
tools.evidence_parser. All exact inputs are embedded below. These finite
checks prove neither an asymptotic theorem nor the open WP statement.
"""

from __future__ import annotations

from fractions import Fraction
from math import prod

from flint import fmpq, fmpq_mat, fmpq_poly, fmpz_poly

from tools import Checker, evidence_parser

DEGREES = (4, 6, 8, 12, 16, 24, 32, 48, 64, 96, 128)


def formula(h: int) -> tuple[fmpz_poly, fmpz_poly, fmpz_poly, int, list[int]]:
    """Return the claimed integer numerator before division, Q, A, u, b."""
    m = (h - 2) // 2
    b = [1, 2, 4]
    for _ in range(3, h - 1):
        b.append(2 * b[-1] + 2 * b[-2])
    u = sum((-1) ** j * b[j] for j in range(1, h - 1))
    q = [1, u] + [(-1) ** (j + 1) * 2 ** (j - 1) * b[h - j] for j in range(2, h + 1)]
    a = [0] * h
    a[0] = 1
    for i in range(1, m + 1):
        a[2 * i] = -(2**i)
    a[-1] = -(2**m)
    Q, A = fmpz_poly(q), fmpz_poly(a)
    monomial = fmpz_poly([0] * (2 * h - 1) + [2 ** (3 * m + 1)])
    return A * Q - monomial, Q, A, u, b


def coefficients(word: str) -> list[int]:
    """Interpret every bit literally as an adjacent ratio exponent."""
    values = [1]
    for bit in word:
        values.append(values[-1] * (2 if bit == '1' else 1))
    return values


def contact(P: fmpz_poly, Q: fmpz_poly, c: list[int]) -> bool:
    """Test all retained coefficients of Q times the prefix minus P."""
    residual = Q * fmpz_poly(c) - P
    return all(residual[i] == 0 for i in range(len(c)))


def determinant_controls(
    checks: Checker, label: str, P: fmpz_poly, Q: fmpz_poly, c: list[int]
) -> None:
    """Check the two windows, including the exact numerator transient."""
    h = Q.degree()
    t = max(0, P.degree() - h + 1)
    m = len(c) - t - 2 * h + 1
    checks.check(label + ': determinant window exists', h >= 1 and m >= 1)
    if h < 1 or m < 1:
        return
    determinants = []
    for n in (t, t + m):
        matrix = fmpq_mat([[c[n + i + j] for j in range(h)] for i in range(h)])
        determinant = matrix.det()
        row_product = prod(c[n + i] for i in range(h))
        integer = Fraction(str(determinant))
        divisible = integer.denominator == 1 and integer.numerator % row_product == 0
        checks.check(
            f'{label}: row divisibility at {n}', divisible and determinant != 0
        )
        checks.check(
            f'{label}: squared Hadamard bound at {n}',
            determinant**2 <= row_product**2 * 2 ** (h * (h - 1)) * h**h,
        )
        determinants.append(determinant)
    multiplier = fmpq((-1) ** h * Q[h], Q[0])
    checks.check(
        label + ': exact companion determinant propagation',
        determinants[1] == determinants[0] * multiplier**m,
    )


def family_controls(checks: Checker, h: int) -> None:
    """Check formulas against the literal word and a separate linear solve."""
    numerator, Q, A, u, b = formula(h)
    P, remainder = divmod(numerator, fmpz_poly([1, -2]))
    label = f'h={h}'
    checks.check(
        label + ': exact polynomial division and degrees',
        remainder == 0 and P.degree() <= h - 1 and Q.degree() == h,
    )
    checks.check(
        label + ': primitive integer normalization and coprimality',
        P[0] == Q[0] == 1 and P.gcd(Q).degree() == 0,
    )
    word = '10' * ((h - 2) // 2) + '0' + '1' * (h - 1) + '0'
    c = coefficients(word)
    checks.check(
        label + ': literal word and all contact coefficients',
        len(c) == 2 * h and contact(P, Q, c),
    )
    predicted = -sum(int(Q[j]) * c[len(c) - j] for j in range(1, h + 1))
    ratio = Fraction(predicted, c[-1])
    checks.check(label + ': exact first failure', ratio == 2 + u and ratio > 2)
    q_rational = fmpq_poly(Q)
    checks.check(
        label + ': certified negative pole and coefficient signs',
        q_rational(fmpq(-1, 4)) < 0 < Q[0]
        and u > 0
        and all((-1) ** j * Q[j] < 0 for j in range(2, h + 1)),
    )
    checks.check(
        label + ': exact pole product and exponential radius bound',
        Q[h] == -(2 ** (h - 1)) and u >= 2 ** (h - 3),
    )

    matrix = fmpq_mat([[c[i + j] for j in range(h)] for i in range(h)])
    nonsingular = matrix.det() != 0
    checks.check(label + ': reconstruction matrix nonsingular', nonsingular)
    if not nonsingular:
        return
    solution = matrix.solve(fmpq_mat([[-c[h + i]] for i in range(h)]))
    recovered = [fmpq(1)] + [solution[h - j, 0] for j in range(1, h + 1)]
    checks.check(
        label + ': separate rational reconstruction',
        all(recovered[j] == Q[j] for j in range(h + 1)),
    )
    inverse = matrix.inv()
    inverse_cost = c[2 * h - 2] * sum(abs(inverse[h - 1, i]) * 2**i for i in range(h))
    inverse_cost /= 2 ** (h - 1)
    N = sum(abs(fmpq(Q[j])) / 2**j for j in range(h + 1))
    checks.check(
        label + ': exact inverse-row normalization',
        inverse_cost == 2 * N == 3 + 2 * sum(b[2 * i] for i in range(1, h // 2))
        and inverse_cost <= 3**h,
    )
    determinant_controls(checks, label, P, Q, c)

    c_other = [*c[:-1], 2 * c[-1]]
    solution_other = matrix.solve(fmpq_mat([[-c_other[h + i]] for i in range(h)]))
    q_other = [fmpq(1)] + [solution_other[h - j, 0] for j in range(1, h + 1)]
    checks.check(
        label + ': other bit gives the improper geometric continuation',
        q_other == [1, -2] + [0] * (h - 1) and contact(A, fmpz_poly([1, -2]), c_other),
    )
    determinant_controls(checks, label + ', improper', A, fmpz_poly([1, -2]), c_other)

    if h == 4:
        checks.check(
            'literal h=4 witness',
            fmpz_poly([1, 4, -2, -2]) == P
            and fmpz_poly([1, 2, -8, 8, -8]) == Q
            and word == '1001110'
            and q_rational(fmpq(-1, 4)) == fmpq(-5, 32),
        )
        checks.check(
            'changed numerator is detected by exact contact',
            not contact(P + fmpz_poly([0, 1]), Q, c),
        )
        extra = fmpz_poly([1, -8])
        checks.check(
            'a cancellable bad pole fails coprimality',
            (P * extra).gcd(Q * extra).degree() == 1,
        )


def main() -> int:
    """Run the full finite domain, identically in normal and quick mode."""
    evidence_parser(__doc__ or '').parse_args()
    checks = Checker()
    for h in DEGREES:
        family_controls(checks, h)
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
