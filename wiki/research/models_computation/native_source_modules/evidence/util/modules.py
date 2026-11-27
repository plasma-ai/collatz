"""Exact full-native module differential, original content, and cycle controls."""
from .checks import require
from fractions import Fraction
import math
from flint import fmpq_poly as Poly, fmpz_mat

def leading(row):
    return max(((p.degree(), j) for j, p in enumerate(row)))

def basis_reduce(rows):
    rows = [[Poly(p) for p in row] for row in rows]
    steps = 0
    while leading(rows[0])[1] == leading(rows[1])[1]:
        d0, j = leading(rows[0])
        d1, _ = leading(rows[1])
        hi, lo = (0, 1) if d0 > d1 else (1, 0)
        dh, _ = leading(rows[hi])
        dl, _ = leading(rows[lo])
        factor = Poly([0] * (dh - dl) + [rows[hi][j][dh] / rows[lo][j][dl]])
        rows[hi] = [a - factor * b for a, b in zip(rows[hi], rows[lo])]
        steps += 1
        require('steps < 10000', steps < 10000)
    return rows

def reduce_pair(pair, rows):
    out = [Poly(p) for p in pair]
    pivots = {leading(row)[1]: (leading(row)[0], row) for row in rows}
    while True:
        available = [(out[j].degree(), j) for j in range(2) if out[j].degree() >= pivots[j][0]]
        if not available:
            return out
        d, j = max(available)
        dr, row = pivots[j]
        factor = Poly([0] * (d - dr) + [out[j][d] / row[j][dr]])
        out = [a - factor * b for a, b in zip(out, row)]

def coefficients(p):
    return [Fraction(str(p[i])) for i in range(p.degree() + 1)]

def order(p):
    return next((i for i in range(p.degree() + 1) if p[i]), math.inf)

def v2(n):
    n = abs(int(n))
    require('n', n)
    return (n & -n).bit_length() - 1

def native(source, a, b, length):
    states = [source]
    corrections = []
    parities = []
    for _ in range(length):
        x = states[-1]
        e = x % 2
        F = e * ((a - 1) * x + b)
        require('(x + F) % 2 == 0', (x + F) % 2 == 0)
        y = (x + F) // 2
        require('y > 0', y > 0)
        states.append(y)
        corrections.append(F)
        parities.append(e)
    require('source + sum((F << j for j, F in enumerate(corrections))) == states[-1] << length', source + sum((F << j for j, F in enumerate(corrections))) == states[-1] << length)
    return (states, corrections, parities)

def one(source, a, b, n):
    M = 2 * n - 1
    states, corrections, parities = native(source, a, b, M)
    E = Poly(corrections)
    XM = Poly([0] * M + [1])
    rows = basis_reduce([[Poly([1]), E - states[-1] * XM], [Poly([]), Poly([-2, 1]) * XM]])
    G = lambda A, P: Fraction(str(source * A(2) + P(2)))
    for A, P in rows:
        require('order(A * E - P) >= M', order(A * E - P) >= M)
        require('G(A, P) == 0', G(A, P) == 0)
    A1, P1 = rows[0]
    A2, P2 = rows[1]
    W = A1 * P2 - A2 * P1
    require('W == XM * Poly([-2, 1])', W == XM * Poly([-2, 1]))
    pair = [A2 * A1.derivative() - A1 * A2.derivative(), A2 * P1.derivative() - A1 * P2.derivative()]
    require('G(*pair) == -2 ** M', G(*pair) == -2 ** M)
    require('order(pair[0] * E - pair[1]) >= M - 1', order(pair[0] * E - pair[1]) >= M - 1)
    rem = reduce_pair(pair, rows)
    require('G(*rem) == -2 ** M', G(*rem) == -2 ** M)
    require('order(rem[0] * E - rem[1]) >= M - 1', order(rem[0] * E - rem[1]) >= M - 1)
    H = fmpz_mat([[states[i + j + 1] for j in range(n)] for i in range(n)])
    det = int(H.det())
    pivots = [leading(row)[0] for row in rows]
    require('sum(pivots) == M + 1', sum(pivots) == M + 1)
    degree = max((p.degree() for p in rem))
    if det:
        require('pivots == [n, n] and degree <= n - 1', pivots == [n, n] and degree <= n - 1)
    cc = [coefficients(p) for p in rem]
    clear = math.lcm(*(z.denominator for c in cc for z in c))
    integers = [[int(z * clear) for z in c] for c in cc]
    content = math.gcd(*(z for c in integers for z in c))
    primitive = [[z // content for z in c] for c in integers]
    t = Fraction(clear, content)
    A, P = map(Poly, primitive)
    aa, bb = (int(A(2)), int(P(2)))
    Z = source * aa + bb
    require('Z == -2 ** M * t and Z and (Z % 2 ** (M - 1) == 0)', Z == -2 ** M * t and Z and (Z % 2 ** (M - 1) == 0))
    polynomial_bill = source * sum((abs(z) << j for j, z in enumerate(primitive[0])))
    polynomial_bill += sum((abs(z) << j for j, z in enumerate(primitive[1])))
    require('polynomial_bill >= abs(Z)', polynomial_bill >= abs(Z))
    original_content = math.gcd(aa, bb)
    require('original_content', original_content)
    original_pair = [aa // original_content, bb // original_content]
    original_value = Z // original_content
    K = M - 1 - v2(original_content)
    actual_K = v2(original_value)
    original_bill = source * abs(original_pair[0]) + abs(original_pair[1])
    require('actual_K >= K and original_bill >= abs(original_value)', actual_K >= K and original_bill >= abs(original_value))
    if K >= 0:
        require('original_bill >= 1 << K', original_bill >= 1 << K)
    Q = fmpz_mat([[states[j + 1] for j in range(n)]] + [[corrections[i + j] for j in range(n)] for i in range(1, n)])
    require('int(Q.det()) == 2 ** (n - 1) * det', int(Q.det()) == 2 ** (n - 1) * det)
    hadamard_square = math.prod((sum((int(Q[i, j]) ** 2 for j in range(n))) for i in range(n)))
    require('int(Q.det()) ** 2 <= hadamard_square', int(Q.det()) ** 2 <= hadamard_square)
    return dict(source=source, map=[a, b], n=n, M=M, states=states, parities=parities, corrections=corrections, determinant=str(det), normal=bool(det), pivot_degrees=pivots, degree=degree, primitive_polynomials=primitive, clear=str(clear), content=str(content), scale=str(t), value=str(Z), polynomial_bill=str(polynomial_bill), polynomial_bill_excess_bits=math.log2(polynomial_bill) - (M - 1), norm1_bits=math.log2(sum((abs(z) for c in primitive for z in c))), original_content=str(original_content), original_pair=list(map(str, original_pair)), original_value=str(original_value), K=K, actual_K=actual_K, original_bill=str(original_bill), original_bill_excess_bits=math.log2(original_bill) - K, hadamard_bound_bits=math.log2(hadamard_square) / 2 - (n - 1) if hadamard_square else None)
