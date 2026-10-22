"""Exact finite controls for full-profile arithmetic screening.

Run from the repository root with uv run --no-sync python and this path.
Default and --quick check the same retained inputs. Python Fraction and
python-flint provide exact arithmetic, with explicitly bounded finite domains.
The expected runtime is under one minute on one thread.

Checks: a proper wrong-sign contact row after reanchoring; its real sign
at the actual depth-1990028 plateau point; its exact preceding-run
3-adic congruence there; all nine internal past comparisons at depths
6, 8 and 12; rejection at the first external past step, with two
periodic controls; a residual-valuation failure; and a tied Newton
face whose valuation rises after cancellation. These controls refute
an inference from passing the
past comparison to a positive rational function. They do not supply
uniform coverage or prove a logarithmic-depth counterexample. Additional
small exact controls check the sparse contact-word count and common-root
division for narrow denominator bands. Value-dependent correction controls
check centered rational representatives, simple and repeated determinant
roots, their coefficient prices, and prescribed integer-kernel witnesses.
The same controls check exact model-denominator divisors and the empty
certificate produced by a numerator-only split of a repeated root.
Prescribed joint-image controls check the full normalized common-root
lattice, certificate monotonicity, literal prefix transport and a
two-multiplier degree-for-height correction.
Constant-span saturation checks preserve the exact coefficient-height
bound and distinguish strict certificate gain from an empty result.
Full-image and iterated-root controls check primitive literal congruence
indices, complete repeated-root prices, cheap polynomial relations where
constant ones are expensive, and the failure of a higher-derivative shortcut.
Graded-image controls test a linear binary lifting delay, exact relative
membership and a polynomial replacement through all evaluation roots.
The unbounded theorems L766-L772 and L782 are not inferred from these controls.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import pairwise

from flint import ctx, fmpz, fmpz_poly
from util.denominator_controls import denominator_controls
from util.graded_lift_controls import graded_lift_controls
from util.joint_image_controls import joint_image_controls
from util.repair_controls import all_repair_controls
from util.root_descent_controls import root_descent_controls

from tools import Checker, evidence_parser

ctx.threads = 1

P = [1, -9, 16, -10, 30]
Q = [1, -10, 24, -16, 16, -16]
SHIFTED_P = [1, -8, 6, 14, 16]
COEFFICIENTS = [1, 1, 2, 2, 2, 4, 8, 16, 32, 32]
BITS = [0, 1, 0, 0, 1, 1, 1, 1, 0]
ACTUAL_DEPTH = 1990028
ACTUAL_EXPONENT = 3154117


def at(coefficients: list[int], point: Fraction) -> Fraction:
    """Evaluate in Q, with coefficients in ascending order."""
    value = Fraction(0)
    for coefficient in reversed(coefficients):
        value = value * point + coefficient
    return value


def homogeneous(coefficients: list[int], x: fmpz, den: fmpz, degree: int) -> fmpz:
    """Return den**degree times the polynomial at x/den."""
    value, den_power = fmpz(0), fmpz(1)
    for index in range(degree, -1, -1):
        coefficient = coefficients[index] if index < len(coefficients) else 0
        value = value * x + coefficient * den_power
        den_power *= den
    return value


def v3_integer(value: int) -> int:
    """Finite 3-adic valuation, refusing a zero obligation."""
    if value == 0:
        raise ValueError('zero has no finite valuation')
    value = abs(value)
    exponent = 0
    while value % 3 == 0:
        value //= 3
        exponent += 1
    return exponent


def v3(value: Fraction) -> int:
    """The exact valuation of a nonzero rational."""
    return v3_integer(value.numerator) - v3_integer(value.denominator)


def polynomial_controls(checks: Checker) -> None:
    """Check the retained input and the exact one-step reanchoring."""
    p, q = fmpz_poly(P), fmpz_poly(Q)
    shifted = fmpz_poly(SHIFTED_P)
    z = fmpz_poly([0, 1])
    prefix = fmpz_poly(COEFFICIENTS)
    shifted_prefix = fmpz_poly(COEFFICIENTS[1:])
    checks.check(
        'literal binary-ratio coefficient input',
        COEFFICIENTS[0] == 1
        and len(BITS) + 1 == len(COEFFICIENTS)
        and all(
            right == left << bit
            for (left, right), bit in zip(pairwise(COEFFICIENTS), BITS, strict=True)
        ),
    )
    checks.check(
        'coprime proper original row with contact ten',
        p.degree() == 4
        and q.degree() == 5
        and p.gcd(q).degree() == 0
        and all((q * prefix - p)[i] == 0 for i in range(10)),
    )
    checks.check(
        'coprime proper shifted row with contact nine',
        shifted.degree() == 4
        and shifted.gcd(q).degree() == 0
        and z * shifted == p - q
        and all((q * shifted_prefix - shifted)[i] == 0 for i in range(9)),
    )


def internal_past_controls(checks: Checker) -> None:
    """Verify the full ordered past, without renewing a word search."""
    for depth in (6, 8, 12):
        den = 3**depth
        exponent = den.bit_length() - 3
        x = 1 << exponent
        point = Fraction(x, den)
        carry = Fraction(den - (1 << depth), x)
        backward_multiplier = Fraction(den, x)
        original = -(1 - Fraction(1 << depth, den)) * at(P, point) / at(Q, point)
        checks.check(f'depth {depth}: initial candidate has v3 one', v3(original) == 1)
        for count in range(1, len(COEFFICIENTS)):
            prefix = at(COEFFICIENTS[:count], point)
            shifted_value = (at(P, point) / at(Q, point) - prefix) / (
                COEFFICIENTS[count] * point**count
            )
            candidate = -(1 - Fraction(1 << depth, den)) * shifted_value
            residue = Fraction(0)
            suffix_sum = 0
            for offset in range(count):
                suffix_sum += BITS[count - 1 - offset]
                residue += carry * backward_multiplier**offset / (1 << suffix_sum)
            exact_tail = backward_multiplier**count * original / COEFFICIENTS[count]
            checks.check(
                f'depth {depth}, past {count}: ordered identity and exact precision',
                candidate - residue == exact_tail
                and v3(candidate) == 0
                and v3(candidate - residue) == depth * count + 1,
            )
        wrong_residue = carry / (1 << (1 - BITS[0]))
        first = -(1 - Fraction(1 << depth, den)) * at(SHIFTED_P, point) / at(Q, point)
        checks.check(
            f'depth {depth}: the opposite preceding bit is rejected',
            v3(first - wrong_residue) == 0,
        )


def actual_plateau_control(checks: Checker) -> None:
    """Use exact large integers only for the retained actual-depth witness."""
    den = fmpz(3) ** ACTUAL_DEPTH
    exponent = den.bit_length() - 3
    x = fmpz(2) ** exponent
    two_depth = fmpz(2) ** ACTUAL_DEPTH
    p_h = homogeneous(P, x, den, 4)
    q_h = homogeneous(Q, x, den, 5)
    shifted_h = homogeneous(SHIFTED_P, x, den, 4)
    checks.check(
        'actual plateau point and proper wrong sign',
        exponent == ACTUAL_EXPONENT
        and den < 8 * x
        and 4 * x < den
        and p_h < 0
        and q_h > 0
        and shifted_h < 0,
    )
    checks.check(
        'actual initial model is 3-integral and shifted model is a 3-unit',
        p_h % 3 == 0 and p_h % 9 != 0 and q_h % 3 != 0 and shifted_h % 3 != 0,
    )
    # Both shifted entries homogenized to degree five are D*shifted_h, q_h.
    # K=D*q_h-2^G*(D-2^d)*D*shifted_h. The identities below prove
    # v3(K)=2d without repeatedly dividing a huge integer by three.
    comparison_divided_by_d = q_h - (x // two_depth) * (den - two_depth) * shifted_h
    residual_unit = q_h - (den - two_depth) * p_h
    checks.check(
        'actual full-profile comparison has exactly valuation twice the depth',
        x * shifted_h == den * p_h - q_h
        and two_depth * comparison_divided_by_d == den * residual_unit
        and residual_unit % 3 != 0,
    )


def tied_face_control(checks: Checker) -> None:
    """Distinguish individual Newton valuations from evaluated valuation."""
    depth, extra = 6, 3
    den = 3**depth
    x = 1 << (den.bit_length() - 3)
    coefficients = [-x + den * 3**extra, den]
    terms = [den * coefficients[0], x * coefficients[1]]
    value = sum(terms)
    checks.check(
        'tied least face cancels to a strictly higher evaluated valuation',
        [v3_integer(term) for term in terms] == [depth, depth]
        and v3_integer(value) == 2 * depth + extra,
    )


def backward_numerator(
    p: list[int], q: list[int], den: int, x: int, bit: int
) -> list[int] | None:
    """One exact proper predecessor, in the unit-leading-denominator case."""
    degree = len(q) - 1
    if degree < 1 or len(p) > degree or bit not in (0, 1):
        raise ValueError('expected a proper row and a binary bit')
    padded_p = p + [0] * (degree - len(p))
    multiplier = 1 << bit
    lead = q[-1] + multiplier * padded_p[-1]
    if lead % den:
        return None
    result = [
        q[index] + (multiplier * padded_p[index - 1] if index else 0)
        for index in range(degree)
    ]
    result[-1] += x * (lead // den)
    return result


def external_past_controls(checks: Checker) -> None:
    """The first comparison outside the fitted past adds information."""
    for depth in (6, 8, 12):
        den = 3**depth
        x = 1 << (den.bit_length() - 3)
        checks.check(
            f'depth {depth}: one internal predecessor, then both external bits fail',
            backward_numerator(SHIFTED_P, Q, den, x, 0) == P
            and backward_numerator(SHIFTED_P, Q, den, x, 1) is None
            and all(backward_numerator(P, Q, den, x, bit) is None for bit in (0, 1)),
        )
    for bit in (0, 1):
        periodic_q = [1, -(1 << bit)]
        checks.check(
            f'periodic bit {bit}: its exact predecessor remains admissible',
            backward_numerator([1], periodic_q, 3**6, 2**7, bit) == [1],
        )
    den, x = 3**6, 2**7
    p, q = [den - 3], [2, 3]
    point = Fraction(x, den)
    candidate = -(1 - Fraction(2**6, den)) * at(p, point) / at(q, point)
    predecessor = point * candidate - (1 - Fraction(2**6, den))
    checks.check(
        'residual t=1: integer coefficient carry alone is insufficient',
        backward_numerator(p, q, den, x, 0) == [130]
        and v3_integer(2 * den + 3 * x) == 1
        and v3(candidate) == 0
        and v3(predecessor) == -1,
    )


def main() -> int:
    """Run every declared finite obligation, including under python -O."""
    evidence_parser(__doc__ or '').parse_args()
    checks = Checker()
    polynomial_controls(checks)
    internal_past_controls(checks)
    actual_plateau_control(checks)
    tied_face_control(checks)
    external_past_controls(checks)
    denominator_controls(checks)
    all_repair_controls(checks)
    joint_image_controls(checks)
    root_descent_controls(checks)
    graded_lift_controls(checks)
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
