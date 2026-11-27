"""Exact first tests of the relayed kernel criterion and tail identity.

Finite assertions are separate from the general unproved supplier.
"""

from .checks import require
import json
import math
import random
from fractions import Fraction as F
from pathlib import Path
from flint import fmpq_poly, fmpz_mat
from . import hankel_span as hs

OUT = Path(__file__).resolve().parent


def cf_degrees(word):
    if not any(word):
        return [0]
    num = fmpq_poly(list(reversed(word)))
    den = fmpq_poly([0] * len(word) + [1])
    qm2, qm1 = (fmpq_poly([1]), fmpq_poly([]))
    degrees = []
    while den:
        a, rem = divmod(num, den)
        qq = a * qm1 + qm2
        degrees.append(qq.degree())
        qm2, qm1 = (qm1, qq)
        num, den = (den, rem)
    require(degrees[0] == 0, 'degrees[0] == 0')
    return degrees


def criterion(word, b, L):
    ds = cf_degrees(word)
    for x, y in zip(ds, ds[1:]):
        if x <= L - 1 < y:
            return (y >= b + 1 and x + y <= b + L, ds)
    return (False, ds)


def matrix(word, b, L):
    return [[word[b + k - i] for i in range(b + 1)] for k in range(L)]


def cf_tests():
    rng = random.Random(20261029)
    rows = []
    cases = []
    fib = hs.fibonacci_word(400)
    for N in range(2, 97):
        b, L = (N + 1, 3 * N // 4)
        cases.append(('fibonacci', N, fib[: b + L]))
        if N <= 48:
            cases.append(('random', N, [rng.randrange(2) for _ in range(b + L)]))
            cases.append(('last_impulse', N, [0] * (b + L - 1) + [1]))
            cases.append(
                ('periodic_00101', N, [int('00101'[j % 5]) for j in range(b + L)])
            )
    for name, N, word in cases:
        b, L = (N + 1, 3 * N // 4)
        mm = matrix(word, b, L)
        rank = fmpz_mat(mm).rank()
        rank_tail = fmpz_mat([r[1:] for r in mm]).rank()
        void = rank > rank_tail
        predicted, ds = criterion(word, b, L)
        require(void == predicted, 'void == predicted')
        rows.append(
            {
                'word': name,
                'N': N,
                'b': b,
                'L': L,
                'void': void,
                'convergent_degrees': ds,
            }
        )
    return rows


def lift(word, p, q, c0=0):
    C = 0
    for j, e in enumerate(word):
        C = p * C + (c0 + e) * q**j
    mod = q ** len(word)
    u0 = -C * pow(p, -len(word), mod) % mod
    if not u0:
        u0 = mod
    u = [u0]
    for e in word:
        num = p * u[-1] + c0 + e
        require(num % q == 0, 'num % q == 0')
        u.append(num // q)
    R = p - q
    y = [R * x + c0 for x in u]
    for j, e in enumerate(word):
        require(q * y[j + 1] == p * y[j] + R * e, 'q * y[j + 1] == p * y[j] + R * e')
    return y


def variable_aspect():
    rows = []
    for p, q, c0 in [(9, 8, 0), (243, 128, 106), (2187, 2048, 0)]:
        for M in [12, 24, 48]:
            word = [0] * M + [1]
            y = lift(word, p, q, c0)
            require(
                y[0] % q**M == 0 and y[0] >= q**M,
                'y[0] % q ** M == 0 and y[0] >= q ** M',
            )
            voids = []
            for N in range(2, M):
                b, L = (N + 1, 3 * N // 4)
                if b <= M <= b + L - 1:
                    extended = word + [0] * max(0, b + L - len(word))
                    mm = matrix(extended, b, L)
                    require(
                        fmpz_mat(mm).rank() > fmpz_mat([r[1:] for r in mm]).rank(),
                        'fmpz_mat(mm).rank() > fmpz_mat([r[1:] for r in mm]).rank()',
                    )
                    voids.append(N)
            rows.append(
                {
                    'p': p,
                    'q': q,
                    'M': M,
                    'y0': str(y[0]),
                    'source_bits': y[0].bit_length(),
                    'bill_bits': M * (q.bit_length() - 1),
                    'void_N': voids,
                    'variable_row': [1],
                    'scope': 'different positive source for each word',
                }
            )
    return rows


def row_checks(word, y, p, q, b, L, aa):
    R = p - q
    beta = F(q, p)
    r = 1 / beta
    conv = lambda n: sum(
        (aa[i] * word[n - i] for i in range(b + 1) if 0 <= n - i < len(word))
    )
    require(
        all((conv(n) == 0 for n in range(b, b + L))),
        'all((conv(n) == 0 for n in range(b, b + L)))',
    )
    z = sum((aa[i] * y[b - i] for i in range(b + 1)))
    ab = sum((aa[i] * beta**i for i in range(b + 1)))
    lhs = q**b * z
    rhs = y[0] * p**b * ab + R * sum(
        (q**n * p ** (b - 1 - n) * conv(n) for n in range(b))
    )
    require(lhs == rhs, 'lhs == rhs')
    tau = [F(0)] * (len(word) + 1)
    for j in reversed(range(len(word))):
        tau[j] = F(R, p) * word[j] + beta * tau[j + 1]
    tail = sum((aa[i] * tau[b - i] for i in range(b + 1)))
    direct = F(R, q) * sum((beta ** (m + 1) * conv(b + m) for m in range(len(word))))
    require(tail == direct, 'tail == direct')
    norm = sum((abs(a) for a in aa))
    require(norm > 0, 'norm > 0')
    bound = beta**L * norm
    require(abs(tail) <= bound, 'abs(tail) <= bound')
    xi = y[0] + tau[0]
    require(z == xi * r**b * ab - tail, 'z == xi * r ** b * ab - tail')
    require(z % q**L == 0, 'z % q ** L == 0')
    hypothesis = y[0] * r**b * abs(ab) > bound
    if hypothesis:
        require(z != 0 and abs(z) >= q**L, 'z != 0 and abs(z) >= q ** L')
        require(
            abs(z) <= (y[0] + 1) * r**b * abs(ab) + bound,
            'abs(z) <= (y[0] + 1) * r ** b * abs(ab) + bound',
        )
    if z == 0 and ab:
        require(not hypothesis, 'not hypothesis')
        require(y[0] * r**b * abs(ab) <= bound, 'y[0] * r ** b * abs(ab) <= bound')
    return {
        'nonroot': bool(ab),
        'value_zero': z == 0,
        'hypothesis': hypothesis,
        'tail_ratio': str(abs(tail) / bound),
    }


def tail_tests():
    rng = random.Random(6743)
    rows = []
    for p, q, c0 in [(9, 8, 0), (243, 128, 106), (2187, 2048, 0)]:
        for b, L in [(7, 4), (13, 8), (21, 12)]:
            word = [rng.randrange(2) for _ in range(b + L + 12)]
            y = lift(word, p, q, c0)
            nn, dim = fmpz_mat(matrix(word, b, L)).nullspace()
            for k in range(dim):
                aa = [int(nn[i, k]) for i in range(b + 1)]
                g = math.gcd(*aa)
                aa = [x // g for x in aa]
                info = row_checks(word, y, p, q, b, L, aa)
                info.update(
                    {
                        'p': p,
                        'q': q,
                        'b': b,
                        'L': L,
                        'kind': 'positive_finite_native_lift',
                    }
                )
                rows.append(info)
    p, q = (3, 2)
    for b, L in [(12, 8), (24, 16), (36, 24)]:
        y, word = hs.orbit(1, p, q, b + L + 20)
        basis = hs.kernel_basis(word, L, b, 1, 1)
        for a in basis:
            aa = list(reversed(a))
            info = row_checks(word, y, p, q, b, L, aa)
            info.update(
                {'p': p, 'q': q, 'b': b, 'L': L, 'kind': 'fixed_positive_control'}
            )
            rows.append(info)
    return rows
