"""Coefficient gcd from n+1 exact polynomial evaluations in X.

Interpolation over Q[q] makes this the full generic coefficient gcd.
"""

from flint import fmpz_poly
from .checks import ck
from .pencil import phi


def bareiss(a, one):
    a = [row[:] for row in a]
    previous = one
    sign = 1
    for k in range(len(a) - 1):
        if not a[k][k]:
            t = next((t for t in range(k + 1, len(a)) if a[t][k]), None)
            if t is None:
                return one * 0
            a[k], a[t] = a[t], a[k]
            sign *= -1
        pivot = a[k][k]
        for i in range(k + 1, len(a)):
            for j in range(k + 1, len(a)):
                quotient, remainder = divmod(
                    a[i][j] * pivot - a[i][k] * a[k][j], previous
                )
                ck(not remainder, 'exact Bareiss division')
                a[i][j] = quotient
            a[i][k] = one * 0
        previous = pivot
    return sign * a[-1][-1]


def generic_content(n):
    q = fmpz_poly([0, 1])
    one = fmpz_poly(1)
    ps = [phi(j) + j for j in range(2 * n - 1)]
    aa = [q**p for p in ps]
    bb = [-sum(2**l * q ** (p - ps[l]) for l in range(j + 1)) for j, p in enumerate(ps)]
    content = None
    for x in range(n + 1):
        vs = [a * x + b for a, b in zip(aa, bb)]
        det = bareiss([[vs[i + j] for j in range(n)] for i in range(n)], one)
        if det:
            content = det if content is None else content.gcd(det)
    ck(content is not None, 'nonzero generic determinant')
    eq, em = {
        7: (19, {1: 5}),
        14: (132, {1: 22, 2: 3}),
        21: (417, {1: 49, 2: 12, 3: 4}),
    }[n]
    expected = (
        q**eq
        * (q - 1) ** em.get(1, 0)
        * (q + 1) ** em.get(2, 0)
        * (q * q + q + 1) ** em.get(3, 0)
    )
    ck(content.degree() == expected.degree(), 'full generic gcd degree')
    ck(
        content * expected.leading_coefficient()
        == expected * content.leading_coefficient(),
        'full generic gcd coefficients',
    )
    return dict(n=n, q_order=eq, cyclotomic=em)
