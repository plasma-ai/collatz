"""Complete integer contact images and exact finite minimum certificates.

HNF extracts the saturated coefficient kernel. LLL only changes that kernel's
integer basis; all transformations and reconstructed contact rows are checked.
No LLL output supplies a minimum claim. Every check remains active under -O.
"""

from fractions import Fraction
from itertools import combinations
from math import comb, gcd, lcm

from flint import fmpz_mat


def require(condition, message):
    if not condition:
        raise ArithmeticError(message)


def valuation(value, prime=2):
    value = abs(int(value))
    if not value:
        return 10**9
    power = 0
    while value % prime == 0:
        value //= prime
        power += 1
    return power


def odd(value):
    require(value != 0, 'nonzero content')
    return abs(value) // 2 ** valuation(value)


def rows(matrix):
    return [
        [int(matrix[i, j]) for j in range(matrix.ncols())]
        for i in range(matrix.nrows())
    ]


def basis(generators):
    require(bool(generators), 'nonempty row presentation')
    return [row for row in rows(fmpz_mat(generators).hnf()) if any(row)]


def kernel(matrix, reduce=False):
    """The full integral kernel, including its unimodular certificate."""
    require(bool(matrix), 'kernel has declared dimensions')
    transpose = fmpz_mat(matrix).transpose()
    reduced, change = transpose.hnf(transform=True)
    require(change * transpose == reduced, 'HNF transformation')
    require(abs(int(change.det())) == 1, 'unimodular HNF transformation')
    answer = [rows(change)[i] for i, row in enumerate(rows(reduced)) if not any(row)]
    require(len(answer) == transpose.nrows() - transpose.rank(), 'full nullity')
    if reduce and answer:
        original = fmpz_mat(answer)
        reduced, change = original.lll(transform=True)
        require(change * original == reduced, 'LLL basis transformation')
        require(abs(int(change.det())) == 1, 'unimodular LLL transformation')
        answer = rows(reduced)
    require(
        all(
            sum(x * y for x, y in zip(row, vector)) == 0
            for row in matrix
            for vector in answer
        ),
        'every kernel equation',
    )
    return answer


def coordinates(vector, row_basis):
    rank = len(row_basis)
    for indices in combinations(range(len(vector)), rank):
        square = fmpz_mat([[row[i] for i in indices] for row in row_basis])
        if square.det():
            result = fmpz_mat([[vector[i] for i in indices]]) * square.inv()
            require(result * fmpz_mat(row_basis) == fmpz_mat([vector]), 'row span')
            return [
                Fraction(int(result[0, i].numerator), int(result[0, i].denominator))
                for i in range(rank)
            ]
    raise ArithmeticError('dependent row basis')


def odd_saturation(generators):
    original = basis(generators)
    rank, dimension = len(original), len(original[0])
    if rank == dimension:
        exponent = valuation(fmpz_mat(original).det())
        return basis(
            original
            + [[2**exponent if i == j else 0 for j in range(rank)] for i in range(rank)]
        )
    # Take the full integral lattice in the rational row space first.
    perpendicular = kernel(original)
    span = basis(kernel(perpendicular))
    require(len(span) == rank, 'saturated rational span dimension')
    integer_coordinates = []
    for row in original:
        coeff = coordinates(row, span)
        require(all(x.denominator == 1 for x in coeff), 'integral span coordinates')
        integer_coordinates.append([int(x) for x in coeff])
    saturated = odd_saturation(integer_coordinates)
    return basis(
        [
            [sum(row[i] * span[i][j] for i in range(rank)) for j in range(dimension)]
            for row in saturated
        ]
    )


def evaluate(poly, point):
    return sum(coefficient * point**j for j, coefficient in enumerate(poly))


def norm(poly, point):
    return sum(abs(coefficient) * abs(point) ** j for j, coefficient in enumerate(poly))


def source(state, order, multiplier=3):
    coefficients = [0] * order
    evens = odds = 0
    for _ in range(100000):
        if odds >= order:
            return coefficients
        if state % 2:
            state = (multiplier * state + 1) // 2
            odds += 1
        else:
            require(state != 0, 'nonzero orbit state')
            length = 0
            while state % 2 == 0:
                state //= 2
                length += 1
            coefficients[odds] = 2**evens * (2**length - 1)
            evens += length
    raise ArithmeticError('literal source iteration limit exhausted')


def prefix(state, multiplier, length):
    original = (multiplier - 2) * state + 1
    odds = evens = 0
    polynomial = {}
    for _ in range(length):
        if state % 2:
            state = (multiplier * state + 1) // 2
            odds += 1
        else:
            state //= 2
            polynomial[odds] = polynomial.get(odds, 0) + 2**evens
            evens += 1
    cleared = sum(
        value * 2**j * multiplier ** (odds - j) for j, value in polynomial.items()
    )
    tail = (multiplier - 2) * state + 1
    require(
        multiplier**odds * original + cleared == 2**length * tail,
        'complete prefix source identity',
    )
    return state, original, tail, odds, evens, cleared


def pull(poly, multiplier, length, odds, cleared):
    degree = len(poly) - 1
    return [
        sum(
            poly[j]
            * comb(j, i)
            * 2 ** ((degree - j) * length)
            * cleared ** (j - i)
            * multiplier ** (i * odds)
            for j in range(i, degree + 1)
        )
        for i in range(degree + 1)
    ]


def powers(coefficients, order):
    coefficients = list(coefficients[:order]) + [0] * max(0, order - len(coefficients))
    result = [[1] + [0] * (order - 1)]
    for _ in range(4):
        product = [0] * order
        for i, left in enumerate(result[-1]):
            if left:
                for j in range(order - i):
                    product[i + j] += left * coefficients[j]
        result.append(product)
    return result


class Contact:
    """All five bands, every row, the entire image, and integral contact lifts."""

    def __init__(self, coefficients, bands, order, multiplier=3, reduce=True):
        self.bands, self.order, self.multiplier = list(bands), order, multiplier
        self.degree = max(bands)
        self.columns = [(j, i) for j in range(5) for i in range(bands[j] + 1)]
        series = powers(coefficients, order)
        self.matrix = [
            [series[j][ell - i] if ell >= i else 0 for j, i in self.columns]
            for ell in range(order)
        ]
        low = bands[0] + 1
        require(0 < low < order, 'Q0 unit-pivot elimination range')
        rest = kernel([row[low:] for row in self.matrix[low:]], reduce=reduce)
        self.kernel = [
            [
                -sum(x * y for x, y in zip(row[low:], vector))
                for row in self.matrix[:low]
            ]
            + vector
            for vector in rest
        ]
        require(
            len(self.kernel) == len(self.columns) - fmpz_mat(self.matrix).rank(),
            'full contact kernel dimension',
        )
        raw = [self.image(vector) for vector in self.kernel]
        reduced, change = fmpz_mat(raw).hnf(transform=True)
        require(change * fmpz_mat(raw) == reduced, 'image HNF transformation')
        require(abs(int(change.det())) == 1, 'unimodular image transformation')
        indices = [i for i, row in enumerate(rows(reduced)) if any(row)]
        self.basis = [rows(reduced)[i] for i in indices]
        self.lifts = [
            [
                sum(
                    int(change[i, j]) * self.kernel[j][a]
                    for j in range(len(self.kernel))
                )
                for a in range(len(self.columns))
            ]
            for i in indices
        ]
        for image, lift in zip(self.basis, self.lifts):
            self.check_lift(image, lift)

    def image(self, vector):
        result = [0] * 5
        for value, (j, i) in zip(vector, self.columns):
            result[j] += (-1) ** j * value * 2**i * self.multiplier ** (self.degree - i)
        return result

    def check_lift(self, image, vector):
        require(self.image(vector) == image, 'all original polynomial coefficients')
        require(
            all(sum(x * y for x, y in zip(row, vector)) == 0 for row in self.matrix),
            'all contact rows',
        )

    def lift(self, image):
        coeff = coordinates(image, self.basis)
        denominator = lcm(*(x.denominator for x in coeff))
        require(denominator % 2 == 1, 'only odd clearing allowed')
        integral = [int(x * denominator) for x in coeff]
        vector = [
            sum(integral[i] * self.lifts[i][j] for i in range(len(integral)))
            for j in range(len(self.columns))
        ]
        self.check_lift([denominator * x for x in image], vector)
        return denominator, vector


def root_power(source_value, exponent):
    return [
        comb(exponent, j) * (-source_value) ** (exponent - j) if j <= exponent else 0
        for j in range(5)
    ]


def conductor(row_basis, point):
    value_gcd = gcd(*(evaluate(row, point) for row in row_basis))
    require(value_gcd != 0, 'image has actual nonroot value')
    return valuation(value_gcd), value_gcd


def scalar_descriptor(row_basis, point):
    saturated = odd_saturation(row_basis)
    value_gcd = gcd(*(evaluate(row, point) for row in saturated))
    if not value_gcd:
        return None, False
    exponent = valuation(value_gcd)
    model = [[2**exponent, 0, 0, 0, 0]] + [root_power(point, j) for j in range(1, 5)]
    return exponent, saturated == basis(model)


def selected(row_basis, prime, height):
    rank = len(row_basis)
    matrix = [
        [row_basis[i][j] for i in range(rank)]
        + [-(prime**height) if i == j else 0 for i in range(5)]
        for j in range(5)
    ]
    integral = kernel(matrix)
    require(len(integral) == rank, 'selected coefficient rank')
    coeff = [row[:rank] for row in integral]
    result = [row[rank:] for row in integral]
    require(
        all(
            sum(c[i] * row_basis[i][j] for i in range(rank))
            == prime**height * result[a][j]
            for a, c in enumerate(coeff)
            for j in range(5)
        ),
        'complete coefficient-jet selection',
    )
    return result, coeff


def minimum(row_basis, point, bound, positive_conductor=None):
    """Exhaust the entire norm ball via its exact low-degree intersection."""
    require(point > 1 and bound > 0, 'positive norm parameters')
    degree = 1 if point**2 > bound else 2
    require(
        point ** (degree + 1) > bound, 'higher degrees exceed the entire norm bound'
    )
    matrix = [[row[j] for row in row_basis] for j in range(degree + 1, 5)]
    coeff = kernel(matrix)
    intersection = [
        [sum(c[i] * row_basis[i][j] for i in range(len(row_basis))) for j in range(5)]
        for c in coeff
    ]
    require(
        all(not any(row[degree + 1 :]) for row in intersection),
        'low-degree intersection',
    )
    reversed_basis = basis([row[: degree + 1][::-1] for row in intersection])
    pivots = {
        next(i for i, value in enumerate(row) if value): j
        for j, row in enumerate(reversed_basis)
    }
    require(len(pivots) == len(reversed_basis), 'distinct triangular pivots')
    hits = []
    tested = 0

    def visit(index, values, parameters, room):
        nonlocal tested
        power = degree - index
        offset = sum(
            parameters[j] * reversed_basis[j][index] for j in range(len(parameters))
        )
        limit = room // point**power
        if index in pivots:
            row = pivots[index]
            require(row == len(parameters), 'triangular enumeration order')
            step = reversed_basis[row][index]
            require(step > 0, 'positive HNF pivot')
            lower = (-limit - offset + step - 1) // step
            upper = (limit - offset) // step
        else:
            if abs(offset) > limit:
                return
            lower = upper = step = 0
        require(upper - lower < 1000000, 'finite enumeration cap')
        for parameter in range(lower, upper + 1):
            coefficient = offset + step * parameter
            next_values = values + [coefficient]
            next_parameters = parameters + [parameter] if step else parameters
            remainder = room - abs(coefficient) * point**power
            if power:
                visit(index + 1, next_values, next_parameters, remainder)
            else:
                tested += 1
                poly = next_values[::-1] + [0] * (4 - degree)
                allowed = positive_conductor is None or any(
                    x % 2**positive_conductor for x in poly
                )
                if allowed and evaluate(poly, point):
                    hits.append((bound - remainder, poly))

    visit(0, [], [], bound)
    require(bool(hits), 'an eligible actual nonroot class was found')
    size, poly = min(hits)
    require(size == norm(poly, point), 'enumerated original norm')
    return size, poly, reversed_basis, tested, len(hits)
