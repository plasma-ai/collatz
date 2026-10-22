"""Check the finite controls for degree-filtered scalar output operations.

Domain: one nine-bit literal normal prefix; inverse-polynomial identities
for e,m in {1,2,3}; and one abstract rank-two quotient-action control.
Exact integer/rational arithmetic, one FLINT thread, no output files.
The normal-prefix check concerns the full integral order lattice's first
coordinate, not a forced-line bounded span. The abstract action is not a
binary-source counterexample. No infinite height or occurrence is tested.

From the repository root:
uv run --no-sync python -O <this path>
Dependencies: standard library, python-flint, tools.Checker/evidence_parser.
Full and quick coverage coincide; expected runtime is under five seconds.
"""

from __future__ import annotations

from math import comb

from flint import ctx, fmpq, fmpq_mat, fmpq_poly, fmpz_mat, fmpz_poly

from tools import Checker, evidence_parser

ctx.threads = 1
X = fmpz_poly([0, 1])
POINT = fmpq(512, 729)


def demand(checker: Checker, name: str, condition: bool) -> None:
    """A failed prerequisite stops the exact reconstruction under -O too."""
    if not checker.check(name, bool(condition)):
        raise ValueError(name)


def inverse_polynomial(a: int, b: int, e: int, m: int) -> fmpz_poly:
    """Return integer D with B(bX-a)^e+b^m D=1 for a truncated inverse B."""
    modulus = b**m
    coefficients = [
        pow(-a, -e, modulus) * comb(e + j - 1, j) * b**j * pow(a, -j, modulus) % modulus
        for j in range(m)
    ]
    numerator = 1 - fmpz_poly(coefficients) * (b * X - a) ** e
    if any(int(value) % modulus for value in numerator):
        raise ValueError('inverse identity has a nonintegral quotient')
    return fmpz_poly([int(value) // modulus for value in numerator])


def prefix_data() -> tuple[list[int], list[int], list[fmpq], list[int], fmpz_mat]:
    """Reconstruct the unchanged degree-six center and degree-five order rows."""
    bits = [int(bit) for bit in '000010111']
    totals = [0]
    for bit in bits:
        totals.append(totals[-1] + bit)
    r, d, a, degree = 3, 6, 8, 5
    minimum = min(totals[a - k] - totals[d - k] for k in range(d + 1))
    lifts = [
        2 ** (totals[a] - totals[a - k]) * 3 ** (totals[a - k] - minimum)
        for k in range(d + 1)
    ]
    series = [fmpq(2, 3) ** total for total in totals]
    rows = []
    for j in range(degree + 1, 3 * r + 1):
        z = j - a
        row = []
        for k in range(degree + 1):
            v = totals[j - k] - totals[a - k]
            row.append(2**v * 3 ** (z - v) if z >= 0 else 2 ** (-z + v) * 3 ** (-v))
        rows.append(row)
    return bits, totals, series, lifts, fmpz_mat(rows)


def pair(vector: list[int], lifts: list[int], series: list[fmpq]) -> tuple:
    """Recover Q and the actual degree-five P by formal convolution."""
    q = fmpq_poly([lifts[k] * value for k, value in enumerate(vector)])
    product = q * fmpq_poly(series)
    return q, fmpq_poly([product[j] for j in range(6)])


def literal_anchors(bits: list[int]) -> list[int]:
    """Positive cylinder construction, followed by actual individual-depth checks."""
    parity = [
        step for bit in bits for depth in (2 + bit, 2, 2) for step in [1] * depth + [0]
    ]
    carry, odd = 0, 0
    for j, bit in enumerate(parity):
        carry = 3**bit * carry + bit * 2**j
        odd += bit
    modulus = 2 ** len(parity)
    initial = (-carry * pow(3**odd, -1, modulus)) % modulus + 1
    anchors, value = [initial], initial
    for bit in bits:
        for depth in (2 + bit, 2, 2):
            if value % 2 ** (depth + 1) != 2**depth:
                raise ValueError('literal depth mismatch')
            value, remainder = divmod(3**depth * value + 2**depth, 2 ** (depth + 1))
            if remainder or value <= 0:
                raise ValueError('nonintegral or nonpositive anchor')
        anchors.append(value)
    return anchors


def check_prefix(checker: Checker) -> None:
    """Check the all-vector parity obstruction and a vector attaining its gcd."""
    bits, _totals, series, lifts, matrix = prefix_data()
    expected = fmpz_mat(
        [[9, 6, 6, 6, 4, 4], [3, 3, 2, 3, 2, 2], [1, 1, 1, 1, 1, 1], [2, 2, 2, 3, 2, 3]]
    )
    normal = fmpq_mat([[series[i + j + 1] for j in range(5)] for i in range(5)])
    demand(
        checker,
        'literal prefix has the stated center, order matrix and normal index',
        lifts == [27, 18, 12, 12, 8, 8, 8]
        and matrix == expected
        and normal.det() != 0
        and matrix.rank() == 4,
    )
    vector = [2, -2, -3, 0, 3, 0]
    demand(
        checker,
        'the full integer kernel has initial-coordinate image exactly 2Z',
        int(matrix[0, 0]) % 2 == 1
        and all(int(matrix[0, j]) % 2 == 0 for j in range(1, 6))
        and matrix * fmpz_mat([[entry] for entry in vector]) == fmpz_mat(4, 1)
        and vector[0] == 2,
    )
    q, p = pair(vector, lifts, series)
    demand(
        checker,
        'the attaining vector gives an integral degree-five order-ten pair',
        max(q.degree(), p.degree()) == 5
        and all(value.q == 1 for poly in (q, p) for value in poly)
        and all((q * fmpq_poly(series) - p)[j] == 0 for j in range(10)),
    )
    anchors = literal_anchors(bits)
    seed = 217 - 128 * anchors[0]
    tails = [fmpq(-anchors[0], 4)]
    for coefficient in series[1:]:
        tails.append((729 * tails[-1] - 217 * coefficient) / 512)
    demand(
        checker,
        'actual positive cylinder gives the source-tail coefficient identity',
        all(value > 0 for value in anchors)
        and all(tails[j] == -series[j] * anchors[j] / 4 for j in range(10))
        and all(
            anchors[j] % 2 ** (3 + bits[j]) == 2 ** (2 + bits[j]) for j in range(9)
        ),
    )
    tail_row = (q * fmpq_poly(tails))[5]
    functional = seed * q(POINT) - 217 * p(POINT)
    demand(
        checker,
        'the tail row is integral and equals the degree-cleared seed functional',
        tail_row.q == 1
        and functional == 512 * POINT**5 * tail_row
        and 729**5 * functional == 512**6 * tail_row,
    )
    zero_vector = [0, -1, 0, 1, 1, -1]
    q0, p0 = pair(zero_vector, lifts, series)
    shifted = tuple(3 * poly // fmpq_poly([0, 1]) for poly in (q0, p0))
    shifted_coordinates = [shifted[0][k] / lifts[k] for k in range(7)]
    demand(
        checker,
        'a paid backward shift preserves the original lift and loses at most one order',
        matrix * fmpz_mat([[entry] for entry in zero_vector]) == fmpz_mat(4, 1)
        and q0[0] == p0[0] == 0
        and all(value.q == 1 for value in shifted_coordinates)
        and max(abs(value) for value in shifted_coordinates) <= 3
        and all(
            (shifted[0] * fmpq_poly(series) - shifted[1])[j] == 0 for j in range(9)
        ),
    )
    inverse = inverse_polynomial(2187, 512, 1, 1)
    output = tuple(
        inverse[0] * row + inverse[1] * moved for row, moved in zip((q0, p0), shifted)
    )
    demand(
        checker,
        'the backward scalar inverse retains the original top degree',
        int(inverse[0]) % 3 != 0
        and max(poly.degree() for poly in output) == max(q0.degree(), p0.degree()) == 5
        and all((output[0] * fmpq_poly(series) - output[1])[j] == 0 for j in range(9)),
    )
    print(
        f'normal determinant {normal.det()}; boundary image 2Z; seed bits {abs(seed).bit_length()}'
    )


def check_inverses(checker: Checker) -> None:
    """Check exact inverse jets and the cost exponents in both directions."""
    for a, b, label in ((1024, 729, 'forward'), (2187, 512, 'backward')):
        for e in (1, 2, 3):
            for m in (1, 2, 3):
                inverse = inverse_polynomial(a, b, e, m)
                remainder = (b**m * inverse - 1) % (b * X - a) ** e
                degree = int(inverse.degree())
                demand(
                    checker,
                    f'{label} inverse e={e}, m={m} has exact jets and pays at least m shifts',
                    remainder == 0
                    and m <= degree <= m + e - 1
                    and fmpq_poly(inverse)(fmpq(a, b)) == fmpq(1, b**m)
                    and (label != 'backward' or int(inverse[0]) % 3 != 0),
                )


def check_index_model(checker: Checker) -> None:
    """An abstract action tests the difference between index and scalar lifting."""
    a, b = 1024, 729
    scaled = fmpz_mat([[b**3, 0], [0, b**3], [a * b**2, 0], [1, a * b**2]])
    smith = scaled.snf()
    determinant = abs(int(smith[0, 0]) * int(smith[1, 1]))
    enlarged = fmpz_mat([list(row) for row in scaled.tolist()] + [[0, b**2]]).snf()
    enlarged_determinant = abs(int(enlarged[0, 0]) * int(enlarged[1, 1]))
    demand(
        checker,
        'index exceeds its mandatory factor but division by 729 still fails',
        determinant == b**3
        and b**6 // determinant == b**3
        and enlarged_determinant < determinant,
    )


def main() -> int:
    """Run every declared finite control and propagate any failure."""
    evidence_parser('Degree-filtered scalar operation controls').parse_args()
    checker = Checker()
    check_prefix(checker)
    check_inverses(checker)
    check_index_model(checker)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
