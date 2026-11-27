"""Exact off-diagonal scalar Pade tests with complete ramp-prefix payment.

All reported margins use original-bank absolute term costs, not just the
two evaluated coefficients. This is a finite test, not an asymptotic bound.
"""

from checks import require
from fractions import Fraction as Q
from math import gcd, lcm, log2
import sys

sys.set_int_max_str_digits(0)
from flint import fmpq_mat, fmpq


def phi(h, j):
    b, s = divmod(j, h)
    return h * b * (b + 1) // 2 + s * (b + 1)


def v2(x):
    if not x:
        return 10**9
    x = Q(x)
    n, d = (abs(x.numerator), x.denominator)
    return (n & -n).bit_length() - 1 - ((d & -d).bit_length() - 1)


def log(x):
    if isinstance(x, Q):
        return log(x.numerator) - log(x.denominator)
    x = abs(x)
    k = max(0, x.bit_length() - 53)
    return log2(x >> k) + k


def pade(h, n, m):
    N = n + m + 2 * m + 4 * h + 5
    c = [Q(2 ** phi(h, j), 3 ** phi(h, j)) for j in range(N)]
    mat = fmpq_mat(
        [
            [
                fmpq(c[k - j].numerator, c[k - j].denominator) if k >= j else fmpq(0)
                for j in range(1, m + 1)
            ]
            for k in range(n + 1, n + m + 1)
        ]
    )
    rhs = fmpq_mat(
        [[fmpq(-c[k].numerator, c[k].denominator)] for k in range(n + 1, n + m + 1)]
    )
    try:
        sol = mat.solve(rhs)
    except ZeroDivisionError:
        return None
    b = [Q(1)] + [
        Q(int(sol[j, 0].numerator), int(sol[j, 0].denominator)) for j in range(m)
    ]
    a = [sum((b[j] * c[k - j] for j in range(min(k, m) + 1))) for k in range(n + 1)]
    den = lcm(*(x.denominator for x in a + b))
    A = [int(x * den) for x in a]
    B = [int(x * den) for x in b]
    content = gcd(*A + B)
    A = [x // content for x in A]
    B = [x // content for x in B]
    rem = [
        sum((B[j] * c[k - j] for j in range(min(k, m) + 1))) for k in range(n + 1, N)
    ]
    require(all((x == 0 for x in rem[:m])), 'all((x == 0 for x in rem[:m]))')
    return (A, B, rem[m:], n + m + 1, N)


def evaluate(h, n, m, base, k, d=1):
    A, B, rem, K, N = base
    q = Q(3, 2)
    w0 = 2 / q**d
    wk = w0 / q**k
    Ak = w0 ** (h * k) / q ** phi(h, h * k)
    Sk = sum((w0**j / q ** phi(h, j) for j in range(h * k)))
    bv = sum((x * wk**j for j, x in enumerate(B)))
    av = sum((x * wk**j for j, x in enumerate(A)))
    intercept = Sk * bv + Ak * av
    slope = 3**d * bv
    den = lcm(intercept.denominator, slope.denominator)
    g = gcd(int(intercept * den), int(slope * den))
    if g == 0:
        return None
    unit = Q(den, g)
    a, b = (int(intercept * unit), int(slope * unit))
    require(
        a == intercept * unit and b == slope * unit,
        'a == intercept * unit and b == slope * unit',
    )
    paid = abs(unit) * (
        (3**d + Sk) * sum((abs(x) * wk**j for j, x in enumerate(B)))
        + Ak * sum((abs(x) * wk**j for j, x in enumerate(A)))
    )
    image = abs(a) + abs(b)
    finite = min((v2(r) + (K + i) * v2(wk) for i, r in enumerate(rem) if r))
    after = min((v2(x) + phi(h, N - j) + N * v2(wk) for j, x in enumerate(B) if x))
    require(after > finite, 'finite coefficients certify the whole tail lower bound')
    valuation = v2(unit) + v2(Ak) + finite
    threshold = Q(2**valuation) if valuation >= 0 else Q(1, 2 ** (-valuation))
    return dict(
        k=k,
        V=valuation,
        H=log(paid),
        paid_margin=valuation - log(paid),
        image_margin=valuation - log(image),
        paid_closes=paid < threshold,
        positive_bank_escape=a * b >= 0,
        a=str(a),
        b=str(b),
    )
