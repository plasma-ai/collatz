"""Exact local determinant and affine-operator diagnostics."""
import json
import sys
from functools import lru_cache
from math import gcd, lcm
from pathlib import Path
from util.common import C, verify
from flint import fmpq_mat, fmpz_mat
sys.set_int_max_str_digits(0)

def vp(x, prime):
    x = abs(int(x))
    if not x:
        return None
    if prime == 2:
        return C.v2(x)
    e, step, power, powers = (0, 1, prime, [])
    while x % power == 0:
        x //= power
        e += step
        powers.append((step, power))
        step *= 2
        power *= power
    for step, power in reversed(powers):
        if x % power == 0:
            x //= power
            e += step
    return e

def build(n, multiplier=3, sign=1):
    inputs, values = ([], [])
    for a in range(n + 1):
        row, den, content = C.coefficients(n, a, multiplier, sign)
        inputs.append(row + [0] * (n + 1 - len(row)))
        values.append(C.raw_value(n, a) + C.v2(den) - C.v2(content))
    V = max(values)
    rows = [[c << V - v for c in row] for row, v in zip(inputs, values)]
    return (V, inputs, rows)

def matching(table):
    n = len(table)

    @lru_cache(None)
    def solve(mask):
        i = mask.bit_count()
        if i == n:
            return (0, 1, ())
        best, count, perm = (10 ** 100, 0, ())
        for j in range(n):
            if mask >> j & 1 or table[i][j] is None:
                continue
            value, ways, tail = solve(mask | 1 << j)
            value += table[i][j]
            if value < best:
                best, count, perm = (value, ways, (j,) + tail)
            elif value == best:
                count += ways
        return (best, count, perm)
    return solve(0)

def hungarian(table, forbidden=None, dual=False):
    n = len(table)
    inf = 10 ** 50
    u, v, p, way = ([0] * (n + 1), [0] * (n + 1), [0] * (n + 1), [0] * (n + 1))
    for i in range(1, n + 1):
        p[0], j0 = (i, 0)
        minimum, used = ([inf] * (n + 1), [False] * (n + 1))
        while True:
            used[j0] = True
            i0, delta, j1 = (p[j0], inf, 0)
            for j in range(1, n + 1):
                if used[j]:
                    continue
                entry = table[i0 - 1][j - 1]
                if entry is None or forbidden == (i0 - 1, j - 1):
                    entry = inf // 2
                cur = entry - u[i0] - v[j]
                if cur < minimum[j]:
                    minimum[j], way[j] = (cur, j0)
                if minimum[j] < delta:
                    delta, j1 = (minimum[j], j)
            for j in range(n + 1):
                if used[j]:
                    u[p[j]] += delta
                    v[j] -= delta
                else:
                    minimum[j] -= delta
            j0 = j1
            if p[j0] == 0:
                break
        while True:
            j1 = way[j0]
            p[j0] = p[j1]
            j0 = j1
            if j0 == 0:
                break
    perm = [0] * n
    for j in range(1, n + 1):
        perm[p[j] - 1] = j - 1
    if dual:
        return (-v[0], perm, u[1:], v[1:])
    return (-v[0], perm)

def coefficient_test(n, multiplier=3):
    V, inputs, rows = build(n, multiplier)
    print(f'coefficients available n={n}', file=sys.stderr, flush=True)
    table = [[vp(c, multiplier) for c in row] for row in inputs]
    mixed = [table[a][k] + table[a + 1][k + 1] - table[a][k + 1] - table[a + 1][k] for a in range(n) for k in range(n) if all((x is not None for x in (table[a][k], table[a + 1][k + 1], table[a][k + 1], table[a + 1][k])))]
    det = int(fmpz_mat(inputs).det()) if n <= 14 else None
    result = dict(test='coefficient', n=n, multiplier=multiplier, det_nonzero=det != 0 if det is not None else None, det_v=vp(det, multiplier) if det is not None else None, mixed_min=min(mixed), mixed_max=max(mixed), mixed_positive=sum((x > 0 for x in mixed)), mixed_negative=sum((x < 0 for x in mixed)), zero_entries=sum((x is None for row in table for x in row)), valuation_table=table)
    value, perm, row_dual, column_dual = hungarian(table, dual=True)
    runner_up = min((hungarian(table, (i, j))[0] for i, j in enumerate(perm)))
    result.update(tropical_min=value, unique=runner_up > value, second_gap=runner_up - value, example=perm)
    verify(sum(row_dual) + sum(column_dual) == value, 'sum(row_dual) + sum(column_dual) == value')
    verify(all((row_dual[i] + column_dual[j] <= table[i][j] for i in range(n + 1) for j in range(n + 1) if table[i][j] is not None)), 'all((row_dual[i] + column_dual[j] <= table[i][j] for i in range(n + 1) for j in range(n + 1) if table[i][j] is not None))')
    normalized = []
    modulus = multiplier ** 8
    for i in range(n + 1):
        row = []
        for j in range(n + 1):
            exponent = row_dual[i] + column_dual[j]
            coefficient = inputs[i][j]
            if exponent < 0:
                coefficient *= multiplier ** (-exponent)
            else:
                verify(coefficient % multiplier ** exponent == 0, 'coefficient % multiplier ** exponent == 0')
                coefficient //= multiplier ** exponent
            row.append(coefficient % modulus)
        normalized.append(row)
    residual = int(fmpz_mat(normalized).det()) % modulus
    residue_val = vp(residual, multiplier)
    verify(residue_val is not None and residue_val < 8, 'residue_val is not None and residue_val < 8')
    if det is not None:
        verify(value + residue_val == vp(det, multiplier), 'value + residue_val == vp(det, multiplier)')
    result.update(row_dual=row_dual, column_dual=column_dual, residue_precision=8, normalized_det=residual, extra=residue_val, det_nonzero=True, det_v=value + residue_val)
    if n <= 14:
        value, ways, perm = matching(table)
        verify(value == result['tropical_min'], "value == result['tropical_min']")
        verify((ways == 1) == result['unique'], "(ways == 1) == result['unique']")
        result.update(minimizing_permutations=ways)
    print(json.dumps(result), flush=True)
    return result

def padded(rows, V):
    n = len(rows)
    generators = fmpz_mat(rows + [[1 << V if i == j else 0 for j in range(n)] for i in range(n)])
    h, trans = generators.hnf(transform=True)
    verify(trans * generators == h and abs(trans.det()) == 1, 'trans * generators == h and abs(trans.det()) == 1')
    basis = fmpz_mat([[int(h[i, j]) for j in range(n)] for i in range(h.nrows()) if any((h[i, j] for j in range(n)))])
    verify(basis.nrows() == n, 'basis.nrows() == n')
    determinant = abs(int(basis.det()))
    verify(determinant == 1 << C.v2(determinant), 'determinant == 1 << C.v2(determinant)')
    return basis

def operator_test(n):
    V, inputs, rows = build(n)
    B = padded(rows, V)
    Bi = fmpq_mat(B).inv()
    plain = fmpq_mat([[j * B[i, j] for j in range(1, n + 1)] + [0] for i in range(n + 1)]) * Bi
    euler = fmpq_mat([[j * B[i, j] for j in range(n + 1)] for i in range(n + 1)]) * Bi
    plain_den = lcm(*(int(x.denominator) for x in plain.entries()))
    euler_den = lcm(*(int(x.denominator) for x in euler.entries()))
    verify(plain_den == 1 << C.v2(plain_den), 'plain_den == 1 << C.v2(plain_den)')
    verify(euler_den == 1 << C.v2(euler_den), 'euler_den == 1 << C.v2(euler_den)')
    E = max(C.v2(plain_den), C.v2(euler_den))
    modulus = 1 << E
    constraints = [(int(x * modulus), int(y * modulus)) for x, y in zip(euler.entries(), plain.entries()) if x or y]
    costs = []
    for k in sorted(set([0, E, C.derivative_loss(n, n)] + [E * i // 16 for i in range(1, 16)])):
        if k > E:
            continue
        basis = fmpz_mat([[1, 0], [0, 1]])
        q = 1 << E - k
        for u, v in constraints:
            c = (int(basis[0, 0]) * u + int(basis[0, 1]) * v) % q
            d = (int(basis[1, 0]) * u + int(basis[1, 1]) * v) % q
            common = gcd(gcd(c, d), q)
            if common == q:
                continue
            c, d, m = (c // common, d // common, q // common)
            if c % 2:
                trans = fmpz_mat([[m, 0], [-d * pow(c, -1, m) % m, 1]])
            else:
                verify(d % 2, 'd % 2')
                trans = fmpz_mat([[1, -c * pow(d, -1, m) % m], [0, m]])
            basis = (trans * basis).hnf()
        reduced, trans = basis.lll(transform=True)
        verify(trans * basis == reduced and abs(trans.det()) == 1, 'trans * basis == reduced and abs(trans.det()) == 1')
        directions = []
        for i in range(2):
            a, b = (int(reduced[i, 0]), int(reduced[i, 1]))
            verify(all(((a * u + b * v) % q == 0 for u, v in constraints)), 'all(((a * u + b * v) % q == 0 for u, v in constraints))')
            content = gcd(a, b)
            ap, bp = (a // content, b // content)
            closure = max([0] + [max(0, C.v2(x.denominator) - C.v2(x.numerator)) for x in (ap * euler + bp * plain).entries() if x])
            directions.append(dict(a=ap, b=bp, closure=closure, norm_bits=(abs(ap) + abs(bp)).bit_length(), total_cost=closure + (abs(ap) + abs(bp)).bit_length()))
        costs.append(dict(allowed_loss=k, directions=directions))
    R, trans = B.lll(transform=True)
    verify(trans * B == R and abs(trans.det()) == 1, 'trans * B == R and abs(trans.det()) == 1')
    heights = sorted((sum((abs(int(R[i, j])) for j in range(n + 1))).bit_length() for i in range(n + 1)))
    print(json.dumps(dict(test='operator', n=n, V=V, plain_loss=C.v2(plain_den), euler_loss=C.v2(euler_den), ell=C.derivative_loss(n, n), short_heights=heights[:2], costs=costs)), flush=True)
