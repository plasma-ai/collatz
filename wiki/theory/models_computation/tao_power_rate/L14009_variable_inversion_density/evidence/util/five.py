"""Check the five-mark preliminary row. Run five.cpp separately."""

from fractions import Fraction as F
from itertools import combinations
from itertools import accumulate
from math import comb


def cube(m, r, c):
    # Check y/B >= (x/B)^(1-c) along the entire binomial polygon.
    B = 1 << m
    P = list(accumulate(comb(m, i) for i in range(m + 1))) + [B] * r
    n, t = c.denominator, c.numerator
    s = n - t
    if not (m > r > 0 and s > 0 and t > 0):
        raise ArithmeticError('m > r > 0 and s > 0 and t > 0')
    for i in range(m):
        x, y = P[i], P[i + r]
        a, b = P[i + 1] - x, P[i + 1 + r] - y
        ends = ((x, y), (x + a, y + b))
        if all(n * (B - Y) <= s * (B - X) for X, Y in ends):
            continue  # tangent at B
        if not (b > 0):
            raise ArithmeticError('b > 0')
        z = max(x, min(x + a, (2 * s * (a * y - b * x) + t * b) // (2 * t * b)))
        for X, Y in ends:
            if not ((s * X + t * z) ** n * B**t <= (n * Y) ** n * z**t):
                raise ArithmeticError('(s*X + t*z)**n * B**t <= (n*Y)**n * z**t')


def bound(width, marks):
    best = {}
    for positions in combinations(range(width), marks):
        n = 0
        for position in positions:
            n = 3 * n + 2**position
        a = n % 729
        best[a] = min(n, best.get(a, n))
    if not (set(best) == {a for a in range(729) if a % 3}):
        raise ArithmeticError('set(best) == {a for a in range(729) if a % 3}')
    return max(best.values())


if __name__ == '__main__':
    H = [bound(d, k) for d, k in [(56, 2), (24, 3), (19, 4), (15, 5)]]
    cube(123, 3, F(100, 794))
    cube(32, 2, F(100, 381))
    if not (max(H) + 117 + 2 * 729 <= 11508 * 729 * 2**32):
        raise ArithmeticError('max(H) + 117 + 2*729 <= 11508*729*2**32')
    if not (max(H[1:]) + 108 + 2 * 729 <= 12590 * 729):
        raise ArithmeticError('max(H[1:]) + 108 + 2*729 <= 12590*729')
    loss = (794 * 11508 + 381 * 12590) * F(10, 693 * 1025000)
    if not (loss < F('.197')):
        raise ArithmeticError("loss < F('.197')")
    print('Header bounds', H, 'and total error at most', loss)
