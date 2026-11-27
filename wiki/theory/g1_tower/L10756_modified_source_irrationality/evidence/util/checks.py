"""Binary rank, narrow Padé band, full prefix and singular controls."""
from math import comb,gcd,log2
from fractions import Fraction as F
from flint import fmpz_mat
from .guard import require
from .source import blocks,prefix_bank,affine,valuation,polyval
def symbol(r):
    h = 2 ** r
    f = [1 - 2 * (i.bit_count() % 2) for i in range(h)]
    a = [-x for x in f]
    a[0] += 2
    return a + a + f

def rank2(M):
    piv = {}
    for row in M:
        z = sum((int(x) % 2 << j for j, x in enumerate(row)))
        while z:
            i = z.bit_length() - 1
            if i not in piv:
                piv[i] = z
                break
            z ^= piv[i]
    return len(piv)

def pascal(r):
    h = 2 ** r
    t = h // 2
    D = 3 * t
    m = D - 1
    q = r - 1
    g = symbol(r)
    coeff = []
    for n in range(1, 3 * h - 1):
        if n < h:
            predicted = 1 - int(n >= 2 and n & n - 1 == 0)
        elif n <= 2 * h:
            predicted = 0
        else:
            predicted = 1
        if r <= 6:
            transformed = sum((comb(n, j) * g[j] for j in range(n + 1)))
            require(transformed % 2 == 0, 'transformed % 2 == 0')
            require(transformed // 2 % 2 == predicted, 'transformed // 2 % 2 == predicted')
        coeff.append(predicted)
    S = [[coeff[i + j - 1] for j in range(1, m + 1)] for i in range(1, m + 1)]
    actual_rank = rank2(S)
    require(actual_rank == m - 1, 'actual_rank == m - 1')
    c = 1
    a = (q + 1) % 2
    x = [0] * (m + 1)
    x[1] = a
    for j in range(2, t):
        x[j] = (c + sum((x[j - t + 2 ** ell] for ell in range(q) if j - t + 2 ** ell > 0))) % 2
    require(x[t - 1] == 0, 'x[t - 1] == 0')
    require(sum(x[1:t - 1]) % 2 == 0, 'sum(x[1:t - 1]) % 2 == 0')
    x[t] = a
    x[t + 1] = (a + c) % 2
    for j in range(1, t - 1):
        x[j + 2 * t + 1] = x[j]
    require(any(x[1:]), 'any(x[1:])')
    require(all((sum((v * z for v, z in zip(row, x[1:]))) % 2 == 0 for row in S)), 'all((sum((v * z for v, z in zip(row, x[1:]))) % 2 == 0 for row in S))')

def multiply(a, b):
    c = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i + j] += x * y
    return c

def cross(pair0, pair1):
    Q0, R0 = pair0
    Q1, R1 = pair1
    a, b = (multiply(Q0, R1), multiply(Q1, R0))
    a += [0] * (len(b) - len(a))
    b += [0] * (len(a) - len(b))
    return [x - y for x, y in zip(a, b)]

def basis(g, n, T):
    M = fmpz_mat([[g[i - j] if 0 <= i - j < len(g) else 0 for j in range(n + 1)] for i in range(n, T)])
    X, nullity = M.nullspace()
    out = []
    for k in range(nullity):
        Q = [int(X[j, k]) for j in range(n + 1)]
        R = [sum((Q[j] * g[i - j] for j in range(min(i, n) + 1))) for i in range(n)]
        c = gcd(*Q, *R)
        Q = [v // c for v in Q]
        R = [v // c for v in R]
        require(any(Q), 'any(Q)')
        prod = multiply(Q, g)
        require(prod[:n] == R, 'prod[:n] == R')
        require(all((v == 0 for v in prod[n:T])), 'all((v == 0 for v in prod[n:T]))')
        out.append((Q, R))
    return out

def band(g):
    T = len(g)
    D = T // 2
    for s in range(D - 1, D + 1):
        first = basis(g, s, T)
        if first:
            break
    require(first, 'first')
    one = first[0]
    t = T + 1 - s
    seconds = basis(g, t, T)
    for two in seconds:
        delta = cross(one, two)
        if any(delta):
            break
    else:
        raise AssertionError('no independent band vector')
    require(len(delta) == T + 1, 'len(delta) == T + 1')
    require(all((v == 0 for v in delta[:T])) and delta[T] != 0, 'all((v == 0 for v in delta[:T])) and delta[T] != 0')
    return (s, t, one, two)

def original(k, a=3, eta=1):
    g = symbol(2 * k - 1)
    sdeg, tdeg, one, two = band(g)
    p = 4 ** k
    h = p // 2
    d = k + 8
    T = 3 * h
    D = T // 2
    u = a ** (d + 1)
    v = 2 ** (d + 4)
    z = F(v, u)
    w = 2 * z * z
    Sigma = 2 * a + 40 + (3 * a + 52) * z
    Xi = (4 - a) * z - 16
    prefix = blocks(k - 1, True)
    word = []
    for dep, gap in prefix:
        word += [1] * dep + [0, 1] + [0] * gap
    m, As = affine(word, a, eta)
    clock = len(word)
    actual, pi_end = prefix_bank(blocks(k, True) + [(d + 1, 2), (d + 1, 3)], a, eta)
    floor = clock + T * (2 * d + 9) + d + 4
    fs = []
    for n, (Q, R) in ((sdeg, one), (tdeg, two)):
        A = 32 * u ** (2 * n + 2) * a ** m * polyval(Q, w) * (1 - w)
        B = 32 * u ** (2 * n + 2) * As * polyval(Q, w) * (1 - w) + eta * 2 ** clock * u ** (2 * n + 2) * z * (Sigma * polyval(Q, w) + Xi * (1 - w) * polyval(R, w))
        require(A.denominator == B.denominator == 1, 'A.denominator == B.denominator == 1')
        A, B = (int(A), int(B))
        require(valuation(A * actual + B) >= floor, 'valuation(A * actual + B) >= floor')
        content = gcd(A, B)
        A //= content
        B //= content
        val = valuation(A * actual + B)
        require(val < valuation(pi_end) + d + 1 + valuation(A), 'val < valuation(pi_end) + d + 1 + valuation(A)')
        require((abs(A) + abs(B) < 2**val) == (a == 3), 'exact finite margin sign for multiplier controls')
        fs.append((A, B))
    require(fs[0][0] * fs[1][1] - fs[1][0] * fs[0][1] != 0, 'fs[0][0] * fs[1][1] - fs[1][0] * fs[0][1] != 0')

def singular_control():
    T = 12
    D = 6
    for mask in range(1, 2 ** (T - 1)):
        g = [1] + [1 - 2 * (mask >> j & 1) for j in range(T - 1)]
        rank = fmpz_mat([[g[i + j] for j in range(D)] for i in range(D)]).rank()
        if rank != D - 1:
            continue
        s, t, one, two = band(g)
        if s != D - 1:
            continue
        return
    raise AssertionError('control absent')
