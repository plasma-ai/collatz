"""Check the adaptive sweeps, the reset and both counts from the continuation table."""

from fractions import Fraction as F
from math import ceil, isqrt
from pathlib import Path

assets = Path(__file__).resolve().parents[1] / 'assets'
scale = 2**40


def price():
    # Keep only two layers, each on 1458 unit states.
    law = [
        tuple(map(int, l.split()))
        for l in (assets / 'stationary.txt').read_text().splitlines()
    ]
    states = [x for x in range(len(law)) if x % 3]
    index = {x: i for i, x in enumerate(states)}
    rows = []
    for x in states:
        w, h = law[x]
        rows.append((index[1094 * x % 2187], index[1094 * (3 * x + 1) % 2187], w, h))
    f = [[scale] for x in states]
    for t in range(60):
        g = []
        for i, j, w, h in rows:
            a = f[i] + [0]
            b = [0] + f[j]
            g.append(
                [((w - h) * u + h * v + w - 1) // w for u, v in zip(a, b, strict=True)]
            )
        f = g
    total = sum(map(max, zip(*f)))
    return total


if not (F(price(), scale) ** 1000 < 2**30):
    raise ArithmeticError('F(price(), scale) ** 1000 < 2 ** 30')
law = [
    tuple(map(int, line.split()))
    for line in (assets / 'stationary.txt').read_text().splitlines()
]
if not (len(law) == 2187):
    raise ArithmeticError('len(law) == 2187')
for i, (w, h) in enumerate(law):
    if not i % 3:
        if not (w == h == 0):
            raise ArithmeticError('w == h == 0')
        continue
    if not (0 < h < w and h == law[(i + 729) % 2187][1]):
        raise ArithmeticError('0 < h < w and h == law[(i + 729) % 2187][1]')
    w0, h0 = law[2 * i % 2187]
    if not (w == w0 - h0 + (3 * law[(2 * i - 1) // 3][1] if i % 3 == 2 else 0)):
        raise ArithmeticError(
            'w == w0 - h0 + (3 * law[(2 * i - 1) // 3][1] if i % 3 == 2 else 0)'
        )
L, U = F('1.58496'), F('1.585')
if not (2**4953 < 3**3125 and 3**200 < 2**317):
    raise ArithmeticError('2 ** 4953 < 3 ** 3125 and 3 ** 200 < 2 ** 317')

# Outward bounds for powers of two. All 48 roots are rounded down.
Q = 1 << 96
roots = []
v = 2 * Q
for j in range(48):
    v = isqrt(v * Q)
    roots.append(v)


def low(x):
    x = F(x)
    i = x // 1
    k = (x - i) * 2**48 // 1
    y = Q
    for j, root in enumerate(roots):
        if (k >> (47 - j)) & 1:
            y = y * root // Q
    return F(y, Q) * F(2) ** i


def high(x):
    return 1 / low(-x)


# Values at S = sqrt(2)-1, 1/2, 1, 3/2, sqrt(8)-1, 2.
if not (F('.18') * (high(F(1, 2)) - 1) < F('.075')):
    raise ArithmeticError("F('.18') * (high(F(1, 2)) - 1) < F('.075')")
if not (high(F('.584')) < F(3, 2)):
    raise ArithmeticError("high(F('.584')) < F(3, 2)")
if not (F('.73') * F('.584') - F('.29') > F('.09')):
    raise ArithmeticError("F('.73') * F('.584') - F('.29') > F('.09')")
if not (F('.73') - F('.29') == F('.44')):
    raise ArithmeticError("F('.73') - F('.29') == F('.44')")
if not (high(F('1.3219')) < F(5, 2)):
    raise ArithmeticError("high(F('1.3219')) < F(5, 2)")
if not (F('1.49') * F('1.3219') - F('1.05') > F('.919')):
    raise ArithmeticError("F('1.49') * F('1.3219') - F('1.05') > F('.919')")
if not (F('.919') + F('.802') * (high(F(3, 2)) - F('2.5')) < F('1.185')):
    raise ArithmeticError(
        "F('.919') + F('.802') * (high(F(3, 2)) - F('2.5')) < F('1.185')"
    )
if not (F('2.99') * L - F('3.30') > F('1.32')):
    raise ArithmeticError("F('2.99') * L - F('3.30') > F('1.32')")


def root100(x):
    # Verify the rounded-up 100th root by integer powers.
    lo, a = 0, 2**32
    while a - lo > 1:
        mid = (lo + a) // 2
        if F(mid, 2**32) ** 100 >= x:
            a = mid
        else:
            lo = mid
    if not (F(a, 2**32) ** 100 >= x):
        raise ArithmeticError('F(a, 2 ** 32) ** 100 >= x')
    return F(a, 2**32)


area = sum(high(-F(c)) for c in ['0', '.09', '.44', '.919', '1.32']) / 2
area += sum(root100(F(2) ** 330 / F(2 + j, 2) ** 299) for j in range(5, 61)) / 2
area += root100(F(2) ** 330 / 31**199) / F('1.99')
if not (area < F('2.27451') and area + F(3, 1024) < F('2.27745')):
    raise ArithmeticError("area < F('2.27451') and area + F(3, 1024) < F('2.27745')")
I = F(4, 3) + F(1, 32)
gain = F('.6018')
if not (high(gain + F('.154') * U) * F('2.27745') < 3 * I):
    raise ArithmeticError("high(gain + F('.154') * U) * F('2.27745') < 3 * I")


# Sum q over a translate of the integers. Beyond the two endpoints
# each term decreases by a factor at least two at each further step.
def stage(x, l, a, b, price):
    t = ceil(U * (l - 1)) + 10
    if not (t >= 210 and F(8505647, 2**20) + F(320, 2**160) < F('8.11162')):
        raise ArithmeticError(
            "t >= 210 and F(8505647, 2 ** 20) + F(320, 2 ** 160) < F('8.11162')"
        )
    # Subtract even the whole opposing exponential at the endpoint.
    if not (
        a * low(F('.016') * 600) * (low(F('.016')) - 1) - b * high(-F('.04') * 600) > 1
    ):
        raise ArithmeticError(
            "a * low(F('.016') * 600) * (low(F('.016')) - 1) - b * high(-F('.04') * 600) > 1"
        )
    if not (
        b * low(F('.04') * 300) * (low(F('.04')) - 1) - a * high(-F('.016') * 300) > 1
    ):
        raise ArithmeticError(
            "b * low(F('.04') * 300) * (low(F('.04')) - 1) - a * high(-F('.016') * 300) > 1"
        )

    def q(j):
        z = a * low(-F('.016') * j) + b * low(F('.04') * j)
        return F(ceil(Q * high(-z)), Q)

    total = sum(q(j) for j in range(-600, 301)) + q(-600) + q(300)
    # Linear interpolation in center raises the expectation by <= .011%.
    if not (high(F('.04')) < F('1.03') and F('.04') * F('.7') == F('.028')):
        raise ArithmeticError(
            "high(F('.04')) < F('1.03') and F('.04') * F('.7') == F('.028')"
        )
    if not (sum((F('.7') ** i / d for i, d in enumerate([1, 1, 2, 6, 24]))) > 2):
        raise ArithmeticError(
            "sum((F('.7') ** i / d for i, d in enumerate([1, 1, 2, 6, 24]))) > 2"
        )
    if not (F('.028') ** 2 * F('1.03') / 8 < F('.00011')):
        raise ArithmeticError("F('.028') ** 2 * F('1.03') / 8 < F('.00011')")
    moment = F('1.00011') * (
        a * F('1.016') * high(F('.00003905') * t)
        + b * F('1.08') * high(F('.000181625') * t)
    )
    if not (total * I * high(moment) < low(price)):
        raise ArithmeticError('total * I * high(moment) < low(price)')
    # The joint estimate includes the full unit offset above the rounded grid.
    extra = 1 + F('.662807') + F('.098651') - F('2.5337') + F('8.11162') - F('.846')
    y = F('.154') * (x + F('.03')) + F('.000226') * t + price + extra - gain
    print(
        'steps, count weight sum, mean log charge, output divergence',
        t + 60,
        float(total),
        float(moment),
        float(y),
    )
    return t + 60, y


n, a = 11748, 6136
t, x = stage(F('66.265') + F('.087175') * n, n, F('.33'), F('.02'), F('9.0096'))
u, y = stage(x, a, F('.74'), F('.107'), F('8.5088'))
if not ((t, u) == (18689, 9794)):
    raise ArithmeticError('(t, u) == (18689, 9794)')
if not (x == F('187.0370746') and y == F('45.4085914884')):
    raise ArithmeticError("x == F('187.0370746') and y == F('45.4085914884')")

# Use all affordable continuation tests with the same 17-step reset.
P = 20909
cells = [
    tuple(map(int, l.split()))
    for l in (assets / 'continuations.txt').read_text().splitlines()
]
if not (len(cells) == len(set(cells)) == 165):
    raise ArithmeticError('len(cells) == len(set(cells)) == 165')
costs = []
for q, c, e in cells:
    if not (2958 <= q <= 3271 and 21731 <= c <= 22258 and (c % 31 == 0) and (e > 0)):
        raise ArithmeticError(
            '2958 <= q <= 3271 and 21731 <= c <= 22258 and (c % 31 == 0) and (e > 0)'
        )
    price = c + 17 - L * (q + 7 - 2400)
    failure = F(ceil(Q * high(-F(e, 65536))), Q)
    charge = 52 * low(F(7, 107) * (P - price))
    factor = F(ceil(Q * high(-charge)), Q)
    costs.append((price, q + 6, failure, factor))
costs.sort()
H, R, X = F('1.75'), F('.883'), F('46.682')


def check_plateau(m):
    # For these upper bounds on failures and test values, take the
    # largest possible mean, allowing arbitrary dependencies.
    survival = F(1)
    mean = F(0)
    for _, need, failure, factor in costs:
        if (m is not None and need > m) or failure >= survival:
            continue
        mean += (survival - failure) * factor
        survival = failure
    value = X
    if m is not None:
        value -= R * low(F('.04') * (3100 - m)) + H * low(F('.016') * (3100 - m))
    if not (mean + survival <= low(-value)):
        raise ArithmeticError('mean + survival <= low(-value)')


for m in sorted(set(i for _, i, _, _ in costs)):
    check_plateau(m - 1)
check_plateau(None)
print('verified plateau count', len(set(i for _, i, _, _ in costs)) + 1)


# Joint upper bound on the expected price of the lost trits.
def mark_cost(b, k, f):
    return (
        f * high(k * (u + 1) - b * (a - 3100)),
        f * high(k * t - b * (n - a)),
        b - U * k,
    )


h4, m4, r4 = mark_cost(F('.04'), F('.01213'), F('1.08'))
h1, m1, r1 = mark_cost(F('.016'), F('.0048184'), F('1.03'))
mn = F('1.016') * high(-F('.00474030') * t + F('.016') * (n - a))
A, B = R * h4, H * h1
s, g, j = F('.0145'), F('.3252'), F('.28')
for i in range(1, 321):
    loss = A * (high(r4 * i) - 1) + B * (high(r1 * i) - 1)
    if not (
        loss
        <= s * low(F('.04') * i)
        + g * (low(F('.016') * i) - 2 * j + j * j * low(-F('.016') * i))
    ):
        raise ArithmeticError(
            "loss <= s * low(F('.04') * i) + g * (low(F('.016') * i) - 2 * j + j * j * low(-F('.016') * i))"
        )
if not (A * high((r4 - F('.04')) * 320) + B * high((r1 - F('.04')) * 320) < s):
    raise ArithmeticError(
        "A * high((r4 - F('.04')) * 320) + B * high((r1 - F('.04')) * 320) < s"
    )
ex = X - A - B - s * m4 - g * (m1 - 2 * j + j * j * mn)
p = (ex - y) / 52
if not (ex > F('45.48381') and p > F('.00144')):
    raise ArithmeticError("ex > F('45.48381') and p > F('.00144')")
print('tail coefficients and moments', *(float(k) for k in [A, B, m4, m1, mn]))
print('mean test exponent and Holder input', float(ex), float(p))

# Reset words on each seven-trit class.
f = [[0, 1, 1]] + [[0] * (3 ** (i + 1)) for i in range(1, 7)]
for step in range(17):
    for i in range(6, 0, -1):
        v, w = f[i], f[i - 1]
        f[i] = [
            v[2 * k % len(v)] + (w[(2 * k - 1) // 3 % len(w)] if k % 3 == 2 else 0)
            for k in range(len(v))
        ]
if not (min(f[6][1::3] + f[6][2::3]) >= 3):
    raise ArithmeticError('min(f[6][1::3] + f[6][2::3]) >= 3')

# Deadlines, starting law and Holder.
vals = [w for w, h in law if w]
if not (1458 * min((i for i in vals if i)) >= F('.379') * sum(vals)):
    raise ArithmeticError("1458 * min((i for i in vals if i)) >= F('.379') * sum(vals)")
if not ((F('.873') * 2 / (3 * F('.16') * F('.379'))) ** 1000 < 2**3265):
    raise ArithmeticError(
        "(F('.873') * 2 / (3 * F('.16') * F('.379'))) ** 1000 < 2 ** 3265"
    )
if not (5 + U * n <= 26500 and 319 < L * n and (1536**11 < 2**120)):
    raise ArithmeticError(
        '5 + U * n <= 26500 and 319 < L * n and (1536 ** 11 < 2 ** 120)'
    )
if not (n - 2230 + 20001 + F(8, 3) * (5 + U * n) < 80000 and 160001 < 2**18):
    raise ArithmeticError(
        'n - 2230 + 20001 + F(8, 3) * (5 + U * n) < 80000 and 160001 < 2 ** 18'
    )
min_u = ceil(U * (2964 - 1)) + 70
if not (L * n + 4 - (n - 2230) > 8000):
    raise ArithmeticError('L * n + 4 - (n - 2230) > 8000')
if not (13121 + F('.41504') * 80000 < t + min_u + 17 + 21731 + 3 + L * 2230):
    raise ArithmeticError(
        "13121 + F('.41504') * 80000 < t + min_u + 17 + 21731 + 3 + L * 2230"
    )
top = t + u + 17 + 22258 + 11 + U * (n - 2964 + 2400)

cutoff = ceil(top + 135002)
if not (cutoff == 203498 and F(9, 4) < 4):
    raise ArithmeticError('cutoff == 203498 and F(9, 4) < 4')
mass, cost = F('.19'), F('62.011')
saving = F('1.236')
if not (low(63 - cost - saving) * mass >= F('.16')):
    raise ArithmeticError("low(63 - cost - saving) * mass >= F('.16')")
if not (len(vals) == 1458 and max(vals) <= F('5.238') * min(vals)):
    raise ArithmeticError("len(vals) == 1458 and max(vals) <= F('5.238') * min(vals)")
y_final = y - F('.154') ** 2 * saving
p_final = (ex - y_final) / 52
if not (y_final == F('45.3792785124') and p_final > F('.00201040')):
    raise ArithmeticError("y_final == F('45.3792785124') and p_final > F('.00201040')")
d = F('1.09') ** 2 * high(F('.00908') * (t + u))
z = F('5.238') / mass
base = P + F('.087175') * n + cost + F('.6') + 72
E = 25908
if not (d**100 * z**7 < p_final**107 * low((E - base) * 7)):
    raise ArithmeticError('d ** 100 * z ** 7 < p_final ** 107 * low((E - base) * 7)')
if not (5 + U * n + 6 < 18632):
    raise ArithmeticError('5 + U * n + 6 < 18632')
if not (2000 < F('.0852') * cutoff + 14 < 17353 < E + 194):
    raise ArithmeticError("2000 < F('.0852') * cutoff + 14 < 17353 < E + 194")
print('final divergence and Holder input', float(y_final), float(p_final))
print('clock cutoff, timed and limiting exponents', cutoff, E + 194, E)

# Compare the four divisors in products.cpp to their exponential bases.
for divisor, rate in [
    (2165615541, '.012130'),
    (2058690774, '-.06092'),
    (2154667934, '.00481840'),
    (2140439185, '-.00474030'),
]:
    if F(divisor, 2**31) > low(F(rate)):
        raise ArithmeticError('product divisor exceeds stated rate')
