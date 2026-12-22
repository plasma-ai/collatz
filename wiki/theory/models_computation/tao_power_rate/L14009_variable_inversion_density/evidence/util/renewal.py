"""Bound the initial loss on both calendars and resume the power induction."""

from __future__ import annotations

import json
from fractions import Fraction as Q
from math import isqrt
from pathlib import Path

from calendar_bounds import D, H, L, Y, fees

F = Q
assets = Path(__file__).resolve().parents[1] / 'assets'
data = json.loads((assets / 'renewal.json').read_text())
ledger = {'e': data['ledger_e'], 'f': fees, 'y': data['ledger_y']}
power_e = data['power_e']
raw = [int(z, 16) for z in data['atoms']]
rows = int(data['renew'], 16)
record = list(map(int, (assets / 'forecast.txt').read_text().splitlines()))
if not (len(record) == 117 and len(raw) == 53):
    raise ArithmeticError('len(record) == 117 and len(raw) == 53')
cap = Q(376, 1000)
scale = S = 10**12
Z = 1 << 44
lo = [2 * d - l for d, l in zip(D, L)]
hi = [2 * d + h for d, h in zip(D, H)]


def cdf(k, n):
    """Numerator of P(the kth mark by u) over 2^u, 0 <= u <= n."""
    a = [0] * (n + 1)
    c = 1
    for u in range(k, n + 1):
        a[u] = 2 * a[u - 1] + c
        c = c * u // (u + 1 - k)
    return a


def before(t, A, B, C):
    """Floor of Z times the summed arrival probability from [A,B]."""
    n = t - A
    m = t - B - 1
    if n <= 0:
        return 0
    return (Z * (C[n] - (C[m] << (n - m) if m >= 0 else 0))) >> n


def miss(t, A, B, C):
    """Floor of Z times the probability of missing the target [A,B]."""
    m = A - 1 - t
    n = B - t
    if n <= 0:
        return Z
    return Z - ((Z * (C[n] - (C[m] << (n - m) if m >= 0 else 0)) + (1 << n) - 1) >> n)


def entrance(d, L, R):
    G = cdf(d[1] - d[0], R[1] - L[0])
    H = cdf(d[2] - d[1], R[2] - L[1])
    paid = sum(
        before(t, L[0], R[0], G) * max(0, Z - 1 - miss(t, L[2], R[2], H))
        for t in range(L[1], R[1] + 1)
    )
    if not F('.376') * (R[0] - L[0] + 1 - F(paid, Z**2)) <= F('.639'):
        raise ArithmeticError(
            "F('.376') * (R[0] - L[0] + 1 - F(paid, Z ** 2)) <= F('.639')"
        )


def saved(d, L, R):
    """Savings at one generation, rounded down in units of 10^-12."""
    a, b, c = [d[i + 1] - d[i] for i in range(3)]
    D = 136
    G = cdf(a, R[1] - L[0] + D)
    H = cdf(a + b, R[2] - L[0] + D)
    K = cdf(b, R[2] - L[1] + D)
    T = cdf(c, R[3] - L[2] + D)
    if not R[2] - L[2] + 1 >= D:
        raise ArithmeticError('R[2] - L[2] + 1 >= D')
    total = 0
    for bounds, sign in [(L, -1), (R, 1)]:
        for off in range(1, D + 1):
            r = bounds[2] + sign * off
            total += Z * before(r, L[0], R[0], H) * miss(r, L[3], R[3], T)
            t = bounds[1] + sign * off
            p = before(t, L[0], R[0], G)
            for j in range(D):
                r = bounds[2] - sign * j
                n = r - t
                if n < b:
                    continue
                w = (Z * (K[n] - 2 * K[n - 1])) >> n
                total += p * w * miss(r, L[3], R[3], T)
    return 376 * S * total // (1000 * Z**3)


def root_down(x):
    if not x >= 0:
        raise ArithmeticError('x >= 0')
    return F(isqrt(int(S * S * x)), S)


lower = L


def earlier():
    d, l, h = D, lower, H
    e, f, y = ledger['e'], list(fees), ledger['y']
    TARGET = Q('4.755')

    L = [2 * u - v for u, v in zip(d, l)]
    R = [2 * u + v for u, v in zip(d, h)]
    entrance(d, L, R)
    W = [F('.376') * (b - a + 1) for a, b in zip(L, R)]
    for j in range(28):
        f[j] -= saved(d[j:], L[j:], R[j:])
        if not f[j] >= 0:
            raise ArithmeticError('f[j] >= 0')

    def intercept(j, a):
        return F(e[j], S) / (2 * (a + root_down(a * a + 1 / W[j])))

    x = F('3.132')
    ratios = [F('.604'), F('.686'), F('.798')]
    for k in range(4):
        debit = x if k == 3 else 0
        for j in range(3):
            t = 1 if j < k else 1 - ratios[k]
            debit += (intercept(j, F('.19') * t) + F(f[j], S)) / t
        if not debit <= TARGET - F('.639'):
            raise ArithmeticError((k, float(debit)))

    Y = [x / z for z in ratios] + [x]
    for j in range(3, 28):
        b = Y[j - 3]
        if not 0 < b <= W[j] / 2:
            raise ArithmeticError('0 < b <= W[j] / 2')
        cost = root_down(b - b * b / W[j]) + F(1, S)
        w = Y[j] - F(f[j], S) - F(e[j], S) * cost
        Y.append(F(int(S * w), S))
        if not Y[-1] > 0:
            raise ArithmeticError('Y[-1] > 0')
    if not Y[28] >= F(y[28], S):
        raise ArithmeticError('Y[28] >= F(y[28], S)')
    if not all((Y[j] * y[28] <= Y[28] * y[j] for j in range(25, 28))):
        raise ArithmeticError(
            'all((Y[j] * y[28] <= Y[28] * y[j] for j in range(25, 28)))'
        )
    print(
        'Y28',
        Y[28],
        'old',
        F(y[28], S),
    )


earlier()
nodes = [max(1, r % 65536) for r in record]
drops = [r // 65536 for r in record]
bottom = 43356614239
if not sum(drops) + bottom == 2**48:
    raise ArithmeticError('sum(drops) + bottom == 2 ** 48')


def row(j):
    z = rows >> (637 * (117 + j))
    data = []
    for i in range(z % 128):
        k = (z >> (7 + 9 * i)) % 512
        if not k < 400:
            raise ArithmeticError('k < 400')
        a = (raw[k // 8] >> (224 * (k % 8))) % 2**224
        data.append(
            tuple((a >> (16 * i)) % 65536 for i in range(6))
            + ((a >> 96) % 2**64, a >> 160)
        )
    return data


def hit_weight(x, m):
    def tail(k):
        return (x >> (64 * max(0, k))) % (2**64 - 1)

    return bottom * tail(0) + sum(d * tail(m + 1 - n) for n, d in zip(nodes, drops))


def prices(j):
    # The original schedule through date 29, then reveal the next date.
    m, n = D[j + 3] - D[j], D[j + 4] - D[j]
    c = 4 if j < 30 else 12
    k = (D[min(30, j + 2)] if j < 30 else D[j + 1]) - D[j]
    bands = row(j)
    h = bands[0][1]
    if not (0 <= k <= 67 * m // 100 and k <= h + 1):
        raise ArithmeticError('0 <= k <= 67 * m // 100 and k <= h + 1')
    if not (bands[0][2] == m and bands[-1][3] >= n):
        raise ArithmeticError('bands[0][2] == m and bands[-1][3] >= n')
    if not all((a[0] == c for a in bands)):
        raise ArithmeticError('all((a[0] == c for a in bands))')
    value = 0
    term = 1
    for i in range(k):
        value += term
        term = term * (h - i) // (i + 1)
    reveal = (value * 2**48 + 2**h - 1) // 2**h
    energy = Q(sum(a[6] ** 2 for a in bands), 2**120)
    omitted = sum(a[7] if c == 4 else 16 for a in bands)
    weight = hit_weight(raw[51 if c == 4 else 52], m)
    price = Q((omitted + reveal) * 2**48 + ((n - m + 319) // 320) * weight, 2**96)
    return energy, price


def deficit(k, t):
    # Twice the expected positive part of k minus a fair binomial.
    if not 0 <= k <= t:
        raise ArithmeticError('0 <= k <= t')
    term = 1
    total = 0
    for i in range(k):
        total += (k - i) * term
        term = term * (t - i) // (i + 1)
    return Q(2 * total, 2**t)


def endpoint(j, hi):
    if j < 28:
        a, b = j, j + 3
    elif j < 30:
        return 0
    else:
        a, b = j - 1, j + 1
    u, v = lo[b] - lo[a], hi[b] - hi[a]
    m = D[b] - D[a]
    charge = cap * (deficit(u - m, u) + deficit(m, v))
    if j < 28:
        charge -= Q(saved(D[j:], lo[j:], hi[j:]), scale)
    return charge


def up(x):
    return Q(isqrt(int(x * scale**2)) + 1, scale)


def check(high, threshold, loss, x, ratios):
    hi = [2 * d + h for d, h in zip(D, high)]
    W = [cap * (l + h + 1) for l, h in zip(L, high)]
    E, F = [], []
    for j in range(67):
        e, f = prices(j)
        E.append(up(W[j] * e))
        q = endpoint(j, hi) + W[j] * f
        if not q >= 0:
            raise ArithmeticError('q >= 0')
        F.append(Q(int(q * scale) + 1, scale))

    for k in range(4):
        charge = x if k == 3 else 0
        for j in range(3):
            t = 1 if j < k else 1 - ratios[k]
            p = Q('.19') * t * Q(ledger['e'][j], scale) / E[j]
            intercept = 1 / (2 * (p + root_down(p * p + 1 / W[j])))
            charge += (F[j] + E[j] * intercept) / t
        if not charge <= threshold - loss:
            raise ArithmeticError((k, float(charge)))

    y = [x / r for r in ratios] + [x]
    for j in range(3, 67):
        b = y[j - 3]
        if not 0 < b <= W[j] / 2:
            raise ArithmeticError('0 < b <= W[j] / 2')
        q = y[j] - F[j] - E[j] * up(b - b * b / W[j])
        if not q > 0:
            raise ArithmeticError('q > 0')
        y.append(Q(int(q * scale), scale))

    print('threshold', float(threshold))
    for j in range(64, 68):
        print('date', j, 'new', float(y[j]), 'prior', Y[j] / scale)
    if not y[67] >= Q(Y[67], scale):
        raise ArithmeticError('y[67] >= Q(Y[67], scale)')
    if not all((y[j] * Y[67] <= Y[j] * y[67] for j in range(64, 67))):
        raise ArithmeticError(
            'all((y[j] * Y[67] <= Y[j] * y[67] for j in range(64, 67)))'
        )

    return E, F


high = list(H)
high[1:3] = [174, 189]
if not all((high[i] <= high[i + 1] and high[i] + L[i] + 1 <= 2**23 for i in range(3))):
    raise ArithmeticError(
        'all((high[i] <= high[i + 1] and high[i] + L[i] + 1 <= 2 ** 23 for i in range(3)))'
    )
hi = [2 * d + h for d, h in zip(D, high)]
G = cdf(D[1] - D[0], hi[1] - lo[0])
T = cdf(D[2] - D[1], hi[2] - lo[1])
paid = sum(
    before(t, lo[0], hi[0], G) * max(0, Z - 1 - miss(t, lo[2], hi[2], T))
    for t in range(lo[1], hi[1] + 1)
)
debit = cap * (hi[0] - lo[0] + 1 - Q(paid, Z**2))
if not debit < Q('.424273'):
    raise ArithmeticError("debit < Q('.424273')")
print('debit', float(debit))
errors, charges = check(
    high, Q('4.352'), Q('.424273'), Q('2.887'), [Q('.577'), Q('.657'), Q('.781')]
)

# Cap the totals for the family with all weights equal to one.
upper = 52 + sum(charges) + 10 * sum(errors)
for j in range(67, 144):
    upper += Q(10 * power_e[j - 30] + ledger['f'][j], scale)
if not upper < 77:
    raise ArithmeticError('upper < 77')
print('upper', float(upper))
