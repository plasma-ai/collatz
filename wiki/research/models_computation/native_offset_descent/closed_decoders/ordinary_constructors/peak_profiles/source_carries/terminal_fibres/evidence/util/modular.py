from math import gcd


def log_two(a, k):
    """Discrete log modulo 3^k, where 2 is a primitive root."""
    if a % 3 == 0:
        return None
    j = 0 if a % 3 == 1 else 1
    order = 2
    mod = 3
    for _ in range(1, k):
        mod *= 3
        js = [j + d * order for d in range(3) if pow(2, j + d * order, mod) == a % mod]
        if len(js) != 1:
            raise AssertionError('unique lift')
        j = js[0]
        order *= 3
    return j, order


def ray_exponent(C, t, c):
    q = 13 * 3**7
    r = next(10 + 13 * k for k in range(2187) if (2048 * (10 + 13 * k) - 1) % 2187 == 0)
    mod = 13 * 3 ** (t + 7)
    R = (C + 3**t * r) % mod
    if gcd(c, mod) != 1:
        return None
    R = R * pow(c, -1, mod) % mod
    js = [j for j in range(12) if pow(2, j, 13) == R % 13]
    if not js:
        return None
    j13 = js[0]
    res = log_two(R, t + 7)
    if res is None:
        return None
    j, order = res
    g = gcd(order, 12)
    if (j13 - j) % g:
        return None
    k = (j13 - j) // g * pow(order // g, -1, 12 // g) % (12 // g)
    j += k * order
    period = order * (12 // g)
    if pow(2, j, mod) != R:
        raise AssertionError('CRT logarithm')
    return j, period
