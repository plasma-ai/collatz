"""Check complete native image lattices and retained finite representatives.

Domain: n=3,...,6 on six literal controls, the n=8 index-75 example,
five two-burst prefixes, three prefixes with a substantial preceding head,
and one full original-image fiber at source C=63 and order n=8.
Arithmetic: exact Python integers/Fractions and python-flint integer HNF.
Checks: literal orbit prefixes, saturated contact and zero-image kernels,
complete images, same-N jet indices, all retained original coefficients,
selected-image indices/prices, complete dyadic-content certificates, and an
exact real scalar primal/dual certificate for the positive cycle. The C=63
fiber additionally has a rational l1 certificate and exhaustive integer
Euclidean closest-vector check over its entire zero-image kernel.
Command from the repository root:
  uv run --no-sync python wiki/theory/g1_tower/L12290_native_image_jet_cokernel/evidence/main.py
Expected runtime: a few minutes. The --quick option checks the same domain.
Limitations: selected integral prices are upper bounds except for the stated
one-fiber Euclidean minimum. No asymptotic estimate or divergent integer
source is certified.
"""

import json
import math
import sys
from fractions import Fraction
from pathlib import Path

from flint import fmpz_mat

from tools import Checker, evidence_parser

ASSETS = Path(__file__).resolve().parent / 'assets'


def rows(matrix):
    return [
        [int(matrix[i, j]) for j in range(matrix.ncols())]
        for i in range(matrix.nrows())
    ]


def canonical(vectors):
    if not vectors:
        return []
    matrix = fmpz_mat(vectors)
    if matrix.nrows() < matrix.ncols():
        matrix = matrix.lll()
    # The transformed algorithm avoids slow modular rank discovery on wide
    # deficient matrices while computing the identical exact row lattice.
    hermite, _ = matrix.hnf(transform=True)
    return [row for row in rows(hermite) if any(row)]


def kernel(matrix, width, checker, label):
    if not matrix:
        return [[int(i == j) for j in range(width)] for i in range(width)]
    transpose = fmpz_mat(matrix).transpose()
    hermite, change = transpose.hnf(transform=True)
    checker.check(label + ' unimodular HNF',
                  abs(int(change.det())) == 1 and change * transpose == hermite)
    zero = [i for i, row in enumerate(rows(hermite)) if not any(row)]
    checker.check(label + ' full nullity', len(zero) + hermite.rank() == width)
    return [[int(change[i, j]) for j in range(width)] for i in zero]


def convolution(left, right, length):
    product = [0] * length
    for i, a in enumerate(left[:length]):
        if a:
            for j, b in enumerate(right[:length - i]):
                product[i + j] += a * b
    return product


def power_series(coefficients, length):
    powers = [[1] + [0] * (length - 1)]
    for _ in range(4):
        powers.append(convolution(powers[-1], coefficients, length))
    return powers


def orbit_prefix(start, length):
    coefficients = [0] * length
    value, odd, even = start, 0, 0
    for _ in range(100000):
        if odd == length:
            return coefficients
        if value % 2:
            value = (3 * value + 1) // 2
            odd += 1
        else:
            coefficients[odd] += 1 << even
            value //= 2
            even += 1
    raise ValueError('literal orbit check exhausted its explicit step bound')


class Contact:
    def __init__(self, coefficients, cap, contact):
        self.cap, self.contact = cap, contact
        self.powers = power_series(coefficients, contact)
        self.columns = [(j, a) for j in range(1, 5) for a in range(cap - 1)]
        self.matrix = [
            [self.powers[j][ell - a] if ell >= a else 0
             for j, a in self.columns]
            for ell in range(cap, contact)
        ]

    def polynomials(self, vector):
        polynomials = [[0] * self.cap for _ in range(5)]
        for (j, a), value in zip(self.columns, vector, strict=True):
            polynomials[j][a] = value
        for j in range(1, 5):
            for a, value in enumerate(convolution(
                    polynomials[j], self.powers[j], self.cap)):
                polynomials[0][a] -= value
        return polynomials

    def jet(self, vector):
        polynomials = self.polynomials(vector)
        parts = [convolution(polynomials[j], self.powers[j], self.contact)
                 for j in range(5)]
        return [sum(part[a] for part in parts) for a in range(self.contact)]

    def image(self, vector):
        degree = self.cap - 1
        return [sum(value * 2**a * 3**(degree - a)
                    for a, value in enumerate(poly))
                for poly in self.polynomials(vector)]

    def jet_rank_index(self):
        # The Q_0 columns give a primitive unit block on the first cap jets.
        if not self.matrix:
            return self.cap, 1
        basis = canonical(rows(fmpz_mat(self.matrix).transpose()))
        rank = self.cap + len(basis)
        index = abs(int(fmpz_mat(basis).det())) if rank == self.contact else None
        return rank, index


def value_at(image, source):
    return sum(a * (-source)**j for j, a in enumerate(image))


def norm_one(vector):
    return sum(abs(x) for x in vector)


def check_case(record, checker):
    label = f'{record["case"]} n={record["n"]}'
    print('Checking ' + label, flush=True)
    n, source, coefficients = record['n'], record['C'], record['c']
    contact = 2 * n - 2
    checker.check(label + ' input domain',
                  n >= 3 and len(coefficients) >= contact
                  and all(type(x) is int and x >= 0 for x in coefficients)
                  and type(source) is int and source not in (0, 1))
    checker.check(label + ' unchanged literal source',
                  orbit_prefix(source - 1, len(coefficients)) == coefficients)
    fixed_sources = {'exit62': 63, 'exit62_fiber': 63, 'cycle': 3, 'negative': -9}
    if record['case'] in fixed_sources:
        checker.check(label + ' stated original source', source == fixed_sources[record['case']])
    order = Contact(coefficients, n, contact)
    width = len(order.columns)
    complete = kernel(order.matrix, width, checker, label + ' contact')
    checker.check(label + ' complete stored kernel',
                  canonical(complete) == canonical(record['full_kernel']))
    # This basis now has a full-lattice certificate; using it avoids enormous
    # intermediate coordinates from the unreduced HNF transformation.
    complete = record['full_kernel']
    images = [order.image(row) for row in complete]
    image_basis = canonical(images)
    checker.check(label + ' complete stored image', image_basis == record['image_basis'])
    image_matrix = [list(col) for col in zip(*images, strict=True)]
    zero_coordinates = kernel(image_matrix, len(complete), checker, label + ' image')
    zero = [[sum(a * b[j] for a, b in zip(co, complete, strict=True))
             for j in range(width)] for co in zero_coordinates]
    checker.check(label + ' complete stored zero-image kernel',
                  canonical(zero) == canonical(record['zero_image_kernel']))

    lower = Contact(coefficients, n - 1, contact)
    lower_kernel = kernel(lower.matrix, len(lower.columns), checker, label + ' lower')
    products = []
    for vector in lower_kernel:
        poly = lower.polynomials(vector)
        multiplied = [[0] * n for _ in range(5)]
        for j in range(5):
            for a, coefficient in enumerate(poly[j]):
                multiplied[j][a] -= 2 * coefficient
                multiplied[j][a + 1] += 3 * coefficient
        products.append([multiplied[j][a] for j, a in order.columns])
    checker.check(label + ' same-N kernel identity', canonical(zero) == canonical(products))

    rank, index = order.jet_rank_index()
    lower_rank, lower_index = lower.jet_rank_index()
    image_rank = len(image_basis)
    checker.check(label + ' rank identity and criterion',
                  image_rank == 5 + lower_rank - rank
                  and (image_rank == 5) == (lower_rank == contact))
    determinant = abs(int(fmpz_mat(image_basis).det())) if image_rank == 5 else None
    checker.check(label + ' image determinant', determinant == record['image_determinant'])
    if determinant is not None:
        checker.check(label + ' jet-index identity',
                      determinant * index == 3**4 * 2**contact * lower_index)
    values = [value_at(image, source) for image in image_basis]
    gcd = math.gcd(*values)
    checker.check(label + ' full original-value gcd', gcd == record['value_gcd'])
    checker.check(label + ' native original divisor', all(v % 2**contact == 0 for v in values))
    for i, lift in enumerate(record.get('lifts', [])):
        vector = lift['lift']
        checker.check(label + f' whole-image lift {i}',
                      not any(order.jet(vector))
                      and order.polynomials(vector) == lift['all_Q']
                      and order.image(vector) == lift['image']
                      and value_at(lift['image'], source) == lift['J_C']
                      and norm_one(vector) == lift['l1_lift'])
    if record['case'] == 'index75':
        checker.check('index75 exact source and jets',
                      source == 109630791 and n == 8
                      and coefficients[:20] == [1, 0, 30] + [0] * 7 + [32] + [0] * 9)
        checker.check('index75 additional index',
                      index == 110592000 and lower_index == 398131200000
                      and determinant == 4777574400 and gcd == 786432
                      and determinant == 75 * 3**4 * gcd)
    return order, image_basis, determinant, gcd


def check_selection(record, checker):
    order, _, determinant, gcd = check_case(record, checker)
    label = f'{record["case"]} s={record["s"]}'
    lifts, images = record['cheap_lifts'], record['cheap_images']
    checker.check(label + ' five complete integral representatives',
                  len(lifts) == len(images) == 5
                  and all(not any(order.jet(q)) and order.image(q) == v
                          for q, v in zip(lifts, images, strict=True)))
    selected_det = abs(int(fmpz_mat(images).det()))
    checker.check(label + ' selected full-rank sublattice index',
                  selected_det > 0 and selected_det == determinant * record['cheap_image_index'])
    checker.check(label + ' five-image upper price',
                  max(map(norm_one, lifts)) == record['five_image_price'])
    escaped = [norm_one(q) for q in record['full_kernel']
               if value_at(order.image(q), record['C'])]
    checker.check(label + ' retained nonroot upper price',
                  bool(escaped) and min(escaped) == record['escape_price'])
    full_powers = power_series(record['c'], len(record['c']))
    candidates = [max(order.contact, ell) + (a & -a).bit_length() - 1
                  for power in full_powers[1:]
                  for ell, a in enumerate(power) if ell >= record['n'] and a]
    mu = min(candidates)
    checker.check(label + ' complete tail-content certificate',
                  mu == record['dyadic_floor'] and mu < len(record['c'])
                  and gcd % 2**mu == 0)
    # Any unexamined coefficient has index >= len(c), hence larger weight.
    if record['case'] == 'old_prefix':
        checker.check(label + ' no hidden value-congruence index',
                      determinant == 3**4 * gcd)


def check_cycle(certificate, checker):
    order = Contact(certificate['c'], certificate['n'], 2 * certificate['n'] - 2)
    width = len(order.columns)
    units = [[int(i == j) for j in range(width)] for i in range(width)]
    scalar_row = [value_at(order.image(unit), certificate['C']) for unit in units]
    matrix = order.matrix + [scalar_row]
    target = [0] * len(order.matrix) + [certificate['D']]
    primal = list(map(Fraction, certificate['primal']))
    dual = list(map(Fraction, certificate['dual']))
    price = Fraction(certificate['price'])
    checker.check('cycle scalar primal and dual dimensions',
                  len(primal) == width and len(dual) == len(matrix))
    checker.check('cycle scalar primal feasibility',
                  all(sum(a * b for a, b in zip(row, primal, strict=True)) == rhs
                      for row, rhs in zip(matrix, target, strict=True)))
    checker.check('cycle scalar dual feasibility',
                  all(abs(sum(y * row[j] for y, row in zip(dual, matrix, strict=True))) <= 1
                      for j in range(width)))
    checker.check('cycle scalar equal objectives',
                  norm_one(primal) == price == Fraction(93, 8)
                  and sum(y * b for y, b in zip(dual, target, strict=True)) == price)
    root_images, prices = [], []
    for shift in range(4):
        # Y^shift ((1-2z)Y-1).
        vector = [0] * width
        for i, (j, a) in enumerate(order.columns):
            if j == shift and a == 0:
                vector[i] -= 1
            if j == shift + 1 and a in (0, 1):
                vector[i] += 1 if a == 0 else -2
        image = order.image(vector)
        checker.check(f'cycle root representative {shift}',
                      not any(order.jet(vector)) and value_at(image, 3) == 0)
        root_images.append(image)
        prices.append(norm_one(vector))
    checker.check('cycle four cheap independent root images',
                  fmpz_mat(root_images).rank() == 4 and prices == [3, 4, 4, 4])


def dot(left, right):
    return sum(a * b for a, b in zip(left, right, strict=True))


def check_full_fiber(record, checker):
    order, _, _, _ = check_case(record, checker)
    checker.check('C63 fiber order', record['n'] == 8 and record['C'] == 63)
    certificate = record['real_l1']
    width = len(order.columns)
    units = [[int(i == j) for j in range(width)] for i in range(width)]
    image_rows = [list(row) for row in zip(*(order.image(u) for u in units), strict=True)]
    matrix = order.matrix + image_rows
    target = [0] * len(order.matrix) + certificate['image']
    primal = list(map(Fraction, certificate['primal']))
    dual = list(map(Fraction, certificate['dual']))
    indices = certificate['independent_rows']
    price = Fraction(certificate['price'])
    checker.check('C63 whole-image real l1 primal',
                  [dot(row, primal) for row in matrix] == target and norm_one(primal) == price)
    checker.check('C63 whole-image real l1 dual',
                  len(indices) == len(dual) and len(set(indices)) == len(indices)
                  and all(abs(sum(y * matrix[i][j] for y, i in zip(dual, indices, strict=True))) <= 1
                          for j in range(width))
                  and sum(y * target[i] for y, i in zip(dual, indices, strict=True)) == price
                  and price == Fraction(5, 729))
    lift = record['lifts'][0]['lift']
    basis = record['zero_image_kernel']
    orthogonal, norms, mu = [], [], []
    for vector in basis:
        coefficients = [Fraction(dot(vector, v), d) for v, d in zip(orthogonal, norms, strict=True)]
        residual = [Fraction(a) - sum(c * v[j] for c, v in
                    zip(coefficients, orthogonal, strict=True)) for j, a in enumerate(vector)]
        squared = dot(residual, residual)
        if squared <= 0:
            raise ValueError('zero-image basis is not independent')
        orthogonal.append(residual)
        norms.append(squared)
        mu.append(coefficients)
    centers = [Fraction(dot(lift, v), d) for v, d in zip(orthogonal, norms, strict=True)]
    real_squared = Fraction(dot(lift, lift)) - sum(t*t*d for t, d in zip(centers, norms, strict=True))
    checker.check('C63 whole-image real Euclidean price',
                  real_squared == Fraction(record['real_l2_squared']) == Fraction(9, 953317))
    best = Fraction(dot(lift, lift)) - real_squared
    coefficients = [0] * len(basis)
    visited = 0

    def visit(i, partial):
        nonlocal best, visited
        visited += 1
        if visited > 200000:
            raise ValueError('whole-image CVP certificate exhausted its node bound')
        if i < 0:
            best = min(best, partial)
            return
        radius_squared = (best - partial) / norms[i]
        if radius_squared < 0:
            return
        center = centers[i] - sum(coefficients[j] * mu[j][i] for j in range(i + 1, len(basis)))
        # This radius contains every integer at distance <= sqrt(radius_squared)
        # from center, including the displacement from round(center).
        radius = math.isqrt(radius_squared.numerator // radius_squared.denominator) + 2
        midpoint = round(center)
        for candidate in range(midpoint - radius, midpoint + radius + 1):
            increment = (center - candidate)**2 * norms[i]
            if partial + increment <= best:
                coefficients[i] = candidate
                visit(i - 1, partial + increment)

    visit(len(basis) - 1, Fraction(0))
    checker.check('C63 exhaustive full-fiber integer Euclidean minimum',
                  best + real_squared == Fraction(record['integer_l2_squared']) == 45
                  and dot(lift, lift) == 45 and norm_one(lift) == 25)
    checker.check('C63 original polynomial and value',
                  certificate['image'] == [-3, 6, 0, -6, 3]
                  and order.image(lift) == certificate['image']
                  and value_at(certificate['image'], 63) == 48758784)


def load(name):
    return json.loads((ASSETS / name).read_text())


def main():
    evidence_parser(__doc__).parse_args()
    sys.set_int_max_str_digits(0)
    checker = Checker()
    controls = load('controls.json')
    expected = {(name, n) for name in
                ('exit62', 'unit', 'primitive', 'cycle', 'negative', 'threeblock4')
                for n in (3, 4, 5, 6)}
    checker.check('complete control coverage',
                  len(controls) == 24 and {(r['case'], r['n']) for r in controls} == expected)
    for record in controls:
        check_case(record, checker)
    check_case(load('index75.json'), checker)
    selections = load('selections.json')
    expected_selection = {('two_bursts', s) for s in (4, 6, 8, 10, 12)} | {
        ('old_prefix', s) for s in (8, 10, 12)}
    checker.check('complete selection coverage', len(selections) == 8 and
                  {(r['case'], r['s']) for r in selections} == expected_selection)
    expected_prices = {
        ('two_bursts', 4): (6, 4, 19), ('two_bursts', 6): (15, 5, 27),
        ('two_bursts', 8): (23, 5, 35), ('two_bursts', 10): (52, 5, 43),
        ('two_bursts', 12): (201, 5, 51), ('old_prefix', 8): (133, 100, 39),
        ('old_prefix', 10): (481, 428, 48), ('old_prefix', 12): (923, 855, 58),
    }
    for record in selections:
        checker.check(f'{record["case"]} {record["s"]} stated finite prices',
                      (record['five_image_price'], record['escape_price'], record['dyadic_floor'])
                      == expected_prices[(record['case'], record['s'])])
        check_selection(record, checker)
    check_cycle(load('cycle_scalar.json'), checker)
    check_full_fiber(load('exit62_fiber.json'), checker)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
