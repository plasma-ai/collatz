from util.common import need
"""Canonical full-precision direction in actual native windows and cycle controls."""
from fractions import Fraction as F
from functools import reduce
from math import gcd, lcm, log2
from util.reduce_pair import QP, X, ev, popov, rem

def short_source(r):
    modulus = 3 ** 54
    prefix = 3 ** 7 * (3 ** 8 * 699598486275416597 + 11185 * 2 ** 53) + 8479 * 2 ** 67
    v0 = (9 * (5 * 2 ** 78 + prefix) - 2 ** 83) * pow(2 ** 85, -1, modulus) % modulus
    aa = (9 * v0 + 1) * pow(2 ** (3 * r + 1), -1, 9 * modulus) % (9 * modulus)
    t0 = aa + 9 * modulus * ((7 - aa) * pow(9 * modulus, -1, 8) % 8)
    lift = 0
    while True:
        t = t0 + 8 * 3 ** 56 * lift
        if gcd(18 * 8 ** (r - 1) * t - 1, 9 ** (r - 1) - 8 ** (r - 1)) == 1:
            break
        lift += 1
    v = (2 ** (3 * r + 1) * t - 1) // 9
    need(9 * v == 2 ** (3 * r + 1) * t - 1 and (1 + 4 * v) % 9 == 0, 'Exact obligation at line 23')
    z = 32 * ((1 + 4 * v) // 9) - 5
    n = (2 ** 78 * z - prefix) // 3 ** 51
    need(3 ** 51 * n == 2 ** 78 * z - prefix and (3 * n + 11) % 4 == 0, 'Exact obligation at line 26')
    x = n
    for _ in range(86):
        x = (3 * x + 1) // 2 if x % 2 else x // 2
    need(x == 9 * 8 ** r * t - 5, 'Exact obligation at line 29')
    for e in map(int, '110' * (r - 1) + '1100'):
        need(x % 2 == e, 'Exact obligation at line 31')
        x = (3 * x + 1) // 2 if e else x // 2
    return (n, dict(r=r, t=t, primitive_lift=lift, companion=(3 * n + 11) // 4))

def test(n0, N, m=3, c=1):
    L = 3 * N // 4
    M = N + L + 1
    x = [n0]
    g = [1]
    Y = [n0]
    ee = []
    S = [0]
    B = [0]
    for j in range(M):
        e = x[-1] % 2
        ee.append(e * g[-1])
        x.append((m * x[-1] + c) // 2 if e else x[-1] // 2)
        g.append(g[-1] * m ** (1 - e))
        Y.append(g[-1] * x[-1])
        S.append(S[-1] + e)
        B.append(m ** e * B[-1] + e * 2 ** j)
        need(2 * Y[-1] == m * Y[-2] + c * ee[-1], 'Exact obligation at line 46')
        need(2 ** (j + 1) * x[-1] == m ** S[-1] * n0 + c * B[-1], 'Exact obligation at line 47')
    E = QP(ee)
    beta = F(2, m)
    basis = popov([QP([c]), c * E - m * Y[-1] * X ** M], [QP([]), (m * X - 2) * X ** M])
    R = rem([QP([]), X ** M], basis)
    need(m * n0 * ev(R[0], beta) + c * ev(R[1], beta) == c * beta ** M, 'Exact obligation at line 51')
    D = lcm(*(F(str(z)).denominator for v in R for z in v.coeffs()))
    ints = [[int(F(str(z)) * D) for z in v.coeffs()] for v in R]
    content = reduce(gcd, ints[0] + ints[1])
    A, P = [[z // content for z in v] for v in ints]
    d = max(len(A), len(P)) - 1
    result = dict(original=n0, N=N, L=L, M=M, multiplier=m, carry=c, pivots=[basis[j][j].degree() for j in range(2)], degree=d, denominator=D, content=content, A=A, P=P)
    if d > N:
        result['embedding'] = 'degree exceeds original N'
        return result
    da = len(A) - 1
    a = [0] * (N - da) + A
    need(all((sum((a[i] * ee[N + 1 + t - i] for i in range(N + 1))) == 0 for t in range(L))), 'Exact obligation at line 66')
    gamma = sum((a[i] * g[N + 1 - i] for i in range(N + 1)))
    value = sum((a[i] * Y[N + 1 - i] for i in range(N + 1)))
    bill = sum((abs(a[i]) * Y[N + 1 - i] for i in range(N + 1)))
    need(value % 2 ** L == 0, 'Exact obligation at line 70')
    native_A = sum((a[i] * g[N + 1 - i] * 2 ** i * m ** S[N + 1 - i] for i in range(N + 1)))
    native_B = c * sum((a[i] * g[N + 1 - i] * 2 ** i * B[N + 1 - i] for i in range(N + 1)))
    need(native_A * n0 + native_B == 2 ** (N + 1) * value, 'Exact obligation at line 73')
    need(sum((abs(a[i] * g[N + 1 - i] * 2 ** i) * (m ** S[N + 1 - i] * n0 + c * B[N + 1 - i]) for i in range(N + 1))) == 2 ** (N + 1) * bill, 'Exact obligation at line 74')
    result.update(embedding='valid original window', row=a, gamma=gamma, value=value, bill=bill, full_original_bank=[native_A, native_B])
    if gamma:
        price = F(bill, 2 ** L * abs(gamma))
        result.update(price=str(price), log2_price=log2(price.numerator) - log2(price.denominator))
    return result
