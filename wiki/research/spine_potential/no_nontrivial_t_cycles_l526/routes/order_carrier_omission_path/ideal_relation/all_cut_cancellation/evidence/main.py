"""Exact all-cut cancellation, primitive coefficients and full norm controls.

Run from the repository root:
uv run --no-sync python -O wiki/research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/ideal_relation/all_cut_cancellation/evidence/main.py

The full deterministic check takes a few seconds and writes no files.
It uses exact integers, Fractions and the shared Checker on thirteen fixed
words of lengths two through twelve. It reconstructs the ordered cycles,
polynomial identities, primitive full-rank kernel, common-factor rank repair,
dyadic content, complete multiplication norms and global-integrality transfer.
It does not test an unbounded cycle exclusion or an analytic size estimate.
"""

from __future__ import annotations

from fractions import Fraction
from math import gcd, lcm

from tools import Checker, evidence_parser

Vector = tuple[Fraction, ...]
Polynomial = list[Fraction]


def require(condition: bool, message: str) -> None:
    """Keep all mandatory obligations active under optimized Python."""
    if not condition:
        raise ValueError(message)


def valuation(value: Fraction | int) -> int:
    """Return the exact normalized dyadic valuation of a nonzero rational."""
    value = Fraction(value)
    require(value != 0, 'nonzero valuation argument')
    numerator, denominator = abs(value.numerator), value.denominator
    return (numerator & -numerator).bit_length() - (
        denominator & -denominator
    ).bit_length()


def determinant(matrix: list[list[Fraction]]) -> Fraction:
    """Evaluate a square determinant by rational elimination."""
    work = [list(map(Fraction, row)) for row in matrix]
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


def kernel(matrix: list[list[Fraction]]) -> tuple[int, list[list[int]]]:
    """Find primitive rational basis vectors, without a lattice-basis claim."""
    work = [list(map(Fraction, row)) for row in matrix]
    rows, columns = len(work), len(work[0])
    pivots = []
    for j in range(columns):
        i = len(pivots)
        pivot = next((p for p in range(i, rows) if work[p][j]), None)
        if pivot is None:
            continue
        work[i], work[pivot] = work[pivot], work[i]
        divisor = work[i][j]
        work[i] = [entry / divisor for entry in work[i]]
        for p in range(rows):
            if p != i:
                factor = work[p][j]
                work[p] = [
                    x - factor * y for x, y in zip(work[p], work[i], strict=True)
                ]
        pivots.append(j)
        if len(pivots) == rows:
            break
    basis = []
    for free in range(columns):
        if free in pivots:
            continue
        vector = [Fraction(0)] * columns
        vector[free] = Fraction(1)
        for i, j in enumerate(pivots):
            vector[j] = -work[i][free]
        denominator = lcm(*(entry.denominator for entry in vector))
        integers = [int(entry * denominator) for entry in vector]
        common = gcd(*integers)
        integers = [entry // common for entry in integers]
        if next(entry for entry in integers if entry) < 0:
            integers = [-entry for entry in integers]
        require(
            all(
                sum(x * y for x, y in zip(row, integers, strict=True)) == 0
                for row in matrix
            ),
            'exact null vector',
        )
        basis.append(integers)
    return len(pivots), basis


def trim(polynomial: Polynomial) -> Polynomial:
    """Remove trailing zero coefficients from an ascending polynomial."""
    result = list(map(Fraction, polynomial))
    while result and not result[-1]:
        result.pop()
    return result


def divide(
    numerator: Polynomial, denominator: Polynomial
) -> tuple[Polynomial, Polynomial]:
    """Perform exact rational polynomial division."""
    work, divisor = trim(numerator), trim(denominator)
    require(bool(divisor), 'nonzero polynomial divisor')
    quotient = [Fraction(0)] * max(0, len(work) - len(divisor) + 1)
    while len(work) >= len(divisor):
        shift = len(work) - len(divisor)
        factor = work[-1] / divisor[-1]
        quotient[shift] = factor
        for j, entry in enumerate(divisor):
            work[j + shift] -= factor * entry
        work = trim(work)
    return trim(quotient), work


def polynomial_gcd(left: Polynomial, right: Polynomial) -> Polynomial:
    """Compute the monic rational gcd independently of matrix rank."""
    left, right = trim(left), trim(right)
    while right:
        left, right = right, divide(left, right)[1]
    return [entry / left[-1] for entry in left]


class Algebra:
    """The entire rational algebra with relation T^length = 2^exponent."""

    def __init__(self, length: int, exponent: int) -> None:
        """Fix the complete rank and monic defining relation."""
        self.length = length
        self.constant = 2**exponent

    def scalar(self, value: Fraction | int) -> Vector:
        """Embed a rational scalar."""
        return (Fraction(value),) + (Fraction(0),) * (self.length - 1)

    def basis(self, index: int) -> Vector:
        """Return one power-basis vector."""
        return tuple(Fraction(i == index) for i in range(self.length))

    @staticmethod
    def add(left: Vector, right: Vector) -> Vector:
        """Add two representatives."""
        return tuple(x + y for x, y in zip(left, right, strict=True))

    @staticmethod
    def scale(value: Fraction | int, vector: Vector) -> Vector:
        """Scale one representative."""
        return tuple(value * entry for entry in vector)

    def multiply(self, left: Vector, right: Vector) -> Vector:
        """Multiply and reduce by the full monic relation."""
        result = [Fraction(0)] * self.length
        for i, x in enumerate(left):
            for j, y in enumerate(right):
                result[(i + j) % self.length] += (
                    x * y * (self.constant if i + j >= self.length else 1)
                )
        return tuple(result)

    def power(self, vector: Vector, exponent: int) -> Vector:
        """Take a nonnegative algebra power."""
        result = self.scalar(1)
        for _ in range(exponent):
            result = self.multiply(result, vector)
        return result

    def columns(self, vector: Vector) -> list[Vector]:
        """Return the full multiplication matrix by columns."""
        return [self.multiply(vector, self.basis(i)) for i in range(self.length)]

    def norm(self, vector: Vector) -> Fraction:
        """Take the full multiplication determinant, retaining zero factors."""
        columns = self.columns(vector)
        return determinant(
            [[columns[j][i] for j in range(self.length)] for i in range(self.length)]
        )


def maximal_minors(matrix: list[list[Fraction]]) -> list[int]:
    """Return signed maximal minors of an n by n+1 integer matrix."""
    length = len(matrix)
    require(len(matrix[0]) == length + 1, 'one-dimensional kernel dimensions')
    values = []
    for omitted in range(length + 1):
        value = (-1) ** omitted * determinant(
            [[entry for j, entry in enumerate(row) if j != omitted] for row in matrix]
        )
        require(value.denominator == 1, 'integer maximal minor')
        values.append(int(value))
    return values


def repair(
    word: tuple[int, ...],
    cuts: list[Vector],
    gammas: list[Vector],
    factor: Polynomial,
    scale_power: int = 0,
) -> dict:
    """Construct the all-rank scalar, its charged scale and full norm."""
    length, total = len(word), sum(word)
    degree = len(factor) - 1
    quotients = []
    for cut in cuts:
        quotient, remainder = divide(list(cut), factor)
        require(not remainder, 'common factor of every cut')
        quotients.append(quotient)
    dimension = length - degree
    if dimension == 1:
        require(len(set(word)) == 1, 'rank one requires a constant word')
        return {'constant': True}
    matrix = [
        [quotients[i][j] for i in range(length)]
        + [Fraction(3 if j == 0 else -1 if j == 1 else 0)]
        for j in range(dimension)
    ]
    rank, basis = kernel(matrix)
    require(rank == dimension, 'complete quotient-cut span')
    vector = next(vector for vector in basis if vector[-1])
    lam, c = (
        [entry * 2**scale_power for entry in vector[:-1]],
        (vector[-1] * 2**scale_power),
    )
    algebra = Algebra(length, total)
    add, mul, scale = algebra.add, algebra.multiply, algebra.scale
    eta = algebra.basis(1)
    h = add(algebra.scalar(3), scale(-1, eta))
    h2, two_eta = mul(h, h), scale(2, eta)
    numerator = add(mul(eta, eta), algebra.scalar(9))
    q_factor = algebra.scalar(0)
    for j, coefficient in enumerate(factor):
        q_factor = add(
            q_factor,
            scale(
                coefficient,
                mul(algebra.power(numerator, j), algebra.power(two_eta, degree - j)),
            ),
        )
    norm_q = algebra.norm(q_factor)
    require(
        norm_q.denominator == 1 and norm_q != 0 and valuation(norm_q) == 0,
        'complete common-factor substitute has nonzero odd norm',
    )
    value = valuation(c)
    threshold = value - degree * (1 + Fraction(total, length)) - 2 * (length - 1)
    extra = max(0, threshold.numerator // threshold.denominator + 1)
    quadratic_b, quadratic_g = algebra.scalar(0), algebra.scalar(0)
    for i in range(length):
        quadratic_b = add(quadratic_b, scale(lam[i], mul(cuts[i], cuts[i])))
        quadratic_g = add(quadratic_g, scale(lam[i], mul(gammas[i], gammas[i])))
    multiplier = scale(2**extra, algebra.power(two_eta, degree))
    x = add(mul(multiplier, quadratic_b), scale(c, mul(h2, q_factor)))
    z = add(mul(multiplier, quadratic_g), scale(c, q_factor))
    delta = 2**total - 3**length
    nx, nz = algebra.norm(x), algebra.norm(z)
    require(x == mul(h2, z) and nx == delta**2 * nz, 'all-rank norm transfer')
    require(nx.denominator == 1 and nx != 0, 'nonzero full integer norm')
    require(valuation(nx) == length * value, 'exact charged valuation')
    odd = nx / 2 ** (length * value)
    baseline = Fraction(abs(c), 2**value) ** length * abs(norm_q)
    require(odd.denominator == 1 and baseline >= 1, 'separated-majorant baseline')
    return {
        'constant': False,
        'lambda': lam,
        'c': c,
        'degree': degree,
        'extra': extra,
        'norm': nx,
        'quotient_norm': nz,
        'odd': odd,
        'norm_q': norm_q,
    }


def check_word(word: tuple[int, ...], checker: Checker) -> dict:
    """Reconstruct one fixed word and every applicable degree-one identity."""
    length, total = len(word), sum(word)
    delta = 2**total - 3**length
    cuts = []
    for i in range(length):
        coefficients, prefix = [Fraction(0)] * length, 0
        for j in range(length):
            coefficients[length - 1 - j] = Fraction(2**prefix)
            prefix += word[(i + j) % length]
        cuts.append(tuple(coefficients))
    states = [sum(entry * 3**j for j, entry in enumerate(cut)) / delta for cut in cuts]
    require(
        all(
            2 ** word[i] * states[(i + 1) % length] == 3 * states[i] + 1
            and valuation(states[i]) == 0
            for i in range(length)
        ),
        'all signed rational unit rows including closure',
    )
    integral = all(state.denominator == 1 for state in states)
    algebra, normalized = Algebra(length, total), Algebra(length, total - length)
    add, scale, mul = algebra.add, algebra.scale, algebra.multiply
    h = add(algebra.scalar(3), scale(-1, algebra.basis(1)))
    h2 = mul(h, h)
    nh = normalized.add(normalized.scalar(3), normalized.scale(-2, normalized.basis(1)))
    nh2 = normalized.multiply(nh, nh)
    require(algebra.norm(h) == normalized.norm(nh) == -delta, 'full conductor norm')
    gammas = [
        tuple(
            -cuts[i][j] * states[(i + length - 1 - j) % length] for j in range(length)
        )
        for i in range(length)
    ]
    for i in range(length):
        polynomial = [Fraction(0)] * (length + 1)
        for j, coefficient in enumerate(gammas[i]):
            polynomial[j] += 3 * coefficient
            polynomial[j + 1] -= coefficient
        polynomial[0] += states[i] * 2**total
        polynomial[length] -= states[i]
        require(polynomial == [*cuts[i], 0], 'full polynomial cut identity')
        require(cuts[i] == mul(h, gammas[i]), 'quotient identity')
    matrix = [[cuts[i][j] for i in range(length)] for j in range(length)]
    augmented = [
        [*row, Fraction(3 if j == 0 else -1 if j == 1 else 0)]
        for j, row in enumerate(matrix)
    ]
    cut_rank, _ = kernel(matrix)
    _, basis = kernel(augmented)
    factor = polynomial_gcd(
        list(cuts[0]),
        [Fraction(-(2**total))] + [Fraction(0)] * (length - 1) + [Fraction(1)],
    )
    require(
        len(factor) - 1 == length - cut_rank
        and all(entry.denominator == 1 for entry in factor),
        'independent common-factor rank calculation',
    )
    if cut_rank == length:
        require(len(basis) == 1, 'one primitive integer direction on full rank')
        minors = maximal_minors(augmented)
        common = gcd(*minors)
        generator = [entry // common for entry in minors]
        require(
            generator in (basis[0], [-entry for entry in basis[0]]),
            'primitive generator independently recovered from all maximal minors',
        )
    nc = [
        tuple(entry * Fraction(2**j, 2 ** (length - 1)) for j, entry in enumerate(cut))
        for cut in cuts
    ]
    ng = [
        tuple(
            entry * Fraction(2**j, 2 ** (length - 1)) for j, entry in enumerate(gamma)
        )
        for gamma in gammas
    ]
    if integral:
        require(
            all(entry.denominator == 1 for row in ng for entry in row), 'global lift'
        )
    for i in range(length):
        require(
            nc[i] == normalized.multiply(nh, ng[i]), 'integral-order matrix product'
        )
    records = []
    for vector in basis:
        lam, c = vector[:-1], vector[-1]
        require(c % 2 ** (total - max(word)) == 0, 'constant coefficient content')
        cp = c // 2 ** (length - 1)
        require(
            sum(lam[i] * states[i] for i in range(length)) == 0, 'state annihilation'
        )
        require(
            all(
                sum(lam[i] * gammas[i][j] for i in range(length))
                == (-c if j == 0 else 0)
                for j in range(length)
            ),
            'exact constant quotient cancellation',
        )
        x, z = scale(c, h2), algebra.scalar(c)
        xx, zz = normalized.scale(cp, nh2), normalized.scalar(cp)
        for i in range(length):
            x = add(x, scale(lam[i], mul(cuts[i], cuts[i])))
            z = add(z, scale(lam[i], mul(gammas[i], gammas[i])))
            xx = normalized.add(
                xx,
                normalized.scale(
                    2 ** (length - 1) * lam[i], normalized.multiply(nc[i], nc[i])
                ),
            )
            zz = normalized.add(
                zz,
                normalized.scale(
                    2 ** (length - 1) * lam[i], normalized.multiply(ng[i], ng[i])
                ),
            )
        nx, nz, nnx = algebra.norm(x), algebra.norm(z), normalized.norm(xx)
        require(
            x == mul(h2, z)
            and xx == normalized.multiply(nh2, zz)
            and nx == delta**2 * nz
            and nnx == delta**2 * normalized.norm(zz),
            'raw and normalized complete norm factorizations',
        )
        require(
            nnx.denominator == 1 and nx == 2 ** (length * (length - 1)) * nnx,
            'universal quadratic dyadic content',
        )
        if cut_rank < length:
            require(c == 0 and nx == 0, 'every degree-one rank-loss norm vanishes')
        odd = nx / 2 ** valuation(nx) if nx else Fraction(0)
        if nx and length >= 5 and total < 2 * length:
            require(abs(nx) > delta**2, 'raw comparison fails throughout its corridor')
        if integral and nx:
            require(
                nz.denominator == 1
                and odd.denominator == 1
                and int(odd) % delta**2 == 0,
                'global conductor divisibility survives complete dyadic stripping',
            )
        records.append(
            {'lambda': lam, 'c': c, 'norm': nx, 'odd': odd, 'zero': not any(x)}
        )
    if integral and cut_rank == length:
        normalized_matrix = [
            [nc[i][j] for i in range(length)] + [nh[j]] for j in range(length)
        ]
        quotient_matrix = [
            [ng[i][j] for i in range(length)] + [Fraction(j == 0)]
            for j in range(length)
        ]
        nminors, gminors = (
            maximal_minors(normalized_matrix),
            maximal_minors(quotient_matrix),
        )
        require(
            nminors == [-delta * entry for entry in gminors],
            'global integrality supplies the exact common-minor factor',
        )
        require(
            abs(records[0]['c'] // 2 ** (length - 1))
            == abs(gminors[-1]) // gcd(*gminors),
            'charged primitive constant in the integral lift',
        )
    repaired = repair(word, cuts, gammas, factor)
    if integral and not repaired['constant']:
        require(
            repaired['quotient_norm'].denominator == 1
            and int(repaired['odd']) % delta**2 == 0,
            'all-rank normalized scalar retains the whole conductor on q=1',
        )
    checker.check(
        f'ordered cuts, primitive kernel, rank, normalization and full norms at {word}',
        len(records) == len(basis) and cut_rank == length - len(factor) + 1,
    )
    return {
        'states': states,
        'delta': delta,
        'integral': integral,
        'rank': cut_rank,
        'factor': factor,
        'records': records,
        'repair': repaired,
        'scaled_repair': repair(word, cuts, gammas, factor, 2 * length)
        if word == (1, 2)
        else None,
    }


def main() -> int:
    """Run the complete fixed-word suite and the named domain controls."""
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    words = [
        (2, 2),
        (2, 2, 2),
        (1, 2),
        (1, 2, 2),
        (1, 1, 1, 2, 1, 1, 4),
        (1, 1, 1, 3, 1, 3),
        (1, 1, 2, 2),
        (1, 3, 5),
        (2, 3, 2, 1),
        (1, 2, 2, 2, 2),
        (1, 2, 1, 2, 2),
        (1, 2, 1, 2, 2, 1, 2, 1),
        (1, 2, 2) * 2 + (2, 1, 2) * 2,
    ]
    results = [check_word(word, checker) for word in words]
    minus, rational, large_minus, rank_loss, corridor = (
        results[2],
        results[3],
        results[4],
        results[8],
        results[12],
    )
    checker.check(
        'repeated trivial cycles retain zero degree-one output and rank-one boundary',
        all(
            result['states'] == [1] * len(words[i])
            and result['repair']['constant']
            and all(record['zero'] for record in result['records'])
            for i, result in enumerate(results[:2])
        ),
    )
    checker.check(
        'attained negative unit cycle and normalized scalar are exact',
        minus['states'] == [-5, -7]
        and minus['records'][0]['lambda'] == [7, -5]
        and minus['records'][0]['c'] == 2
        and minus['records'][0]['odd'] == -1151,
    )
    checker.check(
        'dropping q=1 loses Delta-squared divisibility after legal dyadic stripping',
        rational['states'] == [Fraction(23, 5), Fraction(37, 5), Fraction(29, 5)]
        and rational['records'][0]['odd'] == 85439
        and 85439 % rational['delta'] ** 2 != 0
        and not rational['integral'],
    )
    checker.check(
        'the seven-state unit-forcing control keeps its negative domain',
        large_minus['states'] == [-17, -25, -37, -55, -41, -61, -91]
        and abs(large_minus['records'][0]['odd']) / large_minus['delta'] ** 2
        == 589881969794819058513511041967200489155,
    )
    checker.check(
        'a nonzero degree-one element can have zero full norm',
        rank_loss['factor'] == [4, 1]
        and rank_loss['rank'] == 3
        and rank_loss['records'][0]['norm'] == 0
        and not rank_loss['records'][0]['zero']
        and rank_loss['repair']['norm'] != 0,
    )
    word = words[12]
    primitive = all(
        word != word[:period] * (len(word) // period)
        for period in range(1, len(word))
        if len(word) % period == 0
    )
    checker.check(
        'primitive positive corridor rank loss and its complete repair are reconstructed',
        primitive
        and len(word) < sum(word) < 2 * len(word)
        and corridor['delta'] == 517135
        and corridor['factor'] == [32, 0, 0, 1]
        and corridor['rank'] == 9
        and not corridor['integral']
        and all(record['norm'] == 0 for record in corridor['records'])
        and corridor['repair']['norm'] != 0,
    )
    scaled = minus['scaled_repair']
    checker.check(
        'the positive extra-scale branch pays its cost and keeps exact nonvanishing',
        scaled is not None and scaled['extra'] > 0 and scaled['norm'] != 0,
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
