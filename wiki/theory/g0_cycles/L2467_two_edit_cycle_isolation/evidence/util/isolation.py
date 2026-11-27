"""Exact finite height comparisons, logarithm intervals and native controls.

The infinite conclusion consumes the all-height logarithm bound L2921.
The finite certificate covers periods below 128, continued fractions through
all needed denominators, overlap inequalities, and the small ordinary descent.
"""
from fractions import Fraction as F
from itertools import product
from checking import need

def logarithm(x, terms=90):
    z = (x - 1) / (x + 1)
    lower = 2 * sum((z ** (2 * i + 1) / (2 * i + 1) for i in range(terms)), F(0))
    upper = lower + 2 * z ** (2 * terms + 1) / ((2 * terms + 1) * (1 - z * z))
    return (lower, upper)

def cf_certificate():
    l2, u2 = logarithm(F(2))
    l3, u3 = logarithm(F(3))
    lo, hi = (l3 / u2, u3 / l2)
    pp, p, qp, q = (0, 1, 1, 0)
    rows = []
    while q <= 100002:
        a, b = (lo.numerator // lo.denominator, hi.numerator // hi.denominator)
        need(a == b, 'a == b')
        pp, p, qp, q = (p, a * p + pp, q, a * q + qp)
        rows.append((a, p, q))
        lo, hi = (1 / (hi - a), 1 / (lo - a))
    successor = lo.numerator // lo.denominator
    need(successor == hi.numerator // hi.denominator, 'successor == hi.numerator // hi.denominator')
    need(max([r[0] for r in rows] + [successor]) <= 23, 'max([r[0] for r in rows] + [successor]) <= 23')
    need(l2 > F(2, 3), 'l2 > F(2, 3)')
    need(F(2, 3) / 25 > F(1, 64), 'F(2, 3) / 25 > F(1, 64)')
    return (rows, successor)

def ceiling(k):
    three = 3 ** k
    a = three.bit_length()
    return F(2 ** (a - k) * (three - 2 ** k), 2 ** a - three)

def finite_height_comparison():
    fails = []
    for n in range(1, 128):
        length = max(0, (n - 1) // 2)
        forced = 2 * 3 ** length + 1
        for other in range(n, n + 3):
            if forced <= max(ceiling(n), ceiling(other)):
                fails.append((n, other))
    need(max((n for n, other in fails)) <= 29, 'max((n for n, other in fails)) <= 29')
    need(max((other for n, other in fails)) <= 31, 'max((other for n, other in fails)) <= 31')
    need(3 ** 500 < 2 ** 793, '3 ** 500 < 2 ** 793')
    need(128 * F(27, 8) < 2 ** 9, '128 * F(27, 8) < 2 ** 9')
    need(F(207 * 128, 1000) > 9 + 8, 'F(207 * 128, 1000) > 9 + 8')
    need(F(207, 1000) > F(2, 130), 'F(207, 1000) > F(2, 130)')
    need(F(27, 8) < 4, 'F(27, 8) < 4')
    need(90002 < 2 ** 17, '90002 < 2 ** 17')
    need(F(207 * 90000, 1000) > 18436 + 5 * 17, 'F(207 * 90000, 1000) > 18436 + 5 * 17')
    need(F(207, 1000) > F(10, 90002), 'F(207, 1000) > F(10, 90002)')
    need(F(793 * 90000, 500) + 1 < F(8 * 90000, 5), 'F(793 * 90000, 500) + 1 < F(8 * 90000, 5)')
    return fails

def small_cycles():
    for k in range(1, 41):
        a = (3 ** k).bit_length()
        need((3 * 387 + 1) ** k * 3 ** k < 2 ** a * (3 * 387) ** k, '(3 * 387 + 1) ** k * 3 ** k < 2 ** a * (3 * 387) ** k')
    for start in range(1, 387):
        x = start
        seen = set()
        while x != 1:
            need(x not in seen, 'x not in seen')
            seen.add(x)
            x = (3 * x + 1) // 2 if x % 2 else x // 2

def cycle(word, q=3, b=1):
    a = sum(word)
    k = len(word)
    prefix, num = (0, 0)
    for j, e in enumerate(word):
        num += b * q ** (k - 1 - j) * 2 ** prefix
        prefix += e
    x = F(num, 2 ** a - q ** k)
    result = []
    for e in word:
        result.append(x)
        x = (q * x + b) / 2 ** e
    need(x == result[0], 'x == result[0]')
    return result

def controls_and_height_transfer():
    x, y = (cycle((1, 3, 3), 5), cycle((1, 1, 5), 5))
    need(x == [17, 43, 27] and y == [13, 33, 83], 'x == [17, 43, 27] and y == [13, 33, 83]')
    need(x[0] - y[0] == 4 and x[1] - y[1] == 10, 'x[0] - y[0] == 4 and x[1] - y[1] == 10')
    minus = cycle((1, 1, 1, 2, 1, 1, 4), 3, -1)
    need(min(minus) == 17 and all((z.denominator == 1 for z in minus)), 'min(minus) == 17 and all((z.denominator == 1 for z in minus))')
    need(minus[0] - 1 == 16 and minus[3] - 1 == 54, 'minus[0] - 1 == 16 and minus[3] - 1 == 54')
    checks = 0
    for k in range(2, 7):
        for source in product((1, 2, 3), repeat=k):
            if 2 ** sum(source) <= 3 ** k:
                continue
            xs = cycle(source)
            X = max(xs)
            for i in range(k):
                for j in range(k):
                    if i == j or source[j] < 2:
                        continue
                    target = list(source)
                    target[i] += 1
                    target[j] -= 1
                    ys = cycle(target)
                    D = sum((max(e - f, 0) for e, f in zip(source, target)))
                    need(all((F(1, 2 ** D) * x <= y <= 2 ** D * x for x, y in zip(xs, ys))), 'all((F(1, 2 ** D) * x <= y <= 2 ** D * x for x, y in zip(xs, ys)))')
                    need(max(ys) <= X * 2 ** D, 'max(ys) <= X * 2 ** D')
                    checks += 1
    return checks
