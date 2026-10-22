"""Exact rational substitution, full norms and dyadic denominator controls.

Run from the repository root:
uv run --no-sync python -O wiki/research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/ideal_relation/contracting_substitution/evidence/main.py

The deterministic full check takes a few seconds and writes no files.
It reconstructs ten fixed words of lengths two through seven, using exact
integers and Fractions and the shared Checker. It checks algebraic identities,
full multiplication determinants and finite valuation controls, not a new
cycle exclusion, source verification or an unbounded height inequality.
"""

from __future__ import annotations

from fractions import Fraction
from math import gcd

from tools import Checker, evidence_parser

Vector = tuple[Fraction, ...]


def require(condition: bool, message: str) -> None:
    """Reject a failed obligation even under optimized Python."""
    if not condition:
        raise ValueError(message)


def valuation(value: Fraction | int) -> int:
    """Return the exact normalized 2-adic valuation of a nonzero rational."""
    value = Fraction(value)
    require(value != 0, 'valuation of zero')
    n, d = abs(value.numerator), value.denominator
    return (n & -n).bit_length() - (d & -d).bit_length()


def determinant(matrix: list[list[Fraction]]) -> Fraction:
    """Exact elimination, with no floating-point pivot selection."""
    work = [row[:] for row in matrix]
    result = Fraction(1)
    for i in range(len(work)):
        pivot = next((j for j in range(i, len(work)) if work[j][i]), None)
        if pivot is None:
            return Fraction(0)
        if pivot != i:
            work[i], work[pivot] = work[pivot], work[i]
            result = -result
        result *= work[i][i]
        for j in range(i + 1, len(work)):
            ratio = work[j][i] / work[i][i]
            for k in range(i + 1, len(work)):
                work[j][k] -= ratio * work[i][k]
    return result


class Algebra:
    """The complete power-basis algebra Q[T]/(T^K-2^A)."""

    def __init__(self, length: int, total: int) -> None:
        """Fix the full rank and defining constant of the quotient algebra."""
        self.length = length
        self.constant = 2**total

    def scalar(self, value: Fraction | int) -> Vector:
        """Embed a rational constant in the power basis."""
        return (Fraction(value),) + (Fraction(0),) * (self.length - 1)

    def basis(self, index: int) -> Vector:
        """Return one power-basis vector."""
        return tuple(Fraction(i == index) for i in range(self.length))

    @staticmethod
    def add(left: Vector, right: Vector) -> Vector:
        """Add two canonical representatives coefficientwise."""
        return tuple(a + b for a, b in zip(left, right, strict=True))

    @staticmethod
    def scale(value: Fraction | int, vector: Vector) -> Vector:
        """Multiply a representative by a rational scalar."""
        return tuple(value * coefficient for coefficient in vector)

    def multiply(self, left: Vector, right: Vector) -> Vector:
        """Multiply and reduce by the monic defining relation."""
        result = [Fraction(0)] * self.length
        for i, a in enumerate(left):
            for j, b in enumerate(right):
                result[(i + j) % self.length] += (
                    a * b * (self.constant if i + j >= self.length else 1)
                )
        return tuple(result)

    def power(self, vector: Vector, exponent: int) -> Vector:
        """Take a nonnegative power in the full quotient algebra."""
        result = self.scalar(1)
        for _ in range(exponent):
            result = self.multiply(result, vector)
        return result

    def evaluate(self, coefficients: Vector, argument: Vector) -> Vector:
        """Evaluate the given canonical polynomial by Horner's rule."""
        result = self.scalar(0)
        for coefficient in reversed(coefficients):
            result = self.add(self.multiply(result, argument), self.scalar(coefficient))
        return result

    def norm(self, vector: Vector) -> Fraction:
        """Compute the full multiplication determinant without selecting factors."""
        columns = [self.multiply(vector, self.basis(i)) for i in range(self.length)]
        return determinant(
            [[columns[j][i] for j in range(self.length)] for i in range(self.length)]
        )


def check_word(word: tuple[int, ...], checker: Checker) -> dict:
    """Reconstruct both cuts and check the exact identities at one fixed word."""
    length, total = len(word), sum(word)
    delta = 2**total - 3**length
    rho, prefix = 0, 0
    for i, exponent in enumerate(word):
        rho += 3 ** (length - 1 - i) * 2**prefix
        prefix += exponent
    point = Fraction(rho, delta)
    states = []
    for exponent in word:
        states.append(point)
        point = (3 * point + 1) / 2**exponent
    require(
        point == states[0] and all(valuation(a) == 0 for a in states),
        'exact signed odd cycle',
    )
    algebra = Algebra(length, total)
    add, scale, mul = algebra.add, algebra.scale, algebra.multiply
    eta = algebra.basis(1)
    inverse = scale(Fraction(1, 2**total), algebra.basis(length - 1))
    h = add(algebra.scalar(3), scale(-1, eta))
    h_squared = mul(h, h)
    argument = scale(Fraction(1, 2), add(eta, scale(9, inverse)))
    require(mul(eta, inverse) == algebra.scalar(1), 'localized inverse')
    require(
        add(algebra.scalar(3), scale(-1, argument))
        == scale(Fraction(-1, 2), mul(h_squared, inverse)),
        'quadratic ramification',
    )
    require(algebra.norm(h) == -delta, 'complete conductor norm')
    substitution_error = add(
        algebra.power(argument, length), algebra.scalar(-(2**total))
    )

    betas, ys, ds = [], [], []
    for rotation in (0, 1):
        edges = word[rotation:] + word[:rotation]
        xs = states[rotation:] + states[:rotation]
        beta, gamma = [Fraction(0)] * length, [Fraction(0)] * length
        prefix = 0
        for j, (exponent, state) in enumerate(zip(edges, xs, strict=True)):
            beta[length - 1 - j] = Fraction(2**prefix)
            gamma[length - 1 - j] = -(2**prefix) * state
            prefix += exponent

        # Verify the identity as polynomials before reducing modulo S.
        polynomial = [Fraction(0)] * (length + 1)
        for j, coefficient in enumerate(gamma):
            polynomial[j] += 3 * coefficient
            polynomial[j + 1] -= coefficient
        polynomial[0] += xs[0] * 2**total
        polynomial[length] -= xs[0]
        require(polynomial == [*beta, Fraction(0)], 'ordered cut polynomial identity')

        beta, gamma = tuple(beta), tuple(gamma)
        require(beta == mul(h, gamma), 'original integral-lift quotient identity')
        y = add(mul(gamma, gamma), scale(-1, algebra.evaluate(gamma, argument)))
        d = add(mul(beta, beta), scale(2, mul(eta, algebra.evaluate(beta, argument))))
        require(
            d
            == add(mul(h_squared, y), scale(-2 * xs[0], mul(eta, substitution_error))),
            'exact first substitution error',
        )
        require(
            valuation(algebra.norm(y)) == -(length - 1) * (length + total),
            'unpaired full norm valuation',
        )
        betas.append(beta)
        ys.append(y)
        ds.append(d)

    x = add(scale(states[1], ds[0]), scale(-states[0], ds[1]))
    z = add(scale(states[1], ys[0]), scale(-states[0], ys[1]))
    require(x == mul(h_squared, z), 'paired cancellation across actual cuts')
    nx, nz = algebra.norm(x), algebra.norm(z)
    require(nx == delta**2 * nz, 'full paired norm transfer')

    paired_value = None
    if gcd(length, total) == 1 and states[0] != states[1]:
        polynomial = add(scale(states[1], betas[0]), scale(-states[0], betas[1]))
        values = [
            Fraction(valuation(c)) + (1 - j) * (1 + Fraction(total, length))
            for j, c in enumerate(polynomial)
            if c
        ]
        require(
            len({v % 1 for v in values}) == len(values),
            'distinct fractional valuations',
        )
        minimum = min(values)
        if minimum < 0:
            paired_value = valuation(nx)
            require(paired_value == length * minimum, 'paired exact negative valuation')
            require(
                paired_value
                <= length * valuation(states[1] - states[0])
                - (length - 2) * (length + total),
                'leading coefficient bound',
            )
    integral = all(a.denominator == 1 for a in states)
    if integral:
        for scalar in (nx, nz):
            denominator = scalar.denominator
            require(
                denominator & (denominator - 1) == 0,
                'only dyadic denominators on global integrality',
            )
        require(
            nx.numerator % delta**2 == 0,
            'full original-conductor numerator divisibility',
        )

    wrong = add(
        scale(
            states[1],
            add(
                mul(betas[0], betas[0]),
                scale(-2, mul(eta, algebra.evaluate(betas[0], argument))),
            ),
        ),
        scale(
            -states[0],
            add(
                mul(betas[1], betas[1]),
                scale(-2, mul(eta, algebra.evaluate(betas[1], argument))),
            ),
        ),
    )
    checker.check(
        f'complete polynomial, algebra, norm and valuation identities at word {word}',
        x == mul(h_squared, z)
        and nx == delta**2 * nz
        and valuation(algebra.norm(ys[0])) == -(length - 1) * (length + total),
    )
    return {
        'states': states,
        'delta': delta,
        'rho': rho,
        'integral': integral,
        'unpaired': valuation(algebra.norm(ys[0])),
        'paired': paired_value,
        'x_zero': not any(x),
        'wrong_sign_detected': wrong != mul(h_squared, z),
    }


def main() -> int:
    """Run all ten fixed controls and return the shared harness status."""
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    words = [(2,) * k for k in range(2, 8)] + [
        (1, 2),
        (1, 1, 1, 2, 1, 1, 4),
        (1, 2, 2),
        (1, 1, 1, 2, 1, 4),
    ]
    controls = [check_word(word, checker) for word in words]
    checker.check(
        'all six repeated trivial controls retain their zero paired endpoint',
        len(controls) == 10
        and all(
            r['x_zero'] and r['states'] == [1] * len(words[i])
            for i, r in enumerate(controls[:6])
        ),
    )
    minus, rational = controls[7], controls[8]
    checker.check(
        'the seven-letter negative unit cycle is reconstructed with its sign',
        minus['states'] == [-17, -25, -37, -55, -41, -61, -91]
        and (minus['delta'], minus['rho'], minus['unpaired'], minus['paired'])
        == (-139, 2363, -108, -69),
    )
    checker.check(
        'the positive rational control is not asserted globally integral',
        rational['states'] == [Fraction(23, 5), Fraction(37, 5), Fraction(29, 5)]
        and not rational['integral']
        and (
            rational['delta'],
            rational['rho'],
            rational['unpaired'],
            rational['paired'],
        )
        == (5, 23, -16, -5),
    )
    checker.check(
        'changing the substitution sign breaks both nonzero paired witnesses',
        minus['wrong_sign_detected'] and rational['wrong_sign_detected'],
    )
    checker.check(
        'exact base and growth comparison for the qualified dyadic tail',
        2**15 > 14 + 15 * 16 and 2**15 > 15,
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
