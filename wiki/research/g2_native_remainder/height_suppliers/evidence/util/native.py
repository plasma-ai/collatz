"""Literal shifted sources, parity guards, and block deposits."""

from .obligations import require

MAC = ('1101110', '1110110')


def step(z):
    return 3 * z // 2 if z % 2 == 0 else (z + 1) // 2


def source(bits):
    r = end = 0
    p = 1
    for N, s in enumerate(bits):
        h = ((92, 40)[s] - end) * pow(p, -1, 128) % 128
        r += h << 7 * N
        end = (243 * (end + p * h) + (172, 136)[s]) // 128
        p *= 243
    z = r
    for s in bits:
        for e in MAC[s]:
            require(int(z % 2 == 0) == int(e), 'exact mathematical obligation')
            z = step(z)
    require(z == end, 'exact mathematical obligation')
    return r


def clocks(bits, r):
    R = (13 * r - (172 - 36 * bits[0])) // 128
    require(
        R >= 2 and R < r and (128 * R == 13 * r - (172 - 36 * bits[0])),
        'exact mathematical obligation',
    )
    U = [u for i, b in enumerate(bits[:-1]) for u in (7 * i + 2 + b, 7 * i + 6)]
    V = []
    z = R
    for t in range(7 * (len(bits) - 1)):
        if z % 2:
            V.append(t)
        z = step(z)
    m = min(len(U), len(V))
    return (U[:m], V[:m])


def rational_step(z):
    require(z.denominator % 2, 'exact mathematical obligation')
    ans = 3 * z / 2 if z.numerator % 2 == 0 else (z + 1) / 2
    require(ans.denominator % 2, 'exact mathematical obligation')
    return ans


def v3(n):
    n = abs(n)
    require(n != 0, 'valuation requires a nonzero integer')
    a = 0
    while n % 3 == 0:
        a += 1
        n //= 3
    return a


def deposit(bits):
    C = 0
    for i, s in enumerate(bits):
        C = 243 * C + (172 - 36 * s) * 128**i
    return C
