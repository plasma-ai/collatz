"""Exact Newton diagonalization and derivative-content accounting.

The entry point rebuilds the complete-source witnesses with
derivative_price.py before this module reads them from disposable output.
No finite residual-content observation is an all-order bound.
"""
from proof_checks import require, checker
import itertools
import json
import math
import sys
from pathlib import Path
from flint import fmpq, fmpq_mat, fmpq_poly, fmpz
if hasattr(sys, 'set_int_max_str_digits'):
    sys.set_int_max_str_digits(0)
HERE = Path(__file__).resolve().parent
OUTPUT = HERE.parent / 'output'
LAM = fmpq(3 ** 32, 2 ** 40)

def vp(n, p):
    n = abs(fmpz(n))
    require(n, 'n')
    lo, hi = (0, 1)
    while n % fmpz(p) ** hi == 0:
        lo, hi = (hi, 2 * hi)
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if n % fmpz(p) ** mid == 0:
            lo = mid
        else:
            hi = mid
    return lo

def sixfree(n):
    n = abs(int(n))
    return n // (2 ** vp(n, 2) * 3 ** vp(n, 3))

def F(r):
    return math.prod(((3 ** (32 * d) - 2 ** (40 * d)) ** (r - d) for d in range(1, r)))

def qbinom(n, k):
    table = [[fmpq(0)] * (n + 1) for _ in range(n + 1)]
    for j in range(n + 1):
        table[j][0] = table[j][j] = fmpq(1)
        for i in range(1, j):
            table[j][i] = table[j - 1][i - 1] + LAM ** i * table[j - 1][i]
    return table[n][k]

def diagonalization(N):
    h = fmpq_poly([1])
    fs, values, newton_rows = ([], [], [])
    for i in range(N):
        fi = h(LAM ** i)
        fs.append(fi)
        newton_rows.extend([h[k] for k in range(N)])
        for j in range(N):
            z = h(LAM ** j) / fi
            require(z == (qbinom(j, i) if j >= i else 0), 'z == (qbinom(j, i) if j >= i else 0)')
            require(sixfree(int(z.q)) == 1, 'sixfree(int(z.q)) == 1')
            values.append(z)
        h *= fmpq_poly([-LAM ** i, 1])
    U = fmpq_mat(N, N, newton_rows)
    G = fmpq_mat(N, N, [LAM ** (i * j) for i in range(N) for j in range(N)])
    W = fmpq_mat(N, N, values)
    diagonal = fmpq_mat(N, N, [fs[i] if i == j else 0 for i in range(N) for j in range(N)])
    require(U.det() == W.det() == 1, 'U.det() == W.det() == 1')
    require(U * G == diagonal * W, 'U * G == diagonal * W')
    for r in range(1, N + 1):
        z = math.prod(fs[:r])
        require(sixfree(int(z.p)) == F(r), 'sixfree(int(z.p)) == F(r)')
        if N <= 5:
            divisor = 0
            for rows in itertools.combinations(range(N), r):
                for cols in itertools.combinations(range(N), r):
                    d = fmpq_mat(r, r, [G[i, j] for i in rows for j in cols]).det()
                    if d:
                        require(sixfree(int(d.q)) == 1, 'sixfree(int(d.q)) == 1')
                        divisor = math.gcd(divisor, sixfree(int(d.p)))
            require(divisor == F(r), 'divisor == F(r)')
    return dict(N=N, exact_matrix_equivalence=True, all_minors_checked=N <= 5)

def prices(N):
    rec = json.loads(OUTPUT.joinpath(f'derivative_N{N}.json').read_text())
    C6 = int(rec['raw']['odd_content'])
    original = list(map(int, rec['raw']['primitive_coefficients']))
    leading_raw = C6 * original[-1]
    leading_log = math.log2(leading_raw)
    rows = []
    for row in rec['derivatives']:
        r, d = (row['order'], row['degree'])
        g = int(row['gcd'])
        coefficient = [math.comb(k, r) * original[k] for k in range(r, N + 1)]
        require(math.gcd(*coefficient) == g, 'math.gcd(*coefficient) == g')
        require(all((C6 * c % F(r) == 0 for c in coefficient)), 'all((C6 * c % F(r) == 0 for c in coefficient))')
        dividend = C6 * int(row['gcd_six_free'])
        require(dividend % F(r) == 0, 'dividend % F(r) == 0')
        residual = dividend // F(r)
        require(sixfree(math.comb(N, r)) * (F(N) // F(r)) % residual == 0, 'sixfree(math.comb(N, r)) * (F(N) // F(r)) % residual == 0')
        primitive = list(map(int, row['coefficients']))
        roots_norm = math.log2(sum(primitive)) - math.log2(primitive[-1])
        require(2 ** d * primitive[-1] < sum(primitive) < 2 ** (2 * d) * primitive[-1], '2 ** d * primitive[-1] < sum(primitive) < 2 ** (2 * d) * primitive[-1]')
        V = row['H'] + row['gcd_two']
        predicted = V - leading_log + row['gcd_three'] * math.log2(3) + math.log2(F(r)) + math.log2(residual) - math.log2(math.comb(N, r)) - roots_norm
        require(math.comb(N, r) * leading_raw == C6 * g * primitive[-1], 'math.comb(N, r) * leading_raw == C6 * g * primitive[-1]')
        require(sum(primitive) > 2 ** row['H'], "sum(primitive) > 2 ** row['H']")
        rows.append(dict(order=r, degree=d, residual_content=str(residual), residual_bits=math.log2(residual), mandatory_content_bits=math.log2(F(r)), gain=row['gain'], exact_gain_negative=True, source_valuation_before_two_content=V, price_identity_error=predicted - row['gain']))
    require(sixfree(leading_raw) == F(N), 'sixfree(leading_raw) == F(N)')
    return dict(N=N, derivatives=rows, last_order_residual=1)
