"""Exact polynomial modules, useful binary classes and complete source pairs.

The retained bases are certified saturated by Smith form. No discovery LLL
or private input is needed. Local thresholds use a separate HNF membership
test, and source valuations are read from the original complete dyadic sum.
"""

from __future__ import annotations

import itertools
import json
import math
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path

from flint import fmpq, fmpq_mat, fmpq_poly, fmpz_mat, fmpz_poly

from .checks import require

BASE = Path(__file__).resolve().parents[1] / 'assets'
Q = F(1024, 6561)
Z = F(2**38, 3**27)
CASES = {(4, 8, 7, D) for D in (8, 10, 11, 12, 16)} | {(4, 6, 9, 14)}
EXPECTED = {
    (4, 8, 7, 8): (5, 156, 391, 2040, 3014, 2037, 1278),
    (4, 8, 7, 10): (15, 153, 384, 2041, 2339, 2037, 1278),
    (4, 8, 7, 11): (20, 153, 384, 2040, 2261, 2037, 1278),
    (4, 8, 7, 12): (25, 152, 380, 2041, 2219, 2037, 1278),
    (4, 8, 7, 16): (45, 152, 380, 2041, 2230, 2037, 1278),
    (4, 6, 9, 14): (17, 76, 114, 2198, 2426, 2194, 1485),
}


def choose2(k: int) -> int:
    """Return the quadratic exponent."""
    return k * (k - 1) // 2


def v2(x: F | int) -> int:
    """Return the exact binary valuation of a nonzero rational."""
    x = F(x)
    require(x != 0, 'valuation argument is nonzero')
    a, b = abs(x.numerator), x.denominator
    return (a & -a).bit_length() - (b & -b).bit_length()


@lru_cache(None)
def source(length: int) -> tuple[list[F], list[F], list[F]]:
    """Construct both complete source components and every head."""
    h, w, heads = [], [], [F(0)]
    E = 0
    for k in range(length):
        E += k.bit_count() % 2
        N = 7 * 2 ** (5 * k + 28) - 51 * 3 ** (3 * k + 15)
        require(N > 0 and N % 5 == 0, 'complete numerator quotient')
        hk = F(2 ** (38 * k + E) * (N // 5), 3 ** (30 * k + E + 15))
        h.append(hk)
        w.append(hk / Z**k)
        heads.append(heads[-1] + Q ** choose2(k) * hk)
    return h, w, heads


@lru_cache(None)
def original(bits: int) -> int:
    """Resolve the original modulo a certified binary precision."""
    modulus = 1 << bits
    total, E, k = 0, 0, 0
    while True:
        E += k.bit_count() % 2
        A = 10 * choose2(k) + 38 * k + E
        if bits <= A:
            break
        B = 8 * choose2(k) + 30 * k + E + 15
        N = (7 * 2 ** (5 * k + 28) - 51 * 3 ** (3 * k + 15)) // 5
        total = (total + pow(2, A, modulus) * N * pow(3, -B, modulus)) % modulus
        k += 1
    # The deposit valuations increase strictly; every omitted term vanishes.
    return (
        -(35 + 2**11 * pow(3, -7, modulus) * total) * pow(27, -1, modulus)
    ) % modulus


def flatten(polynomials: list[list[str]], d: int, D: int) -> list[int]:
    """Validate and flatten an integral polynomial tuple."""
    require(len(polynomials) == d + 1, 'polynomial tuple width')
    result = []
    for raw in polynomials:
        coefficients = [F(x) for x in raw]
        require(all(x.denominator == 1 for x in coefficients), 'integral coefficients')
        require(len(coefficients) <= D + 1, 'polynomial degree cap')
        result.extend(
            [int(x) for x in coefficients] + [0] * (D + 1 - len(coefficients))
        )
    return result


def equations(n: int, d: int, J: int, D: int) -> fmpz_mat:
    """Construct all coefficient equations with whole row denominators."""
    _, w, _ = source(J + n + d + 1)
    result = []
    for t in range(n):
        row = w[J + t : J + t + d + 1]
        den = math.lcm(*(x.denominator for x in row))
        row = [int(x * den) for x in row]
        content = math.gcd(*row)
        row = [x // content for x in row]
        for e in range(D + t * d + 1):
            equation = [0] * ((d + 1) * (D + 1))
            for j in range(d + 1):
                ell = e - t * j
                if 0 <= ell <= D:
                    equation[j * (D + 1) + ell] = row[j]
            if any(equation):
                result.append(equation)
    return fmpz_mat(result)


def evaluated(v: list[int], d: int, D: int) -> list[F]:
    """Evaluate the tuple and undo its complete column scaling."""
    values = []
    for j in range(d + 1):
        p = v[j * (D + 1) : (j + 1) * (D + 1)]
        values.append(sum(F(c) * Q**ell for ell, c in enumerate(p)) * Z ** (-j))
    return values


def image_basis(Y: list[list[int]], s: int) -> fmpz_mat:
    """Compute the image after adjoining a binary coordinate lattice."""
    k = len(Y[0])
    H = fmpz_mat(
        Y + [[2**s if i == j else 0 for j in range(k)] for i in range(k)]
    ).hnf()
    rows = [
        [int(H[i, j]) for j in range(k)]
        for i in range(H.nrows())
        if any(H[i, j] for j in range(k))
    ]
    require(len(rows) == k, 'augmented local image rank')
    return fmpz_mat(rows)


def useful_at(Y: list[list[int]], s: int) -> bool:
    """Test the prescribed binary class by exact HNF membership."""
    if s < 0:
        return False
    inverse = fmpq_mat(image_basis(Y, s + 1)).inv()
    for bits in itertools.product((0, 1), repeat=len(Y[0]) - 1):
        coordinates = fmpq_mat([[2**s] + [2**s * bit for bit in bits]]) * inverse
        if all(coordinates[0, j].denominator == 1 for j in range(coordinates.ncols())):
            return True
    return False


def check_pair(
    rec: dict[str, object], n: int, d: int, J: int, D: int, A: fmpz_mat
) -> tuple[int, int]:
    """Reconstruct a formal witness and its whole primitive source pair."""
    v = flatten(rec['polynomials'], d, D)
    require(
        A * fmpz_mat([v]).transpose() == fmpz_mat(A.nrows(), 1),
        'complete polynomial relation',
    )
    require(
        max(abs(c).bit_length() for c in v) == rec['coefficient_bits'],
        'polynomial coefficient height',
    )
    lam = evaluated(v, d, D)
    den = math.lcm(*(x.denominator for x in lam))
    integers = [int(x * den) for x in lam]
    content = math.gcd(*integers)
    require(content > 0, 'nonzero specialization')
    primitive = [x // content for x in integers]
    saved = list(map(int, rec['integer_kernel']))
    require(
        primitive == saved or primitive == [-x for x in saved],
        'primitive kernel specialization',
    )
    require(
        primitive[n] % 2 == 1 and rec['lambda_n_v2'] == 0,
        'actual useful binary direction',
    )
    h, _, heads = source(J + n + d + 1)
    for t in range(n):
        require(
            sum(primitive[j] * Q ** (t * j) * h[J + t + j] for j in range(d + 1)) == 0,
            'original integer cancellation row',
        )
    mu = [x * Q ** (-choose2(j) - J * j) for j, x in enumerate(primitive)]
    U = sum(mu)
    V = sum(mu[j] * heads[J + j] for j in range(d + 1))
    raw = [27 * U, 35 * U + F(2**11, 3**7) * V]
    denominator = math.lcm(*(x.denominator for x in raw))
    pair = [int(x * denominator) for x in raw]
    pair_content = math.gcd(*pair)
    require(pair_content > 0, 'nonzero complete pair')
    pair = [x // pair_content for x in pair]
    a, b = map(int, rec['pair'])
    require(
        pair == [a, b] or pair == [-a, -b], 'entire denominator and individual pair gcd'
    )
    require(math.gcd(a, b) == 1 and abs(a) > 1, 'ordinary integer nonzero guard')
    require(rec['integer_nonzero_guard'], 'retained guard')
    require(
        max(abs(a), abs(b)).bit_length() == rec['height'],
        'primitive coefficient height',
    )
    bits = rec['K'] + 2
    residue = (a * original(bits) + b) % (1 << bits)
    require(residue != 0 and v2(residue) == rec['K'], 'exact original source precision')
    require(rec['margin'] == rec['K'] - rec['height'], 'complete coefficient margin')
    return rec['K'], rec['height']


def case(item: dict[str, object]) -> dict[str, object]:
    """Certify one complete module and both retained useful forms."""
    key = tuple(item[x] for x in ('n', 'd', 'J', 'D'))
    n, d, J, D = key
    data = json.loads((BASE / item['module']).read_text())
    witnesses = json.loads((BASE / item['witnesses']).read_text())
    require(tuple(data[x] for x in ('n', 'd', 'J', 'D')) == key, 'module parameters')
    require(
        tuple(witnesses[x] for x in ('n', 'd', 'J', 'D')) == key, 'witness parameters'
    )
    B = fmpz_mat([flatten(p, d, D) for p in data['polynomials']])
    A = equations(n, d, J, D)
    rank = B.nrows()
    require(
        A * B.transpose() == fmpz_mat(A.nrows(), rank),
        'every coefficient basis relation',
    )
    require(A.rank() + rank == B.ncols(), 'full rational coefficient kernel')
    smith = B.snf()
    require(
        all(smith[i, i] == 1 for i in range(rank)),
        'saturated integer coefficient basis',
    )
    rows = [[int(B[i, j]) for j in range(B.ncols())] for i in range(rank)]
    Y = []
    multiplier = 2 ** (38 * d) * 6561**D
    for row in rows:
        ev = [x * multiplier for x in evaluated(row, d, D)]
        require(
            all(x.denominator == 1 for x in ev), 'whole evaluation denominator clearing'
        )
        Y.append([int(x) for x in ev[n:]])
    require(
        min(v2(x) for row in Y for x in row if x) == 0, 'initial binary normalization'
    )
    require(fmpz_mat(Y).rank() == d + 1 - n, 'evaluated rational kernel rank')
    s = data['local_threshold']
    require(useful_at(Y, s) and not useful_at(Y, s - 1), 'least useful binary grade')
    det = abs(int(image_basis(Y, s).det()))
    require(det > 0 and det & (det - 1) == 0, 'binary augmented image index')
    index = s * (d + 1 - n) - (det.bit_length() - 1)
    require(index == data['index_bits'], 'exact coefficient intersection index')
    H, T = fmpz_mat(Y).hnf(transform=True)
    zeros = [i for i in range(rank) if not any(H[i, j] for j in range(H.ncols()))]
    lower = equations(n, d, J, D - 1)
    for i in zeros:
        v = [
            sum(int(T[i, k]) * rows[k][j] for k in range(rank))
            for j in range(B.ncols())
        ]
        quotient = []
        for j in range(d + 1):
            p = fmpq_poly(v[j * (D + 1) : (j + 1) * (D + 1)])
            q, remainder = divmod(p, fmpq_poly([-1024, 6561]))
            require(
                not remainder and q.denom() == 1,
                'integral specialization-factor quotient',
            )
            quotient.extend([int(x) for x in q.coeffs()] + [0] * (D - len(q.coeffs())))
        require(
            lower * fmpz_mat([quotient]).transpose() == fmpz_mat(lower.nrows(), 1),
            'quotient retains every polynomial relation',
        )
    coefficient = check_pair(witnesses['coefficient'], n, d, J, D, A)
    image = check_pair(witnesses['image'], n, d, J, D, A)
    actual = (rank, s, index, *coefficient, *image)
    require(actual == EXPECTED[key], 'complete retained finite table')
    return {'parameters': key, 'table': actual, 'zero_quotients': len(zeros)}


def determinant(matrix: list[list[fmpz_poly]]) -> fmpz_poly:
    """Compute an exact polynomial determinant by fraction-free elimination."""
    matrix = [row[:] for row in matrix]
    previous = fmpz_poly([1])
    sign = 1
    for k in range(len(matrix) - 1):
        if not matrix[k][k]:
            swap = next(i for i in range(k + 1, len(matrix)) if matrix[i][k])
            matrix[k], matrix[swap] = matrix[swap], matrix[k]
            sign = -sign
        pivot = matrix[k][k]
        for i in range(k + 1, len(matrix)):
            for j in range(k + 1, len(matrix)):
                numerator = matrix[i][j] * pivot - matrix[i][k] * matrix[k][j]
                matrix[i][j], remainder = divmod(numerator, previous)
                require(not remainder, 'exact polynomial Bareiss division')
        previous = pivot
    return sign * matrix[-1][-1]


def formal_order_control() -> list[int]:
    """Check the auxiliary nonunit specialization counterexample."""
    n = 4
    X = fmpz_poly([0, 1])
    terms = [(3 - k.bit_count() % 2) * X ** choose2(k) for k in range(2 * n)]
    matrix = [[terms[k - j] for j in range(n + 1)] for k in range(n, 2 * n)]
    cofactors = [
        (-1) ** j * determinant([row[:j] + row[j + 1 :] for row in matrix])
        for j in range(n + 1)
    ]
    content = fmpz_poly([])
    for p in cofactors:
        content = content.gcd(p)
    normalized = [p // content for p in cofactors]
    deviations = []
    for p in normalized:
        order = next(i for i, c in enumerate(p.coeffs()) if c)
        q = fmpq_poly(p)(fmpq(1024, 6561))
        deviations.append(v2(F(int(q.numerator), int(q.denominator))) - 10 * order)
    require(deviations == [0, 1, 2, 3, 4], 'nonunit formal-order correction control')
    return deviations


def replay() -> dict[str, object]:
    """Replay the complete finite domain and its exact margin controls."""
    manifest = json.loads((BASE / 'polynomial_manifest.json').read_text())
    keys = [tuple(item[x] for x in ('n', 'd', 'J', 'D')) for item in manifest]
    require(
        set(keys) == CASES and len(keys) == len(CASES),
        'six polynomial cases without duplicates',
    )
    result = [case(item) for item in manifest]
    require(
        sum(row['zero_quotients'] for row in result) == 99,
        'complete zero-evaluation quotient domain',
    )
    control = formal_order_control()
    require(3**41 < 2**65 and 3**3 < 2**5, 'exact logarithm comparisons')
    require(
        F(1645, 16) - F(6297, 100) * F(65, 41) == F(9781, 3280),
        'conditional useful-coefficient margin',
    )
    return {'cases': result, 'nonunit_order_control': control}
