"""Finite exact controls for arithmetic_scope.md; no asymptotic inference."""

from fractions import Fraction
from math import ceil, floor

from flint import fmpq, fmpq_mat, fmpz_mat, fmpz_poly

from checks import require


def denominator_controls():
    old_q = 2 * Fraction(1, 6) + 1
    illegal = Fraction(floor(-old_q), 1) / old_q
    require(
        old_q == Fraction(4, 3) and illegal == Fraction(-3, 2),
        'arithmetic scope: nonintegral rounding denominator counterexample',
    )
    for size in (
        Fraction(0),
        Fraction(1, 6),
        Fraction(1, 2),
        Fraction(7, 3),
        Fraction(100),
    ):
        for epsilon in (Fraction(1), Fraction(1, 100), Fraction(2, 3)):
            q = 2 * ceil(size / epsilon) + 1
            require(q % 2 == 1 and size / q < epsilon, 'odd approximation denominator')
            for value in (Fraction(-1), Fraction(-1, 2), Fraction(11, 13)):
                rounded = Fraction(floor(q * value), q)
                require(rounded.denominator % 2 == 1, 'odd approximation coordinate')
                require(
                    abs(value - rounded) * size < epsilon, 'odd approximation error'
                )
    return dict(illegal_denominator=str(old_q), illegal_coordinate=str(illegal))


def basis_control():
    small = fmpq(1, 10)
    graph = fmpq_mat([[1, small, 0], [1, 0, small], [-2, 0, 0]])
    image = fmpq_mat([[1, 0], [0, 1], [1, 1]])
    metric = (image.transpose() * (graph * graph.transpose()).inv() * image).inv()
    expected = fmpq_mat([[1001, -601], [-601, 1001]]) / 160200
    require(metric == expected, 'basis-only control exact quotient metric')
    require(
        all(
            abs(image[i, 0] + image[i, 1]) <= sum(abs(graph[i, j]) for j in range(3))
            for i in range(3)
        ),
        'basis-only control each displayed row satisfies the inequality',
    )
    require(
        3 * max(metric[0, 0], metric[1, 1]) < 1,
        'basis-only control would give a false integer criterion',
    )
    row = fmpq_mat([[1, 0, 1]])
    value = sum((row * image)[0, j] for j in range(2))
    norm = sum(abs((row * graph)[0, j]) for j in range(3))
    require(value == 3 and norm == fmpq(11, 10), 'integral combination counterexample')
    return dict(
        quotient=[[str(metric[i, j]) for j in range(2)] for i in range(2)],
        value=str(value),
        graph_norm=str(norm),
    )


def metric_controls():
    out = []
    for degree in (1, 2, 4, 8, 16):
        t = fmpq(2) ** degree
        e = fmpq(9, 8) ** degree
        modulus = 4**degree
        image = fmpq_mat([[1, -1], [modulus // 2, modulus // 2]])
        transform = fmpq_mat([[e, t], [e, -t]])
        graph = image * transform
        quotient = (image.transpose() * (graph * graph.transpose()).inv() * image).inv()
        gram = image * quotient * image.transpose()
        require(gram == graph * graph.transpose(), 'integer model exact quotient')
        require(abs(image.det()) == modulus, 'integer model lattice index')
        require(
            all((int(image[i, 0]) + int(image[i, 1])) % modulus == 0 for i in range(2)),
            'integer model common bank congruence',
        )
        require(
            gram[0, 1] == 0 and gram[0, 0] <= gram[1, 1],
            'integer model Gauss reduction',
        )
        require(gram.det() == 4 * 3 ** (4 * degree), 'integer model cost-volume law')
        require(gram[0, 0] == 4 * 4**degree, 'integer model fixed root minimum')
        require(gram[1, 1] == fmpq(81, 4) ** degree, 'integer model second minimum')
        require(2 ** (4 * degree) <= 2 * gram[1, 1], 'integer model closing survives')
        require(e >= 1, 'integer model universal value domination coefficient')
        for bank in (1, 2, 7, 8, 28):
            root = fmpq_mat([[1, -bank]])
            cost2 = (root * quotient * root.transpose())[0, 0]
            require(cost2 >= t**2 * (1 + bank**2), 'integer model root-line control')
        out.append(
            dict(
                kind='fixed_integer_bank',
                degree=degree,
                first=str(gram[0, 0]),
                second=str(gram[1, 1]),
                determinant=str(gram.det()),
            )
        )

    for degree in (2, 4, 8):
        t = fmpq(9, 4) ** degree
        modulus = 4**degree
        image = fmpq_mat([[1, 1], [0, modulus]])
        transform = fmpq_mat([[1, t], [1, -t]])
        graph = image * transform
        quotient = (image.transpose() * (graph * graph.transpose()).inv() * image).inv()
        gram = image * quotient * image.transpose()
        require(gram.det() == 4 * 3 ** (4 * degree), 'sign model cost-volume law')
        first = fmpq_mat([[1, 1]])
        require(
            (first * quotient * first.transpose())[0, 0] == 4,
            'sign model first metric cost',
        )
        require(t * modulus > 2, 'sign model every off-diagonal vector costs more')
        require(
            fmpq(4) < fmpq(16, 3) * 3 ** (4 * degree) / t**4,
            'Euclidean escape threshold exceeds the shortest length',
        )
        for bank in (1, 2, 7, 8, 28):
            root = fmpq_mat([[1, -bank]])
            require(
                (root * quotient * root.transpose())[0, 0] >= t**2 * (1 + bank**2),
                'sign model root-line control',
            )
            require(bank + 1 > 0, 'sign model first form avoids positive bank roots')
        out.append(dict(kind='escape_not_necessary', degree=degree, first_cost=2))
    return out


def support_exponents(kind, count):
    coefficients = [None] * count
    position = 0
    index = 0
    while position < count:
        coefficients[position] = index
        index += 1
        parity = index.bit_count() % 2
        if kind == 'square':
            gap = (index + 1) ** 2 + parity
        elif kind == 'exponential':
            gap = 2**index + parity
        else:
            raise ValueError(kind)
        position += gap
    return coefficients


def polynomial_determinant(matrix):
    """Fraction-free elimination with every polynomial division checked."""
    matrix = [[fmpz_poly(entry) for entry in row] for row in matrix]
    size = len(matrix)
    previous = fmpz_poly([1])
    sign = 1
    for column in range(size - 1):
        pivot_row = next(
            (row for row in range(column, size) if matrix[row][column]), None
        )
        require(pivot_row is not None, 'clock minor has a nonzero elimination pivot')
        if pivot_row != column:
            matrix[column], matrix[pivot_row] = matrix[pivot_row], matrix[column]
            sign = -sign
        pivot = matrix[column][column]
        for row in range(column + 1, size):
            for target in range(column + 1, size):
                value = (
                    pivot * matrix[row][target]
                    - matrix[row][column] * matrix[column][target]
                )
                if column:
                    value, remainder = divmod(value, previous)
                    require(not remainder, 'clock minor exact Bareiss division')
                matrix[row][target] = value
            matrix[row][column] = fmpz_poly([])
        previous = pivot
    return sign * matrix[-1][-1]


def clock_minors():
    out = []
    for kind, degree, shift, cofactor in (
        ('square', 51, 183, [-1, 0, -1, 3, -3, 1]),
        ('exponential', 65, 324, [1, 1]),
    ):
        coefficients = support_exponents(kind, 2 * degree + 1)
        exponents = [
            [coefficients[degree + row - column] for column in range(degree)]
            for row in range(degree)
        ]
        matrix = [
            [[0] * exponent + [1] if exponent is not None else [] for exponent in row]
            for row in exponents
        ]
        determinant = polynomial_determinant(matrix)
        require(
            determinant == fmpz_poly([0] * shift + cofactor),
            'exact polynomial clock-minor witness',
        )
        integer_matrix = fmpz_mat(
            [
                [2**exponent if exponent is not None else 0 for exponent in row]
                for row in exponents
            ]
        )
        require(
            determinant(2) == integer_matrix.det() == 3 * 2**shift,
            'independent integer clock-minor specialization',
        )
        for dilation in (2, 3):
            size = dilation * degree
            dilated = [
                coefficients[i // dilation] if i % dilation == 0 else None
                for i in range(2 * size + 1)
            ]
            require(
                all(
                    dilated[size + row - column] is None
                    if row % dilation != column % dilation
                    else dilated[size + row - column]
                    == exponents[row // dilation][column // dilation]
                    for row in range(size)
                    for column in range(size)
                ),
                'dilated clock minor splits into identical residue blocks',
            )
        out.append(dict(kind=kind, degree=degree, power=shift, cofactor=cofactor))
    return out


def run():
    return dict(
        denominator=denominator_controls(),
        basis_only=basis_control(),
        metric_models=metric_controls(),
        clock_minors=clock_minors(),
    )
