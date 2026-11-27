"""Exact arithmetic for the retained window and native-source checks."""
from fractions import Fraction as F
from math import gcd, lcm, log2
from flint import fmpz_mat, ctx

ctx.threads = 1

def need(condition, message):
    if not condition:
        raise ValueError(message)

def exact_part(value):
    if isinstance(value, dict):
        return {k: exact_part(v) for k, v in value.items() if not isinstance(v, float)}
    if isinstance(value, (list, tuple)):
        return [exact_part(v) for v in value]
    return value

def orbit(n0, steps, m=3, c=1):
    n, g, Y, d = [n0], [1], [n0], []
    bank = odds = 0
    for j in range(steps):
        e = n[-1] % 2
        d.append(e*g[-1])
        n.append((m*n[-1]+c)//2 if e else n[-1]//2)
        g.append(g[-1]*m**(1-e))
        Y.append(g[-1]*n[-1])
        bank = m*bank+c*2**j if e else bank
        odds += e
        need(2**(j+1)*n[-1] == m**odds*n0+bank, 'Whole original affine bank')
        need(2*Y[-1] == m*Y[-2]+c*d[-1], 'Native state update')
        need(g[-1] == m*g[-2]-(m-1)*d[-1], 'Native direction update')
    return n, g, Y, d


def kernel(w, N):
    L, b = (3 * N // 4, N + 1)
    T = fmpz_mat([[w[b + t - i - 1] for i in range(b)] for t in range(L)])
    H, U = T.transpose().hnf(transform=True)
    rows = [[int(U[j, i]) for i in range(b)] for j in range(b) if all((H[j, t] == 0 for t in range(L)))]
    need(len(rows) == b - T.rank(), 'Exact obligation: len(rows) == b - T.rank()')
    need(all((not any(T * fmpz_mat(b, 1, row)) for row in rows)), 'Exact obligation: all((not any(T * fmpz_mat(b, 1, row)) for row in rows))')
    return (T, rows)

def height(a, p=243, q=128):
    return sum((abs(x) * F(q, p) ** i for i, x in enumerate(a)))

def lb(x):
    x = F(x)
    return log2(x.numerator) - log2(x.denominator)

def reciprocal(v, n=None):
    if n is None:
        n = len(v)
    need(v[0], 'Exact obligation: v[0]')
    z = [1 / F(v[0])]
    for j in range(1, n):
        z.append(-sum((F(v[i]) * z[j - i] for i in range(1, min(j + 1, len(v))))) / v[0])
    return z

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

def burst(n, m=3, c=1):
    need(n > 0 and n % 2, 'Exact obligation: n > 0 and n % 2')
    start = n
    k = e = 0
    while n % 2:
        n = (m * n + c) // 2
        k += 1
        need(k < 10000, 'Exact obligation: k < 10000')
    while n % 2 == 0:
        n //= 2
        e += 1
    need((m - 2) * 2 ** (k + e) * n == m ** k * ((m - 2) * start + c) - c * 2 ** k, 'Exact obligation: (m - 2) * 2 ** (k + e) * n == m ** k * ((m - 2) * start + c) - c * 2 ** k')
    return (n, k, e)
