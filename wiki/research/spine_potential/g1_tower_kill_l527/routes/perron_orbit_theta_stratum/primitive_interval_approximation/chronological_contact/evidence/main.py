"""Exact finite checks for chronological contact and correlated global height.

Run from the repository root with uv run --no-sync python. Default and
--quick have identical coverage and take a few seconds. Only exact Python
integers and Fraction arithmetic are used, with no parallel computation.
Inputs are reconstructed below; no private or discovery file is consumed.

Checks the complete ordered parity matrix, primitive and zero rows,
integral polynomial reconstruction, contact, coefficient height, literal
inverse iteration, endpoint valuation, global affine transport, evaluated
gcd loss, and a rectangular image-count witness. A signed periodic seed
makes a nonzero evaluated row's literal form vanish. Mutations test the
contact condition and the roles of order and zero coefficients.

These finite checks do not prove a universal height supplier, profile
inequality, infinite word membership, evaluated escape or L527. The
universal conditional identities are proved on the owning research page.
"""

from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from functools import reduce
from itertools import product
from math import gcd, lcm, prod

from tools import Checker, evidence_parser


def require(condition: bool, message: str) -> None:
    """Structural guards remain active under optimized Python."""
    if not condition:
        raise ValueError(message)


def valuation(value: Fraction | int) -> int:
    """Return the finite dyadic valuation of a nonzero rational."""
    value = Fraction(value)
    require(bool(value), 'valuation of zero')
    numerator, denominator = abs(value.numerator), value.denominator
    return (numerator & -numerator).bit_length() - (
        denominator & -denominator
    ).bit_length()


def evaluate(coefficients: list[Fraction | int]) -> Fraction:
    """Evaluate at two using exact Horner arithmetic."""
    value = Fraction(0)
    for coefficient in reversed(coefficients):
        value = 2 * value + coefficient
    return value


def multiply(left: list[Fraction | int], right: list[Fraction | int]) -> list[Fraction]:
    """Multiply finite coefficient lists."""
    out = [Fraction(0)] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            out[i + j] += a * b
    return out


def kernel_vector(matrix: list[list[int]], width: int) -> list[int]:
    """Construct one exact finite witness, without a shortness assertion."""
    work = [[Fraction(entry) for entry in row] for row in matrix]
    pivots = []
    for column in range(width):
        candidate = next(
            (i for i in range(len(pivots), len(work)) if work[i][column]), None
        )
        if candidate is None:
            continue
        at = len(pivots)
        work[at], work[candidate] = work[candidate], work[at]
        scale = work[at][column]
        work[at] = [entry / scale for entry in work[at]]
        for i, row in enumerate(work):
            if i != at and row[column]:
                factor = row[column]
                work[i] = [a - factor * b for a, b in zip(row, work[at], strict=True)]
        pivots.append(column)
    free = next((j for j in range(width) if j not in pivots), None)
    require(free is not None, 'trivial rational kernel')
    weights = [Fraction(0)] * width
    weights[free] = Fraction(1)
    for i, column in enumerate(pivots):
        weights[column] = -work[i][free]
    denominator = lcm(*(entry.denominator for entry in weights))
    integers = [int(denominator * entry) for entry in weights]
    content = reduce(gcd, integers)
    return [entry // content for entry in integers]


def orbit(word: list[int], start: Fraction | int) -> list[Fraction]:
    """Direct prescribed forward affine steps, without a carry formula."""
    values = [Fraction(start)]
    for bit in word:
        values.append((3 * values[-1] + 1) / 2 if bit else values[-1] / 2)
    return values


def inverse(word: list[int], endpoint: Fraction | int) -> Fraction:
    """Direct prescribed inverse steps."""
    value = Fraction(endpoint)
    for bit in reversed(word):
        value = (2 * value - 1) / 3 if bit else 2 * value
    return value


@dataclass
class Window:
    """A chronological parity window and a contact-degree bound."""

    word: list[int]
    ell: int

    def __post_init__(self) -> None:
        """Set exact prefix odd counts and the chronological series."""
        self.length = len(self.word)
        self.u = self.ell + 1
        self.r = self.length - self.u
        require(0 <= self.ell < self.length - 1, 'degree domain')
        require(all(bit in (0, 1) for bit in self.word), 'parity alphabet')
        self.odd = [0]
        for bit in self.word:
            self.odd.append(self.odd[-1] + bit)
        self.series = [
            Fraction(bit, 3 ** self.odd[i + 1]) for i, bit in enumerate(self.word)
        ]

    def rows(self) -> tuple[list[list[int]], list[int]]:
        """Include zero equations explicitly; normalize each nonzero row."""
        matrix, discrepancies = [], []
        for h in range(self.r):
            columns = [b for b in range(1, self.u + 1) if self.word[b + h]]
            if not columns:
                matrix.append([0] * self.u)
                discrepancies.append(0)
                continue
            increments = [self.odd[b + h + 1] - self.odd[b] for b in columns]
            maximum, minimum = max(increments), min(increments)
            row = []
            for j in range(self.u):
                b = self.u - j
                row.append(
                    3 ** (maximum - self.odd[b + h + 1] + self.odd[b])
                    if self.word[b + h]
                    else 0
                )
            matrix.append(row)
            discrepancies.append(maximum - minimum)
        return matrix, discrepancies

    def polynomials(self, weights: list[int]) -> tuple[list[Fraction], list[int]]:
        """Reconstruct the exact denominator and truncated numerator."""
        require(len(weights) == self.u and any(weights), 'nonzero weights')
        denominator = [3 ** self.odd[self.u - j] * w for j, w in enumerate(weights)]
        numerator = multiply(denominator, self.series)[: self.u]
        return numerator, denominator


def check_window(
    checks: Checker, label: str, window: Window, weights: list[int]
) -> None:
    """Check the same row against literal precision and global real size."""
    matrix, discrepancies = window.rows()
    numerator, denominator = window.polynomials(weights)
    coefficients = multiply(denominator, window.series)
    checks.check(
        f'{label}: primitive rows, their maximum and exact zero equations',
        all(
            (reduce(gcd, row) == 1 and max(row) == 3**delta) or not any(row)
            for row, delta in zip(matrix, discrepancies, strict=True)
        ),
    )
    checks.check(
        f'{label}: matrix kernel reconstructs integral order contact',
        all(
            sum(a * b for a, b in zip(row, weights, strict=True)) == 0 for row in matrix
        )
        and all(c.denominator == 1 for c in numerator)
        and not any(coefficients[window.u : window.length]),
    )
    coefficient_bound = window.u * 3 ** window.odd[window.u] * max(map(abs, weights))
    checks.check(
        f'{label}: explicit coefficient height',
        max(map(abs, numerator + denominator)) <= coefficient_bound,
    )
    p, q = evaluate(numerator), evaluate(denominator)
    require(p.denominator == q.denominator == 1, 'integer evaluation')
    p, q = int(p), int(q)
    error = q * evaluate(window.series) - p
    prefix = [1, 1, 1, 0, 0, 1, 0]
    positive = orbit(prefix + window.word, 1)
    start = len(prefix)
    literal_ok, height_ok, exact_ok, cancellation_ok = True, True, True, True
    unequal_count, cancellation_count = 0, 0
    for after in (Fraction(-3), Fraction(0), Fraction(1), Fraction(2), Fraction(5, 7)):
        shifted = inverse(window.word, after)
        seed = inverse(prefix, shifted)
        values = orbit(prefix + window.word, seed)
        form = shifted.denominator * p + shifted.numerator * q
        literal_ok &= (
            shifted
            == -evaluate(window.series)
            + Fraction(2**window.length, 3 ** window.odd[-1]) * after
            and shifted.denominator % 2 == 1
            and seed.denominator % shifted.denominator == 0
            and all(value.denominator % 2 == 1 for value in values)
            and values[-1] == after
            and (form == 0 or valuation(form) >= window.length)
        )
        transported = (
            shifted.denominator
            * 2**window.u
            * sum(weights[j] * values[start + window.u - j] for j in range(window.u))
        )
        global_bound = (
            max(abs(seed.numerator), seed.denominator)
            * 2**window.u
            * sum(
                abs(weights[j]) * positive[start + window.u - j]
                for j in range(window.u)
            )
        )
        height_ok &= form == transported and abs(form) <= global_bound
        tail = Fraction(2**window.length, 3 ** window.odd[-1]) * q * after
        if error and tail and valuation(error) != valuation(tail):
            unequal_count += 1
            exact_ok &= form != 0 and valuation(form) == min(
                valuation(error), valuation(tail)
            )
        elif bool(error) != bool(tail):
            unequal_count += 1
            exact_ok &= form != 0 and valuation(form) == valuation(tail - error)
        content = gcd(p, q)
        if content and form:
            cancellation_count += 1
            cancellation_ok &= (
                form % content == 0
                and valuation(form // content) == valuation(form) - valuation(content)
                and abs(form // content) <= global_bound / content
            )
    checks.check(f'{label}: literal inverse and both endpoint parities', literal_ok)
    checks.check(f'{label}: global transport identity and correlated height', height_ok)
    checks.check(
        f'{label}: exact unequal valuations and zero-term cases',
        exact_ok and unequal_count > 0,
    )
    checks.check(
        f'{label}: evaluated cancellation prices both sides',
        cancellation_ok and cancellation_count > 0,
    )


def finite_windows(checks: Checker) -> None:
    """Keep ordinary, zero-row and degree-boundary inputs explicit."""
    for label, text, degree in (
        ('ordered mixed window', '11100101001110000110101100111010011010', 23),
        ('long zero interval', '11111100000000000011110101100101', 20),
        ('all-one contact', '1' * 24, 14),
        ('zero equations', '1' + '0' * 15, 10),
    ):
        window = Window([int(bit) for bit in text], degree)
        matrix, _ = window.rows()
        weights = kernel_vector(matrix, window.u)
        check_window(checks, label, window, [12 * w for w in weights])
    window = Window([int(bit) for bit in '11100101001110000110101100111010011010'], 23)
    matrix, _ = window.rows()
    weights = kernel_vector(matrix, window.u)
    damaged = weights[:]
    column = next(j for j in range(window.u) if any(row[j] for row in matrix))
    damaged[column] += 1
    _, denominator = window.polynomials(damaged)
    checks.check(
        'mutation: a changed coordinate violates matrix and polynomial contact',
        any(sum(a * b for a, b in zip(row, damaged, strict=True)) for row in matrix)
        and any(multiply(denominator, window.series)[window.u : window.length]),
    )
    bad_series = [Fraction(1, 3 ** window.odd[i + 1]) for i in range(window.length)]
    checks.check(
        'mutation: filling zero coefficients changes the literal inverse carry',
        evaluate(bad_series) != evaluate(window.series),
    )
    reverse = Window(list(reversed(window.word)), window.ell)
    checks.check(
        'order control: total odd count does not determine carry or contact matrix',
        window.odd[-1] == reverse.odd[-1]
        and evaluate(window.series) != evaluate(reverse.series)
        and window.rows()[0] != reverse.rows()[0],
    )


def rectangular_collision(checks: Checker) -> None:
    """Replay a small exact nonuniform box, including its image collision."""
    window = Window([1] * 10, 6)
    matrix, _ = window.rows()
    require(all(row == matrix[0] for row in matrix), 'rank-one box control')
    selected = [0, 2, 4, 6]
    bounds = [1, 2, 1, 2]
    domain_count = prod(h + 1 for h in bounds)
    image_bound = 1 + sum(
        matrix[0][j] * h for j, h in zip(selected, bounds, strict=True)
    )
    seen, witness = {}, None
    for point in product(*(range(h + 1) for h in bounds)):
        value = sum(matrix[0][j] * w for j, w in zip(selected, point, strict=True))
        if value in seen:
            witness = [a - b for a, b in zip(point, seen[value], strict=True)]
            break
        seen[value] = point
    require(witness is not None, 'missing counted collision')
    weights = [0] * window.u
    for j, w in zip(selected, witness, strict=True):
        weights[j] = w
    numerator, denominator = window.polynomials(weights)
    checks.check(
        'rectangular count: strict domain surplus supplies a supported contact row',
        domain_count > image_bound
        and any(weights)
        and all(abs(w) <= h for w, h in zip(witness, bounds, strict=True))
        and all(
            sum(a * b for a, b in zip(row, weights, strict=True)) == 0 for row in matrix
        )
        and not any(multiply(denominator, window.series)[window.u : window.length])
        and all(c.denominator == 1 for c in numerator),
    )


def signed_equality(checks: Checker) -> None:
    """An actual negative rational seed meets contact with a zero literal form."""
    period = [1] * 6 + [0]
    window = Window(period * 4, 17)
    scale = 3 ** window.odd[window.u]
    weights = [0] * window.u
    weights[0] = 3**6
    weights[7] = -(3 ** (window.odd[window.u] - window.odd[window.u - 7]))
    numerator, denominator = window.polynomials(weights)
    p, q = evaluate(numerator), evaluate(denominator)
    seed = Fraction(-665, 601)
    endpoint = orbit(window.word, seed)[-1]
    error = q * evaluate(window.series) - p
    tail = Fraction(2**window.length, 3 ** window.odd[-1]) * q * endpoint
    checks.check(
        'signed periodic control: nonzero evaluations have a zero literal form',
        p == scale * 665
        and q == scale * 601
        and endpoint == seed
        and seed.denominator * p + seed.numerator * q == 0
        and not any(multiply(denominator, window.series)[window.u : window.length]),
    )
    checks.check(
        'tie control: equal nonzero error and tail cancel exactly',
        error != 0 and error == tail and valuation(error) == valuation(tail),
    )


def recovered_drop(checks: Checker) -> None:
    """A global orbit pays less than starting height times local recovery."""
    prefix = [1] * 12
    word = [0] * 10 + [1] * 10
    start = orbit(prefix, 1)[-1]
    global_values = orbit(word, start)
    local_values = orbit(word, 1)
    checks.check(
        'correlated height: every position respects the old bound, strictly after recovery',
        all(
            a <= max(1, start) * b
            for a, b in zip(global_values, local_values, strict=True)
        )
        and 100 * global_values[-1] < start * local_values[-1],
    )


def run_prefix_transport(checks: Checker) -> None:
    """Check the correlated identity in the distinct variable-run coordinates."""
    blocks = [(6, 1), (9, 0), (2, 5), (11, 1), (4, 3), (7, 0)]
    length, degree = len(blocks), 4
    u, r = degree + 1, length - degree - 1
    positions, depths = [0], [0]
    for d, g in blocks:
        positions.append(positions[-1] + d + g)
        depths.append(depths[-1] + d)
    offsets = [a - i for i, a in enumerate(positions)]
    series = [
        Fraction(2 ** offsets[i] * (3**d - 2**d), 3 ** depths[i + 1])
        for i, (d, _) in enumerate(blocks)
    ]
    scales = [2 ** (offsets[u] - offsets[u - j]) * 3 ** depths[u - j] for j in range(u)]
    matrix = []
    for h in range(r):
        row = [scales[j] * series[u + h - j] for j in range(u)]
        denominator = lcm(*(a.denominator for a in row))
        integers = [int(denominator * a) for a in row]
        content = reduce(gcd, integers)
        matrix.append([a // content for a in integers])
    weights = kernel_vector(matrix, u)
    denominator = [scale * w for scale, w in zip(scales, weights, strict=True)]
    numerator = multiply(denominator, series)[:u]
    word = [bit for d, g in blocks for bit in [1] * d + [0] * g]
    prefix = [1, 1, 0, 1, 0]
    seed = inverse(prefix + word, Fraction(3, 5))
    values, positive = orbit(prefix + word, seed), orbit(prefix + word, 1)
    start = len(prefix)
    shifted = values[start]
    form = shifted.denominator * evaluate(numerator) + shifted.numerator * evaluate(
        denominator
    )
    transported = (
        shifted.denominator
        * 2 ** positions[u]
        * sum(weights[j] * values[start + positions[u - j]] for j in range(u))
    )
    bound = (
        max(abs(seed.numerator), seed.denominator)
        * 2 ** positions[u]
        * sum(abs(weights[j]) * positive[start + positions[u - j]] for j in range(u))
    )
    gain = min(positions[b + r] - positions[b] for b in range(1, u + 1))
    checks.check(
        'run-prefix composition: literal carry and global transport agree exactly',
        inverse(word, Fraction(3, 5))
        == -evaluate(series)
        + Fraction(2 ** positions[-1], 3 ** depths[-1]) * Fraction(3, 5)
        and form == transported
        and all(a.denominator == 1 for a in numerator)
        and not any(multiply(denominator, series)[u:length]),
    )
    checks.check(
        'run-prefix composition: correlated height retains the interval precision',
        abs(form) <= bound and (form == 0 or valuation(form) >= positions[u] + gain),
    )


def main() -> int:
    """Run all deterministic checks; no success output is used as input."""
    evidence_parser(__doc__).parse_args()
    checks = Checker()
    finite_windows(checks)
    rectangular_collision(checks)
    signed_equality(checks)
    recovered_drop(checks)
    run_prefix_transport(checks)
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
