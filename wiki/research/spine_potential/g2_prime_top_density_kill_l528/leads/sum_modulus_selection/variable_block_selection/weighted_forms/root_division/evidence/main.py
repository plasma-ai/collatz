"""Exact finite evidence for L783 and the retained full bounded kernel.

Domain: every 3r-bit prefix for r=1,2,3, named r=4,8 controls, and the
retained r=128 basis. Integers, Fraction, and exact FLINT matrices only.
From the repository root: uv run --no-sync python -O <this path>.
Expected runtime a few seconds. --quick omits the r=3 grid,
but checks the full retained basis. No files are written. Required
inputs are this folder's assets/centered_basis.json and the existing
weighted_forms/evidence/assets/normal_plane_obstruction.json. These
checks prove no unbounded closure or height assertion.
"""

from __future__ import annotations

import json
from fractions import Fraction as F
from itertools import product
from math import gcd, lcm
from pathlib import Path

from flint import fmpz_mat, nmod_mat

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
WEIGHTED = HERE.parent.parent
X = F(512, 729)


def require(ok: bool, message: str) -> None:
    """Construction guards remain effective under Python -O."""
    if not ok:
        raise ArithmeticError(message)


def counts(bits: tuple[int, ...] | list[int]) -> list[int]:
    s = [0]
    for bit in bits:
        require(bit in (0, 1), 'nonbinary prefix')
        s.append(s[-1] + bit)
    return s


def centered_data(bits: tuple[int, ...], r: int) -> tuple:
    require(r >= 1 and len(bits) >= 3 * r, 'short prefix or invalid level')
    s = counts(bits)
    d = 2 * r
    a = d + (r + 1) // 2
    m = min(s[a - k] - s[d - k] for k in range(d + 1))
    lift = [2 ** (s[a] - s[a - k]) * 3 ** (s[a - k] - m) for k in range(d + 1)]
    indices = sorted(range(d + 1, 3 * r + 1), key=lambda j: (abs(j - a), j))
    rows = []
    for j in indices:
        h = j - a
        row = []
        for k in range(d + 1):
            e = s[j - k] - s[a - k]
            row.append(2**e * 3 ** (h - e) if h >= 0 else 2 ** (-h + e) * 3 ** (-e))
        rows.append(row)
    return s, lift, [F(2, 3) ** j for j in s], rows, a, m, indices


def primitive(vector: list[F] | list[int]) -> list[int]:
    scale = lcm(*(F(q).denominator for q in vector))
    result = [int(F(q) * scale) for q in vector]
    common = gcd(*result)
    require(common != 0, 'zero purported basis vector')
    return [q // common for q in result]


def nullspace(rows: list[list[int | F]], width: int) -> list[list[int]]:
    """Small exact rational kernels, with integral primitive generators."""
    a = [[F(x) for x in row] for row in rows]
    pivots = []
    for j in range(width):
        pivot = next((i for i in range(len(pivots), len(a)) if a[i][j]), None)
        if pivot is None:
            continue
        h = len(pivots)
        a[h], a[pivot] = a[pivot], a[h]
        value = a[h][j]
        a[h] = [x / value for x in a[h]]
        for i in range(len(a)):
            if i != h and a[i][j]:
                value = a[i][j]
                a[i] = [x - value * y for x, y in zip(a[i], a[h], strict=True)]
        pivots.append(j)
    result = []
    for j in range(width):
        if j in pivots:
            continue
        v = [F(0)] * width
        v[j] = F(1)
        for i, p in enumerate(pivots):
            v[p] = -a[i][j]
        result.append(primitive(v))
    return result


def combine(columns: list[list[int]], coefficients: list[int]) -> list[int]:
    return [
        sum(a * col[j] for a, col in zip(coefficients, columns, strict=True))
        for j in range(len(columns[0]))
    ]


def pair(u: list[int], lift: list[int], b: list[F]) -> tuple[list[int], list[int]]:
    q = [x * y for x, y in zip(u, lift, strict=True)]
    p = [sum((q[k] * b[j - k] for k in range(j + 1)), F(0)) for j in range(len(q))]
    require(all(v.denominator == 1 for v in p), 'nonintegral truncated numerator')
    return q, [int(v) for v in p]


def cleared(poly: list[int]) -> int:
    d = len(poly) - 1
    return sum(c * 512**k * 729 ** (d - k) for k, c in enumerate(poly))


def divide(poly: list[int], constant: int = -512) -> list[int]:
    """Exact division by 729X+constant, with fixed-length padding."""
    a = list(poly)
    result = [0] * len(poly)
    for j in range(len(poly) - 1, 0, -1):
        require(a[j] % 729 == 0, 'nonintegral polynomial quotient')
        result[j - 1] = a[j] // 729
        a[j - 1] -= constant * result[j - 1]
    require(a[0] == 0, 'nonzero polynomial remainder')
    return result


def check_division(checker: Checker, u: list[int], data: tuple) -> list[int]:
    _, lift, b, rows, _, _, _ = data
    q, p = pair(u, lift, b)
    checker.check('joint-root input', cleared(q) == cleared(p) == 0)
    q1, p1 = divide(q), divide(p)
    checker.check(
        'centered factors survive',
        all(c % z == 0 for c, z in zip(q1, lift, strict=True)),
    )
    v = [c // z for c, z in zip(q1, lift, strict=True)]
    checker.check(
        'quotient stays in order kernel',
        all(sum(a * z for a, z in zip(row, v, strict=True)) == 0 for row in rows),
    )
    checker.check(
        'quotient numerator is the direct convolution', pair(v, lift, b) == (q1, p1)
    )
    checker.check(
        'degree and norm contraction',
        v[-1] == 0 and 217 * max(map(abs, v)) <= max(map(abs, u)),
    )
    return v


def source_prefix() -> tuple[int, ...]:
    asset = WEIGHTED / 'evidence' / 'assets' / 'normal_plane_obstruction.json'
    bits = tuple(map(int, json.loads(asset.read_text())['eta_prefix']))
    require(len(bits) == 511 and set(bits) <= {0, 1}, 'retained source domain')
    return bits


def positive_anchor(bits: tuple[int, ...]) -> int:
    parity = [a for bit in bits for depth in (2 + bit, 2, 2) for a in [1] * depth + [0]]
    carry, odds = 0, 0
    for j, bit in enumerate(parity):
        carry = 3**bit * carry + bit * 2**j
        odds += bit
    modulus = 2 ** len(parity)
    return (-carry * pow(3**odds, -1, modulus)) % modulus + 1


def literal_end(checker: Checker, bits: tuple[int, ...], start: int) -> int:
    z = start
    for bit in bits:
        for depth in (2 + bit, 2, 2):
            checker.check('actual individual depth', z % 2 ** (depth + 1) == 2**depth)
            next_z = F(3**depth * z + 2**depth, 2 ** (depth + 1))
            require(
                next_z.denominator == 1 and next_z > 0, 'nonliteral finite cylinder'
            )
            z = int(next_z)
    return z


def check_small(checker: Checker, quick: bool) -> None:
    total = 0
    for r in range(1, 3 if quick else 4):
        for bits in product((0, 1), repeat=3 * r):
            data = centered_data(bits, r)
            _, lift, b, rows, _, _, _ = data
            basis = nullspace(rows, 2 * r + 1)
            pairs = [pair(u, lift, b) for u in basis]
            checker.check(
                'small kernel dimension',
                len(basis) == 2 * r + 1 - fmpz_mat(rows).rank(),
            )
            images = [[cleared(v[i]) for v in pairs] for i in range(2)]
            for c in nullspace(images, len(basis)):
                check_division(checker, combine(basis, c), data)
            total += 1
    checker.check('complete binary prefix grid', total == (72 if quick else 584))
    for r in (4, 8):
        bits = tuple((k * k + k // 3) % 2 for k in range(3 * r))
        data = centered_data(bits, r)
        _, lift, b, rows, _, _, _ = data
        basis = nullspace(rows, 2 * r + 1)
        pairs = [pair(u, lift, b) for u in basis]
        images = [[cleared(v[i]) for v in pairs] for i in range(2)]
        for c in nullspace(images, len(basis)):
            check_division(checker, combine(basis, c), data)


def check_controls(checker: Checker) -> None:
    bits = tuple(map(int, '010110010111'))
    data = centered_data(bits, 4)
    _, lift, b, rows, _, _, _ = data
    z0 = positive_anchor(bits)
    checker.check('literal control anchor', z0 == 25738886378948030944696877851416572)
    literal_end(checker, bits, z0)
    u = [-1024, 3211, -434, -2187, -1024, 1458, 0, 0, 0]
    v = check_division(checker, u, data)
    checker.check('literal quotient witness', v == [2, -2, -2, 0, 2, 0, 0, 0, 0])
    q, p = pair(v, lift, b)
    residual = (217 - 128 * z0) * cleared(q) - 217 * cleared(p)
    checker.check(
        'trapped hyperplane is not division closed',
        residual == -39729884127765366980056959891688430104523894316294579507167232,
    )
    checker.check(
        'control normal index',
        fmpz_mat(
            [[int(3 ** sum(bits) * b[i + j + 1]) for j in range(6)] for i in range(6)]
        ).rank()
        == 6,
    )
    basis = nullspace(rows, 9)
    h = 9**16 * 3**16
    checker.check(
        'true bounded span is full in the control',
        len(basis) == 5 and all(max(map(abs, w)) <= h for w in basis),
    )
    pairs = [pair(w, lift, b) for w in basis]
    images = [(217 - 128 * z0) * cleared(q) - 217 * cleared(p) for q, p in pairs]
    checker.check('chosen trapped hyperplane is proper', any(images))
    qroots = nullspace([[cleared(q) for q, _ in pairs]], len(basis))
    one_sided = next(
        combine(basis, c)
        for c in qroots
        if cleared(pair(combine(basis, c), lift, b)[1])
    )
    q, p = pair(one_sided, lift, b)
    checker.check('one-sided root control', cleared(q) == 0 and cleared(p) != 0)
    divide(q)
    try:
        divide(p)
    except ArithmeticError:
        rejected = True
    else:
        rejected = False
    checker.check('nonroot numerator cannot divide', rejected)
    checker.check(
        'one-sided control pays threshold',
        max(map(abs, one_sided)) * 9**2 * 3**56 >= 2**125,
    )
    try:
        divide(pair(u, lift, b)[0], constant=512)
    except ArithmeticError:
        rejected = True
    else:
        rejected = False
    checker.check('wrong factor sign is detected', rejected)
    checker.check(
        'root threshold base comparison',
        1025**18 * 3 ** (18 * 512) < 2 ** (29 * 512 + 9),
    )
    checker.check('root threshold monotonicity', 1027**18 * 3**18 < 1025**18 * 2**29)


def check_basis(checker: Checker) -> None:
    asset = json.loads((HERE / 'assets' / 'centered_basis.json').read_text())
    r = asset['r']
    require(r == 128, 'wrong retained level')
    bits = source_prefix()
    data = centered_data(bits, r)
    s, lift, b, rows, a, _, indices = data
    basis = asset['basis']
    d, n = 2 * r, 2 * r + 1
    require(
        len(basis) == r + 1
        and all(len(u) == n and all(type(v) is int for v in u) for u in basis),
        'basis dimensions or noninteger data',
    )
    matrix = fmpz_mat(basis)
    checker.check('source row ordering', indices == asset['row_order'])
    checker.check(
        'every retained row is in the exact kernel',
        fmpz_mat(rows) * matrix.transpose() == fmpz_mat(r, r + 1),
    )
    checker.check(
        'full rational kernel dimensions',
        nmod_mat(rows, 101).rank() == r and nmod_mat(basis, 101).rank() == r + 1,
    )
    maximum = max(abs(v) for u in basis for v in u)
    checker.check(
        'retained actual integral height', maximum == asset['max_coordinate'] == 332262
    )
    checker.check(
        'every centered forcing box',
        all(maximum <= n ** (4 * p) * 3 ** (p * r) for p in range(1, 5)),
    )
    normal = asset['normal_index']
    require(normal == 192 and asset['normal_modulus'] == 101, 'normal-index domain')
    ratio = 2 * pow(3, -1, 101) % 101
    hankel = nmod_mat(
        [[pow(ratio, s[i + j + 1], 101) for j in range(normal)] for i in range(normal)],
        101,
    )
    checker.check(
        'normal-index certificate', int(hankel.det()) == asset['normal_residue'] == 9
    )
    checker.check(
        'normal-index alignment', (2 * normal + 1) // 3 == r and d - normal + 1 == 65
    )

    numerator_map = []
    for k in range(n):
        row = []
        for j in range(n):
            value = lift[k] * b[j - k] if j >= k else F(0)
            require(value.denominator == 1, 'uncleared numerator coefficient')
            row.append(int(value))
        numerator_map.append(row)
    numerators = matrix * fmpz_mat(numerator_map)
    values = []
    for i, u in enumerate(basis):
        q = [lift[k] * u[k] for k in range(n)]
        p = [int(numerators[i, j]) for j in range(n)]
        values.append((cleared(q), cleared(p)))
        for j in (0, r, d):
            direct = sum((q[k] * b[j - k] for k in range(j + 1)), F(0))
            checker.check('direct numerator convolution', p[j] == direct)
    i, j = asset['evaluation_indices']
    require((i, j) == (0, 1), 'retained evaluated rows')
    q0, p0 = values[i]
    q1, p1 = values[j]
    checker.check('nonzero evaluated determinant', q0 * p1 - q1 * p0 != 0)
    common = gcd(q0, q1)
    require(common != 0, 'missing evaluation pivot')
    w = [(q1 * u - q0 * v) // common for u, v in zip(basis[i], basis[j], strict=True)]
    checker.check(
        'large relation has a nonzero numerator', (q1 * p0 - q0 * p1) // common != 0
    )
    checker.check(
        'relation denominator root checked directly',
        cleared([lift[k] * w[k] for k in range(n)]) == 0,
    )
    threshold_num, threshold_den = 2 ** (29 * r + 9), n**2 * 3 ** (14 * r)
    checker.check(
        'all-vector threshold is nontrivial here',
        2**864 * threshold_den < threshold_num,
    )
    checker.check(
        'one-sided relation meets its necessary height',
        max(map(abs, w)) * threshold_den >= threshold_num,
    )
    checker.check(
        'smaller full-span box is below threshold',
        n**4 * 3**r * threshold_den < threshold_num,
    )

    finite_bits = bits[: 3 * r + 1]
    z0 = positive_anchor(finite_bits)
    end = literal_end(checker, finite_bits, z0)
    partial, weight = F(1), F(1)
    for bit in finite_bits:
        weight *= X * F(2, 3) ** bit
        partial += weight
    seed = 217 - 128 * z0
    checker.check(
        'finite seed telescope with all counts',
        seed == 217 * partial - 128 * weight * end,
    )
    for index in (i, j):
        value = seed * values[index][0] - 217 * values[index][1]
        require(value != 0, 'chosen finite-cylinder functional unexpectedly zero')
        valuation = (abs(value) & -abs(value)).bit_length() - 1
        checker.check(
            'actual finite endpoint valuation', valuation >= 27 * r + 9 + s[a]
        )
    checker.check(
        'finite prescribed-prefix anchor bound',
        (128 * 2**839 + 434) * threshold_den * maximum < threshold_num,
    )
    mutated = list(basis[0])
    mutated[0] += 1
    checker.check(
        'coefficient mutation is detected',
        any(sum(a * z for a, z in zip(row, mutated, strict=True)) for row in rows),
    )
    print(
        'r=128: 129 independent integral vectors, max coordinate 332262; normal index 192; evaluation rank two.'
    )


def main() -> int:
    args = evidence_parser(__doc__).parse_args()
    checker = Checker(quiet=True)
    check_small(checker, args.quick)
    check_controls(checker)
    check_basis(checker)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
