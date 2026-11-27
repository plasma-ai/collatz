"""Rational short-run family with exact letter and clock checks."""

from fractions import Fraction as F
from paired import block_start_values
from local_cost import numerator as rho
from checking import require


def test(H=37, k=41):
    B = 1 << H
    m = 1
    while 3 ** (2 * m + 1) < 1 << 3 * m + H + 1:
        m += 1
    m -= 1
    n0 = 2 * m + 1
    a0 = 3 * m + H + 1
    extra = 0
    while 3 ** (k * n0 + 2 * (extra + 1)) < 1 << k * a0 + 3 * (extra + 1):
        extra += 1
    require(0 <= extra < k, '0 <= extra < k')
    lengths = [m + ((i + 1) * extra // k - i * extra // k) for i in range(k)]
    words = [[1, 2] * j + [H + 1] for j in lengths]
    ns = list(map(len, words))
    As = list(map(sum, words))
    Rs = list(map(rho, words))
    lam, beta, sig, U, X, Y = block_start_values(H, ns, As, Rs)
    require(
        (m, extra, sum(ns), sum(As)) == (214, 12, 17613, 27916),
        'alternating family parameters',
    )
    require(min(X + Y) > 2515, 'min(X + Y) > 2515')
    require(all((x > y for x, y in zip(X, Y))), 'all((x > y for x, y in zip(X, Y)))')
    den = U[0].denominator
    z = U[0].numerator
    mindist = None
    total_ones = 0
    for word in words:
        for j, e in enumerate(word):
            W = (B - 1) * den - z
            require(
                (W & -W).bit_length() - 1 == (2 if e == 1 else 1),
                '(W & -W).bit_length() - 1 == (2 if e == 1 else 1)',
            )
            require(
                abs(W) >= (4 if e == 1 else 2) * den,
                'abs(W) >= (4 if e == 1 else 2) * den',
            )
            if e == 1:
                require(
                    (W & -W).bit_length() - 1 == 2, '(W & -W).bit_length() - 1 == 2'
                )
                dist = F(abs(W), den)
                mindist = dist if mindist is None else min(mindist, dist)
                require(dist >= 4, 'dist >= 4')
                total_ones += 1
            v = 3 * z - (B - 1) * den
            require((v & -v).bit_length() - 1 == e, '(v & -v).bit_length() - 1 == e')
            z = v >> e
            if j == len(word) - 1:
                z = -z
    require(z == U[0].numerator, 'z == U[0].numerator')
    require(mindist > 693338736, 'mindist > 693338736')
    require(U[0].denominator > 1, 'U[0].denominator > 1')
    require(
        ((1 << H + 1) - 1) ** k <= 3**k * (1 << total_ones),
        '((1 << H + 1) - 1) ** k <= 3 ** k * (1 << total_ones)',
    )
