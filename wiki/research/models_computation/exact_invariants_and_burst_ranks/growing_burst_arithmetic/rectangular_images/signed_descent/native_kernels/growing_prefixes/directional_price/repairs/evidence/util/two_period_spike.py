"""Exact short-window obstruction from two superposed periodic components.

The retained prefix is binary; the continuation of the sum need not be.
No assertion about an infinite positive integer path is made by this construction.
"""
from checks import require
from flint import fmpq_poly, fmpz_poly
from fractions import Fraction
from math import gcd, lcm, log
from pathlib import Path
import json, random, time
HERE = Path(__file__).resolve().parents[1] / 'output'
ASSETS = Path(__file__).resolve().parents[1] / 'assets'
HERE.mkdir(exist_ok=True)

def primitive(poly, size):
    cs = [Fraction(str(poly[i])) for i in range(size)]
    d = lcm(*(c.denominator for c in cs))
    out = [int(c * d) for c in cs]
    g = gcd(*out)
    return [c // g for c in out]

def max_repeat(word, p, q):
    m = len(word)
    following = [0] * (m + 1)
    best = (0.0, 0, 0, 0)
    longest_by_j = [0] * m
    for i in range(m - 1, -1, -1):
        current = [0] * (m + 1)
        for j in range(i + 1, m):
            if word[i] == word[j]:
                current[j] = following[j + 1] + 1
                k = current[j]
                longest_by_j[j] = max(longest_by_j[j], k)
                bill = k * log(q) - j * log(p / q)
                if bill > best[0]:
                    best = (bill, i, j, k)
        following = current
    return dict(log_bill=best[0], i=best[1], j=best[2], k=best[3], longest_by_j=longest_by_j)

def source_check(word, u, v):
    p, q, R = (9, 8, 1)
    m = len(word)
    bank = 0
    qpower = 1
    for bit in word:
        bank = p * bank + R * bit * qpower
        qpower *= q
    y0 = -bank * pow(p ** m, -1, qpower) % qpower
    if y0 == 0:
        y0 = qpower
    ys = [y0]
    for bit in word:
        num = p * ys[-1] + R * bit
        require(num % q == 0, 'num % q == 0')
        ys.append(num // q)
    x = 2 * y0 - 5
    require(x > 0, 'x > 0')
    for j, bit in enumerate(word):
        for parity in '110' if bit == 0 else '101':
            require(x % 2 == int(parity), 'x % 2 == int(parity)')
            x = (3 * x + 1) // 2 if x % 2 else x // 2
        require(x == 2 * ys[j + 1] - 5 and x > 0, 'x == 2 * ys[j + 1] - 5 and x > 0')
    d = u + v
    z = ys[d] - ys[v] - ys[u] + ys[0]
    K = m - d
    require(z > 0 and z % q ** K == 0, 'z > 0 and z % q ** K == 0')
    require(all((word[k] - word[k - u] - word[k - v] + word[k - u - v] == 0 for k in range(d, m))), 'all((word[k] - word[k - u] - word[k - v] + word[k - u - v] == 0 for k in range(d, m)))')
    N = (4 * (d - 2) + 2) // 3
    J = N + 1
    L = 3 * N // 4
    center = ys[J] - ys[J - u] - ys[J - v] + ys[J - d]
    require(center > 0 and center % q ** L == 0, 'center > 0 and center % q ** L == 0')
    require(q ** L < 4 * (y0 + 1) * Fraction(p, q) ** J, 'q ** L < 4 * (y0 + 1) * Fraction(p, q) ** J')
    return dict(y0=str(y0), ordinary_original=str(2 * y0 - 5), initial_relation_length=K, initial_value=str(z), central_value=str(center), central_conductor_power=L, log_y0=log(y0), central_source_log_floor=L * log(q) - J * log(p / q) - log(4))

def instance(u, v, fixture):
    require(gcd(u, v) == 1, 'gcd(u, v) == 1')
    t = u + v - 1
    N = (4 * (t - 1) + 2) // 3
    L = 3 * N // 4
    require(L == t - 1, 'L == t - 1')
    M = N + L
    a = list(map(int, fixture['a']))
    b = list(map(int, fixture['b']))
    e = [a[k % u] + b[k % v] for k in range(M + 1)]
    require(max(e) <= 1, 'max(e) <= 1')
    fu = fmpq_poly([1] + [0] * (u - 1) + [-1])
    fv = fmpq_poly([1] + [0] * (v - 1) + [-1])
    lin = fmpq_poly([1, -1])
    Q, rem = divmod(fu * fv, lin)
    require(not rem and Q.degree() == t and (abs(Q[t]) == 1), 'not rem and Q.degree() == t and (abs(Q[t]) == 1)')
    P, rem = divmod(fmpq_poly(a) * fv + fmpq_poly(b) * fu, lin)
    require(not rem and P.degree() < t, 'not rem and P.degree() < t')
    g, inv, _ = P.xgcd(Q)
    if g.degree() != 0:
        return dict(u=u, v=v, nonminimal_degree=g.degree())
    inv /= g[0]
    target = -Q[t] * (fmpq_poly([0] * (N + t) + [1]) % Q)
    c = primitive(inv * target % Q, t)
    require(gcd(*c) == 1, 'gcd(*c) == 1')
    prod = fmpz_poly(c) * fmpz_poly(e)
    require(prod[N] != 0 and all((prod[k] == 0 for k in range(N + 1, M + 1))), 'prod[N] != 0 and all((prod[k] == 0 for k in range(N + 1, M + 1)))')
    qi = [int(Q[i]) for i in range(t + 1)]
    rem = [1] + [0] * (t - 1)
    rowsums = [0] * t
    for i in range(N + 1):
        for j in range(t):
            rowsums[j] += abs(rem[j])
        leading = rem[-1]
        rem = [0] + rem[:-1]
        if leading:
            mult = leading // qi[t]
            for j in range(t):
                rem[j] -= mult * qi[j]
    opnorm = max(rowsums)
    H = max(map(abs, c))
    repeat = max_repeat(e, 9, 8)
    height_violates = H ** 4 * 9 ** (4 * N) * 2 ** N > opnorm ** 4 * 8 ** (4 * (L + N))
    repeat_below = all((8 ** (4 * (k + j)) < 9 ** (4 * j) * 2 ** N for j, k in enumerate(repeat.pop('longest_by_j')) if j))
    source = source_check(e, u, v)
    return dict(u=u, v=v, t=t, N=N, L=L, densities=[sum(a) / u, sum(b) / v, sum(e) / len(e)], primitive_height=str(H), reduction_norm=opnorm, lower_log_rate=(log(H) - log(opnorm)) / N, repeat=repeat, delta_log_rate=log(2) / 4, height_violates=height_violates, repeat_below=repeat_below, source=source, a=''.join(map(str, a)), b=''.join(map(str, b)), word=''.join(map(str, e)), primitive_vector=list(map(str, c)))
