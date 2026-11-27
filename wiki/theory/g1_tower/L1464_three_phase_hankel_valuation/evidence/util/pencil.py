"""Exact rational Hankel pencils and dyadic seed evaluation."""

from fractions import Fraction
from math import gcd, lcm
from flint import fmpq, fmpq_mat, fmpq_poly
from .checks import ck


def phi(j, h=3):
    a, r = divmod(j, h)
    return h * a * (a + 1) // 2 + r * (a + 1)


def v2(n):
    n = abs(int(n))
    if not n:
        raise ValueError('zero has no finite valuation')
    return (n & -n).bit_length() - 1


def node_indices(n):
    ck(n > 0 and n % 7 == 0, 'complete spectral packets')
    return [
        k for k in range(1, 3 * (n // 7) + 1) for _ in range(1 if k % 3 == 0 else 3)
    ]


def raw_valuation(n, d=1, shift=0):
    nodes = node_indices(n)
    ck(4 * shift >= -n, 'shift in proved range')
    value = Fraction((d + 1) * n * (n + shift))
    for i, k in enumerate(nodes):
        value += (
            (d + 1) * (k - 1)
            + phi(k)
            - (Fraction(2, 3) if k % 3 else 0)
            + Fraction((2 * (n - 1 - i) + shift) * k, 3)
        )
    ck(value.denominator == 1, 'integral spectral valuation')
    return int(value)


def coefficients(n, d=1, shift=0):
    q = fmpq(3, 2)
    z = fmpq(2 ** (d + 1), 3**d)
    aa = {0: fmpq(-(3**d))}
    bb = {0: fmpq(-1)}
    for j in range(1, max(1, 2 * n - 1 + shift)):
        r = q ** ((j + 2) // 3)
        aa[j] = r * aa[j - 1]
        bb[j] = r * bb[j - 1] - z**j
    for j in range(0, min(0, shift), -1):
        r = q ** ((j + 2) // 3)
        aa[j - 1] = aa[j] / r
        bb[j - 1] = (bb[j] + z**j) / r
    A = fmpq_mat([[aa[i + j + shift] for j in range(n)] for i in range(n)])
    B = fmpq_mat([[bb[i + j + shift] for j in range(n)] for i in range(n)])
    da = A.det()
    if da:
        pp = (-A.solve(B)).charpoly() * da
    else:
        vals = [(A * M + B).det() for M in range(n + 1)]
        pp = fmpq_poly(0)
        binom = fmpq_poly(1)
        X = fmpq_poly([0, 1])
        for k in range(n + 1):
            pp += vals[0] * binom
            vals = [y - x for x, y in zip(vals, vals[1:])]
            binom = binom * (X - k) / (k + 1)
    ck(pp(0) == B.det(), 'pencil at zero')
    ck(pp(1) == (A + B).det(), 'pencil at one')
    den = 1
    for c in pp:
        den = lcm(den, int(c.denominator))
    cs = [int(c * den) for c in pp]
    content = gcd(*cs)
    ck(content > 0, 'nonzero polynomial')
    return [c // content for c in cs], den, content


def seed_mod(precision, d=1):
    mod = 2**precision
    # Accumulate over one growing odd denominator. Each update multiplies
    # by a small power of 3 instead of taking a huge modular power per term.
    numerator = 0
    denominator_exponent = 0
    k = 0
    while (d + 1) * k + phi(k) < precision:
        exponent = d * k + phi(k)
        numerator = (
            numerator * 3 ** (exponent - denominator_exponent)
            + 2 ** ((d + 1) * k + phi(k))
        ) % mod
        denominator_exponent = exponent
        k += 1
    denominator = pow(3, d + denominator_exponent, mod)
    return -numerator * pow(denominator, -1, mod) % mod


def certificate(n, shift=0, expected=None):
    cc, den, content = coefficients(n, shift=shift)
    print(f'Primitive pencil constructed: n={n}, shift={shift}', flush=True)
    H = sum(abs(c) for c in cc).bit_length()
    V = raw_valuation(n, shift=shift) + v2(den) - v2(content)
    precision = max(H, V) + 100
    mod = 2**precision
    seed = seed_mod(precision)
    value = 0
    for c in reversed(cc):
        value = (value * seed + c) % mod
    ck(value != 0 and v2(value) == V, 'independent modular seed valuation')
    ck(gcd(*cc) == 1, 'full primitive normalization')
    if expected is not None:
        ck((H, V) == expected, 'retained finite certificate')
    return dict(
        n=n,
        shift=shift,
        H=H,
        V=V,
        degree=len(cc) - 1,
        exclusion_power=(V - H) // (len(cc) - 1),
    )
