"""Check the two-column base-six law classification and its exact controls.

Run from the repository root using uv run --no-sync python and this path.
Default and --quick both cover all 432 positive-row realizations, the symbolic
rank minor for every positive weight except one, the weight-one rank minor,
the trivial generators, the positive weight-one left annihilator, ten integer
cycles and two rational cycles. Arithmetic is integer, rational and polynomial;
dependencies are Python, SymPy and tools.Checker. The sole data input is the
minor-selector asset beside this file. Normally tens of seconds, below 2 GiB;
no writes. Finite controls are not a census. The written proof supplies the
dimension, realizability and boundary arguments connecting these exact checks
to the declared class, not to cycle exclusion in general.
"""

import json
from collections import Counter
from fractions import Fraction
from itertools import product
from pathlib import Path

from sympy import Matrix, expand, symbols, zeros

from tools import Checker, evidence_parser


CHECKER = Checker(quiet=True)
CARRIES = {0: (-1, 0), 1: (-1, 0, 1, 2)}
DIGITS = range(6)
SPECS = (
    (3, 1, 1, 2, 1),
    (3, 1, -1, 1, 1),
    (3, 1, -5, 3, 2),
    (3, 1, -17, 11, 7),
    (3, -1, 5, 3, 2),
    (3, -1, 17, 11, 7),
    (5, 1, 13, 7, 3),
    (5, 1, 17, 7, 3),
    (3, 5, 187, 27, 17),
    (3, 5, 347, 27, 17),
)


def require(condition, name):
    if not CHECKER.check(name, bool(condition)):
        raise ArithmeticError(name)


def tables():
    tiles = sorted(
        (p, q, a, b, k, l)
        for p, q, a, b in product(range(2), range(2), DIGITS, DIGITS)
        for k, l in product(CARRIES[p], repeat=2)
        if (1 + 2 * p) * a + k == 2 * b + 6 * l
    )
    pairs = [
        (t, u) for t in tiles for u in tiles
        if t[:2] == u[:2] and t[-1] == u[-2]
    ]
    return tiles, pairs


def unknowns(tiles):
    return ([('F', p, a, c) for p, a, c in product(range(2), DIGITS, DIGITS)]
            + [('G',) + t for t in tiles])


def matrix(tiles, pairs, weight):
    keys = unknowns(tiles)
    lookup = {key: i for i, key in enumerate(keys)}
    rows = []
    for t, u in pairs:
        p, q, a, b, _, _ = t
        _, _, c, d, _, _ = u
        row = [0] * len(keys)
        for key, coefficient in (
            (('F', q, b, d), 1), (('F', p, a, c), -1),
            (('G',) + t, -1), (('G',) + u, weight),
        ):
            row[lookup[key]] += coefficient
        rows.append(row)
    return Matrix(rows)


def parity(x):
    x = Fraction(x)
    require(x.denominator % 2 == 1, 'parity has an odd denominator')
    return x.numerator % 2


def step(x, multiplier=3, forcing=1):
    x = Fraction(x)
    return (multiplier * x + forcing) / 2 if parity(x) else x / 2


def residue(x, height):
    x = Fraction(x)
    modulus = 6**height
    return x.numerator * pow(x.denominator, -1, modulus) % modulus


def alphabet(multiplier, forcing, p):
    if not p:
        return CARRIES[0]
    if (multiplier, forcing) == (3, 5):
        return (-1, 0, 1, 2, 3, 5)
    if multiplier == 5:
        return (-1, 0, 1, 2, 3, 4)
    return CARRIES[1]


def row_tiles(x, y, multiplier, forcing, width):
    """Compute carries from residues, not by choosing local successors."""
    x, y = Fraction(x), Fraction(y)
    p, q = parity(x), parity(y)
    m = 1 + (multiplier - 1) * p
    require(2 * y == m * x + forcing * p, 'literal transition equation')
    aa = [residue(x, h) for h in range(width + 1)]
    bb = [residue(y, h) for h in range(width + 1)]
    carries = []
    for h in range(width + 1):
        numerator = m * aa[h] + forcing * p - 2 * bb[h]
        require(numerator % 6**h == 0, 'integral signed prefix carry')
        carries.append(numerator // 6**h)
    require(carries[0] == forcing * p, 'literal units carry')
    require(all(k in alphabet(multiplier, forcing, p) for k in carries),
            'actual carry alphabet')
    tiles = []
    for j in range(width):
        a = (aa[j + 1] - aa[j]) // 6**j
        b = (bb[j + 1] - bb[j]) // 6**j
        k, l = carries[j:j + 2]
        require(a in DIGITS and b in DIGITS, 'base-six digits')
        require(m * a + k == 2 * b + 6 * l, 'signed digit equation')
        if j == 0:
            require(a % 2 == p and b % 2 == q, 'actual units parities')
        tiles.append((p, q, a, b, k, l))
    return tiles


def check_realization(tiles, pairs):
    require(len(tiles) == len(set(tiles)) == 72, 'complete tile count')
    require(len(pairs) == len(set(pairs)) == 432, 'complete pair count')
    require(Counter(t[0] for t, _ in pairs) == {0: 144, 1: 288},
            'pair counts by input branch')
    for t, u in pairs:
        p, q, a, b, k, _ = t
        _, _, c, d, _, n = u
        m = 1 + 2 * p
        r = 2 * q if p == 0 else 1 + 2 * q + 12 * max(k, 0)
        s = Fraction(m * r + p - 36 * k, 2)
        v = 2 + n % 2
        z = Fraction(m * v + n, 2)
        require(s.denominator == z.denominator == 1, 'integral realization tails')
        require(0 <= r < 36 and 0 <= s < 36, 'realization prefix range')
        x = r + 36 * a + 216 * c + 1296 * v
        y = s + 36 * b + 216 * d + 1296 * z
        require(x > 0 and y > 0 and step(x) == y, 'positive realization transition')
        require(parity(x) == p and parity(y) == q, 'realization row parities')
        actual = row_tiles(x, y, 3, 1, 6)
        require(actual[2:4] == [t, u], 'exact two-column realization')
        require(actual[-1][2:] == (0, 0, 0, 0), 'finite zero terminal tile')
    print('table: 72 tiles, 432 pairs, every pair realized on positive rows')


def coboundary(keys, weight, selected):
    def h(p, a):
        return int((p, a) == selected)

    values = []
    for key in keys:
        if key[0] == 'F':
            _, p, a, c = key
            values.append(h(p, a) - weight * h(p, c))
        else:
            _, p, q, a, b, _, _ = key
            values.append(h(q, b) - h(p, a))
    return Matrix(values)


def trivial_basis(keys, weight):
    selected = [(p, a) for p, a in product(range(2), DIGITS)
                if weight != 1 or a != 0]
    basis = [coboundary(keys, weight, point) for point in selected]
    if weight == 1:
        basis.append(Matrix([int(key[0] == 'F') for key in keys]))
        for p, q in product(range(2), repeat=2):
            basis.append(Matrix([
                int(key[0] == 'G' and key[1:3] == (p, q)) for key in keys
            ]))
    return Matrix.hstack(*basis)


def check_ranks(tiles, pairs):
    weight = symbols('weight')
    symbolic = matrix(tiles, pairs, weight)
    require(symbolic.shape == (432, 144), 'law matrix shape')
    selectors = json.loads((Path(__file__).parent / 'assets/rank_minors.json').read_text())
    for name, size in (('generic', 132), ('weight_one', 129)):
        item = selectors[name]
        for axis, limit in (('rows', 432), ('cols', 144)):
            indices = item[axis]
            require(len(indices) == len(set(indices)) == size, 'minor selector size')
            require(all(type(i) is int and 0 <= i < limit for i in indices),
                    'minor selector domain')
    generic = selectors['generic']
    minor = symbolic.extract(generic['rows'], generic['cols'])
    determinant = minor.det(method='domain-ge')
    require(expand(determinant - weight**38 * (weight - 1)**4) == 0,
            'all-weight polynomial determinant')
    print('generic rank certificate: determinant weight^38 (weight-1)^4')
    at_one = symbolic.subs(weight, 1)
    special = selectors['weight_one']
    require(at_one.extract(special['rows'], special['cols']).det(method='domain-ge') == 1,
            'weight-one integer determinant')
    keys = unknowns(tiles)
    generic_basis = trivial_basis(keys, weight)
    require((symbolic * generic_basis).applyfunc(expand) == zeros(432, 12),
            'symbolic coboundaries solve every equation')
    require(generic_basis.subs(weight, 6).rank() == 12,
            'twelve independent generators at check weight six')
    one_basis = trivial_basis(keys, 1)
    require(at_one * one_basis == zeros(432, 15), 'weight-one generators solve equations')
    require(one_basis.rank() == 15, 'fifteen independent weight-one generators')
    print('weight one: rank 129; other positive weights: rank 132; quotient zero')
    return at_one


def check_inequality(pairs, mat):
    weights = []
    input_counts, output_counts = Counter(), Counter()
    for t, u in pairs:
        p, q, a, b, k, _ = t
        _, _, c, d, _, _ = u
        w = 3 if p == 0 else {-1: 1, 0: 2, 1: 2, 2: 1}[k]
        weights.append(w)
        input_counts[p, q, a, c] += w
        output_counts[p, q, b, d] += w
    require(min(weights) > 0, 'strictly positive dual weights')
    require(mat.T * Matrix(weights) == zeros(144, 1), 'exact positive left annihilator')
    require(len(input_counts) == len(output_counts) == 144, 'all weighted digit pairs')
    require(set(input_counts.values()) == set(output_counts.values()) == {6},
            'weighted input and output counts equal six')
    print('unweighted inequality: positive weights 1,2,3 force every slack to zero')


def check_laws_on_cycle(grid, weight):
    """Use the carry-independent formulas even on the changed control tables."""
    selections = [(p, a) for p, a in product(range(2), DIGITS)
                  if weight != 1 or a != 0]
    laws = [(point, 0, None) for point in selections]
    if weight == 1:
        laws += [(None, 1, None)]
        laws += [(None, 0, (p, q)) for p, q in product(range(2), repeat=2)]
    height = len(grid[0]) - 1
    for selected, constant_density, constant_flux in laws:
        def h(p, a):
            return int((p, a) == selected)

        def density(p, a, c):
            return constant_density + h(p, a) - weight * h(p, c)

        def flux(t):
            p, q, a, b, _, _ = t
            return int((p, q) == constant_flux) + h(q, b) - h(p, a)

        boundary, vertical = 0, 0
        for i, row in enumerate(grid):
            next_row = grid[(i + 1) % len(grid)]
            row_change = 0
            for j in range(height):
                t, u = row[j:j + 2]
                p, q, a, b, _, l = t
                _, _, c, d, incoming, _ = u
                require(l == incoming, 'shared carry in actual pair')
                require(q == next_row[j][0] and b == next_row[j][2]
                        and d == next_row[j + 1][2], 'temporal digit matching')
                change = density(q, b, d) - density(p, a, c)
                require(change == flux(t) - weight * flux(u), 'local two-column law')
                row_change += weight**j * change
            row_boundary = flux(row[0]) - weight**height * flux(row[-1])
            require(row_change == row_boundary, 'two-column weighted telescope')
            vertical += row_change
            boundary += row_boundary
        require(vertical == boundary == 0, 'cyclic boundary identity')


def check_controls(tiles, pairs):
    tile_set, pair_set = set(tiles), set(pairs)
    for multiplier, forcing, seed, length, odd_count in SPECS:
        states = []
        x = Fraction(seed)
        for _ in range(length):
            states.append(x)
            x = step(x, multiplier, forcing)
        require(x == seed and len(set(states)) == length, 'primitive integer control')
        require(sum(map(parity, states)) == odd_count, 'control odd-step count')
        require(all(x.denominator == 1 for x in states), 'integer control domain')
        height = 1
        while 6**height <= max(map(abs, states)):
            height += 1
        grid = [row_tiles(x, states[(i + 1) % length], multiplier, forcing, height + 1)
                for i, x in enumerate(states)]
        for x, row in zip(states, grid, strict=True):
            p = parity(x)
            require(all((y > 0) == (x > 0) for y in states), 'control has one sign')
            terminal = 0 if x > 0 else 1 + (multiplier - 1) * p - 2
            digit = 0 if x > 0 else 5
            require(row[-1][2:] == (digit, digit, terminal, terminal),
                    'exact positive or negative terminal tile')
        if multiplier == 3 and forcing in (-1, 1):
            require(all(t in tile_set for row in grid for t in row), 'literal tile controls')
            require(all((row[j], row[j + 1]) in pair_set for row in grid
                        for j in range(height)), 'literal pair controls')
        for weight in (1, 6):
            check_laws_on_cycle(grid, weight)
        print(f'integer control ({multiplier},{forcing}) seed {seed}: '
              f'N={length}, K={odd_count}, H={height}; boundary identities')
        if (multiplier, forcing) == (3, 5):
            rational = [x / 5 for x in states]
            require(all(x > 0 and x.denominator == 5 for x in rational),
                    'positive nonintegral rational control')
            rational_grid = [row_tiles(x, rational[(i + 1) % length], 3, 1, 9)
                             for i, x in enumerate(rational)]
            require(all((row[j], row[j + 1]) in pair_set for row in rational_grid
                        for j in range(8)), 'rational controls use literal pairs')
            require(any(row[-1][-2] != 0 for row in rational_grid),
                    'rational terminal carry vector is nonzero')
            for weight in (1, 6):
                check_laws_on_cycle(rational_grid, weight)
            print(f'rational control {seed}/5: literal +1, H=8; boundary identities')


def main():
    evidence_parser(__doc__).parse_args()
    tiles, pairs = tables()
    check_realization(tiles, pairs)
    at_one = check_ranks(tiles, pairs)
    check_inequality(pairs, at_one)
    check_controls(tiles, pairs)
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
