"""Exact finite checks; see the owning evidence page for scope."""

def need(condition, message):
    if not condition:
        raise ValueError(message)

from fractions import Fraction as F
from functools import lru_cache

def T(x):
    return x // 2 if x % 2 == 0 else (3 * x + 1) // 2

def run(x, L):
    w = ''
    for _ in range(L):
        w += str(x % 2)
        x = T(x)
    return (w, x)

def v2(x):
    return (x & -x).bit_length() - 1

@lru_cache(None)
def clear(a, kappa):
    z = F(3 ** a - kappa, 2 * 3 ** a)
    w = ''
    need(z > 0, 'exact obligation: z > 0')
    while z.denominator > 1:
        e = z.numerator % 2
        w += str(e)
        z = (3 * z + 1) / 2 if e else z / 2
        need(len(w) < 20 * a + 100, 'exact obligation: len(w) < 20 * a + 100')
    need(w.count('1') == a, "exact obligation: w.count('1') == a")
    need(0 < z + 1 <= F(3 ** (a + 1) + 1, 2 ** (a + 1)), 'exact obligation: 0 < z + 1 <= F(3 ** (a + 1) + 1, 2 ** (a + 1))')
    return (int(z), w)

def exit_plus_two(b, y):
    x = 3 ** b * y + 2
    v = v2(y)
    q, s = divmod(v, 2)
    wx, X = run(x, 2 * q)
    wy, Y = run(y, 2 * q)
    need(wx == '01' * q and wy == '00' * q and (X == 3 ** (b + q) * Y + 2), "exact obligation: wx == '01' * q and wy == '00' * q and (X == 3 ** (b + q) * Y + 2)")
    if s == 0:
        ux, XX = run(X, 1)
        uy, YY = run(Y, 1)
        a = b + q
        k = 7
        need((ux, uy) == ('1', '1'), "exact obligation: (ux, uy) == ('1', '1')")
    else:
        ux, XX = run(X, 2)
        uy, YY = run(Y, 2)
        a = b + q - 1
        k = 1
        need((ux, uy) == ('00', '01'), "exact obligation: (ux, uy) == ('00', '01')")
    need(F(XX) == 3 ** a * YY + F(k - 3 ** a, 2), 'exact obligation: F(XX) == 3 ** a * YY + F(k - 3 ** a, 2)')
    return (a, k, 2 * q + 1 + s)
cases = 0
for b in range(3, 13):
    for y in range(1, 2001):
        exit_plus_two(b, y)
        cases += 1
for b in (3, 7, 20):
    for q in (10, 50, 100):
        for s in (0, 1):
            exit_plus_two(b, 2 ** (2 * q + s) * 3)
            cases += 1
centers = 0
paid_fail = []
exponent_fail = []
later_plus2 = []
families = {}
min_by_a = {}
best = (F(0), None)
for n in range(3, 40002, 2):
    h = (n - 1) // 2
    x = T(n)
    y = h
    sx = 1
    sy = 0
    floor = True
    for t in range(2000):
        floor &= x >= n
        a = sx - sy
        if a >= 1:
            b = x - 3 ** a * y
            k = 2 * b + 3 ** a
            if k in (1, 7, -1) and 3 ** a > k:
                m, w = clear(a, k)
                centers += 1
                families[k] = families.get(k, 0) + 1
                if m >= n:
                    paid_fail.append([n, t + 1, a, k, m, floor])
                if 2 ** (2 * a) > (n + 1) ** 3:
                    exponent_fail.append([n, t + 1, a, k, m, floor])
                if F(m, n) > best[0]:
                    best = (F(m, n), [n, t + 1, a, k, m, floor])
                min_by_a[a] = min(n, min_by_a.get(a, n))
        if a == 3 and x == 27 * y + 2:
            aa, k, length = exit_plus_two(3, y)
            if len(later_plus2) < 15:
                later_plus2.append([n, t + 1, y, aa, k, length, floor])
        if x in (1, 2) and y in (1, 2):
            break
        sx += x % 2
        sy += y % 2
        x = T(x)
        y = T(y)
    else:
        raise AssertionError(('incomplete history', n))
out = dict(exact_plus_two_cases=cases, originals=20000, centers=centers, families=families, later_price_failures=paid_fail, exponent_three_halves_failures=exponent_fail, largest_anchor_ratio=[str(best[0]), best[1]], min_original_by_center_exponent=min_by_a, actual_27y_plus_two_examples=later_plus2)
need(not paid_fail and not exponent_fail, 'retained finite center observations')
need(centers == 52847, 'complete finite center domain')
