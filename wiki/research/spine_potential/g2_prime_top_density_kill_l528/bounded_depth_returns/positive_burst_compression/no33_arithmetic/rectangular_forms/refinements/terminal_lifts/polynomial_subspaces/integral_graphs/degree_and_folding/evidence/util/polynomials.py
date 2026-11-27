"""Exact polynomial constructions; all obligations survive Python -O."""
import heapq
import json
import math
import time
from pathlib import Path
import flint

P = flint.fmpz_poly
Y = P([0, 1])

def require(condition, message="exact obligation"):
    if not condition:
        raise ValueError(message)

def words(length):
    return {
        "tm": [j.bit_count() % 2 for j in range(length)],
        "p1010010101": [int("1010010101"[j % 10]) for j in range(length)],
        "alternating": [j % 2 for j in range(length)],
    }
def exponents(bits, n):
    C = [0]
    for b in bits:
        C.append(C[-1] + b)
    return [h * (h - 1) // 2 + C[h + 2 * n - 1] - C[2 * n - 1] for h in range(1 - 2 * n, n + 1)]

def lead(row):
    d = max((int(p.degree()) for p in row))
    return (d, max((k for k, p in enumerate(row) if p.degree() == d)))

def basis(n, ee, cols, prime):
    F = lambda cs=(): flint.nmod_poly(list(cs), prime)
    x = F([0, 1])
    m = len(cols)
    B = [[F([int(j == k)]) for k in range(m)] for j in range(m)]

    def monic(row):
        d, k = lead(row)
        return [p / row[k][d] for p in row]

    def reduce(rows):
        rows = [monic(r) for r in rows]
        while True:
            pivots, pair = ({}, None)
            for j, row in enumerate(rows):
                d, k = lead(row)
                if k in pivots:
                    i = pivots[k]
                    if lead(rows[i])[0] > d:
                        i, j = (j, i)
                    pair = (i, j, k)
                    break
                pivots[k] = j
            if pair is None:
                return sorted(rows, key=lead)
            i, j, k = pair
            mult = x ** (int(rows[j][k].degree()) - int(rows[i][k].degree()))
            rows[j] = monic([b - mult * a for a, b in zip(rows[i], rows[j])])
    for i in range(1, n + 1):
        aa = [x ** ee[i - k + 2 * n - 1] for k in cols]
        vals = [sum((a * b for a, b in zip(aa, row)), F()) for row in B]
        live = [j for j, v in enumerate(vals) if v]
        require(live, 'exact construction obligation')
        pivot = min(live, key=lambda j: (int(vals[j].degree()), j))
        vals[0], vals[pivot] = (vals[pivot], vals[0])
        B[0], B[pivot] = (B[pivot], B[0])
        for j in range(1, len(B)):
            a, b = (vals[0], vals[j])
            if not b:
                continue
            g, s, t = a.xgcd(b)
            ad, bd = (a // g, b // g)
            U, V = (B[0], B[j])
            B[0] = [s * u + t * v for u, v in zip(U, V)]
            B[j] = [-bd * u + ad * v for u, v in zip(U, V)]
            vals[0], vals[j] = (g, F())
        B = reduce(B[1:])
    for row in B:
        for i in range(1, n + 1):
            require(not sum((p * x ** ee[i - k + 2 * n - 1] for p, k in zip(row, cols)), F()), 'exact construction obligation')
    return B

def det(a):
    a = [r[:] for r in a]
    previous = P([1])
    sign = 1
    for k in range(len(a) - 1):
        if not a[k][k]:
            j = next((j for j in range(k + 1, len(a)) if a[j][k]), None)
            if j is None:
                return P()
            a[k], a[j] = (a[j], a[k])
            sign = -sign
        for i in range(k + 1, len(a)):
            for j in range(k + 1, len(a)):
                value = a[k][k] * a[i][j] - a[i][k] * a[k][j]
                q, r = divmod(value, previous)
                require(not r, 'exact construction obligation')
                a[i][j] = q
        previous = a[k][k]
    return sign * a[-1][-1]

def qbinom(n, k):
    if k < 0 or k > n:
        return P()
    row = [P([1])]
    for a in range(1, n + 1):
        row = [P([1])] + [row[b - 1] + Y ** b * row[b] for b in range(1, a)] + [P([1])]
    return row[k]

def val(p):
    return next((j for j, x in enumerate(p) if x), 10 ** 9)

def mul(a, b):
    out = [P() for _ in range(len(a) + len(b) - 1)]
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out

def primitive(v):
    g = P()
    for x in v:
        g = g.gcd(x)
    require(g, 'exact construction obligation')
    return [x // g for x in v]

def eval_scaled(p, L):
    return sum((int(x) * 8 ** j * 9 ** (L - j) for j, x in enumerate(p)))

def v2(x):
    require(x, 'exact construction obligation')
    x = abs(x)
    return (x & -x).bit_length() - 1

def popov_bits(rows):
    rows = [row[:] for row in rows if any(row)]

    def lead(row):
        return max(((p.bit_length() - 1, k) for k, p in enumerate(row)))
    pivots = {}
    for row in rows:
        while any(row):
            d, k = lead(row)
            if k not in pivots:
                pivots[k] = row
                break
            old = pivots[k]
            e, _ = lead(old)
            if d < e:
                pivots[k], row = (row, old)
                d, e = (e, d)
            old = pivots[k]
            row = [a ^ b << d - e for a, b in zip(row, old)]
    return sorted(pivots.values(), key=lead)

def p2(bits):
    return flint.nmod_poly([bits >> j & 1 for j in range(bits.bit_length())], 2)

def det2(a):
    a = [row[:] for row in a]
    one = flint.nmod_poly([1], 2)
    zero = flint.nmod_poly([], 2)
    previous = one
    for k in range(len(a) - 1):
        if not a[k][k]:
            found = next((j for j in range(k + 1, len(a)) if a[j][k]), None)
            if found is None:
                return zero
            a[k], a[found] = (a[found], a[k])
        for i in range(k + 1, len(a)):
            for j in range(k + 1, len(a)):
                numerator = a[k][k] * a[i][j] - a[i][k] * a[k][j]
                q, rem = divmod(numerator, previous)
                require(not rem, 'exact construction obligation')
                a[i][j] = q
        previous = a[k][k]
    return a[-1][-1] if a else one

def frame(n):
    require(n % 12 == 6, 'exact construction obligation')
    t = n // 2
    c = t + 1
    a = c // 2
    base = [P([1])]
    for j in range(t):
        base = mul(base, [P([1]), -Y ** (2 * j + 1)])
    out = []
    for omitted in range(t):
        shift = 2 * omitted * (t + 1)
        C = [sum((x * Y ** (shift - 2 * omitted * (d + h) + (d + h) % 2) for d, x in enumerate(base)), P()) for h in (0, 1)]
        B = primitive([C[1], -C[0]])
        Q = mul(base, B)
        common = [P([1])]
        for j in range(t):
            if j != omitted:
                common = mul(common, [P([1]), -Y ** (4 * j)])
        E = mul(common, Q[::2])
        O = mul(common, [Y * x for x in Q[1::2]])
        V = [(O if k % 2 else E)[k // 2 - a] for k in range(c, 2 * n + 1)]
        scale = max(((1 - k) ** 2 // 2 - val(x) for k, x in zip(range(c, 2 * n + 1), V) if x))
        R = []
        for k, x in zip(range(c, 2 * n + 1), V):
            power = scale - (1 - k) ** 2 // 2
            R.append(x * Y ** power if power >= 0 else x // Y ** (-power))
            if power < 0:
                require(not x % Y ** (-power), 'exact construction obligation')
        out.append(primitive(R))
    return out

def coefficient_primitive(row):
    g = math.gcd(*(abs(int(x)) for p in row for x in p))
    return [p // g for p in row]

def weak_popov(rows):

    def lead(row):
        d = max((int(p.degree()) for p in row))
        k = max((k for k, p in enumerate(row) if p.degree() == d))
        return (d, k, int(row[k][d]))
    while True:
        leads = [lead(row) for row in rows]
        pair = next(((i, j) for i in range(len(rows)) for j in range(i + 1, len(rows)) if leads[i][1] == leads[j][1]), None)
        if pair is None:
            return rows
        i, j = pair
        if leads[i][0] > leads[j][0]:
            i, j = (j, i)
        di, k, ai = leads[i]
        dj, _, aj = leads[j]
        g = math.gcd(ai, aj)
        rows[j] = coefficient_primitive([ai // g * v - aj // g * Y ** (dj - di) * u for u, v in zip(rows[i], rows[j])])

def uniform(n):
    t = n // 2
    require(n % 12 == 6, 'exact construction obligation')
    E, O = (P([1]), P())
    for j in range(1, t):
        E, O = (E + Y ** (2 * j + 1) * O, O + Y ** (2 * j + 1) * E)
    base = [P([1])]
    common = [P([1])]
    for j in range(t):
        base = mul(base, [P([1]), -Y ** (2 * j + 1)])
        if j:
            common = mul(common, [P([1]), -Y ** (4 * j)])
    Q = mul(base, [O, E])
    EE = mul(common, Q[::2])
    OO = mul(common, [Y * p for p in Q[1::2]])
    cols = list(range(t + 1, 4 * t + 1))
    sigma = 5 * t * t - 2 * t
    R = []
    for k in cols:
        s = k // 2 - (t + 1) // 2
        v = (OO if k % 2 else EE)[s]
        power = sigma - (k - 1) ** 2 // 2
        if power >= 0:
            R.append(v * Y ** power)
        else:
            q, rem = divmod(v, Y ** (-power))
            require(not rem, 'exact construction obligation')
            R.append(q)
    for i in range(1, n + 1):
        require(not sum((p * Y ** ((i - k) ** 2 // 2) for k, p in zip(cols, R)), P()), 'exact construction obligation')
    require(int(R[-1][0]) == -1, 'exact construction obligation')
    L = max((int(p.degree()) for p in R))
    l1 = sum((abs(int(x)) for p in R for x in p))
    require(L <= (17 * t * t - 8 * t + 1) // 2 <= 9 * t * t and l1 <= 2 ** (3 * t - 2), 'exact construction obligation')
    weights = [val(p) + (n + 1 - k) ** 2 // 2 for k, p in zip(cols, R)]
    require(weights[-1] < min(weights[:-1]), 'exact construction obligation')
    rr = [eval_scaled(p, L) for p in R]
    rw = [v2(x) + 3 * ((n + 1 - k) ** 2 // 2) for k, x in zip(cols, rr) if x]
    require(rw[-1] < min(rw[:-1]), 'exact construction obligation')
    require(max((abs(x) for x in rr)) <= 9 ** L * l1 < 9 ** (n * n + 1) * 2 ** (16 * n * n), 'exact construction obligation')
    for s in (0, 1):
        M = 18 * n + s
        Ebound = 328 * n * n + (106 + 36 * s) * n + s * s + 6 * s
        Vbound = 540 * n * n + (160 + 57 * s) * n + (3 * s * s + 17 * s) // 2 + 7
        require(max((k * (2 * M + 5) + (M - k) ** 2 + 6 * (M - k) for k in range(2 * n + 1))) == Ebound, 'exact construction obligation')
        require(3 * (M * (M - 1) // 2 + M * (n + 1)) + 7 * (M + n + 1) == Vbound, 'exact construction obligation')
    out = dict(n=n, unreduced_degree=L, global_coefficient_norm=l1, weighted_last_gap=weights[-2] - weights[-1], odd_last=int(R[-1][0]), first_free_constant=int(R[n][0]), paid=True)
    return (out, R)
