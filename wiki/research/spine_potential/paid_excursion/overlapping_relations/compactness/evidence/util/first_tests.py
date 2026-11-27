"""Exact finite arithmetic controls; no asymptotic upper estimate. Invoked by the owning evidence/main.py, with all checks active under -O."""

import json
import sys
from fractions import Fraction as F
from math import comb, gcd, lcm, log2
from pathlib import Path
from flint import fmpq, fmpq_mat

HERE = Path(__file__).resolve().parent
from native import PARENT_ASSETS, kernel_basis, orbit, raw_rows

sys.set_int_max_str_digits(0)


def require(ok, message):
    if not ok:
        raise RuntimeError(message)


def dot(a, b):
    return sum((x * y for x, y in zip(a, b)))


def primitive_rows(rows):
    out = []
    for row in rows:
        g = 0
        for v in row:
            g = gcd(g, v)
        out.append([v // g for v in row] if g else row)
    return out


def fq(x):
    x = F(x)
    return fmpq(x.numerator, x.denominator)


def fraction(x):
    return F(str(x))


def all_odd():
    gamma, ratio = (F(28), F(16, 81))
    ds = [F(-16, 65 * 28), F(81, 65 * 28)]
    radius = F(17, 256)
    tensor = [[16 ** (j + k) * ds[j] * ds[k] for k in range(2)] for j in range(2)]
    for n in range(20):
        walk = [gamma - ratio ** (n + j) for j in range(2)]
        require(dot(ds, walk) == 1, 'all-odd conserved linear form')
        q = sum(
            (
                tensor[j][k] * walk[j] * walk[k] / 16 ** (j + k)
                for j in range(2)
                for k in range(2)
            )
        )
        require(q == 1, 'all-odd conserved quadratic')
    cost = sum(
        (abs(tensor[j][k]) * radius ** (j + k) for j in range(2) for k in range(2))
    )
    require(cost == F(1633, 29120) ** 2, 'all-odd complete cost')
    for n in range(12):
        gn = F(1, 32**n)
        yn = F(-2, 32**n)
        require(
            16 * F(-2, 32 ** (n + 1)) == yn + gn,
            'zero-limit rationality counterexample',
        )
    return {
        'standing': 'formal all-odd word, not the actual orbit of 27',
        'linear_coefficients_on_Gamma': list(map(str, ds)),
        'analytic_tensor': [[str(v) for v in row] for row in tensor],
        'complete_cost': str(cost),
        'zero_limit_counterexample': "g_n=32^(-n), m'=-2, Y=-2g",
    }


def words():
    require(3**17 < 2**27, 'entropy contraction certificate')
    require(27**567 <= 2**540 * 10**210 * 17**357, 'entropy Chernoff certificate')
    for k in range(1, 400):
        tail = sum((comb(k, a) for a in range(k + 1) if 27 * a > 17 * k))
        require(tail**21 <= 2 ** (20 * k), 'exact small binomial tail')
    poly_odds = [0]
    poly_h = []
    exp_odds = [0]
    exp_h = []
    for n in range(256):
        k = poly_odds[-1]
        while 16 * 3**k < 16 ** (n + 1) * (n + 5) ** 2:
            k += 1
        odd_count = k - poly_odds[-1]
        require(odd_count in (2, 3), 'polynomial word block')
        b = 5 if odd_count == 2 else 19
        h = F(b * 16**n, 3**k)
        require(
            F(5, 3 * (n + 5) ** 2) < h <= F(19, (n + 5) ** 2),
            'polynomial word tail bounds',
        )
        poly_odds.append(k)
        poly_h.append(h)
        rare = n > 0 and n & n - 1 == 0
        a = 4 if rare else 3
        b = 65 if rare else 19
        exp_odds.append(exp_odds[-1] + a)
        h = F(b * 16**n, 3 ** exp_odds[-1])
        exp_h.append(h)
        require(
            3 ** exp_odds[-1] >= 27 ** (n + 1),
            'exponential word coefficient lower bound',
        )
        require(
            h <= F(65, 27) * F(16, 27) ** n, 'exponential word summable upper bound'
        )
    for odds, increments in [(poly_odds, poly_h), (exp_odds, exp_h)]:
        for n in range(240):
            scale = F(16**n, 3 ** odds[n])
            for j in range(8):
                a = odds[n + j + 1] - odds[n + j]
                b = {2: 5, 3: 19, 4: 65}[a]
                require(
                    increments[n + j] / scale
                    == F(16**j * b, 3 ** (odds[n + j + 1] - odds[n])),
                    'finite projective window identity',
                )
    return {
        'entropy_tail_checked_k': [1, 399],
        'polynomial_blocks': 256,
        'exponential_blocks': 256,
        'exponential_word': '1111 at positive powers of two, 1110 elsewhere',
        'admission': 'Neither formal infinite word is admitted as an ordinary positive source',
    }


def rational_correction(h):
    chain = json.loads((PARENT_ASSETS / 'weighted_chain.json').read_text())['forward']
    m = chain['m']
    previous = chain['initial']
    record = None
    for row in chain['records']:
        if row['h'] == h:
            record = row
            break
        previous = row['relation']
    require(record is not None, 'missing old relation witness')
    K = record['K']
    X, p, b, O = orbit(m, h + K + 2)
    A = primitive_rows(raw_rows(b, O, h + 1, K))
    previous = previous + [0] * (K + 1 - len(previous))
    require(dot(X, previous) == 16**h, 'original source of input witness')
    require(all((dot(row, previous) == 0 for row in A[:h])), 'input carry rows')
    old = [F(v, 16**h) for v in previous]
    basis = kernel_basis(A[:h] + [X[: K + 1]])
    W = [3 ** O[j] * 17**j * 256 ** (K - j) for j in range(K + 1)]
    VB = [[v * w for v, w in zip(row, W)] for row in basis]
    Gram = [[dot(a, b) for b in VB] for a in VB]
    f = [dot(A[h], row) for row in basis]
    coeffs_matrix = fmpq_mat([[fq(v) for v in row] for row in Gram]).inv() * fmpq_mat(
        [[fq(v)] for v in f]
    )
    coeffs = [fraction(coeffs_matrix[i, 0]) for i in range(len(basis))]
    pi = [sum((t * row[j] for t, row in zip(coeffs, VB))) for j in range(K + 1)]
    pi2 = dot(pi, pi)
    target = -dot(A[h], old)
    require(pi2 > 0, 'nonzero projected functional')
    z = [target * v / (pi2 * w) for v, w in zip(pi, W)]
    new = [u + v for u, v in zip(old, z)]
    require(dot(X, z) == 0, 'unchanged original source correction')
    require(all((dot(row, z) == 0 for row in A[:h])), 'old rows preserved')
    require(dot(A[h], z) == target, 'new row corrected')
    require(dot(X, new) == 1, 'new normalized source')
    require(all((dot(row, new) == 0 for row in A)), 'all new rows vanish')
    ell2 = target**2 / pi2 / 256 ** (2 * K)
    norm2 = sum(((v * w) ** 2 for v, w in zip(z, W))) / 256 ** (2 * K)
    charge = sum((abs(v) * w for v, w in zip(z, W))) / 256**K
    require(norm2 == ell2, 'exact minimum real correction')
    require(charge**2 <= (K + 1) * ell2, 'complete l1 charge bound')
    den = lcm(*(v.denominator for v in new))
    integer_vector = [int(v * den) for v in new]
    require(dot(X, integer_vector) == den, 'actual integer source after clearing')
    require(den % 16 ** (h + 1) == 0, 'full terminal divisibility retained')
    for i in range(h + 2):
        value = sum(
            (
                F(integer_vector[j] * 3 ** O[j] * X[i + j], 3 ** O[i + j])
                for j in range(K + 1)
            )
        )
        require(value == F(den, 16**i), 'literal transport with actual source')
    return {
        'm': m,
        'h': h,
        'K': K,
        'endpoint': X[h + 1 + K],
        'source': den,
        'source_bits': den.bit_length(),
        'source_quotient': den // 16 ** (h + 1),
        'integer_vector': integer_vector,
        'rational_correction': list(map(str, z)),
        'minimum_squared_charge': str(ell2),
        'complete_charge': str(charge),
        'complete_charge_log2': log2(charge),
        'rounding_charge': 0,
    }


def main():
    out = {
        'all_odd': all_odd(),
        'formal_controls': words(),
        'rational_corrections': [rational_correction(h) for h in (10, 20)],
    }
    return out
    pass
    pass
    for row in out['rational_corrections']:
        pass
