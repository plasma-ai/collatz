"""Reconstruct retained witnesses with exact arithmetic.

This is an author check, not an independent audit. It checks the polynomial
identities coefficient by coefficient, the modulo-seven derivative
obstruction, and the full sufficient integer prices on the finite fixtures.
"""

import json
import math
from fractions import Fraction
from itertools import combinations, permutations
from pathlib import Path

HERE = Path(__file__).resolve().parents[1] / 'assets' / 'filtered'


def minors_gcd_3(rows):
    if not len(rows) == 3:
        raise ValueError('Failed obligation: len(rows) == 3')
    g = 0
    for i, j, k in combinations(range(len(rows[0])), 3):
        a, b, c = (rows[0][i], rows[0][j], rows[0][k])
        d, e, f = (rows[1][i], rows[1][j], rows[1][k])
        h, l, m = (rows[2][i], rows[2][j], rows[2][k])
        g = math.gcd(g, a * (e * m - f * l) - b * (d * m - f * h) + c * (d * l - e * h))
    return abs(g)


for path in sorted(HERE.glob('derivative_*.json')):
    d = json.loads(path.read_text())
    p = d['p']
    U = d['U']
    q = Fraction(8, 9)
    bits = d['bits']
    C = {-11: 0}
    for j, x in enumerate(bits):
        C[-10 + j] = C[-11 + j] + int(x)
    uu = lambda h: h * (h - 1) // 2 + C[h] - C[0]
    if not U == [[uu(i - k) for k in d['cols']] for i in range(1, 7)]:
        raise ValueError(
            "Failed obligation: U == [[uu(i - k) for k in d['cols']] for i in range(1, 7)]"
        )
    if bits == '0011010011010':
        coefficients = {}
        for permutation in permutations(range(6)):
            degree = sum(U[i][permutation[i]] for i in range(6))
            inversions = sum(
                permutation[i] > permutation[j]
                for i in range(6)
                for j in range(i + 1, 6)
            )
            coefficients[degree] = coefficients.get(degree, 0) + (-1) ** inversions
        first = min(d for d, coefficient in coefficients.items() if coefficient)
        if coefficients[first] != 1:
            raise ValueError(
                'The all-prime full-rank pivot has lost its unit coefficient'
            )
    a = 8 * pow(9, -1, p) % p
    A = [[pow(a, e, p) for e in row] for row in U]
    D = [[e * pow(a, (e - 1) % (p - 1), p) % p for e in row] for row in U]
    for r in d['kernel_basis']:
        if not all(
            (sum((Fraction(v) * q**e for v, e in zip(r, row))) == 0 for row in U)
        ):
            raise ValueError(
                'Failed obligation: all((sum((Fraction(v) * q ** e for v, e in zip(r, row))) == 0 for row in U))'
            )
    pivot = [[q**e for e in row[:6]] for row in U]
    for j in range(6):
        k = next((k for k in range(j, 6) if pivot[k][j]))
        pivot[j], pivot[k] = (pivot[k], pivot[j])
        for k in range(j + 1, 6):
            factor = pivot[k][j] / pivot[j][j]
            pivot[k] = [a - factor * b for a, b in zip(pivot[k], pivot[j])]
    if not minors_gcd_3(d['kernel_basis']) == 1:
        raise ValueError("Failed obligation: minors_gcd_3(d['kernel_basis']) == 1")
    seen = False
    for ob in d['obstructions']:
        ell = ob['left']
        if not all(
            (sum((ell[i] * A[i][k] for i in range(6))) % p == 0 for k in range(9))
        ):
            raise ValueError(
                'Failed obligation: all((sum((ell[i] * A[i][k] for i in range(6))) % p == 0 for k in range(9)))'
            )
        f = [sum((ell[i] * D[i][k] for i in range(6))) % p for k in range(9)]
        if not f == ob['derivative_form']:
            raise ValueError("Failed obligation: f == ob['derivative_form']")
        vals = [sum((x * y for x, y in zip(f, r))) % p for r in d['kernel_basis']]
        if not vals == ob['on_kernel_basis']:
            raise ValueError("Failed obligation: vals == ob['on_kernel_basis']")
        seen |= any(vals)
    if not seen:
        raise ValueError('Failed obligation: seen')
    if 'image_basis' in d:
        L = d['image_degree']
        for R, r in zip(d['image_preimages'], d['image_basis']):
            ev = [
                sum((R[k * (L + 1) + e] * 8**e * 9 ** (L - e) for e in range(L + 1)))
                for k in range(9)
            ]
            if not ev == r:
                raise ValueError('Failed obligation: ev == r')
            for row in U:
                residual = {}
                for k, e0 in enumerate(row):
                    for e in range(L + 1):
                        value = R[k * (L + 1) + e]
                        if value:
                            residual[e0 + e] = residual.get(e0 + e, 0) + value
                if not not any(residual.values()):
                    raise ValueError('Failed obligation: not any(residual.values())')
            if not all(
                (sum((Fraction(v) * q**e for v, e in zip(r, row))) == 0 for row in U)
            ):
                raise ValueError(
                    'Failed obligation: all((sum((Fraction(v) * q ** e for v, e in zip(r, row))) == 0 for row in U))'
                )
            if (
                not sum(
                    (x * y for x, y in zip(d['obstructions'][0]['derivative_form'], r))
                )
                % 7
                == 0
            ):
                raise ValueError(
                    "Failed obligation: sum((x * y for x, y in zip(d['obstructions'][0]['derivative_form'], r))) % 7 == 0"
                )
        if not minors_gcd_3(d['image_basis']) == 7:
            raise ValueError("Failed obligation: minors_gcd_3(d['image_basis']) == 7")
    print('derivative obstruction:', bits, 'verified')
count = 0
for path in sorted(HERE.glob('free_*.json')):
    d = json.loads(path.read_text())
    rec = d['record']
    n = rec['n']
    L = rec['L']
    M = 18 * n
    eps = d['word']
    cols = d['cols']
    N = len(cols)
    R = d['R']
    C = [0]
    for x in eps:
        C.append(C[-1] + x)
    u = lambda h: h * (h - 1) // 2 + C[M + h] - C[M]
    for i in range(1, n + 1):
        residual = {}
        for k, j in enumerate(cols):
            e0 = u(i - j)
            for e in range(L + 1):
                coef = R[k * (L + 1) + e]
                if coef:
                    residual[e0 + e] = residual.get(e0 + e, 0) + coef
        if not not any(residual.values()):
            raise ValueError('Failed obligation: not any(residual.values())')
    B = max((abs(x) for x in R[n * (L + 1) :]))
    H = max((abs(x) for x in R))
    if not R[n * (L + 1)] & 1:
        raise ValueError('Failed obligation: R[n * (L + 1)] & 1')
    if not H <= B * 16 ** (L + 1):
        raise ValueError('Failed obligation: H <= B * 16 ** (L + 1)')
    if not (L <= 5 * n * n // 2 and B <= 2 ** (n * n)):
        raise ValueError('Failed obligation: L <= 5 * n * n // 2 and B <= 2 ** (n * n)')
    if not B * 144 ** (L + 1) <= 9 ** (n * n + 1) * 2 ** (16 * n * n):
        raise ValueError(
            'Failed obligation: B * 144 ** (L + 1) <= 9 ** (n * n + 1) * 2 ** (16 * n * n)'
        )
    r = [
        sum((R[k * (L + 1) + e] * 8**e * 9 ** (L - e) for e in range(L + 1)))
        for k in range(N)
    ]
    if not max((abs(x) for x in r)) <= 9 ** (n * n + 1) * 2 ** (16 * n * n):
        raise ValueError(
            'Failed obligation: max((abs(x) for x in r)) <= 9 ** (n * n + 1) * 2 ** (16 * n * n)'
        )
    if not r[n] & 1:
        raise ValueError('Failed obligation: r[n] & 1')
    count += 1
print('paid free-input polynomial witnesses:', count, 'verified')
if not count == 9:
    raise ValueError('Failed obligation: count == 9')
import flint

flint.ctx.threads = 1
d = json.loads((HERE / 'graded_tm_6.json').read_text())
eps = d['word']
cols = d['cols']
C = [0]
for x in eps:
    C.append(C[-1] + x)
u = lambda h: h * (h - 1) // 2 + C[108 + h] - C[108]
U = [[u(i - k) for k in cols] for i in range(1, 7)]
for L, want in ((35, 0), (36, 1), (37, 4)):
    nz = []
    for row in U:
        for t in range(min(row), max(row) + L + 1):
            js = [k * (L + 1) + t - e for k, e in enumerate(row) if 0 <= t - e <= L]
            if js:
                nz.append(js)
    A = flint.fmpz_mat(len(nz), 9 * (L + 1))
    for i, js in enumerate(nz):
        for j in js:
            A[i, j] = 1
    if not A.ncols() - A.rank() == want:
        raise ValueError('Failed obligation: A.ncols() - A.rank() == want')
degree, R = d['basis'][0]
if not (degree == 36 and math.gcd(*R) == 1):
    raise ValueError('Failed obligation: degree == 36 and math.gcd(*R) == 1')
if not max((abs(x) for x in R)).bit_length() == 72:
    raise ValueError('Failed obligation: max((abs(x) for x in R)).bit_length() == 72')
ev = [sum((R[k * 37 + e] * 8**e * 9 ** (36 - e) for e in range(37))) for k in range(9)]
if not math.gcd(*ev) == 1:
    raise ValueError('Failed obligation: math.gcd(*ev) == 1')
if not max((abs(x) for x in ev)).bit_length() == 184:
    raise ValueError('Failed obligation: max((abs(x) for x in ev)).bit_length() == 184')
for row in U:
    residual = {}
    for k, e0 in enumerate(row):
        for e in range(37):
            value = R[k * 37 + e]
            if value:
                residual[e0 + e] = residual.get(e0 + e, 0) + value
    if not not any(residual.values()):
        raise ValueError('Failed obligation: not any(residual.values())')
print(
    'degree-minimal TM6 generator, Mahler obstruction and failed gcd erasure verified'
)
