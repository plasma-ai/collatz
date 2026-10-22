"""Check simultaneous outputs in the original centered lattice.

Exact integer/rational arithmetic, one FLINT thread. The first four
controls recover the polynomial repairs at r=129, e=1,2,4,8, with order,
integrality, actual degree, evaluation and total norm checked together.
The exceptional-five input checks an obstruction applying to the whole
seed-line evaluation lattice. Two retained literal prefixes check complete
saturation of the minimum-degree output plane, its exact Euclidean minimum,
and full short spans at larger degrees. No fixed-source uniform theorem is
inferred. The finite prefixes have evaluated short rank two, not a forced line.

Run from the repository root with uv run --no-sync python -O <this path>.
Only python-flint, the standard library and tools.Checker/evidence_parser
are imported. No file is written. Default and quick coverage are equal.
"""

from __future__ import annotations

import json
from fractions import Fraction
from math import gcd, lcm
from pathlib import Path
from time import monotonic

from flint import ctx, fmpq, fmpq_poly, fmpz_mat, fmpz_poly

from tools import Checker, evidence_parser

ctx.threads = 1
X = fmpz_poly([0, 1])
C = 729 * X - 512
POINT = fmpq(512, 729)
Polynomial = fmpz_poly | fmpq_poly
Pair = tuple[Polynomial, Polynomial]
Scalar = int | fmpq | Polynomial


def demand(checker: Checker, name: str, condition: bool) -> None:
    """Refuse a failed prerequisite with or without Python optimization."""
    if not checker.check(name, bool(condition)):
        raise ValueError(name)


def source(bits: list[int], r: int) -> tuple[list[int], fmpz_poly, int]:
    """Construct all weights and the unchanged degree-2r centered lift."""
    totals = [0]
    for bit in bits:
        totals.append(totals[-1] + bit)
    d = 2 * r
    a = d + (r + 1) // 2
    m = min(totals[a - k] - totals[d - k] for k in range(d + 1))
    lifts = [
        2 ** (totals[a] - totals[a - k]) * 3 ** (totals[a - k] - m)
        for k in range(d + 1)
    ]
    denominator = 3 ** totals[-1]
    numerator = fmpz_poly([2**v * 3 ** (totals[-1] - v) for v in totals])
    return lifts, numerator, denominator


def degree(row: Pair) -> int:
    """Maximum of the two actual component degrees."""
    return max(int(p.degree()) for p in row)


def det(first: Pair, second: Pair) -> Polynomial:
    """Rows are ordered (Q,P)."""
    return first[0] * second[1] - first[1] * second[0]


def add(first: Pair, second: Pair, a: Scalar = 1, b: Scalar = 1) -> Pair:
    """Polynomial linear combination of paired inputs."""
    return a * first[0] + b * second[0], a * first[1] + b * second[1]


def multiply(row: Pair, scalar: Scalar) -> Pair:
    """Multiply both components by one polynomial or scalar."""
    return scalar * row[0], scalar * row[1]


def coordinates(row: Pair, lifts: list[int]) -> list[int]:
    """Require centered integrality, including every prime in each factor."""
    if degree(row) >= len(lifts):
        raise ValueError('pair exceeds the original degree')
    values = [Fraction(str(row[0][k])) / v for k, v in enumerate(lifts)]
    if any(v.denominator != 1 for v in values):
        raise ValueError('nonintegral original centered coordinate')
    if any(Fraction(str(c)).denominator != 1 for c in row[1]):
        raise ValueError('nonintegral numerator')
    return [int(v) for v in values]


def height(row: Pair, lifts: list[int]) -> int:
    """Original centered sup norm; no recentering at lower degree."""
    return max(map(abs, coordinates(row, lifts)))


def order_ok(row: Pair, numerator: fmpz_poly, denominator: int, order: int) -> bool:
    """Test every formal coefficient of QF-P below the required order."""
    error = row[0] * numerator - denominator * row[1]
    return all(error[j] == 0 for j in range(order))


def pair_from_coordinates(
    u: list[int], lifts: list[int], numerator: fmpz_poly, denominator: int, bound: int
) -> Pair:
    """Reconstruct the numerator independently by exact convolution."""
    q = fmpz_poly([v * lifts[k] for k, v in enumerate(u)])
    product = q * numerator
    coefficients = []
    for j in range(bound + 1):
        value, remainder = divmod(int(product[j]), denominator)
        if remainder:
            raise ValueError('numerator clearing failed')
        coefficients.append(value)
    return q, fmpz_poly(coefficients)


def positive_anchor(bits: list[int]) -> int:
    """Construct the least positive cylinder anchor and check every depth."""
    parity = [
        step for bit in bits for depth in (2 + bit, 2, 2) for step in [1] * depth + [0]
    ]
    carry, odd = 0, 0
    for j, bit in enumerate(parity):
        carry = 3**bit * carry + bit * 2**j
        odd += bit
    modulus = 2 ** len(parity)
    initial = (-carry * pow(3**odd, -1, modulus)) % modulus + 1
    value = initial
    for bit in bits:
        for depth in (2 + bit, 2, 2):
            if value % 2 ** (depth + 1) != 2**depth:
                raise ValueError('incorrect actual depth')
            value, remainder = divmod(3**depth * value + 2**depth, 2 ** (depth + 1))
            if remainder or value <= 0:
                raise ValueError('nonpositive or nonintegral cylinder')
    return initial


def check_repairs(checker: Checker) -> None:
    """First mechanism test: recover all four required polynomial outputs."""
    r, s = 129, 194
    d, order, n = 2 * r, 3 * r + 1, 2 * r + 1
    hmid, h4 = n**7 * 3 ** ((7 * r + 3) // 4), n**16 * 3 ** (4 * r)
    bits = [int(i == s - 1) for i in range(3 * r)]
    lifts, numerator, denominator = source(bits, r)
    b1 = (3 * (1 - X), 3 - X**s)
    b2 = (2 * X**s - 3, -3 * fmpz_poly([1] * s))
    demand(
        checker,
        'one-event normal basis in the original centered lift',
        det(b1, b2) == 2 * X**order
        and all(order_ok(row, numerator, denominator, order) for row in (b1, b2))
        and all(height(row, lifts) == 1 for row in (b1, b2)),
    )
    for e in (1, 2, 4, 8):
        jpoly = 2 * C
        m = hmid // (8 * 3211 ** (e + 1))
        r0 = add(b1, b2, m, jpoly**e)
        r1 = add(b1, b2, m * jpoly - 1, jpoly**e * X)
        demand(
            checker,
            f'same-pair input order, degree and integrality e={e}',
            m > 0
            and all(degree(row) <= 226 for row in (r0, r1))
            and all(height(row, lifts) <= hmid for row in (r0, r1))
            and all(order_ok(row, numerator, denominator, order) for row in (r0, r1))
            and all(fmpq_poly(det(b1, row))(POINT) == 0 for row in (r0, r1)),
        )
        root = add(r1, r0, -2 * m, 2 * (m * jpoly - 1))
        output = multiply(b2, -(2 ** (e + 1)) * (1 + m * (X - jpoly)))
        scalar_weight = 2 * (3211 * m + 1)
        demand(
            checker,
            f'polynomial repair is an integral off-line order output e={e}',
            root == multiply(output, C**e)
            and degree(root) <= d
            and degree(output) == s + 1
            and order_ok(output, numerator, denominator, order)
            and fmpq_poly(det(b1, output))(POINT) != 0
            and height(output, lifts) == 2 ** (e + 1) * 1457 * m,
        )
        demand(
            checker,
            f'total actual-degree allowance and joint contraction e={e}',
            2 * hmid * scalar_weight <= h4 * (217 * 729) ** e
            and height(root, lifts) <= 2 * hmid * scalar_weight
            and 217**e * height(output, lifts) <= height(root, lifts)
            and height(output, lifts) <= 729 ** (d - degree(output)) * h4,
        )
        physical = add(r1, r0, r0[0], -r1[0])
        stripped, remainder = divmod(physical[1], X**order)
        demand(
            checker,
            f'physical-denominator substitution loses the degree interface e={e}',
            physical[0] == 0
            and physical[1] == det(r0, r1)
            and physical[1].degree() >= order
            and remainder == 0
            and stripped[0] != 0
            and not order_ok((fmpz_poly([]), stripped), numerator, denominator, order),
        )
        print(
            f'e={e}: input bits {max(height(row, lifts) for row in (r0, r1)).bit_length()}, '
            f'output bits {height(output, lifts).bit_length()}, actual degree {degree(output)}'
        )


def check_exceptional_five(checker: Checker) -> None:
    """Check the all-pair modular implication, not a selected-basis image."""
    bit_text = '001101010010000111110111110000100101011000011010100100001111101'
    bits = [int(v) for v in bit_text]
    r, s, order = 21, 32, 64
    _, numerator, denominator = source(bits, r)
    q = fmpz_poly([1, 4, 0, 2, 3, 3, 0, 0, 3, 4, 2, 3, 1, 2, 0, 0, 2, 2, 3, 0, 1, 4])
    p = fmpz_poly([1, 0, 0, 0, 2, 3, 2, 2, 2, 1, 2, 0, 2, 4, 2, 2, 0, 4, 3, 0, 1])
    residues = {j * j % 41 for j in range(1, 41)}
    signs = [1 if j == 0 or j in residues else -1 for j in range(41)]
    identity = q * fmpz_poly(signs) - p * (1 - X**41)
    rational_series = [fmpq(numerator[j], denominator) for j in range(order)]
    normal = fmpz_mat([[int(numerator[i + j + 1]) for j in range(s)] for i in range(s)])
    demand(
        checker,
        'literal exceptional-five source and rational normality',
        len(bits) == 63
        and (2 * s + 1) // 3 == r
        and normal.det() != 0
        and bits == [int(signs[j % 41] != signs[(j + 1) % 41]) for j in range(63)]
        and all(
            int(v.p) * pow(int(v.q), -1, 5) % 5 == signs[j % 41] % 5
            for j, v in enumerate(rational_series)
        ),
    )
    anchor = positive_anchor(bits)
    declared = int(
        '702414400575272643660824379644859317273189658649236379819887912904266277814174378671073299027163487758618183206812610669011285210107670587860201204248909077484712439293852194439164'
    )
    demand(
        checker,
        'full finite-field identity forces the exceptional prime on the seed line',
        all(int(v) % 5 == 0 for v in identity)
        and q.degree() == 21
        and p.degree() == 20
        and int(q(3)) % 5 != 0
        and int(q(3) - p(3)) % 5 == 0
        and max(q.degree(), p.degree()) + 2 * r < order
        and anchor == declared
        and (217 - 128 * anchor) % 5 == 0
        and 217 % 5 != 0,
    )


def normal_basis(
    checker: Checker, numerator: fmpz_poly, denominator: int, order: int, s: int
) -> list[Pair]:
    """Reduce the elementary order-module basis; retain determinant exactly."""
    rows = [
        (fmpq_poly([1]), fmpq_poly(numerator) / denominator),
        (fmpq_poly([]), fmpq_poly([0] * order + [1])),
    ]

    def leading(row: Pair) -> tuple[int, int]:
        degrees = [int(p.degree()) for p in row]
        return max(degrees), int(degrees[1] >= degrees[0])

    steps = 0
    while leading(rows[0])[1] == leading(rows[1])[1]:
        high = int(leading(rows[1]) > leading(rows[0]))
        low = 1 - high
        bound, position = leading(rows[high])
        lower, _ = leading(rows[low])
        scalar = fmpq_poly(
            [0] * (bound - lower)
            + [rows[high][position][bound] / rows[low][position][lower]]
        )
        rows[high] = add(rows[high], rows[low], 1, -scalar)
        steps += 1
        if steps > 4 * order + 2:
            raise ValueError('leading-term reduction did not decrease')
    demand(
        checker,
        f'complete reduced order basis and normality s={s}',
        order == 2 * s
        and [degree(row) for row in rows] == [s, s]
        and det(*rows) == X**order
        and all(order_ok(row, numerator, denominator, order) for row in rows)
        and leading(rows[0])[1] != leading(rows[1])[1],
    )
    return rows


def bezout(a: int, b: int) -> tuple[int, int, int]:
    """Return nonnegative gcd and its two exact integral coefficients."""
    old, new, x, next_x, y, next_y = a, b, 1, 0, 0, 1
    while new:
        quotient = old // new
        old, new = new, old - quotient * new
        x, next_x = next_x, x - quotient * next_x
        y, next_y = next_y, y - quotient * next_y
    sign = 1 if old >= 0 else -1
    return sign * old, sign * x, sign * y


def saturated_outputs(
    checker: Checker, rows: list[Pair], lifts: list[int], s: int
) -> tuple[list[list[int]], int]:
    """Intersect the whole rational normal-degree plane with the integers."""
    vectors = []
    for row in rows:
        rational = [Fraction(str(row[0][k])) / lifts[k] for k in range(s + 1)]
        common = lcm(*(v.denominator for v in rational))
        integral = [int(common * v) for v in rational]
        content = gcd(*integral)
        if content == 0:
            raise ValueError('zero denominator in a normal basis')
        vectors.append([v // content for v in integral])
    u, v = vectors
    covector = [0] * len(u)
    running = 0
    for j, value in enumerate(u):
        running, left, right = bezout(running, value)
        covector = [left * value for value in covector]
        covector[j] += right
        if running == 1:
            break
    demand(
        checker,
        f'primitive centered row and integral splitting s={s}',
        running == 1 and sum(a * b for a, b in zip(covector, u, strict=True)) == 1,
    )
    pairing = sum(a * b for a, b in zip(covector, v, strict=True))
    residual = [b - pairing * a for a, b in zip(u, v, strict=True)]
    index = gcd(*residual)
    if index == 0:
        raise ValueError('dependent normal rows')
    w = [value // index for value in residual]
    demand(
        checker,
        f'all-prime saturation certificate s={s}',
        gcd(*w) == 1
        and sum(a * b for a, b in zip(covector, w, strict=True)) == 0
        and all(b == pairing * a + index * c for a, b, c in zip(u, v, w, strict=True)),
    )
    # This is an integral basis change, used only to limit intermediate sizes.
    w = [b + (pairing // index) * a for a, b in zip(u, w, strict=True)]
    full = fmpz_mat([u, w])
    reduced, transform = full.lll(transform=True)
    demand(
        checker,
        f'output reduction preserves the entire lattice s={s}',
        transform * full == reduced and abs(transform.det()) == 1,
    )
    u, v = [[int(value) for value in row] for row in reduced.tolist()]
    while True:
        aa = sum(value * value for value in u)
        bb = sum(a * b for a, b in zip(u, v, strict=True))
        cc = sum(value * value for value in v)
        if cc < aa:
            u, v = v, u
            continue
        if 2 * abs(bb) <= aa:
            break
        multiple = (2 * bb + aa) // (2 * aa)
        v = [b - multiple * a for a, b in zip(u, v, strict=True)]
    demand(
        checker,
        f'exact Gauss minimum certificate s={s}',
        0 < aa <= cc and 2 * abs(bb) <= aa,
    )
    return [u, v], aa


def check_output_prefix(
    checker: Checker,
    filename: str,
    expected_r: int,
    expected_s: int,
    bound: int,
    max_bits: int,
) -> None:
    """Verify both the entire normal plane and the larger supplied short span."""
    data = json.loads((Path(__file__).parent / 'assets' / filename).read_text())
    r, s = data['r'], data['s']
    text = data['eta']
    d, n, order = 2 * r, 2 * r + 1, 3 * r + 1
    demand(
        checker,
        f'closed literal source and witness domain r={expected_r}',
        (r, s) == (expected_r, expected_s)
        and r == (2 * s + 1) // 3
        and data.get('D0', data.get('D')) == bound
        and data.get('t', (d - s) // 2) == (d - s) // 2
        and len(text) == order - 1
        and set(text) <= {'0', '1'}
        and len(data['basis']) == 2 * bound - order + 2
        and all(
            len(row) == bound + 1 and all(type(v) is int for v in row)
            for row in data['basis']
        ),
    )
    bits = [int(v) for v in text]
    lifts, numerator, denominator = source(bits, r)
    rational = normal_basis(checker, numerator, denominator, order, s)
    plane, minimum = saturated_outputs(checker, rational, lifts, s)
    outputs = [
        pair_from_coordinates(row, lifts, numerator, denominator, s) for row in plane
    ]
    h4 = n**16 * 3 ** (4 * r)
    budget = 729 ** (d - s) * h4
    demand(
        checker,
        f'saturated outputs preserve original integrality, order and evaluation r={r}',
        all(
            degree(row) == s and order_ok(row, numerator, denominator, order)
            for row in outputs
        )
        and fmpq_poly(det(*outputs))(POINT) != 0,
    )
    if r == 129:
        demand(
            checker,
            'entire first normal plane is priced directly within the allowance',
            minimum > (s + 1) * 2 ** (2 * 1463)
            and max(abs(v) for row in plane for v in row) < 2**1466
            and all(height(row, lifts) <= budget for row in outputs)
            and 2**1554 <= budget < 2**1555,
        )
    else:
        demand(
            checker,
            'every nonzero second normal-degree output exceeds its allowance',
            minimum > (s + 1) * budget**2
            and minimum > (s + 1) * 2 ** (2 * 2183)
            and max(abs(v) for row in plane for v in row) < 2**2187
            and 2**2027 <= budget < 2**2028,
        )
    short = [
        pair_from_coordinates(row, lifts, numerator, denominator, bound)
        for row in data['basis']
    ]
    hmid = n**7 * 3 ** ((7 * r + 3) // 4)
    demand(
        checker,
        f'whole larger degree slice has a short integral spanning family r={r}',
        all(
            degree(row) <= bound
            and order_ok(row, numerator, denominator, order)
            and height(row, lifts) < 2**max_bits <= hmid
            for row in short
        )
        and fmpz_mat(data['basis']).rank() == 2 * bound - order + 2,
    )
    values = [(fmpq_poly(q)(POINT), fmpq_poly(p)(POINT)) for q, p in short]
    demand(
        checker,
        f'actual short evaluations have rank two r={r}',
        any(values[0][0] * p != values[0][1] * q for q, p in values[1:])
        and all(height(row, lifts) <= 729 ** (d - degree(row)) * h4 for row in short),
    )
    d0 = s + (d - s) // 2
    padded = [row + [0] * (d0 - bound) for row in data['basis']]
    if bound < d0:
        padded += [coordinates(multiply(row, 2 * X), lifts)[: d0 + 1] for row in short]
    demand(
        checker,
        f'entire actual Hmid span is the full D0 slice r={r}',
        fmpz_mat(padded).rank() == 2 * d0 - order + 2 and 3 * 2**max_bits <= hmid,
    )
    anchor = positive_anchor(bits)
    value = 217 - 128 * anchor
    demand(
        checker,
        f'positive finite literal cylinder and escaping outputs r={r}',
        anchor > 0 and any(value * q - 217 * p != 0 for q, p in values),
    )
    print(
        f'r={r}: normal minimum squared {minimum.bit_length()} bits; '
        f'normal budget {budget.bit_length()} bits; '
        f'degree {bound} spanning norm <2^{max_bits}.'
    )


def main() -> int:
    """Run every stated obligation; optimization cannot remove checks."""
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    start = monotonic()
    check_repairs(checker)
    check_exceptional_five(checker)
    check_output_prefix(checker, 'lower_degree_prefix.json', 129, 194, 226, 41)
    check_output_prefix(checker, 'degree_freedom_prefix.json', 171, 257, 298, 50)
    print(
        f'Exact replay: {monotonic() - start:.3f}s. Uniform output selection remains open.'
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
