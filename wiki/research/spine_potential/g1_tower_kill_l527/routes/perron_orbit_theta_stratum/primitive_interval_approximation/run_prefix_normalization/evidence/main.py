"""Exact finite checks for the variable-depth run-prefix certificate.

Run this file from the repository root with uv run --no-sync python.
Default and --quick have identical coverage and take a few seconds.
Arithmetic is exact Python integers/Fraction and one python-flint thread.
No external input, discovery output or other evidence program is read.

Checks the normalized integer matrix, integral reconstruction, order contact,
the literal inverse-block identity, the valuation and real-height bounds,
evaluated gcd cancellation, and exact specialization to constant depths.
Variable-depth periodic rows and a signed rational equality are controls.
Two explicit DIV*/TENDING word families have their finite anchor inequalities
checked; the infinite membership proofs are on the owning page.

Finite success does not give a uniform height bound, evaluated nonvanishing,
or an exclusion of every DIV*/TENDING word. The universal interface is a
mathematical proof on the owning page, not a consequence of these samples.
"""

from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from functools import reduce
from itertools import pairwise
from math import gcd, lcm

from flint import ctx, fmpq, fmpq_poly

from tools import Checker, evidence_parser

ctx.threads = 1
Z = fmpq_poly([0, 1])


def require(ok: bool, message: str) -> None:
    """Keep structural guards active under optimized Python."""
    if not ok:
        raise ValueError(message)


def v2(value: int) -> int:
    """Return the finite valuation of a nonzero integer."""
    require(value != 0, 'valuation of zero')
    value = abs(value)
    return (value & -value).bit_length() - 1


def value(poly: fmpq_poly, point: int) -> Fraction:
    """Convert a polynomial evaluation to a standard exact rational."""
    result = poly(point)
    return Fraction(int(result.numerator), int(result.denominator))


def integral(poly: fmpq_poly) -> bool:
    """Test all coefficients, including the zero polynomial."""
    return all(c.denominator == 1 for c in poly.coeffs())


def rational_poly(coefficients: list[Fraction]) -> fmpq_poly:
    """Convert standard fractions explicitly into the polynomial library."""
    return fmpq_poly([fmpq(c.numerator, c.denominator) for c in coefficients])


def primitive_row(row: list[int]) -> list[int]:
    """Normalize by the entire integer content."""
    content = reduce(gcd, row)
    require(content > 0, 'zero matrix row')
    return [entry // content for entry in row]


@dataclass
class Window:
    """Positive one-block lengths and following gaps, allowing odd-step splits."""

    runs: list[tuple[int, int]]
    ell: int

    def __post_init__(self) -> None:
        """Build exact prefix exponents and the rational coefficient series."""
        self.length = len(self.runs)
        require(self.length / 2 < self.ell < self.length - 1, 'degree range')
        require(all(d >= 1 and g >= 0 for d, g in self.runs), 'run domain')
        self.a, self.depth = [0], [0]
        for d, g in self.runs:
            self.a.append(self.a[-1] + d + g)
            self.depth.append(self.depth[-1] + d)
        self.t = [a - i for i, a in enumerate(self.a)]
        self.series = rational_poly(
            [
                Fraction(
                    2 ** self.t[i] * (3**d - 2**d),
                    3 ** self.depth[i + 1],
                )
                for i, (d, _) in enumerate(self.runs)
            ]
        )
        self.r = self.length - self.ell - 1
        self.u = self.ell + 1

    def matrix(self) -> list[list[int]]:
        """Return the primitive integer rows of the normalized contact matrix."""
        rows = []
        for h in range(self.r):
            loss = max(
                self.depth[b + h + 1] - self.depth[b] for b in range(1, self.u + 1)
            )
            raw = []
            for j in range(self.u):
                b = self.u - j
                d = self.runs[b + h][0]
                raw.append(
                    2 ** (self.t[b + h] - self.t[b])
                    * (3**d - 2**d)
                    * 3 ** (loss - self.depth[b + h + 1] + self.depth[b])
                )
            rows.append(primitive_row(raw))
        return rows

    def reconstruct(self, weights: list[int]) -> tuple[fmpq_poly, fmpq_poly]:
        """Reconstruct an integral numerator and the scaled denominator."""
        require(len(weights) == self.u and any(weights), 'weight vector')
        denominator = fmpq_poly(
            [
                2 ** (self.t[self.u] - self.t[self.u - j])
                * 3 ** self.depth[self.u - j]
                * weight
                for j, weight in enumerate(weights)
            ]
        )
        numerator = (denominator * self.series) % Z**self.u
        return numerator, denominator

    def lower_precision(self) -> tuple[int, int]:
        """Give the common prefix exponent and the residual interval gain."""
        gain = min(self.a[b + self.r] - self.a[b] for b in range(1, self.u + 1))
        return self.a[self.u], gain

    def orbit_sum(self) -> Fraction:
        """Sum the positive affine orbit at the exact column boundaries."""
        partial = Fraction(0)
        result = Fraction(0)
        for i, (d, _) in enumerate(self.runs[: self.u]):
            partial += Fraction(
                2 ** self.a[i] * (3**d - 2**d),
                3 ** self.depth[i + 1],
            )
            result += Fraction(3 ** self.depth[i + 1], 2 ** self.a[i + 1]) * (
                1 + partial
            )
        return result


def kernel_vector(matrix: list[list[int]]) -> list[int]:
    """Choose one exact rational-kernel vector and clear denominators.

    This is a deterministic witness constructor for small finite examples.
    It is not a shortest-vector algorithm or a height theorem.
    """
    work = [[Fraction(entry) for entry in row] for row in matrix]
    height, width = len(work), len(work[0])
    pivots = []
    for column in range(width):
        pivot = next(
            (row for row in range(len(pivots), height) if work[row][column]),
            None,
        )
        if pivot is None:
            continue
        index = len(pivots)
        work[index], work[pivot] = work[pivot], work[index]
        divisor = work[index][column]
        work[index] = [entry / divisor for entry in work[index]]
        for row in range(height):
            if row != index and work[row][column]:
                factor = work[row][column]
                work[row] = [
                    entry - factor * basis
                    for entry, basis in zip(work[row], work[index], strict=True)
                ]
        pivots.append(column)
        if len(pivots) == height:
            break
    free = next(column for column in range(width) if column not in pivots)
    result = [Fraction(0)] * width
    result[free] = Fraction(1)
    for row, column in enumerate(pivots):
        result[column] = -work[row][free]
    denominator = lcm(*(entry.denominator for entry in result))
    integers = [int(denominator * entry) for entry in result]
    content = reduce(gcd, integers)
    return [entry // content for entry in integers]


def near_critical(depth: int, bit: int = 0) -> tuple[int, int]:
    """Choose a=floor(log2(3^d))-2+bit without floating point."""
    require(depth >= 6 and bit in (0, 1), 'near-critical domain')
    a = (3**depth).bit_length() - 3 + bit
    return depth, a - depth


def check_window(
    checks: Checker, label: str, window: Window, weights: list[int]
) -> tuple[fmpq_poly, fmpq_poly]:
    """Check exact contact, both prices, and the literal continuations."""
    matrix = window.matrix()
    numerator, denominator = window.reconstruct(weights)
    checks.check(
        f'{label}: normalized contact reconstructs an integral row',
        all(
            sum(a * b for a, b in zip(row, weights, strict=True)) == 0 for row in matrix
        )
        and integral(numerator)
        and integral(denominator)
        and numerator.degree() <= window.ell
        and denominator.degree() <= window.ell
        and (denominator * window.series - numerator) % Z**window.length == 0,
    )
    p, q = value(numerator, 2), value(denominator, 2)
    require(p.denominator == q.denominator == 1, 'evaluation not integral')
    prefix, gain = window.lower_precision()
    height_bound = max(map(abs, weights)) * 2**prefix * window.orbit_sum()
    checks.check(
        f'{label}: exact affine-orbit height bound',
        abs(p) + abs(q) <= height_bound,
    )
    series = value(window.series, 2)
    error = q * series - p
    tail = Fraction(2 ** window.a[-1], 3 ** window.depth[-1])
    ok, exact_count = True, 0
    for after in (-1, 1, 3):
        shifted = -series + tail * after
        direct = Fraction(after)
        for d, g in reversed(window.runs):
            direct = Fraction(2 ** (d + g), 3**d) * direct - Fraction(3**d - 2**d, 3**d)
        form = shifted.denominator * p + shifted.numerator * q
        height = max(abs(shifted.numerator), shifted.denominator)
        ok &= (
            shifted == direct
            and shifted.denominator % 2 == 1
            and (form == 0 or v2(int(form)) >= prefix + gain)
            and abs(form) <= height * height_bound
        )
        if error and q:
            error_valuation = v2(error.numerator)
            tail_valuation = window.a[-1] + v2(int(q))
            if error_valuation != tail_valuation:
                exact_count += 1
                ok &= form != 0 and v2(int(form)) == min(
                    error_valuation, tail_valuation
                )
        common = gcd(int(p), int(q))
        if common and form:
            reduced = int(form) // common
            ok &= (
                int(form) % common == 0
                and v2(reduced) == v2(int(form)) - v2(common)
                and abs(reduced) <= height * height_bound / common
            )
    checks.check(f'{label}: literal identity, actual error and gcd prices', ok)
    print(
        f'  {label}: M={window.length}, ell={window.ell}, '
        f'W_bits={max(map(abs, weights)).bit_length()}, gain={gain}, '
        f'exact_unequal_error_cases={exact_count}'
    )
    return numerator, denominator


def constant_specialization(checks: Checker) -> None:
    """Recover the original arbitrary binary-order matrix and cleared form."""
    bits = [0, 1, 1, 0, 1, 0, 0, 1, 1, 1, 0, 1, 0, 0, 1, 0]
    depth, ell = 8, 10
    window = Window([near_critical(depth, bit) for bit in bits], ell)
    coefficients = [1]
    for bit in bits:
        coefficients.append(coefficients[-1] * 2**bit)
    old_matrix = [
        primitive_row(
            [
                coefficients[ell + 1 + h - j] // coefficients[ell + 1 - j]
                for j in range(ell + 1)
            ]
        )
        for h in range(window.r)
    ]
    checks.check(
        'constant depth: primitive matrices agree entry by entry',
        window.matrix() == old_matrix,
    )
    weights = kernel_vector(window.matrix())
    numerator, denominator = check_window(checks, 'binary order', window, weights)
    old_q = fmpq_poly(
        [
            coefficients[ell + 1] // coefficients[ell + 1 - j] * weight
            for j, weight in enumerate(weights)
        ]
    )
    old_p = (old_q * fmpq_poly(coefficients[:-1])) % Z ** (ell + 1)
    den = 3**depth
    a = sum(near_critical(depth))
    x = 2**a
    scale = Fraction(2 ** (a - 1), den)
    expected_q = rational_poly(
        [
            den ** (ell + 1) * int(coefficient) * scale**j
            for j, coefficient in enumerate(old_q.coeffs())
        ]
    )
    expected_p = rational_poly(
        [
            (den - 2**depth) * den**ell * int(coefficient) * scale**j
            for j, coefficient in enumerate(old_p.coeffs())
        ]
    )
    checks.check(
        'constant depth: exact homogeneous integer forms coincide',
        numerator == expected_p
        and denominator == expected_q
        and value(numerator, 2)
        == (den - 2**depth) * int(old_p(fmpq(x, den)) * den**ell)
        and value(denominator, 2) == int(old_q(fmpq(x, den)) * den ** (ell + 1)),
    )


def variable_windows(checks: Checker) -> None:
    """Exercise arbitrary depths, periodic cancellation and a genuine zero."""
    for start, length, ell in ((6, 12, 8), (16, 15, 10)):
        runs = [near_critical(start + i, i % 2) for i in range(length)]
        window = Window(runs, ell)
        check_window(
            checks, f'increasing depth {start}', window, kernel_vector(window.matrix())
        )
    period = [near_critical(depth, depth % 2) for depth in (16, 17, 18)]
    window = Window(period * 10, 19)
    weights = [0] * window.u
    weights[0], weights[3] = 1, -1
    numerator, denominator = check_window(
        checks, 'variable-depth period', window, weights
    )
    checks.check(
        'variable-depth period: row sign excludes a positive shifted seed',
        value(numerator, 2) * value(denominator, 2) > 0,
    )
    window = Window([(6, 1)] * 12, 8)
    weights = [1, -1] + [0] * (window.u - 2)
    numerator, denominator = check_window(checks, 'signed equality', window, weights)
    periodic_seed = Fraction(-(3**6 - 2**6), 3**6 - 2**7)
    checks.check(
        'signed equality: contact alone does not ensure nonvanishing',
        value(numerator, 2) + periodic_seed * value(denominator, 2) == 0,
    )


def odd_refinement(checks: Checker) -> None:
    """Refine arbitrary depths without losing the seed or adding odd primes."""
    blocks = [near_critical(depth, depth % 2) for depth in range(6, 12)]
    coarse = Window(blocks, 4)
    gaps = [
        gap if offset == depth - 1 else 0
        for depth, gap in blocks
        for offset in range(depth)
    ]
    fine = Window([(1, gap) for gap in gaps], 5 * len(gaps) // 8)
    zero_prefix = [0]
    for gap in gaps:
        zero_prefix.append(zero_prefix[-1] + gap)
    expected = []
    for h in range(fine.r):
        intervals = [
            zero_prefix[fine.u - j + h] - zero_prefix[fine.u - j] for j in range(fine.u)
        ]
        minimum = min(intervals)
        expected.append([2 ** (interval - minimum) for interval in intervals])
    checks.check(
        'odd refinement: exact inverse carry and endpoint multiplier are preserved',
        value(coarse.series, 2) == value(fine.series, 2)
        and coarse.a[-1] == fine.a[-1]
        and coarse.depth[-1] == fine.depth[-1],
    )
    checks.check(
        'odd refinement: primitive matrix has only the stated dyadic entries',
        fine.matrix() == expected,
    )
    weights = kernel_vector(fine.matrix())
    numerator, denominator = check_window(checks, 'odd-step refinement', fine, weights)
    damaged = weights[:]
    damaged[0] += 1
    bad_p, bad_q = fine.reconstruct(damaged)
    checks.check(
        'mutation: a changed kernel coordinate fails both the matrix and contact tests',
        any(
            sum(a * b for a, b in zip(row, damaged, strict=True))
            for row in fine.matrix()
        )
        and (bad_q * fine.series - bad_p) % Z**fine.length != 0,
    )
    reversed_fine = Window(list(reversed(fine.runs)), fine.ell)
    checks.check(
        'order control: equal total depths and gaps do not determine the literal carry',
        fine.a[-1] == reversed_fine.a[-1]
        and fine.depth[-1] == reversed_fine.depth[-1]
        and value(fine.series, 2) != value(reversed_fine.series, 2),
    )
    require(integral(numerator) and integral(denominator), 'refined integral row')


def word_controls(checks: Checker) -> None:
    """Check the exact inequalities used in the two infinite membership proofs."""
    linear = [near_critical(16 + j, j % 2) for j in range(80)]
    linear_ok = True
    for (depth, gap), (next_depth, _) in pairwise(linear):
        a = depth + gap
        linear_ok &= (
            2 ** (a + 1) < 3**depth < 2 ** (a + 3)
            and 3 * (next_depth - depth) - 2 * a < 0
            and 5 * (3 * next_depth - 2 * gap) > 2 * depth
        )
    checks.check('linear depths: contraction, anchor record and clearance', linear_ok)
    bursts_ok = True
    for depth in range(16, 96):
        _, gap = near_critical(depth, depth % 2)
        count = depth // 10
        next_gap = near_critical(depth + 1, (depth + 1) % 2)[1]
        clearance = 3 * (depth + 1) - 2 * (gap + 7 * count)
        next_big_delta = 3 - 2 * (depth + gap + 7 * count)
        first_small_delta = 18 - 3 * depth - 2 * (depth + gap)
        small_to_next_big = 3 * (depth + 1) - 18 - 14 * count
        bursts_ok &= (
            2 ** (depth + gap + 1) < 3**depth
            and 2**8 < 3**6
            and next_big_delta < 0
            and first_small_delta < 0
            and small_to_next_big > 0
            and 5 * clearance > 2 * depth + 25
            and next_gap >= 1
        )
    checks.check(
        'bounded-depth bursts: big anchors alone are pd and clearance tends upward',
        bursts_ok,
    )
    checks.check(
        'exact rational bounds on log2(3) used in the membership proofs',
        3**5 < 2**8 and 3**2 > 2**3,
    )


def main() -> int:
    """Run the complete finite evidence set."""
    evidence_parser(__doc__).parse_args()
    checks = Checker()
    constant_specialization(checks)
    variable_windows(checks)
    odd_refinement(checks)
    word_controls(checks)
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
