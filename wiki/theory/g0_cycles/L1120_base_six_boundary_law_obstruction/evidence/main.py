"""Check the declared base-six conservation laws and exact boundary controls.

Run from the repository root using uv run --no-sync python and this path.
Default and --quick have identical coverage: all 72 literal tiles, a positive
integer realization of each, exact equation nullspaces at weights one and six,
ten primitive integer cycles, and two rational cycles through eight columns.
Integer and exact rational arithmetic only; Python, SymPy and tools.Checker.
Normally a few seconds, well below 2 GiB; no inputs outside this file, no writes.
The all-positive-real-weight theorem rests on the written elimination, not
these two matrix specializations or the finite control sample.
"""

from collections import Counter
from fractions import Fraction
from itertools import product

from sympy import Matrix, Rational, zeros

from tools import Checker, evidence_parser


CHECKER = Checker(quiet=True)
CARRIES = {0: (-1, 0), 1: (-1, 0, 1, 2)}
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


def parity(x):
    x = Fraction(x)
    require(x.denominator % 2 == 1, "parity denominator is odd")
    return x.numerator % 2


def step(x, multiplier, forcing):
    return (multiplier * x + forcing) / 2 if parity(x) else x / 2


def residue(x, h):
    x = Fraction(x)
    modulus = 6**h
    return x.numerator * pow(x.denominator, -1, modulus) % modulus


def local_alphabet(multiplier, forcing, p):
    if not p:
        return CARRIES[0]
    if (multiplier, forcing) == (3, 5):
        return (-1, 0, 1, 2, 3, 5)
    if multiplier == 5:
        return (-1, 0, 1, 2, 3, 4)
    return CARRIES[1]


def row_data(x, y, multiplier, forcing, width):
    """Derive carries from prefix residues, independently of the tile recurrence."""
    x, y = Fraction(x), Fraction(y)
    p, q = parity(x), parity(y)
    m = 1 + (multiplier - 1) * p
    require(2 * y == m * x + forcing * p, "literal affine row equation")
    aa = [residue(x, h) for h in range(width + 1)]
    bb = [residue(y, h) for h in range(width + 1)]
    kk = []
    for h in range(width + 1):
        numerator = m * aa[h] + forcing * p - 2 * bb[h]
        require(numerator % 6**h == 0, "integral signed carry")
        kk.append(numerator // 6**h)
    alphabet = local_alphabet(multiplier, forcing, p)
    require(all(k in alphabet for k in kk), "actual carries in stated alphabet")
    require(kk[0] == forcing * p, "literal forcing at units boundary")
    tiles = []
    for j in range(width):
        a = (aa[j + 1] - aa[j]) // 6**j
        b = (bb[j + 1] - bb[j]) // 6**j
        require(0 <= a < 6 and 0 <= b < 6, "base-six digit range")
        require(m * a + kk[j] == 2 * b + 6 * kk[j + 1], "exact digit recurrence")
        if j == 0:
            require(a % 2 == p and b % 2 == q, "actual units parities")
        tiles.append((p, q, a, b, kk[j], kk[j + 1]))
    return tiles


def make_table():
    return [
        (p, q, a, b, k, l)
        for p, q, a, b in product(range(2), range(2), range(6), range(6))
        for k, l in product(CARRIES[p], repeat=2)
        if (1 + 2 * p) * a + k == 2 * b + 6 * l
    ]


def check_realizations(table):
    require(len(table) == len(set(table)) == 72, "complete unique table size")
    require(Counter(t[0] for t in table) == {0: 24, 1: 48}, "branch table counts")
    for tile in table:
        p, q, a, b, k, l = tile
        m = 1 + 2 * p
        if p == 0:
            r = 2 * q
        else:
            r = 1 + 2 * q + 12 * max(k, 0)
        numerator = m * r + p - 36 * k
        require(numerator % 2 == 0, "prefix output integrality")
        s = numerator // 2
        u = 2 + l % 2
        require((m * u + l) % 2 == 0, "upper output integrality")
        v = (m * u + l) // 2
        require(0 <= r < 36 and 0 <= s < 36, "prefix ranges")
        require(r % 2 == p and s % 2 == q, "prefix parities")
        x, y = r + 36 * a + 216 * u, s + 36 * b + 216 * v
        require(x > 0 and y > 0 and step(Fraction(x), 3, 1) == y,
                "constructive positive integer transition")
        actual = row_data(x, y, 3, 1, 5)
        require(actual[2] == tile, "exact column-two tile realization")
        require(actual[-1][-1] == 0, "realization has finite zero carry boundary")
    print("table: 72 tiles, all constructively realized on positive integer rows")


def unknowns():
    return (
        [("F", p, a) for p in range(2) for a in range(6)]
        + [("G", p, q, k) for p in range(2) for q in range(2) for k in CARRIES[p]]
    )


def check_system(table, weight):
    keys = unknowns()
    lookup = {key: j for j, key in enumerate(keys)}
    rows = []
    for p, q, a, b, k, l in table:
        row = [0] * len(keys)
        for key, coefficient in (
            (("F", q, b), 1), (("F", p, a), -1),
            (("G", p, q, k), -1), (("G", p, q, l), weight),
        ):
            row[lookup[key]] += coefficient
        rows.append(row)
    matrix = Matrix(rows)
    require(matrix.shape == (72, 24), "complete matrix shape")
    basis = []
    if weight == 1:
        basis.append(Matrix([int(key[0] == "F") for key in keys]))
        for p, q in product(range(2), repeat=2):
            basis.append(Matrix([
                int(key[0] == "G" and key[1:3] == (p, q)) for key in keys
            ]))
        expected_rank, expected_nullity = 19, 5
    else:
        for selected in range(2):
            vector = []
            for key in keys:
                if key[0] == "F":
                    vector.append(int(key[1] == selected))
                else:
                    _, p, q, _ = key
                    vector.append(Rational(int(q == selected) - int(p == selected),
                                           1 - weight))
            basis.append(Matrix(vector))
        expected_rank, expected_nullity = 22, 2
    nullspace = matrix.nullspace()
    proposed = Matrix.hstack(*basis)
    require(len(nullspace) == expected_nullity, "exact nullity")
    require(24 - len(nullspace) == expected_rank, "exact rank")
    require(proposed.rank() == expected_nullity, "independent declared constant basis")
    require(matrix * proposed == zeros(72, expected_nullity), "every basis vector is a law")
    print(f"weight {weight}: rank {expected_rank}, nullity {expected_nullity}")
    return [dict(zip(keys, vector, strict=True)) for vector in basis]


def check_cycle(multiplier, forcing, seed, length, weight):
    x = Fraction(seed)
    states = []
    for _ in range(length):
        states.append(x)
        x = step(x, multiplier, forcing)
    require(x == seed and len(set(states)) == length, "actual primitive cycle")
    require(sum(map(parity, states)) == weight, "specified odd-step count")
    require(all(x.denominator == 1 for x in states), "integer control states")
    width = 1
    while 6**width <= max(map(abs, states)):
        width += 1
    grid = []
    for i, x in enumerate(states):
        y = states[(i + 1) % length]
        tiles = row_data(x, y, multiplier, forcing, width)
        p = parity(x)
        m = 1 + (multiplier - 1) * p
        require((x > 0) == (y > 0), "control keeps its stated sign")
        terminal = 0 if x > 0 else m - 2
        require(tiles[-1][-1] == terminal, "correct positive or negative terminal carry")
        next_digit = (residue(x, width + 1) - residue(x, width)) // 6**width
        require(next_digit == (0 if x > 0 else 5), "zero or five high digit")
        grid.append(tiles)
    carries = sorted({k for row in grid for tile in row for k in tile[-2:]})
    print(f"control m={multiplier} c={forcing} seed={seed}: "
          f"N={length} K={weight} H={width}, carries={carries}")
    return states, grid


def check_boundary(grid, weight, laws):
    for law in laws:
        boundary = 0
        vertical = 0
        for row in grid:
            p, q = row[0][:2]
            row_change = sum(
                weight**j * (law[("F", q, b)] - law[("F", p, a)])
                for j, (_, _, a, b, _, _) in enumerate(row)
            )
            flux = (law[("G", p, q, row[0][-2])]
                    - weight**len(row) * law[("G", p, q, row[-1][-1])])
            require(row_change == flux, "weighted row telescope")
            boundary += flux
            vertical += row_change
        require(vertical == 0 and boundary == 0, "cyclic boundary identity")


def main():
    evidence_parser(__doc__).parse_args()
    table = make_table()
    check_realizations(table)
    systems = {weight: check_system(table, weight) for weight in (1, 6)}
    for multiplier, forcing, seed, length, weight in SPECS:
        states, grid = check_cycle(multiplier, forcing, seed, length, weight)
        if multiplier == 3 and forcing in (-1, 1):
            require(all(tile in table for row in grid for tile in row),
                    "literal-table control coverage")
            for column_weight, basis in systems.items():
                check_boundary(grid, column_weight, basis)
        if (multiplier, forcing) == (3, 5):
            rational = [x / 5 for x in states]
            require(all(x.denominator == 5 and x > 0 for x in rational),
                    "genuinely nonintegral positive control")
            rational_grid = [
                row_data(x, rational[(i + 1) % length], 3, 1, 8)
                for i, x in enumerate(rational)
            ]
            require(all(tile in table for row in rational_grid for tile in row),
                    "same literal table for rational control")
            require(any(row[-1][-1] != 0 for row in rational_grid),
                    "rational control has not reached global carry extinction")
            for column_weight, basis in systems.items():
                check_boundary(rational_grid, column_weight, basis)
            print(f"rational control {seed}/5: literal +1, eight columns, "
                  "nonzero terminal carry vector, every boundary law vanishes")
    return CHECKER.finish()


if __name__ == "__main__":
    raise SystemExit(main())
