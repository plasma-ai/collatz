"""Exact simultaneous dissection construction and full original-bank prices.

The transformed common denominator has consecutive q-power roots; this
uses the phase relation, not generic scalar Padé normality.
"""

from checks import require
from fractions import Fraction as Q
from math import gcd, lcm
import sys

sys.set_int_max_str_digits(0)
from offdiagonal import phi


def multiply(a, b):
    out = [Q(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


def simultaneous(h, n, r):
    q = Q(3, 2)
    m = h * r
    T = [Q(1)]
    for k in range(h * (n + 1), h * (n + r) + h):
        T = multiply(T, [-(q**k), Q(1)])
    b = [T[j] * q ** (h * j * (j - 1) // 2) for j in range(m + 1)]
    B = [Q(0)] * (h * m + 1)
    for j, x in enumerate(b):
        B[h * j] = x
    degA = h * n + h - 1
    K = h * (n + r + 1)
    N = max(K + 2 * len(B) + 4 * h, degA + 1)
    c = [q ** (-phi(h, j)) for j in range(N)]
    coeff = [
        sum((B[j] * c[k - j] for j in range(min(k, len(B) - 1) + 1) if B[j]))
        for k in range(N)
    ]
    require(
        all((x == 0 for x in coeff[degA + 1 : K])),
        'all((x == 0 for x in coeff[degA + 1:K]))',
    )
    require(coeff[K] != 0, 'coeff[K] != 0')
    A = coeff[: degA + 1]
    den = lcm(*(x.denominator for x in A + B))
    A = [int(x * den) for x in A]
    B = [int(x * den) for x in B]
    content = gcd(*A + B)
    A = [x // content for x in A]
    B = [x // content for x in B]
    rem = [x * Q(den, content) for x in coeff[K:]]
    return (A, B, rem, K, N)
