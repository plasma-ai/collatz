"""Exact finite controls for the paid logarithmic-depth window cover.

Run from the repository root with uv run --no-sync python <this path>.
Default and --quick have the same scope and take a few seconds. Arithmetic
uses exact rationals, integer matrices and one python-flint thread. No
private input or other evidence implementation is read. The cofinal rank
and asymptotic height statements are proved on the owning page; these
controls do not prove the open evaluated-line supplier.
"""

from __future__ import annotations

from fractions import Fraction
from math import inf

from flint import ctx, fmpq, fmpq_poly, fmpz_mat

from tools import Checker, evidence_parser

ctx.threads = 1
Z = fmpq_poly([0, 1])


def rational(value: Fraction | int) -> fmpq:
    """Transfer a standard exact rational to the polynomial coefficient field."""
    value = Fraction(value)
    return fmpq(value.numerator, value.denominator)


def valuation(value: Fraction | fmpq | int, prime: int) -> int | float:
    """Return the exact prime valuation, with infinity for zero."""
    numerator, denominator = int(value.numerator), int(value.denominator)
    if not numerator:
        return inf
    result = 0
    while numerator % prime == 0:
        numerator //= prime
        result += 1
    while denominator % prime == 0:
        denominator //= prime
        result -= 1
    return result


def parameters(k: int) -> tuple[int, int, Fraction, Fraction]:
    """Compute the actual logarithmic depth and rounding without real logs."""
    depth = (k + 1).bit_length() - 1 + 6
    den = 3**depth
    power = den.bit_length() - 3
    return depth, power, Fraction(2**power, den), 1 - Fraction(2**depth, den)


def coefficients(k: int, bits: list[int]) -> tuple[list[Fraction], Fraction]:
    """Build the ordered physical product and its local normalization."""
    _, _, q, carry = parameters(k)
    weight = Fraction(1)
    values = []
    for j, bit in enumerate(bits):
        _, _, qj, vj = parameters(k + j)
        values.append(vj * weight / (carry * q**j))
        weight *= qj * 2**bit
    return values, weight


def binary_choice(j: int) -> int:
    """Supply a fixed nonconstant control word."""
    return (j * j + 3 * j + j // 3) % 2


def inverse_values(k: int, bits: list[int], terminal: Fraction) -> list[Fraction]:
    """Iterate the literal affine branches backward from a signed terminal."""
    result = [terminal]
    for j in range(len(bits) - 1, -1, -1):
        _, _, q, carry = parameters(k + j)
        result.append(q * 2 ** bits[j] * result[-1] - carry)
    return list(reversed(result))


def contact(num: fmpq_poly, den: fmpq_poly, h: fmpq_poly, size: int) -> bool:
    """Test every coefficient below the required contact order."""
    residual = den * h - num
    return all(residual[j] == 0 for j in range(size))


def literal_checks(
    checks: Checker,
    k: int,
    bits: list[int],
    num: fmpq_poly,
    den: fmpq_poly,
    label: str,
) -> None:
    """Check the real error and cleared literal integer on the same row."""
    size = len(bits)
    depth, power, q, carry = parameters(k)
    h, tail = coefficients(k, bits)
    hs = fmpq_poly([rational(c) for c in h])
    cap = max(num.degree(), den.degree())
    qp = rational(q)
    checks.check(label + ' full contact', contact(num, den, hs, size))
    checks.check(
        label + ' finite real error',
        rational(carry) * abs(den(qp) * hs(qp) - num(qp))
        <= fmpq(2, 2**size)
        * sum(abs(den[i]) * (2 * qp) ** i for i in range(den.degree() + 1)),
    )
    for terminal in (Fraction(7, 5), Fraction(-7, 5)):
        values = inverse_values(k, bits, terminal)
        initial = values[0]
        fixed_den = initial.denominator
        checks.check(
            label + f' same denominator {terminal}',
            fixed_den % 2 == 1
            and all(fixed_den % y.denominator == 0 for y in values)
            and all(
                valuation(values[j] + 1, 2) == parameters(k + j)[0] for j in range(size)
            ),
        )
        checks.check(
            label + f' finite affine identity {terminal}',
            initial + carry * sum(c * q**j for j, c in enumerate(h)) == tail * terminal,
        )
        integer = (
            fixed_den
            * (3**depth) ** (cap + 1)
            * (rational(initial) * den(qp) + rational(carry) * num(qp))
        )
        checks.check(
            label + f' same-row literal valuation {terminal}',
            integer.denominator == 1 and valuation(integer, 2) >= power * size,
        )


def boundary_pairs(checks: Checker) -> None:
    """Check the explicit pair for both possible depth-increment roundings."""
    increments = set()
    for depth in range(8, 19):
        ell = min(8, 2 ** (depth - 6))
        k = 2 ** (depth - 5) - 1 - ell
        size = 2 * ell
        d, a, q, carry = parameters(k)
        nd, na, nq, nc = parameters(k + ell)
        delta = na - a
        increments.add(delta)
        scale = 3 * (3**d - 2**d)
        lam, kappa = nq / q, nc / carry
        den = scale * (1 - rational(lam) * Z)
        num = den * sum((Z**j for j in range(ell)), fmpq_poly())
        num += scale * rational(kappa) * Z**ell
        companion = (Z**ell, Z**ell * (1 - Z))
        expected = Z**size * (
            2**d + (2**delta * (3**d - 2**d) - (3 ** (d + 1) - 2 ** (d + 1))) * Z
        )
        det = num * companion[1] - den * companion[0]
        label = f'boundary d={depth}'
        checks.check(
            label + ' integral paid pair and determinant',
            d == depth
            and nd == d + 1
            and delta in (1, 2)
            and all(c.denominator == 1 for poly in (num, den) for c in poly)
            and max(num.degree(), den.degree(), companion[1].degree()) <= 5 * size // 8
            and max(abs(c) for poly in (num, den, *companion) for c in poly)
            <= (3**d) ** (size // 4)
            and det == expected
            and det(rational(q)) != 0,
        )
        literal_checks(checks, k, [0] * size, num, den, label + ' model')
        literal_checks(checks, k, [0] * size, *companion, label + ' companion')
    checks.check('both depth-rounding cases', increments == {1, 2})


def ambient_lattice(checks: Checker, k: int, bits: list[int]) -> None:
    """Certify the full integer kernel in both numerator and denominator."""
    size, cap = len(bits), 5 * len(bits) // 8
    u = cap + 1
    d, _, q, _ = parameters(k)
    h, _ = coefficients(k, bits)
    gamma = (3**d - 2**d) * 3**size
    columns = [[-gamma * int(i == j) for i in range(size)] for j in range(u)]
    columns += [
        [int(gamma * h[i - j]) if i >= j else 0 for i in range(size)] for j in range(u)
    ]
    transposed = fmpz_mat(columns)
    hermite, transform = transposed.hnf(transform=True)
    zeros = [i for i in range(2 * u) if all(hermite[i, j] == 0 for j in range(size))]
    kernel = fmpz_mat([[transform[i, j] for j in range(2 * u)] for i in zeros])
    reduced, change = kernel.lll(transform=True)
    label = f'ambient k={k},M={size}'
    checks.check(
        label + ' saturation certificate',
        hermite == transform * transposed
        and abs(int(transform.det())) == 1
        and len(zeros) == 2 * u - transposed.rank()
        and kernel * transposed == fmpz_mat(len(zeros), size)
        and reduced == change * kernel
        and abs(int(change.det())) == 1,
    )
    hs = fmpq_poly([rational(c) for c in h])
    rows = [
        (
            fmpq_poly([reduced[i, j] for j in range(u)]),
            fmpq_poly([reduced[i, j] for j in range(u, 2 * u)]),
        )
        for i in range(reduced.nrows())
    ]
    checks.check(
        label + ' full integer contacts', all(contact(p, r, hs, size) for p, r in rows)
    )
    qp = rational(q)
    independent = any(
        (p1 * q2 - p2 * q1)(qp) != 0
        for i, (p1, q1) in enumerate(rows)
        for p2, q2 in rows[i + 1 :]
    )
    checks.check(label + ' finite evaluated rank two', independent)
    for i, (p, r) in enumerate(rows[:2]):
        literal_checks(checks, k, bits, p, r, label + f' generator {i}')


def ordered_controls(checks: Checker) -> None:
    """Test exact one-change coefficients and necessary odd clearing factors."""
    for k, size in ((23, 16), (29, 12), (55, 16), (61, 12), (119, 16)):
        bits = [binary_choice(j) for j in range(size)]
        h, _ = coefficients(k, bits)
        d, _, q, carry = parameters(k)
        ell = next((j for j in range(size) if parameters(k + j)[0] != d), size)
        gamma = (3**d - 2**d) * 3**size
        expected, count = [], 1
        for j, bit in enumerate(bits):
            _, _, qj, vj = parameters(k + j)
            expected.append(
                Fraction(count)
                if j < ell
                else vj / carry * count * (qj / q) ** (j - ell)
            )
            count *= 2**bit
        checks.check(
            f'ordered k={k},M={size}',
            max(parameters(k + j)[0] for j in range(size)) == d + 1
            and h == expected
            and gamma % 2 == 1
            and all((gamma * c).denominator == 1 for c in h)
            and all(0 < c < 2 * 4**j for j, c in enumerate(h))
            and all(valuation(c, 2) >= 0 for c in h),
        )
        ambient_lattice(checks, k, bits)
    h, _ = coefficients(23, [0] * 16)
    checks.check(
        'omitting the carry denominator fails',
        any((3**16 * c).denominator != 1 for c in h),
    )
    checks.check('omitting the new carry coefficient fails', h[8] != 1)


def overlap_and_rank_controls(checks: Checker) -> None:
    """Distinguish physical overlap and formal rank from their false shortcuts."""
    for k in (30, 126):
        _, _, q, carry = parameters(k)
        _, _, nq, nc = parameters(k + 1)
        lam, kappa = nq / q, nc / carry
        local_den = 1 - rational(lam) * Z
        local_num = local_den + rational(kappa) * Z
        physical_den = local_den(rational(q) * Z)
        physical_num = rational(carry) * local_num(rational(q) * Z)
        next_den = 1 - rational(nq) * Z
        next_num = fmpq_poly([rational(nc)])
        checks.check(
            f'physical overlap at {k}',
            (physical_num - rational(carry) * physical_den) * next_den
            == rational(q) * Z * next_num * physical_den,
        )
        checks.check(
            f'old-point overlap fails at {k}',
            (physical_num - rational(carry) * physical_den) * (1 - rational(q) * Z)
            != rational(q) * Z * next_num * physical_den,
        )
    k, size = 23, 16
    _, a, q, _ = parameters(k)
    p = fmpq_poly([174075] + [-58025] * 7 + [-57001])
    den = fmpq_poly([174075, -232100])
    companion = (Z**8, Z**8 * (1 - Z))
    root = q.denominator * Z - 2**a
    other = (p + root * companion[0], den + root * companion[1])
    det = p * other[1] - den * other[0]
    qp = rational(q)
    checks.check(
        'supplied formal pair can have a nonzero evaluated line',
        bool(det) and det(qp) == 0 and p(qp) != 0 and den(qp) != 0,
    )
    h, _ = coefficients(k, [0] * size)
    hs = fmpq_poly([rational(c) for c in h])
    checks.check(
        'that supplied pair retains contact and cap',
        contact(*other, hs, size) and max(poly.degree() for poly in other) <= 10,
    )
    divided = (Z * companion[0], Z * companion[1])
    checks.check(
        'a priced relation repairs this supplied pair only',
        contact(*divided, hs, size) and (p * divided[1] - den * divided[0])(qp) != 0,
    )


def coefficient_valuations(checks: Checker) -> None:
    """Check the exact valuation formula underlying the nonrationality proof."""
    for k in (0, 23, 126):
        weight = Fraction(1)
        depth_sum = 0
        for j in range(80):
            depth, _, q, carry = parameters(k + j)
            depth_sum += depth
            coefficient = carry * weight
            checks.check(
                f'physical 3-valuation k={k},j={j}',
                valuation(coefficient, 3) == -depth_sum,
            )
            weight *= q * 2 ** binary_choice(j)


def main() -> int:
    """Run the full finite control set with optimization-safe checks."""
    parser = evidence_parser(__doc__)
    parser.parse_args()
    checks = Checker(quiet=True)
    boundary_pairs(checks)
    ordered_controls(checks)
    overlap_and_rank_controls(checks)
    coefficient_valuations(checks)
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
