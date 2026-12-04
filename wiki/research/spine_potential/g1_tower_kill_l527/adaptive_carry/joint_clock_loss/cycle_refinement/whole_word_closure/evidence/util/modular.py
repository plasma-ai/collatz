"""Complete affine modular product minimization at fixed data."""
from math import gcd
from random import Random
from .common import require
from .constant import floor_sum

def count_le(lo, hi, M, alpha, beta, Y):
    if lo > hi or Y < 0:
        return 0
    n = hi - lo + 1
    if Y >= M - 1:
        return n
    b = alpha * lo + beta
    return n - floor_sum(n, M, alpha, b + M - 1 - Y) + floor_sum(n, M, alpha, b)

def min_product(M, alpha, gamma, Q, cap=1000000):
    require(M >= 1 and gcd(M, Q) == 1 and (gcd(alpha, M) == 1), 'exact arithmetic obligation')
    if M == 1:
        return dict(complete=True, product=1, x=1, y=1, boxes=0)
    units = [u for u in range(1, Q) if gcd(u, Q) == 1]
    inverse = pow(Q, -1, M)
    inv_alpha = pow(alpha, -1, M)
    classes = []
    best = None
    pair = None
    for u in units:
        for v in units:
            beta = (alpha * u + gamma - v) * inverse % M
            classes.append((u, v, beta))
            for a, b in [(0, beta), (-beta * inv_alpha % M, 0)]:
                x, y = (Q * a + u, Q * b + v)
                if best is None or x * y < best:
                    best, pair = (x * y, (x, y))
    boxes = 0
    for u, v, beta in classes:
        limit = min(M - 1, ((best - 1) // v - u) // Q)
        stack = [(0, limit)]
        while stack:
            lo, hi = stack.pop()
            hi = min(hi, ((best - 1) // v - u) // Q)
            if lo > hi:
                continue
            boxes += 1
            if boxes > cap:
                return dict(complete=False, product=best, x=pair[0], y=pair[1], boxes=boxes)
            Y = min(M - 1, ((best - 1) // (Q * lo + u) - v) // Q)
            count = count_le(lo, hi, M, alpha, beta, Y)
            if count == 0:
                continue
            if count == 1:
                left, right = (lo, hi)
                while left < right:
                    mid = (left + right) // 2
                    if count_le(left, mid, M, alpha, beta, Y):
                        right = mid
                    else:
                        left = mid + 1
                a = left
                b = (alpha * a + beta) % M
                x, y = (Q * a + u, Q * b + v)
                if x * y < best:
                    best, pair = (x * y, (x, y))
                continue
            mid = (lo + hi) // 2
            stack.append((mid + 1, hi))
            stack.append((lo, mid))
    x, y = pair
    require(x > 0 and y > 0 and (gcd(x * y, Q) == 1), 'exact arithmetic obligation')
    require((y - alpha * x - gamma) % M == 0, 'exact arithmetic obligation')
    return dict(complete=True, product=best, x=x, y=y, boxes=boxes)

def check():
    rng = Random(8485)
    n = 0
    for Q in (6, 10):
        for M in range(1, 80):
            if gcd(M, Q) != 1:
                continue
            alphas = [a for a in range(M) if gcd(a, M) == 1]
            for _ in range(5):
                alpha, gamma = (rng.choice(alphas), rng.randrange(M))
                ans = min_product(M, alpha, gamma, Q)
                brute = None
                for x in range(1, Q * M + 1):
                    if gcd(x, Q) != 1:
                        continue
                    y = (alpha * x + gamma) % M
                    while y <= 0 or gcd(y, Q) != 1:
                        y += M
                    brute = x * y if brute is None else min(brute, x * y)
                require(ans['complete'] and ans['product'] == brute, 'exact arithmetic obligation')
                n += 1
    for _ in range(1000):
        M = rng.randrange(1, 100)
        alpha, beta = (rng.randrange(M), rng.randrange(M))
        lo, hi = sorted([rng.randrange(100), rng.randrange(100)])
        Y = rng.randrange(-1, M + 1)
        require(count_le(lo, hi, M, alpha, beta, Y) == sum(((alpha * x + beta) % M <= Y for x in range(lo, hi + 1))), 'exact arithmetic obligation')
    return n
