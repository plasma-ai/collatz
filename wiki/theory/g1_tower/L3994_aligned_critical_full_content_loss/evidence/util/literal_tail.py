"""Literal tail-sum and complete binary determinant cross-checks."""
from checks import require
from pathlib import Path
import json, math
HERE = Path(__file__).resolve().parent
OUTPUT = HERE.parent / 'output'
OUTPUT.mkdir(exist_ok=True)

def smith2(matrix, P):
    q = 1 << P
    a = [[z % q for z in row] for row in matrix]
    n = len(a)
    piv = []
    offset = 0
    for k in range(n):
        best = P - offset
        ii = jj = k
        for i in range(k, n):
            for j in range(k, n):
                z = a[i][j]
                v = (z & -z).bit_length() - 1 if z else P - offset
                if v < best:
                    best = v
                    ii = i
                    jj = j
                if best == 0:
                    break
            if best == 0:
                break
        require(best < P - offset, 'best < P - offset')
        if best:
            for i in range(k, n):
                for j in range(k, n):
                    a[i][j] >>= best
            offset += best
            q = 1 << P - offset
        a[k], a[ii] = (a[ii], a[k])
        for row in a:
            row[k], row[jj] = (row[jj], row[k])
        inv = pow(a[k][k], -1, q)
        for i in range(k + 1, n):
            z = a[i][k] * inv % q
            for j in range(k + 1, n):
                a[i][j] = (a[i][j] - z * a[k][j]) % q
        piv.append(offset)
    return piv

def tail(k, P):
    q = 1 << P
    total = 0
    n = 2 * k
    while True:
        E = n // 2 + ((n // 2).bit_count() % 2 if n % 2 == 0 else 1)
        j = n * (n - 1) // 2 - 2 * k * (k - 1) - k
        e = E - k + 10 * j + 38 * (n - 2 * k)
        if e >= P:
            break
        denominator = 3 ** (E - k + 8 * j + 27 * (n - 2 * k))
        c = (1 << e) * pow(denominator, -1, q) % q
        total = (total + c * (1 - 7 * (1 << 28 + 5 * n) * pow(17 * 3 ** (16 + 3 * n), -1, q))) % q
        n += 1
    return total

def four(k, P):
    q = 1 << P
    U = (1 << 10) * pow(3 ** 6, -1, q) % q
    V = (1 << 20) * pow(3 ** 16, -1, q) % q
    eta = -7 * (1 << 28) * pow(17 * 3 ** 16, -1, q) % q
    delta = (1 << 39) * pow(3 ** 28, -1, q) % q
    theta = eta * 32 * pow(27, -1, q) % q
    return ((3 - k.bit_count() % 2) * pow(3, -1, q) * (1 + eta * pow(U, k, q)) + delta * pow(V, k, q) * (1 + theta * pow(U, k, q))) % q
for k in range(1, 9):
    P = 2000
    q = 1 << P
    zeta = (1 << 40 * k + 87) * pow(3 ** (32 * k + 63), -1, q) % q
    require(tail(k, P) == (four(k, P) + zeta * tail(k + 1, P)) % q, 'tail(k, P) == (four(k, P) + zeta * tail(k + 1, P)) % q')
out = []
for B in (4, 16):
    d = 2 * B
    a = d + 1
    P = 80 * B + 85
    data = [tail(k, P) for k in range(a, a + 2 * d - 1)]
    piv = smith2([[data[i + j] for j in range(d)] for i in range(d)], P)
    expected = 30 * B * B - 12 * B - 18
    require(sum(piv) == expected, 'sum(piv) == expected')
    row = dict(B=B, d=d, a=a, precision=P, pivots=piv, complete_tail_determinant_valuation=sum(piv), source_residual_formula=expected)
    out.append(row)
    print(row, flush=True)
C0 = 7 * 2 ** 42 + 17 * 2 ** 19 * 3 ** 13 + 21 * 2 ** 18 * 3 ** 14 + 51 * 3 ** 24
require(C0 < 2 ** 47, 'C0 < 2 ** 47')
require(3 ** 12 > 2 ** 19, '3 ** 12 > 2 ** 19')
out.append(dict(C0=C0, C0_less_than_2pow47=True, log3_lower_bound='19/12', primitive_gain_upper_bound='-44*N^3/3+191*N^2/2+487*N/12-18', upper_bound_at_8_numerator_over_3=-3272))
(OUTPUT / 'press_binary_literal.json').write_text(json.dumps(out, indent=2))
