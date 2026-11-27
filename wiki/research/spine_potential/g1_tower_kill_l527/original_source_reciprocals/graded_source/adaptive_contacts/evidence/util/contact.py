"""Exact complete contact kernels and their original polynomial images.

All invariant checks raise on failure and remain active under Python -O.
LLL is used only for integral basis changes, never as a minimum certificate.
"""

from fractions import Fraction
from math import comb, gcd, lcm

from flint import fmpz_mat


def require(condition, message):
    if not condition:
        raise ArithmeticError(message)


def v2(value):
    value = abs(int(value))
    return (value & -value).bit_length() - 1 if value else 10**9


def rows(matrix):
    return [
        [int(matrix[i, j]) for j in range(matrix.ncols())]
        for i in range(matrix.nrows())
    ]


def row_basis(generators):
    return [row for row in rows(fmpz_mat(generators).hnf()) if any(row)]


def odd_saturation(generators):
    basis = row_basis(generators)
    rank = len(basis)
    require(rank == len(basis[0]), 'full rank required for saturation formula')
    exponent = v2(fmpz_mat(basis).det())
    extra = [[2**exponent if i == j else 0 for j in range(rank)] for i in range(rank)]
    return row_basis(basis + extra)


def smith_exponents(generators):
    matrix = fmpz_mat(row_basis(generators)).snf()
    return [v2(matrix[i, i]) for i in range(min(matrix.nrows(), matrix.ncols()))]


def powers(coefficients, order):
    coefficients = list(coefficients[:order]) + [0] * max(0, order - len(coefficients))
    out = [[1] + [0] * (order - 1)]
    for _ in range(4):
        result = [0] * order
        for i, left in enumerate(out[-1]):
            if left:
                for j in range(order - i):
                    result[i + j] += left * coefficients[j]
        out.append(result)
    return out


def kernel(matrix, weights):
    """A saturated integer kernel, certified by a full unimodular graph basis."""
    nvars = len(weights)
    if not matrix:
        return [[int(i == j) for j in range(nvars)] for i in range(nvars)]
    rank = fmpz_mat(matrix).rank()
    scale = 2 ** (max(w.bit_length() for w in weights) + 256)
    graph = fmpz_mat(
        [
            [weights[i] if j == i else 0 for j in range(nvars)]
            + [scale * row[i] for row in matrix]
            for i in range(nvars)
        ]
    )
    reduced, transform = graph.lll(transform=True)
    require(transform * graph == reduced, 'LLL transformation identity')
    require(abs(int(transform.det())) == 1, 'LLL transformation is unimodular')
    answer = []
    for row in rows(reduced):
        if not any(row[nvars:]):
            require(
                all(row[i] % weights[i] == 0 for i in range(nvars)),
                'graph divisibility',
            )
            answer.append([row[i] // weights[i] for i in range(nvars)])
    require(len(answer) == nvars - rank, 'all rational null directions extracted')
    require(
        all(
            sum(x * y for x, y in zip(row, vector)) == 0
            for row in matrix
            for vector in answer
        ),
        'every contact row vanishes',
    )
    # The other transformed rows have independent images. An integral graph
    # vector of zero image therefore uses only the extracted rows.
    return answer


def evaluate(poly, point):
    return sum(coefficient * point**j for j, coefficient in enumerate(poly))


def norm(poly, source):
    return sum(
        abs(coefficient) * abs(source) ** j for j, coefficient in enumerate(poly)
    )


def translate(poly, offset):
    return [
        sum(poly[j] * comb(j, k) * offset ** (j - k) for j in range(k, 5))
        for k in range(5)
    ]


def source(x, order, multiplier=3, sign=1):
    """Complete literal even-block coefficients; a finite replay only."""
    coefficients = [0] * order
    evens = odds = 0
    for _ in range(100000):
        if odds >= order:
            return coefficients
        if x % 2:
            x = (multiplier * x + sign) // 2
            odds += 1
        else:
            require(x != 0, 'nonzero finite orbit state')
            length = 0
            while x % 2 == 0:
                x //= 2
                length += 1
            coefficients[odds] = 2**evens * (2**length - 1)
            evens += length
    raise ArithmeticError('finite replay step limit exhausted')


class Contact:
    """Q0 is reconstructed from every low row; all remaining rows are kept."""

    def __init__(self, coefficients, low_order, order, bands=None, multiplier=3):
        self.low_order = low_order
        self.order = order
        self.multiplier = multiplier
        self.bands = list(bands) if bands is not None else [low_order - 1] * 4
        self.degree = max(low_order - 1, *self.bands)
        self.cols = [(j, i) for j in range(1, 5) for i in range(self.bands[j - 1] + 1)]
        self.powers = powers(coefficients, order)
        self.matrix = [
            [self.powers[j][ell - i] if ell >= i else 0 for j, i in self.cols]
            for ell in range(low_order, order)
        ]
        weights = [2**i * multiplier ** (self.degree - i) for _, i in self.cols]
        self.kernel = kernel(self.matrix, weights)
        self.images = [self.image(vector) for vector in self.kernel]

    def image(self, vector):
        result = [0] * 5
        for coefficient, (j, i) in zip(vector, self.cols):
            result[j] += coefficient * 2**i * self.multiplier ** (self.degree - i)
            for ell in range(i, self.low_order):
                result[0] -= (
                    coefficient
                    * self.powers[j][ell - i]
                    * 2**ell
                    * self.multiplier ** (self.degree - ell)
                )
        return result

    def full_vector(self, vector):
        q0 = [
            -sum(
                value * self.powers[j][ell - i]
                for value, (j, i) in zip(vector, self.cols)
                if i <= ell
            )
            for ell in range(self.low_order)
        ]
        return q0 + list(vector)

    def odd_lift(self, poly):
        """Return m, integral contact v with image(v)=m*poly, m odd."""
        image_matrix = fmpz_mat(self.images)
        hermite, transform = image_matrix.hnf(transform=True)
        require(transform * image_matrix == hermite, 'HNF transformation identity')
        require(abs(int(transform.det())) == 1, 'HNF transformation is unimodular')
        indices = [i for i, row in enumerate(rows(hermite)) if any(row)]
        require(len(indices) == 5, 'odd lift uses full-rank image')
        basis = fmpz_mat([[hermite[i, j] for j in range(5)] for i in indices])
        coordinates = fmpz_mat([poly]) * basis.inv()
        denominator = lcm(*(int(coordinates[0, j].denominator) for j in range(5)))
        require(denominator % 2 == 1, 'clearing denominator is odd')
        combination = [int(coordinates[0, j] * denominator) for j in range(5)]
        coefficients = [
            sum(combination[j] * int(transform[indices[j], i]) for j in range(5))
            for i in range(len(self.kernel))
        ]
        vector = [
            sum(coefficients[i] * self.kernel[i][j] for i in range(len(self.kernel)))
            for j in range(len(self.cols))
        ]
        require(
            self.image(vector) == [denominator * value for value in poly],
            'whole original image of odd lift',
        )
        require(
            all(sum(x * y for x, y in zip(row, vector)) == 0 for row in self.matrix),
            'all lifted contact rows',
        )
        content = gcd(*poly)
        require(
            gcd(*self.image(vector)) == denominator * content,
            'all five coefficient gcds',
        )
        return denominator, vector


def schur_replay(coefficients, bands, order):
    """Fraction-free reset-block elimination, with its original metric pulled back."""
    pp = powers(coefficients, order)
    cols = [(j, i) for j in range(5) for i in range(bands[j] + 1)]
    mm = [[pp[j][ell - i] if ell >= i else 0 for j, i in cols] for ell in range(order)]
    pos = {col: i for i, col in enumerate(cols)}
    first = next(i for i, value in enumerate(coefficients) if value)
    pivots = [(i, pos[0, i]) for i in range(bands[0] + 1)]
    pivots += [
        (i + first, pos[1, i])
        for i in range(bands[0] + 1, bands[1] + 1)
        if i + first < order
    ]
    pr, pc = [i for i, _ in pivots], [j for _, j in pivots]
    rr = [i for i in range(order) if i not in pr]
    cc = [j for j in range(len(cols)) if j not in pc]
    aa = fmpz_mat([[mm[i][j] for j in pc] for i in pr])
    bb = fmpz_mat([[mm[i][j] for j in cc] for i in pr])
    ee = fmpz_mat([[mm[i][j] for j in pc] for i in rr])
    ff = fmpz_mat([[mm[i][j] for j in cc] for i in rr])
    determinant = int(aa.det())
    require(determinant != 0, 'nonzero reset pivot determinant')
    adjq = aa.inv() * determinant
    require(
        all(
            adjq[i, j].denominator == 1
            for i in range(aa.nrows())
            for j in range(aa.ncols())
        ),
        'integral adjugate',
    )
    adj = fmpz_mat(
        [[int(adjq[i, j]) for j in range(aa.ncols())] for i in range(aa.nrows())]
    )
    schur = ff * determinant - ee * adj * bb
    degree = max(bands)
    weights = [2**i * 3 ** (degree - i) for _, i in cols]
    original_kernel = kernel(mm, weights)
    # This checks the exact bijection on every basis row in both directions.
    # The integrality constraint is adj(A) B u in det(A) Z^r; it is retained.
    for vector in original_kernel:
        kept = fmpz_mat([[vector[j]] for j in cc])
        require(
            all(value == 0 for row in rows(schur * kept) for value in row),
            'Schur row on original kernel',
        )
        numerator = -adj * bb * kept
        require(
            all(int(numerator[i, 0]) % determinant == 0 for i in range(len(pc))),
            'integer Schur lift',
        )
        lifted = [0] * len(cols)
        for j in cc:
            lifted[j] = vector[j]
        for i, j in enumerate(pc):
            lifted[j] = int(numerator[i, 0]) // determinant
        require(lifted == vector, 'all original coefficients reconstructed')
        require(
            sum(abs(x) * w for x, w in zip(lifted, weights))
            == sum(abs(x) * w for x, w in zip(vector, weights)),
            'original weighted norm retained',
        )
    return determinant, len(original_kernel)


def rational(value):
    return Fraction(int(value.numerator), int(value.denominator))
