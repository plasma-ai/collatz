"""Exact generalized-cycle arithmetic. No outside mathematical dependencies."""

from fractions import Fraction
from math import gcd, prod


def require(ok, message):
    if not ok:
        raise ValueError(message)


def ln_unit_bounds(a, b, bits=128, terms=64):
    """Integer bounds, scaled by 2**bits, for ln(a/b), 1<=a/b<=2.

    2 sum_{j<N} r**(2j+1)/(2j+1), r=(a-b)/(a+b).
    Each floor loses <1; the positive tail is at most
    2*r**(2N+1)/((2N+1)*(1-r*r)).
    """
    require(b <= a <= 2 * b, 'log normalization')
    x, y, scale = a - b, a + b, 1 << bits
    if x == 0:
        return 0, 0
    xn, yn, lo = x, y, 0
    for j in range(terms):
        lo += (2 * scale * xn) // ((2 * j + 1) * yn)
        xn *= x * x
        yn *= y * y
    num = 2 * scale * xn * y * y
    den = (2 * terms + 1) * yn * (y * y - x * x)
    tail = (num + den - 1) // den
    return lo, lo + terms + tail


LN2 = ln_unit_bounds(2, 1)


def log2_bounds(n):
    require(type(n) is int and n > 0, 'positive log input')
    e = n.bit_length() - 1
    lo, hi = ln_unit_bounds(n, 1 << e)
    return Fraction(e) + Fraction(lo, LN2[1]), Fraction(e) + Fraction(hi, LN2[0])


def mean_bounds(edges, digits=9):
    k = sum(e['K'] for e in edges)
    p = prod(e['C'] for e in edges)
    lo, hi = log2_bounds(p)
    lower = (Fraction(99 * k, 100) - hi) / len(edges)
    upper = (Fraction(99 * k, 100) - lo) / len(edges)
    s = 10**digits
    l = lower.numerator * s // lower.denominator
    u = -((-upper.numerator * s) // upper.denominator)

    def fmt(x):
        return (
            ('-' if x < 0 else '')
            + str(abs(x) // s)
            + '.'
            + str(abs(x) % s).zfill(digits)
        )

    return [fmt(l), fmt(u)]


def compare(k, p, j, r):
    """Compare .99*k-log2(p) and .99*j-log2(r) exactly."""
    if k == j and p == r:
        return 0
    a, b = r**100, p**100
    shift = 99 * (k - j)
    if shift >= 0:
        a <<= shift
    else:
        b <<= -shift
    return (a > b) - (a < b)


def check_cycle(edges, q=3, sign=1, modulus=None, h=1):
    modulus = 2 * q if modulus is None else modulus
    require(len(edges) > 0, 'nonempty cycle')
    for i, e in enumerate(edges):
        require(
            all(type(e[x]) is int for x in ('m', 'n', 'D', 'K', 'C')), 'integer data'
        )
        require(e['D'] >= h and e['K'] >= h, 'exponent cutoff')
        require(
            all(e[x] > 0 and gcd(e[x], modulus) == 1 for x in ('m', 'n', 'C')),
            'positive coprime domain',
        )
        require(e['n'] == edges[(i + 1) % len(edges)]['m'], 'closed bank joins')
        require(
            (e['n'] << e['K']) == q ** e['D'] * e['m'] + sign * e['C'],
            'exact edge equation',
        )
    return dict(
        t=len(edges),
        sum_D=sum(e['D'] for e in edges),
        sum_K=sum(e['K'] for e in edges),
        product_C=prod(e['C'] for e in edges),
        max_bank=max(e['m'] for e in edges),
        mean_interval=mean_bounds(edges),
    )


def canonical(edges):
    seq = tuple((e['m'], e['n'], e['D'], e['K'], e['C']) for e in edges)
    return min(seq[i:] + seq[:i] for i in range(len(seq)))


def from_key(key):
    return [dict(zip(('m', 'n', 'D', 'K', 'C'), v)) for v in key]


def ceil_log2(n):
    require(n > 0, 'positive power bound')
    return (n - 1).bit_length()


def log2_floor(n, bits=40):
    """Return floor(2**bits*log2(n)) using directed integer squaring."""
    require(type(n) is int and n > 0, 'positive log floor input')
    e = n.bit_length() - 1
    if n == 1 << e:
        return e << bits
    for precision in (bits + 64, bits + 128, bits + 256):
        scale = 1 << precision
        num = n * scale
        den = 1 << e
        lo = num // den
        hi = (num + den - 1) // den
        prefix = 0
        for _ in range(bits):
            lo = lo * lo // scale
            hi = (hi * hi + scale - 1) // scale
            prefix *= 2
            if lo >= 2 * scale:
                prefix += 1
                lo //= 2
                hi = (hi + 1) // 2
            elif hi >= 2 * scale:
                break
        else:
            return (e << bits) + prefix
    raise ArithmeticError('log enclosure straddles a threshold; increase precision')


SCALE = 100 * (1 << 40)


def weight_interval(k, c):
    f = log2_floor(c)
    upper = 99 * k * (1 << 40) - 100 * f
    return upper - (0 if c & (c - 1) == 0 else 100), upper
