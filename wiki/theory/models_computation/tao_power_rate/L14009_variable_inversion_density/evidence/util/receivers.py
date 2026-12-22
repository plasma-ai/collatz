"""Derive starting cells from the six score hypotheses."""

from __future__ import annotations

import subprocess
import sys
from bisect import bisect_right
from fractions import Fraction as F
from functools import cache, lru_cache
from itertools import accumulate
from math import ceil, comb, isqrt
from pathlib import Path

import nested as seed

assets = Path(__file__).resolve().parents[1] / 'assets'
targets = (2230, 2260, 2280, 2300, 2340, 2400)
projection = 600
threshold = F('4.755')
K = 3 * 2**65
rho = F('.88521066643466')
alpha = F('8.2') / F('8.475')
sigma = F('.041750169')
eps = F('2e-9')
mean = rho * (F('8.2') - F('4e-10'))
marks = 2086940214426410879076929400667441140213802487494862683991484086987190612
if not (
    rho == 1 - F('.19') * (F('.217702461085') + F('.196355326703') + F('.190096599398'))
):
    raise ArithmeticError(
        "rho == 1-F('.19')*(F('.217702461085')+F('.196355326703')+F('.190096599398'))"
    )


@lru_cache(None)
def tails(n):
    """P(Bin(n,1/2)>=k), k = 0,...,n+1."""
    t = [0] * (n + 2)
    a = 1
    for i in range(n, -1, -1):
        t[i] = t[i + 1] + a
        a = (a * i) // (n + 1 - i)
    if not (t[0] == 1 << n):
        raise ArithmeticError('t[0] == 1<<n')
    return t


def clock(h, i):
    k = 2044 - i
    if not (1 <= k <= 4223 - h):
        raise ArithmeticError('1 <= k <= 4223-h')
    L, U = 4087 - h, 4223 - h
    return F(tails(U)[k], 1 << U) - F(tails(L)[min(k, L + 1)], 1 << L)


def cap():
    if projection == 456:
        return F('.751') * rho * sum(clock(800, i) for i in range(335, 406))
    g = K * (F(1, 2**67) + F(3**600, 2**1028))
    return alpha * rho * g * sum(clock(1028, i) for i in range(450, 520))


def records():
    words = list(map(int, (assets / 'forecast.txt').read_text().splitlines()))
    if not (len(words) == 117 and all(0 <= d < 1 << 64 for d in words)):
        raise ArithmeticError('len(words)==117 and all(0<=d<1<<64 for d in words)')
    return [(max(1, d % 65536), d >> 16) for d in words]


def price(rec, q, n, h):
    if not (2156 <= q < n <= min(2400, q + 320)):
        raise ArithmeticError('2156 <= q < n <= min(2400,q+320)')
    if not (1028 <= h < 4088):
        raise ArithmeticError('1028 <= h < 4088')
    g = K * (F(1, 2**67) + F(1, 2**79) + F(3**n, 2**h))
    v = 0
    for i in range(2044 - (4223 - h), 2044):
        p = clock(h, i)
        if 100 * (2044 - i) <= 67 * (q - i):
            p = min(p, F(43356614239 + sum(d for j, d in rec if q - i < j), 2**48))
        v += p
    return g * v


def two_cuts(rec, q):
    if not (2170 <= q <= 2260):
        raise ArithmeticError('2170 <= q <= 2260')
    n = 2320 if q == 2230 else 2330
    h = 76 + (3**n).bit_length()
    if not (h < 3881 and F(3**2044, 2**h) * F(3, 2) ** (4223 - h) <= F(1, 2**80)):
        raise ArithmeticError('h<3881 and F(3**2044,2**h)*F(3,2)**(4223-h)<=F(1,2**80)')
    beta = F('.19') * F('.190096599398')
    return (
        (1 - beta) * price(rec, q, n, h)
        + beta * price(rec, 2276, n, h)
        + price(rec, n, 2400, 3881)
    )


def charge(rec, q):
    if not (2156 <= q <= 2400):
        raise ArithmeticError('2156 <= q <= 2400')
    if q == 2400:
        return 0
    if q < 2276 and projection == 600:
        return two_cuts(rec, q)
    h = 3881
    if not (F(3**2044, 2**h) * 3 ** (4223 - h) <= F(1, 2**80)):
        raise ArithmeticError('F(3**2044,2**h)*3**(4223-h) <= F(1,2**80)')
    if not (2**80 * F(3**519, 2**1028) <= F('2e-20')):
        raise ArithmeticError("2**80*F(3**519,2**1028) <= F('2e-20')")
    if not (F('.751') * 86 * F('2e-20') * 4224 * F(4223, 4) <= F('8e-10')):
        raise ArithmeticError("F('.751')*86*F('2e-20')*4224*F(4223,4) <= F('8e-10')")
    if not (F('1e-9') + (2 - rho) * F('8e-10') <= eps):
        raise ArithmeticError("F('1e-9')+(2-rho)*F('8e-10') <= eps")
    g = K * (F(1, 2**67) + F(1, 2**80) + F(3**2400, 2**h))
    loss = 0
    for i in range(2044 - (4223 - h), 2044):
        p = clock(h, i)
        if 100 * (2044 - i) <= 67 * (q - i):
            if not (2400 - i <= q - i + 320):
                raise ArithmeticError('2400-i <= q-i+320')
            V = F(43356614239 + sum(d for j, d in rec if q - i < j), 2**48)
            p = min(p, V)
        loss += p
    if q < 2276:
        beta = F('.19') * F('.190096599398')
        return (1 - beta) * g * loss + beta * charge(rec, 2276)
    return g * loss


def fractions(rec, q):
    s = alpha * (threshold + charge(rec, q))
    A = cap()
    if not (mean < A and s < A):
        raise ArithmeticError('mean < A and s < A')
    for b in range(1, 16):
        w = F(isqrt((2**b - 1) * 10**24) + 1, 10**12)
        if not (w * w >= 2**b - 1):
            raise ArithmeticError('w*w>=2**b-1')
        m = mean - s - sigma * w - F('3e-9') * 2**b
        if m <= 0:
            break
        value = m / (A - s - sigma * w / 2)
        if not (0 < value < 1):
            raise ArithmeticError('0<value<1')
        yield int(value * (1 << 40))


U = 10**10
period = 3**14
if not (period == 4782969):
    raise ArithmeticError('period == 4782969')
if not (21558404576 + 3**13 < 4509 * period):
    raise ArithmeticError('21558404576 + 3**13 < 4509 * period')
if not (6 * 4509 + 3 <= 31200):
    raise ArithmeticError('6*4509+3 <= 31200')


@cache
def knots(m):
    return [0] + list(accumulate(comb(m, i) for i in range(m + 1))) + [1 << m] * 24


def grows(m, x, y, k):
    """Prove the k+2 root bound at x/U is at least y/U."""
    if not (0 < x <= U and 1 <= k <= 6):
        raise ArithmeticError('0 < x <= U and 1 <= k <= 6')
    P = knots(m)
    if x == U:
        return y <= U
    b = 1 << m
    j = bisect_right(P, (x * b) // U) - 1
    if not (1 <= j <= m):
        raise ArithmeticError('1 <= j <= m')
    r = 4 * k
    f = (U * P[j + 1] - x * b) * P[j + r] + (x * b - U * P[j]) * P[j + 1 + r]
    return 4095 * f * x ** (k + 1) >= 4096 * (P[j + 1] - P[j]) * b * y ** (k + 2)


def improve(m, p):
    a, b = p, U
    while a + 1 < b:
        x = (a + b) // 2
        if any(grows(m, p, x, k) or grows(m, U - x, U - p, k) for k in range(1, 7)):
            a = x
        else:
            b = x
    return a


def starts():
    p = U * marks // 3**154
    clock = 846
    for k in range(6, 26):
        odd = 36 + 13 * k
        a = (clock - 187 * k + 276 + 106) // 107
        if not (187 * k - 276 + 107 * a >= clock):
            raise ArithmeticError('187*k-276+107*a >= clock')
        yield k, a, F(p, U)
        m = (3 ** (40 + odd)).bit_length() + 12
        if not ((1 << m) > 4096 * 3 ** (40 + odd)):
            raise ArithmeticError('(1<<m) > 4096*3**(40+odd)')
        p = improve(m, p)
        clock += m + 123


patch = 1308982066009466638238882209356222760515781612317493182994590234844
if not (patch * 3**13 == marks and 14348907 == 3**15):
    raise ArithmeticError('patch*3**13==marks and 14348907==3**15')


def prefix_starts():
    for row in (assets / 'prefix.txt').read_text().splitlines():
        d, a, b = map(int, row.split())
        clock = 246 + d
        z = F(min(a, b) * patch, 3**155)
        p = int(U * z)
        R = 115
        while clock <= 31 * 200:
            yield 41 + R, (clock + 30) // 31, int((1 << 36) * z)
            m = (3 ** (40 + R)).bit_length() + 12
            if not ((1 << m) > 4096 * 3 ** (40 + R)):
                raise ArithmeticError('(1<<m)>4096*3**(40+R)')
            clock += m + 123
            R += 13
            p = improve(m, p)
            z = F(p, U)


# Fractions of the native cylinder, recorded in units of 1/10000.
grid = (
    [0, 1, 5, 10, 15, 20, 25, 30, 35, 40, 45]
    + list(range(50, 1150, 25))
    + [
        1150,
        1200,
        1250,
        1300,
        1500,
        1750,
        2000,
        2500,
        3500,
        5000,
        7500,
        9000,
        9990,
        10000,
    ]
)
prices = (10, 25, 50, 100, 150, 190, 220, 270, 350, 400, 500, 640, 760)
if not (seed.scale == 2**52):
    raise ArithmeticError('seed.scale==2**52')


def vertices(rho):
    for b, p in enumerate(grid[:-1]):
        if grid[b + 1] > rho * 10000:
            break
        for k in range(b + 1, len(grid) - 1):
            if grid[k + 1] < rho * 10000:
                continue
            v = (rho * 10000 - grid[b + 1]) / (grid[k + 1] - grid[b + 1])
            if not (0 <= v <= 1):
                raise ArithmeticError('0<=v<=1')
            yield b, k, v


def lines(rec, q):
    if not (2170 <= q <= 2400):
        raise ArithmeticError('2170<=q<=2400')
    s = alpha * (threshold + charge(rec, q))
    c = cap() - s
    if not (0 < c):
        raise ArithmeticError('0<c')
    for L in prices:
        H = 4 * L * c
        rho = (mean - s - L * sigma**2 - F('3e-9') * (1 + H)) / c
        if rho <= F(grid[1], 10000):
            continue
        if not (rho < F(grid[-2], 10000)):
            raise ArithmeticError('rho<F(grid[-2],10000)')
        rows = [(b, k, ceil(seed.scale / (1 + H * v))) for b, k, v in vertices(rho)]
        if not (rows):
            raise ArithmeticError('rows')
        yield ceil(seed.scale / (1 + H)), rows


def evaluate(matrix, size, exe, rec, targets):
    data = [f'{len(matrix)} {size}'] + matrix
    for q in targets:
        blocks = list(lines(rec, q))
        if not (blocks):
            raise ArithmeticError('blocks')
        data.append(f'{q} {len(blocks)}')
        for z, block in blocks:
            data.append(f'{z} {len(block)}')
            data.extend(f'{b} {k} {t}' for b, k, t in block)
    text = subprocess.run(
        [str(exe)],
        input='\n'.join(data) + '\n',
        text=True,
        check=True,
        stdout=subprocess.PIPE,
    ).stdout
    rows_out = text.splitlines()
    if not (len(rows_out) == size * len(targets)):
        raise ArithmeticError('len(rows_out)==size*len(targets)')
    for i, row in enumerate(rows_out):
        q, j, bad = map(int, row.split())
        if not (q == targets[i // size] and j == i % size):
            raise ArithmeticError('q==targets[i//size] and j==i%size')
        yield q, j, seed.at_least(bad)


def quantiles(source, evaluator, curves, rec):
    mesh = grid[:-1]
    data = []
    for k, a, z in starts():
        i = (187 * k - 276 + 107 * a + 30) // 31
        if i <= 200:
            data.append(f'{77 + 13 * k} {i} {int(z * (1 << 36))}')
    data.extend(f'{n} {i} {p}' for n, i, p in prefix_starts())
    text = ' '.join(
        data + ['0', str(len(mesh))] + [str((p << 40) // 10000) for p in mesh[1:]]
    )
    cmd = [str(source), str(curves), 'address']
    output = subprocess.run(
        cmd, input=text, text=True, check=True, stdout=subprocess.PIPE
    ).stdout
    stream = iter(output.splitlines())
    count, size = map(int, next(stream).split())
    if not (count == len(mesh) and size > 0):
        raise ArithmeticError('count==len(mesh) and size>0')
    points = [tuple(map(int, next(stream).split())) for _ in range(size)]
    matrix = list(stream)
    if not (len(matrix) == count):
        raise ArithmeticError('len(matrix)==count')
    for q, j, x in evaluate(matrix, size, evaluator, rec, targets):
        n, C = points[j]
        if j == 0 or n != points[j - 1][0]:
            old = 0
        if x > old + 150 and x >= 2 * 65536:
            yield q + n - projection, C, x
            old = x


def revised(grid600, grid456, evaluator, curves):
    """Evaluate both tests separately and combine witnesses by maximum."""
    global threshold, prices, projection, alpha, sigma, mean
    threshold = F('4.352')
    prices = (20, 50, 100, 150, 200, 250, 320, 400, 500, 600, 700, 800, 900)
    with Path('union.txt').open('w') as out:
        for source, expected in ((grid600, 115374), (grid456, 89897)):
            if source == grid456:
                projection = 456
                alpha = F(1)
                sigma = F('.143852')
                mean = rho * (F('8.077') - F('1e-12'))
                prices = (4, 8, 12, 16, 20, 24, 28, 32, 36, 40, 46, 52, 60, 68, 76, 90)
            count = 0
            for row in quantiles(source, evaluator, curves, records()):
                print(*row, file=out)
                count += 1
            if count != expected:
                raise ArithmeticError((projection, count, expected))


if __name__ == '__main__':
    if sys.argv[1] == '--union':
        revised(*map(Path, sys.argv[2:]))
        sys.exit(0)
    if len(sys.argv) == 4:
        # Add the tilted grid only after checking the original two tables.
        with Path('starts.txt').open('a') as out:
            count = 0
            for row in quantiles(*map(Path, sys.argv[1:]), records()):
                print(*row, file=out)
                count += 1
            if count != 110431:
                raise ArithmeticError('unexpected tilted grid size')
        sys.exit(0)
    coarse, source, evaluator, curves = map(Path, sys.argv[1:])
    rec = records()
    if not (696364753 * 3**154 <= 10**10 * marks):
        raise ArithmeticError('696364753*3**154<=10**10*marks')
    six = Path('six.txt')
    with six.open('w') as out:
        for q in targets:
            rates = list(fractions(rec, q))
            if not (1 <= len(rates) <= 15):
                raise ArithmeticError('1<=len(rates)<=15')
            print(q, len(rates), *rates, file=out)
    with Path('starts.txt').open('w') as out:
        subprocess.run([coarse, curves, six], stdout=out, check=True)
        count = 0
        for row in quantiles(source, evaluator, curves, rec):
            print(*row, file=out)
            count += 1
        if not (count == 121324):
            raise ArithmeticError('count==121324')
    with Path('starts.txt').open() as inp:
        if not (sum(1 for line in inp) == 1328451 + 121324):
            raise ArithmeticError('sum(1 for line in inp)==1328451+121324')
