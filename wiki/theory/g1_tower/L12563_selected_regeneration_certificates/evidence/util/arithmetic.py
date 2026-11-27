"""Exact polynomial, literal-source and saturated-kernel operations."""

from fractions import Fraction as Q
from functools import reduce
from itertools import permutations
from math import gcd, inf

from flint import fmpz_mat, fmpz_poly

from tools import Checker

RHO = Q(2, 3)
CHECK = Checker(quiet=True)


def need(ok, description):
    """Fail before using an invalid intermediate, including under python -O."""
    if not CHECK.check(description, bool(ok)):
        raise ArithmeticError(description)


def conv(a, b, n):
    out = [0] * n
    for i, x in enumerate(a[:n]):
        if x:
            for j, y in enumerate(b[: n - i]):
                out[i + j] += x * y
    return out


def content(P):
    return reduce(gcd, (x for p in P for x in p), 0)


def norm(P):
    return sum(abs(x) * RHO**a for p in P for a, x in enumerate(p))


def norm2(P):
    return sum((x * RHO**a) ** 2 for p in P for a, x in enumerate(p))


def evaluate(P, value, m, multiplier=3):
    return sum(
        x * 2**a * multiplier ** (m - 1 - a) * value**j
        for j, p in enumerate(P)
        for a, x in enumerate(p)
    )


def v2(n):
    return (n & -n).bit_length() - 1 if n else inf


def v3(n):
    if not n:
        return inf
    k = 0
    while n % 3 == 0:
        n //= 3
        k += 1
    return k


def exponent(c):
    s = 1 + sum(c)
    need(s > 0 and s & (s - 1) == 0, 'complete literal power staircase')
    return s.bit_length() - 1


def residue(c, precision):
    modulus = 2**precision
    r = 2 * pow(3, -1, modulus) % modulus
    value, power = 0, 1
    for cc in c:
        value = (value + cc * power) % modulus
        power = power * r % modulus
    return value


def literal(record, length):
    """Check every prescribed parity, complete block and original source."""
    start = int(record['exit'])
    x, odd, even, p2, p3, numerator = start, 0, 0, 1, 1, 0
    c = [0] * length
    for r, d in record['blocks']:
        need(r >= 1 and d >= 1, 'positive complete block lengths')
        if odd < length:
            c[odd] += 2**even * (2**r - 1)
        for parity, count in ((0, r), (1, d)):
            for _ in range(count):
                need(x > 0 and x % 2 == parity, 'prescribed literal parity')
                if parity:
                    x = (3 * x + 1) // 2
                    odd += 1
                    p3 *= 3
                    numerator *= 3
                else:
                    x //= 2
                    numerator += p2
                    even += 1
                p2 *= 2
                need(
                    (start + 1) * p3 + numerator == p2 * (x + 1),
                    'original-source identity through every letter',
                )
    need(odd >= length, 'complete literal coefficient coverage')
    return c, start + 1


def half_clock(length, unit=False):
    c = [0] * length
    previous, j = 0, 0
    while (r := j * (j + 3) // 2) < length:
        e = j + 1 if unit else 1 + r // 2
        c[r] = 2**e - 2**previous
        previous, j = e, j + 1
    return c, None


def digits(length, greedy=False):
    y, c = -3, []
    for _ in range(length):
        d = y % 2 if greedy else (1 if y % 2 else 2)
        c.append(d)
        y = 3 * (y - d) // 2
    return c, 3


def integer_source(start, length):
    x, odd, even = start, 0, 0
    c = [0] * length
    while odd < length:
        if x % 2:
            x = (3 * x + 1) // 2
            odd += 1
        else:
            c[odd] += 2**even
            even += 1
            x //= 2
    return c, start + 1


def kernel(rows, ncols):
    mt = fmpz_mat(rows).transpose()
    h, u = mt.hnf(transform=True)
    need(u * mt == h and abs(u.det()) == 1, 'unimodular entire kernel')
    zero = [i for i in range(ncols) if all(h[i, j] == 0 for j in range(h.ncols()))]
    need(len(zero) + h.rank() == ncols, 'entire kernel rank')
    return [[int(u[i, j]) for j in range(ncols)] for i in zero]


def complete(v, cols, fs, m):
    P = [[0] * m for _ in range(3)]
    for x, (j, a) in zip(v, cols):
        P[j][a] = x
    for j in (1, 2):
        contribution = conv(P[j], fs[j], m)
        P[0] = [x - y for x, y in zip(P[0], contribution)]
    return P


def series(P, fs, n):
    s = list(P[0][:n]) + [0] * max(0, n - len(P[0]))
    for j in (1, 2):
        s = [x + y for x, y in zip(s, conv(P[j], fs[j], n))]
    return s


def lattice(c, m):
    fs = {1: c, 2: conv(c, c, len(c))}
    cols = [(j, a) for j in (1, 2) for a in range(m - 1)]
    rows = [[fs[j][ell - a] for j, a in cols] for ell in range(m, 2 * m - 2)]
    return [complete(v, cols, fs, m) for v in kernel(rows, len(cols))], fs


def contact(P, fs, m):
    need(len(P) == 3 and all(len(p) == m for p in P), 'full normal shape')
    need(P[1][-1] == P[2][-1] == 0, 'native degree caps')
    need(content(P) > 0, 'nonzero complete form')
    need(not any(series(P, fs, 2 * m - 2)), 'every normal contact coefficient')


def detpoly(B):
    ps = [[fmpz_poly(p) for p in row] for row in B]
    result = fmpz_poly([])
    for perm in permutations(range(3)):
        inv = sum(perm[i] > perm[j] for i in range(3) for j in range(i + 1, 3))
        term = ps[0][perm[0]] * ps[1][perm[1]] * ps[2][perm[2]]
        result = result + term if inv % 2 == 0 else result - term
    return result


def value(p):
    return sum(Q(int(x)) * RHO**i for i, x in enumerate(p))


def image(P, m):
    return tuple(sum(x * 2**a * 3 ** (m - 1 - a) for a, x in enumerate(p)) for p in P)


def embed(P, m):
    return [x * 2**a * 3 ** (m - 1 - a) for p in P for a, x in enumerate(p)]


def source_check(c, C, precision):
    return (residue(c, precision) + C) % 2**precision == 0


def lg(x):
    from math import log2

    x = Q(x)
    return log2(x.numerator) - log2(x.denominator)
