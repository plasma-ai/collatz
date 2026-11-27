"""Exact parity-lag, normalized-metric and delayed-correction witnesses.

Default and --quick agree. SymPy checks small rational matrices; integer
pairs check Z[omega] arithmetic and Fraction pairs check the complete
scalar minimum. Every full convolution row is included. Writes nothing.
"""

from __future__ import annotations

from fractions import Fraction as F

import sympy as sp

from tools import Checker, evidence_parser


def orbit(n: int, count: int, a: int = 3, toll: int = 1) -> list[int]:
    """Generate the literal positive shortcut prefix."""
    result = []
    for _ in range(count):
        result.append(n)
        n = n // 2 if n % 2 == 0 else (a * n + toll) // 2
    return result


def lower(coefficients: list[sp.Expr | int]) -> sp.MatrixBase:
    """Build the causal Toeplitz matrix for the supplied coefficients."""
    size = len(coefficients)
    return sp.Matrix(size, size, lambda i, j: coefficients[i - j] if i >= j else 0)


def minimizer(
    matrix: sp.MatrixBase,
) -> tuple[sp.Expr, sp.MatrixBase, sp.MatrixBase, sp.MatrixBase]:
    """Return the normalized real minimizer and its two inverse matrices."""
    inverse = matrix.inv()
    tau = 1 / inverse[0, 0]
    vector = tau * inverse[:, 0]
    return tau, vector, inverse - vector * vector.T / tau, inverse


# A pair (a,b) represents a+b*omega, omega^2+omega+1=0.
Scalar = int | F
Cyclotomic = tuple[Scalar, Scalar]
ZERO, ONE, OMEGA = (0, 0), (1, 0), (0, 1)


def add(x: Cyclotomic, y: Cyclotomic) -> Cyclotomic:
    """Add two exact cyclotomic values."""
    return x[0] + y[0], x[1] + y[1]


def neg(x: Cyclotomic) -> Cyclotomic:
    """Negate an exact cyclotomic value."""
    return -x[0], -x[1]


def mul(x: Cyclotomic, y: Cyclotomic) -> Cyclotomic:
    """Multiply using the relation omega squared plus omega plus one is zero."""
    a, b = x
    c, d = y
    return a * c - b * d, a * d + b * c - b * d


def conj(x: Cyclotomic) -> Cyclotomic:
    """Conjugate an exact cyclotomic value."""
    return x[0] - x[1], -x[1]


def norm(x: Cyclotomic) -> Scalar:
    """Return the exact squared complex modulus."""
    return x[0] ** 2 - x[0] * x[1] + x[1] ** 2


def plus(left: list[Cyclotomic], right: list[Cyclotomic]) -> list[Cyclotomic]:
    """Add polynomial coefficients with zero extension."""
    return [
        add(left[t] if t < len(left) else ZERO, right[t] if t < len(right) else ZERO)
        for t in range(max(len(left), len(right)))
    ]


def times(left: list[Cyclotomic], right: list[Cyclotomic]) -> list[Cyclotomic]:
    """Convolve the complete polynomials without truncation."""
    result = [ZERO] * (len(left) + len(right) - 1)
    for i, x in enumerate(left):
        for j, y in enumerate(right):
            result[i + j] = add(result[i + j], mul(x, y))
    return result


def inner(left: list[Cyclotomic], right: list[Cyclotomic]) -> Cyclotomic:
    """Take the coefficient inner product, conjugating the first argument."""
    result = ZERO
    for x, y in zip(left, right):
        result = add(result, mul(conj(x), y))
    return result


def energy(vector: list[Cyclotomic]) -> Scalar:
    """Sum the squared norms of every supplied coefficient."""
    return sum(map(norm, vector))


def finite_pair_source(depth: int) -> int:
    """Construct a finite two-run source divisible by three."""
    modulus = 2 ** (depth + 2)
    core = ((2 ** (depth + 1) - 1) * pow(3**depth, -1, modulus)) % modulus
    for j in range(3):
        n = 2**depth * (core + j * modulus) - 1
        if n % 3 == 0:
            return n
    raise ValueError('finite source congruences have no selected representative')


def main() -> int:
    """Check every fixed witness and return the shared evidence exit code."""
    evidence_parser(__doc__).parse_args()
    checker = Checker(quiet=True)

    def check(name: str, condition: object) -> None:
        checker.check(name, bool(condition))
        if not condition:
            raise ValueError(name)

    for n, a, toll, size in ((3, 3, 1, 5), (9, 3, 1, 8), (5, 3, -1, 6), (13, 5, 1, 8)):
        tag = f'source {n}, map {a},{toll}, size {size}'
        xs = orbit(n, size, a, toll)
        parity = [x % 2 for x in xs]
        coefficients = [sp.Integer(1 - 2 * p) for p in parity]
        identity, shift, selector = sp.eye(size), sp.zeros(size), sp.diag(*parity)
        for j in range(size - 1):
            shift[j + 1, j] = 1
        Lu, L2 = lower(coefficients), lower([1] * size)
        # At u=-1, u^a=-1 and u^toll=-1, while u^2=1.
        R = identity + shift * ((identity - selector) * Lu - selector * Lu)
        defect_coefficients = [2 * value for value in coefficients]
        Q = shift * (
            selector * lower(defect_coefficients)
            - lower([p * d for p, d in zip(parity, defect_coefficients)])
        )
        wrong = shift * (
            selector * lower(defect_coefficients)
            - lower(defect_coefficients) * selector
        )
        check(tag + ' literal lag identity', R + Q == L2)
        if n == 3:
            check(tag + ' column selector counterexample', R + wrong != L2)
        reference = identity + R.T * R
        actual = identity + L2.T * L2
        tau_R, g_R, V_R, B_R = minimizer(reference)
        tau, g, _, _ = minimizer(actual)
        delta = actual - reference
        U = identity[:, 1:]
        gradient = U.T * delta * g_R
        repaired = g_R - U * (U.T * actual * U).inv() * gradient
        repaired_cost = (g_R.T * actual * g_R)[0] - (
            gradient.T * (U.T * actual * U).inv() * gradient
        )[0]
        ratio = (identity + B_R * delta).det() / (identity + V_R * delta).det()
        check(tag + ' full new-metric minimizer', repaired == g)
        check(tag + ' full new-metric cost', repaired_cost == tau)
        check(tag + ' both determinant normalizations', ratio == tau / tau_R)
        if n == 3:
            check(tag + ' fixed reference value', tau_R == sp.Rational(25, 6))
            check(tag + ' fixed actual value', tau == sp.Rational(89, 34))
            check(tag + ' fixed ratio', ratio == sp.Rational(267, 425))
            full = sp.Matrix(
                2 * size - 1,
                size,
                lambda i, j, count=size: 1 if 0 <= i - j < count else 0,
            )
            full_minimum, _, _, _ = minimizer(identity + full.T * full)
            check(
                tag + ' fixed complete minimum', full_minimum == sp.Rational(704, 217)
            )

    n, depth, size = 9785245695, 16, 34
    parity = [x % 2 for x in orbit(n, size)]
    check(
        'depth-16 one exceptional lag',
        [j for j, p in enumerate(parity[:-1]) if p == 0] == [depth],
    )
    selector, shift = sp.diag(*parity), sp.zeros(size)
    for j in range(size - 1):
        shift[j + 1, j] = 1
    d = [sp.Integer(2 * (1 - 2 * p)) for p in parity]
    Q = shift * (
        selector * lower(d) - lower([p * value for p, value in zip(parity, d)])
    )
    check('depth-16 exact rank', Q.rank() == depth)
    special_row = sp.zeros(size)
    special_row[depth + 1, depth] = 1
    check(
        'depth-16 entire diagonal defect',
        d[depth] * shift ** (depth + 1) - special_row * lower(d) == Q,
    )

    check(
        'finite depth-64 source construction',
        finite_pair_source(64) == 1389551251442853499286191874285007536127,
    )
    cases = [
        (9785245695, 16, 1355965180, F(5861508928, 451990579)),
        (28421783759099645432693444557934690303, 64, 85, F(271, 28)),
        (
            finite_pair_source(64),
            64,
            437794687087295339940855570031516,
            F(270852249919740329245645015082272, 20847366051775968656851226613493),
        ),
    ]
    for n, depth, expected_full, expected_minimum in cases:
        tag = f'cube-root source {n}, depth {depth}'
        m, size = depth + 1, 2 * depth + 2
        xs = orbit(n, size)
        check(
            tag + ' exact finite word',
            [x % 2 for x in xs] == [1] * depth + [0] + [1] * depth + [0],
        )
        powers = [ONE, OMEGA, mul(OMEGA, OMEGA)]
        graph = [powers[(2 * x) % 3] for x in xs]
        reference = [powers[(2 * n) % 3]] + [OMEGA] * (size - 1)
        defect = [ZERO] * m + [add(powers[2], neg(OMEGA))]
        check(tag + ' full graph symbols', graph == plus(reference, defect))
        trial = [ONE, neg(ONE)] + [ZERO] * (size - 2)
        rhs = times(defect, trial)[:size]
        direction = []
        for t in range(size):
            subtotal = ZERO
            for j in range(t):
                subtotal = add(subtotal, mul(reference[t - j], direction[j]))
            direction.append(mul(conj(reference[0]), add(rhs[t], neg(subtotal))))
        corrected = plus(trial, [neg(z) for z in direction])
        product = times(graph, corrected)
        check(
            tag + ' normalized direction', direction[0] == ZERO and corrected[0] == ONE
        )
        check(
            tag + ' causal output preservation',
            product[:size] == times(reference, trial)[:size],
        )
        causal = energy(corrected) + energy(product[:size])
        check(
            tag + ' full output-preserving energy',
            energy(corrected) + energy(product) == expected_full,
        )
        trial_product, direction_product = times(graph, trial), times(graph, direction)
        base = energy(trial) + energy(trial_product)
        A_causal = energy(direction) + energy(direction_product[:size])
        b_causal = add(
            inner(direction, trial),
            inner(direction_product[:size], trial_product[:size]),
        )
        check(tag + ' causal forcing', b_causal == (6, 0))
        if n % 3 == 0:
            check(
                tag + ' exponential multiplier norm',
                energy(corrected) == (13 + 3**depth) // 2,
            )
            check(tag + ' exponential causal cost', causal == (21 + 3**depth) // 2)
            check(
                tag + ' causal scalar', F(b_causal[0], A_causal) == F(12, 21 + 3**depth)
            )
            check(tag + ' complete short trial', base == 13)
        else:
            check(
                tag + ' alternate source character',
                n % 3 == 2 and energy(corrected) == 20 and causal == 21 and base == 10,
            )
        A = energy(direction) + energy(direction_product)
        b = add(inner(direction, trial), inner(direction_product, trial_product))
        scalar = (F(b[0], A), F(b[1], A))
        paid = plus(trial, [neg(mul(scalar, value)) for value in direction])
        paid_product = times(graph, paid)
        minimum = F(base) - F(norm(b), A)
        check(tag + ' fixed scalar minimum', minimum == expected_minimum)
        check(
            tag + ' full rational scalar convolution',
            energy(paid) + energy(paid_product) == minimum,
        )
        check(tag + ' complete improvement', 0 < minimum <= base)

    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
