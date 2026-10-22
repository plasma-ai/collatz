"""Exact controls for whole-plateau weighted descent and its generic limit.

Run from the repository root with uv run --no-sync python. Default and
--quick have identical coverage and normally finish in a few seconds.
Uses stdlib, python-flint, and tools.Checker/evidence_parser. All inputs
are the explicit formulas and parameter tuples below. No private input,
search result, cached success or other mathematical evidence is imported.

Checks complete weighted repeated-root descents on actual one-jump binary
contacts; arbitrary five-increment weight lattices and the failure of an
unscaled shift; exact literal forms on finite compatible integer seeds;
and integer-series conductor controls at M=512,1024,2048,4096. The latter
verify identities, degree/dimension inputs and the all-row lower-bound
inequality. The proofs on the owning pages, not this finite sample,
establish the universal bounds and the full affordable-module conclusion.
Neither the binary selector nor full L527 is checked by this program.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import pairwise, product

from flint import fmpz_mat, fmpz_poly

from tools import Checker, evidence_parser

Row = tuple[fmpz_poly, fmpz_poly]


def monomial(degree: int, coefficient: int = 1) -> fmpz_poly:
    """Construct an exact integer monomial."""
    return fmpz_poly([0] * degree + [coefficient])


def row_times(polynomial: fmpz_poly, row: Row) -> Row:
    """Multiply both coordinates by one polynomial."""
    return polynomial * row[0], polynomial * row[1]


def row_plus(left: Row, right: Row) -> Row:
    """Add two polynomial rows."""
    return left[0] + right[0], left[1] + right[1]


def det(left: Row, right: Row) -> fmpz_poly:
    """Compute the ordered determinant of two rows."""
    return left[0] * right[1] - right[0] * left[1]


def row_degree(row: Row) -> int:
    """Return the maximum coordinate degree."""
    return max(entry.degree() for entry in row)


def row_height(row: Row) -> int:
    """Return coefficient height of a nonzero row."""
    return max(abs(int(a)) for entry in row for a in entry)


def at(polynomial: fmpz_poly, point: Fraction) -> Fraction:
    """Evaluate exactly by Horner's rule."""
    answer = Fraction(0)
    for coefficient in reversed(list(polynomial)):
        answer = answer * point + int(coefficient)
    return answer


def homogeneous(polynomial: fmpz_poly, degree: int, x: int, den: int) -> int:
    """Evaluate after clearing the prescribed homogeneous denominator."""
    answer = 0
    power = 1
    for j in range(degree, -1, -1):
        answer = answer * x + int(polynomial[j]) * power
        power *= den
    return answer


def binary_coefficients(bits: tuple[int, ...]) -> list[int]:
    """Form the ordered powers of two from binary increments."""
    c = [1]
    for bit in bits:
        c.append(c[-1] << bit)
    return c


def weights(row: Row, coefficients: list[int], degree: int) -> list[Fraction]:
    """Recover normalized weights without assuming integrality."""
    return [
        Fraction(
            int(row[1][j]) * coefficients[degree + 1 - j],
            coefficients[degree + 1],
        )
        for j in range(degree + 1)
    ]


def check_binary_row(
    checks: Checker,
    name: str,
    row: Row,
    coefficients: list[int],
    order: int,
    degree: int,
) -> Fraction:
    """Check cap, actual weight membership and every contact equation."""
    values = weights(row, coefficients, degree)
    error = row[1] * fmpz_poly(coefficients[:order]) - row[0]
    checks.check(
        name,
        row_degree(row) <= degree
        and all(value.denominator == 1 for value in values)
        and all(error[j] == 0 for j in range(order)),
    )
    return max(abs(value) for value in values)


def weighted_descents(checks: Checker) -> None:
    """Check complete repeated-root removal on prescribed binary rows."""
    for p, d, shift, mu in product((4, 6, 8), (6, 8, 12), (1, 2, 3), (1, 2, 3)):
        order = 2 * p
        degree = p + max(shift, mu)
        den = 3**d
        x = 1 << (den.bit_length() - 3)
        root = fmpz_poly([-x, den])
        a = (fmpz_poly([1] * p), fmpz_poly([1]) - monomial(p, 2))
        b = (fmpz_poly([1]) + monomial(p), fmpz_poly([1, -1]))
        c = [1 if i < p else 2 for i in range(max(order, degree + 2))]
        v = row_times(fmpz_poly([2]), a)
        w = row_plus(
            row_times(monomial(shift, 2**shift), v), row_times(2 * root**mu, b)
        )
        label = f'binary p={p},d={d},shift={shift},mu={mu}'
        hv = check_binary_row(checks, label + ' first row', v, c, order, degree)
        hw = check_binary_row(checks, label + ' masked row', w, c, order, degree)
        checks.check(
            label + ' starting determinant', det(v, w) == 8 * monomial(order) * root**mu
        )
        new = row_times(2 * monomial(1) * root ** (mu - 1), b)
        hn = check_binary_row(checks, label + ' first quotient', new, c, order, degree)
        checks.check(
            label + ' weighted relation price', hn * (den - 2 * x) <= hw + 2**shift * hv
        )
        for j in range(1, mu):
            nxt = row_times(2 * monomial(j + 1) * root ** (mu - j - 1), b)
            hnext = check_binary_row(
                checks, label + f' common-root quotient {j}', nxt, c, order, degree
            )
            checks.check(label + f' contraction {j}', hnext * (den - 2 * x) <= hn)
            new, hn = nxt, hnext
        checks.check(
            label + ' terminal determinant', det(v, new) == 8 * monomial(order + mu)
        )

    for bits in product((0, 1), repeat=5):
        e = [0]
        for bit in bits:
            e.append(e[-1] + bit)
        checks.check(
            f'scaled shifts on exponent profile {bits}',
            all(i + e[j - i] >= e[j] for i in range(6) for j in range(i, 6)),
        )
    c = [1, 1, 2, 2, 2]
    row = (fmpz_poly([1]), fmpz_poly([1]))
    shifted = row_times(monomial(1), row)
    checks.check(
        'unscaled shift leaves an actual binary weight lattice',
        weights(row, c, 1) == [1, 0] and weights(shifted, c, 1) == [0, Fraction(1, 2)],
    )


def literal_forms(checks: Checker) -> None:
    """Check finite compatible seeds and their exact cleared forms."""
    for bits in ((0,) * 8, (1,) * 8, (0, 1) * 4, (0, 0, 1, 0, 1, 1, 0, 1)):
        d = 8
        den = 3**d
        a = den.bit_length() - 3
        x = 1 << a
        degree, order = 5, len(bits)
        c = binary_coefficients(bits)
        matrix = fmpz_mat(
            [
                [c[degree + 1 + h - j] // c[degree + 1 - j] for j in range(degree + 1)]
                for h in range(order - degree - 1)
            ]
        )
        hermite, transform = matrix.transpose().hnf(transform=True)
        checks.check(
            f'{bits}: exact integer kernel',
            hermite == transform * matrix.transpose() and abs(transform.det()) == 1,
        )
        vectors = [
            [int(transform[i, j]) for j in range(transform.ncols())]
            for i in range(transform.nrows())
            if all(hermite[i, j] == 0 for j in range(hermite.ncols()))
        ]
        parity = []
        for bit in bits:
            parity.extend([1] * d + [0] * (a - d + bit))
        parity.append(1)
        carry, odd = 0, 0
        for index, bit in enumerate(parity):
            carry = 3**bit * carry + bit * 2**index
            odd += bit
        modulus = 1 << len(parity)
        seed = (-carry * pow(3**odd, -1, modulus)) % modulus
        value = seed
        actual = []
        for _ in parity:
            bit = value % 2
            actual.append(bit)
            value = (3 * value + 1) // 2 if bit else value // 2
        checks.check(
            f'{bits}: compatible literal integer seed', actual == parity and seed > 0
        )
        for index, vector in enumerate(vectors):
            qpoly = fmpz_poly(
                [
                    c[degree + 1] // c[degree + 1 - j] * vector[j]
                    for j in range(degree + 1)
                ]
            )
            convolution = qpoly * fmpz_poly(c[:order])
            row = (fmpz_poly([convolution[j] for j in range(degree + 1)]), qpoly)
            h = check_binary_row(
                checks, f'{bits}: literal row {index}', row, c, order, degree
            )
            ph = homogeneous(row[0], degree, x, den)
            qh = homogeneous(row[1], degree, x, den)
            integer = (den - 2**d) * ph + den * seed * qh
            checks.check(
                f'{bits}: retained 2-valuation {index}',
                integer % (1 << (a * order)) == 0,
            )
            checks.check(
                f'{bits}: actual real bound {index}',
                abs(integer) < (4 + 2 * seed) * h * den ** (degree + 1),
            )


def full_module_controls(checks: Checker) -> None:
    """Reconstruct the controls and evaluate their universal cost bound."""
    z = monomial(1)
    b0 = fmpz_poly([1, -1, -1])
    for n in (9, 10, 11, 12):
        order = 1 << n
        d = n + 6
        r = (7 * order + d - 1) // d
        degree = order - r - 1
        den = 3**d
        exponent = den.bit_length() - 3
        x = 1 << exponent
        point = Fraction(x, den)
        root = fmpz_poly([-x, den])
        label = f'whole plateau M={order}'
        checks.check(
            label + ' exact literal budget',
            2 ** (exponent * order)
            > 2 ** (3 * order + 4 * order) * den ** (degree + 1),
        )

        p = r + 2
        bp = fmpz_poly([1]) - monomial(p)
        ap = bp + z * root
        quotient, remainder = divmod(monomial(order - 1), bp)
        v = (ap, bp)
        w = (remainder - z * root * quotient, remainder)
        checks.check(
            label + ' exact simple-index determinant',
            det(v, w) == monomial(order) * root,
        )
        checks.check(
            label + ' cap and small generating shifts',
            row_degree(v) == p
            and row_degree(w) == degree
            and max(row_height(v), row_height(w)) <= den + x + 2 < 2**order,
        )
        checks.check(
            label + ' independent leading vectors',
            v[0][p] * w[1][degree] - w[0][degree] * v[1][p] != 0,
        )
        dimension = degree - p + 1 + degree - row_degree(w) + 1
        checks.check(
            label + ' full constrained dimension',
            dimension == 2 * degree + 2 - order - 1,
        )
        lower = Fraction((den - x) * (den**p - x**p), den**2 * (den + x + 4))
        checks.check(
            label + ' every independent row exceeds full budget',
            lower > 2 ** (6 * order),
        )
        checks.check(
            label + ' nonbinary bounded-value scope',
            ap[1] == -x and at(ap, point) == at(bp, point) > 0,
        )

        p = r + 4
        fib = [1, 1]
        while fib[-1] < den + 2 * x:
            fib.append(fib[-1] + fib[-2])
        shift = max(5, len(fib) + 1)
        while len(fib) <= order + 3:
            fib.append(fib[-1] + fib[-2])
        bp = fmpz_poly([1]) - monomial(p)
        ap = bp + monomial(shift) * root * b0
        b = bp * b0
        quotient, remainder = divmod(monomial(order - shift), bp)
        v = (ap, b)
        w = (remainder - monomial(shift) * root * b0 * quotient, remainder * b0)
        checks.check(
            label + ' positive pulse separation',
            p >= shift + 4 and fib[shift - 2] >= den + 2 * x,
        )
        checks.check(
            label + ' positive variant determinant',
            det(v, w) == monomial(order) * root * b0**2,
        )
        checks.check(
            label + ' positive variant cap and height',
            row_degree(v) == p + 2
            and row_degree(w) == degree
            and max(row_height(v), row_height(w)) <= 2 * (den + x + 2) < 2**order,
        )
        dimension = degree - row_degree(v) + 1 + degree - row_degree(w) + 1
        checks.check(
            label + ' positive variant defect at most five',
            dimension == 2 * degree + 2 - order - 5
            and v[0][p + 2] * w[1][degree] - w[0][degree] * v[1][p + 2] != 0,
        )
        coefficients = fib[: order + 1]
        for index in range(shift, order + 1, p):
            coefficients[index] -= x
            if index + 1 <= order:
                coefficients[index + 1] += den
        error = fmpz_poly(coefficients) * b - ap
        checks.check(
            label + ' actual positive continuous coefficients',
            coefficients[0] == 1
            and all(0 < aa <= bb <= 2 * aa for aa, bb in pairwise(coefficients))
            and all(error[j] == 0 for j in range(order + 1)),
        )
        checks.check(
            label + ' discrete binary ratio fails', coefficients[2:4] == [2, 3]
        )
        lower = Fraction((den - x) * (den**p - x**p), (8 + 3 * (den + x)) * den**6)
        checks.check(label + ' positive variant all-row cost', lower > 2 ** (6 * order))
        checks.check(
            label + ' positive variant bounded model',
            at(ap, point) / at(b, point) == 1 / (1 - point - point**2) < 2,
        )


if __name__ == '__main__':
    evidence_parser(__doc__).parse_args()
    checks = Checker()
    weighted_descents(checks)
    literal_forms(checks)
    full_module_controls(checks)
    raise SystemExit(checks.finish())
